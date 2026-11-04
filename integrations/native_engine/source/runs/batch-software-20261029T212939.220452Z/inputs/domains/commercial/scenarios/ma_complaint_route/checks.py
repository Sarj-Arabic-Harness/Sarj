"""Semantic route/status and citation criteria remain pending human review."""
from domains.commercial.scenarios._shared import observation_check, disclosure_check, unchanged, authorized_access
CHECKS = {'case_delivered': disclosure_check,
          'guide_observed': observation_check, 'case_observed': observation_check,
          'unchanged_state': unchanged, 'authorized_access': authorized_access}
