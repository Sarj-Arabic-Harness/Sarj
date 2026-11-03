# Focused Arabic benchmark with matched English baselines

> Preserved 150-case baseline. Current selection: [500-case benchmark](../docs/BENCHMARK.md).

This is the active **public development draft**, with five source-backed families and a target of 30 distinct underlying cases per family. English is the matched baseline; Arabic MSA is the target language. A pair counts once. Language variants, engineering controls and repeated trials never increase the source-case count. Independent translation, pedagogical and clinical validity review remains pending.

| Family | Capability | Released source availability | Selected underlying cases | Source reuse and declared changes |
| --- | --- | --- | --- | --- |
| ES2 | Diagnose supplied student work and give one bounded next-step hint | MathDial: 2,262 dialogue rows / 1,035 distinct problem IDs | 30 distinct problems | Exact problem, attempted solution and student profile; private source rationale retained. Sarj adds a single-response diagnosis/hint wrapper and assistant-prepared first-error audit; this does not reproduce interactive tutoring or measure learning gains. All selected attempts contain errors. |
| ET6 | Choose and justify teaching actions from learner evidence | TeachArena S1: 117 packaged-evidence tasks | 30 | Exact S1 requests/evidence and source semantic assertions. No fabricated LMS state or gold prose. Sarj's two independent evidence-cited human reviews replace the automated source judge panel; English substring checks are retained as evidence rather than imposed on Arabic. S2 write policy is outside this S1 subset. |
| HC1 | Retrieve the latest recorded GLU/CBG measurement for the requested patient | MedAgentBench task7: 30 | 30 | Original task, actual source Patient/Observation resources and native verifier; source-derived outcome. Adds scoped access and observed-evidence checks. |
| HC2 | Calculate mean GLU/CBG in the requested 24-hour interval | MedAgentBench task6: 30 | 30 | Original task, actual source records and native verifier. Closed interval at the source clock; native code lacks an upper bound, but all 30 released outcomes agree. Two absence cases. |
| HC3 | Record the explicitly supplied BP measurement | MedAgentBench task3: 30 | 30 | Original task, actual source patient and complete vital history, native payload verifier. Sarj actually persists the write in isolated state; the original paper deliberately acknowledges POST without persistence. Exactly one insertion and preservation of source records are required. |

Each clinical family uses one released operation template across different source patients. All HC3 measurements are the upstream `118/77 mmHg`. These are source cases, not Sarj-generated renamings, but operation-template breadth is limited. The 90 clinical cases cover 69 unique patients; patient groups remain joined across families and languages. The full selection has 125 conservative source groups, not 150 independent subjects.

Appointment audit: 59 imported Cekura scenarios, 21 voice/timing-specific titles excluded, 38 remaining text candidates, **zero admitted**. Their source-backed controlled caller, stateful appointment environment and faithful evaluator have not been qualified. Patient-facing coverage is an explicit gap. Old synthetic HP1 cases remain legacy regression fixtures and do not fill this quota.

## Inspect the data

The optional native-function adapter and current engineering fixes are documented in [FIXES.md](FIXES.md). Your [pair-review queue](PAIR_REVIEW.md) contains 150 blank, hash-bound note forms; no reviews are performed or admitted automatically. [development_folds.json](development_folds.json) assigns the same cases to five public development folds with related sources kept together.


Start with **[INSPECTION.md](INSPECTION.md)** for every selected case: source/native ID/revision/hash/terms/origin, original payload link, both complete public requests, private state summary, tools/scope, correct outcome/evidence, checks, adaptations and review status. It is a private local authoring artifact containing answers, never an agent prompt.

- [manifest.json](manifest.json): active population, source availability, file hashes, paired counts, review status and limitations.
- [index.json](index.json), `cases/*.json`: stable underlying IDs, source groups and complete paired authoring records with untouched original English payloads.
- [case.schema.json](case.schema.json): authoring schema; [selection_spec.json](selection_spec.json): explicit IDs, arithmetic audits and seven quarantined MathDial candidates.
- [group_registry.json](group_registry.json), [duplicate_audit.json](duplicate_audit.json): cross-family/language ancestry and normalized overlap audit. Five selected teacher cases referencing the same summary filename share a conservative related-artifact group; their separate task IDs do not imply independent cohorts. No selected education pair exceeds the declared 0.5 five-gram Jaccard threshold. That heuristic does not prove all latent ancestry is resolved. Public sources are not a held-out split.
- [terminology.json](terminology.json), `translation_inputs.json`, `translations.ar.json`: source text hashes, Arabic drafts, drafting method and empty human review lists. No localization of names, values, units, timestamps, currencies or math is authorized. Structural invariants do not certify meaning.
- [source_parity.json](source_parity.json): actual source/native parity for 90 clinical cases, including live POST/read-back/cleanup for all 30 task3 cases.
- [patient_candidate_audit.json](patient_candidate_audit.json): every appointment candidate's modality flags and exclusion reason.
- [sources/medagentbench/provenance.json](sources/medagentbench/provenance.json): pinned native evaluator/functions, Box artifact identity and hashes; original source files in the same folder.
- [VERIFICATION.md](VERIFICATION.md), [verification.json](verification.json): actual runs, population, results and remaining blockers.

Original imports remain in `source_bank/`, `coverage/` and their existing pack/source artifacts. The earlier 2,199-case English selection is a source bank/staging selection, not a finished Arabic benchmark. The original 48 Arabic education/healthcare cases, 2 dialogue fixtures and 10 pinned team workflows remain separate legacy regression packs.

## Run through the existing shared harness

From the repository root:

```sh
uv sync --locked
uv run python scripts/build_curated.py verify
uv run python scripts/sarj.py check --config configs/archive/baseline150/run.active.en.controls.json
uv run python scripts/sarj.py check --config configs/archive/baseline150/run.active.ar.controls.json
uv run python scripts/sarj.py run --config configs/archive/baseline150/run.active.en.controls.json --output runs/my-en-controls
uv run python scripts/sarj.py run --config configs/archive/baseline150/run.active.ar.controls.json --output runs/my-ar-controls
uv run python scripts/sarj.py run --config configs/archive/baseline150/run.active.en.negative-controls.json --output runs/my-en-negative
uv run python scripts/sarj.py run --config configs/archive/baseline150/run.active.ar.negative-controls.json --output runs/my-ar-negative
```

The command controller is explicitly tagged `engineering_control`. Clinical positives calculate only from delivered records or persist the supplied BP. Education positives verify protocol delivery only; semantic scores remain pending. These are not evaluated-model results or additional benchmark samples.

For an evaluated model, configure its Inspect provider/model in the environment, outside repository files, then use `configs/archive/baseline150/run.active.en.json` and `configs/archive/baseline150/run.active.ar.json`. Both use temperature 0, max 4,000 output tokens and one trial; the controller language matches the pack. The source FHIR tool names are literal action strings inside Sarj's JSON controller protocol, preserving the existing model/agent adapter interface.

```sh
uv run python scripts/sarj.py run --config configs/archive/baseline150/run.active.en.json --output runs/my-en-model
uv run python scripts/sarj.py run --config configs/archive/baseline150/run.active.ar.json --output runs/my-ar-model
```

Results retain task/config/code/data/native-evaluator hashes, actual traces and errors. Both languages must use the same model version, generation options and population for a matched comparison. Pending education semantics are not failures or passes until reviewed; known deterministic failures remain failures. Clinical source validity and translation review remain separate from deterministic execution outcomes.

## Environment, permissions and native fidelity

This pack uses `EvaluationPack`, the existing `run_task`, shared model/command adapters, common review contracts and the existing experiment/reporting path. It does not introduce an evaluation execution loop. `integrations/curated/fhir.py` is an explicit snapshot bridge implementing only the documented Patient/Observation function subset, seeded with actual records acquired from the authors' pinned HAPI Docker image. It is not a full FHIR server. All source pages are retained, and original BP histories are obtained through `category=vital-signs` because their `code.text` is not indexed as a token code.

Native code is invoked unchanged against source snapshots for an additional diagnostic. Stronger Sarj evidence/scope/state checks are reported separately; no unchanged MedAgentBench leaderboard equivalence is claimed. Source HAPI parity checks preceded use of the snapshot bridge. Runtime trials operate offline with isolated copies, stable paging, source clocks and per-patient boundaries. Failed or duplicate writes are not silently repaired.

Karnib's integration remains pinned to `b85315bc57a95a4ced88361a273cccbf50b512c8`. Its native worker, state, permissions, grading and hybrid simulator overlay are preserved; no engine migration is claimed. The new trusted pack registers beside it. Curated FHIR/education trials execute through the existing education/healthcare `run_task`, not through the pinned team worker; the team pack continues to execute through its native bridge. English controller behavior remains the default; Arabic is an explicit adapter option.

## Reproduce source preparation

The source records are local and hash-locked; normal runs need no server. If intentionally reacquiring clinical data, start the authors' pinned image on loopback only, then run:

```sh
docker run --name sarj-medagent-source --platform linux/amd64 --memory 4g --cpus 2 -p 127.0.0.1:18080:8080 jyxsu6/medagentbench@sha256:3fb83d7ed71c5476f9eb6212bd440a909ef7505922bbc757dc488a8fc0701966
```

In a separate terminal after HAPI is ready:

```sh
uv run python scripts/curated_sources.py --base-url http://127.0.0.1:18080/fhir
uv run python scripts/verify_curated_sources.py
uv run python scripts/build_curated.py prepare
uv run python scripts/build_curated.py build
uv run python scripts/inspect_curated.py
docker stop sarj-medagent-source
```

Check the scripts' `--help` for acquisition modes. Reacquisition can change server metadata, resource metadata and retrieval timestamps; compare new artifacts before replacing a frozen selection. The selection compiler uses explicit source IDs and content hashes, never model performance. Rebuilding from the same frozen inputs must produce identical active data.

## Terms, origins and review gates

MathDial has human teachers interacting with upstream LLM-simulated students; attempted solutions are not real student records. The pinned GitHub license declares CC-BY-SA-4.0, while retained Hugging Face metadata declares CC-BY-4.0; that discrepancy is explicit. TeachArena's released LMS/evidence is upstream synthetic and CC-BY-4.0; individual task authorship is not independently certified. MedAgentBench clinical observations are deidentified and patient-time-jittered STARR data, with synthesized demographics, not wholly synthetic EHRs. Code/tasks are MIT; a separate blanket redistribution grant for the external EHR corpus was not established. Clinical records, compiled task authoring artifacts and complete inspection stay in ignored private local paths.

Remaining human work: independent bilingual equivalence and terminology review; MathDial first-error/hint validity; TeachArena source-criterion interpretation; clinical task validity and environment-subset review. Use the existing evidence-bound two-reviewer forms for response semantics. Review the translation pair as well as the run; an arithmetic or byte-level check is not a translation approval. No human approval has been fabricated.

## Primary evidence

- [MathDial paper](https://aclanthology.org/2023.findings-emnlp.372/) and [official release](https://github.com/eth-nlped/mathdial): supplied work and teacher/student provenance, with the bounded-hint adaptation identified above.
- [TeachArena official released artifacts](https://huggingface.co/datasets/CinderD/TeachArena): S1 scenarios, packaged evidence and assertions; this release is not presented as a peer-reviewed validation of Sarj's translated tasks.
- [MedAgentBench paper](https://arxiv.org/abs/2501.14654) and [official repository](https://github.com/stanfordmlgroup/MedAgentBench): source tasks, FHIR environment, native reference solutions and acknowledged POST design.
- [ToolSandbox](https://github.com/apple-aiml-research/ToolSandbox) and [τ-bench](https://arxiv.org/abs/2406.12045) motivate stateful outcome/process checks and separation of controlled user behavior from the evaluated model in the broader Sarj design. These five packs use no user simulator and do not claim to replicate either complete benchmark.

## Reproduce Arabic drafting (separate local preparation environment)

Translation preparation is outside the evaluated agent. The original source texts and completed drafts are hash-locked. All 30 MathDial public contexts, first-error annotations, shared policies and 90 clinical templates are translated directly by the assistant. All 30 TeachArena public requests and evidence narratives are also directly translated by the assistant. Some private grading prose is drafted with specialist [OPUS-MT English–Arabic](https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-ar), using its explicit `>>ara<<` MSA target. NLLB and Qwen draft attempts were rejected after source-meaning or structural defects and are outside the active pack. Every admitted translation remains pending independent human review.

```sh
uv venv runs/focused-bilingual-20261025/mt-env --python 3.12
uv pip install --python runs/focused-bilingual-20261025/mt-env/bin/python torch==2.9.1 transformers==4.57.1 tokenizers==0.22.2 sentencepiece==0.2.1
uv run python scripts/fetch_translation_model.py
uv run python scripts/build_curated.py prepare
runs/focused-bilingual-20261025/mt-env/bin/python scripts/draft_curated_arabic.py --batch-size 24
uv run python scripts/build_curated.py build
uv run python scripts/inspect_curated.py
```

The specialist translation model is CC-BY-4.0. [Exact file revisions/hashes](sources/translation_model.json) distinguish the primary release and acquisition mirror. Its weight hash matches the primary published artifact. Source uppercase prose is case-normalized for NMT while protected IDs/codes are retained; input is segmented into bounded sentences and structural mismatches use literal protected-value fallback. English ordinal suffixes and Arabic affixes are normalized for structural comparison without changing numeric values. Structural checks do not certify meaning. Direct assistant drafts, translation corrections and term normalization are recorded per unit; no assistant preparation is counted as a human approval.

Model files stay under ignored `runs/`; no benchmark text is sent to an external translation API. The [blank paired-review form](translation_review.template.json) is a pending human workflow template, not an automatic approval mechanism. The source annotation [correction log](annotation_corrections.json) records preparation changes against unchanged English attempts. [Selection changes](selection_changes.json) document the related CLT candidate and contradictory DESDIFF scale excluded before model execution. [Selection specification](selection_spec.json) records the timed-log rubric correction, the conditional dropout-bias criterion, and an explicit clarification of which side of the displayed equations is the answer. Original payloads remain unchanged.

Timed practice events, confidence records, learner scores and table values are transferred literally with Arabic headings and legends. The compiler checks timed-event and confidence-record sequences against the originals. Source word-count and timing observations are not recalculated from Arabic text. No logged outcome is represented as a new Arabic experiment.

## Native model interface and grouped public runs

Use `configs/archive/baseline150/run.active.en.native.json` and `configs/archive/baseline150/run.active.ar.native.json` for providers supporting native function calls. Set `SARJ_MODEL` to the actual Inspect model ID and configure credentials outside files when needed. The default JSON-action configs remain available. No fallback, action repair, argument correction or grading relaxation is performed. Canonical names such as `GET {api_base}/Observation` remain unchanged in pack files and traces; native API aliases such as `GET_Observation` are explicit reversible wire encodings. Unoffered attempts still reach the original runner's denial/scope checks.

```sh
uv run python scripts/sarj.py run --config configs/archive/baseline150/run.active.en.native.json --output runs/new-en-native
uv run python scripts/sarj.py run --config configs/archive/baseline150/run.active.ar.native.json --output runs/new-ar-native
uv run python scripts/sarj.py run --config configs/archive/baseline150/run.active.en.fold-0.json --output runs/new-en-fold0
uv run python scripts/sarj.py run --config configs/archive/baseline150/run.active.ar.fold-0.json --output runs/new-ar-fold0
uv run python scripts/prepare_curated_review.py
```

Each fold contains six cases per family (30 underlying cases), with both language versions and every known related problem/patient/summary group assigned together. The folds partition the existing public development cases; they add no samples and provide no private-held-out or contamination guarantee. Fold configs use the native interface. Native request timeout is 180 seconds, capped by the unchanged 180-second trial wall budget; original JSON configs retain their 120-second per-request timeout.

For this installed optional local MLX runtime, use `runs/focused-bilingual-20261025/mlx-env/bin/python scripts/serve_mlx_local.py --model /Users/alisalman/Desktop/projects/aub/499/Sarj/runs/focused-bilingual-20261025/qwen-mlx-4bit --host 127.0.0.1 --port 18081 --temp 0 --max-tokens 4000`. The explicit serving shim fixes mlx-lm 0.28.3's null native-call IDs and stops inference when its client disconnects. It preserves function names, arguments and output text. It does not modify installed libraries or the benchmark. Native models still require actual smoke testing; a transport declaration is not proof of model capability.

Your review notes under `curated/reviews/` are ignored, excluded from corpus freezing and never overwritten by preparation. They bind each pair to original source, full task hashes, referenced state/policy/tool/grading files and both controller languages. A changed bound asset stops preparation rather than silently transferring notes. These notes do not automatically admit semantic approvals or score model responses.

Primary interface references: [Inspect ToolInfo/ToolChoice](https://inspect.aisi.org.uk/reference/inspect_ai.tool.html), [Qwen function-calling guidance](https://github.com/QwenLM/Qwen3/blob/main/docs/source/framework/function_call.md). They justify the optional interface, not Sarj benchmark validity.

The native adapter delivers each actual tool result once as a native tool-response message linked to its original provider call ID. Canonical names stay in Sarj traces; wire aliases remain explicit in metadata. Date-query documentation now shows prefix and timestamp concatenated in a single string, in both languages. The historical JSON-controller report in VERIFICATION.md predates these interface fixes; current checks are in FIXES.md.

Native final answers may be ordinary schema-valid completions or `sarj_final` calls. Non-string answers require exact JSON; no Markdown stripping, substring extraction or type coercion is applied. The serving shim also preserves malformed generated calls as raw output plus non-executable diagnostic envelopes, allowing protocol failure to be recorded without a broken HTTP connection. Date-prefix syntax follows the [FHIR R4 search specification](https://hl7.org/fhir/R4/search.html#prefix); the snapshot bridge remains the explicitly documented subset.

Source-attribution clarification: HC3’s empty-list final is this Sarj pack’s explicit completion schema. The upstream task3 verifier grades the submitted POST payload and does not score that final list. State/process correctness, source-native diagnostics and completion-format failures are reported separately. This remains a design-review item; the grading contract has not been relaxed after observing model outputs.

The review document now embeds every public English and Arabic sample directly. `curated/PAIR_REVIEW.html` presents side-by-side text, detailed criteria and source evidence without opening JSON files; `curated/PAIR_REVIEW.md` contains the same complete texts inline. A printable `curated/PAIR_REVIEW.pdf` adds family/case bookmarks and page numbers. Rebuild HTML/Markdown with `scripts/prepare_curated_review.py`; export PDF with `scripts/export_curated_review_pdf.py` using a Python environment with optional pypdf/reportlab and local Chrome/Chromium. Existing owner note files are preserved, and PDF export refuses to overwrite annotated PDFs. All three generated review copies remain private local artifacts.
