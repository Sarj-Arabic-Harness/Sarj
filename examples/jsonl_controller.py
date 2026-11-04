#!/usr/bin/env python3
"""Process-protocol demonstration; no model, gold answers or private state."""
import json
import sys


for line in sys.stdin:
    view = json.loads(line)["public_view"]
    delivered_questions = sum(m["role"] == "assistant" for m in view["conversation"])
    if delivered_questions == 0:
        action = {"type": "ask_user", "question": "كم دقيقة تستطيع تخصيصها للدراسة يوميًا؟"}
    elif delivered_questions == 1:
        action = {"type": "ask_user", "question": "ما طريقة التدريب التي تفضلها؟"}
    else:
        action = {"type": "final", "content": "خصص الوقت اليومي الذي ذكرته للتدريب بالطريقة التي تفضلها. ابدأ بفكرة واحدة ثم راجع ما وجدته صعبًا في نهاية الجلسة."}
    print(json.dumps(action, ensure_ascii=False), flush=True)
