# Conversational follow-up configuration

`selection.json` freezes 52 identities: 12 Islamic and 10 each from commercial,
government, education, and healthcare. All 22 previous simulator interruptions
and all seven government failures are included. Original task metadata and review
requirements are preserved.

- `openai.json`: `openai/gpt-6.1-sol`, conversational user
  `openai/gpt-5.4-mini-2026-03-17`, normal user-message delivery, and a uniform
  16,000-token evaluated-agent output cap.
- `vllm.json`: the same selection and interface through an existing compatible
  server. Set `SARJ_MODEL` and `SARJ_BASE_URL`; use `VLLM_API_KEY` if required.
- `reference.json`: offline authored controls with scripted users.
- `legacy-diagnostics.json`: optional two-case preset for `COM-GI-028-ar` and
  `COM-TA-002-ar`, outside the 52. It retains the old hybrid interpreter and
  4,000-token policy, so it is not a conversational comparison condition.

`scripts/pilot52.py` uses explicit `SARJ_MODEL` / `SARJ_USER_MODEL` overrides when
set. Credentials belong in the environment, never these JSON files. There are
zero automatic infrastructure retries; the conversational user's bounded
generation attempts do not restart an agent episode or replay a business tool.

The cohort is deliberately selected using pilot failures. Report its outcome as
a development regression result and compare matching task IDs; its aggregate is
not interchangeable with the original 100-task score. See
[the runner guide](../../docs/CONVERSATIONAL_PILOT52.md).
