# Amman demolition-permit source inspection

Private AI construction inspection; **not human review**. All 3 service-card pages and all 7 manual pages were visually inspected. Original retained sources were not changed and no network/API/transaction calls were made.

## Finding

The card supports a conditional process: initial submission, correction of bad data/attachments, phone-coordinated inspection, then preliminary approval with additional documents/deposit or rejection with correction/reinspection. It lists **14 required-document rows**, but does not assign individual rows to initial/additional stages. The manual’s page6 supplies an actual historical initial upload screenshot: four named categories plus “other attachments.” It does not show the post-approval stage or establish a complete/current14-row mapping.

This supports a bounded generic reference packet and conditional stage map with explicit unknowns. It does not yet support an applicant-specific complete-ready packet or new memory/recovery claims. There is no actual blank form, real applicant dataset, observed government decision, verified government API or legitimate payment/permit state.

## Source detail

Card metadata is2024-07-02; manual metadata2021-11-08 and screenshots visibly contain2021 content. These are provenance dates, not effective dates/currentness. Catalogue links are exact official PDF links. Full per-page inspection,14-row issuer/format matrix, quotes, hashes and boundaries are in [the JSON inspection](amman-retained-source-inspection.json). All images are under `runs/government-amman-source-audit-20261103T213044.496642Z/page_images/`, named `card-p1.png`–`card-p3.png` and `manual-p1.png`–`manual-p7.png`; two extra detail renders inspect the water-disconnection row and upload-screen options.

## Exact key quotations

- Card p1: «طلب اصدار تصريح أعمال هدم بناءً على طلب المالك».
- Card p1: «تمكن هذه الخدمة من الحصول على تصريح عدم ممانعة لهدم أي مبنى واقع ضمن حدود أمانة عمان الكبرى».
- Card p1: «وجود رقم هاتف نقال فعال ويمكن الوصول اليه».
- Card p1: «تقديم المرفقات الاضافية خلال خمسة ايام عمل».
- Card p1: «دفع تأمينات اصدار تصريح هدم بناء خلال خمسة أيام عمل».
- Card p1: «يجب تصويب أوضاع الموقع نتيجة الكشف الميداني خلال 30 يوم».
- Card p2: «وفي حال وجود خطأ بالبيانات او المرفقات يتم استلام رسالة لتصويبها».
- Card p2: «يتم التنسيق ما بين رئيس قسم الرقابة ومقدم الطلب لتحديد موعد الكشف المناسب عن طريق المكالمات الهاتفية».
- Card p2–3: «يتم الدخول الى صفحة الاستعلام الخاصة بالخدمة لمتابعة الطلب والحصول على النتيجة سواء بالموافقة المبدئية لاستكمال المرفقات او الرفض. وفي حال الحصول على الموافقة المبدئية، يتم ارفاق الوثائق الاضافية واستكمال الطلب من خلال صفحة الاستعلام الخاصة بالخدمة. واستلام رقم الدفع الالكتروني لدفع التأمينات. واما في حالة الرفض يجب تصويب الأوضاع وإعادة الكشف الميداني.».
- Card p3: «تأمينات 6000 دينار».
- Card p3: «30 يوم (أيام)».
- Card p3: «تصريح- الكتروني».
- Card p3: «لا يوجد».
- Card p3: «لا يوجد».

Manual p6 initial upload labels: «كتاب تفويض من المالك»؛ «صورة عن وثيقة اثبات شخصية»؛ «مخطط هندسي»؛ «سند تسجيل»؛ «مرفقات أخرى».

## Construction limits

- Preserve `تأمينات6000دينار` as a printed deposit amount, not a paid amount or current complete tariff.
- Keep the two five-working-day requirements and two distinct30-day fields separate. No supplied triggering dates/calendar means no computed due dates.
- Do not infer that every document absent from the2021 initial screenshot is a postapproval document.
- Retain the contractor-contract wording `عملية الحفر`, rather than repairing it to demolition.
- Do not copy populated screenshot property/vehicle/applicant/request values into the benchmark as real inputs.
- Do not infer an actual receipt/approval/permit from the manual’s illustrative success screen.
- Importing source PDFs into a local reference packet offers only a narrow artifact dependency; it must not be represented as a full government workflow or new independent memory capability.

A prior quick message said15 card rows; exact enumeration corrects that to **14 (7 on each of pages1 and2)**.

## Visibility and rendering

These selected quotations and structured row notes are **private audit material**, not a complete model-facing source corpus or citation menu. A later task must expose the full retained sources through its chosen source-access contract.

Derived page PNGs use PyMuPDF 1.26.6 / MuPDF 1.26.11, `page.get_pixmap(matrix=fitz.Matrix(2,2), alpha=False)` for all10pages. Two3×detail renders use PDF-point clips `(40,195,420,350)` on cardp2 and `(70,130,510,300)` on manualp6. Originals were not modified. The JSON contains exact render recipes and image hashes.
