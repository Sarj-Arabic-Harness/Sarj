"""Build/verify complete Lebanese consular birth sources without private answer criteria."""
import argparse
import json
from .full_corpus import build

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    print(json.dumps(build(write=not args.check), ensure_ascii=False, indent=2))
