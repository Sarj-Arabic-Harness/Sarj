"""Classify billing and retryable rejections from the offline judge providers."""

import errno
import http.client
import json
import math
import socket
import ssl
import time
from email.utils import parsedate_to_datetime

from . import offline_judge


class BillingExhausted(RuntimeError):
    """The provider rejected the request for lack of available credit or quota."""


class TemporaryProviderError(RuntimeError):
    """The provider reported a transient error and may specify a retry delay."""

    def __init__(self, message, retry_after=None):
        super().__init__(message)
        self.retry_after = retry_after


class TransientConnectionError(TemporaryProviderError):
    """TCP or TLS connection setup failed before the judge request was sent."""


class AmbiguousSubmissionError(Exception):
    """The connection was interrupted after transmission started; billing is unknown."""


class AmbiguousSubmissionTimeout(TimeoutError, AmbiguousSubmissionError):
    """The request may have reached the provider before the connection timed out."""


def _connection_interrupted(exc):
    if isinstance(exc, (ssl.SSLEOFError, ssl.SSLZeroReturnError, ConnectionError, TimeoutError)):
        return True
    if isinstance(exc, ssl.SSLError):
        return False
    return exc.errno in {errno.ENETDOWN, errno.ENETRESET, errno.ENETUNREACH,
                         errno.EHOSTDOWN, errno.EHOSTUNREACH, errno.ENOTCONN}


def _after_submission(classify_timeouts, operation, *args, **kwargs):
    try:
        return operation(*args, **kwargs)
    except TimeoutError:
        if not classify_timeouts:
            raise
        raise AmbiguousSubmissionTimeout("Judge timed out after submission began") from None
    except (OSError, http.client.IncompleteRead) as exc:
        if not classify_timeouts or (isinstance(exc, OSError) and not _connection_interrupted(exc)):
            raise
        raise AmbiguousSubmissionError("Judge connection interrupted after submission began") from None


_OPENAI_BILLING_CODES = {
    "billing_hard_limit_reached", "credit_balance_exhausted", "insufficient_quota",
    "organization_spend_limit_exceeded", "organization_usage_limit_exceeded",
    "project_spend_limit_exceeded",
}
_MAX_ERROR_BYTES = 32 * 1024
_PROVIDERS_BY_HOST = {host: provider for provider, (host, _) in offline_judge.ENDPOINTS.items()}


def _retry_delay(header):
    if header is None:
        return None
    try:
        seconds = float(header)
    except (TypeError, ValueError):
        try:
            seconds = parsedate_to_datetime(header).timestamp() - time.time()
        except (ValueError, TypeError, OverflowError, OSError):
            return None
    return max(0.0, seconds) if math.isfinite(seconds) else None


def _classify_rejection(provider, response):
    """Use structured error fields without persisting provider error bodies."""
    status = response.status
    retry_after = _retry_delay(response.getheader("Retry-After"))
    # An incomplete response may follow a billed request. Propagate read errors
    # and let the runner pause before making another attempt.
    raw = response.read(_MAX_ERROR_BYTES + 1)
    error = {}
    if len(raw) <= _MAX_ERROR_BYTES:
        try:
            payload = json.loads(raw)
        except (ValueError, RecursionError):
            payload = None
        if isinstance(payload, dict) and isinstance(payload.get("error"), dict):
            error = payload["error"]
    summary = f"{provider} judge returned HTTP {status}"
    if provider == "openrouter" and status == 402:
        metadata = error.get("metadata")
        reservation = isinstance(metadata, dict) and metadata.get("limit_source") == "openrouter_in_flight_budget"
        if reservation or retry_after is not None:
            raise TemporaryProviderError(summary + " (temporary credit reservation)", retry_after)
        raise BillingExhausted(summary + " (insufficient credits)")
    if provider == "openai" and status in (402, 429):
        if any(isinstance(field, str) and field in _OPENAI_BILLING_CODES
               for field in (error.get("code"), error.get("type"))):
            raise BillingExhausted(summary + " (billing quota exhausted)")
    # A gateway timeout or malformed upstream reply (504/502) can follow
    # an already-dispatched generation. Leave those for manual reconciliation.
    if status in (429, 500, 503):
        raise TemporaryProviderError(summary, retry_after)
    raise RuntimeError(summary)


class _ReceiptResponse:
    """Extract only billing metadata from the complete HTTP 200 envelope."""

    def __init__(self, response, provider, api_key, receipt, classify_timeouts):
        self.status = response.status
        self._response = response
        self._provider = provider
        self._api_key = api_key
        self._receipt = receipt
        self._classify_timeouts = classify_timeouts

    def read(self):
        raw = _after_submission(self._classify_timeouts, self._response.read)
        if self._receipt is None:
            return raw
        try:
            envelope = json.loads(raw, object_pairs_hook=offline_judge._unique_object)
        except (ValueError, RecursionError):
            return raw
        if isinstance(envelope, dict):
            self._receipt.update(offline_judge._receipt(envelope, self._provider, self._api_key))
        return raw


class _JudgeConnection:
    def __init__(self, connection, provider, api_key, attempt_receipt, classify_timeouts):
        self._connection = connection
        self._provider = provider
        self._api_key = api_key
        self._attempt_receipt = attempt_receipt
        self._classify_timeouts = classify_timeouts

    def request(self, *args, **kwargs):
        if self._classify_timeouts:
            # Finish TCP and TLS before passing any request headers or body to http.client.
            try:
                self._connection.connect()
            except OSError as exc:
                if not isinstance(exc, socket.gaierror) and not _connection_interrupted(exc):
                    raise
                raise TransientConnectionError(
                    f"{self._provider} judge connection failed before sending") from None
        return _after_submission(self._classify_timeouts, self._connection.request, *args, **kwargs)

    def getresponse(self):
        response = _after_submission(self._classify_timeouts, self._connection.getresponse)
        if response.status != 200:
            _after_submission(self._classify_timeouts, _classify_rejection, self._provider, response)
        if self._attempt_receipt is not None or self._classify_timeouts:
            return _ReceiptResponse(response, self._provider, self._api_key,
                                    self._attempt_receipt, self._classify_timeouts)
        return response

    def close(self):
        self._connection.close()


def checked_judge_connection(host, *, timeout, api_key=None, attempt_receipt=None, classify_timeouts=False):
    """Open a separate HTTPS connection for a single authorized judge request."""
    if host not in _PROVIDERS_BY_HOST:
        raise ValueError("Unknown judge provider endpoint")
    if attempt_receipt is not None and (not isinstance(api_key, str) or not api_key):
        raise ValueError("Receipt capture requires the request credential")
    return _JudgeConnection(http.client.HTTPSConnection(host, timeout=timeout),
                            _PROVIDERS_BY_HOST[host], api_key, attempt_receipt, classify_timeouts)
