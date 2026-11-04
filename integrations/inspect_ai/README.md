# Native Inspect execution

`sarj.py` exposes the task `sarj`. It uses the same pack registry, trial loop and graders as `scripts/sarj.py`. Inspect owns model execution, epochs and its native `.eval` logs. Private Sarj records remain host-only sample store/score metadata; only public views enter evaluated-model requests.

```sh
uv run inspect eval integrations/inspect_ai/sarj.py \
  -T pack=education -T family=ES2 --model "$SARJ_MODEL" \
  --epochs 3 --max-retries 0 --log-dir runs/inspect
```

The `dialogue-smoke` pack supports `-T user_mode=scripted`, `hybrid` or `llm`. Model-based modes require a separate explicit `--model-role user_simulator=PROVIDER/MODEL`. HP1 retains its trusted scripted consent controller. The JSON-action controller does not claim native function-calling evaluation. Strict results stay unscored in Inspect while required human criteria remain pending; the underlying checks and review form are retained in score metadata.

`team-reviewed` also supports `-T user_mode=hybrid` with the separate user model role and the trusted plugin `-T plugins=integrations.team_engine.bridge:register`. Its user role must use OpenAI's official endpoint. The native controlled hybrid interpreter runs in the isolated team worker; its model calls and usage appear in Sarj's simulator record, outside Inspect's model-call event log. Free-form `llm` mode is rejected for this pack.
