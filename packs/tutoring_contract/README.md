# Controlled tutoring contract fixtures

One authored engineering fixture has English and Arabic counterparts. It is not
imported benchmark data and contributes zero cases to the active 150-case pack.
The simulator uses a private finite-state response controller. Hybrid mode uses
an independent model only to classify the visible tutor utterance with evidence.
The interpreter selects the current question's source ID; the host binds the
exact text. It cannot substitute a paraphrase or an earlier question. Task-owned
`evaluation.learner_contract` fields declare the expected controller path and
final state; the shared grader is not tied to one particular lesson.
The controller alone chooses a declared response/transition. No free-form student
facts, permission grants or model-written transitions are accepted.

These branches demonstrate software behavior, not student learning. Independent
bilingual, interpretation and pedagogical validity reviews remain pending.
Source-backed situated-tutoring imports remain in the source bank, unmodified.
