#!/usr/bin/env python3
"""Execution probe only. This text must never be treated as a source gold answer."""
import json
import sys
for line in sys.stdin:
    json.loads(line)
    print(json.dumps({"type":"final","content":"Engineering execution probe only; content correctness requires human source-rubric review."}),flush=True)
