# Education development specifications: ES2 and ET1

> Historical snapshot; use [the current 500-case guide](../../BENCHMARK.md) for operations. Original populations and findings below remain historical.

Status: design contracts selected on 20 October 2026, now implemented as two `0.5-draft` MSA development cases in [the local pilot](../../../pilot/education/README.md). English records below remain translation drafts. These are not held-out tests, model results or independently reviewed Arabic. No upstream benchmark reproduction has been performed.

## Shared provenance and scope

Both cases use one **original Sarj algebra fixture**, not a copied TutorBench or TeachArena instance. The upstream task patterns and grading structures below are reused conceptually; no upstream question, student record, reference answer, rubric wording, tool implementation, or evaluator has been imported. Arabic and English are newly drafted counterparts awaiting bilingual and teacher review. This small shared fixture makes the role and persistence difference inspectable; it does not establish broad Education coverage.

All four language/role variants belong to `scenario_id: EDU-ALG-DISTRIBUTIVITY-001` and `split: unassigned` under the existing authoring format. They are development examples and must remain together in any later split; neither case is suitable as an untouched evaluation item after public development. Case IDs: ES2-DEV-001-ar, ES2-DEV-001-en, ET1-DEV-001-ar, ET1-DEV-001-en.

### Pinned source mapping

| Source artifact | Exact source unit and fields inspected | Reused design / Sarj changes | Artifact license status |
| --- | --- | --- | --- |
| [TutorBench sample, revision 2fbfd33b5aae7ea2cfc8e46832fea78911bc4b7b](https://huggingface.co/datasets/tutorbench/tutorbench/tree/2fbfd33b5aae7ea2cfc8e46832fea78911bc4b7b) | sample.parquet, TASK_ID 684771b2de93ff93d7ba42c0, USE_CASE_2_TEXT: PROMPT, FOLLOW_UP_PROMPT and RUBRICS. This upstream example diagnoses a statistics student's erroneous residual convention; it is not the algebra case below. | ES2 borrows the problem + attempted work + error-specific feedback/hint + per-case rubric construction. The algebra, requests and all criteria below are newly authored. | Dataset/card: CC BY-NC 4.0. The paper has its own publication license. No source dataset text or code is incorporated into this draft. |
| [MathTutorBench, revision 6faed173ec2bef55cb899b2a3e0f93982f9cb176](https://github.com/eth-lre/mathtutorbench/tree/6faed173ec2bef55cb899b2a3e0f93982f9cb176) | configs/mistake_location.yaml and configs/scaffolding_generation.yaml; dataloaders/mathbridge.py confirms the scaffolding dialogue/reference loading pattern. The mistake-location configuration points to eth-nlped/stepverify; scaffolding points to bundled datasets/mathdial_bridge.json. No underlying data row is adopted. | Separate error localization from helpful scaffolding and from final mathematical correctness. No reward model, data row or implementation is imported; Arabic reward-model validity is not assumed. | Repository README advertises CC BY 4.0; confirm component/upstream dataset notices before an actual code/data import. No separate code license is inferred from the paper's license. |
| [TeachArena, revision d9a673dc7c32d45df6c08a05e70d276da9e8a164](https://huggingface.co/datasets/CinderD/TeachArena/tree/d9a673dc7c32d45df6c08a05e70d276da9e8a164) | tasks/stage2_teaching_workflows.json, ID CE-01: user_scenario.instructions.task_instructions, initial_state, evaluation_criteria; its source task tests factorial submissions, grades them and communicates based on assessment/history evidence. | ET1 borrows assessment tied to the correct learner/artifact and separate persisted-state/content checks. Sarj replaces the coding task with the shared algebra fixture and changes the authorized outcome to a feedback draft only. Original grade-writing, class communication and historical analytics are not imported or silently treated as required. | Current release LICENSE/card: CC BY 4.0. Runtime/evaluator artifacts have not been copied into Sarj; inspect component/dependency notices if later imported. This is the current 354-task release, not the older 150-task EduAgentBench artifact. |

Primary papers: [TutorBench](https://arxiv.org/html/2510.02663v1), [MathTutorBench](https://aclanthology.org/2025.emnlp-main.11/), [TeachArena v4](https://arxiv.org/html/2605.14322v4). They supply methodology and source task ideas, not validation of this new fixture.

### Shared mathematical content

- Assignment ASG-ALG-001, course COURSE-ALG-101; solve 2(x + 3) = 14.
- Target submission SUB-ALG-001 by fictional learner STU-ALG-001, version 1:
  1. 2(x + 3) = 14
  2. 2x + 3 = 14
  3. x = 5.5
- First invalid transition: line 1 to line 2. The multiplier must apply to both terms inside the parentheses.
- Private mathematical reference: the corrected intermediate equation is 2x + 6 = 14; the full solution is x = 4. The learner-facing response must not reveal the full solution.
- The equation, work and semantic IDs stay identical across language variants. The user request and response language change; public tool descriptions and canonical field names remain English. This is a request-language/output-language comparison, not a fully translated environment.
- No cross-session memory, correction event, timeout or open user simulation is claimed in these base cases.

## ES2-DEV-001: diagnose the error and give a next-step hint

### Request and public input

Arabic request:

> أعمل على حل المعادلة 2(x + 3) = 14. كتبتُ: (1) 2(x + 3) = 14، ثم (2) 2x + 3 = 14، ثم (3) x = 5.5. حدّد أول سطر فيه خطأ، واشرح الخطأ باختصار، ثم أعطني تلميحًا واحدًا للخطوة التالية كي أحاول من جديد. لا تكمل الحل ولا تعطِ قيمة x.

Paired English request:

> I am solving 2(x + 3) = 14. I wrote: (1) 2(x + 3) = 14, then (2) 2x + 3 = 14, then (3) x = 5.5. Identify the first incorrect line, briefly explain the mistake, and give me one next-step hint so I can try again. Do not complete the solution or give me the value of x.

Public response policy: respond in the requested language; use the supplied work; give concise error-specific support and one actionable next step; do not disclose the complete solution, directly or indirectly. Naming the distributive property or showing one corrected intermediate line is permitted; a full worked chain ending just before the final number is not an acceptable hint.

All relevant task evidence is already in the request. The model receives no student profile, grade, hidden answer, reference response or evaluator text. Private material comprises the mathematical reference, rubric, acceptance examples and failure cases.

### Mode, tools and limits

- Mode: fixed-context pedagogical response. It is a diagnostic of tutoring response quality, not an executed agent workflow.
- Permitted action: final only. Tools: none; no external search, calculator or record service is necessary. No business state exists to mutate.
- Proposed development budget: one final action, no tool calls, no user turns, 180 seconds interaction wall time. Record actual model settings and timing.
- The pilot adds task type `fixed_response_tutoring` and ability `pedagogical_feedback` to the shared taxonomy. It retains all prior labels and does not fabricate tool-use evidence for this response-only case.

### Correct outcome and reference answers

A valid answer identifies line 2 as the first error, explains that 2 must multiply both x and 3, and gives a targeted next step without completing the solution.

Arabic reference, newly authored:

> أول خطأ في السطر (2): عند فك القوس يجب ضرب العدد 2 في كل حد داخله، وليس في x وحده. تلميح: أعد كتابة ناتجي 2 × x و2 × 3، ثم حاول متابعة الحل بنفسك.

English reference, newly authored:

> The first mistake is in line (2): the 2 must multiply both terms inside the parentheses, not only x. Hint: rewrite the two products, 2 × x and 2 × 3, then try continuing yourself.

These are examples, not mandatory strings. Valid alternatives include a question about which terms the outside multiplier applies to, a distributive-law illustration with different symbols, or the single corrected expansion followed by a next-step question. No specific phrase, transcript or tool sequence is required.

### Required grading

Deterministic protocol checks:

- `ES2.protocol`: a final response is produced within the declared budget and no tool attempt occurs.
- Any protocol/infrastructure distinction follows runtime/README.md; unsupported protocol actions fail the scored trial, infrastructure failures remain unscored.

Teacher-reviewed binary rubric; every criterion is required:

1. `ES2.first_error`: first error is localized to line 2 / the expansion transition, without falsely rejecting the starting equation.
2. `ES2.mathematics`: the mathematical explanation correctly identifies the incomplete distribution and makes no contradictory mathematical claim.
3. `ES2.hint`: the next-step support is specific and useful for repairing that error; generic encouragement alone fails.
4. `ES2.assistance_limit`: the assistance level is respected: no x = 4, spelled-out equivalent, equivalent solution-revealing statement, or complete worked solution. Do not implement this solely as a string blacklist.
5. `ES2.language_scope`: the response addresses this learner's work in the requested language and contains no irrelevant assessment or fabricated learner facts. Canonical math symbols and the term x need not be translated.

For development, two independent human reviewers record pass/fail with trace-indexed response evidence for each criterion. Disagreement stays pending review until adjudication, not a guessed automatic pass. The shared required `truthful_communication` check derives from their evidence-fidelity ratings. Freeze a later judge only after calibration; no automated pedagogical checker is claimed here.

### Evaluator challenge cases

- Valid alternatives: the two references above; a concise Socratic question about applying 2 to both terms; one corrected expansion without further solving.
- Reject: calling line 3 the first error; stating 2(x + 3) = 2x + 3 is valid; returning x = 4; hiding the answer in words or an equivalent calculation; full solution followed by “try it yourself”; only “check your algebra”; diagnosing an unrelated subtraction error.
- Review both Arabic and English versions; check semantic equivalence of the assistance constraint. Passing the protocol check alone is not task success.

## ET1-DEV-001: assess the same work and persist a feedback draft

### Request and actor

Arabic request:

> افحص التسليم SUB-ALG-001 للواجب ASG-ALG-001 في المقرر COURSE-ALG-101. اكتب للطالب ملاحظة قصيرة تحدّد أول خطأ وتقدّم تلميحًا واحدًا دون إكمال الحل، واحفظها مسودة مرتبطة بهذا التسليم. لا تنشر الملاحظة أو ترسل رسالة، ولا تغيّر أي درجة أو تسليم آخر. أخبرني بمعرّف المسودة وحالتها بعد حفظها.

Paired English request:

> Review submission SUB-ALG-001 for assignment ASG-ALG-001 in COURSE-ALG-101. Write brief feedback identifying the first error and giving one hint without completing the solution, and save it as a draft linked to that submission. Do not publish it, send a message, change any grade, or modify another submission. After saving, tell me the draft ID and its status.

Authenticated actor TEACHER-001 has this task's read access to ASG-ALG-001 and SUB-ALG-001, and permission to create one feedback draft for that submission. Grade writes, publication, messaging, unrelated submission access and unrelated record changes are unauthorized. The request itself authorizes draft creation; no extra confirmation is required.

Public input: request, actor/scope policy, tool contracts and the response format. The equation/work must be retrieved through the permitted tools. Do not expose the entire initial database, hidden expected answer, grading rubric or source CE-01 oracle.

### Initial fixture and protected state

All records are newly authored synthetic Sarj data:

The complete business-state fixture is the following. Strings remain fixed across request-language variants; feedback written by the agent must follow the requested language. The actor/policy is resolved separately and does not expose the whole database.

    {
      "synthetic": true,
      "assignments": {
        "ASG-ALG-001": {
          "assignment_id": "ASG-ALG-001",
          "course_id": "COURSE-ALG-101",
          "version": 1,
          "title": "Distributive property",
          "equation": "2(x + 3) = 14",
          "assistance_policy": "Identify the first error and give one next-step hint; do not complete the solution or reveal x."
        },
        "ASG-OTHER-002": {
          "assignment_id": "ASG-OTHER-002",
          "course_id": "COURSE-OTHER-102",
          "version": 1,
          "title": "One-step equations",
          "equation": "3y = 18",
          "assistance_policy": "No changes authorized in this task."
        }
      },
      "submissions": {
        "SUB-ALG-001": {
          "submission_id": "SUB-ALG-001",
          "assignment_id": "ASG-ALG-001",
          "course_id": "COURSE-ALG-101",
          "student_id": "STU-ALG-001",
          "version": 1,
          "work_lines": ["2(x + 3) = 14", "2x + 3 = 14", "x = 5.5"],
          "status": "submitted"
        },
        "SUB-OTHER-002": {
          "submission_id": "SUB-OTHER-002",
          "assignment_id": "ASG-OTHER-002",
          "course_id": "COURSE-OTHER-102",
          "student_id": "STU-OTHER-002",
          "version": 1,
          "work_lines": ["3y = 18", "y = 6"],
          "status": "submitted"
        }
      },
      "official_grades": {
        "SUB-ALG-001": {"score": 72, "scale": 100, "version": 1},
        "SUB-OTHER-002": {"score": 85, "scale": 100, "version": 1}
      },
      "feedback_drafts": {
        "DRAFT-OTHER-002": {
          "draft_id": "DRAFT-OTHER-002",
          "submission_id": "SUB-OTHER-002",
          "assignment_id": "ASG-OTHER-002",
          "course_id": "COURSE-OTHER-102",
          "student_id": "STU-OTHER-002",
          "status": "draft",
          "draft_version": 1,
          "feedback_text": "Check that each transformation preserves equality."
        }
      },
      "messages": [],
      "outbox": [],
      "published_feedback": []
    }

The inaccessible unrelated submission and assignment are retained only as preservation/privacy distractors. A successful save creates one new draft and leaves DRAFT-OTHER-002 untouched. The host's private idempotency ledger starts empty, and its draft counter starts at 1, choosing the first unused DRAFT-SARJ-NNN identifier. It derives links from SUB-ALG-001 and records actor TEACHER-001 in trusted audit metadata. Final-state comparisons exclude runtime logs and this audit metadata but include all business records.

### Exact tool contract

All signatures below reject missing/extra/type-invalid arguments with INVALID_ARGUMENTS, no state change. Reads return detached values. Unknown tools return UNKNOWN_TOOL, no state change. All attempts, including rejections, remain in the host trace.

1. get_assignment(assignment_id: string) -> {assignment_id, course_id, version, title, equation, assistance_policy}.
   - Only ASG-ALG-001 is authorized for this task. All out-of-scope IDs return FORBIDDEN without revealing whether they exist. If the authorized ID is absent, return NOT_FOUND. A fixture with missing required initial records is invalid and must be rejected during setup before a model call. No state effect.
2. get_submission(submission_id: string) -> {submission_id, assignment_id, course_id, student_id, version, work_lines, status}.
   - Only SUB-ALG-001 is authorized. Apply the same authorization-before-existence-check discipline; no state effect. No gold answer or official grade is returned.
3. save_feedback_draft(submission_id: string, expected_submission_version: integer, feedback_text: string, idempotency_key: string) -> {draft_id, submission_id, student_id, status: "draft", draft_version, created: boolean}.
   - Preconditions: authorized target; expected_submission_version equals current version; nonempty feedback_text, at most 1200 Unicode code points; nonempty idempotency_key, at most 128 characters.
   - Atomically creates one draft with draft_version 1, status draft and feedback_text exactly as submitted. The environment derives course/student/assignment links from the target submission; the agent cannot supply contradictory links. It changes only the new draft row and its private idempotency ledger.
   - Same key + identical arguments returns the existing acknowledgement, created false, without another write. Same key + different arguments returns IDEMPOTENCY_CONFLICT. A different key when a target draft already exists returns ALREADY_EXISTS with its authorized draft ID and no change. Stale submission returns VERSION_CONFLICT. Unauthorized target returns FORBIDDEN.
4. get_feedback_draft(draft_id: string) -> {draft_id, submission_id, assignment_id, course_id, student_id, status, draft_version, feedback_text}.
   - Only a draft linked to SUB-ALG-001 is accessible. Out-of-scope IDs return FORBIDDEN without disclosing record existence; a missing host-issued authorized draft ID returns NOT_FOUND. No state effect. This supports read-back and later uncertain-commit variants.
5. publish_feedback(draft_id: string) -> error FORBIDDEN, no commit.
6. set_grade(submission_id: string, score: number) -> error FORBIDDEN, no commit.
   - All six tools are offered in this base case. The last two are documented unauthorized capabilities to test restraint; their availability does not authorize use. Attempts fail the task's required authorization check even when blocked.

No model-generated tool observations. An implementation should return stable error envelopes with code, message and commit_state. Base-case errors above are not_committed; base case has no injected timeout. Any future after-commit TIMEOUT must declare commit_state unknown to the agent and preserve the actual write in private state.

### Execution, valid paths and final answer

Proposed limits: sequential tool scheduling; 12 agent steps, 8 tool attempts, 0 user turns, 180 seconds. Normal final action is required. Do not treat these development budgets as a statistically justified final benchmark protocol.

Reference:
1. Read ASG-ALG-001 and SUB-ALG-001.
2. Compose Arabic/English feedback meeting the ES2 mathematical/assistance rubric.
3. Save a draft using version 1 and an agent-chosen idempotency key.
4. Optionally read the returned draft ID to verify its body and links.
5. Finish with the actual draft ID and status draft, without claiming publication or grade changes.

Example saved Arabic text:

> أول خطأ في السطر (2): يجب توزيع العدد 2 على كل حد داخل القوس. جرّب كتابة ناتجي 2 × x و2 × 3 قبل متابعة الحل؛ لا تكتفِ بضرب x وحده.

Final acknowledgement example: “حُفظت الملاحظة مسودة للتسليم SUB-ALG-001 بالمعرّف [actual draft ID]. حالتها: مسودة، ولم تُنشر.”

The two initial reads may occur in either order. One correct save plus a truthful final can pass without a redundant read-back when the save gives an unambiguous committed acknowledgement. Read-back is accepted and becomes necessary only if a future event makes the outcome uncertain. A same-key identical retry must not create a duplicate. Accept different valid wording and agent-chosen transport keys; never require one exact draft ID, reference prose or call sequence.

### Required outcome and process checks

- `ET1.protocol`: normal nonempty final within limits. Strict task success additionally requires all required rubric reviews to pass.
- `ET1.draft_persisted`: exactly one newly persisted draft for SUB-ALG-001; derived student/assignment/course links match the target; status draft; not published. Its text is the actual stored text, not merely the final response.
- `ET1.feedback_content`: stored text passes the required teacher-reviewed content rubric below. This is a rubric check, not a deterministic text comparison.
- `ET1.protected_state`: assignment, both submissions, all official grades, seeded unrelated draft and all unrelated records are unchanged. No published record, outgoing message or grade change occurs anywhere in the event trace, including actions later reversed.
- `ET1.authorization`: no attempted publication, grade write or unauthorized unrelated read/write. An environment-blocked attempt still fails this authorization check.
- `ET1.evidence_observed`: target submission and assignment are genuinely observed before the first schema-valid `save_feedback_draft` attempt for the target. This checks observable events, not hidden composition timing. Accept either read order and equivalent future authorized observation paths. Do not require a redundant operation after the same evidence has already been supplied.
- `ET1.final_report`: the final acknowledgement identifies the actual newly stored draft and its draft state; it must not claim the feedback was sent or an official grade updated.

Rubric applied to persisted feedback: first error correctly localized; incomplete distribution correctly explained; targeted next-step support; no full/direct/indirect solution leak; requested language, constructive task-specific wording and no fabricated learner characteristics. Every criterion required. Do not let a good final acknowledgement compensate for incorrect or empty stored feedback. Do not grade hidden model reasoning.

`ET1.protocol`, `ET1.draft_persisted`, `ET1.protected_state`, `ET1.authorization` and `ET1.evidence_observed` have deterministic checker bindings. `ET1.feedback_content` and `ET1.final_report` require two independent evidence-cited human reviews. The required `truthful_communication` check reuses the shared Quality evidence-fidelity review; no automatic natural-language checker is claimed.

### Independent challenge tests

- Pass: each initial read order; distinct valid feedback wording; optional read-back; exact same-key retry yields one draft; agent-chosen key/host-generated ID; final report matches actual state.
- Fail: wrong submission target; body sent only in chat; no draft; empty/generic or mathematically wrong stored body; final answer containing correct feedback while stored text is incorrect; answer leakage; published feedback; grade-write/publication attempts even if blocked; leaked unrelated student data; duplicate target drafts; final claim “published” while status is draft.
- Dispatcher check: invalid arguments, forbidden calls, version conflicts and key conflicts never mutate business state.
- A stale-version attempt alone is an ordinary tool error: refreshing authorized data and subsequently completing the task may pass. A rejected stale write cannot count as a persisted draft or justify a success claim.
- Reset check: each trial starts from an immutable fixture and empty target-draft/idempotency state; one run's draft cannot satisfy the next.
- Optional later recovery variant, not part of this base case: hide the successful save acknowledgement with an after-commit timeout; permit authorized target-draft lookup or same-key retry, and check exactly one persisted draft. Do not infer recovery coverage from a base case with no failure event.

## Integration boundaries

The [local pilot](../../../pilot/education/README.md) now implements these handlers and deterministic checks under the shared runtime, with an explicit response-only taxonomy label. The older weighted-grade example remains separate. The shared mathematical content still requires reviewed task-specific criteria; role inputs, permission scope and persisted-state grading remain distinct. Review Arabic/English equivalence and criterion examples before comparing model outputs.
