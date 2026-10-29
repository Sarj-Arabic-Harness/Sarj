#!/usr/bin/env python3
"""Verify every retained original and complete generated page/line source."""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from domains.government.scenarios.lb_identity_replacement.full_corpus import build


def verify():
    return build(write=False)


if __name__ == "__main__":
    print(json.dumps(verify(), ensure_ascii=False, indent=2))
