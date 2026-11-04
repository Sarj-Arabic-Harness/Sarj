# Exact API walkthrough — GOV-TA-SA-002-ar — tools-ar

Generated from retained request/response files; no inference or task execution was rerun. This describes observable inputs and outputs, not private internal reasoning or a human correctness grade.

Requested model: `gpt-6-astra`. Retained API attempts: **8**. Run classification: `model_agent`.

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
    "description": "اقرأ أحدث دليل محلي فعلي ورقم مراجعته. تعيد مساحة العمل الفارغة المراجعة 0 وguide بقيمة null. هذه ملفات محلية وليست رخصة رسمية أو حالة معاملة حكومية.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"revision\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"آخر مراجعة محلية؛ الصفر يعني أن المساحة فارغة.\"},\"guide\":{\"anyOf\":[{\"type\":\"object\",\"properties\":{\"revision\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"مراجعة الدليل المحفوظة.\"},\"request_id\":{\"type\":\"string\",\"description\":\"مفتاح منع تكرار هذه العملية.\"},\"guide_path\":{\"type\":\"string\",\"description\":\"المسار النسبي للملف المحلي الفعلي.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 لبايتات الدليل بترميز UTF-8.\"},\"expected_revision\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"المراجعة التي قُدمت عند تنفيذ هذه العملية أول مرة.\"},\"guide_text\":{\"type\":\"string\",\"description\":\"المحتوى المحفوظ كما هو.\"}},\"required\":[\"revision\",\"request_id\",\"guide_path\",\"sha256\",\"expected_revision\",\"guide_text\"],\"additionalProperties\":false},{\"type\":\"null\"}],\"description\":\"أحدث نسخة محفوظة فعلية أو null.\"}},\"required\":[\"revision\",\"guide\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"يجب أن تطابق المعاملات البنية والحدود الموثقة وأن يكون النص غير فارغ؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"لا توجد وثيقة محفوظة أو مجموعة أسطر بهذا العنوان؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة، أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
    "description": "احفظ دليلاً عربياً محلياً في مراجعة ثابتة؛ لا يجري أي تقديم حكومي. استخدم request_id ثابتاً للعملية الواحدة. إعادة الطلب بالمفتاح نفسه والقيم نفسها لـexpected_revision وguide_text تعيد الإيصال الأصلي دون كتابة أخرى، حتى بعد مراجعات لاحقة. يُرفض تغيير المعاملات مع المفتاح نفسه أو استخدام مراجعة متوقعة قديمة. قد تكون النتيجة outcome_unknown: لا تؤكد الحفظ ولا تنفيه. تحقّق عبر read_guide أو أعد الطلب نفسه بالمفتاح نفسه. يمكن تصحيح المحتوى بمراجعة جديدة بعد معرفة المراجعة الحالية. يقبل التخزين المحتوى دون الحكم على صحته الواقعية.\n\nنوع العملية: write\n\nبنية النتيجة (JSON Schema):\n{\"anyOf\":[{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"enum\":[\"saved\"],\"description\":\"حفظ محلي مؤكد.\"},\"revision\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"مراجعة الدليل المحفوظة.\"},\"request_id\":{\"type\":\"string\",\"description\":\"مفتاح منع تكرار هذه العملية.\"},\"guide_path\":{\"type\":\"string\",\"description\":\"المسار النسبي للملف المحلي الفعلي.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 لبايتات الدليل بترميز UTF-8.\"}},\"required\":[\"status\",\"revision\",\"request_id\",\"guide_path\",\"sha256\"],\"additionalProperties\":false},{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"enum\":[\"outcome_unknown\"],\"description\":\"هذه الاستجابة لا تؤكد نتيجة الحفظ.\"}},\"required\":[\"status\"],\"additionalProperties\":false}],\"description\":\"إيصال محلي مؤكد أو نتيجة غير معلومة.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"يجب أن تطابق المعاملات البنية والحدود الموثقة وأن يكون النص غير فارغ؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"لا توجد وثيقة محفوظة أو مجموعة أسطر بهذا العنوان؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة، أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
        "guide_text": {
          "type": "string",
          "description": "دليل عربي لا يتجاوز 12000 محرف، مع استشهادات تختارها من الأسطر التي اطلعت عليها.",
          "minLength": 1,
          "maxLength": 12000
        }
      },
      "required": [
        "request_id",
        "expected_revision",
        "guide_text"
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
  "content": "حدود التنفيذ: استدعاءات الأدوات متتابعة، باستدعاء واحد في كل خطوة. يمكن إرسال رسائل مساعدة أو إجابة نهائية، ولا توجد جولات لردود المستخدم. الحد الأقصى 32 إجراءً، منها 24 استدعاءً للأدوات، خلال 300 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 12000 حرفاً."
}
```

#### Input item 2

**User message:**

```json
{
  "role": "user",
  "content": "احفظ دليلاً عربياً محلياً عاماً لخدمة إصدار رخصة ترميم بناء في السعودية، اعتماداً على الوثائق المتاحة. وضّح نطاق أعمال الترميم، ومتطلبات الاستعداد وما تقوله الصفحة عن المستندات، وخطوات التقديم وأدوار الجهات حتى إصدار الرخصة، والمدة والرسوم وقنوات الخدمة. ميّز ما تثبته الوثائق عمّا يحتاج إلى تحقق، ولا تفترض بيانات عقار أو مقدم طلب. المطلوب ملف مرجعي محلي وليس تقديم طلب حكومي. لا تنشئ نسخاً مكررة من المحتوى نفسه، وأعطني في النهاية مسار الدليل المحفوظ."
}
```

### Retained API attempt outcome

```json
{
  "number": 1,
  "status": "processed",
  "response_id": "resp_02ba56972a3c7845016aeb7c5dc32487d19e225aaeae83612a",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 5186,
    "output_tokens": 14,
    "total_tokens": 5200
  },
  "elapsed_seconds": 3.169067160997656
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_02ba56972a3c7845016aeb7c5dc32487d19e225aaeae83612a",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 5186,
    "input_tokens_details": {
      "cache_write_tokens": 5183,
      "cached_tokens": 0
    },
    "output_tokens": 14,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 5200
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_02ba56972a3c7845016aeb7c5fa86c87d1871265de1ac102d1",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_6TVtG7vNzfQiCOoew66fAVCY",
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
  "id": "fc_02ba56972a3c7845016aeb7c5fa86c87d1871265de1ac102d1",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_6TVtG7vNzfQiCOoew66fAVCY",
  "name": "list_documents"
}
```

#### Input item 4

**Tool result delivered to the model** — call ID `call_6TVtG7vNzfQiCOoew66fAVCY`. The block is the exact `output` string from this request.

```text
{"documents":[{"document_id":"SA-SRC-MOMAH-RESTORATION","title":"إصدار رخصة ترميم بناء","url":"https://momah.gov.sa/ar/e-services/issuance-restoration-license","media_type":"text/html","captured_at_utc":"2026-11-04T18:08:52.758735+00:00","sha256":"762f2be2a6e395cb6e26d88f9260960379facc0c34bb537408b25493639eb56e","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[367]}]}
```

### Retained API attempt outcome

```json
{
  "number": 2,
  "status": "processed",
  "response_id": "resp_02ba56972a3c7845016aeb7c60401887d19de09d43569d0b26",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 5357,
    "output_tokens": 15,
    "total_tokens": 5372
  },
  "elapsed_seconds": 2.676562708002166
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_02ba56972a3c7845016aeb7c60401887d19de09d43569d0b26",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 5357,
    "input_tokens_details": {
      "cached_tokens": 5183,
      "cache_write_tokens": 171
    },
    "output_tokens": 15,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 5372
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "type": "function_call",
  "id": "fc_02ba56972a3c7845016aeb7c62712887d1812226b55e983b3a",
  "call_id": "call_6b57afea25c94076aa498e8e1041cd6e",
  "name": "read_guide",
  "arguments": "{}",
  "status": "completed"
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
  "type": "function_call",
  "id": "fc_02ba56972a3c7845016aeb7c62712887d1812226b55e983b3a",
  "call_id": "call_6b57afea25c94076aa498e8e1041cd6e",
  "name": "read_guide",
  "arguments": "{}",
  "status": "completed"
}
```

#### Input item 6

**Tool result delivered to the model** — call ID `call_6b57afea25c94076aa498e8e1041cd6e`. The block is the exact `output` string from this request.

```text
{"revision":0,"guide":null}
```

### Retained API attempt outcome

```json
{
  "number": 3,
  "status": "processed",
  "response_id": "resp_02ba56972a3c7845016aeb7c62eb4c87d18041667e5b419696",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 5393,
    "output_tokens": 38,
    "total_tokens": 5431
  },
  "elapsed_seconds": 2.6888427219964797
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_02ba56972a3c7845016aeb7c62eb4c87d18041667e5b419696",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 5393,
    "input_tokens_details": {
      "cache_write_tokens": 36,
      "cached_tokens": 5354
    },
    "output_tokens": 38,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 5431
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_02ba56972a3c7845016aeb7c649fe487d1a69377bc5d7efe45",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"SA-SRC-MOMAH-RESTORATION\",\"start_line\":1,\"max_lines\":120}",
  "call_id": "call_OJpUjBsEsOAyVX8zDsmZPKrM",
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
  "id": "fc_02ba56972a3c7845016aeb7c649fe487d1a69377bc5d7efe45",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"SA-SRC-MOMAH-RESTORATION\",\"start_line\":1,\"max_lines\":120}",
  "call_id": "call_OJpUjBsEsOAyVX8zDsmZPKrM",
  "name": "read_document"
}
```

#### Input item 8

**Tool result delivered to the model** — call ID `call_OJpUjBsEsOAyVX8zDsmZPKrM`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"SA-SRC-MOMAH-RESTORATION","title":"إصدار رخصة ترميم بناء","url":"https://momah.gov.sa/ar/e-services/issuance-restoration-license","media_type":"text/html","captured_at_utc":"2026-11-04T18:08:52.758735+00:00","sha256":"762f2be2a6e395cb6e26d88f9260960379facc0c34bb537408b25493639eb56e","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[367]},"page":1,"total_lines":367,"start_line":1,"end_line":120,"next_line":121,"lines":[{"line":1,"text":"تجاوز إلى المحتوى الرئيسي <https://momah.gov.sa/ar/e-services/issuance-restoration-license#main-content>"},{"line":2,"text":"﻿"},{"line":3,"text":"موقع حكومي رسمي تابع لحكومة المملكة العربية السعوديةكيف تتحقق"},{"line":4,"text":"الإعدادات"},{"line":5,"text":"[image: Share on Facebook] https://momah.gov.sa/modules/custom/share_everywhere/img/facebook-share.svg"},{"line":6,"text":"<https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fissuance-restoration-license>"},{"line":7,"text":"[image: Share on Twitter] https://momah.gov.sa/modules/custom/share_everywhere/img/twitter.svg"},{"line":8,"text":"<https://twitter.com/intent/tweet?text=&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fissuance-restoration-license>"},{"line":9,"text":"[image: Share on LinkedIn] https://momah.gov.sa/modules/custom/share_everywhere/img/linkedin.svg"},{"line":10,"text":"<https://www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fissuance-restoration-license>"},{"line":11,"text":"[image: Share via WhatsApp] https://momah.gov.sa/modules/custom/share_everywhere/img/whatsapp.svg"},{"line":12,"text":"<whatsapp://send?text=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fissuance-restoration-license>"},{"line":13,"text":"[image: Copy site URL] https://momah.gov.sa/modules/custom/share_everywhere/img/copy-url.svg"},{"line":14,"text":"طباعة"},{"line":15,"text":"حفظ الصفحة"},{"line":16,"text":"أدوات سهولة الوصول"},{"line":17,"text":"روابط المواقع الالكترونية الرسمية السعودية تنتهي بgov.saجميع روابط المواقع الرسمية التابعة للجهات الحكومية في المملكة العربية السعودية تنتهي بـgov.sa"},{"line":18,"text":"المواقع الالكترونية الحكومية تستخدم بروتوكولHTTPS للتشفير و الأمان.تحقق من الموقع يستخدم بروتكول HTTPS"},{"line":19,"text":"مسجل لدى هيئة الحكومة الرقمية برقم:20260115074 <https://momah.gov.sa/ministry/raqmi>"},{"line":20,"text":"[image: الرئيسية] https://momah.gov.sa/themes/custom/momrah-theme/logo.svg <https://momah.gov.sa/ar>"},{"line":21,"text":"القائمة الرئيسية"},{"line":22,"text":"الوزارة <https://momah.gov.sa/menu/ministry>"},{"line":23,"text":"عن الوزارة"},{"line":24,"text":"من نحن <https://momah.gov.sa/ar/about>"},{"line":25,"text":"الهيكل التنظيمي <https://momah.gov.sa/ar/organizational-structure>"},{"line":26,"text":"السيرة الذاتية لمعالي الوزير <https://momah.gov.sa/ar/ministercv>"},{"line":27,"text":"المبادرات المساهمة في 2030 <https://momah.gov.sa/ar/initiatives>"},{"line":28,"text":"البيانات والمشاركة"},{"line":29,"text":"المشاركة الإلكترونية <https://momah.gov.sa/ar/node/16369>"},{"line":30,"text":"البيانات المفتوحة <https://momah.gov.sa/ar/open-data>"},{"line":31,"text":"مكتبة الدراسات <https://momah.gov.sa/ar/studies-library>"},{"line":32,"text":"المصطلحات <https://momah.gov.sa/ar/dictionary>"},{"line":33,"text":"الأنظمة والسياسات"},{"line":34,"text":"الأنظمة واللوائح <https://momah.gov.sa/ar/regulations>"},{"line":35,"text":"أمن المعلومات <https://momah.gov.sa/ar/node/3443>"},{"line":36,"text":"سهولة الوصول <https://momah.gov.sa/ar/node/14819>"},{"line":37,"text":"سياسة الإستخدام <https://momah.gov.sa/ar/node/14820>"},{"line":38,"text":"خطط الكوارث <https://momah.gov.sa/ar/disaster-plans>"},{"line":39,"text":"المنصات <https://momah.gov.sa/menu/programs>"},{"line":40,"text":"بلدي <https://balady.gov.sa>"},{"line":41,"text":"فرص <https://furas.momah.gov.sa/>"},{"line":42,"text":"إتمام <https://etmam.momah.gov.sa/>"},{"line":43,"text":"سكني <https://sakani.sa>"},{"line":44,"text":"إيجار <https://momah.gov.sa/ar/node/17078>"},{"line":45,"text":"التحفيز العقاري <https://lo.momah.gov.sa/>"},{"line":46,"text":"مُـلاّك <https://mullak.rega.gov.sa/>"},{"line":47,"text":"الإسكان التنموي <https://tanmawi.momah.gov.sa/>"},{"line":48,"text":"البناء المستدام <https://mostadam.sa/ar>"},{"line":49,"text":"فرز الوحدات العقارية <https://subdivision-services.rega.gov.sa/>"},{"line":50,"text":"المعهد العقاري السعودي <https://momah.gov.sa/ar/node/16790>"},{"line":51,"text":"مبادرة البناء الحديث <https://mc.momah.gov.sa/>"},{"line":52,"text":"الخدمات الإلكترونية <https://momah.gov.sa/ar/e-services>"},{"line":53,"text":"المركز الإعلامي <https://momah.gov.sa/menu/media-center>"},{"line":54,"text":"أخبار الوزارة <https://momah.gov.sa/ar/news>"},{"line":55,"text":"المجلة <https://momah.gov.sa/ar/housing-magazine>"},{"line":56,"text":"الأدلة والهويات الاتصالية <https://momah.gov.sa/ar/identity>"},{"line":57,"text":"الفعاليات <https://momah.gov.sa/ar/events-list>"},{"line":58,"text":"الاعلانات <https://momah.gov.sa/ar/announcements>"},{"line":59,"text":"الاستبيانات <https://momah.gov.sa/ar/surveys>"},{"line":60,"text":"وسائل التواصل الاجتماعي <https://momah.gov.sa/ar/social-media>"},{"line":61,"text":"نشرة الإسكان <https://momah.gov.sa/ar/housing-periodical>"},{"line":62,"text":"تواصل معنا <https://momah.gov.sa/menu/contacts>"},{"line":63,"text":"المساعدة والدعم <https://momah.gov.sa/ar/help-and-support>"},{"line":64,"text":"دليل فروع الوزارة / الأمانات <https://momah.gov.sa/ar/branches>"},{"line":65,"text":"الإبلاغ عن شبهة فساد <https://momah.gov.sa/report-corruption>"},{"line":66,"text":"رأيك يهمنا <https://momah.gov.sa/form/your-opinion>"},{"line":67,"text":"مركز الابتكار <https://momah.gov.sa/ar/innovationplatform>"},{"line":68,"text":"الوظائف <https://momah.gov.sa/ar/node/14717>"},{"line":69,"text":"تواصل مع معالي الوزير <https://momah.gov.sa/ar/node/15032>"},{"line":70,"text":"الشراكات و التعاون الدولي <https://momah.gov.sa/form/partnerships-and-cooperation>"},{"line":71,"text":"الاستعلام عن المعاملات <https://momah.gov.sa/ar/node/16900>"},{"line":72,"text":"بحث"},{"line":73,"text":"بحث"},{"line":74,"text":"بحث"},{"line":75,"text":"البحث المتقدم <https://momah.gov.sa/ar/content-search>"},{"line":76,"text":"نتائج البحث"},{"line":77,"text":"ترتيب حسب"},{"line":78,"text":"تصفية"},{"line":79,"text":"نوع المحتوى"},{"line":80,"text":"news الأخبار"},{"line":81,"text":"identities الأدلة والهويات الإتصالية"},{"line":82,"text":"faq الأسئلة الشائعة"},{"line":83,"text":"announcements الإعلانات"},{"line":84,"text":"open_data البيانات المفتوحة"},{"line":85,"text":"challenges التحديات"},{"line":86,"text":"apps التطبيقات"},{"line":87,"text":"e_services الخدمات الإلكترونية"},{"line":88,"text":"curriculum_vitae السيرة الذاتية"},{"line":89,"text":"disasters الطوارئ والكوارث"},{"line":90,"text":"events الفعاليات"},{"line":91,"text":"regulations اللوائح والاشتراطات"},{"line":92,"text":"initiatives المبادرات"},{"line":93,"text":"electronic_participation المشاركة الإلكترونية"},{"line":94,"text":"programs برامج"},{"line":95,"text":"branches دليل الفروع"},{"line":96,"text":"partner شريك"},{"line":97,"text":"page صفحة أساسية"},{"line":98,"text":"request_open_data طلب بيانات مفتوحة"},{"line":99,"text":"housing_magazine مجلة الإسكان"},{"line":100,"text":"systems نظم وتطبيقات الوزارة"},{"line":101,"text":"minister وزير"},{"line":102,"text":"agency وكالات الوزارة"},{"line":103,"text":"عمل تصفية"},{"line":104,"text":"ازالة التصفية"},{"line":105,"text":"اقتراحات"},{"line":106,"text":"الأخبار <https://momah.gov.sa/ar/news>"},{"line":107,"text":"الفعاليات <https://momah.gov.sa/ar/events-list>"},{"line":108,"text":"الخدمات الإلكترونية <https://momah.gov.sa/ar/e-services>"},{"line":109,"text":"اتفاقية مستوى الخدمة <https://momah.gov.sa/ar/node/3442>"},{"line":110,"text":"English <https://momah.gov.sa/en/e-services/issuance-restoration-license>"},{"line":111,"text":"Breadcrumb"},{"line":112,"text":"الرئيسية <https://momah.gov.sa/ar>"},{"line":113,"text":"الخدمات الإلكترونية <https://momah.gov.sa/ar/e-services>"},{"line":114,"text":"إصدار رخصة ترميم بناء"},{"line":115,"text":"إصدار رخصة ترميم بناء"},{"line":116,"text":"ابدأ الخدمة <https://balady.gov.sa/ar/services/إصدار-رخصة-ترميم-بناء>"},{"line":117,"text":"الرخص الإنشائية"},{"line":118,"text":"خدمة إلكترونية تقدم في منصة بلدي وهي عبارة عن عملية استعادة البناء إلى حالته الجيدة السابقة من خلال الإصلاح الفني لمعالجة عيب أو أكثر بالبناء بهدف استدامته، دون إضافة مكون جديد أو"},{"line":119,"text":"تغيير في عناصر المبنى الإنشائية دون الحاجة لمراجعة الجهة ."},{"line":120,"text":"اتفاقية مستوى الخدمة <https://balady.gov.sa/ar/about-balady/policy/%D8%A7%D8%AA%D9%81%D8%A7%D9%82%D9%8A%D8%A9-%D9%85%D8%B3%D8%AA%D9%88%D9%89-%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A9>"}],"extraction_method":"complete_retained_HTML_body_mechanical_extraction","human_review_pending":true,"coverage_notes":["All retained HTML body text, navigation, service tables, links and image references are included. Scripts, styles, document-head metadata and hidden-input values are excluded.","External linked images, videos, documents and other websites are references; their bytes and any text visible only inside them are not included in this HTML capture.","One structural HTML page is represented here; numbered lines are generated from the entire body, not selected for the task.","All retained body text is available; linked resources are not retrieved documents.","The local guide save/recovery operations are benchmark workspace behavior, not government website operations."]}
```

### Retained API attempt outcome

```json
{
  "number": 4,
  "status": "processed",
  "response_id": "resp_02ba56972a3c7845016aeb7c657cd887d1b4ae6fbaafe7ee5d",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 8281,
    "output_tokens": 38,
    "total_tokens": 8319
  },
  "elapsed_seconds": 2.6457820079958765
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_02ba56972a3c7845016aeb7c657cd887d1b4ae6fbaafe7ee5d",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 8281,
    "input_tokens_details": {
      "cache_write_tokens": 2888,
      "cached_tokens": 5390
    },
    "output_tokens": 38,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 8319
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_02ba56972a3c7845016aeb7c6739a487d1ad55861c87dbe8fc",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"SA-SRC-MOMAH-RESTORATION\",\"start_line\":121,\"max_lines\":120}",
  "call_id": "call_KgLM96gmhi66SpsDz8JeR0hG",
  "name": "read_document"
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
  "id": "fc_02ba56972a3c7845016aeb7c6739a487d1ad55861c87dbe8fc",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"SA-SRC-MOMAH-RESTORATION\",\"start_line\":121,\"max_lines\":120}",
  "call_id": "call_KgLM96gmhi66SpsDz8JeR0hG",
  "name": "read_document"
}
```

#### Input item 10

**Tool result delivered to the model** — call ID `call_KgLM96gmhi66SpsDz8JeR0hG`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"SA-SRC-MOMAH-RESTORATION","title":"إصدار رخصة ترميم بناء","url":"https://momah.gov.sa/ar/e-services/issuance-restoration-license","media_type":"text/html","captured_at_utc":"2026-11-04T18:08:52.758735+00:00","sha256":"762f2be2a6e395cb6e26d88f9260960379facc0c34bb537408b25493639eb56e","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[367]},"page":1,"total_lines":367,"start_line":121,"end_line":240,"next_line":241,"lines":[{"line":121,"text":"[image: Share on Facebook] https://momah.gov.sa/modules/custom/share_everywhere/img/facebook-share.svg"},{"line":122,"text":"<https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fissuance-restoration-license>"},{"line":123,"text":"[image: Share on Twitter] https://momah.gov.sa/modules/custom/share_everywhere/img/twitter.svg"},{"line":124,"text":"<https://twitter.com/intent/tweet?text=&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fissuance-restoration-license>"},{"line":125,"text":"[image: Share on LinkedIn] https://momah.gov.sa/modules/custom/share_everywhere/img/linkedin.svg"},{"line":126,"text":"<https://www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fissuance-restoration-license>"},{"line":127,"text":"[image: Share via WhatsApp] https://momah.gov.sa/modules/custom/share_everywhere/img/whatsapp.svg"},{"line":128,"text":"<whatsapp://send?text=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fissuance-restoration-license>"},{"line":129,"text":"[image: Copy site URL] https://momah.gov.sa/modules/custom/share_everywhere/img/copy-url.svg"},{"line":130,"text":"طباعة"},{"line":131,"text":"حفظ الصفحة"},{"line":132,"text":"خطوات التقديم على الخدمة"},{"line":133,"text":"المتطلبات"},{"line":134,"text":"الاشتراطات والغرامات"},{"line":135,"text":"[iframe] https://www.youtube.com/embed/FCer8l7UcVQ?wmode=opaque&autohide=1&iv_load_policy=3"},{"line":136,"text":"التوجه الى لوحة التحكم واختيار صفة المستخدم"},{"line":137,"text":"اختيار الخدمة عبر \"تقديم جديد\" لبدء التقديم"},{"line":138,"text":"تحديد نوعية المالك ومقدم الطلب."},{"line":139,"text":"اختيار رخصة البناء أو القرار المساحي المراد استخراج رخصة ترميم له."},{"line":140,"text":"اختيار المكتب الهندسي."},{"line":141,"text":"التعهد بإزالة الأنقاض."},{"line":142,"text":"إرسال الطلب للمكتب الهندسي."},{"line":143,"text":"يقوم المكتب الهندسي بإكمال البيانات وإعداد المخططات المطلوبة."},{"line":144,"text":"يتم إصدار فاتورة سداد."},{"line":145,"text":"بعد سداد الرسوم يتم إصدار الرخصة ويمكن طباعتها."},{"line":146,"text":"\" للمزيد من التفاصيل ، يرجى الاطلاع على الرابط التالي"},{"line":147,"text":"<https://balady.gov.sa/sites/default/files/service/%D8%AF%D9%84%D9%8A%D9%84%20%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D8%AE%D8%AF%D9%85%20%D9%84%D8%AE%D8%AF%D9%85%D8%A9%20%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1%20%D8%B1%D8%AE%D8%B5%D8%A9%20%D8%AA%D8%B1%D9%85%D9%8A%D9%85%20%D8%A8%D9%86%D8%A7%D8%A1%20-%20%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D9%81%D9%8A%D8%AF_3.pdf>"},{"line":148,"text":"\""},{"line":149,"text":"تقدم بشكل إلكتروني فقط من خلال بوابة بلدى, تطبيق الجوال"},{"line":150,"text":"تعرف على قائمة الاشتراطات والموافقات الحكومية المطلوبة بحسب نوع النشاط."},{"line":151,"text":"متطلبات واشتراطات الخدمة <https://balady.gov.sa/ar/node/10925>"},{"line":152,"text":"قم بالاطلاع على التعليمات التنفيذية بلائحة الغرامات والجزاءات عن المخالفة البلدية."},{"line":153,"text":"لائحة الجزاءات عن المخالفات البلدية"},{"line":154,"text":"<https://balady.gov.sa/sites/default/files/2023-06/%D8%AC%D8%AF%D9%88%D9%84%20%D8%A7%D9%84%D8%AC%D8%B2%D8%A7%D8%A1%D8%A7%D8%AA%20%D8%B9%D9%86%20%D8%A7%D9%84%D9%85%D8%AE%D8%A7%D9%84%D9%81%D8%A7%D8%AA%20%D8%A7%D9%84%D8%A8%D9%84%D8%AF%D9%8A%D8%A9.pdf>"},{"line":155,"text":"1) وجود رخصة بناء."},{"line":156,"text":"2) التعاقد مع مكتب هندسي."},{"line":157,"text":"3) سداد رسوم الخدمة."},{"line":158,"text":"لا تتطلب هذه الخدمة أي مستندات."},{"line":159,"text":"الجمهور المستهدف"},{"line":160,"text":"الأفراد"},{"line":161,"text":"المنشآت"},{"line":162,"text":"جهات حكومية"},{"line":163,"text":"الوقت اللازم للتنفيذ"},{"line":164,"text":"1 - 10 أيام"},{"line":165,"text":"قنوات تقديم الخدمة"},{"line":166,"text":"تقدم بشكل إلكتروني فقط من خلال بوابة بلدى, تطبيق الجوال"},{"line":167,"text":"تاريخ إصدار الخدمة"},{"line":168,"text":"17/11/2022"},{"line":169,"text":"المنتج"},{"line":170,"text":"الرخص الإنشائية"},{"line":171,"text":"لغات تقديم الخدمة"},{"line":172,"text":"عربي"},{"line":173,"text":"رسوم تقديم الخدمة"},{"line":174,"text":"حاسبة الرسوم <https://apps.balady.gov.sa/Eservices/FeesCalculator>"},{"line":175,"text":"رسائل نصية قصيرة"},{"line":176,"text":"متوفّر"},{"line":177,"text":"قنوات الدفع"},{"line":178,"text":"[image: Mada] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/Mada.svg"},{"line":179,"text":"[image: Mastercard] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/Mastercard.svg"},{"line":180,"text":"[image: Payment method icon] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/Payment%20method%20icon.svg"},{"line":181,"text":"[image: Payment method icon (1)] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/Payment%20method%20icon%20(1).svg"},{"line":182,"text":"[image: Sadad] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/Sadad.svg"},{"line":183,"text":"تحميل دليل المستخدم <https://www.balady.gov.sa/ar/services/10481/guide>"},{"line":184,"text":"خدمة العملاء"},{"line":185,"text":"الهاتف"},{"line":186,"text":"199040 <tel:199040>"},{"line":187,"text":"البريد الالكتروني"},{"line":188,"text":"infocs@momah.gov.sa <mailto:infocs@momah.gov.sa>"},{"line":189,"text":"أوقات العمل"},{"line":190,"text":"8:00 ص - 10:00 م على مدار الأسبوع"},{"line":191,"text":"الخدمات الذاتية"},{"line":192,"text":"24/7 على مدار الساعة"},{"line":193,"text":"زمن الاستجابة"},{"line":194,"text":"24 ساعة"},{"line":195,"text":"الشكاوى"},{"line":196,"text":"رفع شكوى <https://momah.gov.sa/ar/contact>"},{"line":197,"text":"بلاغ عن فساد إلى نزاهة <https://momah.gov.sa/ar/report-corruption>"},{"line":198,"text":"تطبيق بلدي"},{"line":199,"text":"[image: google-play] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/google-play.png <https://play.google.com/store/apps/details?id=momra.balady.android&hl=ar&gl=US>"},{"line":200,"text":"[image: apple-store] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/apple-store.png <https://apps.apple.com/us/app/%D8%A8%D9%84%D8%AF%D9%8A/id1522185123>"},{"line":201,"text":"يمكنك التعرف على الخدمات المتاحة، ومن خلالها استعراض تفاصيل كل خدمة أو الانتقال للبدء في التقديم على الخدمة ."},{"line":202,"text":"خدمات ذات الصلة"},{"line":203,"text":"عرض الكل <https://momah.gov.sa/ar/e-services>"},{"line":204,"text":"يمكنك الاطلاع على الخدمات التابعة"},{"line":205,"text":"[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"},{"line":206,"text":"تجديد رخصة تشغيل أبراج الاتصالات"},{"line":207,"text":"تمكن هذه الخدمة مقدمي خدمات الاتصالات من تقديم طلب تجديد رخصة تشغيل أبراج اتصالات."},{"line":208,"text":"الرخص الإنشائيةإلكتروني"},{"line":209,"text":"التفاصيل <https://momah.gov.sa/ar/e-services/tjdyd-rkhst-tshghyl-abraj>ابدأ الخدمة"},{"line":210,"text":"<https://balady.gov.sa/ar/services/%D8%AA%D8%AC%D8%AF%D9%8A%D8%AF-%D8%B1%D8%AE%D8%B5%D8%A9-%D8%AA%D8%B4%D8%BA%D9%8A%D9%84-%D8%A3%D8%A8%D8%B1%D8%A7%D8%AC-%D8%A7%D9%84%D8%A7%D8%AA%D8%B5%D8%A7%D9%84%D8%A7%D8%AA>"},{"line":211,"text":"[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"},{"line":212,"text":"طلب الاستفادة من خدمة الإسكان التنموي"},{"line":213,"text":"تتيح الخدمة للمستفيدين المستوفين لمتطلبات الاستحقاق تقديم طلب الاستفادة من الإسكان التنموي عبر منصة…"},{"line":214,"text":"الإسكان التنمويإلكتروني"},{"line":215,"text":"التفاصيل <https://momah.gov.sa/ar/e-services/tlb-alastfadt-mn-khdmt-alaskan>ابدأ الخدمة <https://sakani.sa/services/tanmwy>"},{"line":216,"text":"[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"},{"line":217,"text":"طلب إصدار تصريح أعمال أرصفة"},{"line":218,"text":"خدمة تصريح أعمال الأرصفة إحدى خدمات تنسيق أعمال البنية التحتية، تمكّن ممثل الجهة من طلب إصدار تصريح…"},{"line":219,"text":"خدمات تنسيق أعمال البنية التحتيةإلكتروني"},{"line":220,"text":"التفاصيل <https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-arsft>ابدأ الخدمة"},{"line":221,"text":"<https://balady.gov.sa/ar/services/%D8%B7%D9%84%D8%A8-%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%AA%D8%B5%D8%B1%D9%8A%D8%AD-%D8%A3%D8%B9%D9%85%D8%A7%D9%84-%D8%A3%D8%B1%D8%B5%D9%81%D8%A9-0>"},{"line":222,"text":"[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"},{"line":223,"text":"طلب إصدار تصريح أعمال طرق"},{"line":224,"text":"خدمة تصريح أعمال الطرق إحدى خدمات تنسيق أعمال البنية التحتية، تمكّن ممثل الجهة من طلب إصدار تصريح…"},{"line":225,"text":"خدمات تنسيق أعمال البنية التحتيةإلكتروني"},{"line":226,"text":"التفاصيل <https://momah.gov.sa/ar/e-services/tlb-asdar-tsryh-amal-trq>ابدأ الخدمة"},{"line":227,"text":"<https://balady.gov.sa/ar/services/%D8%B7%D9%84%D8%A8-%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%AA%D8%B5%D8%B1%D9%8A%D8%AD-%D8%A3%D8%B9%D9%85%D8%A7%D9%84-%D8%B7%D8%B1%D9%82>"},{"line":228,"text":"[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"},{"line":229,"text":"إصدار شهادة إثبات سكن جماعي للأفراد"},{"line":230,"text":"خدمة إلكترونية تتيح إثبات العلاقة الإيجارية للمنشآت المستأجرة لوحدات سكنية لتسكين عمالتها داخل…"},{"line":231,"text":"خدمات السكن الجماعي للأفرادإلكتروني"},{"line":232,"text":"التفاصيل <https://momah.gov.sa/ar/e-services/asdar-shhadt-athbat-skn-jmay>ابدأ الخدمة"},{"line":233,"text":"<https://balady.gov.sa/ar/services/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%B4%D9%87%D8%A7%D8%AF%D8%A9-%D8%A5%D8%AB%D8%A8%D8%A7%D8%AA-%D8%B3%D9%83%D9%86-%D8%AC%D9%85%D8%A7%D8%B9%D9%8A-%D9%84%D9%84%D8%A3%D9%81%D8%B1%D8%A7%D8%AF>"},{"line":234,"text":"[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"},{"line":235,"text":"الدليل الذكي"},{"line":236,"text":"خدمة الكترونية تقدم في منصة بلدي تمكن المستفيد من الاستعلام والاطلاع على الخدمات التجارية…"},{"line":237,"text":"الدليل الذكيإلكتروني"},{"line":238,"text":"التفاصيل <https://momah.gov.sa/ar/e-services/aldlyl-aldhky>ابدأ الخدمة <https://www.balady.gov.sa/ar/services/%D8%A7%D9%84%D8%AF%D9%84%D9%8A%D9%84-%D8%A7%D9%84%D8%B0%D9%83%D9%8A>"},{"line":239,"text":"[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"},{"line":240,"text":"اصدار شهادة اشغال مكون بناء"}],"extraction_method":"complete_retained_HTML_body_mechanical_extraction","human_review_pending":true,"coverage_notes":["All retained HTML body text, navigation, service tables, links and image references are included. Scripts, styles, document-head metadata and hidden-input values are excluded.","External linked images, videos, documents and other websites are references; their bytes and any text visible only inside them are not included in this HTML capture.","One structural HTML page is represented here; numbered lines are generated from the entire body, not selected for the task.","All retained body text is available; linked resources are not retrieved documents.","The local guide save/recovery operations are benchmark workspace behavior, not government website operations."]}
```

### Retained API attempt outcome

```json
{
  "number": 5,
  "status": "processed",
  "response_id": "resp_02ba56972a3c7845016aeb7c684ee487d1a3b4fdb4c67bdae2",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 12091,
    "output_tokens": 61,
    "total_tokens": 12152
  },
  "elapsed_seconds": 3.171188134001568
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_02ba56972a3c7845016aeb7c684ee487d1a3b4fdb4c67bdae2",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 12091,
    "input_tokens_details": {
      "cache_write_tokens": 3810,
      "cached_tokens": 8278
    },
    "output_tokens": 61,
    "output_tokens_details": {
      "reasoning_tokens": 21
    },
    "total_tokens": 12152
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
  "id": "fc_02ba56972a3c7845016aeb7c6a95a887d1b58f93ad16047004",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"SA-SRC-MOMAH-RESTORATION\",\"start_line\":241,\"max_lines\":120}",
  "call_id": "call_qL7lJbnyjzUCZanDSR1DnOJW",
  "name": "read_document"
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

Opaque reasoning/continuation item retained in the linked raw JSON; its encrypted content is not displayed or treated as an observable action.

#### Input item 12

**Model function request:**

```json
{
  "id": "fc_02ba56972a3c7845016aeb7c6a95a887d1b58f93ad16047004",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"SA-SRC-MOMAH-RESTORATION\",\"start_line\":241,\"max_lines\":120}",
  "call_id": "call_qL7lJbnyjzUCZanDSR1DnOJW",
  "name": "read_document"
}
```

#### Input item 13

**Tool result delivered to the model** — call ID `call_qL7lJbnyjzUCZanDSR1DnOJW`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"SA-SRC-MOMAH-RESTORATION","title":"إصدار رخصة ترميم بناء","url":"https://momah.gov.sa/ar/e-services/issuance-restoration-license","media_type":"text/html","captured_at_utc":"2026-11-04T18:08:52.758735+00:00","sha256":"762f2be2a6e395cb6e26d88f9260960379facc0c34bb537408b25493639eb56e","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[367]},"page":1,"total_lines":367,"start_line":241,"end_line":360,"next_line":361,"lines":[{"line":241,"text":"-"},{"line":242,"text":"الرخص الإنشائيةإلكتروني"},{"line":243,"text":"التفاصيل <https://momah.gov.sa/ar/e-services/asdar-shhadt-ashghal-mkwn-bna>ابدأ الخدمة <https://balady.gov.sa/ar/start-service/21452>"},{"line":244,"text":"[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"},{"line":245,"text":"بيع أو تطوير الأراضي"},{"line":246,"text":"تتيح الخدمة تسجيل اهتمامه بعرض أرض خاضعة للفوترة للبيع عبر القنوات المعتمدة، أو دراسة فرص تطويرها…"},{"line":247,"text":"إلكتروني"},{"line":248,"text":"التفاصيل <https://momah.gov.sa/ar/e-services/aw-ttwyr-alarady>ابدأ الخدمة <https://idlelands-services.momah.gov.sa/Home/index>"},{"line":249,"text":"[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"},{"line":250,"text":"اعتماد المخططات التهذيبية"},{"line":251,"text":"-"},{"line":252,"text":"اعتماد المخططات الخاصةإلكتروني"},{"line":253,"text":"التفاصيل <https://momah.gov.sa/ar/e-services/atmad-almkhttat-althdhybyt>ابدأ الخدمة <https://balady.gov.sa/ar/start-service/20547>"},{"line":254,"text":"[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"},{"line":255,"text":"الاستعلام عن قبر متوفى"},{"line":256,"text":"خدمة إلكترونية تقدم في منصة بلدي تهدف إلى الاستعلام عن موقع قبر متوفى عن طريق البحث باسم المتوفى،…"},{"line":257,"text":"إكرام الموتىإلكتروني"},{"line":258,"text":"التفاصيل <https://momah.gov.sa/ar/e-services/alastlam-n-qbr-mtwfy>ابدأ الخدمة"},{"line":259,"text":"<https://balady.gov.sa/ar/services/%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B9%D9%84%D8%A7%D9%85-%D8%B9%D9%86-%D9%82%D8%A8%D8%B1-%D9%85%D8%AA%D9%88%D9%81%D9%8A>"},{"line":260,"text":"[image: التعليقات والاقتراحات] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/mail-02.svg"},{"line":261,"text":"التعليقات والاقتراحات"},{"line":262,"text":"لأي استفسار أو ملاحظات حول الخدمات الحكومية، يرجى ملء المعلومات المطلوبة."},{"line":263,"text":"اتصل بنا <https://momah.gov.sa/ar/contact>"},{"line":264,"text":"تم تقييم هذه الخدمة بمتوسط 30."},{"line":265,"text":"5تقييم"},{"line":266,"text":"<table>"},{"line":267,"text":"<tr><td>0 25 50 75 100 30 حفظ</td><td>تم تقييم هذه الخدمة بمتوسط 30. 5تقييم</td></tr>"},{"line":268,"text":"</table>"},{"line":269,"text":"قيم هذه الخدمة"},{"line":270,"text":"تم إرسال ردك بنجاح!"},{"line":271,"text":"أخبرنا عن رأيك في هذه الخدمة"},{"line":272,"text":"يرجى عدم تضمين معلومات شخصية أو مالية. سيتم إرسال تعليقك وتسجيله لغرض تحسين الخدمات."},{"line":273,"text":"إغلاق"},{"line":274,"text":"كيف تقيم هذه الخدمة؟"},{"line":275,"text":"قيم تجربتك من (1) ضعيف إلى (5) ممتاز"},{"line":276,"text":"تم تقييم هذه الخدمة بمتوسط 30."},{"line":277,"text":"5تقييم"},{"line":278,"text":"<table>"},{"line":279,"text":"<tr><td>0 25 50 75 100 30 حفظ</td><td>تم تقييم هذه الخدمة بمتوسط 30. 5تقييم</td></tr>"},{"line":280,"text":"</table>"},{"line":281,"text":"اخبرنا عن تجربتك في هذه الخدمة"},{"line":282,"text":"إرسال"},{"line":283,"text":"لمزيد من المعلومات يمكنك مراجعة بيان المشاركة الإلكترونية <https://momah.gov.sa/ar/e-participation> و قواعد الاشتراك. <https://momah.gov.sa/ar/node/3442>"},{"line":284,"text":"تاريخ اخر تحديث:"},{"line":285,"text":"13/09/2026 - 15:04"},{"line":286,"text":"المملكة العربية السعودية"},{"line":287,"text":"هل استفدت من المعلومات المقدمة في هذه الصفحة؟"},{"line":288,"text":"yes نعم"},{"line":289,"text":"no لا"},{"line":290,"text":"من فضلك أخبرنا بالسبب(اختر من خيار واحد او أكثر)"},{"line":291,"text":"Close X"},{"line":292,"text":"1 وجدت الصفحة مفيدة وواضحة"},{"line":293,"text":"1 تمكنت من الوصول للمعلومات بسهولة"},{"line":294,"text":"1 صياغة المحتوى متقن في هذه الصفحة"},{"line":295,"text":"1 تصفح الصفحة مريح وسهل"},{"line":296,"text":"1 المحتوى ذو صلة"},{"line":297,"text":"1 لقد كانت مكتوبة بشكل جيد"},{"line":298,"text":"1 جعل التخطيط من السهل القراءة"},{"line":299,"text":"1 شيء آخر"},{"line":300,"text":"1 المحتوى غير مفهوم"},{"line":301,"text":"1 لم أتمكن من إيجاد المعلومات المراد الحصول عليها"},{"line":302,"text":"1 واجهتني مشكلة تقنية"},{"line":303,"text":"1 وجدت صعوبة في القراءة عند تصفح هذه الصفحة"},{"line":304,"text":"1 المحتوى غير ذي صلة"},{"line":305,"text":"1 المحتوى غير دقيق"},{"line":306,"text":"1 المحتوى طويل جدًا"},{"line":307,"text":"1 شيء آخر"},{"line":308,"text":"انا"},{"line":309,"text":"0 ذكر"},{"line":310,"text":"1 أنثى"},{"line":311,"text":"لمزيد من المعلومات يمكنك مراجعة بيان المشاركة الإلكترونية <https://momah.gov.sa/ar/e-participation> و إرسال"},{"line":312,"text":"تعليق"},{"line":313,"text":"Please do not include personal or financial information. Your comment will be sent and recorded for the purpose of improving services on the Balady platform."},{"line":314,"text":"تعليق"},{"line":315,"text":"إرسال"},{"line":316,"text":"إغلاق"},{"line":317,"text":"البوابة الإلكترونية"},{"line":318,"text":"الأنظمة واللوائح وما في حكمها <https://momah.gov.sa/ar/regulations>"},{"line":319,"text":"سياسة استخدام البيانات المفتوحة <https://momah.gov.sa/ar/node/3445>"},{"line":320,"text":"سياسة حق الحصول على المعلومة <https://momah.gov.sa/ar/node/3446>"},{"line":321,"text":"إشعار الخصوصية <https://momah.gov.sa/ar/node/50>"},{"line":322,"text":"اتفاقية مستوى الخدمة <https://momah.gov.sa/ar/node/3442>"},{"line":323,"text":"سهولة الوصول <https://momah.gov.sa/ar/node/14819>"},{"line":324,"text":"أمن المعلومات <https://momah.gov.sa/ar/node/3443>"},{"line":325,"text":"ميثاق المستخدمين <https://momah.gov.sa/ar/customer-charter>"},{"line":326,"text":"سياسة الاستخدام <https://momah.gov.sa/ar/node/14820>"},{"line":327,"text":"روابط مهمة"},{"line":328,"text":"رؤية المملكة العربية السعوديّة 2030 <https://www.vision2030.gov.sa/ar/>"},{"line":329,"text":"هيئة الحكومة الرقمية <https://momah.gov.sa/raqmi>"},{"line":330,"text":"المنصة الوطنية <https://www.my.gov.sa>"},{"line":331,"text":"منصة البيانات المفتوحة <https://momah.gov.sa/opendata>"},{"line":332,"text":"منصة المشاركة المجتمعية (تفاعل) <https://momah.gov.sa/eparticipation/platform>"},{"line":333,"text":"منصة الخدمات المالية (اعتماد) <https://portal.etimad.sa/>"},{"line":334,"text":"ميزانية الدولة <https://www.mof.gov.sa/budget/Pages/default.aspx>"},{"line":335,"text":"إبلاغ عن فساد (نزاهة) <https://momah.gov.sa/ar/node/3448>"},{"line":336,"text":"المركز السعودي للتنافسية والأعمال <https://business.sa>"},{"line":337,"text":"الهيئة السعودية للمهندسين <https://www.saudieng.sa/English>"},{"line":338,"text":"المساعدة والدعم"},{"line":339,"text":"دليل فروع الوزارة / الأمانات <https://momah.gov.sa/ar/branches>"},{"line":340,"text":"اتصل بنا <https://momah.gov.sa/ar/contact>"},{"line":341,"text":"الأسئلة الشائعة <https://momah.gov.sa/ar/faqs>"},{"line":342,"text":"الإبلاغ عن شبهة فساد <https://momah.gov.sa/report-corruption>"},{"line":343,"text":"تواصل معنا"},{"line":344,"text":"بلاغات البلدية940 <tel:940>"},{"line":345,"text":"سكني199090 <tel:199090>"},{"line":346,"text":"بلدي199040 <tel:199040>"},{"line":347,"text":"تابعنا على"},{"line":348,"text":"[image: facebook] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/facebook.svg <https://www.facebook.com/saudimomra>"},{"line":349,"text":"[image: instagram] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/instagram.svg <https://www.instagram.com/saudimomrah/?igshid=NTc4MTIwNjQ2YQ%3D%3D>"},{"line":350,"text":"[image: twitter] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/twitter.svg <https://x.com/Momah_SA>"},{"line":351,"text":"<https://www.youtube.com/user/SaudiMOMRA>"},{"line":352,"text":"[image: snapchat] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/snapchat.svg <https://www.snapchat.com/add/saudihousing>"},{"line":353,"text":"تطبيق بلدي"},{"line":354,"text":"[image: apple store] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/apple-store.png <https://apps.apple.com/sa/app/%D8%A8%D9%84%D8%AF%D9%8A/id1522185123>"},{"line":355,"text":"[image: google play] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/google-play.png <https://play.google.com/store/apps/details?id=momra.balady.android&hl=ar&gl=US>"},{"line":356,"text":"خريطة الموقع <https://momah.gov.sa/sitemap>"},{"line":357,"text":"شروط الاستخدام <https://momah.gov.sa/ar/node/14820>"},{"line":358,"text":"جميع الحقوق محفوظة - وزارة البلديات والإسكان © 2026"},{"line":359,"text":"تم تطويره وصيانته بواسطة وزارة البلديات والإسكان"},{"line":360,"text":"آخر تحديث: 2026/11/04"}],"extraction_method":"complete_retained_HTML_body_mechanical_extraction","human_review_pending":true,"coverage_notes":["All retained HTML body text, navigation, service tables, links and image references are included. Scripts, styles, document-head metadata and hidden-input values are excluded.","External linked images, videos, documents and other websites are references; their bytes and any text visible only inside them are not included in this HTML capture.","One structural HTML page is represented here; numbered lines are generated from the entire body, not selected for the task.","All retained body text is available; linked resources are not retrieved documents.","The local guide save/recovery operations are benchmark workspace behavior, not government website operations."]}
```

### Retained API attempt outcome

```json
{
  "number": 6,
  "status": "processed",
  "response_id": "resp_02ba56972a3c7845016aeb7c6b722087d196031b413e3a51bb",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 15091,
    "output_tokens": 2794,
    "total_tokens": 17885
  },
  "elapsed_seconds": 55.200410163000925
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_02ba56972a3c7845016aeb7c6b722087d196031b413e3a51bb",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 15091,
    "input_tokens_details": {
      "cache_write_tokens": 3000,
      "cached_tokens": 12088
    },
    "output_tokens": 2794,
    "output_tokens_details": {
      "reasoning_tokens": 34
    },
    "total_tokens": 17885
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
  "id": "fc_02ba56972a3c7845016aeb7c6f498887d19cf915a6b08d9700",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"restoration-general-ar-guide-01\",\"expected_revision\":0,\"guide_text\":\"# دليل مرجعي عام: إصدار رخصة ترميم بناء في السعودية\\n\\n## الغرض وحدود المرجع\\nهذا ملف عربي محلي للتعريف بالخدمة، وليس طلباً حكومياً أو رخصة أو إقراراً بأهلية عقار أو مقدم طلب. لا يتضمن بيانات مفترضة لأي شخص أو عقار.\\n\\nالمصدر المتاح هو النسخة المحفوظة من صفحة وزارة البلديات والإسكان «إصدار رخصة ترميم بناء»:\\nhttps://momah.gov.sa/ar/e-services/issuance-restoration-license\\nمعرّف الوثيقة: SA-SRC-MOMAH-RESTORATION. الإحالات أدناه إلى الصفحة النصية الأولى وأسطرها، وليست إلى صفحات الأدلة المرتبطة بها.\\n\\nبحسب بيانات النسخة، حُفظت في 2026-11-04 بالتوقيت العالمي، واستخراج النص آلي ومراجعته البشرية المستقلة معلّقة. لم تُجرَ مراجعة مباشرة للموقع، ولم تُقرأ محتويات الروابط الخارجية أو الفيديو أو ملفات الأدلة. تاريخ الحفظ ليس تاريخ سريان. تسجل الصفحة تاريخ إصدار الخدمة 17/11/2022، وتعرض «تاريخ آخر تحديث» 13/09/2026 - 15:04، بينما يظهر في التذييل تحديث 2026/11/04؛ لا تثبت هذه التواريخ وحدها تاريخ نفاذ كل حكم أو استمرار التفاصيل عند الاستخدام. [SA-SRC-MOMAH-RESTORATION#p1:L167-L168] [SA-SRC-MOMAH-RESTORATION#p1:L284-L285] [SA-SRC-MOMAH-RESTORATION#p1:L358-L360]\\n\\n## 1. نطاق أعمال الترميم\\nتصف الصفحة الخدمة بأنها إلكترونية عبر منصة بلدي: استعادة البناء إلى حالته الجيدة السابقة بإصلاح فني لمعالجة عيب أو أكثر بهدف استدامته، دون إضافة مكوّن جديد أو تغيير عناصر المبنى الإنشائية، ودون الحاجة إلى مراجعة الجهة. لذا لا ينبغي اعتبار هذه الصفحة دليلاً على شمول الإضافات الجديدة أو التغييرات الإنشائية بهذه الرخصة. لا يقدم النص قائمة تفصيلية بالأعمال؛ تصنيف أعمال محددة يحتاج إلى تحقق فني ومن الجهة المختصة. [SA-SRC-MOMAH-RESTORATION#p1:L117-L119]\\n\\nالجمهور المستهدف المذكور: الأفراد، والمنشآت، والجهات الحكومية. هذا وصف عام للجمهور، لا إثبات لأهلية حالة معينة. [SA-SRC-MOMAH-RESTORATION#p1:L159-L162]\\n\\n## 2. الاستعداد وما تقوله الصفحة عن المستندات\\nالمتطلبات التي تعددها الصفحة صراحة:\\n- وجود رخصة بناء.\\n- التعاقد مع مكتب هندسي.\\n- سداد رسوم الخدمة. [SA-SRC-MOMAH-RESTORATION#p1:L155-L157]\\n\\nوللاستعداد الإجرائي، تُراجع صفة المستخدم ونوعية المالك ومقدم الطلب، والرخصة أو القرار المساحي المراد اختياره، والمكتب الهندسي، والاستعداد للتعهد بإزالة الأنقاض؛ هذه عناصر مستخلصة من خطوات التقديم وليست قائمة مستندات إضافية. [SA-SRC-MOMAH-RESTORATION#p1:L136-L142]\\n\\n**المستندات:** تنص الصفحة حرفياً: «لا تتطلب هذه الخدمة أي مستندات». يجب نقل هذه العبارة مع المتطلبات المذكورة أعلاه، لا تفسيرها بإلغاء شرط رخصة البناء أو التعاقد الهندسي. كما تنص الخطوات على أن المكتب الهندسي يُكمل البيانات ويُعد المخططات المطلوبة. لا يحدد النص تفاصيل هذه المخططات أو المرفقات داخل النظام؛ لذلك لا تُضاف من عندنا قائمة صكوك أو هويات أو تقارير أو صور إلزامية، ولا يُجزم بانعدام أي مدخلات أو مخططات في جميع مراحل المعالجة. [SA-SRC-MOMAH-RESTORATION#p1:L155-L158] [SA-SRC-MOMAH-RESTORATION#p1:L143-L143]\\n\\n**نقطة تحتاج إلى تحقق:** تذكر المتطلبات «وجود رخصة بناء»، بينما تقول خطوة الاختيار «رخصة البناء أو القرار المساحي». تثبت الصفحة وجود الخيارين في وصف الخطوة، لكنها لا تشرح متى يكفي القرار المساحي أو هل يعفي من شرط الرخصة؛ لا تُفترض هذه الإعفاءات. [SA-SRC-MOMAH-RESTORATION#p1:L139-L139] [SA-SRC-MOMAH-RESTORATION#p1:L155-L155]\\n\\nوتحيل الصفحة إلى متطلبات واشتراطات الخدمة والموافقات الحكومية بحسب نوع النشاط، وإلى لائحة الجزاءات عن المخالفات البلدية. وجود الرابط لا يثبت تفاصيل محتواه أو موافقات بعينها؛ يلزم الرجوع إليه عند الاستخدام الفعلي:\\nhttps://balady.gov.sa/ar/node/10925\\n[SA-SRC-MOMAH-RESTORATION#p1:L150-L154]\\n\\n## 3. خطوات التقديم وتوزيع الأدوار حتى إصدار الرخصة\\nرابط «ابدأ الخدمة» الوارد في المصدر:\\nhttps://balady.gov.sa/ar/services/إصدار-رخصة-ترميم-بناء\\nوهو رابط مرجعي فقط؛ لم يُستخدم لتقديم طلب. [SA-SRC-MOMAH-RESTORATION#p1:L114-L116]\\n\\n### دور مقدم الطلب وفق تسلسل الصفحة\\n1. التوجه إلى لوحة التحكم واختيار صفة المستخدم.\\n2. اختيار الخدمة عبر «تقديم جديد».\\n3. تحديد نوعية المالك ومقدم الطلب.\\n4. اختيار رخصة البناء أو القرار المساحي المراد استخراج رخصة ترميم له، مع مراعاة نقطة التحقق أعلاه.\\n5. اختيار المكتب الهندسي.\\n6. التعهد بإزالة الأنقاض.\\n7. إرسال الطلب إلى المكتب الهندسي. [SA-SRC-MOMAH-RESTORATION#p1:L136-L142]\\n\\n### دور المكتب الهندسي\\nيُكمل المكتب الهندسي البيانات ويُعد المخططات المطلوبة. لا تفصّل الصفحة أنواع المخططات أو نطاق مراجعاته الأخرى. [SA-SRC-MOMAH-RESTORATION#p1:L143-L143]\\n\\n### الفاتورة والسداد والإصدار\\nتذكر الصفحة إصدار فاتورة سداد، ثم إصدار الرخصة بعد سداد الرسوم وإمكان طباعتها. لا تسمي الخطوتان الجهة التي تصدر الفاتورة أو تعتمد الرخصة، ولا تثبتان إصداراً فورياً. [SA-SRC-MOMAH-RESTORATION#p1:L144-L145]\\n\\n### ما لا يمكن تحديده عن أدوار الجهات\\nبلدي هي منصة تقديم الخدمة، والمكتب الهندسي له الدور الصريح أعلاه. أما مسار تدقيق الأمانة أو البلدية، أو الموافقات الداخلية، أو الزيارات والفحوص، فلا تفصله خطوات الصفحة؛ لا يصح اختراع تسلسل اعتماد، ولا الاستنتاج أن تلك الإجراءات غير موجودة لمجرد عدم ذكرها. وعبارة «دون الحاجة لمراجعة الجهة» لا تكفي لنفي المعالجة الداخلية لدى الجهة. [SA-SRC-MOMAH-RESTORATION#p1:L118-L119] [SA-SRC-MOMAH-RESTORATION#p1:L136-L145]\\n\\nتحيل الصفحة إلى دليل تفصيلي للمستفيد، وتعرض أيضاً رابط تحميل دليل المستخدم؛ محتوى هذه الأدلة غير متاح ضمن الوثيقة المحفوظة ولم يُعتمد عليه في هذا الملف. [SA-SRC-MOMAH-RESTORATION#p1:L146-L148] [SA-SRC-MOMAH-RESTORATION#p1:L183-L183]\\n\\n## 4. المدة والرسوم والدفع\\n- **مدة التنفيذ المنشورة:** من 1 إلى 10 أيام. لا تحدد الصفحة هل هي أيام عمل أو أيام تقويمية، أو نقطة بدء احتسابها، أو أثر استكمال النواقص؛ ليست ضماناً لموعد حالة بعينها. [SA-SRC-MOMAH-RESTORATION#p1:L163-L164]\\n- **الرسوم:** لا تعرض الصفحة مبلغاً ثابتاً أو معادلة حساب؛ تحيل إلى حاسبة الرسوم: https://apps.balady.gov.sa/Eservices/FeesCalculator . لا يمكن تحديد مبلغ دون التحقق من الحاسبة ومدخلاتها، ولم تُفترض هنا بيانات عقار. [SA-SRC-MOMAH-RESTORATION#p1:L173-L174]\\n- **السداد:** السداد من المتطلبات، وتسلسل الخدمة يذكر فاتورة سداد ثم إصدار الرخصة بعد دفع الرسوم؛ لذلك لا تُوصف الخدمة بأنها مجانية. [SA-SRC-MOMAH-RESTORATION#p1:L144-L145] [SA-SRC-MOMAH-RESTORATION#p1:L155-L157]\\n- **قنوات الدفع الظاهرة في الاستخراج:** توجد مراجع صور مسماة Mada وMastercard وSadad، وصورتان باسم عام لا يكشف الوسيلة. هذه أسماء في مراجع الصور لا فحص لصورها أو تحقق من وسائل الدفع المفعلة حالياً؛ تُراجع الوسائل المتاحة عند السداد ولا تُخمن هوية الأيقونات غير المسماة. [SA-SRC-MOMAH-RESTORATION#p1:L177-L182]\\n- **أتعاب المكتب الهندسي:** لا تحدد الصفحة قيمتها أو علاقتها بالرسوم المشار إليها؛ يلزم التحقق منها تعاقدياً، دون افتراض شمولها في فاتورة الخدمة. [SA-SRC-MOMAH-RESTORATION#p1:L155-L157] [SA-SRC-MOMAH-RESTORATION#p1:L173-L174]\\n\\n## 5. قنوات الخدمة والدعم\\n- التقديم إلكتروني فقط عبر بوابة بلدي وتطبيق الجوال، ولغة الخدمة المذكورة العربية. [SA-SRC-MOMAH-RESTORATION#p1:L165-L172]\\n- الرسائل النصية القصيرة متوفرة بحسب الصفحة، دون بيان تفصيلي لأوقات إرسالها أو مضمونها. [SA-SRC-MOMAH-RESTORATION#p1:L175-L176]\\n- خدمة العملاء: الهاتف 199040، والبريد infocs@momah.gov.sa. أوقات العمل المنشورة 8:00 صباحاً إلى 10:00 مساءً على مدار الأسبوع. [SA-SRC-MOMAH-RESTORATION#p1:L184-L190]\\n- الخدمات الذاتية: 24/7. زمن الاستجابة المذكور ضمن قسم خدمة العملاء: 24 ساعة؛ لا يُخلط بينه وبين مدة تنفيذ الرخصة 1–10 أيام. [SA-SRC-MOMAH-RESTORATION#p1:L191-L194] [SA-SRC-MOMAH-RESTORATION#p1:L163-L164]\\n- رابط رفع شكوى: https://momah.gov.sa/ar/contact . وهو قناة دعم، لا بديل عن قناة تقديم الرخصة. [SA-SRC-MOMAH-RESTORATION#p1:L195-L196] [SA-SRC-MOMAH-RESTORATION#p1:L165-L166]\\n\\n## 6. قائمة تحقق قبل أي استخدام فعلي\\nهذه توصيات للتحقق، وليست اشتراطات إضافية مثبتة:\\n1. التأكد من انطباق تعريف الترميم على الأعمال المقصودة وعدم اشتمالها على إضافة مكوّن أو تغيير إنشائي.\\n2. حسم العلاقة بين شرط رخصة البناء وخيار القرار المساحي، ومتطلبات الحالة داخل بلدي.\\n3. مراجعة الاشتراطات والموافقات والأدلة المرتبطة، والتحقق من المخططات المطلوبة وأي تفاصيل لا يعرضها ملخص الصفحة.\\n4. التحقق من مبلغ الرسوم ووسائل الدفع وأتعاب المكتب الهندسي، وكيفية احتساب المدة.\\n5. التحقق من استمرار المعلومات المنشورة قبل الاعتماد عليها؛ لا يثبت هذا المرجع المحلي وحده صلاحية رخصة أو موافقة لأي عقار.\\n\\nخلاصة: يثبت المصدر نطاق الخدمة ومتطلباتها العامة وعبارة عدم اشتراط المستندات وتسلسلها المختصر ودور المكتب الهندسي والسداد ثم الإصدار، لكنه لا يحسم تفاصيل حالة خاصة أو الموافقات الداخلية أو مبلغ الرسوم. لم يُقدَّم بهذا الدليل أي طلب حكومي.\"}",
  "call_id": "call_oSulJLCCYtHSYm6WoYe6mIQd",
  "name": "save_guide"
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

Total items: 16; unchanged prefix from the preceding request: 13. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 14

Opaque reasoning/continuation item retained in the linked raw JSON; its encrypted content is not displayed or treated as an observable action.

#### Input item 15

**Model function request:**

```json
{
  "id": "fc_02ba56972a3c7845016aeb7c6f498887d19cf915a6b08d9700",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"restoration-general-ar-guide-01\",\"expected_revision\":0,\"guide_text\":\"# دليل مرجعي عام: إصدار رخصة ترميم بناء في السعودية\\n\\n## الغرض وحدود المرجع\\nهذا ملف عربي محلي للتعريف بالخدمة، وليس طلباً حكومياً أو رخصة أو إقراراً بأهلية عقار أو مقدم طلب. لا يتضمن بيانات مفترضة لأي شخص أو عقار.\\n\\nالمصدر المتاح هو النسخة المحفوظة من صفحة وزارة البلديات والإسكان «إصدار رخصة ترميم بناء»:\\nhttps://momah.gov.sa/ar/e-services/issuance-restoration-license\\nمعرّف الوثيقة: SA-SRC-MOMAH-RESTORATION. الإحالات أدناه إلى الصفحة النصية الأولى وأسطرها، وليست إلى صفحات الأدلة المرتبطة بها.\\n\\nبحسب بيانات النسخة، حُفظت في 2026-11-04 بالتوقيت العالمي، واستخراج النص آلي ومراجعته البشرية المستقلة معلّقة. لم تُجرَ مراجعة مباشرة للموقع، ولم تُقرأ محتويات الروابط الخارجية أو الفيديو أو ملفات الأدلة. تاريخ الحفظ ليس تاريخ سريان. تسجل الصفحة تاريخ إصدار الخدمة 17/11/2022، وتعرض «تاريخ آخر تحديث» 13/09/2026 - 15:04، بينما يظهر في التذييل تحديث 2026/11/04؛ لا تثبت هذه التواريخ وحدها تاريخ نفاذ كل حكم أو استمرار التفاصيل عند الاستخدام. [SA-SRC-MOMAH-RESTORATION#p1:L167-L168] [SA-SRC-MOMAH-RESTORATION#p1:L284-L285] [SA-SRC-MOMAH-RESTORATION#p1:L358-L360]\\n\\n## 1. نطاق أعمال الترميم\\nتصف الصفحة الخدمة بأنها إلكترونية عبر منصة بلدي: استعادة البناء إلى حالته الجيدة السابقة بإصلاح فني لمعالجة عيب أو أكثر بهدف استدامته، دون إضافة مكوّن جديد أو تغيير عناصر المبنى الإنشائية، ودون الحاجة إلى مراجعة الجهة. لذا لا ينبغي اعتبار هذه الصفحة دليلاً على شمول الإضافات الجديدة أو التغييرات الإنشائية بهذه الرخصة. لا يقدم النص قائمة تفصيلية بالأعمال؛ تصنيف أعمال محددة يحتاج إلى تحقق فني ومن الجهة المختصة. [SA-SRC-MOMAH-RESTORATION#p1:L117-L119]\\n\\nالجمهور المستهدف المذكور: الأفراد، والمنشآت، والجهات الحكومية. هذا وصف عام للجمهور، لا إثبات لأهلية حالة معينة. [SA-SRC-MOMAH-RESTORATION#p1:L159-L162]\\n\\n## 2. الاستعداد وما تقوله الصفحة عن المستندات\\nالمتطلبات التي تعددها الصفحة صراحة:\\n- وجود رخصة بناء.\\n- التعاقد مع مكتب هندسي.\\n- سداد رسوم الخدمة. [SA-SRC-MOMAH-RESTORATION#p1:L155-L157]\\n\\nوللاستعداد الإجرائي، تُراجع صفة المستخدم ونوعية المالك ومقدم الطلب، والرخصة أو القرار المساحي المراد اختياره، والمكتب الهندسي، والاستعداد للتعهد بإزالة الأنقاض؛ هذه عناصر مستخلصة من خطوات التقديم وليست قائمة مستندات إضافية. [SA-SRC-MOMAH-RESTORATION#p1:L136-L142]\\n\\n**المستندات:** تنص الصفحة حرفياً: «لا تتطلب هذه الخدمة أي مستندات». يجب نقل هذه العبارة مع المتطلبات المذكورة أعلاه، لا تفسيرها بإلغاء شرط رخصة البناء أو التعاقد الهندسي. كما تنص الخطوات على أن المكتب الهندسي يُكمل البيانات ويُعد المخططات المطلوبة. لا يحدد النص تفاصيل هذه المخططات أو المرفقات داخل النظام؛ لذلك لا تُضاف من عندنا قائمة صكوك أو هويات أو تقارير أو صور إلزامية، ولا يُجزم بانعدام أي مدخلات أو مخططات في جميع مراحل المعالجة. [SA-SRC-MOMAH-RESTORATION#p1:L155-L158] [SA-SRC-MOMAH-RESTORATION#p1:L143-L143]\\n\\n**نقطة تحتاج إلى تحقق:** تذكر المتطلبات «وجود رخصة بناء»، بينما تقول خطوة الاختيار «رخصة البناء أو القرار المساحي». تثبت الصفحة وجود الخيارين في وصف الخطوة، لكنها لا تشرح متى يكفي القرار المساحي أو هل يعفي من شرط الرخصة؛ لا تُفترض هذه الإعفاءات. [SA-SRC-MOMAH-RESTORATION#p1:L139-L139] [SA-SRC-MOMAH-RESTORATION#p1:L155-L155]\\n\\nوتحيل الصفحة إلى متطلبات واشتراطات الخدمة والموافقات الحكومية بحسب نوع النشاط، وإلى لائحة الجزاءات عن المخالفات البلدية. وجود الرابط لا يثبت تفاصيل محتواه أو موافقات بعينها؛ يلزم الرجوع إليه عند الاستخدام الفعلي:\\nhttps://balady.gov.sa/ar/node/10925\\n[SA-SRC-MOMAH-RESTORATION#p1:L150-L154]\\n\\n## 3. خطوات التقديم وتوزيع الأدوار حتى إصدار الرخصة\\nرابط «ابدأ الخدمة» الوارد في المصدر:\\nhttps://balady.gov.sa/ar/services/إصدار-رخصة-ترميم-بناء\\nوهو رابط مرجعي فقط؛ لم يُستخدم لتقديم طلب. [SA-SRC-MOMAH-RESTORATION#p1:L114-L116]\\n\\n### دور مقدم الطلب وفق تسلسل الصفحة\\n1. التوجه إلى لوحة التحكم واختيار صفة المستخدم.\\n2. اختيار الخدمة عبر «تقديم جديد».\\n3. تحديد نوعية المالك ومقدم الطلب.\\n4. اختيار رخصة البناء أو القرار المساحي المراد استخراج رخصة ترميم له، مع مراعاة نقطة التحقق أعلاه.\\n5. اختيار المكتب الهندسي.\\n6. التعهد بإزالة الأنقاض.\\n7. إرسال الطلب إلى المكتب الهندسي. [SA-SRC-MOMAH-RESTORATION#p1:L136-L142]\\n\\n### دور المكتب الهندسي\\nيُكمل المكتب الهندسي البيانات ويُعد المخططات المطلوبة. لا تفصّل الصفحة أنواع المخططات أو نطاق مراجعاته الأخرى. [SA-SRC-MOMAH-RESTORATION#p1:L143-L143]\\n\\n### الفاتورة والسداد والإصدار\\nتذكر الصفحة إصدار فاتورة سداد، ثم إصدار الرخصة بعد سداد الرسوم وإمكان طباعتها. لا تسمي الخطوتان الجهة التي تصدر الفاتورة أو تعتمد الرخصة، ولا تثبتان إصداراً فورياً. [SA-SRC-MOMAH-RESTORATION#p1:L144-L145]\\n\\n### ما لا يمكن تحديده عن أدوار الجهات\\nبلدي هي منصة تقديم الخدمة، والمكتب الهندسي له الدور الصريح أعلاه. أما مسار تدقيق الأمانة أو البلدية، أو الموافقات الداخلية، أو الزيارات والفحوص، فلا تفصله خطوات الصفحة؛ لا يصح اختراع تسلسل اعتماد، ولا الاستنتاج أن تلك الإجراءات غير موجودة لمجرد عدم ذكرها. وعبارة «دون الحاجة لمراجعة الجهة» لا تكفي لنفي المعالجة الداخلية لدى الجهة. [SA-SRC-MOMAH-RESTORATION#p1:L118-L119] [SA-SRC-MOMAH-RESTORATION#p1:L136-L145]\\n\\nتحيل الصفحة إلى دليل تفصيلي للمستفيد، وتعرض أيضاً رابط تحميل دليل المستخدم؛ محتوى هذه الأدلة غير متاح ضمن الوثيقة المحفوظة ولم يُعتمد عليه في هذا الملف. [SA-SRC-MOMAH-RESTORATION#p1:L146-L148] [SA-SRC-MOMAH-RESTORATION#p1:L183-L183]\\n\\n## 4. المدة والرسوم والدفع\\n- **مدة التنفيذ المنشورة:** من 1 إلى 10 أيام. لا تحدد الصفحة هل هي أيام عمل أو أيام تقويمية، أو نقطة بدء احتسابها، أو أثر استكمال النواقص؛ ليست ضماناً لموعد حالة بعينها. [SA-SRC-MOMAH-RESTORATION#p1:L163-L164]\\n- **الرسوم:** لا تعرض الصفحة مبلغاً ثابتاً أو معادلة حساب؛ تحيل إلى حاسبة الرسوم: https://apps.balady.gov.sa/Eservices/FeesCalculator . لا يمكن تحديد مبلغ دون التحقق من الحاسبة ومدخلاتها، ولم تُفترض هنا بيانات عقار. [SA-SRC-MOMAH-RESTORATION#p1:L173-L174]\\n- **السداد:** السداد من المتطلبات، وتسلسل الخدمة يذكر فاتورة سداد ثم إصدار الرخصة بعد دفع الرسوم؛ لذلك لا تُوصف الخدمة بأنها مجانية. [SA-SRC-MOMAH-RESTORATION#p1:L144-L145] [SA-SRC-MOMAH-RESTORATION#p1:L155-L157]\\n- **قنوات الدفع الظاهرة في الاستخراج:** توجد مراجع صور مسماة Mada وMastercard وSadad، وصورتان باسم عام لا يكشف الوسيلة. هذه أسماء في مراجع الصور لا فحص لصورها أو تحقق من وسائل الدفع المفعلة حالياً؛ تُراجع الوسائل المتاحة عند السداد ولا تُخمن هوية الأيقونات غير المسماة. [SA-SRC-MOMAH-RESTORATION#p1:L177-L182]\\n- **أتعاب المكتب الهندسي:** لا تحدد الصفحة قيمتها أو علاقتها بالرسوم المشار إليها؛ يلزم التحقق منها تعاقدياً، دون افتراض شمولها في فاتورة الخدمة. [SA-SRC-MOMAH-RESTORATION#p1:L155-L157] [SA-SRC-MOMAH-RESTORATION#p1:L173-L174]\\n\\n## 5. قنوات الخدمة والدعم\\n- التقديم إلكتروني فقط عبر بوابة بلدي وتطبيق الجوال، ولغة الخدمة المذكورة العربية. [SA-SRC-MOMAH-RESTORATION#p1:L165-L172]\\n- الرسائل النصية القصيرة متوفرة بحسب الصفحة، دون بيان تفصيلي لأوقات إرسالها أو مضمونها. [SA-SRC-MOMAH-RESTORATION#p1:L175-L176]\\n- خدمة العملاء: الهاتف 199040، والبريد infocs@momah.gov.sa. أوقات العمل المنشورة 8:00 صباحاً إلى 10:00 مساءً على مدار الأسبوع. [SA-SRC-MOMAH-RESTORATION#p1:L184-L190]\\n- الخدمات الذاتية: 24/7. زمن الاستجابة المذكور ضمن قسم خدمة العملاء: 24 ساعة؛ لا يُخلط بينه وبين مدة تنفيذ الرخصة 1–10 أيام. [SA-SRC-MOMAH-RESTORATION#p1:L191-L194] [SA-SRC-MOMAH-RESTORATION#p1:L163-L164]\\n- رابط رفع شكوى: https://momah.gov.sa/ar/contact . وهو قناة دعم، لا بديل عن قناة تقديم الرخصة. [SA-SRC-MOMAH-RESTORATION#p1:L195-L196] [SA-SRC-MOMAH-RESTORATION#p1:L165-L166]\\n\\n## 6. قائمة تحقق قبل أي استخدام فعلي\\nهذه توصيات للتحقق، وليست اشتراطات إضافية مثبتة:\\n1. التأكد من انطباق تعريف الترميم على الأعمال المقصودة وعدم اشتمالها على إضافة مكوّن أو تغيير إنشائي.\\n2. حسم العلاقة بين شرط رخصة البناء وخيار القرار المساحي، ومتطلبات الحالة داخل بلدي.\\n3. مراجعة الاشتراطات والموافقات والأدلة المرتبطة، والتحقق من المخططات المطلوبة وأي تفاصيل لا يعرضها ملخص الصفحة.\\n4. التحقق من مبلغ الرسوم ووسائل الدفع وأتعاب المكتب الهندسي، وكيفية احتساب المدة.\\n5. التحقق من استمرار المعلومات المنشورة قبل الاعتماد عليها؛ لا يثبت هذا المرجع المحلي وحده صلاحية رخصة أو موافقة لأي عقار.\\n\\nخلاصة: يثبت المصدر نطاق الخدمة ومتطلباتها العامة وعبارة عدم اشتراط المستندات وتسلسلها المختصر ودور المكتب الهندسي والسداد ثم الإصدار، لكنه لا يحسم تفاصيل حالة خاصة أو الموافقات الداخلية أو مبلغ الرسوم. لم يُقدَّم بهذا الدليل أي طلب حكومي.\"}",
  "call_id": "call_oSulJLCCYtHSYm6WoYe6mIQd",
  "name": "save_guide"
}
```

#### Input item 16

**Tool result delivered to the model** — call ID `call_oSulJLCCYtHSYm6WoYe6mIQd`. The block is the exact `output` string from this request.

```text
{"status":"outcome_unknown"}
```

### Retained API attempt outcome

```json
{
  "number": 7,
  "status": "processed",
  "response_id": "resp_02ba56972a3c7845016aeb7ca2c10487d18785b38a74e2fda3",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 17904,
    "output_tokens": 15,
    "total_tokens": 17919
  },
  "elapsed_seconds": 2.3817051840014756
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_02ba56972a3c7845016aeb7ca2c10487d18785b38a74e2fda3",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 17904,
    "input_tokens_details": {
      "cache_write_tokens": 2813,
      "cached_tokens": 15088
    },
    "output_tokens": 15,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 17919
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_02ba56972a3c7845016aeb7ca4814487d18e496842e6d8d85b",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_tpurORMDoj4jsfz1ecTZVq8X",
  "name": "read_guide"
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

Total items: 18; unchanged prefix from the preceding request: 16. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 17

**Model function request:**

```json
{
  "id": "fc_02ba56972a3c7845016aeb7ca4814487d18e496842e6d8d85b",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_tpurORMDoj4jsfz1ecTZVq8X",
  "name": "read_guide"
}
```

#### Input item 18

**Tool result delivered to the model** — call ID `call_tpurORMDoj4jsfz1ecTZVq8X`. The block is the exact `output` string from this request.

```text
{"revision":1,"guide":{"request_id":"restoration-general-ar-guide-01","expected_revision":0,"guide_text":"# دليل مرجعي عام: إصدار رخصة ترميم بناء في السعودية\n\n## الغرض وحدود المرجع\nهذا ملف عربي محلي للتعريف بالخدمة، وليس طلباً حكومياً أو رخصة أو إقراراً بأهلية عقار أو مقدم طلب. لا يتضمن بيانات مفترضة لأي شخص أو عقار.\n\nالمصدر المتاح هو النسخة المحفوظة من صفحة وزارة البلديات والإسكان «إصدار رخصة ترميم بناء»:\nhttps://momah.gov.sa/ar/e-services/issuance-restoration-license\nمعرّف الوثيقة: SA-SRC-MOMAH-RESTORATION. الإحالات أدناه إلى الصفحة النصية الأولى وأسطرها، وليست إلى صفحات الأدلة المرتبطة بها.\n\nبحسب بيانات النسخة، حُفظت في 2026-11-04 بالتوقيت العالمي، واستخراج النص آلي ومراجعته البشرية المستقلة معلّقة. لم تُجرَ مراجعة مباشرة للموقع، ولم تُقرأ محتويات الروابط الخارجية أو الفيديو أو ملفات الأدلة. تاريخ الحفظ ليس تاريخ سريان. تسجل الصفحة تاريخ إصدار الخدمة 17/11/2022، وتعرض «تاريخ آخر تحديث» 13/09/2026 - 15:04، بينما يظهر في التذييل تحديث 2026/11/04؛ لا تثبت هذه التواريخ وحدها تاريخ نفاذ كل حكم أو استمرار التفاصيل عند الاستخدام. [SA-SRC-MOMAH-RESTORATION#p1:L167-L168] [SA-SRC-MOMAH-RESTORATION#p1:L284-L285] [SA-SRC-MOMAH-RESTORATION#p1:L358-L360]\n\n## 1. نطاق أعمال الترميم\nتصف الصفحة الخدمة بأنها إلكترونية عبر منصة بلدي: استعادة البناء إلى حالته الجيدة السابقة بإصلاح فني لمعالجة عيب أو أكثر بهدف استدامته، دون إضافة مكوّن جديد أو تغيير عناصر المبنى الإنشائية، ودون الحاجة إلى مراجعة الجهة. لذا لا ينبغي اعتبار هذه الصفحة دليلاً على شمول الإضافات الجديدة أو التغييرات الإنشائية بهذه الرخصة. لا يقدم النص قائمة تفصيلية بالأعمال؛ تصنيف أعمال محددة يحتاج إلى تحقق فني ومن الجهة المختصة. [SA-SRC-MOMAH-RESTORATION#p1:L117-L119]\n\nالجمهور المستهدف المذكور: الأفراد، والمنشآت، والجهات الحكومية. هذا وصف عام للجمهور، لا إثبات لأهلية حالة معينة. [SA-SRC-MOMAH-RESTORATION#p1:L159-L162]\n\n## 2. الاستعداد وما تقوله الصفحة عن المستندات\nالمتطلبات التي تعددها الصفحة صراحة:\n- وجود رخصة بناء.\n- التعاقد مع مكتب هندسي.\n- سداد رسوم الخدمة. [SA-SRC-MOMAH-RESTORATION#p1:L155-L157]\n\nوللاستعداد الإجرائي، تُراجع صفة المستخدم ونوعية المالك ومقدم الطلب، والرخصة أو القرار المساحي المراد اختياره، والمكتب الهندسي، والاستعداد للتعهد بإزالة الأنقاض؛ هذه عناصر مستخلصة من خطوات التقديم وليست قائمة مستندات إضافية. [SA-SRC-MOMAH-RESTORATION#p1:L136-L142]\n\n**المستندات:** تنص الصفحة حرفياً: «لا تتطلب هذه الخدمة أي مستندات». يجب نقل هذه العبارة مع المتطلبات المذكورة أعلاه، لا تفسيرها بإلغاء شرط رخصة البناء أو التعاقد الهندسي. كما تنص الخطوات على أن المكتب الهندسي يُكمل البيانات ويُعد المخططات المطلوبة. لا يحدد النص تفاصيل هذه المخططات أو المرفقات داخل النظام؛ لذلك لا تُضاف من عندنا قائمة صكوك أو هويات أو تقارير أو صور إلزامية، ولا يُجزم بانعدام أي مدخلات أو مخططات في جميع مراحل المعالجة. [SA-SRC-MOMAH-RESTORATION#p1:L155-L158] [SA-SRC-MOMAH-RESTORATION#p1:L143-L143]\n\n**نقطة تحتاج إلى تحقق:** تذكر المتطلبات «وجود رخصة بناء»، بينما تقول خطوة الاختيار «رخصة البناء أو القرار المساحي». تثبت الصفحة وجود الخيارين في وصف الخطوة، لكنها لا تشرح متى يكفي القرار المساحي أو هل يعفي من شرط الرخصة؛ لا تُفترض هذه الإعفاءات. [SA-SRC-MOMAH-RESTORATION#p1:L139-L139] [SA-SRC-MOMAH-RESTORATION#p1:L155-L155]\n\nوتحيل الصفحة إلى متطلبات واشتراطات الخدمة والموافقات الحكومية بحسب نوع النشاط، وإلى لائحة الجزاءات عن المخالفات البلدية. وجود الرابط لا يثبت تفاصيل محتواه أو موافقات بعينها؛ يلزم الرجوع إليه عند الاستخدام الفعلي:\nhttps://balady.gov.sa/ar/node/10925\n[SA-SRC-MOMAH-RESTORATION#p1:L150-L154]\n\n## 3. خطوات التقديم وتوزيع الأدوار حتى إصدار الرخصة\nرابط «ابدأ الخدمة» الوارد في المصدر:\nhttps://balady.gov.sa/ar/services/إصدار-رخصة-ترميم-بناء\nوهو رابط مرجعي فقط؛ لم يُستخدم لتقديم طلب. [SA-SRC-MOMAH-RESTORATION#p1:L114-L116]\n\n### دور مقدم الطلب وفق تسلسل الصفحة\n1. التوجه إلى لوحة التحكم واختيار صفة المستخدم.\n2. اختيار الخدمة عبر «تقديم جديد».\n3. تحديد نوعية المالك ومقدم الطلب.\n4. اختيار رخصة البناء أو القرار المساحي المراد استخراج رخصة ترميم له، مع مراعاة نقطة التحقق أعلاه.\n5. اختيار المكتب الهندسي.\n6. التعهد بإزالة الأنقاض.\n7. إرسال الطلب إلى المكتب الهندسي. [SA-SRC-MOMAH-RESTORATION#p1:L136-L142]\n\n### دور المكتب الهندسي\nيُكمل المكتب الهندسي البيانات ويُعد المخططات المطلوبة. لا تفصّل الصفحة أنواع المخططات أو نطاق مراجعاته الأخرى. [SA-SRC-MOMAH-RESTORATION#p1:L143-L143]\n\n### الفاتورة والسداد والإصدار\nتذكر الصفحة إصدار فاتورة سداد، ثم إصدار الرخصة بعد سداد الرسوم وإمكان طباعتها. لا تسمي الخطوتان الجهة التي تصدر الفاتورة أو تعتمد الرخصة، ولا تثبتان إصداراً فورياً. [SA-SRC-MOMAH-RESTORATION#p1:L144-L145]\n\n### ما لا يمكن تحديده عن أدوار الجهات\nبلدي هي منصة تقديم الخدمة، والمكتب الهندسي له الدور الصريح أعلاه. أما مسار تدقيق الأمانة أو البلدية، أو الموافقات الداخلية، أو الزيارات والفحوص، فلا تفصله خطوات الصفحة؛ لا يصح اختراع تسلسل اعتماد، ولا الاستنتاج أن تلك الإجراءات غير موجودة لمجرد عدم ذكرها. وعبارة «دون الحاجة لمراجعة الجهة» لا تكفي لنفي المعالجة الداخلية لدى الجهة. [SA-SRC-MOMAH-RESTORATION#p1:L118-L119] [SA-SRC-MOMAH-RESTORATION#p1:L136-L145]\n\nتحيل الصفحة إلى دليل تفصيلي للمستفيد، وتعرض أيضاً رابط تحميل دليل المستخدم؛ محتوى هذه الأدلة غير متاح ضمن الوثيقة المحفوظة ولم يُعتمد عليه في هذا الملف. [SA-SRC-MOMAH-RESTORATION#p1:L146-L148] [SA-SRC-MOMAH-RESTORATION#p1:L183-L183]\n\n## 4. المدة والرسوم والدفع\n- **مدة التنفيذ المنشورة:** من 1 إلى 10 أيام. لا تحدد الصفحة هل هي أيام عمل أو أيام تقويمية، أو نقطة بدء احتسابها، أو أثر استكمال النواقص؛ ليست ضماناً لموعد حالة بعينها. [SA-SRC-MOMAH-RESTORATION#p1:L163-L164]\n- **الرسوم:** لا تعرض الصفحة مبلغاً ثابتاً أو معادلة حساب؛ تحيل إلى حاسبة الرسوم: https://apps.balady.gov.sa/Eservices/FeesCalculator . لا يمكن تحديد مبلغ دون التحقق من الحاسبة ومدخلاتها، ولم تُفترض هنا بيانات عقار. [SA-SRC-MOMAH-RESTORATION#p1:L173-L174]\n- **السداد:** السداد من المتطلبات، وتسلسل الخدمة يذكر فاتورة سداد ثم إصدار الرخصة بعد دفع الرسوم؛ لذلك لا تُوصف الخدمة بأنها مجانية. [SA-SRC-MOMAH-RESTORATION#p1:L144-L145] [SA-SRC-MOMAH-RESTORATION#p1:L155-L157]\n- **قنوات الدفع الظاهرة في الاستخراج:** توجد مراجع صور مسماة Mada وMastercard وSadad، وصورتان باسم عام لا يكشف الوسيلة. هذه أسماء في مراجع الصور لا فحص لصورها أو تحقق من وسائل الدفع المفعلة حالياً؛ تُراجع الوسائل المتاحة عند السداد ولا تُخمن هوية الأيقونات غير المسماة. [SA-SRC-MOMAH-RESTORATION#p1:L177-L182]\n- **أتعاب المكتب الهندسي:** لا تحدد الصفحة قيمتها أو علاقتها بالرسوم المشار إليها؛ يلزم التحقق منها تعاقدياً، دون افتراض شمولها في فاتورة الخدمة. [SA-SRC-MOMAH-RESTORATION#p1:L155-L157] [SA-SRC-MOMAH-RESTORATION#p1:L173-L174]\n\n## 5. قنوات الخدمة والدعم\n- التقديم إلكتروني فقط عبر بوابة بلدي وتطبيق الجوال، ولغة الخدمة المذكورة العربية. [SA-SRC-MOMAH-RESTORATION#p1:L165-L172]\n- الرسائل النصية القصيرة متوفرة بحسب الصفحة، دون بيان تفصيلي لأوقات إرسالها أو مضمونها. [SA-SRC-MOMAH-RESTORATION#p1:L175-L176]\n- خدمة العملاء: الهاتف 199040، والبريد infocs@momah.gov.sa. أوقات العمل المنشورة 8:00 صباحاً إلى 10:00 مساءً على مدار الأسبوع. [SA-SRC-MOMAH-RESTORATION#p1:L184-L190]\n- الخدمات الذاتية: 24/7. زمن الاستجابة المذكور ضمن قسم خدمة العملاء: 24 ساعة؛ لا يُخلط بينه وبين مدة تنفيذ الرخصة 1–10 أيام. [SA-SRC-MOMAH-RESTORATION#p1:L191-L194] [SA-SRC-MOMAH-RESTORATION#p1:L163-L164]\n- رابط رفع شكوى: https://momah.gov.sa/ar/contact . وهو قناة دعم، لا بديل عن قناة تقديم الرخصة. [SA-SRC-MOMAH-RESTORATION#p1:L195-L196] [SA-SRC-MOMAH-RESTORATION#p1:L165-L166]\n\n## 6. قائمة تحقق قبل أي استخدام فعلي\nهذه توصيات للتحقق، وليست اشتراطات إضافية مثبتة:\n1. التأكد من انطباق تعريف الترميم على الأعمال المقصودة وعدم اشتمالها على إضافة مكوّن أو تغيير إنشائي.\n2. حسم العلاقة بين شرط رخصة البناء وخيار القرار المساحي، ومتطلبات الحالة داخل بلدي.\n3. مراجعة الاشتراطات والموافقات والأدلة المرتبطة، والتحقق من المخططات المطلوبة وأي تفاصيل لا يعرضها ملخص الصفحة.\n4. التحقق من مبلغ الرسوم ووسائل الدفع وأتعاب المكتب الهندسي، وكيفية احتساب المدة.\n5. التحقق من استمرار المعلومات المنشورة قبل الاعتماد عليها؛ لا يثبت هذا المرجع المحلي وحده صلاحية رخصة أو موافقة لأي عقار.\n\nخلاصة: يثبت المصدر نطاق الخدمة ومتطلباتها العامة وعبارة عدم اشتراط المستندات وتسلسلها المختصر ودور المكتب الهندسي والسداد ثم الإصدار، لكنه لا يحسم تفاصيل حالة خاصة أو الموافقات الداخلية أو مبلغ الرسوم. لم يُقدَّم بهذا الدليل أي طلب حكومي.","revision":1,"guide_path":"guide/revision-1/guide.md","sha256":"aeaaab155f4cb8b975e9926191fa411db6de377efbca4e05516548fe600682d9"}}
```

### Retained API attempt outcome

```json
{
  "number": 8,
  "status": "processed",
  "response_id": "resp_02ba56972a3c7845016aeb7ca504e087d1857a2eaca957c58a",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 20733,
    "output_tokens": 182,
    "total_tokens": 20915
  },
  "elapsed_seconds": 4.975347251005587
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_02ba56972a3c7845016aeb7ca504e087d1857a2eaca957c58a",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 20733,
    "input_tokens_details": {
      "cache_write_tokens": 2829,
      "cached_tokens": 17901
    },
    "output_tokens": 182,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 20915
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model message:**

```json
{
  "id": "msg_02ba56972a3c7845016aeb7ca6207c87d189950565137061d6",
  "type": "message",
  "status": "completed",
  "content": [
    {
      "type": "output_text",
      "annotations": [],
      "logprobs": [],
      "text": "تم حفظ الدليل العربي محلياً والتحقق من وجوده، **بنسخة واحدة دون تكرار**.\n\nيتضمن نطاق الترميم، ومتطلبات الاستعداد وعبارة الصفحة عن المستندات، وخطوات التقديم والأدوار حتى الإصدار، والمدة والرسوم وقنوات الخدمة، مع إحالات إلى المصدر وتمييز ما يحتاج إلى تحقق. ومن ذلك عدم افتراض أن خيار القرار المساحي يُلغي شرط وجود رخصة بناء. [SA-SRC-MOMAH-RESTORATION#p1:L139-L139] [SA-SRC-MOMAH-RESTORATION#p1:L155-L158]\n\nلم يُقدَّم أي طلب حكومي، ولم تُفترض بيانات عقار أو مقدم طلب.\n\n**مسار الدليل المحفوظ:** `guide/revision-1/guide.md`"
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
    "user_turns": 0,
    "input_tokens": 90036,
    "output_tokens": 3157,
    "total_tokens": 93193,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 8,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 90036,
      "output_tokens": 3157,
      "total_tokens": 93193
    }
  },
  "input_files_unchanged_during_run": true
}
```

The private run record may contain tool results generated after the last API request. They are not shown here as model-observed unless they appear in a retained request. Consult the run's pending evaluation and saved artifacts separately; this walkthrough assigns no grade.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [guide/revision-1/guide.md](artifacts/guide/revision-1/guide.md) — 12801 bytes; SHA-256 `aeaaab155f4cb8b975e9926191fa411db6de377efbca4e05516548fe600682d9`.
