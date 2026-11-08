# Tasks81–90 execution evidence

This directory retains authored mocked controls, a prospective hash-bound campaign plan, all actual initial AR/EN Bedrock episodes and at most one unchanged repeat of each non-final or automatically failing condition. No human grade or legal/source approval is implied.

`plan.json` records frozen inputs and settings before inference; `execution_progress.json` and `execution_summary.json` record actual outcomes. Each model episode contains exact native `api_calls/`, `record.json`, `inputs/`, `manifest.json`, actual saved artifacts, `api_walkthrough.md`, literal `final_answer.md` and blank human-review material. `software/` contains explicitly authored controls, never model results.

Driver paths resolve from this directory. Reproduction should use a new output directory and the frozen commit; do not overwrite retained evidence.

The public JSON formats for Tasks87–90 are subsequently clarified in `docs/government/batch09_contract.md`; this directory preserves the original requests and evaluations. Task82 Arabic includes a local request-size rejection, explained alongside its exact evidence.
