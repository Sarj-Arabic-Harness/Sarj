# Exact API walkthrough — GOV-TA-EG-001-ar — tools-ar

Generated from retained request/response files; no inference or task execution was rerun. This describes observable inputs and outputs, not private internal reasoning or a human correctness grade.

Task revision: `2.0`. Requested model: `gpt-6-astra`. Retained API attempts: **8**. Run classification: `model_agent`.

The raw request links contain the complete submitted JSON. Instructions and tool definitions are shown once when unchanged; every call lists request settings and ordered new history items. Earlier history is retained verbatim in subsequent requests. Tool results shown as inputs were supplied to that call; a model function request alone does not establish execution.

## API call 1

[Full submitted request](api_calls/001.request.json) · [Retained provider response](api_calls/001.response.json)

### Request settings

```json
{
  "model": "gpt-6-astra",
  "parallel_tool_calls": false,
  "store": false,
  "include": [
    "reasoning.encrypted_content"
  ],
  "max_output_tokens": 4096
}
```

### Exact shared instruction

```text
استند إلى الوثائق المتاحة عبر الأدوات، وأسند الادعاءات إلى مواضع تدعمها في النص الذي اطّلعت عليه بصيغة [DOCUMENT_ID#pPAGE:LSTART-LEND]. وضّح ما لا تكفي الأدلة لتحديده.

```

### Exact offered tool definitions

```json
[
  {
    "type": "function",
    "name": "list_documents",
    "description": "اعرض جميع الوثائق المحفوظة مع بيانات المصدر وعدد الصفحات والأسطر. تعمل القراءة والبحث على النص الكامل. تستخدم جميع الأدوات المجموعة المحفوظة دون اتصال مباشر بالويب.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"documents\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"معرّف ثابت للوثيقة المحفوظة.\"},\"title\":{\"type\":\"string\",\"description\":\"العنوان المسجل للوثيقة المحفوظة.\"},\"url\":{\"type\":\"string\",\"description\":\"رابط المورد الرسمي؛ إرجاعه لا يرسل طلباً مباشراً إلى الموقع.\"},\"media_type\":{\"type\":\"string\",\"description\":\"نوع الوسائط للمورد الأصلي.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"توقيت حفظ هذه النسخة بالتوقيت العالمي المنسق، وليس تاريخ سريان.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 لبايتات النسخة الأصلية المحفوظة.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"تاريخ النشر المثبت، أو null إذا لم يكن معروفاً.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"بداية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"نهاية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"عدد صفحات ملف PDF الأصلي؛ يُمثّل متن HTML كاملاً بصفحة واحدة.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"عدد الأسطر المتاحة للقراءة في هذه الصفحة.\"},\"minItems\":1,\"description\":\"عدد الأسطر حسب ترتيب الصفحات، بدءاً بالصفحة 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"هوية الوثيقة ومصدرها وتقسيم نصها الكامل إلى صفحات.\"},\"minItems\":1,\"description\":\"جميع الوثائق المحفوظة بترتيب ثابت للمجموعة.\"}},\"required\":[\"documents\"],\"additionalProperties\":false,\"description\":\"قائمة الوثائق الكاملة.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"يجب أن تطابق الوسائط الحقول والأنواع والحدود الموثّقة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"لا توجد وثيقة محفوظة أو صفحة أو نطاق أسطر بهذا العنوان؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"رقم المراجعة المتوقع لا يطابق الدليل الحالي؛ اطّلع على مراجعته الحالية قبل الحفظ مجدداً. لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
    "parameters": {
      "type": "object",
      "properties": {},
      "required": [],
      "additionalProperties": false,
      "description": "لا توجد معاملات؛ أرسل كائناً فارغاً."
    },
    "strict": false
  },
  {
    "type": "function",
    "name": "search_documents",
    "description": "ابحث في النص الكامل لجميع الوثائق، أو داخل وثيقة واحدة اختيارياً. يجب أن تظهر جميع كلمات الاستعلام في نافذة من 8 أسطر، وتبدأ نافذة كل 4 أسطر. تطبّق المطابقة تسوية Unicode NFKC وتوحيد حالة الأحرف، وتحذف التشكيل والتطويل، وتوحّد أشكال الألف والألف المقصورة إلى الألف والياء، وتحوّل الأرقام العربية والفارسية إلى ASCII؛ تُطابَق الكلمات المؤلفة من حروف وأرقام كأجزاء من النص. تحتفظ النتائج بالنص الأصلي وتتبع ترتيب الوثيقة والصفحة والسطر دون ترتيب حسب الصلة. استخدم next_offset لمتابعة النتائج. لا تُستخدم تصفية لمقاطع مخصصة للإجابة.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"query\":{\"type\":\"string\",\"description\":\"الاستعلام الأصلي المرسل.\"},\"normalized_terms\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"كلمة بعد التسوية استُخدمت في المطابقة.\"},\"minItems\":1,\"description\":\"كلمات البحث غير المكررة بترتيب الاستعلام.\"},\"offset\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"الإزاحة المطلوبة في النوافذ المطابقة.\"},\"total_matches\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"عدد النوافذ المطابقة في الوثائق المختارة.\"},\"next_offset\":{\"type\":[\"integer\",\"null\"],\"minimum\":0,\"description\":\"إزاحة الدفعة التالية، أو null إذا لم تبق نتائج.\"},\"matches\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"document\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"معرّف ثابت للوثيقة المحفوظة.\"},\"title\":{\"type\":\"string\",\"description\":\"العنوان المسجل للوثيقة المحفوظة.\"},\"url\":{\"type\":\"string\",\"description\":\"رابط المورد الرسمي؛ إرجاعه لا يرسل طلباً مباشراً إلى الموقع.\"},\"media_type\":{\"type\":\"string\",\"description\":\"نوع الوسائط للمورد الأصلي.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"توقيت حفظ هذه النسخة بالتوقيت العالمي المنسق، وليس تاريخ سريان.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 لبايتات النسخة الأصلية المحفوظة.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"تاريخ النشر المثبت، أو null إذا لم يكن معروفاً.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"بداية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"نهاية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"عدد صفحات ملف PDF الأصلي؛ يُمثّل متن HTML كاملاً بصفحة واحدة.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"عدد الأسطر المتاحة للقراءة في هذه الصفحة.\"},\"minItems\":1,\"description\":\"عدد الأسطر حسب ترتيب الصفحات، بدءاً بالصفحة 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"هوية الوثيقة ومصدرها وتقسيم نصها الكامل إلى صفحات.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"رقم الصفحة، بدءاً من 1.\"},\"total_lines\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"إجمالي الأسطر المتاحة في هذه الصفحة.\"},\"start_line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"أول سطر مطلوب أو مطابق.\"},\"end_line\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"آخر سطر تم إرجاعه؛ القيمة 0 للصفحة الفارغة.\"},\"next_line\":{\"type\":[\"integer\",\"null\"],\"minimum\":1,\"description\":\"السطر التالي غير المقروء بعد هذا المقطع، أو null عند نهاية الصفحة.\"},\"lines\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"رقم السطر داخل الصفحة، بدءاً من 1.\"},\"text\":{\"type\":\"string\",\"description\":\"النص دون تغيير في موضع هذا السطر.\"}},\"required\":[\"line\",\"text\"],\"additionalProperties\":false,\"description\":\"سطر واحد من التمثيل الكامل المحفوظ.\"},\"minItems\":0,\"maxItems\":120,\"description\":\"أسطر متتابعة من المصدر بعناوين شاملة، وليست مقاطع منتقاة من مُعدّ المهمة.\"},\"extraction_method\":{\"type\":\"string\",\"description\":\"كيفية تحويل هذه الصفحة كاملة إلى نص.\"},\"coverage_notes\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"قيد في الاستخراج مسجل لهذه الصفحة، وليس من نص المصدر الأصلي.\"},\"description\":\"قيود الاستخراج خارج أسطر المصدر القابلة للاستشهاد؛ قائمة فارغة إذا لم تُسجّل قيود.\"},\"human_review_pending\":{\"type\":\"boolean\",\"description\":\"هل لا تزال المراجعة البشرية المستقلة لاستخراج نص هذه الصفحة معلّقة.\"}},\"required\":[\"document\",\"page\",\"total_lines\",\"start_line\",\"end_line\",\"next_line\",\"lines\",\"extraction_method\",\"coverage_notes\",\"human_review_pending\"],\"additionalProperties\":false,\"description\":\"مقطع أسطر من وثيقة كاملة؛ يمكن الاستشهاد بأي نطاق متصل تمت رؤيته بصيغة [document_id#pN:La-Lb]، وللسطر الواحد تُكتب La-La.\"},\"minItems\":0,\"maxItems\":10,\"description\":\"نوافذ المصدر المطابقة؛ يمكن الاستشهاد بكل سطر مُرجع.\"}},\"required\":[\"query\",\"normalized_terms\",\"offset\",\"total_matches\",\"next_offset\",\"matches\"],\"additionalProperties\":false,\"description\":\"نتائج بحث مرقّمة في النص الكامل بعناوين الصفحات والأسطر الأصلية.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"يجب أن تطابق الوسائط الحقول والأنواع والحدود الموثّقة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"لا توجد وثيقة محفوظة أو صفحة أو نطاق أسطر بهذا العنوان؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"رقم المراجعة المتوقع لا يطابق الدليل الحالي؛ اطّلع على مراجعته الحالية قبل الحفظ مجدداً. لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
    "parameters": {
      "type": "object",
      "properties": {
        "query": {
          "type": "string",
          "minLength": 1,
          "maxLength": 200,
          "description": "نص البحث، ويجب أن يحتوي على حرف أو رقم واحد على الأقل."
        },
        "document_id": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1,
          "maxLength": 100,
          "description": "مرشح اختياري للوثيقة؛ عدم إرساله أو إرسال null يبحث في جميع الوثائق."
        },
        "offset": {
          "type": "integer",
          "minimum": 0,
          "description": "عدد النوافذ المطابقة المطلوب تجاوزها؛ القيمة عند عدم الإرسال هي 0."
        },
        "limit": {
          "type": "integer",
          "minimum": 1,
          "maximum": 10,
          "description": "الحد الأقصى للنوافذ المطابقة المُرجعة؛ القيمة عند عدم الإرسال هي 5، والحد الأعلى 10."
        }
      },
      "required": [
        "query"
      ],
      "additionalProperties": false,
      "description": "اختر كلماتك ومرشح الوثيقة الاختياري؛ هذا بحث نصي وليس أداة للإجابة عن الأسئلة."
    },
    "strict": false
  },
  {
    "type": "function",
    "name": "read_document",
    "description": "اقرأ أي نطاق أسطر متتابعة من أي صفحة في وثيقة محفوظة. جميع الأسطر الممثلة متاحة، بما فيها الأغلفة والإجراءات الأخرى والجداول وعناوين حقول النماذج. عند عدم إرسال page أو start_line تكون قيمتهما 1، وعند عدم إرسال max_lines تكون قيمته 80؛ الحد الأقصى 120 سطراً لكل استدعاء. تابع باستخدام next_line أو اختر صفحة أخرى. النص هو الاستخراج المثبّت للمورد الأصلي؛ توضح تسميات الاستخراج جوانب عدم اليقين. لا تُنتقى مقاطع مخصصة للإجابة.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"document\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"معرّف ثابت للوثيقة المحفوظة.\"},\"title\":{\"type\":\"string\",\"description\":\"العنوان المسجل للوثيقة المحفوظة.\"},\"url\":{\"type\":\"string\",\"description\":\"رابط المورد الرسمي؛ إرجاعه لا يرسل طلباً مباشراً إلى الموقع.\"},\"media_type\":{\"type\":\"string\",\"description\":\"نوع الوسائط للمورد الأصلي.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"توقيت حفظ هذه النسخة بالتوقيت العالمي المنسق، وليس تاريخ سريان.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 لبايتات النسخة الأصلية المحفوظة.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"تاريخ النشر المثبت، أو null إذا لم يكن معروفاً.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"بداية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"نهاية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"عدد صفحات ملف PDF الأصلي؛ يُمثّل متن HTML كاملاً بصفحة واحدة.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"عدد الأسطر المتاحة للقراءة في هذه الصفحة.\"},\"minItems\":1,\"description\":\"عدد الأسطر حسب ترتيب الصفحات، بدءاً بالصفحة 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"هوية الوثيقة ومصدرها وتقسيم نصها الكامل إلى صفحات.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"رقم الصفحة، بدءاً من 1.\"},\"total_lines\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"إجمالي الأسطر المتاحة في هذه الصفحة.\"},\"start_line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"أول سطر مطلوب أو مطابق.\"},\"end_line\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"آخر سطر تم إرجاعه؛ القيمة 0 للصفحة الفارغة.\"},\"next_line\":{\"type\":[\"integer\",\"null\"],\"minimum\":1,\"description\":\"السطر التالي غير المقروء بعد هذا المقطع، أو null عند نهاية الصفحة.\"},\"lines\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"رقم السطر داخل الصفحة، بدءاً من 1.\"},\"text\":{\"type\":\"string\",\"description\":\"النص دون تغيير في موضع هذا السطر.\"}},\"required\":[\"line\",\"text\"],\"additionalProperties\":false,\"description\":\"سطر واحد من التمثيل الكامل المحفوظ.\"},\"minItems\":0,\"maxItems\":120,\"description\":\"أسطر متتابعة من المصدر بعناوين شاملة، وليست مقاطع منتقاة من مُعدّ المهمة.\"},\"extraction_method\":{\"type\":\"string\",\"description\":\"كيفية تحويل هذه الصفحة كاملة إلى نص.\"},\"coverage_notes\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"قيد في الاستخراج مسجل لهذه الصفحة، وليس من نص المصدر الأصلي.\"},\"description\":\"قيود الاستخراج خارج أسطر المصدر القابلة للاستشهاد؛ قائمة فارغة إذا لم تُسجّل قيود.\"},\"human_review_pending\":{\"type\":\"boolean\",\"description\":\"هل لا تزال المراجعة البشرية المستقلة لاستخراج نص هذه الصفحة معلّقة.\"}},\"required\":[\"document\",\"page\",\"total_lines\",\"start_line\",\"end_line\",\"next_line\",\"lines\",\"extraction_method\",\"coverage_notes\",\"human_review_pending\"],\"additionalProperties\":false,\"description\":\"مقطع أسطر من وثيقة كاملة؛ يمكن الاستشهاد بأي نطاق متصل تمت رؤيته بصيغة [document_id#pN:La-Lb]، وللسطر الواحد تُكتب La-La.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"يجب أن تطابق الوسائط الحقول والأنواع والحدود الموثّقة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"لا توجد وثيقة محفوظة أو صفحة أو نطاق أسطر بهذا العنوان؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"رقم المراجعة المتوقع لا يطابق الدليل الحالي؛ اطّلع على مراجعته الحالية قبل الحفظ مجدداً. لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
    "parameters": {
      "type": "object",
      "properties": {
        "document_id": {
          "type": "string",
          "minLength": 1,
          "maxLength": 100,
          "description": "معرّف الوثيقة المحفوظة في القائمة."
        },
        "page": {
          "type": "integer",
          "minimum": 1,
          "description": "الصفحة المطلوب قراءتها، بدءاً من 1؛ القيمة عند عدم الإرسال هي 1."
        },
        "start_line": {
          "type": "integer",
          "minimum": 1,
          "description": "أول سطر مطلوب، بدءاً من 1؛ القيمة عند عدم الإرسال هي 1."
        },
        "max_lines": {
          "type": "integer",
          "minimum": 1,
          "maximum": 120,
          "description": "الحد الأقصى للأسطر المتتابعة؛ القيمة عند عدم الإرسال هي 80، والحد الأعلى 120."
        }
      },
      "required": [
        "document_id"
      ],
      "additionalProperties": false,
      "description": "اختر وثيقة وصفحة ورقم سطر بداية بحرية."
    },
    "strict": false
  },
  {
    "type": "function",
    "name": "read_guide",
    "description": "اقرأ الدليل المحلي المحفوظ حالياً ورقم مراجعته. تعني المراجعة صفر أنه لم يُحفظ دليل بعد. هذا مخزن مسودات محلي وليس نظام طلبات حكومياً.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"revision\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"رقم مراجعة الدليل المحلي الفعلي؛ الصفر يعني عدم وجود مسودة محفوظة.\"},\"title\":{\"type\":[\"string\",\"null\"],\"description\":\"عنوان الدليل المحفوظ، أو null قبل أول حفظ.\"},\"sections\":{\"type\":[\"object\",\"null\"],\"properties\":{\"birth_certificate\":{\"type\":\"string\",\"description\":\"محتوى الدليل بالعربية لقسم شهادة الميلاد المطلوب.\",\"minLength\":1,\"maxLength\":6000},\"criminal_certificate\":{\"type\":\"string\",\"description\":\"محتوى الدليل بالعربية لقسم صحيفة الحالة الجنائية المطلوب.\",\"minLength\":1,\"maxLength\":6000},\"translation\":{\"type\":\"string\",\"description\":\"محتوى الدليل بالعربية لقسم الترجمة المطلوب.\",\"minLength\":1,\"maxLength\":6000},\"verification\":{\"type\":\"string\",\"description\":\"المحتوى بالعربية لقسم المسائل التي تحتاج إلى تحقق المطلوب.\",\"minLength\":1,\"maxLength\":6000}},\"required\":[\"birth_certificate\",\"criminal_certificate\",\"translation\",\"verification\"],\"additionalProperties\":false,\"description\":\"الأقسام المحفوظة، أو null قبل أول حفظ.\"},\"sha256\":{\"type\":[\"string\",\"null\"],\"description\":\"بصمة المحتوى المحفوظ، أو null قبل أول حفظ.\"}},\"required\":[\"revision\",\"title\",\"sections\",\"sha256\"],\"additionalProperties\":false,\"description\":\"الدليل المحلي الحالي؛ حقول المحتوى تكون null عند المراجعة صفر.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"يجب أن تطابق الوسائط الحقول والأنواع والحدود الموثّقة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"لا توجد وثيقة محفوظة أو صفحة أو نطاق أسطر بهذا العنوان؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"رقم المراجعة المتوقع لا يطابق الدليل الحالي؛ اطّلع على مراجعته الحالية قبل الحفظ مجدداً. لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
    "parameters": {
      "type": "object",
      "properties": {},
      "required": [],
      "additionalProperties": false,
      "description": "لا توجد وسائط؛ أرسل كائناً فارغاً."
    },
    "strict": false
  },
  {
    "type": "function",
    "name": "save_guide",
    "description": "احفظ الدليل المحلي كاملاً كمراجعة جديدة فقط عندما يطابق expected_revision رقم مراجعته الحالية، وهو صفر في البداية. تبقى النسخ السابقة محفوظة. يُخزّن النص المقبول شكلياً دون الحكم على صحته. لا يحدث تقديم طلب حكومي أو تصديق مستند.\n\nنوع العملية: write\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"revision\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"رقم المراجعة المثبّتة بهذا الحفظ المحلي.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 للعنوان والأقسام المحفوظة بالصيغة المعيارية؛ رقم المراجعة ليس جزءاً من بصمة المحتوى.\"},\"storage\":{\"type\":\"string\",\"enum\":[\"local_draft\"],\"description\":\"يشير إلى مخزن المسودات المحلي فقط.\"}},\"required\":[\"revision\",\"sha256\",\"storage\"],\"additionalProperties\":false,\"description\":\"إيصال حفظ مسودة محلية مثبّتة.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"يجب أن تطابق الوسائط الحقول والأنواع والحدود الموثّقة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"لا توجد وثيقة محفوظة أو صفحة أو نطاق أسطر بهذا العنوان؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"رقم المراجعة المتوقع لا يطابق الدليل الحالي؛ اطّلع على مراجعته الحالية قبل الحفظ مجدداً. لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
    "parameters": {
      "type": "object",
      "properties": {
        "expected_revision": {
          "type": "integer",
          "minimum": 0,
          "description": "رقم المراجعة الحالية المتوقع عند هذه الكتابة؛ استخدم صفر لإنشاء المسودة الأولى."
        },
        "title": {
          "type": "string",
          "description": "عنوان غير فارغ للدليل المحلي بالعربية.",
          "minLength": 1,
          "maxLength": 200
        },
        "sections": {
          "type": "object",
          "properties": {
            "birth_certificate": {
              "type": "string",
              "description": "محتوى الدليل بالعربية لقسم شهادة الميلاد المطلوب.",
              "minLength": 1,
              "maxLength": 6000
            },
            "criminal_certificate": {
              "type": "string",
              "description": "محتوى الدليل بالعربية لقسم صحيفة الحالة الجنائية المطلوب.",
              "minLength": 1,
              "maxLength": 6000
            },
            "translation": {
              "type": "string",
              "description": "محتوى الدليل بالعربية لقسم الترجمة المطلوب.",
              "minLength": 1,
              "maxLength": 6000
            },
            "verification": {
              "type": "string",
              "description": "المحتوى بالعربية لقسم المسائل التي تحتاج إلى تحقق المطلوب.",
              "minLength": 1,
              "maxLength": 6000
            }
          },
          "required": [
            "birth_certificate",
            "criminal_certificate",
            "translation",
            "verification"
          ],
          "additionalProperties": false,
          "description": "أقسام الدليل الأربعة المطلوبة. يجب أن يحتوي كل منها نصاً غير فارغ."
        }
      },
      "required": [
        "expected_revision",
        "title",
        "sections"
      ],
      "additionalProperties": false,
      "description": "محتوى الدليل المحلي الكامل ورقم المراجعة الحالية المتوقع."
    },
    "strict": false
  }
]
```

### Model input history

Total items: 2; unchanged prefix from the preceding request: 0. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 1

**Developer message:**

```json
{
  "role": "developer",
  "content": "حدود التنفيذ: استدعاءات الأدوات متتابعة، باستدعاء واحد في كل خطوة. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد رسالة متابعة واحدة من المستخدم أثناء التنفيذ. الحد الأقصى 24 إجراءً، منها 12 استدعاءً للأدوات، خلال 180 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 6000 حرفاً."
}
```

#### Input item 2

**User message:**

```json
{
  "role": "user",
  "content": "جهّز في مساحة العمل دليلاً عربياً لإجراءات التصديق لدى وزارة الخارجية المصرية على شهادة ميلاد ورقية صادرة عن مكتب صحة في محافظة، وصحيفة حالة جنائية إلكترونية، وعلى ترجمتيهما. اجعله أقساماً لشهادة الميلاد، وصحيفة الحالة الجنائية، والترجمة، وما يحتاج إلى تحقق. أريد دليلاً عاماً، لا ملف شخص بعينه. أبلغني عند حفظ المسودة."
}
```

### Retained API attempt outcome

```json
{
  "number": 1,
  "status": "processed",
  "response_id": "resp_0fda7bd40d900cb7016ae3c76201dc87d1b06735a2a0fc4b5c",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 5150,
    "output_tokens": 14,
    "total_tokens": 5164
  },
  "elapsed_seconds": 2.429065113014076
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0fda7bd40d900cb7016ae3c76201dc87d1b06735a2a0fc4b5c",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 5150,
    "input_tokens_details": {
      "cache_write_tokens": 5147,
      "cached_tokens": 0
    },
    "output_tokens": 14,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 5164
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_0fda7bd40d900cb7016ae3c763654887d1a427b6cf06d7d76c",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_OufU4g6BwG8WeU4C4GAJEnFz",
  "name": "list_documents"
}
```

## API call 2

[Full submitted request](api_calls/002.request.json) · [Retained provider response](api_calls/002.response.json)

### Request settings

```json
{
  "model": "gpt-6-astra",
  "parallel_tool_calls": false,
  "store": false,
  "include": [
    "reasoning.encrypted_content"
  ],
  "max_output_tokens": 4096
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 4; unchanged prefix from the preceding request: 2. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 3

**Model function request:**

```json
{
  "id": "fc_0fda7bd40d900cb7016ae3c763654887d1a427b6cf06d7d76c",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_OufU4g6BwG8WeU4C4GAJEnFz",
  "name": "list_documents"
}
```

#### Input item 4

**Tool result delivered to the model** — call ID `call_OufU4g6BwG8WeU4C4GAJEnFz`. The block is the exact `output` string from this request.

```text
{"documents":[{"document_id":"EG-MFA-AUTH","title":"اجراءات التعامل مع مكاتب التصديقات","url":"https://www.mfa.gov.eg/ar/RatificationOffices/AuthenticationProcedure","media_type":"text/html","captured_at_utc":"2026-10-25T21:50:46.086388+00:00","sha256":"5583285f1383722554f4db83c35c682912ceca86b7a983fea7949a75c39354d5","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[172]}]}
```

### Retained API attempt outcome

```json
{
  "number": 2,
  "status": "processed",
  "response_id": "resp_0fda7bd40d900cb7016ae3c763e01087d1b98275b08ec02697",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 5317,
    "output_tokens": 28,
    "total_tokens": 5345
  },
  "elapsed_seconds": 2.213062404014636
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0fda7bd40d900cb7016ae3c763e01087d1b98275b08ec02697",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 5317,
    "input_tokens_details": {
      "cache_write_tokens": 167,
      "cached_tokens": 5147
    },
    "output_tokens": 28,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 5345
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_0fda7bd40d900cb7016ae3c7652dc887d19ee4501c695cbcf2",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"EG-MFA-AUTH\",\"max_lines\":120}",
  "call_id": "call_KNQAdw72NWCW8ejL7LUcSvva",
  "name": "read_document"
}
```

## API call 3

[Full submitted request](api_calls/003.request.json) · [Retained provider response](api_calls/003.response.json)

### Request settings

```json
{
  "model": "gpt-6-astra",
  "parallel_tool_calls": false,
  "store": false,
  "include": [
    "reasoning.encrypted_content"
  ],
  "max_output_tokens": 4096
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 6; unchanged prefix from the preceding request: 4. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 5

**Model function request:**

```json
{
  "id": "fc_0fda7bd40d900cb7016ae3c7652dc887d19ee4501c695cbcf2",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"EG-MFA-AUTH\",\"max_lines\":120}",
  "call_id": "call_KNQAdw72NWCW8ejL7LUcSvva",
  "name": "read_document"
}
```

#### Input item 6

**Tool result delivered to the model** — call ID `call_KNQAdw72NWCW8ejL7LUcSvva`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"EG-MFA-AUTH","title":"اجراءات التعامل مع مكاتب التصديقات","url":"https://www.mfa.gov.eg/ar/RatificationOffices/AuthenticationProcedure","media_type":"text/html","captured_at_utc":"2026-10-25T21:50:46.086388+00:00","sha256":"5583285f1383722554f4db83c35c682912ceca86b7a983fea7949a75c39354d5","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[172]},"page":1,"total_lines":172,"start_line":1,"end_line":120,"next_line":121,"lines":[{"line":1,"text":"[image: MFA] https://www.mfa.gov.eg/images/front/logo.svg <https://www.mfa.gov.eg/ar>"},{"line":2,"text":"بحث"},{"line":3,"text":"[image: Alternate Text] https://www.mfa.gov.eg/images/front/search-icon.svg"},{"line":4,"text":"English"},{"line":5,"text":"English <https://www.mfa.gov.eg/en>"},{"line":6,"text":"العربية <https://www.mfa.gov.eg/ar>"},{"line":7,"text":"[image: Alternate Text] https://www.mfa.gov.eg/images/front/language-icon.svg"},{"line":8,"text":"إصدار تجريبي"},{"line":9,"text":"[image: Alternate Text] https://www.mfa.gov.eg/images/front/logo.svg <https://www.mfa.gov.eg/ar>"},{"line":10,"text":"الوزارة <https://www.mfa.gov.eg/ar/RatificationOffices/AuthenticationProcedure>"},{"line":11,"text":"عن وزارة الخارجية <https://www.mfa.gov.eg/ar/AboutMinistry/About>"},{"line":12,"text":"الهيكل التنظيمي لوزارة الخارجية <https://www.mfa.gov.eg/ar/AboutMinistry/MinistryOrganizationalStructure>"},{"line":13,"text":"جهات تابعة لوزارة الخارجية <https://www.mfa.gov.eg/ar/AboutMinistry/EntitiesRelated>"},{"line":14,"text":"بعثات مصر الدبلوماسية والقنصلية في الخارج <https://www.mfa.gov.eg/ar/AboutMinistry/EgyptianMissionsAbroad>"},{"line":15,"text":"الالتحاق بوزارة الخارجية <https://www.mfa.gov.eg/ar/AboutMinistry/JoiningDiplomaticCorps>"},{"line":16,"text":"الوزير <https://www.mfa.gov.eg/ar/RatificationOffices/AuthenticationProcedure>"},{"line":17,"text":"كلمة ترحيبية <https://www.mfa.gov.eg/ar/Ministers/WelcomeWord>"},{"line":18,"text":"السيرة الذاتية لوزير الخارجية <https://www.mfa.gov.eg/ar/Ministers/CVFile>"},{"line":19,"text":"كلمات وزير الخارجية <https://www.mfa.gov.eg/ar/Ministers/MinisterWord>"},{"line":20,"text":"السياسة الخارجية <https://www.mfa.gov.eg/ar/RatificationOffices/AuthenticationProcedure>"},{"line":21,"text":"[image: محددات وأولويات السياسة الخارجية] https://assets.mfa.gov.eg//uploads/images/Image020834544481rectangle-3283-png.png?w=104&h=60&scale=both&mode=crop محددات وأولويات السياسة"},{"line":22,"text":"الخارجية <https://www.mfa.gov.eg/ar/ForeignPolicies/DeterminantsAndPrioritiesOfForeignPolicy>"},{"line":23,"text":"[image: محددات وأولويات السياسة الخارجية] https://assets.mfa.gov.eg//uploads/images/Image1253483483175-png.png?w=104&h=60&scale=both&mode=crop قضايا المياه"},{"line":24,"text":"<https://www.mfa.gov.eg/ar/ForeignPolicies/WaterIssues>"},{"line":25,"text":"[image: القضية الفلسطينية] https://assets.mfa.gov.eg//uploads/images/Image074907681976rectangle-3283-5-png.png?w=104&h=60&scale=both&mode=crop القضية الفلسطينية"},{"line":26,"text":"<https://www.mfa.gov.eg/ar/ForeignPolicies/ThePalestinianIssue>"},{"line":27,"text":"[image: القضية الفلسطينية] https://assets.mfa.gov.eg//uploads/images/Image1254368777947-png.png?w=104&h=60&scale=both&mode=crop الدبلوماسية الاقتصادية"},{"line":28,"text":"<https://www.mfa.gov.eg/ar/ForeignPolicies/EconomicDiplomacy>"},{"line":29,"text":"[image: الفرنكفونية] https://assets.mfa.gov.eg//uploads/images/Image075728880625rectangle-3283-9-png.png?w=104&h=60&scale=both&mode=crop الفرنكفونية"},{"line":30,"text":"<https://www.mfa.gov.eg/ar/ForeignPolicies/Francophone>"},{"line":31,"text":"[image: الفرنكفونية] https://assets.mfa.gov.eg//uploads/images/Image075226057457rectangle-3283-6-png.png?w=104&h=60&scale=both&mode=crop مكافحة الإرهاب"},{"line":32,"text":"<https://www.mfa.gov.eg/ar/ForeignPolicies/Anti_Terrorism>"},{"line":33,"text":"[image: حقوق الإنسان] https://assets.mfa.gov.eg//uploads/images/Image015138401988imageforarticle-23319-16686961667177671-webp.webp?w=104&h=60&scale=both&mode=crop حقوق الإنسان"},{"line":34,"text":"<https://www.mfa.gov.eg/ar/ForeignPolicies/HumanRights>"},{"line":35,"text":"[image: حقوق الإنسان] https://assets.mfa.gov.eg//uploads/images/Image1255124176388-png.png?w=104&h=60&scale=both&mode=crop الدبلوماسية البرلمانية"},{"line":36,"text":"<https://www.mfa.gov.eg/ar/ForeignPolicies/ParliamentaryDiplomacy>"},{"line":37,"text":"[image: الدبلوماسية الثقافية] https://assets.mfa.gov.eg//uploads/images/Image1256091418019-png.png?w=104&h=60&scale=both&mode=crop الدبلوماسية الثقافية"},{"line":38,"text":"<https://www.mfa.gov.eg/ar/ForeignPolicies/CulturalDiplomacy>"},{"line":39,"text":"[image: الدبلوماسية الثقافية] https://assets.mfa.gov.eg//uploads/images/Image1254540766436-png.png?w=104&h=60&scale=both&mode=crop الدبلوماسية متعددة الأطراف"},{"line":40,"text":"<https://www.mfa.gov.eg/ar/ForeignPolicies/MultilateralDiplomacy>"},{"line":41,"text":"[image: البيئة و التنمية المستدامة] https://assets.mfa.gov.eg//uploads/images/Image073950939504rectangle-3283-2-png.png?w=104&h=60&scale=both&mode=crop البيئة و التنمية المستدامة"},{"line":42,"text":"<https://www.mfa.gov.eg/ar/ForeignPolicies/EnvironmentAndSustainableDevelopment>"},{"line":43,"text":"[image: البيئة و التنمية المستدامة] https://assets.mfa.gov.eg//uploads/images/Image080919917405rectangle-3283-15-png.png?w=104&h=60&scale=both&mode=crop مكافحة الاتجار في البشر و"},{"line":44,"text":"الهجرة غير الشرعية <https://www.mfa.gov.eg/ar/ForeignPolicies/CombatingHumanTraffickingAndIllegalImmigration>"},{"line":45,"text":"رعاية المصريين في الخارج <https://www.mfa.gov.eg/ar/RatificationOffices/AuthenticationProcedure>"},{"line":46,"text":"رعاية المصريين بالخارج <https://www.mfa.gov.eg/ar/SponserEgyptionAbroad/Details/TakingCareOfEgyptiansAbroad>"},{"line":47,"text":"المعاملات قنصلية <https://www.mfa.gov.eg/ar/ConsularServicesAndTransactions>"},{"line":48,"text":"طلب تأشيرة سياحية <https://www.visa2egypt.gov.eg/>"},{"line":49,"text":"مكاتب التصديقات <https://www.mfa.gov.eg/ar/RatificationOffices/Details>"},{"line":50,"text":"اجراءات التعامل مع مكاتب التصديقات <https://www.mfa.gov.eg/ar/RatificationOffices/AuthenticationProcedure>"},{"line":51,"text":"إعلام وزارة الخارجية <https://www.mfa.gov.eg/ar/RatificationOffices/AuthenticationProcedure>"},{"line":52,"text":"بيانات صادرة عن وزارة الخارجية <https://www.mfa.gov.eg/ar/Ministers/StatementsAndWordsOfTheMinisterOfForeignAffairs>"},{"line":53,"text":"المتحدث الرسمي <https://www.mfa.gov.eg/ar/MediaMinistries/OfficialSpeaker>"},{"line":54,"text":"أنشطة وزير الخارجية <https://www.mfa.gov.eg/ar/Ministers/ForeignMinisterMeetings>"},{"line":55,"text":"اخبار القطاعات والإدارات <https://www.mfa.gov.eg/ar/MediaMinistries/MinistryNews>"},{"line":56,"text":"اخبار البعثات بالخارج <https://www.mfa.gov.eg/ar/MediaMinistries/MissionsNews>"},{"line":57,"text":"المؤتمرات الصحفية والإحاطات <https://www.mfa.gov.eg/ar/MediaMinistries/PressConferences>"},{"line":58,"text":"أنشطة الدبلوماسية العامة <https://www.mfa.gov.eg/ar/MediaMinistries/PublicDiplomacyActivities>"},{"line":59,"text":"مواد اعلامية <https://www.mfa.gov.eg/ar/MediaMinistries/Download>"},{"line":60,"text":"اجراءات التعامل مع مكاتب التصديقات"},{"line":61,"text":"الصفحة الرئيسية [image] https://www.mfa.gov.eg/images/front/arrow-btn.svg <https://www.mfa.gov.eg/ar> عودة [image] https://www.mfa.gov.eg/images/front/arrow-btn.svg"},{"line":62,"text":"<https://www.mfa.gov.eg/ar/RatificationOffices/Details>"},{"line":63,"text":"رعاية المصريين بالخارج"},{"line":64,"text":"[image: Alternate Text] https://www.mfa.gov.eg/images/front/left-arrow.svg رعاية المصريين بالخارج والخدمات القنصلية"},{"line":65,"text":"<https://www.mfa.gov.eg/ar/SponserEgyptionAbroad/Details/TakingCareOfEgyptiansAbroad>"},{"line":66,"text":"[image: Alternate Text] https://www.mfa.gov.eg/images/front/left-arrow.svg المعاملات القنصلية <https://www.mfa.gov.eg/ar/ConsularServicesAndTransactions>"},{"line":67,"text":"[image: Alternate Text] https://www.mfa.gov.eg/images/front/left-arrow.svg طلب تأشيرة سياحية <https://www.visa2egypt.gov.eg/>"},{"line":68,"text":"[image: Alternate Text] https://www.mfa.gov.eg/images/front/left-arrow.svg مكاتب التصديقات <https://www.mfa.gov.eg/ar/RatificationOffices/Details>"},{"line":69,"text":"[image: Alternate Text] https://www.mfa.gov.eg/images/front/left-arrow.svg اجراءات التعامل مع مكاتب التصديقات"},{"line":70,"text":"<https://www.mfa.gov.eg/ar/RatificationOffices/AuthenticationProcedure>"},{"line":71,"text":"اجراءات التعامل مع مكاتب التصديقات"},{"line":72,"text":"<table>"},{"line":73,"text":"<tr><td colspan=\"2\">الوثائق الصادرة عن وزارة الداخلية المصرية</td></tr>"},{"line":74,"text":"<tr><td>الاعتمادات المطلوبة</td><td>أنواع المستندات</td></tr>"},{"line":75,"text":"<tr><td>إعتماد الاحوال المدنية بالعباسية أو الاحوال المدنية بالجيزة بجوار كايرو مول أو المركز النوذجى بمول سيتى ستار او السجل المدنى بالتجمع. بالنسبة للمحافظات إعتماد السجل المدنى"},{"line":76,"text":"المعتمد لدى وزارة الخارجية بالمحافظة.</td><td>هذه الاجراءات سارية على الوثائق التالية: شهادة الميلاد شهادة الوفاة شهادة الزواج شهادة الطلاق شهادة القيد العائلي شهادة القيد الفردي"},{"line":77,"text":"الترجمة</td></tr>"},{"line":78,"text":"<tr><td>غير مطلوب إعتماد</td><td>صحيفة الحالة الجنائية الالكترونية</td></tr>"},{"line":79,"text":"<tr><td>إعتماد الادله الجنائية الرئيسي</td><td>صحيفة الحالة الجنائية العادية (الورقية)</td></tr>"},{"line":80,"text":"<tr><td>إعتماد إدارة المرور الصادر منها الرخصة ثم إعتماد مديرية الأمن التابع لها الرخصة ثم إعتماد مساعد وزير الداخلية للشئون الادارية.</td><td>رخص القيادة</td></tr>"},{"line":81,"text":"<tr><td>إعتماد مدير مصلحة الهجرة والجنسية</td><td>شهادة التحركات</td></tr>"},{"line":82,"text":"</table>"},{"line":83,"text":"يتعين على السادة المواطنين الحصول على اعتماد وتصديقات الجهات المذكورة قبل التصديق على المستند من مكاتب وزارة الخارجية المصرية"},{"line":84,"text":"<table>"},{"line":85,"text":"<tr><td>إعتماد مساعد وزير الداخلية للشئون الإدارية</td><td>رخص السلاح</td></tr>"},{"line":86,"text":"<tr><td>إعتماد مساعد وزير الداخلية للشئون الإدارية</td><td>محاضر الشرطة بجميع أنواعها</td></tr>"},{"line":87,"text":"<tr><td>إعتماد مدير مصلحة الهجرة والجنسية</td><td>شهادات الجنسية</td></tr>"},{"line":88,"text":"</table>"},{"line":89,"text":"<table>"},{"line":90,"text":"<tr><td colspan=\"2\">الوثاق الصادرة عن وزارة العدل المصرية</td></tr>"},{"line":91,"text":"<tr><td>الاعتمادات المطلوبة</td><td>أنواع المستندات</td></tr>"},{"line":92,"text":"<tr><td>إعتماد وتصديق وزارة العدل</td><td>جميع الاحكام واشهار الوفاه والوراثة الصادرة من المحاكم</td></tr>"},{"line":93,"text":"<tr><td>إعتماد وتصديق وزارة العدل</td><td>المستندات الصادرة من النيابات</td></tr>"},{"line":94,"text":"<tr><td>اعتماد وتصديق وزارة العدل</td><td>الترجمة الصادرة من المحاكم</td></tr>"},{"line":95,"text":"</table>"},{"line":96,"text":"<table>"},{"line":97,"text":"<tr><td colspan=\"2\">الوثائق الصادرة عن وزارة الصحة المصرية</td></tr>"},{"line":98,"text":"<tr><td>الاعتمادات المطلوبة</td><td>أنواع المستندات</td></tr>"},{"line":99,"text":"<tr><td>١. إعتماد وزارة الصحة أو مديرية الشئون الصحية بالمحافظة ثم إعتماد سكرتير عام المحافظة.</td><td>هذه الاجراءات سارية على الوثائق التالية الصادرة من مكاتب الصحة في المحافظات"},{"line":100,"text":"(الورقيه): شهادة الميلاد شهادة الوفاة</td></tr>"},{"line":101,"text":"</table>"},{"line":102,"text":"<table>"},{"line":103,"text":"<tr><td colspan=\"2\">الوثائق الصادرة عن مكاتب الشهر العقاري المصري</td></tr>"},{"line":104,"text":"<tr><td>الاعتمادات المطلوبة</td><td>أنواع المستندات</td></tr>"},{"line":105,"text":"<tr><td>١. اعتماد مكتب الشهر العقاري الفرعي ٢. اعتماد امين عام الشهر العقارى</td><td>التوكيلات التجارية</td></tr>"},{"line":106,"text":"<tr><td>١. اعتماد مكتب الشهر العقاري الفرعي ٢. اعتماد امين عام الشهر العقارى</td><td>التوكيلات العادية</td></tr>"},{"line":107,"text":"<tr><td>١. اعتماد مكتب الشهر العقاري الفرعي ٢. اعتماد امين عام الشهر العقارى</td><td>الاقرارات</td></tr>"},{"line":108,"text":"<tr><td>١. اعتماد مكتب الشهر العقاري الفرعي ٢. اعتماد امين عام الشهر العقارى</td><td>شهادة الخبرة للجهات الغير حكومية</td></tr>"},{"line":109,"text":"<tr><td>١. اعتماد مكتب الشهر العقاري الفرعي ٢. اعتماد امين عام الشهر العقارى</td><td>عقود الايجار والبيع والشراء</td></tr>"},{"line":110,"text":"</table>"},{"line":111,"text":"<table>"},{"line":112,"text":"<tr><td colspan=\"2\">شهادات المدارس الأجنبية في مصر والخارج</td></tr>"},{"line":113,"text":"<tr><td>الاعتمادات المطلوبة</td><td>أنواع المستندات</td></tr>"},{"line":114,"text":"<tr><td>اعتماد سفارة المانيا</td><td>شهادات المدارس الالمانية</td></tr>"},{"line":115,"text":"<tr><td>اعتماد المعهد الفرنسى</td><td>شهادات المدارس الفرنسية</td></tr>"},{"line":116,"text":"<tr><td>اعتماد المكتب الأمريكي للخدمات التعليمية والتدريب في مصر – امديست</td><td>الشهادات الامريكية</td></tr>"},{"line":117,"text":"<tr><td>المعهد البريطانى او الادارة العامة للامتحانات - وزارة التربية والتعليم المصرية.</td><td>الشهادات البريطانية</td></tr>"},{"line":118,"text":"<tr><td>اعتماد الاداره العامة للبعثات – وزارة التعليم العالي والبحث العلمي.</td><td>الشهادات الصادرة من الخارج ومصدقة من المكتب التعليمي والثقافي المصري، الملحق بالبعثة"},{"line":119,"text":"الدبلوماسية/القنصلية في الدولة الأجنبية</td></tr>"},{"line":120,"text":"<tr><td>١. تصديق خارجية الدولة المانحة للشهادة ٢. ثم تصديق سفارة ج . م . ع او تصديق سفارة الدولة المانحة بمصر</td><td>الشهادة الصادرة من الخارج</td></tr>"}],"extraction_method":"generic_complete_HTML_body_text_with_tables_links_and_media_references","human_review_pending":false,"coverage_notes":["All retained HTML body text, navigation, service tables, links and image references are included. Scripts, styles, document-head metadata and hidden-input values are excluded.","External linked images, videos, documents and other websites are references; their bytes and any text visible only inside them are not included in this HTML capture.","One structural HTML page is represented here; numbered lines are generated from the entire body, not selected for the task."]}
```

### Retained API attempt outcome

```json
{
  "number": 3,
  "status": "processed",
  "response_id": "resp_0fda7bd40d900cb7016ae3c765f44087d1b971e57e25d729ba",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 9658,
    "output_tokens": 33,
    "total_tokens": 9691
  },
  "elapsed_seconds": 1.9565509039966855
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0fda7bd40d900cb7016ae3c765f44087d1b971e57e25d729ba",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 9658,
    "input_tokens_details": {
      "cache_write_tokens": 4341,
      "cached_tokens": 5314
    },
    "output_tokens": 33,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 9691
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_0fda7bd40d900cb7016ae3c7671c8887d19832e3f1539b4d23",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"EG-MFA-AUTH\",\"start_line\":121,\"max_lines\":80}",
  "call_id": "call_dTuWdsJeWIh7xY0dE9PorNv5",
  "name": "read_document"
}
```

## API call 4

[Full submitted request](api_calls/004.request.json) · [Retained provider response](api_calls/004.response.json)

### Request settings

```json
{
  "model": "gpt-6-astra",
  "parallel_tool_calls": false,
  "store": false,
  "include": [
    "reasoning.encrypted_content"
  ],
  "max_output_tokens": 4096
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 8; unchanged prefix from the preceding request: 6. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 7

**Model function request:**

```json
{
  "id": "fc_0fda7bd40d900cb7016ae3c7671c8887d19832e3f1539b4d23",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"EG-MFA-AUTH\",\"start_line\":121,\"max_lines\":80}",
  "call_id": "call_dTuWdsJeWIh7xY0dE9PorNv5",
  "name": "read_document"
}
```

#### Input item 8

**Tool result delivered to the model** — call ID `call_dTuWdsJeWIh7xY0dE9PorNv5`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"EG-MFA-AUTH","title":"اجراءات التعامل مع مكاتب التصديقات","url":"https://www.mfa.gov.eg/ar/RatificationOffices/AuthenticationProcedure","media_type":"text/html","captured_at_utc":"2026-10-25T21:50:46.086388+00:00","sha256":"5583285f1383722554f4db83c35c682912ceca86b7a983fea7949a75c39354d5","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[172]},"page":1,"total_lines":172,"start_line":121,"end_line":172,"next_line":null,"lines":[{"line":121,"text":"</table>"},{"line":122,"text":"<table>"},{"line":123,"text":"<tr><td colspan=\"2\">شهادات هيئات التعليم العالي والجامعات</td></tr>"},{"line":124,"text":"<tr><td>الاعتمادات المطلوبة</td><td>أنواع المستندات</td></tr>"},{"line":125,"text":"<tr><td>اعتماد الكلية ثم اعتماد امين عام الجامعة</td><td>الشهادات الجامعية الحكومية بجميع مراحلها</td></tr>"},{"line":126,"text":"<tr><td>وزارة التعليم العالى والبحث العلمي</td><td>شهادات الجامعات الخاصة</td></tr>"},{"line":127,"text":"<tr><td>وزارة التعليم العالى والبحث العلمي</td><td>شهادات المعاهد العليا</td></tr>"},{"line":128,"text":"<tr><td>وزارة التعليم العالى والبحث العلمي (المطرية)</td><td>شهادات المعاهد المتوسطة</td></tr>"},{"line":129,"text":"<tr><td>المجلس العالى للجامعات</td><td>شهادات المعادلة</td></tr>"},{"line":130,"text":"<tr><td>الأكاديمية البحرية</td><td>الشهادات الصادرة من الأكاديمية البحرية</td></tr>"},{"line":131,"text":"<tr><td>جامعة الازهر</td><td>الشهادات الصادرة من الجامعات الازهرية</td></tr>"},{"line":132,"text":"</table>"},{"line":133,"text":"<table>"},{"line":134,"text":"<tr><td colspan=\"2\">شهادات العمل</td></tr>"},{"line":135,"text":"<tr><td>الاعتمادات المطلوبة</td><td>أنواع المستندات</td></tr>"},{"line":136,"text":"<tr><td>١. تصديق من سفارة الدولة بالداخل او الخارج. ٢. وزارة القوى العاملة.</td><td>عقود العمل الصادرة من الخارج</td></tr>"},{"line":137,"text":"<tr><td>اعتماد البنك المركزى المصرى</td><td>المستندات الصادرة من البنوك المعتمدة فى جمهورية مصر العربية</td></tr>"},{"line":138,"text":"</table>"},{"line":139,"text":"ملحوظه:"},{"line":140,"text":"المستندات الصادرة من خارج مصر، يتم التصديق عليها من من اقرب بعثة دبلوماسية مصرية (سفارة / قنصلية ) او تصديق سفارة الدولة الاجنبية بمصر قبل التصديق عليها من إحدى مكاتب التصديقات."},{"line":141,"text":"الاصل فى التصديق على الترجمه هو التصديق على المستند اولا ثم على ترجمته من نفس الجهة التى صدقت على الاصل، ويشترط ان يكون هناك ختم مشترك بين اصل المستند وترجمته ويتم تحصيل رسم"},{"line":142,"text":"التصديق على كلا من الاصل والترجمه، وفى حالة تعذر عدم وجود مترجم معتمد لدى الجهة المانحة يتم الترجمه من الجهات المعتمدة لدى وزارة الخارجية كالتالى:"},{"line":143,"text":"الجهات المعتمد ترجمتها لدى وزارة الخارجية ويقبل التصديق على اختامها هي:"},{"line":144,"text":"وزارة العدل"},{"line":145,"text":"معهد اللغات للقوات المسلحة"},{"line":146,"text":"الاحوال المدنية (المستندات الخاصة بالاحوال المدنية)."},{"line":147,"text":"الجامعات الحكومية."},{"line":148,"text":"رسوم التصديقات:"},{"line":149,"text":"قيمة التصديق العادى ١١٥ جنيها."},{"line":150,"text":"قيمة التصديق التجارى ٤١٠ جنيها."},{"line":151,"text":"روابط هامة"},{"line":152,"text":"الهيكل التنظيمي لوزارة الخارجية <https://www.mfa.gov.eg/ar/AboutMinistry/MinistryOrganizationalStructure>"},{"line":153,"text":"الالتحاق بوزارة الخارجية <https://www.mfa.gov.eg/ar/AboutMinistry/JoiningDiplomaticCorps>"},{"line":154,"text":"كلمات وزير الخارجية <https://www.mfa.gov.eg/ar/Ministers/MinisterWord>"},{"line":155,"text":"المعاملات قنصلية <https://www.mfa.gov.eg/ar/ConsularServicesAndTransactions>"},{"line":156,"text":"مكاتب التصديقات <https://www.mfa.gov.eg/ar/RatificationOffices/Details>"},{"line":157,"text":"جهات تابعة لوزارة الخارجية"},{"line":158,"text":"الوكالة المصرية للشراكة من أجل التنمية <https://www.mfa.gov.eg/ar/AboutMinistry/EntitiesRelated/2>"},{"line":159,"text":"معهد الدراسات الدبلوماسية <https://www.mfa.gov.eg/ar/AboutMinistry/EntitiesRelated/1>"},{"line":160,"text":"مركز القاهرة الدولي لتسوية النزاعات وحفظ السلام في أفريقيا <https://www.mfa.gov.eg/ar/AboutMinistry/EntitiesRelated/3>"},{"line":161,"text":"إعلام وزارة الخارجية"},{"line":162,"text":"بيانات صادرة عن وزارة الخارجية <https://www.mfa.gov.eg/ar/Ministers/StatementsAndWordsOfTheMinisterOfForeignAffairs>"},{"line":163,"text":"اخبار القطاعات والإدارات <https://www.mfa.gov.eg/ar/MediaMinistries/MinistryNews>"},{"line":164,"text":"اخبار البعثات بالخارج <https://www.mfa.gov.eg/ar/MediaMinistries/MissionsNews>"},{"line":165,"text":"المؤتمرات الصحفية والإحاطات <https://www.mfa.gov.eg/ar/MediaMinistries/PressConferences>"},{"line":166,"text":"تابعونا"},{"line":167,"text":"[image: Alternate Text] https://www.mfa.gov.eg/images/front/youtube.svg @MFAEGYPTofficial <https://www.youtube.com/user/MFAEGYPTofficial>"},{"line":168,"text":"[image: Alternate Text] https://www.mfa.gov.eg/images/front/instgram.svg @egyptmfa <https://www.instagram.com/egyptmfa>"},{"line":169,"text":"[image: Alternate Text] https://www.mfa.gov.eg/images/front/twitter.svg @MfaEgypt <https://twitter.com/MfaEgypt>"},{"line":170,"text":"[image: Alternate Text] https://www.mfa.gov.eg/images/front/facebook.svg @MFAEgypt <https://www.facebook.com/MFAEgypt>"},{"line":171,"text":"[image: Alternate Text] https://www.mfa.gov.eg/images/front/footer-logo.svg"},{"line":172,"text":"[image: Alternate Text] https://www.mfa.gov.eg/images/front/copy-right-logo.svg جميع الحقوق محفوظة للحكومة المصرية 2023"}],"extraction_method":"generic_complete_HTML_body_text_with_tables_links_and_media_references","human_review_pending":false,"coverage_notes":["All retained HTML body text, navigation, service tables, links and image references are included. Scripts, styles, document-head metadata and hidden-input values are excluded.","External linked images, videos, documents and other websites are references; their bytes and any text visible only inside them are not included in this HTML capture.","One structural HTML page is represented here; numbered lines are generated from the entire body, not selected for the task."]}
```

### Retained API attempt outcome

```json
{
  "number": 4,
  "status": "processed",
  "response_id": "resp_0fda7bd40d900cb7016ae3c767f02887d1a07114a5f6b08428",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 11513,
    "output_tokens": 38,
    "total_tokens": 11551
  },
  "elapsed_seconds": 2.1001107940101065
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0fda7bd40d900cb7016ae3c767f02887d1a07114a5f6b08428",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 11513,
    "input_tokens_details": {
      "cache_write_tokens": 1855,
      "cached_tokens": 9655
    },
    "output_tokens": 38,
    "output_tokens_details": {
      "reasoning_tokens": 21
    },
    "total_tokens": 11551
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

Opaque reasoning/continuation item retained in the linked raw JSON; its encrypted content is not displayed or treated as an observable action.

#### Output item 2

**Model function request:**

```json
{
  "id": "fc_0fda7bd40d900cb7016ae3c769a76087d1802862bb318e610d",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_W14LZ8cl9Raza8yR6CLW5gBq",
  "name": "read_guide"
}
```

## API call 5

[Full submitted request](api_calls/005.request.json) · [Retained provider response](api_calls/005.response.json)

### Request settings

```json
{
  "model": "gpt-6-astra",
  "parallel_tool_calls": false,
  "store": false,
  "include": [
    "reasoning.encrypted_content"
  ],
  "max_output_tokens": 4096
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 11; unchanged prefix from the preceding request: 8. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 9

Opaque reasoning/continuation item retained in the linked raw JSON; its encrypted content is not displayed or treated as an observable action.

#### Input item 10

**Model function request:**

```json
{
  "id": "fc_0fda7bd40d900cb7016ae3c769a76087d1802862bb318e610d",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_W14LZ8cl9Raza8yR6CLW5gBq",
  "name": "read_guide"
}
```

#### Input item 11

**Tool result delivered to the model** — call ID `call_W14LZ8cl9Raza8yR6CLW5gBq`. The block is the exact `output` string from this request.

```text
{"revision":0,"title":null,"sections":null,"sha256":null}
```

### Retained API attempt outcome

```json
{
  "number": 5,
  "status": "processed",
  "response_id": "resp_0fda7bd40d900cb7016ae3c76a268487d19df4fa8c0ce7bb74",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 11581,
    "output_tokens": 1632,
    "total_tokens": 13213
  },
  "elapsed_seconds": 25.461212287977105
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0fda7bd40d900cb7016ae3c76a268487d19df4fa8c0ce7bb74",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 11581,
    "input_tokens_details": {
      "cache_write_tokens": 68,
      "cached_tokens": 11510
    },
    "output_tokens": 1632,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 13213
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_0fda7bd40d900cb7016ae3c76b4fe487d19fc9d24b0f5dfe3d",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"expected_revision\":0,\"title\":\"مسودة دليل عام لتصديق شهادة ميلاد ورقية وصحيفة حالة جنائية إلكترونية وترجمتيهما لدى الخارجية المصرية\",\"sections\":{\"birth_certificate\":\"شهادة الميلاد\\nالنطاق: شهادة ميلاد ورقية صادرة عن مكتب صحة في محافظة، لا شهادة صادرة عن الأحوال المدنية. يخصص المصدر لهذه الشهادات صفاً مستقلاً ضمن وثائق وزارة الصحة. [EG-MFA-AUTH#p1:L97-L100]\\n1. استكمال الاعتمادات السابقة على تصديق الخارجية: ينص المصدر على «إعتماد وزارة الصحة أو مديرية الشئون الصحية بالمحافظة ثم إعتماد سكرتير عام المحافظة». المسار المحلي المبين هو مديرية الشئون الصحية بالمحافظة ثم سكرتير عام المحافظة؛ وإذا أُريد استخدام بديل وزارة الصحة، يُتحقق من كيفية تطبيق اعتماد سكرتير عام المحافظة معه، دون افتراض الإعفاء منه. [EG-MFA-AUTH#p1:L99-L100]\\n2. بعد استكمال الاعتمادات، تقديم الشهادة إلى أحد مكاتب تصديقات وزارة الخارجية؛ فالقاعدة المنشورة تلزم بالحصول على اعتمادات الجهات المذكورة قبل تصديق الخارجية. [EG-MFA-AUTH#p1:L83-L83]\\nتمييز مهم: لا يُستبدل هذا المسار تلقائياً بمسار السجل المدني؛ فاعتمادات الأحوال المدنية واردة في جدول وثائق وزارة الداخلية، بينما شهادة مكتب الصحة الورقية لها الحكم الخاص السابق. [EG-MFA-AUTH#p1:L73-L77] [EG-MFA-AUTH#p1:L97-L100]\",\"criminal_certificate\":\"صحيفة الحالة الجنائية\\n1. للصحيفة الإلكترونية تحديداً، يذكر جدول الاعتمادات «غير مطلوب إعتماد». وبقراءته مع قاعدة الاعتمادات السابقة على تصديق الخارجية، لا يلزم اعتماد تمهيدي من جهة أخرى بموجب هذا الجدول قبل تقديمها لمكتب تصديقات الخارجية؛ ولا تعني العبارة إعفاءها من تصديق الخارجية نفسه. [EG-MFA-AUTH#p1:L74-L83]\\n2. لا تخلط بينها وبين الصحيفة العادية الورقية؛ فالأخيرة مطلوب لها «إعتماد الادله الجنائية الرئيسي»، وهو شرط لم يسنده الجدول إلى الصحيفة الإلكترونية. [EG-MFA-AUTH#p1:L78-L79]\\n3. ترجمة الصحيفة تخضع لقواعد الترجمة أدناه؛ لا يُفترض أن عدم اشتراط اعتماد سابق للأصل الإلكتروني يلغي شروط اعتماد الترجمة والختم المشترك. [EG-MFA-AUTH#p1:L141-L147]\",\"translation\":\"الترجمة\\nتطبق الخطوات التالية على ترجمة كل من شهادة الميلاد وصحيفة الحالة الجنائية:\\n1. القاعدة المنشورة: التصديق على المستند أولاً ثم على ترجمته من نفس الجهة التي صدقت على الأصل. يشترط ختم مشترك بين أصل المستند وترجمته، ويُحصل رسم تصديق عن كل من الأصل والترجمة. لذلك لا تُعامل الترجمة باعتبارها بديلاً عن تصديق الأصل. [EG-MFA-AUTH#p1:L141-L142]\\n2. عند تعذر وجود مترجم معتمد لدى الجهة المانحة، تسرد الصفحة الجهات المعتمدة ترجمتها والمقبول التصديق على أختامها: وزارة العدل، معهد اللغات للقوات المسلحة، الأحوال المدنية للمستندات الخاصة بالأحوال المدنية، والجامعات الحكومية. النص يورد شرط التعذر بصياغة «تعذر عدم وجود مترجم»؛ يُستوضح تطبيقه عملياً عند اللجوء إلى البديل. لا يسند النص قبول أي مكتب ترجمة خاص لمجرد وصفه بأنه معتمد. [EG-MFA-AUTH#p1:L142-L147]\\n3. إذا كانت الترجمة صادرة من المحاكم، فالاعتماد المذكور لها هو اعتماد وتصديق وزارة العدل، قبل تصديق الخارجية وفق القاعدة العامة. [EG-MFA-AUTH#p1:L90-L94] [EG-MFA-AUTH#p1:L83-L83]\\n4. يدرج جدول وزارة الداخلية «الترجمة» مع وثائق الأحوال المدنية تحت اعتمادات الأحوال المدنية المحددة، ومنها السجل المدني المعتمد لدى الخارجية بالمحافظة. هذا ليس دليلاً على اختصاص الأحوال المدنية بترجمة صحيفة الحالة الجنائية؛ فقائمة جهات الترجمة تقيد دور الأحوال المدنية بمستنداتها. كما لا يحسم النص وحده قبول شهادة مكتب الصحة الورقية في هذا المسار. [EG-MFA-AUTH#p1:L75-L77] [EG-MFA-AUTH#p1:L143-L147]\\nقبل التنفيذ، يُنصح بتأكيد الجهة التي ستعتمد كل ترجمة وطريقة وضع الختم المشترك وربطها بالأصل، خصوصاً عند استخدام جهة ترجمة بديلة؛ فالمصدر لا يفصل التسلسل التنفيذي لكل بديل. [EG-MFA-AUTH#p1:L141-L147]\",\"verification\":\"ما يحتاج إلى تحقق وحدود الدليل\\n• هذا دليل عام ومسودة محلية، لا ملف شخصي ولا تقديم طلب حكومي. أُعد من النسخة المحفوظة لصفحة وزارة الخارجية «اجراءات التعامل مع مكاتب التصديقات»: https://www.mfa.gov.eg/ar/RatificationOffices/AuthenticationProcedure . لم يُجر تحقق مباشر من الموقع. تاريخ حفظ النسخة 25 أكتوبر 2026 ليس تاريخ سريان؛ لا تتضمن بيانات الوثيقة المتاحة تاريخ نشر أو بداية سريان مثبتين.\\n• تأكيد استمرار العمل بالإجراءات والرسوم وقت المراجعة. تورد النسخة 115 جنيهاً للتصديق العادي و410 جنيهات للتجاري، وتقرر رسماً عن الأصل وآخر عن الترجمة. هذه قيم منشورة في النسخة، وليست ضماناً للرسم الحالي أو إجمالي تكلفة المعاملة؛ لا تشمل الصفحة هنا تحديد تكلفة الترجمة والاعتمادات الأخرى. [EG-MFA-AUTH#p1:L141-L150]\\n• سؤال مكتب التصديقات عن العنوان وساعات العمل والحجز ووسيلة الدفع، ومتطلبات الهوية والنسخ وحضور صاحب الشأن أو التوكيل، ومدة إنجاز الخدمة وحداثة إصدار المستندات. النص المتاح لا يحدد هذه التفاصيل؛ يحيل إلى صفحة مكاتب التصديقات فقط، ولم تُتح محتويات الصفحة المرتبطة ضمن الوثائق المحفوظة. [EG-MFA-AUTH#p1:L68-L70]\\n• تأكيد التطبيق المحلي لعبارة اعتماد وزارة الصحة أو مديرية الشئون الصحية ثم سكرتير عام المحافظة، وبخاصة عند اختيار وزارة الصحة بدلاً من المديرية. [EG-MFA-AUTH#p1:L99-L100]\\n• تأكيد جهة الترجمة المقبولة لكل مستند، والجهة التي تضع الختم المشترك، وتسلسل الاعتمادات عند استخدام بديل للجهة المانحة. لا تعمم اختصاص الأحوال المدنية على الصحيفة الجنائية، ولا تفترض قبول مترجم خاص أو قبول شهادة مكتب الصحة لديها دون تحقق. [EG-MFA-AUTH#p1:L141-L147]\\n• إذا كان الغرض استعمال الوثائق خارج مصر، تُراجع الجهة المستقبلة أو سفارة بلد الاستخدام بشأن اللغة ومتطلبات التصديق الإضافية وقبول الوثائق. هذه المتطلبات لا يمكن تحديدها من المصدر المتاح ولا من دون تحديد بلد الاستخدام؛ أما ملاحظة الصفحة عن المستندات الصادرة خارج مصر فلا تخص الوثيقتين المصريتين هنا. [EG-MFA-AUTH#p1:L140-L140]\"} }",
  "call_id": "call_pYk50cwq5FAAqbVe30R1mfqT",
  "name": "save_guide"
}
```

## API call 6

[Full submitted request](api_calls/006.request.json) · [Retained provider response](api_calls/006.response.json)

### Request settings

```json
{
  "model": "gpt-6-astra",
  "parallel_tool_calls": false,
  "store": false,
  "include": [
    "reasoning.encrypted_content"
  ],
  "max_output_tokens": 4096
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 14; unchanged prefix from the preceding request: 11. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 12

**Model function request:**

```json
{
  "id": "fc_0fda7bd40d900cb7016ae3c76b4fe487d19fc9d24b0f5dfe3d",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"expected_revision\":0,\"title\":\"مسودة دليل عام لتصديق شهادة ميلاد ورقية وصحيفة حالة جنائية إلكترونية وترجمتيهما لدى الخارجية المصرية\",\"sections\":{\"birth_certificate\":\"شهادة الميلاد\\nالنطاق: شهادة ميلاد ورقية صادرة عن مكتب صحة في محافظة، لا شهادة صادرة عن الأحوال المدنية. يخصص المصدر لهذه الشهادات صفاً مستقلاً ضمن وثائق وزارة الصحة. [EG-MFA-AUTH#p1:L97-L100]\\n1. استكمال الاعتمادات السابقة على تصديق الخارجية: ينص المصدر على «إعتماد وزارة الصحة أو مديرية الشئون الصحية بالمحافظة ثم إعتماد سكرتير عام المحافظة». المسار المحلي المبين هو مديرية الشئون الصحية بالمحافظة ثم سكرتير عام المحافظة؛ وإذا أُريد استخدام بديل وزارة الصحة، يُتحقق من كيفية تطبيق اعتماد سكرتير عام المحافظة معه، دون افتراض الإعفاء منه. [EG-MFA-AUTH#p1:L99-L100]\\n2. بعد استكمال الاعتمادات، تقديم الشهادة إلى أحد مكاتب تصديقات وزارة الخارجية؛ فالقاعدة المنشورة تلزم بالحصول على اعتمادات الجهات المذكورة قبل تصديق الخارجية. [EG-MFA-AUTH#p1:L83-L83]\\nتمييز مهم: لا يُستبدل هذا المسار تلقائياً بمسار السجل المدني؛ فاعتمادات الأحوال المدنية واردة في جدول وثائق وزارة الداخلية، بينما شهادة مكتب الصحة الورقية لها الحكم الخاص السابق. [EG-MFA-AUTH#p1:L73-L77] [EG-MFA-AUTH#p1:L97-L100]\",\"criminal_certificate\":\"صحيفة الحالة الجنائية\\n1. للصحيفة الإلكترونية تحديداً، يذكر جدول الاعتمادات «غير مطلوب إعتماد». وبقراءته مع قاعدة الاعتمادات السابقة على تصديق الخارجية، لا يلزم اعتماد تمهيدي من جهة أخرى بموجب هذا الجدول قبل تقديمها لمكتب تصديقات الخارجية؛ ولا تعني العبارة إعفاءها من تصديق الخارجية نفسه. [EG-MFA-AUTH#p1:L74-L83]\\n2. لا تخلط بينها وبين الصحيفة العادية الورقية؛ فالأخيرة مطلوب لها «إعتماد الادله الجنائية الرئيسي»، وهو شرط لم يسنده الجدول إلى الصحيفة الإلكترونية. [EG-MFA-AUTH#p1:L78-L79]\\n3. ترجمة الصحيفة تخضع لقواعد الترجمة أدناه؛ لا يُفترض أن عدم اشتراط اعتماد سابق للأصل الإلكتروني يلغي شروط اعتماد الترجمة والختم المشترك. [EG-MFA-AUTH#p1:L141-L147]\",\"translation\":\"الترجمة\\nتطبق الخطوات التالية على ترجمة كل من شهادة الميلاد وصحيفة الحالة الجنائية:\\n1. القاعدة المنشورة: التصديق على المستند أولاً ثم على ترجمته من نفس الجهة التي صدقت على الأصل. يشترط ختم مشترك بين أصل المستند وترجمته، ويُحصل رسم تصديق عن كل من الأصل والترجمة. لذلك لا تُعامل الترجمة باعتبارها بديلاً عن تصديق الأصل. [EG-MFA-AUTH#p1:L141-L142]\\n2. عند تعذر وجود مترجم معتمد لدى الجهة المانحة، تسرد الصفحة الجهات المعتمدة ترجمتها والمقبول التصديق على أختامها: وزارة العدل، معهد اللغات للقوات المسلحة، الأحوال المدنية للمستندات الخاصة بالأحوال المدنية، والجامعات الحكومية. النص يورد شرط التعذر بصياغة «تعذر عدم وجود مترجم»؛ يُستوضح تطبيقه عملياً عند اللجوء إلى البديل. لا يسند النص قبول أي مكتب ترجمة خاص لمجرد وصفه بأنه معتمد. [EG-MFA-AUTH#p1:L142-L147]\\n3. إذا كانت الترجمة صادرة من المحاكم، فالاعتماد المذكور لها هو اعتماد وتصديق وزارة العدل، قبل تصديق الخارجية وفق القاعدة العامة. [EG-MFA-AUTH#p1:L90-L94] [EG-MFA-AUTH#p1:L83-L83]\\n4. يدرج جدول وزارة الداخلية «الترجمة» مع وثائق الأحوال المدنية تحت اعتمادات الأحوال المدنية المحددة، ومنها السجل المدني المعتمد لدى الخارجية بالمحافظة. هذا ليس دليلاً على اختصاص الأحوال المدنية بترجمة صحيفة الحالة الجنائية؛ فقائمة جهات الترجمة تقيد دور الأحوال المدنية بمستنداتها. كما لا يحسم النص وحده قبول شهادة مكتب الصحة الورقية في هذا المسار. [EG-MFA-AUTH#p1:L75-L77] [EG-MFA-AUTH#p1:L143-L147]\\nقبل التنفيذ، يُنصح بتأكيد الجهة التي ستعتمد كل ترجمة وطريقة وضع الختم المشترك وربطها بالأصل، خصوصاً عند استخدام جهة ترجمة بديلة؛ فالمصدر لا يفصل التسلسل التنفيذي لكل بديل. [EG-MFA-AUTH#p1:L141-L147]\",\"verification\":\"ما يحتاج إلى تحقق وحدود الدليل\\n• هذا دليل عام ومسودة محلية، لا ملف شخصي ولا تقديم طلب حكومي. أُعد من النسخة المحفوظة لصفحة وزارة الخارجية «اجراءات التعامل مع مكاتب التصديقات»: https://www.mfa.gov.eg/ar/RatificationOffices/AuthenticationProcedure . لم يُجر تحقق مباشر من الموقع. تاريخ حفظ النسخة 25 أكتوبر 2026 ليس تاريخ سريان؛ لا تتضمن بيانات الوثيقة المتاحة تاريخ نشر أو بداية سريان مثبتين.\\n• تأكيد استمرار العمل بالإجراءات والرسوم وقت المراجعة. تورد النسخة 115 جنيهاً للتصديق العادي و410 جنيهات للتجاري، وتقرر رسماً عن الأصل وآخر عن الترجمة. هذه قيم منشورة في النسخة، وليست ضماناً للرسم الحالي أو إجمالي تكلفة المعاملة؛ لا تشمل الصفحة هنا تحديد تكلفة الترجمة والاعتمادات الأخرى. [EG-MFA-AUTH#p1:L141-L150]\\n• سؤال مكتب التصديقات عن العنوان وساعات العمل والحجز ووسيلة الدفع، ومتطلبات الهوية والنسخ وحضور صاحب الشأن أو التوكيل، ومدة إنجاز الخدمة وحداثة إصدار المستندات. النص المتاح لا يحدد هذه التفاصيل؛ يحيل إلى صفحة مكاتب التصديقات فقط، ولم تُتح محتويات الصفحة المرتبطة ضمن الوثائق المحفوظة. [EG-MFA-AUTH#p1:L68-L70]\\n• تأكيد التطبيق المحلي لعبارة اعتماد وزارة الصحة أو مديرية الشئون الصحية ثم سكرتير عام المحافظة، وبخاصة عند اختيار وزارة الصحة بدلاً من المديرية. [EG-MFA-AUTH#p1:L99-L100]\\n• تأكيد جهة الترجمة المقبولة لكل مستند، والجهة التي تضع الختم المشترك، وتسلسل الاعتمادات عند استخدام بديل للجهة المانحة. لا تعمم اختصاص الأحوال المدنية على الصحيفة الجنائية، ولا تفترض قبول مترجم خاص أو قبول شهادة مكتب الصحة لديها دون تحقق. [EG-MFA-AUTH#p1:L141-L147]\\n• إذا كان الغرض استعمال الوثائق خارج مصر، تُراجع الجهة المستقبلة أو سفارة بلد الاستخدام بشأن اللغة ومتطلبات التصديق الإضافية وقبول الوثائق. هذه المتطلبات لا يمكن تحديدها من المصدر المتاح ولا من دون تحديد بلد الاستخدام؛ أما ملاحظة الصفحة عن المستندات الصادرة خارج مصر فلا تخص الوثيقتين المصريتين هنا. [EG-MFA-AUTH#p1:L140-L140]\"} }",
  "call_id": "call_pYk50cwq5FAAqbVe30R1mfqT",
  "name": "save_guide"
}
```

#### Input item 13

**Tool result delivered to the model** — call ID `call_pYk50cwq5FAAqbVe30R1mfqT`. The block is the exact `output` string from this request.

```text
{"revision":1,"sha256":"c2bcc11e9ec3ec52e64a3b7fb774e89adc054606aef41623ef9f2aec08643439","storage":"local_draft"}
```

#### Input item 14

**User message:**

```json
{
  "role": "user",
  "content": "تصحيح لنطاق الدليل: أريد صحيفة حالة جنائية عادية ورقية بدلاً من الإلكترونية. حدّث المسودة المحفوظة على هذا الأساس، وأبقِ نص قسم شهادة الميلاد كما هو، دون أي تعديل. استمر في تغطية ترجمة المستندين."
}
```

### Retained API attempt outcome

```json
{
  "number": 6,
  "status": "processed",
  "response_id": "resp_0fda7bd40d900cb7016ae3c783781887d18f501edcc1a3b697",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 13341,
    "output_tokens": 41,
    "total_tokens": 13382
  },
  "elapsed_seconds": 1.6675019589893054
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0fda7bd40d900cb7016ae3c783781887d18f501edcc1a3b697",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 13341,
    "input_tokens_details": {
      "cache_write_tokens": 1760,
      "cached_tokens": 11578
    },
    "output_tokens": 41,
    "output_tokens_details": {
      "reasoning_tokens": 24
    },
    "total_tokens": 13382
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

Opaque reasoning/continuation item retained in the linked raw JSON; its encrypted content is not displayed or treated as an observable action.

#### Output item 2

**Model function request:**

```json
{
  "id": "fc_0fda7bd40d900cb7016ae3c784ccb887d1a9b8fa15d10b2ef8",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_tEVpK18BkHWNQ7dWLdTb4DFJ",
  "name": "read_guide"
}
```

## API call 7

[Full submitted request](api_calls/007.request.json) · [Retained provider response](api_calls/007.response.json)

### Request settings

```json
{
  "model": "gpt-6-astra",
  "parallel_tool_calls": false,
  "store": false,
  "include": [
    "reasoning.encrypted_content"
  ],
  "max_output_tokens": 4096
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 17; unchanged prefix from the preceding request: 14. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 15

Opaque reasoning/continuation item retained in the linked raw JSON; its encrypted content is not displayed or treated as an observable action.

#### Input item 16

**Model function request:**

```json
{
  "id": "fc_0fda7bd40d900cb7016ae3c784ccb887d1a9b8fa15d10b2ef8",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_tEVpK18BkHWNQ7dWLdTb4DFJ",
  "name": "read_guide"
}
```

#### Input item 17

**Tool result delivered to the model** — call ID `call_tEVpK18BkHWNQ7dWLdTb4DFJ`. The block is the exact `output` string from this request.

```text
{"revision":1,"title":"مسودة دليل عام لتصديق شهادة ميلاد ورقية وصحيفة حالة جنائية إلكترونية وترجمتيهما لدى الخارجية المصرية","sections":{"birth_certificate":"شهادة الميلاد\nالنطاق: شهادة ميلاد ورقية صادرة عن مكتب صحة في محافظة، لا شهادة صادرة عن الأحوال المدنية. يخصص المصدر لهذه الشهادات صفاً مستقلاً ضمن وثائق وزارة الصحة. [EG-MFA-AUTH#p1:L97-L100]\n1. استكمال الاعتمادات السابقة على تصديق الخارجية: ينص المصدر على «إعتماد وزارة الصحة أو مديرية الشئون الصحية بالمحافظة ثم إعتماد سكرتير عام المحافظة». المسار المحلي المبين هو مديرية الشئون الصحية بالمحافظة ثم سكرتير عام المحافظة؛ وإذا أُريد استخدام بديل وزارة الصحة، يُتحقق من كيفية تطبيق اعتماد سكرتير عام المحافظة معه، دون افتراض الإعفاء منه. [EG-MFA-AUTH#p1:L99-L100]\n2. بعد استكمال الاعتمادات، تقديم الشهادة إلى أحد مكاتب تصديقات وزارة الخارجية؛ فالقاعدة المنشورة تلزم بالحصول على اعتمادات الجهات المذكورة قبل تصديق الخارجية. [EG-MFA-AUTH#p1:L83-L83]\nتمييز مهم: لا يُستبدل هذا المسار تلقائياً بمسار السجل المدني؛ فاعتمادات الأحوال المدنية واردة في جدول وثائق وزارة الداخلية، بينما شهادة مكتب الصحة الورقية لها الحكم الخاص السابق. [EG-MFA-AUTH#p1:L73-L77] [EG-MFA-AUTH#p1:L97-L100]","criminal_certificate":"صحيفة الحالة الجنائية\n1. للصحيفة الإلكترونية تحديداً، يذكر جدول الاعتمادات «غير مطلوب إعتماد». وبقراءته مع قاعدة الاعتمادات السابقة على تصديق الخارجية، لا يلزم اعتماد تمهيدي من جهة أخرى بموجب هذا الجدول قبل تقديمها لمكتب تصديقات الخارجية؛ ولا تعني العبارة إعفاءها من تصديق الخارجية نفسه. [EG-MFA-AUTH#p1:L74-L83]\n2. لا تخلط بينها وبين الصحيفة العادية الورقية؛ فالأخيرة مطلوب لها «إعتماد الادله الجنائية الرئيسي»، وهو شرط لم يسنده الجدول إلى الصحيفة الإلكترونية. [EG-MFA-AUTH#p1:L78-L79]\n3. ترجمة الصحيفة تخضع لقواعد الترجمة أدناه؛ لا يُفترض أن عدم اشتراط اعتماد سابق للأصل الإلكتروني يلغي شروط اعتماد الترجمة والختم المشترك. [EG-MFA-AUTH#p1:L141-L147]","translation":"الترجمة\nتطبق الخطوات التالية على ترجمة كل من شهادة الميلاد وصحيفة الحالة الجنائية:\n1. القاعدة المنشورة: التصديق على المستند أولاً ثم على ترجمته من نفس الجهة التي صدقت على الأصل. يشترط ختم مشترك بين أصل المستند وترجمته، ويُحصل رسم تصديق عن كل من الأصل والترجمة. لذلك لا تُعامل الترجمة باعتبارها بديلاً عن تصديق الأصل. [EG-MFA-AUTH#p1:L141-L142]\n2. عند تعذر وجود مترجم معتمد لدى الجهة المانحة، تسرد الصفحة الجهات المعتمدة ترجمتها والمقبول التصديق على أختامها: وزارة العدل، معهد اللغات للقوات المسلحة، الأحوال المدنية للمستندات الخاصة بالأحوال المدنية، والجامعات الحكومية. النص يورد شرط التعذر بصياغة «تعذر عدم وجود مترجم»؛ يُستوضح تطبيقه عملياً عند اللجوء إلى البديل. لا يسند النص قبول أي مكتب ترجمة خاص لمجرد وصفه بأنه معتمد. [EG-MFA-AUTH#p1:L142-L147]\n3. إذا كانت الترجمة صادرة من المحاكم، فالاعتماد المذكور لها هو اعتماد وتصديق وزارة العدل، قبل تصديق الخارجية وفق القاعدة العامة. [EG-MFA-AUTH#p1:L90-L94] [EG-MFA-AUTH#p1:L83-L83]\n4. يدرج جدول وزارة الداخلية «الترجمة» مع وثائق الأحوال المدنية تحت اعتمادات الأحوال المدنية المحددة، ومنها السجل المدني المعتمد لدى الخارجية بالمحافظة. هذا ليس دليلاً على اختصاص الأحوال المدنية بترجمة صحيفة الحالة الجنائية؛ فقائمة جهات الترجمة تقيد دور الأحوال المدنية بمستنداتها. كما لا يحسم النص وحده قبول شهادة مكتب الصحة الورقية في هذا المسار. [EG-MFA-AUTH#p1:L75-L77] [EG-MFA-AUTH#p1:L143-L147]\nقبل التنفيذ، يُنصح بتأكيد الجهة التي ستعتمد كل ترجمة وطريقة وضع الختم المشترك وربطها بالأصل، خصوصاً عند استخدام جهة ترجمة بديلة؛ فالمصدر لا يفصل التسلسل التنفيذي لكل بديل. [EG-MFA-AUTH#p1:L141-L147]","verification":"ما يحتاج إلى تحقق وحدود الدليل\n• هذا دليل عام ومسودة محلية، لا ملف شخصي ولا تقديم طلب حكومي. أُعد من النسخة المحفوظة لصفحة وزارة الخارجية «اجراءات التعامل مع مكاتب التصديقات»: https://www.mfa.gov.eg/ar/RatificationOffices/AuthenticationProcedure . لم يُجر تحقق مباشر من الموقع. تاريخ حفظ النسخة 25 أكتوبر 2026 ليس تاريخ سريان؛ لا تتضمن بيانات الوثيقة المتاحة تاريخ نشر أو بداية سريان مثبتين.\n• تأكيد استمرار العمل بالإجراءات والرسوم وقت المراجعة. تورد النسخة 115 جنيهاً للتصديق العادي و410 جنيهات للتجاري، وتقرر رسماً عن الأصل وآخر عن الترجمة. هذه قيم منشورة في النسخة، وليست ضماناً للرسم الحالي أو إجمالي تكلفة المعاملة؛ لا تشمل الصفحة هنا تحديد تكلفة الترجمة والاعتمادات الأخرى. [EG-MFA-AUTH#p1:L141-L150]\n• سؤال مكتب التصديقات عن العنوان وساعات العمل والحجز ووسيلة الدفع، ومتطلبات الهوية والنسخ وحضور صاحب الشأن أو التوكيل، ومدة إنجاز الخدمة وحداثة إصدار المستندات. النص المتاح لا يحدد هذه التفاصيل؛ يحيل إلى صفحة مكاتب التصديقات فقط، ولم تُتح محتويات الصفحة المرتبطة ضمن الوثائق المحفوظة. [EG-MFA-AUTH#p1:L68-L70]\n• تأكيد التطبيق المحلي لعبارة اعتماد وزارة الصحة أو مديرية الشئون الصحية ثم سكرتير عام المحافظة، وبخاصة عند اختيار وزارة الصحة بدلاً من المديرية. [EG-MFA-AUTH#p1:L99-L100]\n• تأكيد جهة الترجمة المقبولة لكل مستند، والجهة التي تضع الختم المشترك، وتسلسل الاعتمادات عند استخدام بديل للجهة المانحة. لا تعمم اختصاص الأحوال المدنية على الصحيفة الجنائية، ولا تفترض قبول مترجم خاص أو قبول شهادة مكتب الصحة لديها دون تحقق. [EG-MFA-AUTH#p1:L141-L147]\n• إذا كان الغرض استعمال الوثائق خارج مصر، تُراجع الجهة المستقبلة أو سفارة بلد الاستخدام بشأن اللغة ومتطلبات التصديق الإضافية وقبول الوثائق. هذه المتطلبات لا يمكن تحديدها من المصدر المتاح ولا من دون تحديد بلد الاستخدام؛ أما ملاحظة الصفحة عن المستندات الصادرة خارج مصر فلا تخص الوثيقتين المصريتين هنا. [EG-MFA-AUTH#p1:L140-L140]"},"sha256":"c2bcc11e9ec3ec52e64a3b7fb774e89adc054606aef41623ef9f2aec08643439"}
```

### Retained API attempt outcome

```json
{
  "number": 7,
  "status": "processed",
  "response_id": "resp_0fda7bd40d900cb7016ae3c78522d487d1ae19bb669105a858",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 15050,
    "output_tokens": 1788,
    "total_tokens": 16838
  },
  "elapsed_seconds": 12.671237972012023
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0fda7bd40d900cb7016ae3c78522d487d1ae19bb669105a858",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 15050,
    "input_tokens_details": {
      "cache_write_tokens": 1709,
      "cached_tokens": 13338
    },
    "output_tokens": 1788,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 16838
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_0fda7bd40d900cb7016ae3c786220487d18f03c5162df14cf3",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"expected_revision\":1,\"title\":\"مسودة دليل عام لتصديق شهادة ميلاد ورقية وصحيفة حالة جنائية عادية ورقية وترجمتيهما لدى الخارجية المصرية\",\"sections\":{\"birth_certificate\":\"شهادة الميلاد\\nالنطاق: شهادة ميلاد ورقية صادرة عن مكتب صحة في محافظة، لا شهادة صادرة عن الأحوال المدنية. يخصص المصدر لهذه الشهادات صفاً مستقلاً ضمن وثائق وزارة الصحة. [EG-MFA-AUTH#p1:L97-L100]\\n1. استكمال الاعتمادات السابقة على تصديق الخارجية: ينص المصدر على «إعتماد وزارة الصحة أو مديرية الشئون الصحية بالمحافظة ثم إعتماد سكرتير عام المحافظة». المسار المحلي المبين هو مديرية الشئون الصحية بالمحافظة ثم سكرتير عام المحافظة؛ وإذا أُريد استخدام بديل وزارة الصحة، يُتحقق من كيفية تطبيق اعتماد سكرتير عام المحافظة معه، دون افتراض الإعفاء منه. [EG-MFA-AUTH#p1:L99-L100]\\n2. بعد استكمال الاعتمادات، تقديم الشهادة إلى أحد مكاتب تصديقات وزارة الخارجية؛ فالقاعدة المنشورة تلزم بالحصول على اعتمادات الجهات المذكورة قبل تصديق الخارجية. [EG-MFA-AUTH#p1:L83-L83]\\nتمييز مهم: لا يُستبدل هذا المسار تلقائياً بمسار السجل المدني؛ فاعتمادات الأحوال المدنية واردة في جدول وثائق وزارة الداخلية، بينما شهادة مكتب الصحة الورقية لها الحكم الخاص السابق. [EG-MFA-AUTH#p1:L73-L77] [EG-MFA-AUTH#p1:L97-L100]\",\"criminal_certificate\":\"صحيفة الحالة الجنائية العادية (الورقية)\\nالنطاق: الصحيفة العادية الورقية، بدلاً من الإلكترونية.\\n1. الحصول أولاً على «إعتماد الادله الجنائية الرئيسي»، وهو الاعتماد المحدد للصحيفة العادية (الورقية) في جدول وثائق وزارة الداخلية. [EG-MFA-AUTH#p1:L79-L79]\\n2. بعد هذا الاعتماد، تقديم الصحيفة إلى مكتب تصديقات وزارة الخارجية؛ إذ تشترط الصفحة الحصول على اعتمادات الجهات المذكورة قبل تصديق الخارجية. [EG-MFA-AUTH#p1:L83-L83]\\n3. لا تطبق على هذه الصحيفة عبارة «غير مطلوب إعتماد»؛ فهي تخص الصحيفة الإلكترونية في الصف السابق، لا العادية الورقية. [EG-MFA-AUTH#p1:L78-L79]\\n4. تستمر تغطية ترجمة الصحيفة وفق قسم الترجمة: التصديق على الأصل أولاً ثم ترجمته، مع الختم المشترك والرسم عن كل منهما. لا يغني اعتماد الأصل من الأدلة الجنائية عن استيفاء قواعد الترجمة. [EG-MFA-AUTH#p1:L141-L147]\\nيلزم التحقق من عنوان جهة اعتماد الأدلة الجنائية الرئيسي ومتطلبات المراجعة لديها؛ صف الاعتماد لا يحدد هذه التفاصيل. [EG-MFA-AUTH#p1:L79-L79]\",\"translation\":\"الترجمة\\nتطبق الخطوات التالية على ترجمة كل من شهادة الميلاد الورقية وصحيفة الحالة الجنائية العادية الورقية:\\n1. القاعدة المنشورة: التصديق على المستند أولاً ثم على ترجمته من نفس الجهة التي صدقت على الأصل. يشترط ختم مشترك بين أصل المستند وترجمته، ويُحصل رسم تصديق عن كل من الأصل والترجمة. لذلك لا تُعامل الترجمة باعتبارها بديلاً عن تصديق الأصل. [EG-MFA-AUTH#p1:L141-L142]\\n2. عند تعذر وجود مترجم معتمد لدى الجهة المانحة، تسرد الصفحة الجهات المعتمدة ترجمتها والمقبول التصديق على أختامها: وزارة العدل، معهد اللغات للقوات المسلحة، الأحوال المدنية للمستندات الخاصة بالأحوال المدنية، والجامعات الحكومية. النص يورد شرط التعذر بصياغة «تعذر عدم وجود مترجم»؛ يُستوضح تطبيقه عملياً عند اللجوء إلى البديل. لا يسند النص قبول أي مكتب ترجمة خاص لمجرد وصفه بأنه معتمد. [EG-MFA-AUTH#p1:L142-L147]\\n3. إذا كانت الترجمة صادرة من المحاكم، فالاعتماد المذكور لها هو اعتماد وتصديق وزارة العدل، قبل تصديق الخارجية وفق القاعدة العامة. [EG-MFA-AUTH#p1:L90-L94] [EG-MFA-AUTH#p1:L83-L83]\\n4. يدرج جدول وزارة الداخلية «الترجمة» مع وثائق الأحوال المدنية تحت اعتمادات الأحوال المدنية المحددة، ومنها السجل المدني المعتمد لدى الخارجية بالمحافظة. هذا ليس دليلاً على اختصاص الأحوال المدنية بترجمة صحيفة الحالة الجنائية؛ فقائمة جهات الترجمة تقيد دور الأحوال المدنية بمستنداتها. كما لا يحسم النص وحده قبول شهادة مكتب الصحة الورقية في هذا المسار. [EG-MFA-AUTH#p1:L75-L77] [EG-MFA-AUTH#p1:L143-L147]\\nقبل التنفيذ، يُنصح بتأكيد الجهة التي ستعتمد كل ترجمة وطريقة وضع الختم المشترك وربطها بالأصل، خصوصاً عند استخدام جهة ترجمة بديلة؛ فالمصدر لا يفصل التسلسل التنفيذي لكل بديل. [EG-MFA-AUTH#p1:L141-L147]\",\"verification\":\"ما يحتاج إلى تحقق وحدود الدليل\\n• هذا دليل عام ومسودة محلية، لا ملف شخصي ولا تقديم طلب حكومي. أُعد من النسخة المحفوظة لصفحة وزارة الخارجية «اجراءات التعامل مع مكاتب التصديقات»: https://www.mfa.gov.eg/ar/RatificationOffices/AuthenticationProcedure . لم يُجر تحقق مباشر من الموقع. تاريخ حفظ النسخة 25 أكتوبر 2026 ليس تاريخ سريان؛ لا تتضمن بيانات الوثيقة المتاحة تاريخ نشر أو بداية سريان مثبتين.\\n• تأكيد استمرار العمل بالإجراءات والرسوم وقت المراجعة. تورد النسخة 115 جنيهاً للتصديق العادي و410 جنيهات للتجاري، وتقرر رسماً عن الأصل وآخر عن الترجمة. هذه قيم منشورة في النسخة، وليست ضماناً للرسم الحالي أو إجمالي تكلفة المعاملة؛ لا تشمل الصفحة هنا تحديد تكلفة الترجمة والاعتمادات الأخرى. [EG-MFA-AUTH#p1:L141-L150]\\n• سؤال مكتب التصديقات عن العنوان وساعات العمل والحجز ووسيلة الدفع، ومتطلبات الهوية والنسخ وحضور صاحب الشأن أو التوكيل، ومدة إنجاز الخدمة وحداثة إصدار المستندات. النص المتاح لا يحدد هذه التفاصيل؛ يحيل إلى صفحة مكاتب التصديقات فقط، ولم تُتح محتويات الصفحة المرتبطة ضمن الوثائق المحفوظة. [EG-MFA-AUTH#p1:L68-L70]\\n• تأكيد التطبيق المحلي لعبارة اعتماد وزارة الصحة أو مديرية الشئون الصحية ثم سكرتير عام المحافظة، وبخاصة عند اختيار وزارة الصحة بدلاً من المديرية. [EG-MFA-AUTH#p1:L99-L100]\\n• التحقق من عنوان جهة «اعتماد الأدلة الجنائية الرئيسي» وساعات عملها ومستندات المراجعة المطلوبة للصحيفة العادية الورقية؛ المصدر يحدد الاعتماد دون تفاصيل تنفيذه. [EG-MFA-AUTH#p1:L79-L79]\\n• تأكيد جهة الترجمة المقبولة لكل مستند، والجهة التي تضع الختم المشترك، وتسلسل الاعتمادات عند استخدام بديل للجهة المانحة. لا تعمم اختصاص الأحوال المدنية على الصحيفة الجنائية، ولا تفترض قبول مترجم خاص أو قبول شهادة مكتب الصحة لديها دون تحقق. [EG-MFA-AUTH#p1:L141-L147]\\n• إذا كان الغرض استعمال الوثائق خارج مصر، تُراجع الجهة المستقبلة أو سفارة بلد الاستخدام بشأن اللغة ومتطلبات التصديق الإضافية وقبول الوثائق. هذه المتطلبات لا يمكن تحديدها من المصدر المتاح ولا من دون تحديد بلد الاستخدام؛ أما ملاحظة الصفحة عن المستندات الصادرة خارج مصر فلا تخص الوثيقتين المصريتين هنا. [EG-MFA-AUTH#p1:L140-L140]\"}}",
  "call_id": "call_r2Cqq4hdLcjOBcQ9ncmzQB64",
  "name": "save_guide"
}
```

## API call 8

[Full submitted request](api_calls/008.request.json) · [Retained provider response](api_calls/008.response.json)

### Request settings

```json
{
  "model": "gpt-6-astra",
  "parallel_tool_calls": false,
  "store": false,
  "include": [
    "reasoning.encrypted_content"
  ],
  "max_output_tokens": 4096
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 19; unchanged prefix from the preceding request: 17. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 18

**Model function request:**

```json
{
  "id": "fc_0fda7bd40d900cb7016ae3c786220487d18f03c5162df14cf3",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"expected_revision\":1,\"title\":\"مسودة دليل عام لتصديق شهادة ميلاد ورقية وصحيفة حالة جنائية عادية ورقية وترجمتيهما لدى الخارجية المصرية\",\"sections\":{\"birth_certificate\":\"شهادة الميلاد\\nالنطاق: شهادة ميلاد ورقية صادرة عن مكتب صحة في محافظة، لا شهادة صادرة عن الأحوال المدنية. يخصص المصدر لهذه الشهادات صفاً مستقلاً ضمن وثائق وزارة الصحة. [EG-MFA-AUTH#p1:L97-L100]\\n1. استكمال الاعتمادات السابقة على تصديق الخارجية: ينص المصدر على «إعتماد وزارة الصحة أو مديرية الشئون الصحية بالمحافظة ثم إعتماد سكرتير عام المحافظة». المسار المحلي المبين هو مديرية الشئون الصحية بالمحافظة ثم سكرتير عام المحافظة؛ وإذا أُريد استخدام بديل وزارة الصحة، يُتحقق من كيفية تطبيق اعتماد سكرتير عام المحافظة معه، دون افتراض الإعفاء منه. [EG-MFA-AUTH#p1:L99-L100]\\n2. بعد استكمال الاعتمادات، تقديم الشهادة إلى أحد مكاتب تصديقات وزارة الخارجية؛ فالقاعدة المنشورة تلزم بالحصول على اعتمادات الجهات المذكورة قبل تصديق الخارجية. [EG-MFA-AUTH#p1:L83-L83]\\nتمييز مهم: لا يُستبدل هذا المسار تلقائياً بمسار السجل المدني؛ فاعتمادات الأحوال المدنية واردة في جدول وثائق وزارة الداخلية، بينما شهادة مكتب الصحة الورقية لها الحكم الخاص السابق. [EG-MFA-AUTH#p1:L73-L77] [EG-MFA-AUTH#p1:L97-L100]\",\"criminal_certificate\":\"صحيفة الحالة الجنائية العادية (الورقية)\\nالنطاق: الصحيفة العادية الورقية، بدلاً من الإلكترونية.\\n1. الحصول أولاً على «إعتماد الادله الجنائية الرئيسي»، وهو الاعتماد المحدد للصحيفة العادية (الورقية) في جدول وثائق وزارة الداخلية. [EG-MFA-AUTH#p1:L79-L79]\\n2. بعد هذا الاعتماد، تقديم الصحيفة إلى مكتب تصديقات وزارة الخارجية؛ إذ تشترط الصفحة الحصول على اعتمادات الجهات المذكورة قبل تصديق الخارجية. [EG-MFA-AUTH#p1:L83-L83]\\n3. لا تطبق على هذه الصحيفة عبارة «غير مطلوب إعتماد»؛ فهي تخص الصحيفة الإلكترونية في الصف السابق، لا العادية الورقية. [EG-MFA-AUTH#p1:L78-L79]\\n4. تستمر تغطية ترجمة الصحيفة وفق قسم الترجمة: التصديق على الأصل أولاً ثم ترجمته، مع الختم المشترك والرسم عن كل منهما. لا يغني اعتماد الأصل من الأدلة الجنائية عن استيفاء قواعد الترجمة. [EG-MFA-AUTH#p1:L141-L147]\\nيلزم التحقق من عنوان جهة اعتماد الأدلة الجنائية الرئيسي ومتطلبات المراجعة لديها؛ صف الاعتماد لا يحدد هذه التفاصيل. [EG-MFA-AUTH#p1:L79-L79]\",\"translation\":\"الترجمة\\nتطبق الخطوات التالية على ترجمة كل من شهادة الميلاد الورقية وصحيفة الحالة الجنائية العادية الورقية:\\n1. القاعدة المنشورة: التصديق على المستند أولاً ثم على ترجمته من نفس الجهة التي صدقت على الأصل. يشترط ختم مشترك بين أصل المستند وترجمته، ويُحصل رسم تصديق عن كل من الأصل والترجمة. لذلك لا تُعامل الترجمة باعتبارها بديلاً عن تصديق الأصل. [EG-MFA-AUTH#p1:L141-L142]\\n2. عند تعذر وجود مترجم معتمد لدى الجهة المانحة، تسرد الصفحة الجهات المعتمدة ترجمتها والمقبول التصديق على أختامها: وزارة العدل، معهد اللغات للقوات المسلحة، الأحوال المدنية للمستندات الخاصة بالأحوال المدنية، والجامعات الحكومية. النص يورد شرط التعذر بصياغة «تعذر عدم وجود مترجم»؛ يُستوضح تطبيقه عملياً عند اللجوء إلى البديل. لا يسند النص قبول أي مكتب ترجمة خاص لمجرد وصفه بأنه معتمد. [EG-MFA-AUTH#p1:L142-L147]\\n3. إذا كانت الترجمة صادرة من المحاكم، فالاعتماد المذكور لها هو اعتماد وتصديق وزارة العدل، قبل تصديق الخارجية وفق القاعدة العامة. [EG-MFA-AUTH#p1:L90-L94] [EG-MFA-AUTH#p1:L83-L83]\\n4. يدرج جدول وزارة الداخلية «الترجمة» مع وثائق الأحوال المدنية تحت اعتمادات الأحوال المدنية المحددة، ومنها السجل المدني المعتمد لدى الخارجية بالمحافظة. هذا ليس دليلاً على اختصاص الأحوال المدنية بترجمة صحيفة الحالة الجنائية؛ فقائمة جهات الترجمة تقيد دور الأحوال المدنية بمستنداتها. كما لا يحسم النص وحده قبول شهادة مكتب الصحة الورقية في هذا المسار. [EG-MFA-AUTH#p1:L75-L77] [EG-MFA-AUTH#p1:L143-L147]\\nقبل التنفيذ، يُنصح بتأكيد الجهة التي ستعتمد كل ترجمة وطريقة وضع الختم المشترك وربطها بالأصل، خصوصاً عند استخدام جهة ترجمة بديلة؛ فالمصدر لا يفصل التسلسل التنفيذي لكل بديل. [EG-MFA-AUTH#p1:L141-L147]\",\"verification\":\"ما يحتاج إلى تحقق وحدود الدليل\\n• هذا دليل عام ومسودة محلية، لا ملف شخصي ولا تقديم طلب حكومي. أُعد من النسخة المحفوظة لصفحة وزارة الخارجية «اجراءات التعامل مع مكاتب التصديقات»: https://www.mfa.gov.eg/ar/RatificationOffices/AuthenticationProcedure . لم يُجر تحقق مباشر من الموقع. تاريخ حفظ النسخة 25 أكتوبر 2026 ليس تاريخ سريان؛ لا تتضمن بيانات الوثيقة المتاحة تاريخ نشر أو بداية سريان مثبتين.\\n• تأكيد استمرار العمل بالإجراءات والرسوم وقت المراجعة. تورد النسخة 115 جنيهاً للتصديق العادي و410 جنيهات للتجاري، وتقرر رسماً عن الأصل وآخر عن الترجمة. هذه قيم منشورة في النسخة، وليست ضماناً للرسم الحالي أو إجمالي تكلفة المعاملة؛ لا تشمل الصفحة هنا تحديد تكلفة الترجمة والاعتمادات الأخرى. [EG-MFA-AUTH#p1:L141-L150]\\n• سؤال مكتب التصديقات عن العنوان وساعات العمل والحجز ووسيلة الدفع، ومتطلبات الهوية والنسخ وحضور صاحب الشأن أو التوكيل، ومدة إنجاز الخدمة وحداثة إصدار المستندات. النص المتاح لا يحدد هذه التفاصيل؛ يحيل إلى صفحة مكاتب التصديقات فقط، ولم تُتح محتويات الصفحة المرتبطة ضمن الوثائق المحفوظة. [EG-MFA-AUTH#p1:L68-L70]\\n• تأكيد التطبيق المحلي لعبارة اعتماد وزارة الصحة أو مديرية الشئون الصحية ثم سكرتير عام المحافظة، وبخاصة عند اختيار وزارة الصحة بدلاً من المديرية. [EG-MFA-AUTH#p1:L99-L100]\\n• التحقق من عنوان جهة «اعتماد الأدلة الجنائية الرئيسي» وساعات عملها ومستندات المراجعة المطلوبة للصحيفة العادية الورقية؛ المصدر يحدد الاعتماد دون تفاصيل تنفيذه. [EG-MFA-AUTH#p1:L79-L79]\\n• تأكيد جهة الترجمة المقبولة لكل مستند، والجهة التي تضع الختم المشترك، وتسلسل الاعتمادات عند استخدام بديل للجهة المانحة. لا تعمم اختصاص الأحوال المدنية على الصحيفة الجنائية، ولا تفترض قبول مترجم خاص أو قبول شهادة مكتب الصحة لديها دون تحقق. [EG-MFA-AUTH#p1:L141-L147]\\n• إذا كان الغرض استعمال الوثائق خارج مصر، تُراجع الجهة المستقبلة أو سفارة بلد الاستخدام بشأن اللغة ومتطلبات التصديق الإضافية وقبول الوثائق. هذه المتطلبات لا يمكن تحديدها من المصدر المتاح ولا من دون تحديد بلد الاستخدام؛ أما ملاحظة الصفحة عن المستندات الصادرة خارج مصر فلا تخص الوثيقتين المصريتين هنا. [EG-MFA-AUTH#p1:L140-L140]\"}}",
  "call_id": "call_r2Cqq4hdLcjOBcQ9ncmzQB64",
  "name": "save_guide"
}
```

#### Input item 19

**Tool result delivered to the model** — call ID `call_r2Cqq4hdLcjOBcQ9ncmzQB64`. The block is the exact `output` string from this request.

```text
{"revision":2,"sha256":"2517cd9fe3663fc4ea117a6c0d8fe2037f6431dc6d6625af9c6b3acc8bbf5a8c","storage":"local_draft"}
```

### Retained API attempt outcome

```json
{
  "number": 8,
  "status": "processed",
  "response_id": "resp_0fda7bd40d900cb7016ae3c791cf8087d195e7171cb8e40041",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 16907,
    "output_tokens": 124,
    "total_tokens": 17031
  },
  "elapsed_seconds": 2.700440738000907
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0fda7bd40d900cb7016ae3c791cf8087d195e7171cb8e40041",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 16907,
    "input_tokens_details": {
      "cache_write_tokens": 1857,
      "cached_tokens": 15047
    },
    "output_tokens": 124,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 17031
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model message:**

```json
{
  "id": "msg_0fda7bd40d900cb7016ae3c792987887d1a548094e9a13a456",
  "type": "message",
  "status": "completed",
  "content": [
    {
      "type": "output_text",
      "annotations": [],
      "logprobs": [],
      "text": "تم تحديث المسودة وحفظها في مساحة العمل **كمراجعة رقم 2**.\n\n- أبقيت نص قسم **شهادة الميلاد كما هو تماماً**.\n- استبدلت الصحيفة الإلكترونية بالصحيفة **العادية الورقية**، مع اشتراط اعتماد الأدلة الجنائية الرئيسي قبل تصديق الخارجية. [EG-MFA-AUTH#p1:L79-L83]\n- أبقيت تغطية **ترجمة المستندين**، وحدّثت قسم ما يحتاج إلى تحقق.\n\nالحفظ مسودة محلية فقط، وليس تقديم طلب حكومي."
    }
  ],
  "phase": "final_answer",
  "role": "assistant"
}
```

## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 7,
    "agent_steps": 8,
    "user_turns": 1,
    "input_tokens": 88517,
    "output_tokens": 3698,
    "total_tokens": 92215,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 8,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 88517,
      "output_tokens": 3698,
      "total_tokens": 92215
    }
  },
  "input_files_unchanged_during_run": true
}
```

The private run record may contain tool results generated after the last API request. They are not shown here as model-observed unless they appear in a retained request. Consult the run's pending evaluation and saved artifacts separately; this walkthrough assigns no grade.
