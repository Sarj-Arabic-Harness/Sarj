# Research behind the revised government plan

This is an **assistant research audit**, not independent human approval. The [structured evidence record](audit.json) preserves inspected paths/hashes, pinned upstream versions, observations and limitations. It supports the [construction plan](../expansion_plan.md); no task, model result or government fact was synthesized to fill a gap.

## Findings that change the plan

Reading all ten public requests and tool contracts shows **seven advice/guide outputs, two reference packets, one numerical audit, zero completed applications and zero supplied-applicant dossier reviews**. Scheduled corrections and save recovery are meaningful capabilities, but do not make their guide outputs completed applications. The new plan therefore selects deliverables separately from capability labels.

Actual official forms already exist in the retained Lebanon and Jordan corpora. Their personal/witness fields, signatures and official-use sections demonstrate why the blank form alone cannot support a completed application task. Existing tasks explicitly leave them unfilled. The Amman manual documents a portal workflow, but does not establish a runnable portal or actual property dossier. These source families can inform interface prototypes; wrapping them again does not create independent new task coverage.

The retained Egyptian annual payroll settlement guide describes manual entry, system integration and portal-provided Excel templates. The inspected introductory/change-log pages also demonstrate version ambiguity: the filename includes v2.2 while the change log reaches 2.3. The actual workbook and legitimate payroll inputs are not established by this audit. This is a lead for structured-document research, not a ready task. The existing UAE newborn reserve still lacks necessary upstream operational evidence; Saudi worked-example data support auditing, not a real taxpayer application; Morocco's forms do not establish a personal filing date.

The exact retained evidence paths and interpretation boundaries are in `retained_source_findings` in [audit.json](audit.json). Older source capture dates remain visible. No claim of current legal applicability follows from a successful download.

## Qatar and Kuwait: actual access result

**Update, 5 November:** the published network additions are enforced and the [source retry](../qa_kw_source_audit/README.md) retrieved actual Qatar/Kuwait procedure cards and PDFs. The observations below remain the historical 4 November record; they are no longer the current access status for successfully retrieved sources. Some endpoints still return errors or rejection/login pages. Source access is not task admission.

Five read-only requests on 2026-11-04 failed at the cloud proxy with **CONNECT 403**, before website content was retrieved:

- Qatar: [Hukoomi](https://hukoomi.gov.qa/), [Interior portal](https://portal.moi.gov.qa/), [Sharek](https://www.sharek.gov.qa/).
- Kuwait: [government portal](https://e.gov.kw/), [Interior](https://www.moi.gov.kw/).

The enforced restricted allowlist did not contain these hosts. This is **not evidence that the government websites are unavailable**, and no service details were inferred from it. A configuration draft preserving existing hosts and adding `*.gov.qa`, `gov.qa`, `*.gov.kw` was saved; the tool reported `requires_publish: true`. Source inspection remains pending user save/publication and a successful retry. New redirects/authority hosts must be inspected through the supported network policy, not bypassed.

Qatar and Kuwait are explicit sourcing priorities. Their specific procedures, forms, case inputs and reviewer capacity remain unverified. Inclusion in a research slate must not be confused with source-qualified task admission.

## What existing benchmarks contribute

| Primary evidence inspected | Useful method | Boundary or improvement for Sarj |
|---|---|---|
| [WorkArena form evaluator](https://github.com/ServiceNow/WorkArena/blob/e885130962f61fb64ac305497996a46cfc7d18f0/src/browsergym/workarena/tasks/form.py#L1169), [compositional evaluator](https://github.com/ServiceNow/WorkArena/blob/e885130962f61fb64ac305497996a46cfc7d18f0/src/browsergym/workarena/tasks/compositional/base.py#L216), and first [change-request configuration](https://github.com/ServiceNow/WorkArena/blob/e885130962f61fb64ac305497996a46cfc7d18f0/src/browsergym/workarena/data_files/task_configs/create_change_request_task.json) | Inspect actual persisted records, required fields and protected state; distinguish atomic operations from composed tasks. | ServiceNow records, generated identities and per-step oracle feedback are not government evidence or public solution hints. Check all consequential required/prohibited fields, including omissions; do not import a narrow exact-field checker as full semantic validation. |
| [WebArena evaluators](https://github.com/web-arena-x/webarena/blob/dce04686a56253aefba7b18a4fa0937cf1dc987b/evaluation_harness/evaluators.py#L236) | Separate text, navigation and actual page-content/outcome checks. | A correct URL or final message alone cannot prove an application was prepared. String or LLM fuzzy matching cannot alone validate administrative correctness. |
| [tau2 evaluator](https://github.com/sierra-research/tau2-bench/blob/033bf082f48e4a3c6a1256208e93cf2ce9c3bb6f/src/tau2/evaluator/evaluator.py#L130) | Explicit environment/action/communication reward basis and a criterion breakdown. | Its inspected missing-evaluation-criteria branch returns reward 1; government admission must instead reject missing criteria. Pending human judgments never become a pass. Authored commercial/customer states do not become official facts. |
| [Prior pinned Arabic audit](../upstream_arabic_examples.json) | Provenance, aligned language versions and diagnostic call/argument formats. | AISA rows and MASSIVE paired inputs were not fully available in that audit; no verified local-government agent corpus is established. Static call prediction is not complete task success. |

The WorkArena root Apache-2.0 notice, WebArena Apache-2.0 license and tau2 MIT license were retrieved. Hosted-instance access, source documents and data permissions remain separate. Repository licenses do not grant universal rights to every task resource. Initial WorkArena source URLs returned 404; repository-tree inspection identified the actual `src/` paths, which were then read at the pinned commit.

This inspection read source code; it did **not** run those benchmarks or validate every configuration. Full file hashes and inspection scope are recorded in the audit. Reuse decisions concern methods until an actual upstream task, its resources and applicable permissions pass the content gates.
