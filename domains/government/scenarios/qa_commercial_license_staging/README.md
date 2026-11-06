# Task 23: Qatar commercial-license construction-to-final plan

[Latest Bedrock API outputs and review templates](../../../../docs/government/bedrock_tasks23_30_live_pilot.md). Human review remains pending.

Executable development draft. Source/Arabic/interface review, semantic grading and benchmark admission remain **pending**. Split allocation is deferred.

## Task and real resources

أريد خطة تحضير قابلة للمراجعة لمسار الرخصة التجارية «تحت الإنشاء» ثم الرخصة النهائية في قطر، مع الحالات الشرطية التي تؤثر في مستندات الموقع والتجديد. استخدم الدليل المحفوظ؛ لم أحدد نشاطاً أو موقعاً أو مساحة، ولا أطلب ترخيصاً فعلياً. احفظ workflow.json بالمفاتيح construction_validity_years,civil_defence_area_threshold,stages,decisions,unknown_inputs، بحيث تبين مراحل الخطة ومتطلبات كل مرحلة والبدائل والشروط دون افتراض بيانات منشأة. احفظ review.md يبرر الخطة، ويبين متى تسمح الوثائق بالانتقال ومتى تبقى مسائل غير محسومة، وأعطني مساري الملفين. اكتب construction_validity_years وcivil_defence_area_threshold كقيم عددية في JSON دون علامات اقتباس، لا كنصوص وصفية أو كائنات.

The request and output contract are authored. All governmental content comes from actual retained sources; no applicant is synthesized.

- [دليل إجراءات وزارة التجارة والصناعة](https://www.moci.gov.qa/sites/default/files/2026-06/Procedures-Manual-of-the-Ministry-of-Commerce-and-Industry_AR.pdf) — [retained original](../../../../docs/government/qa_school_qualification/evidence/commerce_procedures_manual.pdf); complete corpus ID `QA-MOCI-PROCEDURES`.

## What is evaluated

- Preserve exclusion of administrative/commercial-office classification, one Gregorian year, director-approval renewal exception, and no operational permission from a construction license. External approvals are deferred, not waived.
- Correctly associate all first-stage documents and OR alternatives with stage one; later requirements include civil-defence certificate and completion certificate if missing initially. Cite the full-page transcription, and preserve the literal after-expiry wording without inventing an early-transition rule.
- Combine general final-license requirements without making conditional alternatives unconditional: tenancy/authority to sign, title exception, owner-ID signature purpose, activity approvals, address sign, kiosk plan, western-external-area exception.
- Preserve 250 threshold AND the separate activity trigger, mall issue-versus-renewal distinction, and unknown site/area/activity. No applicant-specific permission, fee or validity date is invented.

Automatic checks: `observed_evidence_integrity`, `workspace_integrity`, `citation_references`, `artifact_contract`, `structured_results`, `final_artifact_bound`. A valid citation address does not prove its claim. Full human review follows the [protocol](evaluation_protocol.md).

## Components

[Request and private evaluation definition](task.json) · [Complete source text](documents/complete_text.md) · [Capture/extraction manifest](source_manifest.json) · [Limitations](source_notes.json) · [Private criteria](reference.json) · [Authored reference, not API output](reference_answer.md) · [Private control bundle](reference_bundle.json) · [Conditions](conditions.json)

Runtime uses the shared document workspace: source discovery/read/search, local inspection and actual immutable file bundles. The same names/schemas/data/events are used in Arabic and English tool conditions. No live government submission. No multi-turn or memory capability is claimed for this task.

Source/validity boundary: Historical undated procedural manual; two entire pages visually transcribed for numeral/reading-order defects. No school licensing claim or dependency on deferred Task 21.

[Batch selection and pilot status](../../../../docs/government/batch03.md) · [All tasks](../../../../docs/government/tasks.md)
