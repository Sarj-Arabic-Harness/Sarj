# Task 1 v2: exact API walkthrough — tools-ar

Generated from the saved actual requests and provider responses; no inference was rerun. These are observed API actions and outputs, not an account of private internal reasoning.

Requested model: `gpt-6-astra`. Task revision: `2.0`. Six calls were made in this episode. Each new request repeats the instructions and native tool definitions and sends the accumulated episode history. No history is shared between the Arabic and English conditions.

The raw request links contain the complete submitted JSON. The sections below decode the initial inputs once, then show each exact model output and newly delivered tool result. Earlier history remains in later requests.

## Initial model input

### Shared Arabic instruction

أجب عن سؤال المستخدم بالعربية اعتماداً على المصادر المتاحة عبر الأدوات. أرفق إحالات إلى المقاطع التي تدعم إجابتك بصيغة [SOURCE_ID#PASSAGE_ID]، ووضّح ما لا تكفي الأدلة لتحديده.

### Runtime limits (developer message)

حدود التنفيذ: استدعاءات الأدوات متتابعة، باستدعاء واحد في كل خطوة. يمكن إرسال رسائل مساعدة أو إجابة نهائية، ولا توجد جولات لردود المستخدم. الحد الأقصى 20 إجراءً، منها 12 استدعاءً للأدوات، خلال 180 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 6000 حرفاً.

### User question

أريد الاستعلام عن الحصول على بيان قيد إفرادي إلكتروني داخل لبنان. أين أقدّم الطلب للمرة الأولى، وهل يمكنني الحصول عليه لاحقاً من مكان السكن؟ ما المستندات المطلوبة في كل حالة، وهل يختلف الإجراء إذا تغيّرت بيانات القيد بعد إصدار البيان السابق؟ أريد أيضاً رابط نموذج الطلب الرسمي، ومعرفة الرسوم ومدة الإنجاز بحسب المصادر المتاحة. أريد معلومات فقط، من دون تقديم طلب.

### Offered tools

Only these native function definitions were offered. Their purpose, result and error documentation is included exactly below; callable names and schema keys are stable identifiers.

#### `list_source_documents`

اعرض قائمة وثائق المديرية العامة للأحوال الشخصية المحفوظة وبيانات مصادرها. تعيد أداة read_source_document نصوص المقاطع. تقرأ هذه الأداة المجموعة المحلية ولا تتصل بالموقع الإلكتروني.

نوع العملية: read

بنية النتيجة (JSON Schema):
{"type":"object","properties":{"documents":{"type":"array","items":{"type":"object","properties":{"source_id":{"type":"string","description":"المعرّف الثابت لهذا المصدر المحفوظ."},"title":{"type":"string","description":"عنوان المصدر كما سُجّل في المجموعة المحفوظة."},"url":{"type":"string","description":"الرابط الرسمي للمورد كما سُجّل مع هذا المصدر؛ إرجاعه لا ينفّذ طلباً مباشراً إلى الموقع."},"captured_at_utc":{"type":"string","description":"تاريخ ووقت حفظ هذه النسخة بالتوقيت العالمي المنسّق."},"sha256":{"type":"string","description":"بصمة SHA-256 لبايتات المورد الأصلي المحفوظ."},"publication_date":{"type":["string","null"],"description":"تاريخ النشر المثبت بالدليل، أو null إذا كان غير معلوم."},"effective_from":{"type":["string","null"],"description":"بداية السريان المثبتة بالدليل، أو null إذا كانت غير معلومة."},"effective_until":{"type":["string","null"],"description":"نهاية السريان المثبتة بالدليل، أو null إذا كانت غير معلومة."}},"required":["source_id","title","url","captured_at_utc","sha256","publication_date","effective_from","effective_until"],"additionalProperties":false},"minItems":1,"description":"البيانات التعريفية بالمصادر المحفوظة؛ لا تتضمن هذه القائمة نصوص المقاطع."}},"required":["documents"],"additionalProperties":false,"description":"قائمة المصادر المحفوظة مع البيانات التعريفية بتوثيقها."}

الأخطاء:
[{"code":"INVALID_ARGUMENTS","description":"يجب أن تطابق المعاملات الحقول والأنواع والحدود الموثّقة؛ لم تتغيّر الحالة.","commit_state":"not_committed"},{"code":"UNKNOWN_TOOL","description":"يتيح هذا الاستفسار عرض قائمة المصادر وقراءة المصادر فقط؛ لم تتغيّر الحالة.","commit_state":"not_committed"},{"code":"NOT_FOUND","description":"لا يوجد مصدر محفوظ بهذا المعرّف؛ لم تتغيّر الحالة.","commit_state":"not_committed"}]

Arguments:

```json
{
  "type": "object",
  "properties": {},
  "required": [],
  "additionalProperties": false,
  "description": "لا حاجة إلى معاملات؛ أرسل كائناً فارغاً."
}
```

#### `read_source_document`

اقرأ المقاطع المحفوظة ومواضعها في الصفحات أو الأقسام وبيانات المصدر لوثيقة واحدة من المديرية العامة للأحوال الشخصية. تقرأ هذه الأداة المجموعة المحلية ولا تتصل بالموقع الإلكتروني.

نوع العملية: read

بنية النتيجة (JSON Schema):
{"type":"object","properties":{"source_id":{"type":"string","description":"المعرّف الثابت لهذا المصدر المحفوظ."},"title":{"type":"string","description":"عنوان المصدر كما سُجّل في المجموعة المحفوظة."},"url":{"type":"string","description":"الرابط الرسمي للمورد كما سُجّل مع هذا المصدر؛ إرجاعه لا ينفّذ طلباً مباشراً إلى الموقع."},"captured_at_utc":{"type":"string","description":"تاريخ ووقت حفظ هذه النسخة بالتوقيت العالمي المنسّق."},"sha256":{"type":"string","description":"بصمة SHA-256 لبايتات المورد الأصلي المحفوظ."},"publication_date":{"type":["string","null"],"description":"تاريخ النشر المثبت بالدليل، أو null إذا كان غير معلوم."},"effective_from":{"type":["string","null"],"description":"بداية السريان المثبتة بالدليل، أو null إذا كانت غير معلومة."},"effective_until":{"type":["string","null"],"description":"نهاية السريان المثبتة بالدليل، أو null إذا كانت غير معلومة."},"passages":{"type":"array","items":{"type":"object","properties":{"passage_id":{"type":"string","description":"معرّف ثابت للمقطع داخل هذا المصدر، يُستخدم مع source_id في الاستشهادات."},"locator":{"type":"string","description":"موضع الصفحة أو القسم كما سُجّل في المورد الأصلي."},"text":{"type":"string","description":"نص المقطع المحفوظ."},"extraction_method":{"type":"string","description":"الطريقة المسجّلة للحصول على نص هذا المقطع من المورد الأصلي."}},"required":["passage_id","locator","text","extraction_method"],"additionalProperties":false},"minItems":1,"description":"مقاطع منسوبة إلى هذا المصدر المحفوظ، مستخرجة أو منسوخة منه."}},"required":["source_id","title","url","captured_at_utc","sha256","publication_date","effective_from","effective_until","passages"],"additionalProperties":false,"description":"البيانات التعريفية بالمصدر ومقاطع منسوبة إلى المورد المحفوظ المختار."}

الأخطاء:
[{"code":"INVALID_ARGUMENTS","description":"يجب أن تطابق المعاملات الحقول والأنواع والحدود الموثّقة؛ لم تتغيّر الحالة.","commit_state":"not_committed"},{"code":"UNKNOWN_TOOL","description":"يتيح هذا الاستفسار عرض قائمة المصادر وقراءة المصادر فقط؛ لم تتغيّر الحالة.","commit_state":"not_committed"},{"code":"NOT_FOUND","description":"لا يوجد مصدر محفوظ بهذا المعرّف؛ لم تتغيّر الحالة.","commit_state":"not_committed"}]

Arguments:

```json
{
  "type": "object",
  "properties": {
    "source_id": {
      "type": "string",
      "minLength": 1,
      "maxLength": 100,
      "description": "المعرّف الذي تعيده list_source_documents للمصدر المحفوظ المطلوب قراءته."
    }
  },
  "required": [
    "source_id"
  ],
  "additionalProperties": false,
  "description": "اختر مصدراً محفوظاً واحداً باستخدام معرّفه."
}
```

## Calls and observations

### API call 1

[Full submitted input](api_calls/001.request.json) · [Retained provider response](api_calls/001.response.json)

Model: `gpt-6-astra`; response status: `completed`; input history items: 2. Provider usage: 1593 input + 15 output = 1608 tokens.

Model output — function request:

```json
{
  "id": "fc_04937b1591b5fc73016ade6bbaf5d887d094639ff5c21da6eb",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_QX8owWMwwgdkPjBziCzp2c8Q",
  "name": "list_source_documents"
}
```

Actual local tool result, supplied to the next API call:

```json
{
  "documents": [
    {
      "source_id": "DGCS-ELECTRONIC-20261025",
      "title": "إخراج القيد الإلكتروني | DGCS",
      "url": "https://www.dgcs.gov.lb/arabic/ekhraj-al-kaid-electronic",
      "captured_at_utc": "2026-10-25T18:13:13.389311+00:00",
      "sha256": "7aad73ece3544ef240d0a8b1fde7eccc30e09a6d72d33e6c7b7f8d8e5e2b33b6",
      "publication_date": null,
      "effective_from": null,
      "effective_until": null
    },
    {
      "source_id": "DGCS-LEAFLET-20261025",
      "title": "Official electronic-extract leaflet linked by DGCS",
      "url": "https://www.dgcs.gov.lb/Library/Assets/Gallery/Files/Leaflet.pdf",
      "captured_at_utc": "2026-10-25T18:13:40.739718+00:00",
      "sha256": "01ce28d2da96aa1acfbcc56c2e854692fcede7aebd60a2fb78761faef556bd20",
      "publication_date": null,
      "effective_from": null,
      "effective_until": null
    },
    {
      "source_id": "DGCS-REQUEST-FORM-20261025",
      "title": "طلب بيان قيد أو وثيقة من دائرة النفوس",
      "url": "https://www.dgcs.gov.lb/Library/Assets/Gallery/Files/ekhraj_qaid_electronic.pdf",
      "captured_at_utc": "2026-10-25T18:13:40.740356+00:00",
      "sha256": "5844b579632b328925f906354ff181fc95d1818e25c7dad664db53880bfbca3f",
      "publication_date": null,
      "effective_from": null,
      "effective_until": null
    },
    {
      "source_id": "DGCS-CIVIL-OFFICE-20261025",
      "title": "دوائر اقلام النفوس | DGCS",
      "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4",
      "captured_at_utc": "2026-10-25T18:13:40.740738+00:00",
      "sha256": "2e5729ec4c50bee19405a1e10d6ec64cc059a5586786a57a4c9db7819321be80",
      "publication_date": null,
      "effective_from": null,
      "effective_until": null
    }
  ]
}
```

### API call 2

[Full submitted input](api_calls/002.request.json) · [Retained provider response](api_calls/002.response.json)

Model: `gpt-6-astra`; response status: `completed`; input history items: 4. Provider usage: 2153 input + 29 output = 2182 tokens.

Model output — function request:

```json
{
  "id": "fc_04937b1591b5fc73016ade6bbc59e087d0bd11989a44f81e7f",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"source_id\":\"DGCS-ELECTRONIC-20261025\"}",
  "call_id": "call_zppPYI44YoFaWB6QzHom8jZc",
  "name": "read_source_document"
}
```

Actual local tool result, supplied to the next API call:

```json
{
  "source_id": "DGCS-ELECTRONIC-20261025",
  "title": "إخراج القيد الإلكتروني | DGCS",
  "url": "https://www.dgcs.gov.lb/arabic/ekhraj-al-kaid-electronic",
  "captured_at_utc": "2026-10-25T18:13:13.389311+00:00",
  "sha256": "7aad73ece3544ef240d0a8b1fde7eccc30e09a6d72d33e6c7b7f8d8e5e2b33b6",
  "publication_date": null,
  "effective_from": null,
  "effective_until": null,
  "passages": [
    {
      "passage_id": "E1",
      "locator": "HTML heading كيفية الحصول على إخراج قيد إلكتروني; first div.text paragraph (captured file line 221).",
      "text": "أطلقت المديرية العامة للأحوال الشخصية في وزارة الداخلية والبلديات خدمة \"الإخراج القيد الافرادي والعائلي الالكتروني\" بهدف تسهيل معاملات المواطنات والمواطنين للإستحصال على إخراج القيد بطريقة إلكترونية وسهلة تضمن وضوح المعلومات الواردة فيه، ودون تكبيدهم مبالغ مالية إضافية. كما تتيح هذه الخدمة الإلكترونية للمواطنات والمواطنين الحصول على إخراج القيد الإلكتروني من مكان القيد في المرة الأولى، ومن بعدها يمكنهم الإستحصال عليه من مكان السكن.",
      "extraction_method": "Deterministic HTML text extraction from the identified original fragment: HTML tags removed, entities decoded, line-wrap/whitespace runs collapsed; source wording retained without paraphrase."
    },
    {
      "passage_id": "E2",
      "locator": "HTML same heading; next two div.text paragraphs and original منشور / طلب بيان قيد download anchors (captured lines 223–224 and 256–264).",
      "text": "<div class=\"text\">للحصول على إخراج قيد إلكتروني، يمكن للمواطنات والمواطنين تحميل النموذج الجديد من \"طلب بيان القيد\" الموجود أدناه ومشاهدة الفيديو التوضيحي الذي يتضمّن تفاصيل عن كيفية الإستحصال عليه، كما يمكن تحميل المنشور للمزيد من المعلومات. </div>\n<div class=\"text\">إنّ الفيديو والمنشور هما جزء من الحملة الإعلانية التي أعدتها المديرية العامة للأحوال الشخصية لإطلاق خدمة إخراج القيد الإلكتروني.</div>\n<a href=\"/Library/Assets/Gallery/Files/Leaflet.pdf\" download=\"Leaflet\">\nمنشور\n</a>\n<a href=\"/Library/Assets/Gallery/Files/ekhraj_qaid_electronic.pdf\" download=\"Request Form\">\nطلب بيان قيد\n</a>",
      "extraction_method": "Original HTML fragment copied from the captured response; only CRLF line endings converted to LF and surrounding whitespace trimmed. Markup and empty cells are preserved."
    }
  ]
}
```

### API call 3

[Full submitted input](api_calls/003.request.json) · [Retained provider response](api_calls/003.response.json)

Model: `gpt-6-astra`; response status: `completed`; input history items: 6. Provider usage: 2791 input + 29 output = 2820 tokens.

Model output — function request:

```json
{
  "id": "fc_04937b1591b5fc73016ade6bbe25f487d0a540165ba837e7b1",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"source_id\":\"DGCS-LEAFLET-20261025\"}",
  "call_id": "call_zdD21K6FMyFoDJ9rKgZWTZ7w",
  "name": "read_source_document"
}
```

Actual local tool result, supplied to the next API call:

```json
{
  "source_id": "DGCS-LEAFLET-20261025",
  "title": "Official electronic-extract leaflet linked by DGCS",
  "url": "https://www.dgcs.gov.lb/Library/Assets/Gallery/Files/Leaflet.pdf",
  "captured_at_utc": "2026-10-25T18:13:40.739718+00:00",
  "sha256": "01ce28d2da96aa1acfbcc56c2e854692fcede7aebd60a2fb78761faef556bd20",
  "publication_date": null,
  "effective_from": null,
  "effective_until": null,
  "passages": [
    {
      "passage_id": "L1",
      "locator": "PDF page 2; heading للحصول على بيان القيد الافرادي الالكتروني; numbered section 1 and its في قلم النفوس paragraph.",
      "text": "للحصول على بيان القيد الافرادي الالكتروني\nالمستندات المرفقة واماكن انجازها\n١. للحصول على بيان القيد الالكتروني للمرة الاولى يجب القيام بما يلي:\nفي قلم النفوس\nطلب استحصال على بيان قيد من النموذج الجديد (ان النموذج الجديد متوفّر للتحميل على الموقع الرسمي للمديرية العامة للاحوال الشخصية www.dgcs.gov.lb حيث سيكون باستطاعة المختار أو صاحب العلاقة تعبئة الطلب الكترونياً ومن ثم طباعته او طباعة نموذج الطلب وتعبئته بخط اليد) موقعاً من قبل مختار مكان القيد اضافة الى صورتين شمسيتين مصدقتين حسب الاصول.",
      "extraction_method": "AI visual transcription checked against rendered original PDF pages; source wording retained with line wraps consolidated and ordinary Unicode Arabic characters replacing presentation glyphs. This is an excerpt transcription, not a source-authored summary; independent human transcription review is pending."
    },
    {
      "passage_id": "L2",
      "locator": "PDF page 2; numbered section 2 heading and prerequisite immediately below it.",
      "text": "٢. للحصول على بيان القيد الالكتروني\nمن مكان السكن وليس بالضرورة من مكان القيد يتوجب القيام بما يلي:\nان يكون المواطن حكماً قد سبق له أن استحصل، ومن مكان قيده، على بيان الكتروني.",
      "extraction_method": "AI visual transcription checked against rendered original PDF pages; source wording retained with line wraps consolidated and ordinary Unicode Arabic characters replacing presentation glyphs. This is an excerpt transcription, not a source-authored summary; independent human transcription review is pending."
    },
    {
      "passage_id": "L3",
      "locator": "PDF page 2, section 2 في قلم النفوس paragraph, continuing at the top of PDF page 3 through its two attachment bullets.",
      "text": "في قلم النفوس\nيتم تقديم طلب استحصال على بيان قيد من النموذج الجديد المتوفر على الموقع الرسمي للمديرية العامة للأحوال الشخصية www.dgcs.gov.lb وذلك عبر القيام بتعبئة الطلب الكترونياً من قبل صاحب العلاقة أو المختار ومن ثم طباعته او طباعة نموذج الطلب وتعبئته بخط اليد، على ان يكون الطلب موقعاً من قبل مختار المحلة حيث يرغب المواطن بتقديم الطلب ومن ثم تقديمه في قلم النفوس مع:\n• صورتين شمسيتين مصدقتين حسب الاصول\n• بيان قيد سابق الكتروني أو صورة واضحة عنه",
      "extraction_method": "AI visual transcription checked against rendered original PDF pages; source wording retained with line wraps consolidated and ordinary Unicode Arabic characters replacing presentation glyphs. This is an excerpt transcription, not a source-authored summary; independent human transcription review is pending."
    },
    {
      "passage_id": "L4",
      "locator": "PDF page 3; complete ملاحظات block, including the third overseas-application note.",
      "text": "ملاحظات\n• ينجز اصدار بيان القيد الالكتروني حصراً في أقلام النفوس.\n• في حال جرى أي تعديل على قيود المواطن بعد استحصاله على بيان القيد الالكتروني (زواج، طلاق، تصحيح قيود،...)، فيتوجب عليه الاستحصال مجدداً على البيان القيد الالكتروني من مكان قيده حصراً.\n• بالنسبة الى اللبنانيين المتواجدين خارج الاراضي اللبنانية، فبإمكانهم الحصول على بيانات القيد الالكترونية عبر توجيه رسالة الى المديرية العامة للأحوال الشخصية وذلك عن طريق السفارة اللبنانية في البلد الذي يقيمون فيه (يلزم توقيع السفير على الطلب وعلى الصورتين الشمسيتين).",
      "extraction_method": "AI visual transcription checked against rendered original PDF pages; source wording retained with line wraps consolidated and ordinary Unicode Arabic characters replacing presentation glyphs. This is an excerpt transcription, not a source-authored summary; independent human transcription review is pending."
    },
    {
      "passage_id": "L5",
      "locator": "PDF page 3; complete two-column table headed آلية سير المعاملة للمتواجدين على الأراضي اللبنانية and الرسم المتوجب في قلم النفوس.",
      "text": "آلية سير المعاملة للمتواجدين على الأراضي اللبنانية\nيقدم الطلب الى قلم النفوس\nالرسم المتوجب في قلم النفوس\n• طابع مالي بقيمة ١٠٠٠ ل.ل عدد ٢ على الاستدعاء\n• طابع مختار بقيمة ١٠٠٠ ل.ل\n• طابع مالي بقيمة ١٠٠٠ ل.ل على بيان القيد",
      "extraction_method": "AI visual transcription checked against rendered original PDF pages; source wording retained with line wraps consolidated and ordinary Unicode Arabic characters replacing presentation glyphs. This is an excerpt transcription, not a source-authored summary; independent human transcription review is pending. Table cells are transcribed in heading/value reading order; printed Arabic-Indic digits are retained."
    }
  ]
}
```

### API call 4

[Full submitted input](api_calls/004.request.json) · [Retained provider response](api_calls/004.response.json)

Model: `gpt-6-astra`; response status: `completed`; input history items: 8. Provider usage: 3997 input + 29 output = 4026 tokens.

Model output — function request:

```json
{
  "id": "fc_04937b1591b5fc73016ade6bbfc75087d0ab6c493d9d7bc5f5",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"source_id\":\"DGCS-REQUEST-FORM-20261025\"}",
  "call_id": "call_xHKacv7Elr1FfCS1x5x7xrim",
  "name": "read_source_document"
}
```

Actual local tool result, supplied to the next API call:

```json
{
  "source_id": "DGCS-REQUEST-FORM-20261025",
  "title": "طلب بيان قيد أو وثيقة من دائرة النفوس",
  "url": "https://www.dgcs.gov.lb/Library/Assets/Gallery/Files/ekhraj_qaid_electronic.pdf",
  "captured_at_utc": "2026-10-25T18:13:40.740356+00:00",
  "sha256": "5844b579632b328925f906354ff181fc95d1818e25c7dad664db53880bfbca3f",
  "publication_date": null,
  "effective_from": null,
  "effective_until": null,
  "passages": [
    {
      "passage_id": "F1",
      "locator": "PDF page 1; publisher heading at top right and centered form title immediately below.",
      "text": "الجمهورية اللبنانية\nوزارة الداخلية والبلديات\nالمديرية العامة للأحوال الشخصية\nطلب بيان قيد أو وثيقة من دائرة النفوس",
      "extraction_method": "AI visual transcription checked against rendered original PDF pages; source wording retained with line wraps consolidated and ordinary Unicode Arabic characters replacing presentation glyphs. This is an excerpt transcription, not a source-authored summary; independent human transcription review is pending."
    },
    {
      "passage_id": "F2",
      "locator": "PDF page 1; first fiscal-stamp box beside the applicant signature; second fiscal-stamp box and mukhtar-stamp box in the lower certification area.",
      "text": "طابع مالي\n1000 ل.ل\n\nطابع مالي\n1000 ل.ل\n\nطابع\nمختار",
      "extraction_method": "AI visual transcription checked against rendered original PDF pages; source wording retained with line wraps consolidated and ordinary Unicode Arabic characters replacing presentation glyphs. This is an excerpt transcription, not a source-authored summary; independent human transcription review is pending. Repeated fiscal-stamp wording comes from two separate printed boxes. Blank personal fields are not filled or transcribed as applicant facts."
    }
  ]
}
```

### API call 5

[Full submitted input](api_calls/005.request.json) · [Retained provider response](api_calls/005.response.json)

Model: `gpt-6-astra`; response status: `completed`; input history items: 10. Provider usage: 4438 input + 31 output = 4469 tokens.

Model output — function request:

```json
{
  "id": "fc_04937b1591b5fc73016ade6bc2870c87d08958cf0675c8a009",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"source_id\":\"DGCS-CIVIL-OFFICE-20261025\"}",
  "call_id": "call_MloQF8HyZnV5YgeC4msxGwB7",
  "name": "read_source_document"
}
```

Actual local tool result, supplied to the next API call:

```json
{
  "source_id": "DGCS-CIVIL-OFFICE-20261025",
  "title": "دوائر اقلام النفوس | DGCS",
  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4",
  "captured_at_utc": "2026-10-25T18:13:40.740738+00:00",
  "sha256": "2e5729ec4c50bee19405a1e10d6ec64cc059a5586786a57a4c9db7819321be80",
  "publication_date": null,
  "effective_from": null,
  "effective_until": null,
  "passages": [
    {
      "passage_id": "C1",
      "locator": "HTML toggle titled بيان قيد إفرادي; complete المستندات المرفقة وأماكن إنجازها and ملاحظات blocks before its table (captured lines 498–513).",
      "text": "المستندات المرفقة وأماكن إنجازها\nفي دائرة النفوس:\nيتوجب تقديم طلب استحصال على بيان قيد من مختار محلة القيد (استدعاء) إضافة الى صورتين مصدقتين حسب الأصول.\nفي مكتب ليبان بوست:\nيتوجب تقديم طلب بيان قيد صادر عن مختار محلة السكن أو القيد مملوء حسب الأصول بالإضافة الى صورتين شمسيتين مصدقتين من المختار ومدون عليهما الاسم الثلاثي لصاحب العلاقة ورقم ومحل قيده ومذهبه.\nملاحظات\nتنجز هذه المعاملة في أقلام النفوس.\nبالنسبة الى اللبنانيين المتواجدين خارج الأراضي اللبنانية بإمكانهم الحصول على بيانات قيد عبر توجيه رسالة الى المديرية العامة للأحوال الشخصية في بيروت يطلبون فيها تزويدهم بها، وذلك عن طريق السفارة اللبنانية في البلد ( يلزم توقيع السفير على الطلب وعلى الصورتين الشمسيتين ).",
      "extraction_method": "Deterministic HTML text extraction from the identified original fragment: HTML tags removed, entities decoded, line-wrap/whitespace runs collapsed; source wording retained without paraphrase."
    },
    {
      "passage_id": "C2",
      "locator": "HTML same بيان قيد إفرادي toggle; complete table, including the empty مدة إنجازه cell and الرسم المتوجب column (captured lines 515–542).",
      "text": "<table>\n    <thead>\n        <tr>\n            <td>آلية سير المعاملة للمتواجدين على الأراضي اللبنانية </td>\n            <td> مدة إنجازه </td>\n            <td> الرسم المتوجب </td>\n        </tr>\n    </thead>\n    <tbody>\n        <tr>\n            <td>\n            <ul>\n                <li> يقدم الطلب إلى قلم الدائرة أو الى أحد مكاتب ليبان بوست</li>\n            </ul>\n            </td>\n            <td>&nbsp; </td>\n            <td>\n            <strong>في قلم النفوس:</strong><br />\n            <ul>\n                <li>طابع مالي بقيمة 100 ألف ل.ل. على الاستدعاء</li>\n                <li>طابع مختار.</li>\n                <li>طابع مالي بقيمة 400 ألف ل.ل. على بيان القيد.</li>\n            </ul>\n            </td>\n        </tr>\n    </tbody>\n</table>",
      "extraction_method": "Original HTML fragment copied from the captured response; only CRLF line endings converted to LF and surrounding whitespace trimmed. Markup and empty cells are preserved."
    }
  ]
}
```

### API call 6

[Full submitted input](api_calls/006.request.json) · [Retained provider response](api_calls/006.response.json)

Model: `gpt-6-astra`; response status: `completed`; input history items: 12. Provider usage: 5240 input + 1225 output = 6465 tokens.

Model output — assistant message (channel: `unspecified`):

**للمرة الأولى، تقدّم الطلب في قلم نفوس مكان قيدك؛ وبعد إصدار بيان إلكتروني منه، يمكنك طلبه لاحقاً من مكان سكنك، بشرط ألا تكون بيانات قيدك قد تغيّرت.** الإصدار يتم حصراً في أقلام النفوس، وليس المقصود بـ«إلكتروني» أن المعاملة تُنجز كاملة عبر الإنترنت. [DGCS-ELECTRONIC-20261025#E1] [DGCS-LEAFLET-20261025#L2] [DGCS-LEAFLET-20261025#L4]

## مكان التقديم والمستندات

| الحالة | أين تقدّم؟ | المستندات بحسب منشور الخدمة الإلكترونية |
|---|---|---|
| **الإصدار الأول** | قلم نفوس **مكان القيد** | طلب بيان قيد من النموذج الجديد، **موقّع من مختار مكان القيد**، مع **صورتين شمسيتين مصدّقتين حسب الأصول**. [DGCS-ELECTRONIC-20261025#E1] [DGCS-LEAFLET-20261025#L1] |
| **طلب لاحق من مكان السكن** | قلم النفوس في مكان السكن، بعد أن تكون قد حصلت سابقاً على بيان إلكتروني من مكان قيدك | النموذج الجديد **موقّع من مختار المحلة حيث ترغب بتقديم الطلب**، مع **صورتين شمسيتين مصدّقتين حسب الأصول**، و**بيان قيد إلكتروني سابق أو صورة واضحة عنه**. [DGCS-LEAFLET-20261025#L2] [DGCS-LEAFLET-20261025#L3] |

يمكنك أنت أو المختار تعبئة النموذج إلكترونياً ثم طباعته، أو طباعته وتعبئته بخط اليد. [DGCS-LEAFLET-20261025#L1] [DGCS-LEAFLET-20261025#L3]

### إذا تغيّرت بيانات القيد بعد البيان السابق
إذا حصل تعديل، مثل **زواج أو طلاق أو تصحيح قيود**، يجب الحصول مجدداً على البيان الإلكتروني **من مكان القيد حصراً**؛ فلا ينطبق حينها خيار الاستخراج من مكان السكن. المنشور لا يحدّد قائمة مستندات مستقلة لهذه الحالة، ولا يبيّن إن كانت هناك مرفقات إضافية لإثبات التعديل؛ لذلك لا تكفي الأدلة للجزم بمتطلبات إضافية أو بالإعفاء منها. [DGCS-LEAFLET-20261025#L4]

## نموذج الطلب الرسمي
[تحميل نموذج «طلب بيان قيد أو وثيقة من دائرة النفوس» (PDF)](https://www.dgcs.gov.lb/Library/Assets/Gallery/Files/ekhraj_qaid_electronic.pdf)

هذا هو النموذج المرتبط بصفحة خدمة إخراج القيد الإلكتروني الرسمية. [DGCS-ELECTRONIC-20261025#E2] [DGCS-REQUEST-FORM-20261025#F1]

## الرسوم: توجد قيم مختلفة في المصادر
لا يمكن إعطاء مبلغ واحد على أنه الرسم النافذ حالياً، لأن المصادر المتاحة تعرض الآتي:

- **منشور الخدمة الإلكترونية:** طابعان ماليان بقيمة **1,000 ل.ل. لكل منهما** على الاستدعاء، وطابع مختار بقيمة **1,000 ل.ل.**، وطابع مالي بقيمة **1,000 ل.ل.** على البيان؛ أي مجموع الطوابع المذكورة **4,000 ل.ل.** [DGCS-LEAFLET-20261025#L5]
- **صفحة «دوائر أقلام النفوس»، تحت «بيان قيد إفرادي»:** طابع مالي بقيمة **100,000 ل.ل.** على الاستدعاء، و**طابع مختار غير محدّد القيمة**، وطابع مالي بقيمة **400,000 ل.ل.** على البيان؛ أي **500,000 ل.ل. إضافة إلى طابع المختار**. [DGCS-CIVIL-OFFICE-20261025#C2]

النسخ المتاحة محفوظة بتاريخ **25 تشرين الأول 2026**، لكن تاريخ نشر هذه الأحكام وبداية سريانها غير مثبتين في بيانات المصادر؛ وتاريخ الحفظ لا يثبت أيّ الرسوم أحدث أو نافذ. لذا يُستحسن تأكيد قيمة الطوابع لدى قلم النفوس قبل شرائها.

## مدة الإنجاز
**لا توجد مدة محدّدة يمكن إثباتها من المصادر المتاحة.** خانة «مدة إنجازه» في جدول بيان القيد الإفرادي فارغة، ومنشور الخدمة الإلكترونية لا يذكر مهلة إنجاز. [DGCS-CIVIL-OFFICE-20261025#C2] [DGCS-LEAFLET-20261025#L5]

**تنبيه بشأن ليبان بوست:** صفحة بيان القيد الإفرادي العامة تذكر إمكان تقديم الطلب عبر ليبان بوست، لكن منشور الخدمة الإلكترونية يوجّه إلى قلم النفوس ويؤكد حصرية الإصدار فيه؛ لذلك لا أعدّ الصفحة العامة وحدها دليلاً كافياً على إتاحة مسار ليبان بوست لهذه الخدمة الإلكترونية تحديداً. [DGCS-CIVIL-OFFICE-20261025#C1] [DGCS-CIVIL-OFFICE-20261025#C2] [DGCS-LEAFLET-20261025#L4] [DGCS-LEAFLET-20261025#L5]

هذه معلومات من النسخ المحفوظة للمصادر الرسمية، وليست تحققاً مباشراً من الموقع؛ ولم يُقدَّم أي طلب.

## Recorded evaluation

The three automatic checks passed: authentic source observations, citation-reference integrity and unchanged source state. Semantic correctness, citation support, inquiry boundaries and Quality await independent human review. Formal task success remains `null`.

[Exact final answer](final_answer.md) · [Pending evaluation](evaluation.pending.json) · [Unfilled human-review template](review.template.json) · [Private run record](record.json)
