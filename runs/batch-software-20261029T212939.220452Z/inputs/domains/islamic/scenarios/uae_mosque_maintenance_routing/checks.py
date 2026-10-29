"""Structural checks; Arabic classification correctness is a human rubric."""
from domains.islamic.scenarios._support import guide_observed, reply_observed, unchanged

CHECKS = {"guide_observed":guide_observed, "fault_clarified":reply_observed,
          "unchanged_service":unchanged}
