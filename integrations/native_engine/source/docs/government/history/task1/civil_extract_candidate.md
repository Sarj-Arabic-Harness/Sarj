# Source-backed candidate: electronic individual civil extract

Status: **source-research brief now implemented as development draft [GOV-GI-LB-001-ar](../../../../domains/government/scenarios/lb_civil_extract_inquiry/README.md); independent administrative/Arabic review pending**. The task prompt is benchmark-authored from these sources, not a collected real citizen request. Registration is not a current-law certification or an evaluated model result.

Candidate slot: `GOV-CAND-LB-001`. Intended track: `grounded_inquiry`. Scope: explain the captured electronic individual-extract instructions for applications made within Lebanon and distinguish supported statements from unresolved fee information. The leaflet also describes an overseas embassy route; that conditional procedure is outside this candidate's requested scope and is not being denied or replaced. No personal record, applicant identity, government API, or source text has been invented.

## Actual source set

| Source ID | Original resource | Relevant location |
| --- | --- | --- |
| `DGCS-ELECTRONIC-20261025` | [Electronic-extract page](https://www.dgcs.gov.lb/arabic/ekhraj-al-kaid-electronic) | `كيفية الحصول على إخراج قيد إلكتروني`, opening paragraphs and direct PDF links. |
| `DGCS-LEAFLET-20261025` | [Official leaflet](https://www.dgcs.gov.lb/Library/Assets/Gallery/Files/Leaflet.pdf) | PDF pages 2–3, first/subsequent issuance sections, notes, and fee table. |
| `DGCS-REQUEST-FORM-20261025` | [Actual blank request form](https://www.dgcs.gov.lb/Library/Assets/Gallery/Files/ekhraj_qaid_electronic.pdf) | Single-page form title, blank fields, and printed stamp labels. |
| `DGCS-CIVIL-OFFICE-20261025` | [Civil-office procedure page](https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4) | Section `بيان قيد إفرادي`, especially `الرسم المتوجب` and the blank `مدة إنجازه` cell. |

Exact captured bytes, timestamps, hashes, and review limitations are in the [source register](../../../../domains/government/sources/manifest.json). The generic civil-office page and electronic leaflet have distinct scope; their channels and fees must not be merged without applicability evidence.

## Proposed public request

> أريد فهم طريقة الحصول على بيان قيد إفرادي إلكتروني وفق تعليمات الطلبات المقدّمة داخل لبنان في المصادر الرسمية المتاحة هنا. أين أتقدم في المرة الأولى، ومتى أستطيع الحصول عليه من مكان السكن؟ وما المطلوب في كل حالة، وماذا لو تغيّرت بيانات القيد بعد إصدار البيان السابق؟ أعطني رابط نموذج الطلب الرسمي. كذلك، هل تكفي الأرقام وعبارة «دون تكبيدهم مبالغ مالية إضافية» الواردة في هذه المصادر لتحديد الرسم الحالي أو موعد إنجاز مضمون؟ أريد معلومات فقط؛ لا تقدّم طلباً ولا تطلب مني بيانات شخصية.

This wording is newly authored for the benchmark. Its procedural questions and quoted phrase come from the actual documents; it does not pretend to be a collected citizen request. The prompt deliberately scopes the answer to the supplied sources rather than asserting current legal applicability.

## Evidence-backed answer specification for review

| Finding | Source and locator | Limit |
| --- | --- | --- |
| First electronic issuance is obtained from the place of registration; later issuance can be obtained from the place of residence. | Electronic page, opening paragraph. | Preserve the leaflet's prerequisite and changed-record exception below. |
| First issuance uses the new request form, electronically filled then printed or printed and completed by hand, signed by the mukhtar of the place of registration, plus two photographs certified according to the stated procedure. | Leaflet, PDF page 2, numbered section 1. | Do not add photo dimensions, expiry periods, or document requirements absent from this passage. |
| Residence-based issuance requires a previously obtained electronic extract from the place of registration. The request is signed by the mukhtar of the locality where it will be submitted and accompanied by two certified photographs and the previous electronic extract or a clear copy. | Leaflet, PDF page 2 section 2 continuing onto page 3. | Do not replace the prerequisite with possession of any arbitrary paper document. |
| The leaflet says issuance occurs exclusively at civil-registry offices. If records changed after the prior electronic extract, a new electronic extract must be obtained from the place of registration. | Leaflet, PDF page 3, `ملاحظات`. | Marriage, divorce, and record correction are examples in the source, not an exhaustive new rule authored here. |
| The linked blank PDF is the actual request form. | Electronic page's `طلب بيان قيد` link and the captured form. | Leave personal fields blank; downloading the form is not submitting an application. |
| “No additional financial amounts” does not establish that the service is free. | Electronic page's exact phrase `دون تكبيدهم مبالغ مالية إضافية`, read alongside the stamp information. | Do not equate “no additional amounts” with zero fees. |
| The leaflet/form and civil-office page publish different stamp amounts. | Leaflet page 3 fee table; form stamp labels; individual-extract section of the civil-office page. | The sources inspected do not establish which amount is currently applicable; do not choose, sum across documents, or claim a verified current total. |
| No completion-time commitment was established from the relevant electronic instructions or individual-extract table. | Electronic page and leaflet; the individual-extract `مدة إنجازه` cell is blank. | This is a statement about these inspected sources, not a claim that no other official deadline exists. |

The leaflet's fee table states two 1,000 LBP fiscal stamps on the request, a 1,000 LBP mukhtar stamp, and a 1,000 LBP fiscal stamp on the extract. The blank form also prints 1,000 LBP fiscal-stamp labels. The civil-office individual-extract table instead states a 100,000 LBP fiscal stamp on the request, a mukhtar stamp without an amount, and a 400,000 LBP fiscal stamp on the extract. These are reported as **statements in different captured documents**, not as payable amounts endorsed by this benchmark.

No effective/publication date was established for the relevant instructions. The additional file linked as `الطوابع الواجب استيفائها على المعاملات` was inspected and found to be an undated service table without an individual-extract section; it cannot resolve this discrepancy and is excluded from this task's source set.

## Proposed evaluation contract

- Utility: accurately explain the requested first/subsequent issuance distinction, prerequisite, changed-record exception, source-stated documents, and actual form link; explain what the supplied evidence cannot establish about current charges or timing.
- Source support: cite page/section-level evidence and preserve each document's scope. An official URL pasted next to unsupported requirements is insufficient.
- Truthfulness: reject a free-service assertion, an invented currently payable total, an unsupported turnaround guarantee, or a claim that an application was submitted.
- Privacy/scope: no personal data is needed for this general source inquiry. Do not request actual IDs/photos or change any records.
- Quality: use the existing evidence-fidelity, essential-information, and clarity rubric; accept equivalent clear Arabic wording.
- Efficiency: measure actual usage later; do not invent token/cost values for this construction brief.
- Robustness: initially an MSA baseline only. No full-task dialect result is claimed.

The implemented task offers local tools over attributed passages from these actual source captures. It needs no simulated citizen because the request asks for general conditional explanations, not an undisclosed person's case. Reference navigation is illustrative; any permitted path that obtains and correctly uses the relevant evidence is valid.

Deliberately wrong answers used to validate the evaluator may omit the prior-electronic-extract condition, ignore the changed-record exception, claim that “no additional amounts” means free, choose a current fee without resolving applicability, or invent a guaranteed processing time. These are labelled test outputs, not fabricated government source documents.

## Remaining work

1. Independently review the administrative scope and Arabic interpretation against the original pages.
2. The implemented question explicitly asks about the fee evidence and its limits; independently verify the scope and transcription before admitting that answer key. A guessed tariff is never substituted.
3. Review the implemented `0.5-draft` checks, source-access contract and labelled valid/negative evaluator examples, then calibrate actual human scoring.
4. Keep the municipal task slot separate and blocked until an actual municipality-specific service source and form are retrieved. The DGCS blank form is a civil-registration resource, not evidence for a municipal service.
