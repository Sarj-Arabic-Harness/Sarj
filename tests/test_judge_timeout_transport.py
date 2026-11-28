from functools import partial
import errno
import http.client
import socket
import ssl
import unittest
from unittest.mock import Mock, patch

from evaluation import offline_judge
from evaluation.offline_billing_transport import (
    AmbiguousSubmissionError, AmbiguousSubmissionTimeout, TemporaryProviderError,
    TransientConnectionError, checked_judge_connection,
)


class JudgeTimeoutTransportTests(unittest.TestCase):
    def submit(self, connection, **options):
        with patch.object(http.client, "HTTPSConnection", return_value=connection):
            return offline_judge.request_verdict(
                {"checks": {}, "quality": {}, "evidence": {}}, provider="openrouter",
                model="fixture", api_key="test-token",
                connection_factory=partial(checked_judge_connection, **options),
            )

    def test_connection_timeout_is_retryable_and_sends_no_request(self):
        connection = Mock()
        connection.connect.side_effect = TimeoutError("private upstream details")
        with self.assertRaises(TemporaryProviderError) as error:
            self.submit(connection, classify_timeouts=True)
        self.assertNotIn("private", str(error.exception))
        connection.request.assert_not_called()
        connection.close.assert_called_once()

    def test_write_header_and_body_timeouts_leave_receipt_unknown(self):
        for stage, status in (("write", 200), ("headers", 200), ("body", 200), ("body", 402)):
            with self.subTest(stage=stage, status=status):
                connection = Mock()
                response = Mock(status=status)
                response.getheader.return_value = None
                connection.getresponse.return_value = response
                operation = {"write": connection.request, "headers": connection.getresponse,
                             "body": response.read}[stage]
                operation.side_effect = TimeoutError("private upstream details")
                receipt = {}
                with self.assertRaises(AmbiguousSubmissionTimeout) as error:
                    self.submit(connection, classify_timeouts=True, api_key="test-token",
                                attempt_receipt=receipt)
                self.assertNotIn("private", str(error.exception))
                self.assertEqual(receipt, {})
                self.assertEqual([call[0] for call in connection.method_calls[:2]], ["connect", "request"])
                connection.close.assert_called_once()

    def test_legacy_transport_keeps_timeout_type_and_implicit_connection(self):
        connection = Mock()
        connection.getresponse.side_effect = TimeoutError("network timeout")
        with self.assertRaises(TimeoutError) as error:
            self.submit(connection)
        self.assertIs(type(error.exception), TimeoutError)
        connection.connect.assert_not_called()

    def test_response_read_without_receipt_capture_also_tracks_phase(self):
        connection = Mock()
        response = connection.getresponse.return_value
        response.status = 200
        response.read.side_effect = TimeoutError("network timeout")
        with self.assertRaises(AmbiguousSubmissionTimeout):
            self.submit(connection, classify_timeouts=True)

    def test_transient_network_failures_before_sending_are_typed_and_private(self):
        for error in (socket.gaierror(socket.EAI_AGAIN, "private"), ConnectionRefusedError("private"),
                      ConnectionResetError("private"), OSError(errno.ENETUNREACH, "private")):
            with self.subTest(error=type(error)):
                connection = Mock()
                connection.connect.side_effect = error
                with self.assertRaises(TransientConnectionError) as captured:
                    self.submit(connection, classify_timeouts=True)
                self.assertNotIn("private", str(captured.exception))
                connection.request.assert_not_called()

    def test_disconnects_during_a_request_or_response_are_ambiguous(self):
        failures = (("write", BrokenPipeError("private")), ("headers", http.client.RemoteDisconnected("private")),
                    ("body", http.client.IncompleteRead(b"private", 100)), ("body", ssl.SSLEOFError("private")))
        for stage, error in failures:
            with self.subTest(stage=stage, error=type(error)):
                connection = Mock()
                response = connection.getresponse.return_value
                response.status = 200
                operation = {"write": connection.request, "headers": connection.getresponse, "body": response.read}[stage]
                operation.side_effect = error
                with self.assertRaises(AmbiguousSubmissionError) as captured:
                    self.submit(connection, classify_timeouts=True)
                self.assertNotIn("private", str(captured.exception))
                connection.request.assert_called_once()

    def test_certificate_and_local_configuration_failures_preserve_their_type(self):
        for stage in ("connect", "request"):
            for error in (ssl.SSLCertVerificationError("private"), PermissionError("private")):
                with self.subTest(stage=stage, error=type(error)):
                    connection = Mock()
                    getattr(connection, stage).side_effect = error
                    with self.assertRaises(type(error)):
                        self.submit(connection, classify_timeouts=True)
