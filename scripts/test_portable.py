#!/usr/bin/env python3
"""Offline portable-runner suite. No model credentials or paid calls required."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tests")]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path, default=ROOT / "runs/portable-software-tests.json")
    parser.add_argument("--full-pilot", action="store_true",
                        help="Also execute all 40 source-backed controls; requires the verified data bundle")
    args = parser.parse_args()
    from scripts.prepare_offline_deps import prepare_offline_deps
    prepare_offline_deps(ROOT)
    modules = ["test_runtime", "test_framework", "test_evaluation", "test_model_transport",
               "test_native_tools.NativeWireTests", "test_native_tools.ServingCompatibility",
               "test_native_tools.TrialBudgetClassification",
               "test_runtime_sessions.LearnerContractTests", "test_portable_runtime",
               "test_pilot_curation", "test_pilot_curation_interpreter", "test_pilot_native",
               "test_pilot_data", "test_pilot_government"]
    if (ROOT / "tests/test_pilot_cli.py").exists(): modules.append("test_pilot_cli")
    if (ROOT / "tests/test_pilot_native_transport.py").exists(): modules.append("test_pilot_native_transport")
    if (ROOT / "tests/test_pilot_notebook.py").exists(): modules.append("test_pilot_notebook")
    if (ROOT / "tests/test_offline_deps.py").exists(): modules.append("test_offline_deps")
    modules.extend(["test_telemetry", "test_telemetry_runtime"])
    if (ROOT / "tests/test_pilot_run_audit.py").exists():
        modules.append("test_pilot_run_audit")
    for name in ("test_conversational_user", "test_curation_conversational", "test_core_conversational",
                 "test_conversational_wire", "test_pilot52"):
        if (ROOT / "tests" / (name + ".py")).exists():
            modules.append(name)
    if args.full_pilot:
        modules.append("test_pilot_data_controls")
    suite = unittest.TestSuite(unittest.defaultTestLoader.loadTestsFromName(name) for name in modules)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    report = {"created_at": datetime.now(timezone.utc).isoformat(), "tests": result.testsRun,
              "successful": result.wasSuccessful(), "failures": [test.id() for test, _ in result.failures],
              "errors": [test.id() for test, _ in result.errors], "skipped": result.skipped,
              "failure_details": [{"test": test.id(), "traceback": detail} for test, detail in result.failures],
              "error_details": [{"test": test.id(), "traceback": detail} for test, detail in result.errors],
              "scope": modules, "full_pilot_requested": args.full_pilot, "paid_model_calls": 0,
              "note": "Software and authored/mock controls only. Not model performance or content review. Historical full-corpus/cache-dependent tests are outside this selected-pilot suite."}
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print("Report:", args.report)
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__": raise SystemExit(main())
