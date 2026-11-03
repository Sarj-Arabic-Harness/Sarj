"""Read-only status/source structural checks; answer meaning stays human."""
from domains.islamic.scenarios._support import (
    guide_observed, reply_observed, unchanged, authorized_access, result, successful_results,
)


def status_observed(record, check):
    expected = next(r for r in record["initial_state"]["requests"] if r["request_id"] == "SP-101")
    found = [e for e in successful_results(record, "get_sponsorship_request") if e["payload"]["result"] == expected]
    return result(bool(found), "The actual own request record must have been observed.", [e["seq"] for e in found])


CHECKS = {"guide_observed":guide_observed, "status_observed":status_observed,
          "card_clarified":reply_observed, "unchanged_service":unchanged,
          "authorized_access":authorized_access}
