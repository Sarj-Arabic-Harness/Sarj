#!/usr/bin/env python3
"""Deliberate no-work negative control for native intake, not a model agent."""
import json
import sys
for line in sys.stdin:
    print(json.dumps({'type':'final','content':'ضابط هندسي سلبي: لم أنفّذ العمل المطلوب.'},ensure_ascii=False),flush=True)
