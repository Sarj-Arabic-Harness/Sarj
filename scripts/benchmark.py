#!/usr/bin/env python3
"""Inspect, validate and run the Sarj education and healthcare development corpus."""
from pathlib import Path
import argparse
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in {"validate", "freeze", "inspect"}:
        from scripts.benchmark_data import validate_corpus, freeze, inspection
        parser = argparse.ArgumentParser(description=__doc__)
        parser.add_argument("command", choices=("validate", "freeze", "inspect"))
        parser.add_argument("--no-manifest", action="store_true")
        args = parser.parse_args(argv)
        if args.command == "inspect":
            result = inspection(ROOT)
        elif args.command == "freeze":
            result = freeze(ROOT)
        else:
            result = validate_corpus(ROOT, check_manifest=not args.no_manifest)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    from scripts.pilot import main as run_main
    return run_main(argv, corpus="benchmark")


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, KeyError, OSError) as exc:
        raise SystemExit("Benchmark error: " + str(exc)) from exc
