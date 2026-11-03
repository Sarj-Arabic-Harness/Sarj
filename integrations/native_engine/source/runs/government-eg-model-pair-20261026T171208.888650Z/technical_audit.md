# Technical audit of the Egyptian API pair

All assertions in `audit_pair.py` passed against the actual retained episodes. The script makes no API calls or semantic judgments.

- All 87 input hashes match the prespecified plan, both episode snapshots and current frozen inputs at commit 2a272009c14f6bc57bf52c146e75ac6e843cb1cc.
- Both first requests match their saved previews and are identical outside tool-interface documentation.
- Every cumulative API input reconstructs exactly from actual previous provider outputs, runtime tool observations and the delivered user message. No reference answer or future correction appears initially.
- The correction first enters API call 5, after call 4's successful revision 1 save receipt, in each episode. Exactly one update is delivered.
- Both stores begin empty, end at revision 2 and preserve the birth-section bytes. Actual drafts are exported separately.
- The exact-input verifier passes for both episodes. Six deterministic checks pass in each; human templates remain unfilled and formal success remains null.
- Requested and returned models are gpt-6-astra. Both use 4096 maximum output tokens, 45-second request timeout, no reasoning override and the original 180-second task budget. No retry, substitution or changed criterion occurred.

The comparison contains provider usage and record digests. Neither condition encountered a tool or infrastructure error, so this pair does not exercise live recovery. Model failure would be a legitimate outcome; the observed pair has no identified automatic failure. See separately labelled AI content inspection for provisional semantic observations.
