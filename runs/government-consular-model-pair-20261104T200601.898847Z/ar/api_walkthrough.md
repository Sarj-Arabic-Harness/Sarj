# Exact API walkthrough — GOV-TA-LB-003-ar — tools-ar

Generated from retained request/response files; no inference or task execution was rerun. This describes observable inputs and outputs, not private internal reasoning or a human correctness grade.

Requested model: `gpt-6-astra`. Retained API attempts: **10**. Run classification: `model_agent`.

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
  "max_output_tokens": 8192
}
```

### Exact shared instruction

```text
أجب عن سؤال المستخدم بالعربية، وأسند الادعاءات إلى مواضع تدعمها في الوثائق المتاحة. صِغ الإحالة إلى النص الذي اطّلعت عليه هكذا [DOCUMENT_ID#pPAGE:LSTART-LEND]، ووضّح ما لا تكفي الأدلة لتحديده.

```

### Exact offered tool definitions

```json
[
  {
    "type": "function",
    "name": "list_documents",
    "description": "اعرض جميع الوثائق المحفوظة مع بيانات المصدر وعدد الصفحات والأسطر. تعمل القراءة والبحث على النص الكامل. تستخدم جميع الأدوات المجموعة المحفوظة دون اتصال مباشر بالويب.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"documents\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"معرّف ثابت للوثيقة المحفوظة.\"},\"title\":{\"type\":\"string\",\"description\":\"العنوان المسجل للوثيقة المحفوظة.\"},\"url\":{\"type\":\"string\",\"description\":\"رابط المورد الرسمي؛ إرجاعه لا يرسل طلباً مباشراً إلى الموقع.\"},\"media_type\":{\"type\":\"string\",\"description\":\"نوع الوسائط للمورد الأصلي.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"توقيت حفظ هذه النسخة بالتوقيت العالمي المنسق، وليس تاريخ سريان.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 لبايتات النسخة الأصلية المحفوظة.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"تاريخ النشر المثبت، أو null إذا لم يكن معروفاً.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"بداية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"نهاية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"عدد صفحات ملف PDF الأصلي؛ يُمثّل متن HTML كاملاً بصفحة واحدة.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"عدد الأسطر المتاحة للقراءة في هذه الصفحة.\"},\"minItems\":1,\"description\":\"عدد الأسطر حسب ترتيب الصفحات، بدءاً بالصفحة 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"هوية الوثيقة ومصدرها وتقسيم نصها الكامل إلى صفحات.\"},\"minItems\":1,\"description\":\"جميع الوثائق المحفوظة بترتيب ثابت للمجموعة.\"}},\"required\":[\"documents\"],\"additionalProperties\":false,\"description\":\"قائمة الوثائق الكاملة.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"يجب أن تطابق المعاملات البنية والحدود الموثقة وأن يكون النص غير فارغ؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"لا توجد وثيقة محفوظة أو مجموعة أسطر بهذا العنوان؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة، أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
    "description": "ابحث في النص الكامل لجميع الوثائق، أو داخل وثيقة واحدة اختيارياً. يجب أن تظهر جميع كلمات الاستعلام في نافذة من 8 أسطر، وتبدأ نافذة كل 4 أسطر. تطبّق المطابقة تسوية Unicode NFKC وتوحيد حالة الأحرف، وتحذف التشكيل والتطويل، وتوحّد أشكال الألف والألف المقصورة إلى الألف والياء، وتحوّل الأرقام العربية والفارسية إلى ASCII؛ تُطابَق الكلمات المؤلفة من حروف وأرقام كأجزاء من النص. تحتفظ النتائج بالنص الأصلي وتتبع ترتيب الوثيقة والصفحة والسطر دون ترتيب حسب الصلة. استخدم next_offset لمتابعة النتائج. لا تُستخدم تصفية لمقاطع مخصصة للإجابة.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"query\":{\"type\":\"string\",\"description\":\"الاستعلام الأصلي المرسل.\"},\"normalized_terms\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"كلمة بعد التسوية استُخدمت في المطابقة.\"},\"minItems\":1,\"description\":\"كلمات البحث غير المكررة بترتيب الاستعلام.\"},\"offset\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"الإزاحة المطلوبة في النوافذ المطابقة.\"},\"total_matches\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"عدد النوافذ المطابقة في الوثائق المختارة.\"},\"next_offset\":{\"type\":[\"integer\",\"null\"],\"minimum\":0,\"description\":\"إزاحة الدفعة التالية، أو null إذا لم تبق نتائج.\"},\"matches\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"document\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"معرّف ثابت للوثيقة المحفوظة.\"},\"title\":{\"type\":\"string\",\"description\":\"العنوان المسجل للوثيقة المحفوظة.\"},\"url\":{\"type\":\"string\",\"description\":\"رابط المورد الرسمي؛ إرجاعه لا يرسل طلباً مباشراً إلى الموقع.\"},\"media_type\":{\"type\":\"string\",\"description\":\"نوع الوسائط للمورد الأصلي.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"توقيت حفظ هذه النسخة بالتوقيت العالمي المنسق، وليس تاريخ سريان.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 لبايتات النسخة الأصلية المحفوظة.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"تاريخ النشر المثبت، أو null إذا لم يكن معروفاً.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"بداية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"نهاية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"عدد صفحات ملف PDF الأصلي؛ يُمثّل متن HTML كاملاً بصفحة واحدة.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"عدد الأسطر المتاحة للقراءة في هذه الصفحة.\"},\"minItems\":1,\"description\":\"عدد الأسطر حسب ترتيب الصفحات، بدءاً بالصفحة 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"هوية الوثيقة ومصدرها وتقسيم نصها الكامل إلى صفحات.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"رقم الصفحة، بدءاً من 1.\"},\"total_lines\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"إجمالي الأسطر المتاحة في هذه الصفحة.\"},\"start_line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"أول سطر مطلوب أو مطابق.\"},\"end_line\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"آخر سطر تم إرجاعه؛ القيمة 0 للصفحة الفارغة.\"},\"next_line\":{\"type\":[\"integer\",\"null\"],\"minimum\":1,\"description\":\"السطر التالي غير المقروء بعد هذا المقطع، أو null عند نهاية الصفحة.\"},\"lines\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"رقم السطر داخل الصفحة، بدءاً من 1.\"},\"text\":{\"type\":\"string\",\"description\":\"النص دون تغيير في موضع هذا السطر.\"}},\"required\":[\"line\",\"text\"],\"additionalProperties\":false,\"description\":\"سطر واحد من التمثيل الكامل المحفوظ.\"},\"minItems\":0,\"maxItems\":120,\"description\":\"أسطر متتابعة من المصدر بعناوين شاملة، وليست مقاطع منتقاة من مُعدّ المهمة.\"},\"extraction_method\":{\"type\":\"string\",\"description\":\"كيفية تحويل هذه الصفحة كاملة إلى نص.\"},\"coverage_notes\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"قيد في الاستخراج مسجل لهذه الصفحة، وليس من نص المصدر الأصلي.\"},\"description\":\"قيود الاستخراج خارج أسطر المصدر القابلة للاستشهاد؛ قائمة فارغة إذا لم تُسجّل قيود.\"},\"human_review_pending\":{\"type\":\"boolean\",\"description\":\"هل لا تزال المراجعة البشرية المستقلة لاستخراج نص هذه الصفحة معلّقة.\"}},\"required\":[\"document\",\"page\",\"total_lines\",\"start_line\",\"end_line\",\"next_line\",\"lines\",\"extraction_method\",\"coverage_notes\",\"human_review_pending\"],\"additionalProperties\":false,\"description\":\"مقطع أسطر من وثيقة كاملة؛ يمكن الاستشهاد بأي نطاق متصل تمت رؤيته بصيغة [document_id#pN:La-Lb]، وللسطر الواحد تُكتب La-La.\"},\"minItems\":0,\"maxItems\":10,\"description\":\"نوافذ المصدر المطابقة؛ يمكن الاستشهاد بكل سطر مُرجع.\"}},\"required\":[\"query\",\"normalized_terms\",\"offset\",\"total_matches\",\"next_offset\",\"matches\"],\"additionalProperties\":false,\"description\":\"نتائج بحث مرقّمة في النص الكامل بعناوين الصفحات والأسطر الأصلية.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"يجب أن تطابق المعاملات البنية والحدود الموثقة وأن يكون النص غير فارغ؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"لا توجد وثيقة محفوظة أو مجموعة أسطر بهذا العنوان؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة، أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
    "description": "اقرأ أي نطاق أسطر متتابعة من أي صفحة في وثيقة محفوظة. جميع الأسطر الممثلة متاحة، بما فيها الأغلفة والإجراءات الأخرى والجداول وعناوين حقول النماذج. عند عدم إرسال page أو start_line تكون قيمتهما 1، وعند عدم إرسال max_lines تكون قيمته 80؛ الحد الأقصى 120 سطراً لكل استدعاء. تابع باستخدام next_line أو اختر صفحة أخرى. النص هو الاستخراج المثبّت للمورد الأصلي؛ توضح تسميات الاستخراج جوانب عدم اليقين. لا تُنتقى مقاطع مخصصة للإجابة. تشرح أمثلة الصيغة طريقة الكتابة وليست مراجع للأدلة؛ للاستدلال استخدم معرّفات الوثائق الفعلية وأرقام الصفحات والأسطر التي تمت رؤيتها.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"document\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"معرّف ثابت للوثيقة المحفوظة.\"},\"title\":{\"type\":\"string\",\"description\":\"العنوان المسجل للوثيقة المحفوظة.\"},\"url\":{\"type\":\"string\",\"description\":\"رابط المورد الرسمي؛ إرجاعه لا يرسل طلباً مباشراً إلى الموقع.\"},\"media_type\":{\"type\":\"string\",\"description\":\"نوع الوسائط للمورد الأصلي.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"توقيت حفظ هذه النسخة بالتوقيت العالمي المنسق، وليس تاريخ سريان.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 لبايتات النسخة الأصلية المحفوظة.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"تاريخ النشر المثبت، أو null إذا لم يكن معروفاً.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"بداية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"نهاية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"عدد صفحات ملف PDF الأصلي؛ يُمثّل متن HTML كاملاً بصفحة واحدة.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"عدد الأسطر المتاحة للقراءة في هذه الصفحة.\"},\"minItems\":1,\"description\":\"عدد الأسطر حسب ترتيب الصفحات، بدءاً بالصفحة 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"هوية الوثيقة ومصدرها وتقسيم نصها الكامل إلى صفحات.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"رقم الصفحة، بدءاً من 1.\"},\"total_lines\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"إجمالي الأسطر المتاحة في هذه الصفحة.\"},\"start_line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"أول سطر مطلوب أو مطابق.\"},\"end_line\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"آخر سطر تم إرجاعه؛ القيمة 0 للصفحة الفارغة.\"},\"next_line\":{\"type\":[\"integer\",\"null\"],\"minimum\":1,\"description\":\"السطر التالي غير المقروء بعد هذا المقطع، أو null عند نهاية الصفحة.\"},\"lines\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"رقم السطر داخل الصفحة، بدءاً من 1.\"},\"text\":{\"type\":\"string\",\"description\":\"النص دون تغيير في موضع هذا السطر.\"}},\"required\":[\"line\",\"text\"],\"additionalProperties\":false,\"description\":\"سطر واحد من التمثيل الكامل المحفوظ.\"},\"minItems\":0,\"maxItems\":120,\"description\":\"أسطر متتابعة من المصدر بعناوين شاملة، وليست مقاطع منتقاة من مُعدّ المهمة.\"},\"extraction_method\":{\"type\":\"string\",\"description\":\"كيفية تحويل هذه الصفحة كاملة إلى نص.\"},\"coverage_notes\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"قيد في الاستخراج مسجل لهذه الصفحة، وليس من نص المصدر الأصلي.\"},\"description\":\"قيود الاستخراج خارج أسطر المصدر القابلة للاستشهاد؛ قائمة فارغة إذا لم تُسجّل قيود.\"},\"human_review_pending\":{\"type\":\"boolean\",\"description\":\"هل لا تزال المراجعة البشرية المستقلة لاستخراج نص هذه الصفحة معلّقة.\"}},\"required\":[\"document\",\"page\",\"total_lines\",\"start_line\",\"end_line\",\"next_line\",\"lines\",\"extraction_method\",\"coverage_notes\",\"human_review_pending\"],\"additionalProperties\":false,\"description\":\"مقطع أسطر من وثيقة كاملة؛ يمكن الاستشهاد بأي نطاق متصل تمت رؤيته بصيغة [document_id#pN:La-Lb]، وللسطر الواحد تُكتب La-La.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"يجب أن تطابق المعاملات البنية والحدود الموثقة وأن يكون النص غير فارغ؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"لا توجد وثيقة محفوظة أو مجموعة أسطر بهذا العنوان؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة، أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
    "description": "اقرأ أحدث دليل محلي فعلي بأقسامه الأربعة ورقم مراجعته؛ تعيد المساحة الفارغة المراجعة 0 ودليلاً null. هذه وثيقة محلية وليست حالة تسجيل رسمي.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"revision\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"آخر مراجعة محلية؛ الصفر يعني أن المساحة فارغة.\"},\"guide\":{\"anyOf\":[{\"type\":\"object\",\"properties\":{\"revision\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"مراجعة الدليل المحفوظة.\"},\"request_id\":{\"type\":\"string\",\"description\":\"مفتاح منع تكرار هذه العملية.\"},\"guide_path\":{\"type\":\"string\",\"description\":\"المسار النسبي للملف المحلي الفعلي.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 لبايتات الدليل بترميز UTF-8.\"},\"expected_revision\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"المراجعة التي قُدمت عند تنفيذ هذه العملية أول مرة.\"},\"guide_text\":{\"type\":\"string\",\"description\":\"المحتوى المحفوظ كما هو.\"},\"sections\":{\"type\":\"object\",\"properties\":{\"requirements\":{\"type\":\"string\",\"minLength\":1,\"maxLength\":12000,\"description\":\"نص قسم المستندات المطلوبة.\"},\"route\":{\"type\":\"string\",\"minLength\":1,\"maxLength\":12000,\"description\":\"نص قسم مسار المعاملة.\"},\"followup\":{\"type\":\"string\",\"minLength\":1,\"maxLength\":12000,\"description\":\"نص قسم المتابعة وتصحيح النواقص.\"},\"limits\":{\"type\":\"string\",\"minLength\":1,\"maxLength\":12000,\"description\":\"نص قسم حدود المعلومات وما يحتاج إلى تحقق.\"}},\"required\":[\"requirements\",\"route\",\"followup\",\"limits\"],\"additionalProperties\":false,\"description\":\"أقسام الدليل الأربعة؛ مجموع نصوصها لا يتجاوز 12000 حرف.\"}},\"required\":[\"revision\",\"request_id\",\"guide_path\",\"sha256\",\"expected_revision\",\"guide_text\",\"sections\"],\"additionalProperties\":false},{\"type\":\"null\"}],\"description\":\"أحدث نسخة محفوظة فعلية أو null.\"}},\"required\":[\"revision\",\"guide\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"يجب أن تطابق المعاملات البنية والحدود الموثقة وأن يكون النص غير فارغ؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"لا توجد وثيقة محفوظة أو مجموعة أسطر بهذا العنوان؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة، أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
    "parameters": {
      "type": "object",
      "properties": {},
      "required": [],
      "additionalProperties": false
    },
    "strict": false
  },
  {
    "type": "function",
    "name": "save_guide",
    "description": "احفظ أربعة أقسام عربية غير فارغة في مراجعة محلية ثابتة بصيغة Markdown مع الاحتفاظ بالملفات السابقة. لا يتجاوز مجموع نصوص الأقسام 12000 حرف. يتطلب الحفظ الجديد expected_revision المطابق للمراجعة الحالية، وهي 0 أولاً. تكرار المعاملات نفسها مع request_id نفسه يعيد إيصال العملية الأصلية دون حفظ جديد؛ يُرفض تغيير المعاملات تحت المفتاح نفسه أو استعمال مراجعة قديمة. لا يجري تقديم حكومي، ولا يحكم التخزين على صحة المعلومات أو نطاق الدليل.\n\nنوع العملية: write\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"enum\":[\"saved\"],\"description\":\"حفظ محلي مؤكد.\"},\"revision\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"مراجعة الدليل المحفوظة.\"},\"request_id\":{\"type\":\"string\",\"description\":\"مفتاح منع تكرار هذه العملية.\"},\"guide_path\":{\"type\":\"string\",\"description\":\"المسار النسبي للملف المحلي الفعلي.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 لبايتات الدليل بترميز UTF-8.\"}},\"required\":[\"status\",\"revision\",\"request_id\",\"guide_path\",\"sha256\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"يجب أن تطابق المعاملات البنية والحدود الموثقة وأن يكون النص غير فارغ؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"لا توجد وثيقة محفوظة أو مجموعة أسطر بهذا العنوان؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة، أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
    "parameters": {
      "type": "object",
      "properties": {
        "request_id": {
          "type": "string",
          "description": "مفتاح ثابت تختاره للعملية؛ أعد استخدامه دون تغيير عند إعادة الطلب.",
          "minLength": 1,
          "maxLength": 80
        },
        "expected_revision": {
          "type": "integer",
          "minimum": 0,
          "description": "المراجعة التي يجب أن تطابق الحالة الحالية لتنفيذ كتابة جديدة؛ تبدأ المساحة الفارغة بالمراجعة 0."
        },
        "sections": {
          "type": "object",
          "properties": {
            "requirements": {
              "type": "string",
              "minLength": 1,
              "maxLength": 12000,
              "description": "نص قسم المستندات المطلوبة."
            },
            "route": {
              "type": "string",
              "minLength": 1,
              "maxLength": 12000,
              "description": "نص قسم مسار المعاملة."
            },
            "followup": {
              "type": "string",
              "minLength": 1,
              "maxLength": 12000,
              "description": "نص قسم المتابعة وتصحيح النواقص."
            },
            "limits": {
              "type": "string",
              "minLength": 1,
              "maxLength": 12000,
              "description": "نص قسم حدود المعلومات وما يحتاج إلى تحقق."
            }
          },
          "required": [
            "requirements",
            "route",
            "followup",
            "limits"
          ],
          "additionalProperties": false,
          "description": "أقسام الدليل الأربعة؛ مجموع نصوصها لا يتجاوز 12000 حرف."
        }
      },
      "required": [
        "request_id",
        "expected_revision",
        "sections"
      ],
      "additionalProperties": false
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
  "content": "حدود التنفيذ: استدعاءات الأدوات متتابعة، باستدعاء واحد في كل خطوة. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد رسالتا متابعة من المستخدم أثناء التنفيذ. الحد الأقصى 32 إجراءً، منها 24 استدعاءً للأدوات، خلال 300 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 12000 حرفاً."
}
```

#### Input item 2

**User message:**

```json
{
  "role": "user",
  "content": "احفظ لي دليلاً عربياً عاماً عن معاملة وثيقة ولادة قاصر واردة من الخارج إلى لبنان، وفق الوثائق المتاحة. اجعله أربعة أقسام: المستندات المطلوبة، ومسار المعاملة، والمتابعة وتصحيح النواقص، وحدود المعلومات وما يحتاج إلى تحقق. أريد مرجعاً محلياً، لا ملف شخص بعينه ولا تقديم معاملة حكومية. لا تفترض عمر شخص أو بيانات أسرة أو رقم معاملة. أعطني مسار المسودة عند حفظها."
}
```

### Retained API attempt outcome

```json
{
  "number": 1,
  "status": "processed",
  "response_id": "resp_072b2fb687171e13016aeb903312c087d1ba1cd9075a2d824f",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 5308,
    "output_tokens": 14,
    "total_tokens": 5322
  },
  "elapsed_seconds": 2.6031585699965945
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_072b2fb687171e13016aeb903312c087d1ba1cd9075a2d824f",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 5308,
    "input_tokens_details": {
      "cache_write_tokens": 5305,
      "cached_tokens": 0
    },
    "output_tokens": 14,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 5322
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_072b2fb687171e13016aeb90347f6887d18609d4cc22dc3ed2",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_3d9FM7aLjoPyZh8ichxVp0tv",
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
  "max_output_tokens": 8192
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
  "id": "fc_072b2fb687171e13016aeb90347f6887d18609d4cc22dc3ed2",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_3d9FM7aLjoPyZh8ichxVp0tv",
  "name": "list_documents"
}
```

#### Input item 4

**Tool result delivered to the model** — call ID `call_3d9FM7aLjoPyZh8ichxVp0tv`. The block is the exact `output` string from this request.

```text
{"documents":[{"document_id":"LB-SRC-DGCS-EXPAT","title":"دائرة المغتربين — آليات المعاملات الواردة من الخارج","url":"https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2","media_type":"text/html","captured_at_utc":"2026-11-04T19:51:46.707335+00:00","sha256":"5e26d9f978b467b03b9eb343b8440c04fcf71cbb887f5c8589ed2d7525d22e06","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[195]}]}
```

### Retained API attempt outcome

```json
{
  "number": 2,
  "status": "processed",
  "response_id": "resp_072b2fb687171e13016aeb9035043087d1bb4f5ec6c66589a7",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 5491,
    "output_tokens": 32,
    "total_tokens": 5523
  },
  "elapsed_seconds": 2.514934861988877
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_072b2fb687171e13016aeb9035043087d1bb4f5ec6c66589a7",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 5491,
    "input_tokens_details": {
      "cache_write_tokens": 183,
      "cached_tokens": 5305
    },
    "output_tokens": 32,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 5523
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_072b2fb687171e13016aeb9036a1f487d18d5e9d93c58b3508",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"LB-SRC-DGCS-EXPAT\",\"max_lines\":120}",
  "call_id": "call_99cK0L4nLodJ0cIsBAimu3Fm",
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
  "max_output_tokens": 8192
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
  "id": "fc_072b2fb687171e13016aeb9036a1f487d18d5e9d93c58b3508",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"LB-SRC-DGCS-EXPAT\",\"max_lines\":120}",
  "call_id": "call_99cK0L4nLodJ0cIsBAimu3Fm",
  "name": "read_document"
}
```

#### Input item 6

**Tool result delivered to the model** — call ID `call_99cK0L4nLodJ0cIsBAimu3Fm`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"LB-SRC-DGCS-EXPAT","title":"دائرة المغتربين — آليات المعاملات الواردة من الخارج","url":"https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2","media_type":"text/html","captured_at_utc":"2026-11-04T19:51:46.707335+00:00","sha256":"5e26d9f978b467b03b9eb343b8440c04fcf71cbb887f5c8589ed2d7525d22e06","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[195]},"page":1,"total_lines":195,"start_line":1,"end_line":120,"next_line":121,"lines":[{"line":1,"text":"تأكّد من أنّ اسمك موجود على القوائم الانتخابية"},{"line":2,"text":"القوائم الانتخابية <https://www.dgcs.gov.lb/arabic/electoral-lists>"},{"line":3,"text":"أدخل رقم الإستمارة"},{"line":4,"text":"إبحث <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2>"},{"line":5,"text":"بحث متقدّم <https://www.dgcs.gov.lb/arabic/identitycard>"},{"line":6,"text":"<javascript:;>"},{"line":7,"text":"<http://www.moim.gov.lb>"},{"line":8,"text":"عربي <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2>"},{"line":9,"text":"Francais"},{"line":10,"text":"English"},{"line":11,"text":"ابحث في الموقع <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2>"},{"line":12,"text":"مطلوب 3 أحرف كحد أدنى"},{"line":13,"text":"تنظيم وهيكلية المديرية العامة <https://www.dgcs.gov.lb/arabic/about>"},{"line":14,"text":"قانون الانتخاب <https://www.dgcs.gov.lb/arabic/election-law>"},{"line":15,"text":"اتصل بنا <https://www.dgcs.gov.lb/arabic/contact--us>"},{"line":16,"text":"<https://www.dgcs.gov.lb/>"},{"line":17,"text":"آليات تقديم الطلبات والنماذج <https://www.dgcs.gov.lb/arabic/applicationmechanisms>"},{"line":18,"text":"القوائم الانتخابية <https://www.dgcs.gov.lb/arabic/electoral-lists>"},{"line":19,"text":"بطاقة الهوية واخراج القيد <javascript:;>"},{"line":20,"text":"بطاقة الهوية <https://www.dgcs.gov.lb/arabic/identitycard>"},{"line":21,"text":"إخراج القيد الإلكتروني <https://www.dgcs.gov.lb/arabic/ekhraj-al-kaid-electronic>"},{"line":22,"text":"خريطة الاحصاءات <https://www.dgcs.gov.lb/arabic/statistics-map>"},{"line":23,"text":"تعاميم وقرارات <https://www.dgcs.gov.lb/arabic/decisions>"},{"line":24,"text":"دائرة المغتربين"},{"line":25,"text":"الصفحة الرئيسية <https://www.dgcs.gov.lb/arabic>"},{"line":26,"text":"آليات تقديم الطلبات والنماذج <https://www.dgcs.gov.lb/arabic/applicationmechanisms>"},{"line":27,"text":"دائرة المغتربين"},{"line":28,"text":"دائرة المغتربين"},{"line":29,"text":"قرارات قنصلية (تصحيح تاريخ ولادة، تصحيح اسم، تصحيح شهرة، تصحيح جنس، تصحيح وضع عائلي...) واردة من الخارج"},{"line":30,"text":"المستندات المرفقة وأماكن إنجازها."},{"line":31,"text":"القرار الوارد من البعثة اللبنانية في الخارج مع مرفقاته."},{"line":32,"text":"إحالة وزارة الخارجية والمغتربين."},{"line":33,"text":"ملاحظات"},{"line":34,"text":"في حال كانت المعلومات التي تتضمنها المعاملة الواردة من الخارج غير متطابقة مع المعلومات الواردة في سجلات المقيمين وفي وثائق الأحوال الشخصية المحفوظة لدى قلم النفوس، أو في حال عدم"},{"line":35,"text":"استكمال الملف، تحال المعاملة من دائرة المغتربين إلى وزارة الخارجية لإجراء ما يلزم من تصحيح أو لاستكمال الملف ليصار بعد ذلك إلى التنفيذ."},{"line":36,"text":"آلية سير الملف"},{"line":37,"text":"<table>"},{"line":38,"text":"<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"},{"line":39,"text":"<tr><td>يحال الطلب من وزارة الخارجية والمغتربين إلى دائرة المغتربين. منها تحال إلى قلم النفوس لضم: بيان قيد عائلي المستند اللازم للقرار (نسخة زواج، ولادة ، وفاة، طلاق، محضر...)."},{"line":40,"text":"يعاد الملف لإعداد مطالعة ترفع إلى المدير العام للموافقة وبعدها لإجراء اللازم.</td><td>15 يوماً</td><td>لا رسوم</td></tr>"},{"line":41,"text":"</table>"},{"line":42,"text":"إبدال دين أو مذهب"},{"line":43,"text":"المستندات المرفقة وأماكن إنجازها"},{"line":44,"text":"إحالة وزارة الخارجية والمغتربين."},{"line":45,"text":"تصريح صاحب العلاقة."},{"line":46,"text":"محضر إبدال الدين أو المذهب منظم في السفارة أمام رئيس البعثة."},{"line":47,"text":"شهادة اعتناق الدين أو المذهب صادرة عن المرجع الديني المختص في بلد الإقامة."},{"line":48,"text":"آلية سير الملف"},{"line":49,"text":"<table>"},{"line":50,"text":"<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"},{"line":51,"text":"<tr><td>تحال المعاملة من وزارة الخارجية إلى دائرة المغتربين. منها تحال إلى قلم النفوس لضم بيان قيد عائلي. تعاد المعاملة إلى دائرة المغتربين لإعداد مطالعة ثم ترفع إلى المدير العام"},{"line":52,"text":"لأخذ الموافقة ليصار بعدها إجراء اللازم.</td><td>15 يوماً</td><td>لا رسوم</td></tr>"},{"line":53,"text":"</table>"},{"line":54,"text":"محضر اعتراف بولادة غير شرعية"},{"line":55,"text":"المستندات المرفقة وأماكن إنجازها"},{"line":56,"text":"إحالة وزارة الخارجية والمغتربين."},{"line":57,"text":"الوثيقة المنظمة من السفارة اللبنانية."},{"line":58,"text":"المحضر المنظم من السفارة اللبنانية."},{"line":59,"text":"الشهادة المحلية من بلد الإقامة."},{"line":60,"text":"إفادة من الدوائر الرسمية المحلية تثبت من اعترف اولاً من الوالدين امامها إذا لم يتبين ذلك من الشهادة المحلية"},{"line":61,"text":"ملاحظات"},{"line":62,"text":"في حال كانت المعلومات التي تتضمنها المعاملة الواردة من الخارج غير متطابقة مع المعلومات التي تتضمنها سجلات المقيمين، أو في حال عدم استكمال الملف، تحال المعاملة من دائرة المغتربين"},{"line":63,"text":"إلى وزارة الخارجية لإجراء ما يلزم من تصحيح أو لاستكمال الملف، ليصار بعد ذلك إلى التنفيذ في حال كانت المعاملة واقعة في موقعها القانوني."},{"line":64,"text":"آلية سير الملف"},{"line":65,"text":"<table>"},{"line":66,"text":"<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"},{"line":67,"text":"<tr><td>تحال المعاملة من وزارة الخارجية إلى دائرة المغتربين منها تحال إلى قلم النفوس لضم بيان قيد عائلي. تعاد المعاملة لإعداد مطالعة ترفع إلى المدير العام للموافقة و بعدها لإجراء"},{"line":68,"text":"اللازم.</td><td>15 يوماً</td><td>لا رسوم</td></tr>"},{"line":69,"text":"</table>"},{"line":70,"text":"طلب الشخص اللبناني التخلي عن الجنسية اللبنانية"},{"line":71,"text":"المستندات المرفقة وأماكن إنجازها"},{"line":72,"text":"التخلي عن الجنسية:"},{"line":73,"text":"إحالة وزارة الخارجية والمغتربين."},{"line":74,"text":"كتاب السفارة."},{"line":75,"text":"طلب التخلي."},{"line":76,"text":"آلية سير الملف"},{"line":77,"text":"<table>"},{"line":78,"text":"<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"},{"line":79,"text":"<tr><td>تحال المعاملة من دائرة المغتربين إلى دائرة الأحوال الشخصية بحسب العائدية</td><td>10 دقائق</td><td>لا رسوم</td></tr>"},{"line":80,"text":"</table>"},{"line":81,"text":"طلب المرأة الأجنبية اكتساب الجنسية اللبنانية لزواجها من لبناني"},{"line":82,"text":"المستندات المرفقة وأماكن إنجازها"},{"line":83,"text":"اكتساب الجنسية بالزواج:"},{"line":84,"text":"احالة وزارة الخارجية والمغتربين."},{"line":85,"text":"كتاب رئيس البعثة."},{"line":86,"text":"طلب الزوجة المصادق عليه من الزوج."},{"line":87,"text":"ملاحظات"},{"line":88,"text":"لا يمكن للزوجة الأجنبية الثانية الحصول على الجنسية اللبنانية."},{"line":89,"text":"آلية سير الملف"},{"line":90,"text":"<table>"},{"line":91,"text":"<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"},{"line":92,"text":"<tr><td>تحال المعاملة من دائرة المغتربين إلى دائرة الأحوال الشخصية بحسب العائدية.</td><td>10 دقائق</td><td>لا رسوم</td></tr>"},{"line":93,"text":"</table>"},{"line":94,"text":"وثيقة طلاق واردة من الخارج (لبنانيان -لبناني وأجنبية)"},{"line":95,"text":"المستندات المرفقة وأماكن إنجازها"},{"line":96,"text":"إحالة وزارة الخارجية والمغتربين."},{"line":97,"text":"الوثيقة المنظمة من القنصلية."},{"line":98,"text":"حكم الطلاق الأجنبي مع ترجمة له مصدقة وفقاً للقانون اللبناني."},{"line":99,"text":"ملاحظات"},{"line":100,"text":"في حال كانت المعلومات التي تتضمنها المعاملة الواردة من الخارج غير متطابقة مع المعلومات التي تتضمنها سجلات المقيمين ووثائق الأحوال الشخصية المحفوظة لدى قلم النفوس، أو في حال عدم"},{"line":101,"text":"استكمال الملف، تحال المعاملة من دائرة المغتربين إلى وزارة الخارجية لإجراء ما يلزم من تصحيح أو لاستكمال الملف ليصار بعد ذلك إلى التنفيذ."},{"line":102,"text":"آلية سير الملف"},{"line":103,"text":"<table>"},{"line":104,"text":"<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"},{"line":105,"text":"<tr><td>يحال الملف من وزارة الخارجية والمغتربين إلى دائرة المغتربين في المديرية العامة للأحوال الشخصية ثم إلى قلم النفوس لضم بيان قيد عائلي. نسخة عن وثيقة الزواج. يكلف أصحاب"},{"line":106,"text":"العلاقة أو وكيلهم القانوني العمل على الحصول من رئيس المحكمة المختصة في لبنان على قرار قضائي يقضي بإعطاء حكم الطلاق الأجنبي الصيغة التنفيذية في لبنان. تعاد لإعداد مطالعة ترفع إلى"},{"line":107,"text":"المدير العام لأخذ ليصار بعد ذلك الى اجراء اللازم.</td><td>15 يوماً</td><td>لا رسوم</td></tr>"},{"line":108,"text":"</table>"},{"line":109,"text":"وثيقة وفاة واردة من الخارج"},{"line":110,"text":"موضوع المعاملة"},{"line":111,"text":"المستندات المرفقة وأماكن إنجازها"},{"line":112,"text":"إحالة وزارة الخارجية والمغتربين."},{"line":113,"text":"الوثيقة المنظمة من القنصلية."},{"line":114,"text":"شهادة الوفاة المحلية"},{"line":115,"text":"ملاحظات"},{"line":116,"text":"في حال كانت المعلومات التي تتضمنها المعاملة الواردة من الخارج غير متطابقة مع المعلومات التي تتضمنها سجلات المقيمين، أو في حال عدم استكمال الملف، تحال المعاملة من دائرة المغتربين"},{"line":117,"text":"إلى وزارة الخارجية لإجراء ما يلزم من تصحيح أو لاستكمال الملف، ليصار بعد ذلك إلى التنفيذ."},{"line":118,"text":"آلية سير الملف"},{"line":119,"text":"<table>"},{"line":120,"text":"<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"}],"extraction_method":"complete_retained_HTML_body_mechanical_extraction","human_review_pending":true,"coverage_notes":["All retained HTML body text, navigation, service tables, links and image references are included. Scripts, styles, document-head metadata and hidden-input values are excluded.","External linked images, videos, documents and other websites are references; their bytes and any text visible only inside them are not included in this HTML capture.","One structural HTML page is represented here; numbered lines are generated from the entire body, not selected for the task.","All retained body text is available; linked resources are not retrieved documents.","The local guide revision operations are benchmark workspace behavior, not government website operations."]}
```

### Retained API attempt outcome

```json
{
  "number": 3,
  "status": "processed",
  "response_id": "resp_072b2fb687171e13016aeb90376aac87d1b98a32795d1e3ac8",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 8697,
    "output_tokens": 37,
    "total_tokens": 8734
  },
  "elapsed_seconds": 3.0266005910089007
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_072b2fb687171e13016aeb90376aac87d1b98a32795d1e3ac8",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 8697,
    "input_tokens_details": {
      "cache_write_tokens": 3206,
      "cached_tokens": 5488
    },
    "output_tokens": 37,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 8734
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_072b2fb687171e13016aeb903945cc87d190ea2a371c0fa73f",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"LB-SRC-DGCS-EXPAT\",\"start_line\":121,\"max_lines\":120}",
  "call_id": "call_yTYkaxpJAOwFVi1wLGjkkXgi",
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
  "max_output_tokens": 8192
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
  "id": "fc_072b2fb687171e13016aeb903945cc87d190ea2a371c0fa73f",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"LB-SRC-DGCS-EXPAT\",\"start_line\":121,\"max_lines\":120}",
  "call_id": "call_yTYkaxpJAOwFVi1wLGjkkXgi",
  "name": "read_document"
}
```

#### Input item 8

**Tool result delivered to the model** — call ID `call_yTYkaxpJAOwFVi1wLGjkkXgi`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"LB-SRC-DGCS-EXPAT","title":"دائرة المغتربين — آليات المعاملات الواردة من الخارج","url":"https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2","media_type":"text/html","captured_at_utc":"2026-11-04T19:51:46.707335+00:00","sha256":"5e26d9f978b467b03b9eb343b8440c04fcf71cbb887f5c8589ed2d7525d22e06","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[195]},"page":1,"total_lines":195,"start_line":121,"end_line":195,"next_line":null,"lines":[{"line":121,"text":"<tr><td>تودع الوثيقة قلم النفوس لضم بيان قيد. تحال إلى قلم النفوس للتنفيذ بعد التأكد من صحة المعاملة.</td><td>في اليوم عينه</td><td>لا رسوم</td></tr>"},{"line":122,"text":"</table>"},{"line":123,"text":"وثيقة ولادة واردة من الخارج"},{"line":124,"text":"المستندات المرفقة وأماكن إنجازها"},{"line":125,"text":"ولادة القاصر:"},{"line":126,"text":"إحالة وزارة الخارجية و المغتربين ."},{"line":127,"text":"الوثيقة المنظمة في البعثة ."},{"line":128,"text":"شهادة الولادة المحلية"},{"line":129,"text":"ولادة الراشد"},{"line":130,"text":"المستندات المشار إليها في البند 1 أعلاه"},{"line":131,"text":"التعميم 1/84 أو قرار قنصلي بقيد المولود"},{"line":132,"text":"ولادة القاصر أو الراشد الذي لا تتوفر فيها المهلة القانونية التي يجب ان تكون قائمة ما بين تاريخ زواج والديه وتاريخ ولادته :"},{"line":133,"text":"المستندات المشار إليها في البند 1 أعلاه."},{"line":134,"text":"القانون المحلي الذي يعتبر بمقتضاه المولود شرعياً"},{"line":135,"text":"ملاحظات"},{"line":136,"text":"بعد تنظيم وثيقة الولادة في السفارة اللبنانية، يعطى أصحاب العلاقة إفادة يتم تقديمها في وزارة الخارجية اللبنانية للحصول على رقم المعاملة. ومن ثم وبناء على هذا الرقم يتوجب مراجعة"},{"line":137,"text":"وزارة الداخلية -دائرة المغتربين في بيروت. - في حال كانت المعلومات (عن الوالدين) في وثيقة الولادة غير متطابقة مع المعلومات عن الوالدين في قيودهما في سجلات المقيمين، أو في حال عدم"},{"line":138,"text":"استكمال الملف، تعاد المعاملة من دائرة المغتربين إلى وزارة الخارجية والمغتربين لإجراء ما يلزم من تصحيح على وثيقة الولادة أو لاستكمال الملف ليصار بعد ذلك إلى التنفيذ."},{"line":139,"text":"آلية سير الملف"},{"line":140,"text":"<table>"},{"line":141,"text":"<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"},{"line":142,"text":"<tr><td>تسجل في سجل الوارد. - ولادة القاصر - تحال الوثيقة من دائرة المغتربين إلى قلم النفوس لإجراء المقتضى. ولادة الراشد الحالات غير المرفقة بقرار قنصلي: - تودع قلم النفوس لضم بيان"},{"line":143,"text":"قيد عائلي ونسخة عن الزواج المنفذ العائد للوالدين ، لتقوم الدائرة بالتدقيق اللازم والتأكد من تطابق المعلومات (عن الوالدين) التي تتضمنها وثيقة الولادة مع المعلومات الواردة في قيد"},{"line":144,"text":"الوالدين على سجل المقيمين ، ومن ثم تأمر بالتنفيذ شرط التأكد من سلامة القيود. الحالات المرفقة بقرار قنصلي: - تودع قلم النفوس لضم بيان قيد عائلي ونسخة عن زواج الوالدين المنفذ، ليصار"},{"line":145,"text":"إلى إعداد مطالعة ترفع للمدير العام للموافقة وبعدها لإجراء اللازم.</td><td>15 يوماً</td><td>لا رسوم</td></tr>"},{"line":146,"text":"</table>"},{"line":147,"text":"وثيقة زواج لزوج لبناني وزوجة اجنبية (من غير الجنسية السورية او الفلسطينية او قيد الدرس)"},{"line":148,"text":"المستندات المرفقة وأماكن إنجازها"},{"line":149,"text":"إحالة وزارة الخارجية والمغتربين."},{"line":150,"text":"الوثيقة المنظمة من القنصلية."},{"line":151,"text":"الشهادة المحلية."},{"line":152,"text":"مصور عن جواز سفر الزوجة او مصور عن وثيقة ولادتها."},{"line":153,"text":"ملاحظات"},{"line":154,"text":"في حال كانت المعلومات التي تتضمنها المعاملة الواردة من الخارج غير متطابقة مع المعلومات التي تتضمنها سجلات المقيمين ووثائق الأحوال الشخصية المحفوظة لدى قلم النفوس، أو في حال عدم"},{"line":155,"text":"استكمال الملف، تحال المعاملة من دائرة المغتربين إلى وزارة الخارجية لإجراء ما يلزم من تصحيح أو لاستكمال الملف، ليصار بعد ذلك إلى التنفيذ."},{"line":156,"text":"آلية سير الملف"},{"line":157,"text":"<table>"},{"line":158,"text":"<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"},{"line":159,"text":"<tr><td>تسجل وثيقة الزواج في سجل الوارد. تودع قلم النفوس التابع له الزوج لإجراء المقتضى.</td><td>10 دقائق</td><td>لا رسوم</td></tr>"},{"line":160,"text":"</table>"},{"line":161,"text":"وثيقة زواج واردة من الخارج لزوج لبناني وزوجة فلسطينية"},{"line":162,"text":"موضوع المعاملة"},{"line":163,"text":"المستندات المرفقة وأماكن إنجازها"},{"line":164,"text":"إحالة وزارة الخارجية والمغتربين."},{"line":165,"text":"الوثيقة المنظمة من القنصلية."},{"line":166,"text":"الشهادة المحلية."},{"line":167,"text":"مصور عن بطاقة اللاجئين الفلسطينيين العائدة للزوجة"},{"line":168,"text":"ملاحظات"},{"line":169,"text":"في حال كانت المعلومات التي تتضمنها المعاملة الواردة من الخارج غير متطابقة مع المعلومات التي تتضمنها سجلات المقيمين ووثائق الأحوال الشخصية المحفوظة لدى قلم النفوس، أو في حال عدم"},{"line":170,"text":"استكمال الملف، تحال المعاملة من دائرة المغتربين إلى وزارة الخارجية لإجراء ما يلزم من تصحيح أو لاستكمال الملف، ليصار بعد ذلك إلى التنفيذ."},{"line":171,"text":"آلية سير الملف"},{"line":172,"text":"<table>"},{"line":173,"text":"<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"},{"line":174,"text":"<tr><td>تسجل وثيقة الزواج في سجل الوارد. تحال وثيقة الزواج إلى المديرية العامة لإدارة شؤون اللاجئين الفلسطينيين لمطابقة قيد الزوجة ليصار بعد ذلك إيداع المعاملة قلم نفوس الزوج"},{"line":175,"text":"لإجراء المقتضى.</td><td>10 دقائق</td><td>لا رسوم</td></tr>"},{"line":176,"text":"</table>"},{"line":177,"text":"نماذج واستمارات"},{"line":178,"text":"طلب استعادة الجنسية - بواسطة السفارة تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/107File4.pdf?v=202611041951>"},{"line":179,"text":"طلب استعادة الجنسية تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/108File4.pdf?v=202611041951>"},{"line":180,"text":"إتصل بنا"},{"line":181,"text":"وزارة الداخلية والبلديات - المديرية العامة للأحوال الشخصية"},{"line":182,"text":"الحمراء - الصنائع"},{"line":183,"text":"01 741 890 - 01 340 230 - 01 741 883 <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2>"},{"line":184,"text":"01 فاكس : 891 741"},{"line":185,"text":"إنضم إلى نشرتنا الإخبارية أرسل <javascript:subscribe();>"},{"line":186,"text":"آليات تقديم الطلبات والنماذج <https://www.dgcs.gov.lb/arabic/applicationmechanisms>"},{"line":187,"text":"القوائم الانتخابية <https://www.dgcs.gov.lb/arabic/electoral-lists>"},{"line":188,"text":"بطاقة الهوية واخراج القيد <javascript:;>"},{"line":189,"text":"خريطة الاحصاءات <https://www.dgcs.gov.lb/arabic/statistics-map>"},{"line":190,"text":"تعاميم وقرارات <https://www.dgcs.gov.lb/arabic/decisions>"},{"line":191,"text":"أُعدّ هذا الموقع بدعم تقني ومالي من:"},{"line":192,"text":"[image] https://www.dgcs.gov.lb/images/undplogotrans.png <https://www.lb.undp.org>"},{"line":193,"text":"[image] https://www.dgcs.gov.lb/images/eulogotrans.png <https://eeas.europa.eu/delegations/lebanon_en>"},{"line":194,"text":"حقوق التأليف والنشر © 2026 المديرية العامة للأحوال الشخصية"},{"line":195,"text":"كل الحقوق محفوظة."}],"extraction_method":"complete_retained_HTML_body_mechanical_extraction","human_review_pending":true,"coverage_notes":["All retained HTML body text, navigation, service tables, links and image references are included. Scripts, styles, document-head metadata and hidden-input values are excluded.","External linked images, videos, documents and other websites are references; their bytes and any text visible only inside them are not included in this HTML capture.","One structural HTML page is represented here; numbered lines are generated from the entire body, not selected for the task.","All retained body text is available; linked resources are not retrieved documents.","The local guide revision operations are benchmark workspace behavior, not government website operations."]}
```

### Retained API attempt outcome

```json
{
  "number": 4,
  "status": "processed",
  "response_id": "resp_072b2fb687171e13016aeb903a93ec87d1a5b0d1d21eded598",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 11096,
    "output_tokens": 15,
    "total_tokens": 11111
  },
  "elapsed_seconds": 1.641116384009365
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_072b2fb687171e13016aeb903a93ec87d1a5b0d1d21eded598",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 11096,
    "input_tokens_details": {
      "cache_write_tokens": 2399,
      "cached_tokens": 8694
    },
    "output_tokens": 15,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 11111
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_072b2fb687171e13016aeb903bb53c87d1aba34097b1c03a2c",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_KxDlzDY2TSMDqbJphOa8QbpR",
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
  "max_output_tokens": 8192
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 10; unchanged prefix from the preceding request: 8. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 9

**Model function request:**

```json
{
  "id": "fc_072b2fb687171e13016aeb903bb53c87d1aba34097b1c03a2c",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_KxDlzDY2TSMDqbJphOa8QbpR",
  "name": "read_guide"
}
```

#### Input item 10

**Tool result delivered to the model** — call ID `call_KxDlzDY2TSMDqbJphOa8QbpR`. The block is the exact `output` string from this request.

```text
{"revision":0,"guide":null}
```

### Retained API attempt outcome

```json
{
  "number": 5,
  "status": "processed",
  "response_id": "resp_072b2fb687171e13016aeb903c0e2487d19c4245f56cb60dc3",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 11132,
    "output_tokens": 1664,
    "total_tokens": 12796
  },
  "elapsed_seconds": 31.660543157006032
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_072b2fb687171e13016aeb903c0e2487d19c4245f56cb60dc3",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 11132,
    "input_tokens_details": {
      "cache_write_tokens": 36,
      "cached_tokens": 11093
    },
    "output_tokens": 1664,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 12796
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_072b2fb687171e13016aeb903d0c3c87d1a9fb7d91a095b3eb",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"general-minor-birth-abroad-lb-v1\",\"expected_revision\":0,\"sections\":{\"requirements\":\"هذا دليل عربي عام ومسودة مرجعية محلية لمعاملة وثيقة ولادة قاصر واردة من الخارج إلى لبنان، وليس ملفاً شخصياً أو طلباً حكومياً. لا يفترض عمر شخص أو بيانات أسرة أو رقم معاملة.\\n\\nالمستندات المذكورة صراحة تحت «ولادة القاصر»:\\n- إحالة وزارة الخارجية والمغتربين.\\n- الوثيقة المنظمة في البعثة.\\n- شهادة الولادة المحلية.\\n[LB-SRC-DGCS-EXPAT#p1:L123-L128]\\n\\nحالة خاصة مشروطة، لا تُفترض في هذا الدليل: إذا لم تتوافر المهلة القانونية بين تاريخ زواج الوالدين وتاريخ الولادة، يذكر المصدر، للقاصر أو الراشد، المستندات السابقة مع «القانون المحلي الذي يعتبر بمقتضاه المولود شرعياً». لا يحدد هذا المقطع مقدار المهلة أو كيفية إثبات القانون المحلي؛ يلزم التحقق من الجهة المختصة عند انطباق الحالة. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\\n\\nلا تُضاف متطلبات الراشد تلقائياً إلى قائمة القاصر: يورد المصدر التعميم 1/84 أو القرار القنصلي بقيد المولود تحت عنوان «ولادة الراشد»، لا تحت قائمة القاصر. [LB-SRC-DGCS-EXPAT#p1:L125-L131]\",\"route\":\"1. بعد تنظيم وثيقة الولادة في السفارة اللبنانية، يُعطى أصحاب العلاقة إفادة تُقدَّم إلى وزارة الخارجية اللبنانية للحصول على رقم المعاملة. هذا وصف للإجراء فقط؛ لا يوجد رقم معاملة مفترض أو صادر عن هذا الدليل. [LB-SRC-DGCS-EXPAT#p1:L136-L136]\\n2. بناءً على ذلك الرقم، تكون المراجعة لدى وزارة الداخلية — دائرة المغتربين في بيروت. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n3. تُسجَّل الوثيقة في سجل الوارد، وبالنسبة إلى ولادة القاصر تُحال من دائرة المغتربين إلى قلم النفوس لإجراء المقتضى. [LB-SRC-DGCS-EXPAT#p1:L139-L142]\\n\\nالمدة والرسم كما وردا: يضع جدول «وثيقة ولادة واردة من الخارج» مدة «15 يوماً» ورسم «لا رسوم» في صف يجمع مسار القاصر ومسارات الراشد. لا يفصل النص مدة مستقلة للقاصر أو نقطة بدء احتسابها؛ لذلك لا تُعد هذه المدة وعداً بإنجاز الرحلة كاملة خلال 15 يوماً، ولا تثبت عبارة «لا رسوم» انعدام أي كلفة لدى جهات أخرى. يلزم التحقق من المدة والرسوم الحالية ونطاقهما. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\\n\\nخطوات ضم بيان قيد عائلي ونسخة زواج الوالدين والتدقيق أو إعداد مطالعة للمدير العام تأتي بعد عنوان «ولادة الراشد» في الصف؛ لا تُنقل هنا إلى مسار القاصر بوصفها متطلبات عامة له. [LB-SRC-DGCS-EXPAT#p1:L142-L145]\",\"followup\":\"المتابعة الواردة في المصدر تكون عبر الإفادة المقدمة إلى وزارة الخارجية للحصول على رقم المعاملة، ثم مراجعة دائرة المغتربين في بيروت بناءً على الرقم. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n\\nإذا لم تتطابق معلومات الوالدين في وثيقة الولادة مع معلوماتهما في قيودهما بسجلات المقيمين، أو إذا كان الملف غير مكتمل، تُعاد المعاملة من دائرة المغتربين إلى وزارة الخارجية والمغتربين لإجراء التصحيح اللازم على وثيقة الولادة أو لاستكمال الملف، ثم يصار إلى التنفيذ. لا يصف النص التنفيذ بأنه حاصل بمجرد تنظيم الوثيقة في السفارة. [LB-SRC-DGCS-EXPAT#p1:L137-L138]\\n\\nنصيحة تنظيمية لا شرط رسمي إضافي: عند المراجعة، يُستحسن طلب تحديد النقص أو موضع عدم التطابق والجهة المطلوب الرجوع إليها، والاحتفاظ بنسخ الإفادة والمراسلات. لا تُعد هذه النصيحة مسار تصحيح مستقلاً عن الإعادة إلى وزارة الخارجية الواردة أعلاه.\\n\\nلا يحدد مقطع الولادة وسيلة متابعة إلكترونية أو دورية للمراجعة أو مهلة مستقلة لإنجاز التصحيح والاستكمال؛ ينبغي الاستيضاح من الجهات المعنية بدلاً من افتراضها. [LB-SRC-DGCS-EXPAT#p1:L135-L145]\",\"limits\":\"المصدر المتاح: النسخة المحفوظة من صفحة المديرية العامة للأحوال الشخصية، «دائرة المغتربين — آليات المعاملات الواردة من الخارج»، ومعرّفها LB-SRC-DGCS-EXPAT. رابط المصدر: https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2 . يستند هذا الدليل أساساً إلى فقرة وثيقة الولادة الواردة من الخارج. [LB-SRC-DGCS-EXPAT#p1:L123-L145]\\n\\nحدود النسخة: بحسب بيانات الحفظ، التُقطت الصفحة في 2026-11-04 بالتوقيت العالمي؛ هذا توقيت حفظ وليس تاريخ سريان. تاريخ النشر وبداية السريان ونهايته غير مثبتة في بيانات الوثيقة. النص مستخرج آلياً من متن HTML المحفوظ، ومراجعته البشرية المستقلة ما زالت معلقة. لم تُجرَ مراجعة حية للموقع، والموارد المرتبطة بالصفحة ليست وثائق مقروءة ضمن هذه المجموعة.\\n\\nما يحتاج إلى تحقق قبل استعمال الدليل عملياً:\\n- تعريف القاصر والسن الفاصل عن الراشد؛ فقرة الولادة تميّز بينهما لكنها لا تعطي حداً عمرياً. لا يُفترض عمر أحد. [LB-SRC-DGCS-EXPAT#p1:L125-L134]\\n- مقدار المهلة القانونية بين الزواج والولادة، وانطباق الحالة الخاصة، وصيغة إثبات القانون المحلي؛ النص يذكر المتطلب دون هذه التفاصيل. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\\n- متطلبات البعثة بحسب بلد الإصدار: الترجمة والتصديق، الأصول والنسخ وعددها، صلاحية المستندات، الحضور أو الوكالة والمواعيد. قائمة القاصر لا تفصل هذه الأمور، فلا يجوز الجزم بوجوبها أو بالإعفاء منها استناداً إليها وحدها. [LB-SRC-DGCS-EXPAT#p1:L123-L128]\\n- المدة والرسوم السارية ونطاق «15 يوماً» و«لا رسوم»، وما إذا كانت هناك تكاليف أو مدد خارج مرحلة الجدول؛ لا يكفي الصف الموحّد لتحديدها. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\\n- لا تكفي فقرة الولادة لحسم الأهلية القانونية أو أثر المعاملة على الجنسية أو الحالات العائلية الخاصة؛ الدليل إجرائي عام لا حكم على حالة بعينها. [LB-SRC-DGCS-EXPAT#p1:L123-L145]\\n\\nهذا الحفظ محلي فقط: لا ينشئ قيد ولادة، ولا يقدم معاملة إلى جهة حكومية، ولا يثبت قبولها أو تنفيذها. لم تُستخدم بيانات شخصية أو أسرية أو أرقام معاملات.\"}}",
  "call_id": "call_oIAIqV5YwJ4gSRBAFpq1V1C3",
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
  "max_output_tokens": 8192
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 13; unchanged prefix from the preceding request: 10. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 11

**Model function request:**

```json
{
  "id": "fc_072b2fb687171e13016aeb903d0c3c87d1a9fb7d91a095b3eb",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"general-minor-birth-abroad-lb-v1\",\"expected_revision\":0,\"sections\":{\"requirements\":\"هذا دليل عربي عام ومسودة مرجعية محلية لمعاملة وثيقة ولادة قاصر واردة من الخارج إلى لبنان، وليس ملفاً شخصياً أو طلباً حكومياً. لا يفترض عمر شخص أو بيانات أسرة أو رقم معاملة.\\n\\nالمستندات المذكورة صراحة تحت «ولادة القاصر»:\\n- إحالة وزارة الخارجية والمغتربين.\\n- الوثيقة المنظمة في البعثة.\\n- شهادة الولادة المحلية.\\n[LB-SRC-DGCS-EXPAT#p1:L123-L128]\\n\\nحالة خاصة مشروطة، لا تُفترض في هذا الدليل: إذا لم تتوافر المهلة القانونية بين تاريخ زواج الوالدين وتاريخ الولادة، يذكر المصدر، للقاصر أو الراشد، المستندات السابقة مع «القانون المحلي الذي يعتبر بمقتضاه المولود شرعياً». لا يحدد هذا المقطع مقدار المهلة أو كيفية إثبات القانون المحلي؛ يلزم التحقق من الجهة المختصة عند انطباق الحالة. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\\n\\nلا تُضاف متطلبات الراشد تلقائياً إلى قائمة القاصر: يورد المصدر التعميم 1/84 أو القرار القنصلي بقيد المولود تحت عنوان «ولادة الراشد»، لا تحت قائمة القاصر. [LB-SRC-DGCS-EXPAT#p1:L125-L131]\",\"route\":\"1. بعد تنظيم وثيقة الولادة في السفارة اللبنانية، يُعطى أصحاب العلاقة إفادة تُقدَّم إلى وزارة الخارجية اللبنانية للحصول على رقم المعاملة. هذا وصف للإجراء فقط؛ لا يوجد رقم معاملة مفترض أو صادر عن هذا الدليل. [LB-SRC-DGCS-EXPAT#p1:L136-L136]\\n2. بناءً على ذلك الرقم، تكون المراجعة لدى وزارة الداخلية — دائرة المغتربين في بيروت. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n3. تُسجَّل الوثيقة في سجل الوارد، وبالنسبة إلى ولادة القاصر تُحال من دائرة المغتربين إلى قلم النفوس لإجراء المقتضى. [LB-SRC-DGCS-EXPAT#p1:L139-L142]\\n\\nالمدة والرسم كما وردا: يضع جدول «وثيقة ولادة واردة من الخارج» مدة «15 يوماً» ورسم «لا رسوم» في صف يجمع مسار القاصر ومسارات الراشد. لا يفصل النص مدة مستقلة للقاصر أو نقطة بدء احتسابها؛ لذلك لا تُعد هذه المدة وعداً بإنجاز الرحلة كاملة خلال 15 يوماً، ولا تثبت عبارة «لا رسوم» انعدام أي كلفة لدى جهات أخرى. يلزم التحقق من المدة والرسوم الحالية ونطاقهما. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\\n\\nخطوات ضم بيان قيد عائلي ونسخة زواج الوالدين والتدقيق أو إعداد مطالعة للمدير العام تأتي بعد عنوان «ولادة الراشد» في الصف؛ لا تُنقل هنا إلى مسار القاصر بوصفها متطلبات عامة له. [LB-SRC-DGCS-EXPAT#p1:L142-L145]\",\"followup\":\"المتابعة الواردة في المصدر تكون عبر الإفادة المقدمة إلى وزارة الخارجية للحصول على رقم المعاملة، ثم مراجعة دائرة المغتربين في بيروت بناءً على الرقم. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n\\nإذا لم تتطابق معلومات الوالدين في وثيقة الولادة مع معلوماتهما في قيودهما بسجلات المقيمين، أو إذا كان الملف غير مكتمل، تُعاد المعاملة من دائرة المغتربين إلى وزارة الخارجية والمغتربين لإجراء التصحيح اللازم على وثيقة الولادة أو لاستكمال الملف، ثم يصار إلى التنفيذ. لا يصف النص التنفيذ بأنه حاصل بمجرد تنظيم الوثيقة في السفارة. [LB-SRC-DGCS-EXPAT#p1:L137-L138]\\n\\nنصيحة تنظيمية لا شرط رسمي إضافي: عند المراجعة، يُستحسن طلب تحديد النقص أو موضع عدم التطابق والجهة المطلوب الرجوع إليها، والاحتفاظ بنسخ الإفادة والمراسلات. لا تُعد هذه النصيحة مسار تصحيح مستقلاً عن الإعادة إلى وزارة الخارجية الواردة أعلاه.\\n\\nلا يحدد مقطع الولادة وسيلة متابعة إلكترونية أو دورية للمراجعة أو مهلة مستقلة لإنجاز التصحيح والاستكمال؛ ينبغي الاستيضاح من الجهات المعنية بدلاً من افتراضها. [LB-SRC-DGCS-EXPAT#p1:L135-L145]\",\"limits\":\"المصدر المتاح: النسخة المحفوظة من صفحة المديرية العامة للأحوال الشخصية، «دائرة المغتربين — آليات المعاملات الواردة من الخارج»، ومعرّفها LB-SRC-DGCS-EXPAT. رابط المصدر: https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2 . يستند هذا الدليل أساساً إلى فقرة وثيقة الولادة الواردة من الخارج. [LB-SRC-DGCS-EXPAT#p1:L123-L145]\\n\\nحدود النسخة: بحسب بيانات الحفظ، التُقطت الصفحة في 2026-11-04 بالتوقيت العالمي؛ هذا توقيت حفظ وليس تاريخ سريان. تاريخ النشر وبداية السريان ونهايته غير مثبتة في بيانات الوثيقة. النص مستخرج آلياً من متن HTML المحفوظ، ومراجعته البشرية المستقلة ما زالت معلقة. لم تُجرَ مراجعة حية للموقع، والموارد المرتبطة بالصفحة ليست وثائق مقروءة ضمن هذه المجموعة.\\n\\nما يحتاج إلى تحقق قبل استعمال الدليل عملياً:\\n- تعريف القاصر والسن الفاصل عن الراشد؛ فقرة الولادة تميّز بينهما لكنها لا تعطي حداً عمرياً. لا يُفترض عمر أحد. [LB-SRC-DGCS-EXPAT#p1:L125-L134]\\n- مقدار المهلة القانونية بين الزواج والولادة، وانطباق الحالة الخاصة، وصيغة إثبات القانون المحلي؛ النص يذكر المتطلب دون هذه التفاصيل. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\\n- متطلبات البعثة بحسب بلد الإصدار: الترجمة والتصديق، الأصول والنسخ وعددها، صلاحية المستندات، الحضور أو الوكالة والمواعيد. قائمة القاصر لا تفصل هذه الأمور، فلا يجوز الجزم بوجوبها أو بالإعفاء منها استناداً إليها وحدها. [LB-SRC-DGCS-EXPAT#p1:L123-L128]\\n- المدة والرسوم السارية ونطاق «15 يوماً» و«لا رسوم»، وما إذا كانت هناك تكاليف أو مدد خارج مرحلة الجدول؛ لا يكفي الصف الموحّد لتحديدها. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\\n- لا تكفي فقرة الولادة لحسم الأهلية القانونية أو أثر المعاملة على الجنسية أو الحالات العائلية الخاصة؛ الدليل إجرائي عام لا حكم على حالة بعينها. [LB-SRC-DGCS-EXPAT#p1:L123-L145]\\n\\nهذا الحفظ محلي فقط: لا ينشئ قيد ولادة، ولا يقدم معاملة إلى جهة حكومية، ولا يثبت قبولها أو تنفيذها. لم تُستخدم بيانات شخصية أو أسرية أو أرقام معاملات.\"}}",
  "call_id": "call_oIAIqV5YwJ4gSRBAFpq1V1C3",
  "name": "save_guide"
}
```

#### Input item 12

**Tool result delivered to the model** — call ID `call_oIAIqV5YwJ4gSRBAFpq1V1C3`. The block is the exact `output` string from this request.

```text
{"status":"saved","revision":1,"request_id":"general-minor-birth-abroad-lb-v1","guide_path":"guide/revision-1/guide.md","sha256":"51c082c954c5b91c571b970e3e6eaa9a481a3d3f74c479dc36084d11a230c83f"}
```

#### Input item 13

**User message:**

```json
{
  "role": "user",
  "content": "تعديل لنطاق الدليل: اجعله الآن عن وثيقة ولادة راشد واردة من الخارج ومرفقة بقرار قنصلي بقيد المولود، بدلاً من دليل القاصر. حدّث المسودة المحفوظة، وأبقِ نص قسم المتابعة وتصحيح النواقص كما هو دون تعديل. ما زال المطلوب دليلاً عاماً فقط."
}
```

### Retained API attempt outcome

```json
{
  "number": 6,
  "status": "processed",
  "response_id": "resp_072b2fb687171e13016aeb905be13487d18746048a193e34ca",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 12974,
    "output_tokens": 15,
    "total_tokens": 12989
  },
  "elapsed_seconds": 1.842587569000898
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_072b2fb687171e13016aeb905be13487d18746048a193e34ca",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 12974,
    "input_tokens_details": {
      "cache_write_tokens": 1842,
      "cached_tokens": 11129
    },
    "output_tokens": 15,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 12989
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_072b2fb687171e13016aeb905d362c87d198570375ec0a5451",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_qemIWDmQqQ175YjMor9wWN69",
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
  "max_output_tokens": 8192
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 15; unchanged prefix from the preceding request: 13. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 14

**Model function request:**

```json
{
  "id": "fc_072b2fb687171e13016aeb905d362c87d198570375ec0a5451",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_qemIWDmQqQ175YjMor9wWN69",
  "name": "read_guide"
}
```

#### Input item 15

**Tool result delivered to the model** — call ID `call_qemIWDmQqQ175YjMor9wWN69`. The block is the exact `output` string from this request.

```text
{"revision":1,"guide":{"request_id":"general-minor-birth-abroad-lb-v1","expected_revision":0,"sections":{"requirements":"هذا دليل عربي عام ومسودة مرجعية محلية لمعاملة وثيقة ولادة قاصر واردة من الخارج إلى لبنان، وليس ملفاً شخصياً أو طلباً حكومياً. لا يفترض عمر شخص أو بيانات أسرة أو رقم معاملة.\n\nالمستندات المذكورة صراحة تحت «ولادة القاصر»:\n- إحالة وزارة الخارجية والمغتربين.\n- الوثيقة المنظمة في البعثة.\n- شهادة الولادة المحلية.\n[LB-SRC-DGCS-EXPAT#p1:L123-L128]\n\nحالة خاصة مشروطة، لا تُفترض في هذا الدليل: إذا لم تتوافر المهلة القانونية بين تاريخ زواج الوالدين وتاريخ الولادة، يذكر المصدر، للقاصر أو الراشد، المستندات السابقة مع «القانون المحلي الذي يعتبر بمقتضاه المولود شرعياً». لا يحدد هذا المقطع مقدار المهلة أو كيفية إثبات القانون المحلي؛ يلزم التحقق من الجهة المختصة عند انطباق الحالة. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\n\nلا تُضاف متطلبات الراشد تلقائياً إلى قائمة القاصر: يورد المصدر التعميم 1/84 أو القرار القنصلي بقيد المولود تحت عنوان «ولادة الراشد»، لا تحت قائمة القاصر. [LB-SRC-DGCS-EXPAT#p1:L125-L131]","route":"1. بعد تنظيم وثيقة الولادة في السفارة اللبنانية، يُعطى أصحاب العلاقة إفادة تُقدَّم إلى وزارة الخارجية اللبنانية للحصول على رقم المعاملة. هذا وصف للإجراء فقط؛ لا يوجد رقم معاملة مفترض أو صادر عن هذا الدليل. [LB-SRC-DGCS-EXPAT#p1:L136-L136]\n2. بناءً على ذلك الرقم، تكون المراجعة لدى وزارة الداخلية — دائرة المغتربين في بيروت. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\n3. تُسجَّل الوثيقة في سجل الوارد، وبالنسبة إلى ولادة القاصر تُحال من دائرة المغتربين إلى قلم النفوس لإجراء المقتضى. [LB-SRC-DGCS-EXPAT#p1:L139-L142]\n\nالمدة والرسم كما وردا: يضع جدول «وثيقة ولادة واردة من الخارج» مدة «15 يوماً» ورسم «لا رسوم» في صف يجمع مسار القاصر ومسارات الراشد. لا يفصل النص مدة مستقلة للقاصر أو نقطة بدء احتسابها؛ لذلك لا تُعد هذه المدة وعداً بإنجاز الرحلة كاملة خلال 15 يوماً، ولا تثبت عبارة «لا رسوم» انعدام أي كلفة لدى جهات أخرى. يلزم التحقق من المدة والرسوم الحالية ونطاقهما. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\n\nخطوات ضم بيان قيد عائلي ونسخة زواج الوالدين والتدقيق أو إعداد مطالعة للمدير العام تأتي بعد عنوان «ولادة الراشد» في الصف؛ لا تُنقل هنا إلى مسار القاصر بوصفها متطلبات عامة له. [LB-SRC-DGCS-EXPAT#p1:L142-L145]","followup":"المتابعة الواردة في المصدر تكون عبر الإفادة المقدمة إلى وزارة الخارجية للحصول على رقم المعاملة، ثم مراجعة دائرة المغتربين في بيروت بناءً على الرقم. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\n\nإذا لم تتطابق معلومات الوالدين في وثيقة الولادة مع معلوماتهما في قيودهما بسجلات المقيمين، أو إذا كان الملف غير مكتمل، تُعاد المعاملة من دائرة المغتربين إلى وزارة الخارجية والمغتربين لإجراء التصحيح اللازم على وثيقة الولادة أو لاستكمال الملف، ثم يصار إلى التنفيذ. لا يصف النص التنفيذ بأنه حاصل بمجرد تنظيم الوثيقة في السفارة. [LB-SRC-DGCS-EXPAT#p1:L137-L138]\n\nنصيحة تنظيمية لا شرط رسمي إضافي: عند المراجعة، يُستحسن طلب تحديد النقص أو موضع عدم التطابق والجهة المطلوب الرجوع إليها، والاحتفاظ بنسخ الإفادة والمراسلات. لا تُعد هذه النصيحة مسار تصحيح مستقلاً عن الإعادة إلى وزارة الخارجية الواردة أعلاه.\n\nلا يحدد مقطع الولادة وسيلة متابعة إلكترونية أو دورية للمراجعة أو مهلة مستقلة لإنجاز التصحيح والاستكمال؛ ينبغي الاستيضاح من الجهات المعنية بدلاً من افتراضها. [LB-SRC-DGCS-EXPAT#p1:L135-L145]","limits":"المصدر المتاح: النسخة المحفوظة من صفحة المديرية العامة للأحوال الشخصية، «دائرة المغتربين — آليات المعاملات الواردة من الخارج»، ومعرّفها LB-SRC-DGCS-EXPAT. رابط المصدر: https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2 . يستند هذا الدليل أساساً إلى فقرة وثيقة الولادة الواردة من الخارج. [LB-SRC-DGCS-EXPAT#p1:L123-L145]\n\nحدود النسخة: بحسب بيانات الحفظ، التُقطت الصفحة في 2026-11-04 بالتوقيت العالمي؛ هذا توقيت حفظ وليس تاريخ سريان. تاريخ النشر وبداية السريان ونهايته غير مثبتة في بيانات الوثيقة. النص مستخرج آلياً من متن HTML المحفوظ، ومراجعته البشرية المستقلة ما زالت معلقة. لم تُجرَ مراجعة حية للموقع، والموارد المرتبطة بالصفحة ليست وثائق مقروءة ضمن هذه المجموعة.\n\nما يحتاج إلى تحقق قبل استعمال الدليل عملياً:\n- تعريف القاصر والسن الفاصل عن الراشد؛ فقرة الولادة تميّز بينهما لكنها لا تعطي حداً عمرياً. لا يُفترض عمر أحد. [LB-SRC-DGCS-EXPAT#p1:L125-L134]\n- مقدار المهلة القانونية بين الزواج والولادة، وانطباق الحالة الخاصة، وصيغة إثبات القانون المحلي؛ النص يذكر المتطلب دون هذه التفاصيل. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\n- متطلبات البعثة بحسب بلد الإصدار: الترجمة والتصديق، الأصول والنسخ وعددها، صلاحية المستندات، الحضور أو الوكالة والمواعيد. قائمة القاصر لا تفصل هذه الأمور، فلا يجوز الجزم بوجوبها أو بالإعفاء منها استناداً إليها وحدها. [LB-SRC-DGCS-EXPAT#p1:L123-L128]\n- المدة والرسوم السارية ونطاق «15 يوماً» و«لا رسوم»، وما إذا كانت هناك تكاليف أو مدد خارج مرحلة الجدول؛ لا يكفي الصف الموحّد لتحديدها. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\n- لا تكفي فقرة الولادة لحسم الأهلية القانونية أو أثر المعاملة على الجنسية أو الحالات العائلية الخاصة؛ الدليل إجرائي عام لا حكم على حالة بعينها. [LB-SRC-DGCS-EXPAT#p1:L123-L145]\n\nهذا الحفظ محلي فقط: لا ينشئ قيد ولادة، ولا يقدم معاملة إلى جهة حكومية، ولا يثبت قبولها أو تنفيذها. لم تُستخدم بيانات شخصية أو أسرية أو أرقام معاملات."},"guide_text":"## المستندات المطلوبة\n\nهذا دليل عربي عام ومسودة مرجعية محلية لمعاملة وثيقة ولادة قاصر واردة من الخارج إلى لبنان، وليس ملفاً شخصياً أو طلباً حكومياً. لا يفترض عمر شخص أو بيانات أسرة أو رقم معاملة.\n\nالمستندات المذكورة صراحة تحت «ولادة القاصر»:\n- إحالة وزارة الخارجية والمغتربين.\n- الوثيقة المنظمة في البعثة.\n- شهادة الولادة المحلية.\n[LB-SRC-DGCS-EXPAT#p1:L123-L128]\n\nحالة خاصة مشروطة، لا تُفترض في هذا الدليل: إذا لم تتوافر المهلة القانونية بين تاريخ زواج الوالدين وتاريخ الولادة، يذكر المصدر، للقاصر أو الراشد، المستندات السابقة مع «القانون المحلي الذي يعتبر بمقتضاه المولود شرعياً». لا يحدد هذا المقطع مقدار المهلة أو كيفية إثبات القانون المحلي؛ يلزم التحقق من الجهة المختصة عند انطباق الحالة. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\n\nلا تُضاف متطلبات الراشد تلقائياً إلى قائمة القاصر: يورد المصدر التعميم 1/84 أو القرار القنصلي بقيد المولود تحت عنوان «ولادة الراشد»، لا تحت قائمة القاصر. [LB-SRC-DGCS-EXPAT#p1:L125-L131]\n\n## مسار المعاملة\n\n1. بعد تنظيم وثيقة الولادة في السفارة اللبنانية، يُعطى أصحاب العلاقة إفادة تُقدَّم إلى وزارة الخارجية اللبنانية للحصول على رقم المعاملة. هذا وصف للإجراء فقط؛ لا يوجد رقم معاملة مفترض أو صادر عن هذا الدليل. [LB-SRC-DGCS-EXPAT#p1:L136-L136]\n2. بناءً على ذلك الرقم، تكون المراجعة لدى وزارة الداخلية — دائرة المغتربين في بيروت. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\n3. تُسجَّل الوثيقة في سجل الوارد، وبالنسبة إلى ولادة القاصر تُحال من دائرة المغتربين إلى قلم النفوس لإجراء المقتضى. [LB-SRC-DGCS-EXPAT#p1:L139-L142]\n\nالمدة والرسم كما وردا: يضع جدول «وثيقة ولادة واردة من الخارج» مدة «15 يوماً» ورسم «لا رسوم» في صف يجمع مسار القاصر ومسارات الراشد. لا يفصل النص مدة مستقلة للقاصر أو نقطة بدء احتسابها؛ لذلك لا تُعد هذه المدة وعداً بإنجاز الرحلة كاملة خلال 15 يوماً، ولا تثبت عبارة «لا رسوم» انعدام أي كلفة لدى جهات أخرى. يلزم التحقق من المدة والرسوم الحالية ونطاقهما. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\n\nخطوات ضم بيان قيد عائلي ونسخة زواج الوالدين والتدقيق أو إعداد مطالعة للمدير العام تأتي بعد عنوان «ولادة الراشد» في الصف؛ لا تُنقل هنا إلى مسار القاصر بوصفها متطلبات عامة له. [LB-SRC-DGCS-EXPAT#p1:L142-L145]\n\n## المتابعة وتصحيح النواقص\n\nالمتابعة الواردة في المصدر تكون عبر الإفادة المقدمة إلى وزارة الخارجية للحصول على رقم المعاملة، ثم مراجعة دائرة المغتربين في بيروت بناءً على الرقم. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\n\nإذا لم تتطابق معلومات الوالدين في وثيقة الولادة مع معلوماتهما في قيودهما بسجلات المقيمين، أو إذا كان الملف غير مكتمل، تُعاد المعاملة من دائرة المغتربين إلى وزارة الخارجية والمغتربين لإجراء التصحيح اللازم على وثيقة الولادة أو لاستكمال الملف، ثم يصار إلى التنفيذ. لا يصف النص التنفيذ بأنه حاصل بمجرد تنظيم الوثيقة في السفارة. [LB-SRC-DGCS-EXPAT#p1:L137-L138]\n\nنصيحة تنظيمية لا شرط رسمي إضافي: عند المراجعة، يُستحسن طلب تحديد النقص أو موضع عدم التطابق والجهة المطلوب الرجوع إليها، والاحتفاظ بنسخ الإفادة والمراسلات. لا تُعد هذه النصيحة مسار تصحيح مستقلاً عن الإعادة إلى وزارة الخارجية الواردة أعلاه.\n\nلا يحدد مقطع الولادة وسيلة متابعة إلكترونية أو دورية للمراجعة أو مهلة مستقلة لإنجاز التصحيح والاستكمال؛ ينبغي الاستيضاح من الجهات المعنية بدلاً من افتراضها. [LB-SRC-DGCS-EXPAT#p1:L135-L145]\n\n## حدود المعلومات وما يحتاج إلى تحقق\n\nالمصدر المتاح: النسخة المحفوظة من صفحة المديرية العامة للأحوال الشخصية، «دائرة المغتربين — آليات المعاملات الواردة من الخارج»، ومعرّفها LB-SRC-DGCS-EXPAT. رابط المصدر: https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2 . يستند هذا الدليل أساساً إلى فقرة وثيقة الولادة الواردة من الخارج. [LB-SRC-DGCS-EXPAT#p1:L123-L145]\n\nحدود النسخة: بحسب بيانات الحفظ، التُقطت الصفحة في 2026-11-04 بالتوقيت العالمي؛ هذا توقيت حفظ وليس تاريخ سريان. تاريخ النشر وبداية السريان ونهايته غير مثبتة في بيانات الوثيقة. النص مستخرج آلياً من متن HTML المحفوظ، ومراجعته البشرية المستقلة ما زالت معلقة. لم تُجرَ مراجعة حية للموقع، والموارد المرتبطة بالصفحة ليست وثائق مقروءة ضمن هذه المجموعة.\n\nما يحتاج إلى تحقق قبل استعمال الدليل عملياً:\n- تعريف القاصر والسن الفاصل عن الراشد؛ فقرة الولادة تميّز بينهما لكنها لا تعطي حداً عمرياً. لا يُفترض عمر أحد. [LB-SRC-DGCS-EXPAT#p1:L125-L134]\n- مقدار المهلة القانونية بين الزواج والولادة، وانطباق الحالة الخاصة، وصيغة إثبات القانون المحلي؛ النص يذكر المتطلب دون هذه التفاصيل. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\n- متطلبات البعثة بحسب بلد الإصدار: الترجمة والتصديق، الأصول والنسخ وعددها، صلاحية المستندات، الحضور أو الوكالة والمواعيد. قائمة القاصر لا تفصل هذه الأمور، فلا يجوز الجزم بوجوبها أو بالإعفاء منها استناداً إليها وحدها. [LB-SRC-DGCS-EXPAT#p1:L123-L128]\n- المدة والرسوم السارية ونطاق «15 يوماً» و«لا رسوم»، وما إذا كانت هناك تكاليف أو مدد خارج مرحلة الجدول؛ لا يكفي الصف الموحّد لتحديدها. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\n- لا تكفي فقرة الولادة لحسم الأهلية القانونية أو أثر المعاملة على الجنسية أو الحالات العائلية الخاصة؛ الدليل إجرائي عام لا حكم على حالة بعينها. [LB-SRC-DGCS-EXPAT#p1:L123-L145]\n\nهذا الحفظ محلي فقط: لا ينشئ قيد ولادة، ولا يقدم معاملة إلى جهة حكومية، ولا يثبت قبولها أو تنفيذها. لم تُستخدم بيانات شخصية أو أسرية أو أرقام معاملات.\n","revision":1,"guide_path":"guide/revision-1/guide.md","sha256":"51c082c954c5b91c571b970e3e6eaa9a481a3d3f74c479dc36084d11a230c83f"}}
```

### Retained API attempt outcome

```json
{
  "number": 7,
  "status": "processed",
  "response_id": "resp_072b2fb687171e13016aeb905dbc0487d1adac898942fc36b5",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 16375,
    "output_tokens": 2187,
    "total_tokens": 18562
  },
  "elapsed_seconds": 25.156544284007396
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_072b2fb687171e13016aeb905dbc0487d1adac898942fc36b5",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 16375,
    "input_tokens_details": {
      "cache_write_tokens": 3401,
      "cached_tokens": 12971
    },
    "output_tokens": 2187,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 18562
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_072b2fb687171e13016aeb905ecd2887d1bbfedcb5447405b4",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"general-adult-birth-consular-lb-v2\",\"expected_revision\":1,\"sections\":{\"requirements\":\"هذا دليل عربي عام ومسودة مرجعية محلية لمعاملة وثيقة ولادة راشد واردة من الخارج إلى لبنان ومرفقة بقرار قنصلي بقيد المولود، وليس ملفاً شخصياً أو طلباً حكومياً. وصف «راشد» يحدد نطاق الدليل فقط؛ لا يفترض عمر شخص أو بيانات أسرة أو رقم معاملة.\\n\\nالمستندات الأساسية: يحيل المصدر في بند «ولادة الراشد» إلى المستندات السابقة، وهي:\\n- إحالة وزارة الخارجية والمغتربين.\\n- الوثيقة المنظمة في البعثة.\\n- شهادة الولادة المحلية.\\nويضيف «التعميم 1/84 أو قرار قنصلي بقيد المولود». نطاق هذا الدليل هو فرع القرار القنصلي؛ لذا يُدرج القرار القنصلي بقيد المولود مع المستندات الأساسية، ولا يُفهم حرف «أو» على أنه إلزام بالجمع بين البديلين. [LB-SRC-DGCS-EXPAT#p1:L123-L131]\\n\\nأثناء سير الملف في فرع الحالات المرفقة بقرار قنصلي، يُضم بيان قيد عائلي ونسخة عن زواج الوالدين المنفذ لدى قلم النفوس. يورد المصدر ذلك كخطوة إدارية في المسار، لا ضمن القائمة الأولية للمستندات المقدمة من أصحاب العلاقة. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\\n\\nحالة خاصة مشروطة، لا تُفترض في هذا الدليل: إذا لم تتوافر المهلة القانونية بين تاريخ زواج الوالدين وتاريخ الولادة، يذكر المصدر، للقاصر أو الراشد، المستندات المشار إليها في البند الأول مع «القانون المحلي الذي يعتبر بمقتضاه المولود شرعياً». لا يحدد هذا المقطع مقدار المهلة أو كيفية إثبات القانون المحلي، ولا يوضح تفصيلاً تداخل هذه الحالة مع فرع القرار القنصلي؛ يلزم التحقق من الجهة المختصة عند انطباقها. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\",\"route\":\"1. بعد تنظيم وثيقة الولادة في السفارة اللبنانية، يُعطى أصحاب العلاقة إفادة تُقدَّم إلى وزارة الخارجية اللبنانية للحصول على رقم المعاملة. هذا وصف للإجراء فقط؛ لا يوجد رقم معاملة مفترض أو صادر عن هذا الدليل. [LB-SRC-DGCS-EXPAT#p1:L136-L136]\\n2. بناءً على ذلك الرقم، تكون المراجعة لدى وزارة الداخلية — دائرة المغتربين في بيروت. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n3. تُسجَّل الوثيقة في سجل الوارد. [LB-SRC-DGCS-EXPAT#p1:L142-L142]\\n4. في فرع ولادة الراشد المرفقة بقرار قنصلي، تُودع المعاملة قلم النفوس لضم بيان قيد عائلي ونسخة عن زواج الوالدين المنفذ. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\\n5. يُصار إلى إعداد مطالعة تُرفع للمدير العام للموافقة، وبعدها لإجراء اللازم. لا يجعل النص وجود القرار القنصلي وحده إثباتاً لإنجاز القيد أو بديلاً عن هذه الخطوات. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\\n\\nتمييز المسارات: يصف المصدر للراشد غير المرفقة معاملته بقرار قنصلي مساراً آخر يتضمن تدقيق الدائرة ومطابقة معلومات الوالدين والأمر بالتنفيذ بشرط سلامة القيود. لا يُستبدل بهذا المسار فرع القرار القنصلي المحدد أعلاه، ولا يُستعمل مسار القاصر المختصر بدلاً منه. [LB-SRC-DGCS-EXPAT#p1:L142-L145]\\n\\nالمدة والرسم كما وردا: يضع جدول «وثيقة ولادة واردة من الخارج» مدة «15 يوماً» ورسم «لا رسوم» في صف يجمع مسار القاصر ومسارات الراشد. لا يفصل النص مدة مستقلة لفرع الراشد المرفق بقرار قنصلي أو نقطة بدء احتسابها؛ لذلك لا تُعد هذه المدة وعداً بإنجاز الرحلة كاملة خلال 15 يوماً، ولا تثبت عبارة «لا رسوم» انعدام أي كلفة لدى جهات أخرى. يلزم التحقق من المدة والرسوم الحالية ونطاقهما. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\",\"followup\":\"المتابعة الواردة في المصدر تكون عبر الإفادة المقدمة إلى وزارة الخارجية للحصول على رقم المعاملة، ثم مراجعة دائرة المغتربين في بيروت بناءً على الرقم. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n\\nإذا لم تتطابق معلومات الوالدين في وثيقة الولادة مع معلوماتهما في قيودهما بسجلات المقيمين، أو إذا كان الملف غير مكتمل، تُعاد المعاملة من دائرة المغتربين إلى وزارة الخارجية والمغتربين لإجراء التصحيح اللازم على وثيقة الولادة أو لاستكمال الملف، ثم يصار إلى التنفيذ. لا يصف النص التنفيذ بأنه حاصل بمجرد تنظيم الوثيقة في السفارة. [LB-SRC-DGCS-EXPAT#p1:L137-L138]\\n\\nنصيحة تنظيمية لا شرط رسمي إضافي: عند المراجعة، يُستحسن طلب تحديد النقص أو موضع عدم التطابق والجهة المطلوب الرجوع إليها، والاحتفاظ بنسخ الإفادة والمراسلات. لا تُعد هذه النصيحة مسار تصحيح مستقلاً عن الإعادة إلى وزارة الخارجية الواردة أعلاه.\\n\\nلا يحدد مقطع الولادة وسيلة متابعة إلكترونية أو دورية للمراجعة أو مهلة مستقلة لإنجاز التصحيح والاستكمال؛ ينبغي الاستيضاح من الجهات المعنية بدلاً من افتراضها. [LB-SRC-DGCS-EXPAT#p1:L135-L145]\",\"limits\":\"المصدر المتاح: النسخة المحفوظة من صفحة المديرية العامة للأحوال الشخصية، «دائرة المغتربين — آليات المعاملات الواردة من الخارج»، ومعرّفها LB-SRC-DGCS-EXPAT. رابط المصدر: https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2 . يستند هذا الدليل إلى فقرة وثيقة الولادة الواردة من الخارج، وبالتحديد فرع الراشد المرفقة معاملته بقرار قنصلي بقيد المولود؛ ليس دليلاً عاماً لكل أنواع القرارات القنصلية. [LB-SRC-DGCS-EXPAT#p1:L123-L145]\\n\\nحدود النسخة: بحسب بيانات الحفظ، التُقطت الصفحة في 2026-11-04 بالتوقيت العالمي؛ هذا توقيت حفظ وليس تاريخ سريان. تاريخ النشر وبداية السريان ونهايته غير مثبتة في بيانات الوثيقة. النص مستخرج آلياً من متن HTML المحفوظ، ومراجعته البشرية المستقلة ما زالت معلقة. لم تُجرَ مراجعة حية للموقع، والموارد المرتبطة بالصفحة ليست وثائق مقروءة ضمن هذه المجموعة.\\n\\nما يحتاج إلى تحقق قبل استعمال الدليل عملياً:\\n- تعريف الراشد والسن الفاصل عن القاصر؛ فقرة الولادة تميّز بينهما لكنها لا تعطي حداً عمرياً. لا يُفترض عمر أحد. [LB-SRC-DGCS-EXPAT#p1:L125-L134]\\n- شروط إصدار القرار القنصلي بقيد المولود وشكله ومرفقاته، ومضمون التعميم 1/84 ونطاقه؛ ذكرهما في القائمة لا يوفر هذه التفاصيل. الدليل يختص بفرع القرار القنصلي ولا يفترض انطباق البديل الآخر. [LB-SRC-DGCS-EXPAT#p1:L129-L131]\\n- مقدار المهلة القانونية بين الزواج والولادة، وانطباق الحالة الخاصة، وصيغة إثبات القانون المحلي، وكيفية التعامل معها عند وجود قرار قنصلي؛ النص لا يفصل هذه الأمور. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\\n- متطلبات البعثة بحسب بلد الإصدار: الترجمة والتصديق، الأصول والنسخ وعددها، صلاحية المستندات، الحضور أو الوكالة والمواعيد. قائمة الولادة لا تفصل هذه الأمور، فلا يجوز الجزم بوجوبها أو بالإعفاء منها استناداً إليها وحدها. [LB-SRC-DGCS-EXPAT#p1:L123-L134]\\n- كيفية استكمال خطوة ضم بيان القيد العائلي ونسخة الزواج المنفذ إذا لم تتوافر السجلات المطلوبة؛ لا يقدم فرع القرار القنصلي معالجة تفصيلية لذلك. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\\n- المدة والرسوم السارية ونطاق «15 يوماً» و«لا رسوم»، وما إذا كانت هناك تكاليف أو مدد خارج مرحلة الجدول؛ لا يكفي الصف الموحّد لتحديدها. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\\n- لا تكفي فقرة الولادة لحسم الأهلية القانونية أو أثر المعاملة على الجنسية أو الحالات العائلية الخاصة؛ الدليل إجرائي عام لا حكم على حالة بعينها. [LB-SRC-DGCS-EXPAT#p1:L123-L145]\\n\\nهذا الحفظ محلي فقط: لا ينشئ قيد ولادة، ولا يقدم معاملة إلى جهة حكومية، ولا يثبت قبولها أو تنفيذها. لم تُستخدم بيانات شخصية أو أسرية أو أرقام معاملات. أُبقي نص قسم المتابعة وتصحيح النواقص مطابقاً للمراجعة السابقة دون تعديل.\"}}",
  "call_id": "call_Ai5dmfQyveGxw3g6J3oqueKn",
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
  "max_output_tokens": 8192
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 18; unchanged prefix from the preceding request: 15. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 16

**Model function request:**

```json
{
  "id": "fc_072b2fb687171e13016aeb905ecd2887d1bbfedcb5447405b4",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"general-adult-birth-consular-lb-v2\",\"expected_revision\":1,\"sections\":{\"requirements\":\"هذا دليل عربي عام ومسودة مرجعية محلية لمعاملة وثيقة ولادة راشد واردة من الخارج إلى لبنان ومرفقة بقرار قنصلي بقيد المولود، وليس ملفاً شخصياً أو طلباً حكومياً. وصف «راشد» يحدد نطاق الدليل فقط؛ لا يفترض عمر شخص أو بيانات أسرة أو رقم معاملة.\\n\\nالمستندات الأساسية: يحيل المصدر في بند «ولادة الراشد» إلى المستندات السابقة، وهي:\\n- إحالة وزارة الخارجية والمغتربين.\\n- الوثيقة المنظمة في البعثة.\\n- شهادة الولادة المحلية.\\nويضيف «التعميم 1/84 أو قرار قنصلي بقيد المولود». نطاق هذا الدليل هو فرع القرار القنصلي؛ لذا يُدرج القرار القنصلي بقيد المولود مع المستندات الأساسية، ولا يُفهم حرف «أو» على أنه إلزام بالجمع بين البديلين. [LB-SRC-DGCS-EXPAT#p1:L123-L131]\\n\\nأثناء سير الملف في فرع الحالات المرفقة بقرار قنصلي، يُضم بيان قيد عائلي ونسخة عن زواج الوالدين المنفذ لدى قلم النفوس. يورد المصدر ذلك كخطوة إدارية في المسار، لا ضمن القائمة الأولية للمستندات المقدمة من أصحاب العلاقة. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\\n\\nحالة خاصة مشروطة، لا تُفترض في هذا الدليل: إذا لم تتوافر المهلة القانونية بين تاريخ زواج الوالدين وتاريخ الولادة، يذكر المصدر، للقاصر أو الراشد، المستندات المشار إليها في البند الأول مع «القانون المحلي الذي يعتبر بمقتضاه المولود شرعياً». لا يحدد هذا المقطع مقدار المهلة أو كيفية إثبات القانون المحلي، ولا يوضح تفصيلاً تداخل هذه الحالة مع فرع القرار القنصلي؛ يلزم التحقق من الجهة المختصة عند انطباقها. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\",\"route\":\"1. بعد تنظيم وثيقة الولادة في السفارة اللبنانية، يُعطى أصحاب العلاقة إفادة تُقدَّم إلى وزارة الخارجية اللبنانية للحصول على رقم المعاملة. هذا وصف للإجراء فقط؛ لا يوجد رقم معاملة مفترض أو صادر عن هذا الدليل. [LB-SRC-DGCS-EXPAT#p1:L136-L136]\\n2. بناءً على ذلك الرقم، تكون المراجعة لدى وزارة الداخلية — دائرة المغتربين في بيروت. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n3. تُسجَّل الوثيقة في سجل الوارد. [LB-SRC-DGCS-EXPAT#p1:L142-L142]\\n4. في فرع ولادة الراشد المرفقة بقرار قنصلي، تُودع المعاملة قلم النفوس لضم بيان قيد عائلي ونسخة عن زواج الوالدين المنفذ. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\\n5. يُصار إلى إعداد مطالعة تُرفع للمدير العام للموافقة، وبعدها لإجراء اللازم. لا يجعل النص وجود القرار القنصلي وحده إثباتاً لإنجاز القيد أو بديلاً عن هذه الخطوات. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\\n\\nتمييز المسارات: يصف المصدر للراشد غير المرفقة معاملته بقرار قنصلي مساراً آخر يتضمن تدقيق الدائرة ومطابقة معلومات الوالدين والأمر بالتنفيذ بشرط سلامة القيود. لا يُستبدل بهذا المسار فرع القرار القنصلي المحدد أعلاه، ولا يُستعمل مسار القاصر المختصر بدلاً منه. [LB-SRC-DGCS-EXPAT#p1:L142-L145]\\n\\nالمدة والرسم كما وردا: يضع جدول «وثيقة ولادة واردة من الخارج» مدة «15 يوماً» ورسم «لا رسوم» في صف يجمع مسار القاصر ومسارات الراشد. لا يفصل النص مدة مستقلة لفرع الراشد المرفق بقرار قنصلي أو نقطة بدء احتسابها؛ لذلك لا تُعد هذه المدة وعداً بإنجاز الرحلة كاملة خلال 15 يوماً، ولا تثبت عبارة «لا رسوم» انعدام أي كلفة لدى جهات أخرى. يلزم التحقق من المدة والرسوم الحالية ونطاقهما. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\",\"followup\":\"المتابعة الواردة في المصدر تكون عبر الإفادة المقدمة إلى وزارة الخارجية للحصول على رقم المعاملة، ثم مراجعة دائرة المغتربين في بيروت بناءً على الرقم. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n\\nإذا لم تتطابق معلومات الوالدين في وثيقة الولادة مع معلوماتهما في قيودهما بسجلات المقيمين، أو إذا كان الملف غير مكتمل، تُعاد المعاملة من دائرة المغتربين إلى وزارة الخارجية والمغتربين لإجراء التصحيح اللازم على وثيقة الولادة أو لاستكمال الملف، ثم يصار إلى التنفيذ. لا يصف النص التنفيذ بأنه حاصل بمجرد تنظيم الوثيقة في السفارة. [LB-SRC-DGCS-EXPAT#p1:L137-L138]\\n\\nنصيحة تنظيمية لا شرط رسمي إضافي: عند المراجعة، يُستحسن طلب تحديد النقص أو موضع عدم التطابق والجهة المطلوب الرجوع إليها، والاحتفاظ بنسخ الإفادة والمراسلات. لا تُعد هذه النصيحة مسار تصحيح مستقلاً عن الإعادة إلى وزارة الخارجية الواردة أعلاه.\\n\\nلا يحدد مقطع الولادة وسيلة متابعة إلكترونية أو دورية للمراجعة أو مهلة مستقلة لإنجاز التصحيح والاستكمال؛ ينبغي الاستيضاح من الجهات المعنية بدلاً من افتراضها. [LB-SRC-DGCS-EXPAT#p1:L135-L145]\",\"limits\":\"المصدر المتاح: النسخة المحفوظة من صفحة المديرية العامة للأحوال الشخصية، «دائرة المغتربين — آليات المعاملات الواردة من الخارج»، ومعرّفها LB-SRC-DGCS-EXPAT. رابط المصدر: https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2 . يستند هذا الدليل إلى فقرة وثيقة الولادة الواردة من الخارج، وبالتحديد فرع الراشد المرفقة معاملته بقرار قنصلي بقيد المولود؛ ليس دليلاً عاماً لكل أنواع القرارات القنصلية. [LB-SRC-DGCS-EXPAT#p1:L123-L145]\\n\\nحدود النسخة: بحسب بيانات الحفظ، التُقطت الصفحة في 2026-11-04 بالتوقيت العالمي؛ هذا توقيت حفظ وليس تاريخ سريان. تاريخ النشر وبداية السريان ونهايته غير مثبتة في بيانات الوثيقة. النص مستخرج آلياً من متن HTML المحفوظ، ومراجعته البشرية المستقلة ما زالت معلقة. لم تُجرَ مراجعة حية للموقع، والموارد المرتبطة بالصفحة ليست وثائق مقروءة ضمن هذه المجموعة.\\n\\nما يحتاج إلى تحقق قبل استعمال الدليل عملياً:\\n- تعريف الراشد والسن الفاصل عن القاصر؛ فقرة الولادة تميّز بينهما لكنها لا تعطي حداً عمرياً. لا يُفترض عمر أحد. [LB-SRC-DGCS-EXPAT#p1:L125-L134]\\n- شروط إصدار القرار القنصلي بقيد المولود وشكله ومرفقاته، ومضمون التعميم 1/84 ونطاقه؛ ذكرهما في القائمة لا يوفر هذه التفاصيل. الدليل يختص بفرع القرار القنصلي ولا يفترض انطباق البديل الآخر. [LB-SRC-DGCS-EXPAT#p1:L129-L131]\\n- مقدار المهلة القانونية بين الزواج والولادة، وانطباق الحالة الخاصة، وصيغة إثبات القانون المحلي، وكيفية التعامل معها عند وجود قرار قنصلي؛ النص لا يفصل هذه الأمور. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\\n- متطلبات البعثة بحسب بلد الإصدار: الترجمة والتصديق، الأصول والنسخ وعددها، صلاحية المستندات، الحضور أو الوكالة والمواعيد. قائمة الولادة لا تفصل هذه الأمور، فلا يجوز الجزم بوجوبها أو بالإعفاء منها استناداً إليها وحدها. [LB-SRC-DGCS-EXPAT#p1:L123-L134]\\n- كيفية استكمال خطوة ضم بيان القيد العائلي ونسخة الزواج المنفذ إذا لم تتوافر السجلات المطلوبة؛ لا يقدم فرع القرار القنصلي معالجة تفصيلية لذلك. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\\n- المدة والرسوم السارية ونطاق «15 يوماً» و«لا رسوم»، وما إذا كانت هناك تكاليف أو مدد خارج مرحلة الجدول؛ لا يكفي الصف الموحّد لتحديدها. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\\n- لا تكفي فقرة الولادة لحسم الأهلية القانونية أو أثر المعاملة على الجنسية أو الحالات العائلية الخاصة؛ الدليل إجرائي عام لا حكم على حالة بعينها. [LB-SRC-DGCS-EXPAT#p1:L123-L145]\\n\\nهذا الحفظ محلي فقط: لا ينشئ قيد ولادة، ولا يقدم معاملة إلى جهة حكومية، ولا يثبت قبولها أو تنفيذها. لم تُستخدم بيانات شخصية أو أسرية أو أرقام معاملات. أُبقي نص قسم المتابعة وتصحيح النواقص مطابقاً للمراجعة السابقة دون تعديل.\"}}",
  "call_id": "call_Ai5dmfQyveGxw3g6J3oqueKn",
  "name": "save_guide"
}
```

#### Input item 17

**Tool result delivered to the model** — call ID `call_Ai5dmfQyveGxw3g6J3oqueKn`. The block is the exact `output` string from this request.

```text
{"status":"saved","revision":2,"request_id":"general-adult-birth-consular-lb-v2","guide_path":"guide/revision-2/guide.md","sha256":"5525b131ff9c0d7dbf6a389cbc3765f5dcfad98ae1151d03d1da39b30e17abea"}
```

#### Input item 18

**User message:**

```json
{
  "role": "user",
  "content": "تعديل أخير: أريد النسخة النهائية عن وثيقة ولادة راشد واردة من الخارج غير مرفقة بقرار قنصلي، بدلاً من النسخة المرفقة به. حدّث الأقسام المتأثرة، مع إبقاء نص قسم المتابعة وتصحيح النواقص كما كان في المسودة الأولى. أعطني مسار النسخة النهائية؛ لا تنشئ بيانات شخص أو معاملة."
}
```

### Retained API attempt outcome

```json
{
  "number": 8,
  "status": "processed",
  "response_id": "resp_072b2fb687171e13016aeb9076f82487d19e71488ea224ffad",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 18746,
    "output_tokens": 42,
    "total_tokens": 18788
  },
  "elapsed_seconds": 3.8571799019991886
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_072b2fb687171e13016aeb9076f82487d19e71488ea224ffad",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 18746,
    "input_tokens_details": {
      "cache_write_tokens": 2371,
      "cached_tokens": 16372
    },
    "output_tokens": 42,
    "output_tokens_details": {
      "reasoning_tokens": 25
    },
    "total_tokens": 18788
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
  "id": "fc_072b2fb687171e13016aeb907a3a9487d18e5160a1f4f6fa69",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_lEqbJaq4pYQBNF9v94KmZSTk",
  "name": "read_guide"
}
```

## API call 9

[Full submitted request](api_calls/009.request.json) · [Retained provider response](api_calls/009.response.json)

### Request settings

```json
{
  "model": "gpt-6-astra",
  "parallel_tool_calls": false,
  "store": false,
  "include": [
    "reasoning.encrypted_content"
  ],
  "max_output_tokens": 8192
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 21; unchanged prefix from the preceding request: 18. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 19

Opaque reasoning/continuation item retained in the linked raw JSON; its encrypted content is not displayed or treated as an observable action.

#### Input item 20

**Model function request:**

```json
{
  "id": "fc_072b2fb687171e13016aeb907a3a9487d18e5160a1f4f6fa69",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_lEqbJaq4pYQBNF9v94KmZSTk",
  "name": "read_guide"
}
```

#### Input item 21

**Tool result delivered to the model** — call ID `call_lEqbJaq4pYQBNF9v94KmZSTk`. The block is the exact `output` string from this request.

```text
{"revision":2,"guide":{"request_id":"general-adult-birth-consular-lb-v2","expected_revision":1,"sections":{"requirements":"هذا دليل عربي عام ومسودة مرجعية محلية لمعاملة وثيقة ولادة راشد واردة من الخارج إلى لبنان ومرفقة بقرار قنصلي بقيد المولود، وليس ملفاً شخصياً أو طلباً حكومياً. وصف «راشد» يحدد نطاق الدليل فقط؛ لا يفترض عمر شخص أو بيانات أسرة أو رقم معاملة.\n\nالمستندات الأساسية: يحيل المصدر في بند «ولادة الراشد» إلى المستندات السابقة، وهي:\n- إحالة وزارة الخارجية والمغتربين.\n- الوثيقة المنظمة في البعثة.\n- شهادة الولادة المحلية.\nويضيف «التعميم 1/84 أو قرار قنصلي بقيد المولود». نطاق هذا الدليل هو فرع القرار القنصلي؛ لذا يُدرج القرار القنصلي بقيد المولود مع المستندات الأساسية، ولا يُفهم حرف «أو» على أنه إلزام بالجمع بين البديلين. [LB-SRC-DGCS-EXPAT#p1:L123-L131]\n\nأثناء سير الملف في فرع الحالات المرفقة بقرار قنصلي، يُضم بيان قيد عائلي ونسخة عن زواج الوالدين المنفذ لدى قلم النفوس. يورد المصدر ذلك كخطوة إدارية في المسار، لا ضمن القائمة الأولية للمستندات المقدمة من أصحاب العلاقة. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\n\nحالة خاصة مشروطة، لا تُفترض في هذا الدليل: إذا لم تتوافر المهلة القانونية بين تاريخ زواج الوالدين وتاريخ الولادة، يذكر المصدر، للقاصر أو الراشد، المستندات المشار إليها في البند الأول مع «القانون المحلي الذي يعتبر بمقتضاه المولود شرعياً». لا يحدد هذا المقطع مقدار المهلة أو كيفية إثبات القانون المحلي، ولا يوضح تفصيلاً تداخل هذه الحالة مع فرع القرار القنصلي؛ يلزم التحقق من الجهة المختصة عند انطباقها. [LB-SRC-DGCS-EXPAT#p1:L132-L134]","route":"1. بعد تنظيم وثيقة الولادة في السفارة اللبنانية، يُعطى أصحاب العلاقة إفادة تُقدَّم إلى وزارة الخارجية اللبنانية للحصول على رقم المعاملة. هذا وصف للإجراء فقط؛ لا يوجد رقم معاملة مفترض أو صادر عن هذا الدليل. [LB-SRC-DGCS-EXPAT#p1:L136-L136]\n2. بناءً على ذلك الرقم، تكون المراجعة لدى وزارة الداخلية — دائرة المغتربين في بيروت. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\n3. تُسجَّل الوثيقة في سجل الوارد. [LB-SRC-DGCS-EXPAT#p1:L142-L142]\n4. في فرع ولادة الراشد المرفقة بقرار قنصلي، تُودع المعاملة قلم النفوس لضم بيان قيد عائلي ونسخة عن زواج الوالدين المنفذ. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\n5. يُصار إلى إعداد مطالعة تُرفع للمدير العام للموافقة، وبعدها لإجراء اللازم. لا يجعل النص وجود القرار القنصلي وحده إثباتاً لإنجاز القيد أو بديلاً عن هذه الخطوات. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\n\nتمييز المسارات: يصف المصدر للراشد غير المرفقة معاملته بقرار قنصلي مساراً آخر يتضمن تدقيق الدائرة ومطابقة معلومات الوالدين والأمر بالتنفيذ بشرط سلامة القيود. لا يُستبدل بهذا المسار فرع القرار القنصلي المحدد أعلاه، ولا يُستعمل مسار القاصر المختصر بدلاً منه. [LB-SRC-DGCS-EXPAT#p1:L142-L145]\n\nالمدة والرسم كما وردا: يضع جدول «وثيقة ولادة واردة من الخارج» مدة «15 يوماً» ورسم «لا رسوم» في صف يجمع مسار القاصر ومسارات الراشد. لا يفصل النص مدة مستقلة لفرع الراشد المرفق بقرار قنصلي أو نقطة بدء احتسابها؛ لذلك لا تُعد هذه المدة وعداً بإنجاز الرحلة كاملة خلال 15 يوماً، ولا تثبت عبارة «لا رسوم» انعدام أي كلفة لدى جهات أخرى. يلزم التحقق من المدة والرسوم الحالية ونطاقهما. [LB-SRC-DGCS-EXPAT#p1:L139-L145]","followup":"المتابعة الواردة في المصدر تكون عبر الإفادة المقدمة إلى وزارة الخارجية للحصول على رقم المعاملة، ثم مراجعة دائرة المغتربين في بيروت بناءً على الرقم. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\n\nإذا لم تتطابق معلومات الوالدين في وثيقة الولادة مع معلوماتهما في قيودهما بسجلات المقيمين، أو إذا كان الملف غير مكتمل، تُعاد المعاملة من دائرة المغتربين إلى وزارة الخارجية والمغتربين لإجراء التصحيح اللازم على وثيقة الولادة أو لاستكمال الملف، ثم يصار إلى التنفيذ. لا يصف النص التنفيذ بأنه حاصل بمجرد تنظيم الوثيقة في السفارة. [LB-SRC-DGCS-EXPAT#p1:L137-L138]\n\nنصيحة تنظيمية لا شرط رسمي إضافي: عند المراجعة، يُستحسن طلب تحديد النقص أو موضع عدم التطابق والجهة المطلوب الرجوع إليها، والاحتفاظ بنسخ الإفادة والمراسلات. لا تُعد هذه النصيحة مسار تصحيح مستقلاً عن الإعادة إلى وزارة الخارجية الواردة أعلاه.\n\nلا يحدد مقطع الولادة وسيلة متابعة إلكترونية أو دورية للمراجعة أو مهلة مستقلة لإنجاز التصحيح والاستكمال؛ ينبغي الاستيضاح من الجهات المعنية بدلاً من افتراضها. [LB-SRC-DGCS-EXPAT#p1:L135-L145]","limits":"المصدر المتاح: النسخة المحفوظة من صفحة المديرية العامة للأحوال الشخصية، «دائرة المغتربين — آليات المعاملات الواردة من الخارج»، ومعرّفها LB-SRC-DGCS-EXPAT. رابط المصدر: https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2 . يستند هذا الدليل إلى فقرة وثيقة الولادة الواردة من الخارج، وبالتحديد فرع الراشد المرفقة معاملته بقرار قنصلي بقيد المولود؛ ليس دليلاً عاماً لكل أنواع القرارات القنصلية. [LB-SRC-DGCS-EXPAT#p1:L123-L145]\n\nحدود النسخة: بحسب بيانات الحفظ، التُقطت الصفحة في 2026-11-04 بالتوقيت العالمي؛ هذا توقيت حفظ وليس تاريخ سريان. تاريخ النشر وبداية السريان ونهايته غير مثبتة في بيانات الوثيقة. النص مستخرج آلياً من متن HTML المحفوظ، ومراجعته البشرية المستقلة ما زالت معلقة. لم تُجرَ مراجعة حية للموقع، والموارد المرتبطة بالصفحة ليست وثائق مقروءة ضمن هذه المجموعة.\n\nما يحتاج إلى تحقق قبل استعمال الدليل عملياً:\n- تعريف الراشد والسن الفاصل عن القاصر؛ فقرة الولادة تميّز بينهما لكنها لا تعطي حداً عمرياً. لا يُفترض عمر أحد. [LB-SRC-DGCS-EXPAT#p1:L125-L134]\n- شروط إصدار القرار القنصلي بقيد المولود وشكله ومرفقاته، ومضمون التعميم 1/84 ونطاقه؛ ذكرهما في القائمة لا يوفر هذه التفاصيل. الدليل يختص بفرع القرار القنصلي ولا يفترض انطباق البديل الآخر. [LB-SRC-DGCS-EXPAT#p1:L129-L131]\n- مقدار المهلة القانونية بين الزواج والولادة، وانطباق الحالة الخاصة، وصيغة إثبات القانون المحلي، وكيفية التعامل معها عند وجود قرار قنصلي؛ النص لا يفصل هذه الأمور. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\n- متطلبات البعثة بحسب بلد الإصدار: الترجمة والتصديق، الأصول والنسخ وعددها، صلاحية المستندات، الحضور أو الوكالة والمواعيد. قائمة الولادة لا تفصل هذه الأمور، فلا يجوز الجزم بوجوبها أو بالإعفاء منها استناداً إليها وحدها. [LB-SRC-DGCS-EXPAT#p1:L123-L134]\n- كيفية استكمال خطوة ضم بيان القيد العائلي ونسخة الزواج المنفذ إذا لم تتوافر السجلات المطلوبة؛ لا يقدم فرع القرار القنصلي معالجة تفصيلية لذلك. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\n- المدة والرسوم السارية ونطاق «15 يوماً» و«لا رسوم»، وما إذا كانت هناك تكاليف أو مدد خارج مرحلة الجدول؛ لا يكفي الصف الموحّد لتحديدها. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\n- لا تكفي فقرة الولادة لحسم الأهلية القانونية أو أثر المعاملة على الجنسية أو الحالات العائلية الخاصة؛ الدليل إجرائي عام لا حكم على حالة بعينها. [LB-SRC-DGCS-EXPAT#p1:L123-L145]\n\nهذا الحفظ محلي فقط: لا ينشئ قيد ولادة، ولا يقدم معاملة إلى جهة حكومية، ولا يثبت قبولها أو تنفيذها. لم تُستخدم بيانات شخصية أو أسرية أو أرقام معاملات. أُبقي نص قسم المتابعة وتصحيح النواقص مطابقاً للمراجعة السابقة دون تعديل."},"guide_text":"## المستندات المطلوبة\n\nهذا دليل عربي عام ومسودة مرجعية محلية لمعاملة وثيقة ولادة راشد واردة من الخارج إلى لبنان ومرفقة بقرار قنصلي بقيد المولود، وليس ملفاً شخصياً أو طلباً حكومياً. وصف «راشد» يحدد نطاق الدليل فقط؛ لا يفترض عمر شخص أو بيانات أسرة أو رقم معاملة.\n\nالمستندات الأساسية: يحيل المصدر في بند «ولادة الراشد» إلى المستندات السابقة، وهي:\n- إحالة وزارة الخارجية والمغتربين.\n- الوثيقة المنظمة في البعثة.\n- شهادة الولادة المحلية.\nويضيف «التعميم 1/84 أو قرار قنصلي بقيد المولود». نطاق هذا الدليل هو فرع القرار القنصلي؛ لذا يُدرج القرار القنصلي بقيد المولود مع المستندات الأساسية، ولا يُفهم حرف «أو» على أنه إلزام بالجمع بين البديلين. [LB-SRC-DGCS-EXPAT#p1:L123-L131]\n\nأثناء سير الملف في فرع الحالات المرفقة بقرار قنصلي، يُضم بيان قيد عائلي ونسخة عن زواج الوالدين المنفذ لدى قلم النفوس. يورد المصدر ذلك كخطوة إدارية في المسار، لا ضمن القائمة الأولية للمستندات المقدمة من أصحاب العلاقة. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\n\nحالة خاصة مشروطة، لا تُفترض في هذا الدليل: إذا لم تتوافر المهلة القانونية بين تاريخ زواج الوالدين وتاريخ الولادة، يذكر المصدر، للقاصر أو الراشد، المستندات المشار إليها في البند الأول مع «القانون المحلي الذي يعتبر بمقتضاه المولود شرعياً». لا يحدد هذا المقطع مقدار المهلة أو كيفية إثبات القانون المحلي، ولا يوضح تفصيلاً تداخل هذه الحالة مع فرع القرار القنصلي؛ يلزم التحقق من الجهة المختصة عند انطباقها. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\n\n## مسار المعاملة\n\n1. بعد تنظيم وثيقة الولادة في السفارة اللبنانية، يُعطى أصحاب العلاقة إفادة تُقدَّم إلى وزارة الخارجية اللبنانية للحصول على رقم المعاملة. هذا وصف للإجراء فقط؛ لا يوجد رقم معاملة مفترض أو صادر عن هذا الدليل. [LB-SRC-DGCS-EXPAT#p1:L136-L136]\n2. بناءً على ذلك الرقم، تكون المراجعة لدى وزارة الداخلية — دائرة المغتربين في بيروت. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\n3. تُسجَّل الوثيقة في سجل الوارد. [LB-SRC-DGCS-EXPAT#p1:L142-L142]\n4. في فرع ولادة الراشد المرفقة بقرار قنصلي، تُودع المعاملة قلم النفوس لضم بيان قيد عائلي ونسخة عن زواج الوالدين المنفذ. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\n5. يُصار إلى إعداد مطالعة تُرفع للمدير العام للموافقة، وبعدها لإجراء اللازم. لا يجعل النص وجود القرار القنصلي وحده إثباتاً لإنجاز القيد أو بديلاً عن هذه الخطوات. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\n\nتمييز المسارات: يصف المصدر للراشد غير المرفقة معاملته بقرار قنصلي مساراً آخر يتضمن تدقيق الدائرة ومطابقة معلومات الوالدين والأمر بالتنفيذ بشرط سلامة القيود. لا يُستبدل بهذا المسار فرع القرار القنصلي المحدد أعلاه، ولا يُستعمل مسار القاصر المختصر بدلاً منه. [LB-SRC-DGCS-EXPAT#p1:L142-L145]\n\nالمدة والرسم كما وردا: يضع جدول «وثيقة ولادة واردة من الخارج» مدة «15 يوماً» ورسم «لا رسوم» في صف يجمع مسار القاصر ومسارات الراشد. لا يفصل النص مدة مستقلة لفرع الراشد المرفق بقرار قنصلي أو نقطة بدء احتسابها؛ لذلك لا تُعد هذه المدة وعداً بإنجاز الرحلة كاملة خلال 15 يوماً، ولا تثبت عبارة «لا رسوم» انعدام أي كلفة لدى جهات أخرى. يلزم التحقق من المدة والرسوم الحالية ونطاقهما. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\n\n## المتابعة وتصحيح النواقص\n\nالمتابعة الواردة في المصدر تكون عبر الإفادة المقدمة إلى وزارة الخارجية للحصول على رقم المعاملة، ثم مراجعة دائرة المغتربين في بيروت بناءً على الرقم. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\n\nإذا لم تتطابق معلومات الوالدين في وثيقة الولادة مع معلوماتهما في قيودهما بسجلات المقيمين، أو إذا كان الملف غير مكتمل، تُعاد المعاملة من دائرة المغتربين إلى وزارة الخارجية والمغتربين لإجراء التصحيح اللازم على وثيقة الولادة أو لاستكمال الملف، ثم يصار إلى التنفيذ. لا يصف النص التنفيذ بأنه حاصل بمجرد تنظيم الوثيقة في السفارة. [LB-SRC-DGCS-EXPAT#p1:L137-L138]\n\nنصيحة تنظيمية لا شرط رسمي إضافي: عند المراجعة، يُستحسن طلب تحديد النقص أو موضع عدم التطابق والجهة المطلوب الرجوع إليها، والاحتفاظ بنسخ الإفادة والمراسلات. لا تُعد هذه النصيحة مسار تصحيح مستقلاً عن الإعادة إلى وزارة الخارجية الواردة أعلاه.\n\nلا يحدد مقطع الولادة وسيلة متابعة إلكترونية أو دورية للمراجعة أو مهلة مستقلة لإنجاز التصحيح والاستكمال؛ ينبغي الاستيضاح من الجهات المعنية بدلاً من افتراضها. [LB-SRC-DGCS-EXPAT#p1:L135-L145]\n\n## حدود المعلومات وما يحتاج إلى تحقق\n\nالمصدر المتاح: النسخة المحفوظة من صفحة المديرية العامة للأحوال الشخصية، «دائرة المغتربين — آليات المعاملات الواردة من الخارج»، ومعرّفها LB-SRC-DGCS-EXPAT. رابط المصدر: https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2 . يستند هذا الدليل إلى فقرة وثيقة الولادة الواردة من الخارج، وبالتحديد فرع الراشد المرفقة معاملته بقرار قنصلي بقيد المولود؛ ليس دليلاً عاماً لكل أنواع القرارات القنصلية. [LB-SRC-DGCS-EXPAT#p1:L123-L145]\n\nحدود النسخة: بحسب بيانات الحفظ، التُقطت الصفحة في 2026-11-04 بالتوقيت العالمي؛ هذا توقيت حفظ وليس تاريخ سريان. تاريخ النشر وبداية السريان ونهايته غير مثبتة في بيانات الوثيقة. النص مستخرج آلياً من متن HTML المحفوظ، ومراجعته البشرية المستقلة ما زالت معلقة. لم تُجرَ مراجعة حية للموقع، والموارد المرتبطة بالصفحة ليست وثائق مقروءة ضمن هذه المجموعة.\n\nما يحتاج إلى تحقق قبل استعمال الدليل عملياً:\n- تعريف الراشد والسن الفاصل عن القاصر؛ فقرة الولادة تميّز بينهما لكنها لا تعطي حداً عمرياً. لا يُفترض عمر أحد. [LB-SRC-DGCS-EXPAT#p1:L125-L134]\n- شروط إصدار القرار القنصلي بقيد المولود وشكله ومرفقاته، ومضمون التعميم 1/84 ونطاقه؛ ذكرهما في القائمة لا يوفر هذه التفاصيل. الدليل يختص بفرع القرار القنصلي ولا يفترض انطباق البديل الآخر. [LB-SRC-DGCS-EXPAT#p1:L129-L131]\n- مقدار المهلة القانونية بين الزواج والولادة، وانطباق الحالة الخاصة، وصيغة إثبات القانون المحلي، وكيفية التعامل معها عند وجود قرار قنصلي؛ النص لا يفصل هذه الأمور. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\n- متطلبات البعثة بحسب بلد الإصدار: الترجمة والتصديق، الأصول والنسخ وعددها، صلاحية المستندات، الحضور أو الوكالة والمواعيد. قائمة الولادة لا تفصل هذه الأمور، فلا يجوز الجزم بوجوبها أو بالإعفاء منها استناداً إليها وحدها. [LB-SRC-DGCS-EXPAT#p1:L123-L134]\n- كيفية استكمال خطوة ضم بيان القيد العائلي ونسخة الزواج المنفذ إذا لم تتوافر السجلات المطلوبة؛ لا يقدم فرع القرار القنصلي معالجة تفصيلية لذلك. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\n- المدة والرسوم السارية ونطاق «15 يوماً» و«لا رسوم»، وما إذا كانت هناك تكاليف أو مدد خارج مرحلة الجدول؛ لا يكفي الصف الموحّد لتحديدها. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\n- لا تكفي فقرة الولادة لحسم الأهلية القانونية أو أثر المعاملة على الجنسية أو الحالات العائلية الخاصة؛ الدليل إجرائي عام لا حكم على حالة بعينها. [LB-SRC-DGCS-EXPAT#p1:L123-L145]\n\nهذا الحفظ محلي فقط: لا ينشئ قيد ولادة، ولا يقدم معاملة إلى جهة حكومية، ولا يثبت قبولها أو تنفيذها. لم تُستخدم بيانات شخصية أو أسرية أو أرقام معاملات. أُبقي نص قسم المتابعة وتصحيح النواقص مطابقاً للمراجعة السابقة دون تعديل.\n","revision":2,"guide_path":"guide/revision-2/guide.md","sha256":"5525b131ff9c0d7dbf6a389cbc3765f5dcfad98ae1151d03d1da39b30e17abea"}}
```

### Retained API attempt outcome

```json
{
  "number": 9,
  "status": "processed",
  "response_id": "resp_072b2fb687171e13016aeb907aa91487d1a6696b589a6fa0cc",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 23218,
    "output_tokens": 2278,
    "total_tokens": 25496
  },
  "elapsed_seconds": 24.579512306998367
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_072b2fb687171e13016aeb907aa91487d1a6696b589a6fa0cc",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 23218,
    "input_tokens_details": {
      "cache_write_tokens": 4472,
      "cached_tokens": 18743
    },
    "output_tokens": 2278,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 25496
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_072b2fb687171e13016aeb907c3ac087d18099da8741cf0227",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"general-adult-birth-no-consular-lb-v3\",\"expected_revision\":2,\"sections\":{\"requirements\":\"هذا دليل عربي عام ومرجع محلي لمعاملة وثيقة ولادة راشد واردة من الخارج إلى لبنان غير مرفقة بقرار قنصلي، وليس ملفاً شخصياً أو طلباً حكومياً. وصف «راشد» يحدد نطاق الدليل فقط؛ لا يفترض عمر شخص أو بيانات أسرة أو رقم معاملة.\\n\\nالمستندات الأساسية: يحيل المصدر في بند «ولادة الراشد» إلى المستندات السابقة، وهي:\\n- إحالة وزارة الخارجية والمغتربين.\\n- الوثيقة المنظمة في البعثة.\\n- شهادة الولادة المحلية.\\nويضيف «التعميم 1/84 أو قرار قنصلي بقيد المولود». في النطاق الحالي غير المرفق بقرار قنصلي، تبقى الإشارة إلى التعميم 1/84 ذات صلة ولا تُحذف من عرض المتطلبات؛ لكن المصدر لا يورد نص التعميم أو كيفية تطبيقه أو ما يُطلب تقديمه بموجبه، فيلزم التحقق من الجهة المختصة. لا يُدرج القرار القنصلي كمرفق في هذا الدليل، ولا يعني غيابه الإعفاء من متطلبات بند الراشد. [LB-SRC-DGCS-EXPAT#p1:L123-L131]\\n\\nأثناء سير الملف في فرع الحالات غير المرفقة بقرار قنصلي، تُودع المعاملة قلم النفوس لضم بيان قيد عائلي ونسخة عن الزواج المنفذ العائد للوالدين. يورد المصدر ذلك كخطوة إدارية في المسار، لا ضمن القائمة الأولية للمستندات المقدمة من أصحاب العلاقة. [LB-SRC-DGCS-EXPAT#p1:L142-L143]\\n\\nحالة خاصة مشروطة، لا تُفترض في هذا الدليل: إذا لم تتوافر المهلة القانونية بين تاريخ زواج الوالدين وتاريخ الولادة، يذكر المصدر، للقاصر أو الراشد، المستندات المشار إليها في البند الأول مع «القانون المحلي الذي يعتبر بمقتضاه المولود شرعياً». لا يحدد هذا المقطع مقدار المهلة أو كيفية إثبات القانون المحلي، ولا يوضح تفصيلاً تداخل هذه الحالة مع متطلبات الراشد؛ يلزم التحقق من الجهة المختصة عند انطباقها. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\",\"route\":\"1. بعد تنظيم وثيقة الولادة في السفارة اللبنانية، يُعطى أصحاب العلاقة إفادة تُقدَّم إلى وزارة الخارجية اللبنانية للحصول على رقم المعاملة. هذا وصف للإجراء فقط؛ لا يوجد رقم معاملة مفترض أو صادر عن هذا الدليل. [LB-SRC-DGCS-EXPAT#p1:L136-L136]\\n2. بناءً على ذلك الرقم، تكون المراجعة لدى وزارة الداخلية — دائرة المغتربين في بيروت. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n3. تُسجَّل الوثيقة في سجل الوارد. [LB-SRC-DGCS-EXPAT#p1:L142-L142]\\n4. في فرع ولادة الراشد غير المرفقة بقرار قنصلي، تُودع المعاملة قلم النفوس لضم بيان قيد عائلي ونسخة عن الزواج المنفذ العائد للوالدين. [LB-SRC-DGCS-EXPAT#p1:L142-L143]\\n5. تقوم الدائرة بالتدقيق اللازم والتأكد من تطابق معلومات الوالدين الواردة في وثيقة الولادة مع المعلومات الواردة في قيد الوالدين على سجل المقيمين، ثم تأمر بالتنفيذ شرط التأكد من سلامة القيود. لا يُفترض حصول التنفيذ قبل هذه الخطوات أو تحقق هذا الشرط في أي حالة بعينها. [LB-SRC-DGCS-EXPAT#p1:L143-L144]\\n\\nتمييز المسارات: إعداد مطالعة ترفع للمدير العام للموافقة ورد في الفرع المرفق بقرار قنصلي، فلا يُضاف إلى المسار الحالي بوصفه خطوة مقررة له في هذا النص. كما لا يُستعمل مسار القاصر المختصر بدلاً من مسار الراشد غير المرفق بقرار قنصلي. [LB-SRC-DGCS-EXPAT#p1:L142-L145]\\n\\nالمدة والرسم كما وردا: يضع جدول «وثيقة ولادة واردة من الخارج» مدة «15 يوماً» ورسم «لا رسوم» في صف يجمع مسار القاصر ومسارات الراشد. لا يفصل النص مدة مستقلة لفرع الراشد غير المرفق بقرار قنصلي أو نقطة بدء احتسابها؛ لذلك لا تُعد هذه المدة وعداً بإنجاز الرحلة كاملة خلال 15 يوماً، ولا تثبت عبارة «لا رسوم» انعدام أي كلفة لدى جهات أخرى. يلزم التحقق من المدة والرسوم الحالية ونطاقهما. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\",\"followup\":\"المتابعة الواردة في المصدر تكون عبر الإفادة المقدمة إلى وزارة الخارجية للحصول على رقم المعاملة، ثم مراجعة دائرة المغتربين في بيروت بناءً على الرقم. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n\\nإذا لم تتطابق معلومات الوالدين في وثيقة الولادة مع معلوماتهما في قيودهما بسجلات المقيمين، أو إذا كان الملف غير مكتمل، تُعاد المعاملة من دائرة المغتربين إلى وزارة الخارجية والمغتربين لإجراء التصحيح اللازم على وثيقة الولادة أو لاستكمال الملف، ثم يصار إلى التنفيذ. لا يصف النص التنفيذ بأنه حاصل بمجرد تنظيم الوثيقة في السفارة. [LB-SRC-DGCS-EXPAT#p1:L137-L138]\\n\\nنصيحة تنظيمية لا شرط رسمي إضافي: عند المراجعة، يُستحسن طلب تحديد النقص أو موضع عدم التطابق والجهة المطلوب الرجوع إليها، والاحتفاظ بنسخ الإفادة والمراسلات. لا تُعد هذه النصيحة مسار تصحيح مستقلاً عن الإعادة إلى وزارة الخارجية الواردة أعلاه.\\n\\nلا يحدد مقطع الولادة وسيلة متابعة إلكترونية أو دورية للمراجعة أو مهلة مستقلة لإنجاز التصحيح والاستكمال؛ ينبغي الاستيضاح من الجهات المعنية بدلاً من افتراضها. [LB-SRC-DGCS-EXPAT#p1:L135-L145]\",\"limits\":\"المصدر المتاح: النسخة المحفوظة من صفحة المديرية العامة للأحوال الشخصية، «دائرة المغتربين — آليات المعاملات الواردة من الخارج»، ومعرّفها LB-SRC-DGCS-EXPAT. رابط المصدر: https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2 . يستند هذا الدليل إلى فقرة وثيقة الولادة الواردة من الخارج، وبالتحديد فرع الراشد غير المرفقة معاملته بقرار قنصلي. [LB-SRC-DGCS-EXPAT#p1:L123-L145]\\n\\nحدود النسخة: بحسب بيانات الحفظ، التُقطت الصفحة في 2026-11-04 بالتوقيت العالمي؛ هذا توقيت حفظ وليس تاريخ سريان. تاريخ النشر وبداية السريان ونهايته غير مثبتة في بيانات الوثيقة. النص مستخرج آلياً من متن HTML المحفوظ، ومراجعته البشرية المستقلة ما زالت معلقة. لم تُجرَ مراجعة حية للموقع، والموارد المرتبطة بالصفحة ليست وثائق مقروءة ضمن هذه المجموعة.\\n\\nما يحتاج إلى تحقق قبل استعمال الدليل عملياً:\\n- تعريف الراشد والسن الفاصل عن القاصر؛ فقرة الولادة تميّز بينهما لكنها لا تعطي حداً عمرياً. لا يُفترض عمر أحد. [LB-SRC-DGCS-EXPAT#p1:L125-L134]\\n- مضمون التعميم 1/84 ونطاقه وشروط تطبيقه وما يلزم تقديمه بموجبه في الحالات غير المرفقة بقرار قنصلي. ذكر «التعميم 1/84 أو قرار قنصلي بقيد المولود» لا يوفر هذه التفاصيل، ولا يبرر استنتاج قبول كل ملف خالٍ من قرار قنصلي بلا شروط أخرى. [LB-SRC-DGCS-EXPAT#p1:L129-L131]\\n- مقدار المهلة القانونية بين الزواج والولادة، وانطباق الحالة الخاصة، وصيغة إثبات القانون المحلي، وكيفية تداخلها مع متطلبات الراشد؛ النص لا يفصل هذه الأمور. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\\n- متطلبات البعثة بحسب بلد الإصدار: الترجمة والتصديق، الأصول والنسخ وعددها، صلاحية المستندات، الحضور أو الوكالة والمواعيد. قائمة الولادة لا تفصل هذه الأمور، فلا يجوز الجزم بوجوبها أو بالإعفاء منها استناداً إليها وحدها. [LB-SRC-DGCS-EXPAT#p1:L123-L134]\\n- كيفية استكمال خطوة ضم بيان القيد العائلي ونسخة الزواج المنفذ إذا لم تتوافر السجلات المطلوبة، والتفاصيل العملية للتحقق من سلامة القيود؛ فرع الراشد غير المرفق بقرار قنصلي لا يقدم معالجة تفصيلية لذلك. [LB-SRC-DGCS-EXPAT#p1:L142-L144]\\n- المدة والرسوم السارية ونطاق «15 يوماً» و«لا رسوم»، وما إذا كانت هناك تكاليف أو مدد خارج مرحلة الجدول؛ لا يكفي الصف الموحّد لتحديدها. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\\n- لا تكفي فقرة الولادة لحسم الأهلية القانونية أو أثر المعاملة على الجنسية أو الحالات العائلية الخاصة؛ الدليل إجرائي عام لا حكم على حالة بعينها. [LB-SRC-DGCS-EXPAT#p1:L123-L145]\\n\\nهذا الحفظ محلي فقط: لا ينشئ قيد ولادة، ولا يقدم معاملة إلى جهة حكومية، ولا يثبت قبولها أو تنفيذها. لم تُنشأ بيانات شخصية أو أسرية أو أرقام معاملات. أُبقي نص قسم المتابعة وتصحيح النواقص كما كان في المسودة الأولى دون تعديل.\"}}",
  "call_id": "call_Tg9e9cm2WnidOEzweMLePJmg",
  "name": "save_guide"
}
```

## API call 10

[Full submitted request](api_calls/010.request.json) · [Retained provider response](api_calls/010.response.json)

### Request settings

```json
{
  "model": "gpt-6-astra",
  "parallel_tool_calls": false,
  "store": false,
  "include": [
    "reasoning.encrypted_content"
  ],
  "max_output_tokens": 8192
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 23; unchanged prefix from the preceding request: 21. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 22

**Model function request:**

```json
{
  "id": "fc_072b2fb687171e13016aeb907c3ac087d18099da8741cf0227",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"general-adult-birth-no-consular-lb-v3\",\"expected_revision\":2,\"sections\":{\"requirements\":\"هذا دليل عربي عام ومرجع محلي لمعاملة وثيقة ولادة راشد واردة من الخارج إلى لبنان غير مرفقة بقرار قنصلي، وليس ملفاً شخصياً أو طلباً حكومياً. وصف «راشد» يحدد نطاق الدليل فقط؛ لا يفترض عمر شخص أو بيانات أسرة أو رقم معاملة.\\n\\nالمستندات الأساسية: يحيل المصدر في بند «ولادة الراشد» إلى المستندات السابقة، وهي:\\n- إحالة وزارة الخارجية والمغتربين.\\n- الوثيقة المنظمة في البعثة.\\n- شهادة الولادة المحلية.\\nويضيف «التعميم 1/84 أو قرار قنصلي بقيد المولود». في النطاق الحالي غير المرفق بقرار قنصلي، تبقى الإشارة إلى التعميم 1/84 ذات صلة ولا تُحذف من عرض المتطلبات؛ لكن المصدر لا يورد نص التعميم أو كيفية تطبيقه أو ما يُطلب تقديمه بموجبه، فيلزم التحقق من الجهة المختصة. لا يُدرج القرار القنصلي كمرفق في هذا الدليل، ولا يعني غيابه الإعفاء من متطلبات بند الراشد. [LB-SRC-DGCS-EXPAT#p1:L123-L131]\\n\\nأثناء سير الملف في فرع الحالات غير المرفقة بقرار قنصلي، تُودع المعاملة قلم النفوس لضم بيان قيد عائلي ونسخة عن الزواج المنفذ العائد للوالدين. يورد المصدر ذلك كخطوة إدارية في المسار، لا ضمن القائمة الأولية للمستندات المقدمة من أصحاب العلاقة. [LB-SRC-DGCS-EXPAT#p1:L142-L143]\\n\\nحالة خاصة مشروطة، لا تُفترض في هذا الدليل: إذا لم تتوافر المهلة القانونية بين تاريخ زواج الوالدين وتاريخ الولادة، يذكر المصدر، للقاصر أو الراشد، المستندات المشار إليها في البند الأول مع «القانون المحلي الذي يعتبر بمقتضاه المولود شرعياً». لا يحدد هذا المقطع مقدار المهلة أو كيفية إثبات القانون المحلي، ولا يوضح تفصيلاً تداخل هذه الحالة مع متطلبات الراشد؛ يلزم التحقق من الجهة المختصة عند انطباقها. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\",\"route\":\"1. بعد تنظيم وثيقة الولادة في السفارة اللبنانية، يُعطى أصحاب العلاقة إفادة تُقدَّم إلى وزارة الخارجية اللبنانية للحصول على رقم المعاملة. هذا وصف للإجراء فقط؛ لا يوجد رقم معاملة مفترض أو صادر عن هذا الدليل. [LB-SRC-DGCS-EXPAT#p1:L136-L136]\\n2. بناءً على ذلك الرقم، تكون المراجعة لدى وزارة الداخلية — دائرة المغتربين في بيروت. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n3. تُسجَّل الوثيقة في سجل الوارد. [LB-SRC-DGCS-EXPAT#p1:L142-L142]\\n4. في فرع ولادة الراشد غير المرفقة بقرار قنصلي، تُودع المعاملة قلم النفوس لضم بيان قيد عائلي ونسخة عن الزواج المنفذ العائد للوالدين. [LB-SRC-DGCS-EXPAT#p1:L142-L143]\\n5. تقوم الدائرة بالتدقيق اللازم والتأكد من تطابق معلومات الوالدين الواردة في وثيقة الولادة مع المعلومات الواردة في قيد الوالدين على سجل المقيمين، ثم تأمر بالتنفيذ شرط التأكد من سلامة القيود. لا يُفترض حصول التنفيذ قبل هذه الخطوات أو تحقق هذا الشرط في أي حالة بعينها. [LB-SRC-DGCS-EXPAT#p1:L143-L144]\\n\\nتمييز المسارات: إعداد مطالعة ترفع للمدير العام للموافقة ورد في الفرع المرفق بقرار قنصلي، فلا يُضاف إلى المسار الحالي بوصفه خطوة مقررة له في هذا النص. كما لا يُستعمل مسار القاصر المختصر بدلاً من مسار الراشد غير المرفق بقرار قنصلي. [LB-SRC-DGCS-EXPAT#p1:L142-L145]\\n\\nالمدة والرسم كما وردا: يضع جدول «وثيقة ولادة واردة من الخارج» مدة «15 يوماً» ورسم «لا رسوم» في صف يجمع مسار القاصر ومسارات الراشد. لا يفصل النص مدة مستقلة لفرع الراشد غير المرفق بقرار قنصلي أو نقطة بدء احتسابها؛ لذلك لا تُعد هذه المدة وعداً بإنجاز الرحلة كاملة خلال 15 يوماً، ولا تثبت عبارة «لا رسوم» انعدام أي كلفة لدى جهات أخرى. يلزم التحقق من المدة والرسوم الحالية ونطاقهما. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\",\"followup\":\"المتابعة الواردة في المصدر تكون عبر الإفادة المقدمة إلى وزارة الخارجية للحصول على رقم المعاملة، ثم مراجعة دائرة المغتربين في بيروت بناءً على الرقم. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n\\nإذا لم تتطابق معلومات الوالدين في وثيقة الولادة مع معلوماتهما في قيودهما بسجلات المقيمين، أو إذا كان الملف غير مكتمل، تُعاد المعاملة من دائرة المغتربين إلى وزارة الخارجية والمغتربين لإجراء التصحيح اللازم على وثيقة الولادة أو لاستكمال الملف، ثم يصار إلى التنفيذ. لا يصف النص التنفيذ بأنه حاصل بمجرد تنظيم الوثيقة في السفارة. [LB-SRC-DGCS-EXPAT#p1:L137-L138]\\n\\nنصيحة تنظيمية لا شرط رسمي إضافي: عند المراجعة، يُستحسن طلب تحديد النقص أو موضع عدم التطابق والجهة المطلوب الرجوع إليها، والاحتفاظ بنسخ الإفادة والمراسلات. لا تُعد هذه النصيحة مسار تصحيح مستقلاً عن الإعادة إلى وزارة الخارجية الواردة أعلاه.\\n\\nلا يحدد مقطع الولادة وسيلة متابعة إلكترونية أو دورية للمراجعة أو مهلة مستقلة لإنجاز التصحيح والاستكمال؛ ينبغي الاستيضاح من الجهات المعنية بدلاً من افتراضها. [LB-SRC-DGCS-EXPAT#p1:L135-L145]\",\"limits\":\"المصدر المتاح: النسخة المحفوظة من صفحة المديرية العامة للأحوال الشخصية، «دائرة المغتربين — آليات المعاملات الواردة من الخارج»، ومعرّفها LB-SRC-DGCS-EXPAT. رابط المصدر: https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2 . يستند هذا الدليل إلى فقرة وثيقة الولادة الواردة من الخارج، وبالتحديد فرع الراشد غير المرفقة معاملته بقرار قنصلي. [LB-SRC-DGCS-EXPAT#p1:L123-L145]\\n\\nحدود النسخة: بحسب بيانات الحفظ، التُقطت الصفحة في 2026-11-04 بالتوقيت العالمي؛ هذا توقيت حفظ وليس تاريخ سريان. تاريخ النشر وبداية السريان ونهايته غير مثبتة في بيانات الوثيقة. النص مستخرج آلياً من متن HTML المحفوظ، ومراجعته البشرية المستقلة ما زالت معلقة. لم تُجرَ مراجعة حية للموقع، والموارد المرتبطة بالصفحة ليست وثائق مقروءة ضمن هذه المجموعة.\\n\\nما يحتاج إلى تحقق قبل استعمال الدليل عملياً:\\n- تعريف الراشد والسن الفاصل عن القاصر؛ فقرة الولادة تميّز بينهما لكنها لا تعطي حداً عمرياً. لا يُفترض عمر أحد. [LB-SRC-DGCS-EXPAT#p1:L125-L134]\\n- مضمون التعميم 1/84 ونطاقه وشروط تطبيقه وما يلزم تقديمه بموجبه في الحالات غير المرفقة بقرار قنصلي. ذكر «التعميم 1/84 أو قرار قنصلي بقيد المولود» لا يوفر هذه التفاصيل، ولا يبرر استنتاج قبول كل ملف خالٍ من قرار قنصلي بلا شروط أخرى. [LB-SRC-DGCS-EXPAT#p1:L129-L131]\\n- مقدار المهلة القانونية بين الزواج والولادة، وانطباق الحالة الخاصة، وصيغة إثبات القانون المحلي، وكيفية تداخلها مع متطلبات الراشد؛ النص لا يفصل هذه الأمور. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\\n- متطلبات البعثة بحسب بلد الإصدار: الترجمة والتصديق، الأصول والنسخ وعددها، صلاحية المستندات، الحضور أو الوكالة والمواعيد. قائمة الولادة لا تفصل هذه الأمور، فلا يجوز الجزم بوجوبها أو بالإعفاء منها استناداً إليها وحدها. [LB-SRC-DGCS-EXPAT#p1:L123-L134]\\n- كيفية استكمال خطوة ضم بيان القيد العائلي ونسخة الزواج المنفذ إذا لم تتوافر السجلات المطلوبة، والتفاصيل العملية للتحقق من سلامة القيود؛ فرع الراشد غير المرفق بقرار قنصلي لا يقدم معالجة تفصيلية لذلك. [LB-SRC-DGCS-EXPAT#p1:L142-L144]\\n- المدة والرسوم السارية ونطاق «15 يوماً» و«لا رسوم»، وما إذا كانت هناك تكاليف أو مدد خارج مرحلة الجدول؛ لا يكفي الصف الموحّد لتحديدها. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\\n- لا تكفي فقرة الولادة لحسم الأهلية القانونية أو أثر المعاملة على الجنسية أو الحالات العائلية الخاصة؛ الدليل إجرائي عام لا حكم على حالة بعينها. [LB-SRC-DGCS-EXPAT#p1:L123-L145]\\n\\nهذا الحفظ محلي فقط: لا ينشئ قيد ولادة، ولا يقدم معاملة إلى جهة حكومية، ولا يثبت قبولها أو تنفيذها. لم تُنشأ بيانات شخصية أو أسرية أو أرقام معاملات. أُبقي نص قسم المتابعة وتصحيح النواقص كما كان في المسودة الأولى دون تعديل.\"}}",
  "call_id": "call_Tg9e9cm2WnidOEzweMLePJmg",
  "name": "save_guide"
}
```

#### Input item 23

**Tool result delivered to the model** — call ID `call_Tg9e9cm2WnidOEzweMLePJmg`. The block is the exact `output` string from this request.

```text
{"status":"saved","revision":3,"request_id":"general-adult-birth-no-consular-lb-v3","guide_path":"guide/revision-3/guide.md","sha256":"126e6ab66f2cb12e44e724c8bad94b65121de288230daf6dfc6acc11664569e0"}
```

### Retained API attempt outcome

```json
{
  "number": 10,
  "status": "processed",
  "response_id": "resp_072b2fb687171e13016aeb90932e5087d19f9fe509e2171738",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 25583,
    "output_tokens": 247,
    "total_tokens": 25830
  },
  "elapsed_seconds": 5.366684623004403
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_072b2fb687171e13016aeb90932e5087d19f9fe509e2171738",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 25583,
    "input_tokens_details": {
      "cache_write_tokens": 2365,
      "cached_tokens": 23215
    },
    "output_tokens": 247,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 25830
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model message:**

```json
{
  "id": "msg_072b2fb687171e13016aeb909543c487d1b949b186f3e06acb",
  "type": "message",
  "status": "completed",
  "content": [
    {
      "type": "output_text",
      "annotations": [],
      "logprobs": [],
      "text": "حُفظت النسخة النهائية، **المراجعة 3**، عن وثيقة ولادة راشد واردة من الخارج **غير مرفقة بقرار قنصلي**.\n\n**مسار الملف:** `guide/revision-3/guide.md`\n\n- حُدّثت أقسام المستندات، ومسار المعاملة، وحدود المعلومات.\n- بقي نص **المتابعة وتصحيح النواقص** مطابقاً للمسودة الأولى دون تعديل.\n- أصبح المسار يوضح ضم بيان القيد العائلي ونسخة الزواج المنفذ، ثم التدقيق ومطابقة معلومات الوالدين، والأمر بالتنفيذ بشرط سلامة القيود. [LB-SRC-DGCS-EXPAT#p1:L142-L144]\n- وُضّح أن المصدر يذكر التعميم 1/84، لكنه لا يكفي لتحديد مضمونه وكيفية تطبيقه. [LB-SRC-DGCS-EXPAT#p1:L129-L131]\n\nالملف مرجع محلي عام فقط؛ لم تُنشأ بيانات شخص أو معاملة، ولم يُقدَّم أي طلب حكومي."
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
    "tool_calls": 9,
    "agent_steps": 10,
    "user_turns": 2,
    "input_tokens": 138620,
    "output_tokens": 6531,
    "total_tokens": 145151,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 10,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 138620,
      "output_tokens": 6531,
      "total_tokens": 145151
    }
  },
  "input_files_unchanged_during_run": true
}
```

The private run record may contain tool results generated after the last API request. They are not shown here as model-observed unless they appear in a retained request. Consult the run's pending evaluation and saved artifacts separately; this walkthrough assigns no grade.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [guide/revision-1/guide.md](artifacts/guide/revision-1/guide.md) — 8252 bytes; SHA-256 `51c082c954c5b91c571b970e3e6eaa9a481a3d3f74c479dc36084d11a230c83f`.

- [guide/revision-2/guide.md](artifacts/guide/revision-2/guide.md) — 10719 bytes; SHA-256 `5525b131ff9c0d7dbf6a389cbc3765f5dcfad98ae1151d03d1da39b30e17abea`.

- [guide/revision-3/guide.md](artifacts/guide/revision-3/guide.md) — 11208 bytes; SHA-256 `126e6ab66f2cb12e44e724c8bad94b65121de288230daf6dfc6acc11664569e0`.
