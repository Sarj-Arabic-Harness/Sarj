"""Isolated regression tests against the real pinned controller and validators."""
from pathlib import Path
import subprocess
import sys
import unittest
from integrations.team_engine.bridge import snapshot
from runtime.packs import ROOT


class SimulatorOverlayTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.native_root=snapshot(ROOT)[0]


def check(name):
    def test(self):
        result=subprocess.run([sys.executable,str(Path(__file__).with_name("native_simulator_checks.py")),str(self.native_root),name],
                              text=True,capture_output=True,timeout=15)
        self.assertEqual(result.returncode,0,result.stdout+result.stderr)
    return test


for name in ("test_value_source_pair_preserves_preceding_terms", "test_user_text_cannot_supply_financial_disclosures",
             "test_reference_negation_is_supported_without_timing_inference",
             "test_line_recovery_requires_a_literal_visible_identifier",
             "test_identity_classifier_can_only_remove_authority", "test_actual_submission_is_not_reclassified_as_identity",
             "test_identity_label_cannot_override_explicit_submission_wording",
             "test_pipeline_combines_only_matching_source_bound_status_and_accounts_both_calls",
             "test_timing_alone_cannot_become_an_explicit_status_disclosure",
             "test_status_from_another_operation_does_not_fill_current_terms", "test_explicit_conflicting_status_is_never_overwritten",
             "test_binding_without_source_is_rejected", "test_unknown_terms_are_not_filled_and_stale_terms_stay_blocked",
             "test_repeated_identity_is_idempotent_and_receipt_replay_matches", "test_repeated_identity_never_authorizes_submission",
             "test_private_requests_cannot_reuse_name_disclosure"):
    setattr(SimulatorOverlayTests,name,check(name))
