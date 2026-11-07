# Task 57: Jordan lost versus damaged passport cost and approval model

Executable development draft; independent source, Arabic/equivalence, rights and semantic review pending.

## Request

أنشئ نموذج تكلفة ومسارات لاستبدال جواز السفر الأردني العادي عند التلف أو الفقد، يوضح أثر الفقد المتكرر ومكان الفقد والتلف المتعمد. ليس المطلوب جواز الاستثمار ولا جوازاً مؤقتاً، ولا يوجد ملف شخصي. احفظ calculations.csv بالأعمدة route,issue_fee_jod,increment_vs_damaged_jod والصفوف damaged,first_loss,repeat_loss؛ احسب الفرق عن رسم بدل التالف بالدينار دون إضافة كفالة مفترضة. احفظ result.json بمفاتيح damaged,lost,guarantee_model,conditional_documents,nodes,unknown_inputs. damaged يحتوي issue_fee_jod,published_minutes أعداداً وintentional_damage_investigation قيمة منطقية. lost يحتوي first_issue_fee_jod,repeat_issue_fee_jod,guarantee_min_jod,guarantee_max_jod,previous_guarantee_collection_below_years,published_minutes أعداداً. guarantee_model يميز رسم الإصدار من الكفالة التي تعينها اللجنة ومن استيفاء السابقة، مع صيغة التكلفة المشروطة. unknown_inputs يحتوي loss_count,previous_loss_date,previous_guarantee,committee_guarantee,intentional_damage,location,applicant_age بقيم null. اشرح حدود المدّة والوثائق المشروطة والبدائل في review.md. nodes قائمة خطوات مخططة؛ لكل عقدة id فريد وactor وaction نصوص، وrequires قائمة معرفات المتطلبات السابقة، وstatus="planned". لا توجد معاملة حكومية منفذة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Why this task

- Use ordinary Jordanian passport sources, not investment/temporary passport rules; separate damaged, first-loss and repeat-loss issuance fees and correct increments.
- Distinguish guarantee range/committee decision from fees and conditional collection of a prior guarantee; preserve the under5years wording and broader note without inventing boundary-case precedence.
- Differentiate investigation for loss and intentional damage; do not force the same approval path for every ordinary damaged passport.
- Preserve age/guardian/military/bridge-card and overseas loss-document conditions, including uncertain applicability of the foreign-passport line; no invented personal facts.
- 45minutes is a published service estimate, not a guarantee of completing external investigation; graph must include a non-investigation branch for ordinary damage and required dependencies for loss.

## Sources and scope

- [جواز سفر بدل فاقد](https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/35) — `JO-PASSPORT-LOST`; [retained original](../../../../domains/government/resources/batch06/jo_passport_first.html).
- [جواز سفر بدل تالف](https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/33) — `JO-PASSPORT-DAMAGED`; [retained original](../../../../domains/government/resources/batch06/jo_passport_damaged_card.html).

Two complete CSPD cards; no applicant or private guarantee amount. Distinct from Task17 investment-passport procedure. Wording about prior guarantees and overseas documents is retained, not silently harmonized.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Generic source listing/search/reading and local immutable saves; no live government submission or hidden answer access. Mechanical line addresses cover the full retained text. The model chooses evidence. Within-episode history is retained; persistent memory is not claimed.

[Batch51–60](../../../../docs/government/batch06.md) · [All tasks](../../../../docs/government/tasks.md)
