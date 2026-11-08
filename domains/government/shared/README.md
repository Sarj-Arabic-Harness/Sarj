# Shared government utilities

These modules remove repeated infrastructure across the government task packages. They
do not hold administrative facts or choose which answer should pass.

| Module | Responsibility |
|---|---|
| [conditions.py](conditions.py) | Compare Arabic/English catalogs, description coverage, executable schemas and error translations. Task modules keep their own identities, allowed tools, resource bindings and metadata. |
| [grading.py](grading.py) | Verify retained/current input hashes and safe paths; validate supplied human-review identity/digest; run the common grading CLI without overwriting results. Task graders retain source/condition/artifact verification. |

The helpers are included in each strict grader's required input snapshot. Moving
a check into this directory must not remove it from captured dependencies.
Software exporters reuse their grader's input list so the two cannot silently
drift. No helper fabricates ratings or treats AI/fixture labels as human review.

Source-specific HTML/PDF verification remains in each package: different DOM
categories, table layouts and visual transcriptions cannot safely be flattened
into one generic verification rule. The generic document tools and inquiry checks
are already shared in the common runtime/evaluator.

Tasks 11–20 and 22–30 use [workspace.py](workspace.py), [workspace_checks.py](workspace_checks.py), [workspace_conditions.py](workspace_conditions.py) and [workspace_snapshot.py](workspace_snapshot.py). The shared bilingual catalogs expose generic document reads, workbook inspection and actual immutable bundles. No tool reads private expected results. Dependencies: [pinned versions](../../../configs/government-workspace-requirements.txt).

## Opt-in interactive workspace

`interactive_workspace.py` extends the actual local bundle store for the declared browser or handoff tasks. `browser_replay.py` renders exact retained HTML with system Chromium and verifies original downloads; no source/menu answer selection, live backend or arbitrary filesystem/network tool is added. Install the pinned dependencies in `configs/government-workspace-requirements.txt` and system Chromium (`SARJ_CHROMIUM_PATH` may identify its executable). The pilot records the engine version.

`interactive_conditions.py` validates each task-local Arabic/English catalog against the same structure. `interactive_checks.py` replays navigation and verifies native session boundaries and latest-file recovery. The native API runner resets conversation history on the declared handoff; persistent state is limited to the existing local files. Finite task-owner preferences arrive through declared `ask_user` events, not an LLM user simulator. `scripts/run_government_interactive_software.py` exercises these paths through an explicitly mocked API; it makes no hosted model calls.

## Form workspace

`form_workspace.py` provides opt-in case reading, full PDF geometry/widget inspection and incremental PDF drafts through the same atomic bundle operation. `form_conditions.py` binds paired descriptions; `form_checks.py` privately verifies actual saved fields, correction stages, original structure and reread. Native Arabic appearances use the [retained DejaVu font](fonts/README.md). No PDF scripts are executed. Case files are explicitly fictional and separately hash-bound; authentic official source bytes remain unchanged. These tools are exposed only by the task-local form catalogs.

## Case workspace

`case_workspace.py` composes form drafting and interactive features for Tasks81–90. `browser_forms.py` edits observed native DOM controls from authentic retained HTML; the entire control set is visible, with no private answer mapping. Exports contain inert HTML and a derived field snapshot, bound to the original and saved HTML hashes. No government submission/backend is simulated. `case_checks.py` checks every PDF in a packet or the actual browser fields across stages. `case_conditions.py` binds equivalent bilingual catalogs. Finite clarification can supply explicitly fictional missing facts; only the declared handoff resets the native conversation while preserving actual files. `scripts/run_government_case_software.py` runs authored mocked controls; semantic/source review remains separate.

## Case-file workspace

Tasks91–100 opt into `case_files_workspace.py`: hash-bound read-only fictional JSON/CSV/PDF files, complete received-PDF inspection, whole-page OCR coordinates for scanned originals, and a bounded Decimal calculator where declared. `case_files_checks.py` requires observation of the supplied files and extends the existing replay checks. Reading the redundant `read_case` summary is optional in this profile. Native original checkbox and radio-button states are supported here; older form profiles keep their previous behavior. `case_files_conditions.py` binds matched Arabic/English catalogs. Private references and expected field maps remain inaccessible to these tools. See the [batch design](../../../docs/government/batch10.md) for source/case provenance and capability boundaries.
