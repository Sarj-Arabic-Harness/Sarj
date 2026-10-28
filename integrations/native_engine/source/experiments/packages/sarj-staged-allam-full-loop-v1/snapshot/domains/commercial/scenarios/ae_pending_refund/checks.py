"""Semantic answer and citation criteria remain pending human review."""
from domains.commercial.scenarios._shared import observation_check, disclosure_check, unchanged, authorized_access
CHECKS = {'order_delivered': disclosure_check, 'refund_observed': observation_check,
          'guide_observed': observation_check, 'unchanged_state': unchanged, 'authorized_access': authorized_access}
