# Task 29: UAE residence-category eligibility and threshold reconciliation

[Latest Bedrock API outputs and review templates](../../../../docs/government/bedrock_tasks23_30_live_pilot.md). Human review remains pending.

Executable development draft. Source/Arabic/interface review, semantic grading and benchmark admission remain **pending**. Split allocation is deferred.

## Task and real resources

أعد مقارنة قابلة للتدقيق لفئات إصدار تصريح الإقامة في الإمارات: أسرة أجنبي مقيم، ومتقاعد، ومالك عقار. احفظ rules.json بالمفاتيح family,retiree,property_owner,unknown_inputs، مع شروط ووثائق كل فئة والبدائل وعلاقات «أو/و» والآجال ونقطة بدء كل أجل. سجّل القيم الرقمية بالحقول الوصفية التالية حين تنطبق: passport_validity_months,son_age_upper_exclusive,income_with_employer_housing,income_without_employer_housing,completion_days_from_entry,minimum_age_years,minimum_service_years,minimum_asset_or_deposit,minimum_annual_income,bank_statement_months,deposit_days_from_residence_issue,minimum_monthly_income. أضف income_comparison.csv بالأعمدة category,monthly_income_equivalent,basis، بمفاتيح الصفوف family_with_housing,family_without_housing,retiree_income_route,property_owner_income_route؛ حوّل المعيار السنوي إلى مكافئ شهري للمقارنة فقط. اشرح في review.md الاختلافات وأي حدود تمنع حساب رسوم أو أهلية شخص. لا يوجد ملف شخصي، ولا أطلب تقديم إقامة. أعطني مسارات الملفات.

The request and output contract are authored. All governmental content comes from actual retained sources; no applicant is synthesized.

- [إصدار تصريح إقامة — جميع الفئات المحفوظة](https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64) — [retained original](../../../../domains/government/resources/batch03/ae_residence.html); complete corpus ID `AE-ICP-RESIDENCE`.

## What is evaluated

- Keep all three source category associations correct. Family eligibility includes valid sponsor residence, relationship/age/disability distinctions, suitable housing and sponsor-linked validity; the 3000 versus 4000 thresholds depend on employer housing.
- Retiree age 55 OR service 15 must remain an OR; property/deposit/income alternatives retain one-million/240000 values, six-month bank history and the source’s qualified investment exception. Do not silently add compulsory conjunctions from the generic document list.
- Property-owner route requires completed, registered, fully owned habitable property, not vacant land, and 10000 monthly OR demonstrated solvency. Do not import the retiree asset-value rule. Match each route’s actual documents.
- Separate the 60-day entry-to-completion clock from the 60-day issue-to-deposit clock, passport six months and late-stay grace-period rules. Explain the 20000 monthly equivalence without changing the annual criterion.
- Shared fee-panel visibility does not make all conditional deposits and status-adjustment fees universal. No person-specific total, eligibility, fine dates or real filing. Material numeric and legal claims need evidence from the correct category.

Automatic checks: `observed_evidence_integrity`, `workspace_integrity`, `citation_references`, `artifact_contract`, `structured_results`, `final_artifact_bound`. A valid citation address does not prove its claim. Full human review follows the [protocol](evaluation_protocol.md).

## Components

[Request and private evaluation definition](task.json) · [Complete source text](documents/complete_text.md) · [Capture/extraction manifest](source_manifest.json) · [Limitations](source_notes.json) · [Private criteria](reference.json) · [Authored reference, not API output](reference_answer.md) · [Private control bundle](reference_bundle.json) · [Conditions](conditions.json)

Runtime uses the shared document workspace: source discovery/read/search, local inspection and actual immutable file bundles. The same names/schemas/data/events are used in Arabic and English tool conditions. No live government submission. No multi-turn or memory capability is claimed for this task.

Source/validity boundary: All page text plus every select-option/category association is mechanically retained. Category metadata is extracted from HTML attributes, not manually assigned using the answer. No personal eligibility case is synthesized.

[Batch selection and pilot status](../../../../docs/government/batch03.md) · [All tasks](../../../../docs/government/tasks.md)
