#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
exec python3 -B scripts/serve_results_viewer.py --port 0 --open
