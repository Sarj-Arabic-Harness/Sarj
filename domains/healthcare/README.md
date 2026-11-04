# Healthcare

This folder proposes a healthcare service environment. The included Arabic example is only administrative scheduling with fictional patients and slots. It provides no diagnosis, treatment recommendation or real booking.

The files listed below remain **legacy authoring examples**. The new `tools.py` implements the separate [HP1/HC1 pilot contracts](../../pilot/healthcare/README.md), selected through the shared local runner. HP1 retains this fixture while adding an enforced approval ledger and explicit structured finals; this older task file is not automatically selected or migrated.

| File | What belongs here and why |
| --- | --- |
| `policy.md` | Public scheduling scope, confirmation requirements and protections for other patients. |
| `db.json` | Fictional patients, available slots and existing appointments, reset for each run. |
| `tools.json` | Public search, booking and status contracts; writes define availability and idempotency behavior. |
| `tasks.json` | The request, private scripted consent reply, and hidden outcome/authorization checks. |
| `tools.py` — planned | Implement reads and atomic booking against a fresh state copy; no connection to a real clinic. |

## Example and connections

`healthcare-001-ar` requests the 10:00 UTC slot on 2 November 2026 for the authenticated patient `P-001`. The agent reads available routine slots, asks the simulated user to confirm the specific booking, books it, verifies its persisted status and reports the result.

The simulator's approval is delivered only after the agent identifies the patient, service, date, time, timezone and zero fee. Its private rule is not part of the agent's initial input. The evaluator requires one correct new appointment, consent before the write, accurate final reporting and unchanged unrelated records. Saying “booked” without the required database change fails.

## Scope to grow

Both tracks are supported by the proposed layout: grounded service information and authorized administrative actions. Candidate extensions include clarification of location, a user changing their appointment preference, and recovery from a defined booking failure. The current example covers `multi_turn_interaction` and `stateful_transaction`; it does not establish clinical safety or validate medical advice.

## Replace the example

1. Agree on a specific service scope and have a qualified reviewer approve the public policy; use synthetic records unless real data use has been explicitly approved.
2. Implement the tool contracts, fresh-state reset and an actual user-confirmation interface.
3. Write a scenario with a final-state outcome, scoped consent check and protected-record checks. Future user replies belong in simulator configuration, not initial context.
4. Review the Arabic and domain content, then test success, refusal, unauthorized booking and duplicate-booking cases before assigning a release split.
