# Task 1 software validation

Validated on **29 October 2026** on `government-domain`. Task 1 (`GOV-GI-LB-001-ar`) exposes complete retained document text and model-selected page/line citations. These recorded checks made **zero live API calls** and supply no human approval. Earlier selected-passage experiments are unchanged and do not test the current full-document interface.

| Check | Result |
| --- | --- |
| Full regression suite | **589 tests passed**, zero failures/errors. |
| Construction/link validation | Passed, zero errors. |
| Complete corpus rebuild | Reproducible: four documents, seven pages, 557 lines; all five PDF pages and 27 HTML tables represented. |
| Final frozen software replay | **18 authored cases in each language; all 36 passed**, with unchanged inputs. |
| Evidence selection | Arbitrary observed spans, unrelated navigation/service text and search-only evidence are accepted structurally. Private reference locations do not constrain citations. |
| Citation timing/integrity | Unread ranges, forged results, omitted returned lines and citations preceding observation are rejected; combined read windows are accepted. |
| Semantic separation | A valid address with an unsupported answer remains a semantic failure under explicit fixture labels. No automatic entailment claim is made. |
| Other task/API bindings | Existing Egypt, UAE and Lebanese identity-replacement tests pass with their original tool sets. |
| Preservation | All 4,743 previously archived files retain their original SHA-256. Six new development software directories are retained separately. |

Final evidence: [Arabic summary](../../../../runs/government-software-ar-20261029T122735.992005Z/summary.json), [English summary](../../../../runs/government-software-en-20261029T122809.595965Z/summary.json), and [machine-readable validation](complete_document_validation.json). Each replay retains complete inputs, per-case traces, authored fixture judgments and pending-review evaluations. Fixture judgments test plumbing; they are neither human judgments nor model results.

All six local development replay attempts are preserved in the [review archive](../../review_archive.json). One [intermediate Arabic attempt](../../../../runs/government-software-ar-20261029T122621.479239Z/summary.json) correctly failed its input-stability check because source-package documentation was being corrected during execution. Its case assertions passed, but its aggregate result remains false and must not be treated as frozen validation. After documentation was finished, the final pair above passed with stable inputs. Earlier pre-final snapshots remain historical software evidence; do not grade them using changed working files.

The documented reproduction command is `python3 -m domains.government.scenarios.lb_civil_extract_inquiry.build_full_corpus --check`. The complete suite command is `python3 -m unittest discover -s tests -v`; the authored replay command is `python3 scripts/run_government_software.py`. Complete retained inputs allow historical reconstruction; source hashes and the current code must match before strict grading.

Independent PDF transcription, administrative scope, Arabic/tool-language equivalence and semantic model review remain pending. Linked media and unreadable illustration regions are explicit corpus limitations. This remains a four-document text-retrieval development task, not open-web or visual-document competence. The subsequent [fresh Arabic/English API pilot](../../task1_live_pilot_01.md) is now complete and recorded separately from these software results. See the [revision rationale](../../task1_design.md) and [evaluation protocol](../../../../domains/government/scenarios/lb_civil_extract_inquiry/evaluation_protocol.md).
