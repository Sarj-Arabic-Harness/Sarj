# Task 51: Kuwait vehicle export route and fee model

Executable development draft; independent source, Arabic/equivalence, rights and semantic review pending.

## Request

أعد نموذج تكلفة وخطة لتصدير مركبة من الكويت يفرق بين المسجلة سابقاً بالمرور والمركبة غير المرخصة أو الجديدة المحولة من المستورد إلى الجمارك. راجع أيضاً متى يكون نقل الملكية معاملة منفصلة، ولا تفترض أن المصدر اشترى المركبة الآن. لا توجد بيانات مركبة أو عدد لوحات معطى. احفظ أصل نموذج الإلغاء بلا تعديل باسم cancellation.pdf. احفظ result.json بمفاتيح routes,fees,clocks,form_audit,nodes,unknown_inputs. fees يحتوي cancellation_kwd,per_export_plate_kwd,ownership_transfer_kwd أعداداً وtransfer_is_automatic_export_charge قيمة منطقية، وsubtotal_formula صيغة بكلمات عربية أو جبر تشرح متغير عدد اللوحات. clocks يحتوي insurance_min_months,departure_max_hours أعداداً. form_audit يحتوي printed_transaction_date بصيغة YYYY-MM-DD وprinted_insurance_start,printed_insurance_end بالنمط نفسه وdefaults_are_applicant_facts قيمة منطقية. unknown_inputs يحتوي vehicle_status,plate_count,ownership_change,actual_insurance,current_applicability بقيم null. اكتب review.md يوضح خطوات الإلغاء والفحص وتسليم واسترجاع اللوحات، والمستندات وحدود جمع الرسوم والأدلة. nodes قائمة خطوات مخططة؛ لكل عقدة id فريد وactor وaction نصوص، وrequires قائمة معرفات المتطلبات السابقة، وstatus="planned". لا توجد معاملة حكومية منفذة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Why this task

- Separate registered, unlicensed and new importer routes; do not impose traffic cancellation on vehicles without a traffic file.
- Derive a quantity-dependent subtotal, separating per-plate and per-transaction fees; do not silently add transfer fees, guess plate count or call the subtotal a full landed/export cost.
- Plan insurance, inspection, cancellation, surrender, export issue, departure and border plate return; preserve 48-hour vs one-month units, ownership/representation and clearance requirements.
- Preserve the original PDF and printed default dates; do not treat defaults as authentic vehicle insurance or fill private identities, signatures or official inspection findings.

## Sources and scope

- [نقل ترخيص المركبة](https://www.moi.gov.kw/main/eservices/gdt/procedures/105) — `KW-VEHICLE-TRANSFER`; [retained original](../../../../domains/government/resources/batch06/kw_transfer.html).
- [لوحات التصدير](https://www.moi.gov.kw/main/eservices/gdt/procedures/97) — `KW-EXPORT-PLATES`; [retained original](../../../../domains/government/resources/batch06/kw_export.html).
- [إلغاء ترخيص المركبة في حالة التصدير](https://www.moi.gov.kw/main/eservices/gdt/procedures/127) — `KW-CANCEL-EXPORT`; [retained original](../../../../domains/government/resources/batch06/kw_cancel_export.html).
- [معاملة إلغاء ترخيص مركبة](https://www.moi.gov.kw/main/content/docs/gdt/cancel-scrap-vehicle-registration.pdf) — `KW-CANCEL-FORM`; [retained original](../../../../domains/government/resources/batch06/kw_cancel_form.pdf).

Public traffic cards and actual one-page form; published scope only, no vehicle/applicant dossier. Source dates and current legal operation require review.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Generic source listing/search/reading and local immutable saves; no live government submission or hidden answer access. Mechanical line addresses cover the full retained text. The model chooses evidence. Within-episode history is retained; persistent memory is not claimed.

[Batch51–60](../../../../docs/government/batch06.md) · [All tasks](../../../../docs/government/tasks.md)
