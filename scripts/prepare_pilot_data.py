"""Inspect/import the selected education/healthcare source cache, without models."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from integrations.pilot_data import DataPreparationError, export_data, inspect_data, prepare_data


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--selection", type=Path)
    parser.add_argument("--source-root", type=Path, help="Teammate checkout/cache with original relative paths")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--prepare", action="store_true", help="Import verified selected data and create the subset pack")
    mode.add_argument("--export", type=Path, help="Export verified data to a portable cache directory")
    args = parser.parse_args(argv)
    try:
        if args.export:
            report = export_data(args.root, args.export, args.selection, args.source_root)
        else:
            report = (prepare_data if args.prepare else inspect_data)(args.root, args.selection, args.source_root)
    except (DataPreparationError, OSError, KeyError, TypeError) as exc:
        print(json.dumps({"status": "data_error", "error": str(exc)}, ensure_ascii=False, indent=2))
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["status"] == "ready" else 2


if __name__ == "__main__":
    raise SystemExit(main())
