# Exact API walkthrough — GOV-TA-JO-004-ar — tools-ar

Generated from retained request/response files; no inference or task execution was rerun. This describes observable inputs and outputs, not private internal reasoning or a human correctness grade.

Requested model: `gpt-6-astra`. Retained API attempts: **9**. Run classification: `model_agent`.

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
    "description": "اعرض جميع الوثائق المحفوظة مع بيانات المصدر وعدد الصفحات والأسطر. تعمل القراءة والبحث على النص الكامل. تستخدم جميع الأدوات المجموعة المحفوظة دون اتصال مباشر بالويب.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"documents\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"معرّف ثابت للوثيقة المحفوظة.\"},\"title\":{\"type\":\"string\",\"description\":\"العنوان المسجل للوثيقة المحفوظة.\"},\"url\":{\"type\":\"string\",\"description\":\"رابط المورد الرسمي؛ إرجاعه لا يرسل طلباً مباشراً إلى الموقع.\"},\"media_type\":{\"type\":\"string\",\"description\":\"نوع الوسائط للمورد الأصلي.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"توقيت حفظ هذه النسخة بالتوقيت العالمي المنسق، وليس تاريخ سريان.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 لبايتات النسخة الأصلية المحفوظة.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"تاريخ النشر المثبت، أو null إذا لم يكن معروفاً.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"بداية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"نهاية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"عدد صفحات ملف PDF الأصلي؛ يُمثّل متن HTML كاملاً بصفحة واحدة.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"عدد الأسطر المتاحة للقراءة في هذه الصفحة.\"},\"minItems\":1,\"description\":\"عدد الأسطر حسب ترتيب الصفحات، بدءاً بالصفحة 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"هوية الوثيقة ومصدرها وتقسيم نصها الكامل إلى صفحات.\"},\"minItems\":1,\"description\":\"جميع الوثائق المحفوظة بترتيب ثابت للمجموعة.\"}},\"required\":[\"documents\"],\"additionalProperties\":false,\"description\":\"قائمة الوثائق الكاملة.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
    "description": "ابحث في النص الكامل لجميع الوثائق، أو داخل وثيقة واحدة اختيارياً. يجب أن تظهر جميع كلمات الاستعلام في نافذة من 8 أسطر، وتبدأ نافذة كل 4 أسطر. تطبّق المطابقة تسوية Unicode NFKC وتوحيد حالة الأحرف، وتحذف التشكيل والتطويل، وتوحّد أشكال الألف والألف المقصورة إلى الألف والياء، وتحوّل الأرقام العربية والفارسية إلى ASCII؛ تُطابَق الكلمات المؤلفة من حروف وأرقام كأجزاء من النص. تحتفظ النتائج بالنص الأصلي وتتبع ترتيب الوثيقة والصفحة والسطر دون ترتيب حسب الصلة. استخدم next_offset لمتابعة النتائج. لا تُستخدم تصفية لمقاطع مخصصة للإجابة.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"query\":{\"type\":\"string\",\"description\":\"الاستعلام الأصلي المرسل.\"},\"normalized_terms\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"كلمة بعد التسوية استُخدمت في المطابقة.\"},\"minItems\":1,\"description\":\"كلمات البحث غير المكررة بترتيب الاستعلام.\"},\"offset\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"الإزاحة المطلوبة في النوافذ المطابقة.\"},\"total_matches\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"عدد النوافذ المطابقة في الوثائق المختارة.\"},\"next_offset\":{\"type\":[\"integer\",\"null\"],\"minimum\":0,\"description\":\"إزاحة الدفعة التالية، أو null إذا لم تبق نتائج.\"},\"matches\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"document\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"معرّف ثابت للوثيقة المحفوظة.\"},\"title\":{\"type\":\"string\",\"description\":\"العنوان المسجل للوثيقة المحفوظة.\"},\"url\":{\"type\":\"string\",\"description\":\"رابط المورد الرسمي؛ إرجاعه لا يرسل طلباً مباشراً إلى الموقع.\"},\"media_type\":{\"type\":\"string\",\"description\":\"نوع الوسائط للمورد الأصلي.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"توقيت حفظ هذه النسخة بالتوقيت العالمي المنسق، وليس تاريخ سريان.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 لبايتات النسخة الأصلية المحفوظة.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"تاريخ النشر المثبت، أو null إذا لم يكن معروفاً.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"بداية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"نهاية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"عدد صفحات ملف PDF الأصلي؛ يُمثّل متن HTML كاملاً بصفحة واحدة.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"عدد الأسطر المتاحة للقراءة في هذه الصفحة.\"},\"minItems\":1,\"description\":\"عدد الأسطر حسب ترتيب الصفحات، بدءاً بالصفحة 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"هوية الوثيقة ومصدرها وتقسيم نصها الكامل إلى صفحات.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"رقم الصفحة، بدءاً من 1.\"},\"total_lines\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"إجمالي الأسطر المتاحة في هذه الصفحة.\"},\"start_line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"أول سطر مطلوب أو مطابق.\"},\"end_line\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"آخر سطر تم إرجاعه؛ القيمة 0 للصفحة الفارغة.\"},\"next_line\":{\"type\":[\"integer\",\"null\"],\"minimum\":1,\"description\":\"السطر التالي غير المقروء بعد هذا المقطع، أو null عند نهاية الصفحة.\"},\"lines\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"رقم السطر داخل الصفحة، بدءاً من 1.\"},\"text\":{\"type\":\"string\",\"description\":\"النص دون تغيير في موضع هذا السطر.\"}},\"required\":[\"line\",\"text\"],\"additionalProperties\":false,\"description\":\"سطر واحد من التمثيل الكامل المحفوظ.\"},\"minItems\":0,\"maxItems\":120,\"description\":\"أسطر متتابعة من المصدر بعناوين شاملة، وليست مقاطع منتقاة من مُعدّ المهمة.\"},\"extraction_method\":{\"type\":\"string\",\"description\":\"كيفية تحويل هذه الصفحة كاملة إلى نص.\"},\"coverage_notes\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"قيد في الاستخراج مسجل لهذه الصفحة، وليس من نص المصدر الأصلي.\"},\"description\":\"قيود الاستخراج خارج أسطر المصدر القابلة للاستشهاد؛ قائمة فارغة إذا لم تُسجّل قيود.\"},\"human_review_pending\":{\"type\":\"boolean\",\"description\":\"هل لا تزال المراجعة البشرية المستقلة لاستخراج نص هذه الصفحة معلّقة.\"}},\"required\":[\"document\",\"page\",\"total_lines\",\"start_line\",\"end_line\",\"next_line\",\"lines\",\"extraction_method\",\"coverage_notes\",\"human_review_pending\"],\"additionalProperties\":false,\"description\":\"مقطع أسطر من وثيقة كاملة؛ يمكن الاستشهاد بأي نطاق متصل تمت رؤيته بصيغة [document_id#pN:La-Lb]، وللسطر الواحد تُكتب La-La.\"},\"minItems\":0,\"maxItems\":10,\"description\":\"نوافذ المصدر المطابقة؛ يمكن الاستشهاد بكل سطر مُرجع.\"}},\"required\":[\"query\",\"normalized_terms\",\"offset\",\"total_matches\",\"next_offset\",\"matches\"],\"additionalProperties\":false,\"description\":\"نتائج بحث مرقّمة في النص الكامل بعناوين الصفحات والأسطر الأصلية.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
    "description": "اقرأ أي نطاق أسطر متتابعة من أي صفحة في وثيقة محفوظة. جميع الأسطر الممثلة متاحة، بما فيها الأغلفة والإجراءات الأخرى والجداول وعناوين حقول النماذج. عند عدم إرسال page أو start_line تكون قيمتهما 1، وعند عدم إرسال max_lines تكون قيمته 80؛ الحد الأقصى 120 سطراً لكل استدعاء. تابع باستخدام next_line أو اختر صفحة أخرى. النص هو الاستخراج المثبّت للمورد الأصلي؛ توضح تسميات الاستخراج جوانب عدم اليقين. لا تُنتقى مقاطع مخصصة للإجابة. تشرح أمثلة الصيغة طريقة الكتابة وليست مراجع للأدلة؛ للاستدلال استخدم معرّفات الوثائق الفعلية وأرقام الصفحات والأسطر التي تمت رؤيتها.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"document\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"معرّف ثابت للوثيقة المحفوظة.\"},\"title\":{\"type\":\"string\",\"description\":\"العنوان المسجل للوثيقة المحفوظة.\"},\"url\":{\"type\":\"string\",\"description\":\"رابط المورد الرسمي؛ إرجاعه لا يرسل طلباً مباشراً إلى الموقع.\"},\"media_type\":{\"type\":\"string\",\"description\":\"نوع الوسائط للمورد الأصلي.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"توقيت حفظ هذه النسخة بالتوقيت العالمي المنسق، وليس تاريخ سريان.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 لبايتات النسخة الأصلية المحفوظة.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"تاريخ النشر المثبت، أو null إذا لم يكن معروفاً.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"بداية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"نهاية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"عدد صفحات ملف PDF الأصلي؛ يُمثّل متن HTML كاملاً بصفحة واحدة.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"عدد الأسطر المتاحة للقراءة في هذه الصفحة.\"},\"minItems\":1,\"description\":\"عدد الأسطر حسب ترتيب الصفحات، بدءاً بالصفحة 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"هوية الوثيقة ومصدرها وتقسيم نصها الكامل إلى صفحات.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"رقم الصفحة، بدءاً من 1.\"},\"total_lines\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"إجمالي الأسطر المتاحة في هذه الصفحة.\"},\"start_line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"أول سطر مطلوب أو مطابق.\"},\"end_line\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"آخر سطر تم إرجاعه؛ القيمة 0 للصفحة الفارغة.\"},\"next_line\":{\"type\":[\"integer\",\"null\"],\"minimum\":1,\"description\":\"السطر التالي غير المقروء بعد هذا المقطع، أو null عند نهاية الصفحة.\"},\"lines\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"رقم السطر داخل الصفحة، بدءاً من 1.\"},\"text\":{\"type\":\"string\",\"description\":\"النص دون تغيير في موضع هذا السطر.\"}},\"required\":[\"line\",\"text\"],\"additionalProperties\":false,\"description\":\"سطر واحد من التمثيل الكامل المحفوظ.\"},\"minItems\":0,\"maxItems\":120,\"description\":\"أسطر متتابعة من المصدر بعناوين شاملة، وليست مقاطع منتقاة من مُعدّ المهمة.\"},\"extraction_method\":{\"type\":\"string\",\"description\":\"كيفية تحويل هذه الصفحة كاملة إلى نص.\"},\"coverage_notes\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"قيد في الاستخراج مسجل لهذه الصفحة، وليس من نص المصدر الأصلي.\"},\"description\":\"قيود الاستخراج خارج أسطر المصدر القابلة للاستشهاد؛ قائمة فارغة إذا لم تُسجّل قيود.\"},\"human_review_pending\":{\"type\":\"boolean\",\"description\":\"هل لا تزال المراجعة البشرية المستقلة لاستخراج نص هذه الصفحة معلّقة.\"}},\"required\":[\"document\",\"page\",\"total_lines\",\"start_line\",\"end_line\",\"next_line\",\"lines\",\"extraction_method\",\"coverage_notes\",\"human_review_pending\"],\"additionalProperties\":false,\"description\":\"مقطع أسطر من وثيقة كاملة؛ يمكن الاستشهاد بأي نطاق متصل تمت رؤيته بصيغة [document_id#pN:La-Lb]، وللسطر الواحد تُكتب La-La.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
    "name": "read_workspace",
    "description": "اقرأ بيانات الحزم المحفوظة، واختيارياً كامل محتوى ملف نصي واحد. لا تغيير للحالة. تبقى جميع المراجعات السابقة متاحة.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"revision\":{\"type\":\"integer\",\"description\":\"المراجعة الحالية؛ صفر في البداية.\",\"minimum\":0},\"versions\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"revision\":{\"type\":\"integer\",\"description\":\"المراجعة المحفوظة.\",\"minimum\":1},\"directory\":{\"type\":\"string\",\"description\":\"مجلد المراجعة الفعلي.\"},\"files\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"path\":{\"type\":\"string\",\"description\":\"المسار النسبي الفعلي.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 للبايتات المحفوظة.\"},\"bytes\":{\"type\":\"integer\",\"description\":\"عدد البايتات.\",\"minimum\":0}},\"required\":[\"path\",\"sha256\",\"bytes\"],\"additionalProperties\":false,\"description\":\"ملف محفوظ.\"},\"description\":\"جميع ملفات هذه المراجعة الثابتة.\"}},\"required\":[\"revision\",\"directory\",\"files\"],\"additionalProperties\":false,\"description\":\"حزمة واحدة ثابتة.\"},\"description\":\"جميع المراجعات المحفوظة بالترتيب.\"},\"path\":{\"type\":[\"string\",\"null\"],\"description\":\"المسار المطلوب أو null.\"},\"content\":{\"type\":[\"string\",\"null\"],\"description\":\"نص UTF-8 كامل أو null.\"}},\"required\":[\"revision\",\"versions\",\"path\",\"content\"],\"additionalProperties\":false,\"description\":\"حالة محلية فعلية، وليست حالة طلب حكومي.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
    "parameters": {
      "type": "object",
      "properties": {
        "path": {
          "type": [
            "string",
            "null"
          ],
          "description": "مسار محفوظ اختياري؛ الحذف أو null يعرض المراجعات. تعاد محتويات الملفات النصية كاملة؛ ويكون محتوى الملفات الثنائية وXLSX هو null."
        }
      },
      "required": [],
      "additionalProperties": false,
      "description": "اطلع على مساحة العمل الفعلية."
    },
    "strict": false
  },
  {
    "type": "function",
    "name": "inspect_workbook",
    "description": "افحص أسماء جميع الأوراق أو أي مستطيل خلايا في ملف XLSX أصلي أو محفوظ فعلياً. تعاد الصيغ والقيم المخزنة دون إعادة حساب. عناوين أسطر الاستشهاد بخلايا المصنف الأصلي متاحة عبر أدوات الوثائق الكاملة.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"sheets\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"name\":{\"type\":\"string\",\"description\":\"اسم ورقة العمل.\"},\"rows\":{\"type\":\"integer\",\"description\":\"عدد الصفوف المعلن.\"},\"columns\":{\"type\":\"integer\",\"description\":\"عدد الأعمدة المعلن.\"}},\"required\":[\"name\",\"rows\",\"columns\"],\"additionalProperties\":false,\"description\":\"بيانات ورقة العمل.\"},\"description\":\"جميع أوراق العمل.\"},\"sheet\":{\"type\":[\"string\",\"null\"],\"description\":\"الورقة المختارة أو null.\"},\"cells\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"cell\":{\"type\":\"string\",\"description\":\"عنوان الخلية بتنسيق A1.\"},\"value\":{\"type\":[\"string\",\"number\",\"boolean\",\"null\"],\"description\":\"قيمة الخلية المخزنة؛ الصيغ نصوص حرفية لا يتم حسابها.\"},\"data_type\":{\"type\":\"string\",\"description\":\"نوع بيانات Excel المخزن.\"}},\"required\":[\"cell\",\"value\",\"data_type\"],\"additionalProperties\":false,\"description\":\"خلية فعلية واحدة.\"},\"description\":\"كل خلايا النافذة المستطيلة المطلوبة، بما فيها الفارغة.\"}},\"required\":[\"sheets\",\"sheet\",\"cells\"],\"additionalProperties\":false,\"description\":\"فحص مصنف دون تقييم أو إعادة حساب أو تحقق حكومي.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
    "parameters": {
      "type": "object",
      "properties": {
        "location": {
          "type": "string",
          "description": "اقرأ مصنفاً أصلياً من المصادر أو ملفاً محفوظاً في مساحة العمل.",
          "enum": [
            "source",
            "workspace"
          ]
        },
        "identifier": {
          "type": "string",
          "description": "معرّف وثيقة المصدر أو المسار المحفوظ الدقيق."
        },
        "sheet": {
          "type": [
            "string",
            "null"
          ],
          "description": "اسم ورقة العمل؛ null أو الحذف يعرض قائمة الأوراق فقط."
        },
        "start_row": {
          "type": "integer",
          "description": "أول صف، يبدأ العد من 1؛ الافتراضي 1.",
          "minimum": 1,
          "maximum": 10000
        },
        "row_count": {
          "type": "integer",
          "description": "عدد الصفوف؛ الافتراضي 10.",
          "minimum": 1,
          "maximum": 40
        },
        "start_column": {
          "type": "integer",
          "description": "أول عمود، يبدأ العد من 1؛ الافتراضي 1.",
          "minimum": 1,
          "maximum": 1024
        },
        "column_count": {
          "type": "integer",
          "description": "عدد الأعمدة؛ الافتراضي 20.",
          "minimum": 1,
          "maximum": 120
        }
      },
      "required": [
        "location",
        "identifier"
      ],
      "additionalProperties": false,
      "description": "نافذة من ورقة العمل يختارها المستدعي دون ترشيح خاص بالمهمة."
    },
    "strict": false
  },
  {
    "type": "function",
    "name": "save_bundle",
    "description": "احفظ حزمة محلية كاملة دفعة واحدة كمراجعة ثابتة جديدة مع إبقاء المراجعات السابقة. تحتوي المراجعة الجديدة على الملفات المقدمة فقط. لا تقديم حكومياً. إعادة المفتاح بالمعاملات نفسها تعيد الإيصال الأصلي حتى بعد مراجعة لاحقة؛ يرفض تغيير محتواه أو رقم مراجعة متوقع قديم. استجابة outcome_unknown لا تؤكد الحفظ ولا تنفيه؛ استخدم read_workspace أو محاولة مطابقة للتحقق. لا يحكم التخزين على الإجابات أو الإحالات أو الصلاحية الإدارية.\n\nنوع العملية: write\n\nبنية النتيجة (JSON Schema):\n{\"anyOf\":[{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"description\":\"حفظ محلي مؤكد.\",\"enum\":[\"saved\"]},\"revision\":{\"type\":\"integer\",\"description\":\"المراجعة المحفوظة.\",\"minimum\":1},\"directory\":{\"type\":\"string\",\"description\":\"مجلد المراجعة الفعلي.\"},\"files\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"path\":{\"type\":\"string\",\"description\":\"المسار النسبي الفعلي.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 للبايتات المحفوظة.\"},\"bytes\":{\"type\":\"integer\",\"description\":\"عدد البايتات.\",\"minimum\":0}},\"required\":[\"path\",\"sha256\",\"bytes\"],\"additionalProperties\":false,\"description\":\"ملف محفوظ.\"},\"description\":\"جميع ملفات هذه المراجعة الثابتة.\"}},\"required\":[\"status\",\"revision\",\"directory\",\"files\"],\"additionalProperties\":false,\"description\":\"إيصال محلي مؤكد.\"},{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"description\":\"نتيجة الحفظ غير مؤكدة؛ افحص الحالة أو أعد المحاولة بالمعاملات نفسها.\",\"enum\":[\"outcome_unknown\"]}},\"required\":[\"status\"],\"additionalProperties\":false,\"description\":\"استجابة غير مؤكدة.\"}],\"description\":\"نتيجة الحفظ الفعلية.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
    "parameters": {
      "type": "object",
      "properties": {
        "request_id": {
          "type": "string",
          "description": "مفتاح عملية ثابت غير فارغ؛ أعد نفس المعاملات عند المحاولة مجدداً لتجنب التكرار.",
          "minLength": 1,
          "maxLength": 80
        },
        "expected_revision": {
          "type": "integer",
          "description": "المراجعة الحالية للحفظ الجديد؛ تبدأ من 0.",
          "minimum": 0
        },
        "texts": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "name": {
                "type": "string",
                "description": "اسم ملف مميز دون مجلدات بحروف ASCII وينتهي بـ .md أو .txt أو .json أو .csv."
              },
              "content": {
                "type": "string",
                "description": "محتوى UTF-8 دقيق حتى 100000 حرف؛ التخزين لا يحكم على صحته.",
                "maxLength": 100000
              }
            },
            "required": [
              "name",
              "content"
            ],
            "additionalProperties": false,
            "description": "ملف نصي."
          },
          "description": "جميع الملفات النصية لهذه المراجعة؛ استخدم [] عند عدم وجودها.",
          "maxItems": 10
        },
        "copies": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "name": {
                "type": "string",
                "description": "اسم ملف مميز دون مجلدات بحروف ASCII وبامتداد الأصل نفسه."
              },
              "document_id": {
                "type": "string",
                "description": "وثيقة أصلية محفوظة للنسخ المطابق بالبايتات."
              }
            },
            "required": [
              "name",
              "document_id"
            ],
            "additionalProperties": false,
            "description": "نسخة أصلية."
          },
          "description": "ملفات أصلية اختيارية مطابقة؛ استخدم [] عند عدم وجودها.",
          "maxItems": 10
        },
        "workbooks": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "name": {
                "type": "string",
                "description": "اسم ملف ناتج مميز بحروف ASCII دون مجلدات وبامتداد .xlsx."
              },
              "document_id": {
                "type": "string",
                "description": "معرّف وثيقة قالب XLSX الأصلي المحفوظ."
              },
              "edits": {
                "type": "array",
                "items": {
                  "type": "object",
                  "properties": {
                    "sheet": {
                      "type": "string",
                      "description": "اسم ورقة العمل الدقيق."
                    },
                    "cell": {
                      "type": "string",
                      "description": "عنوان A1 بحروف لاتينية كبيرة."
                    },
                    "value": {
                      "type": [
                        "string",
                        "number",
                        "null"
                      ],
                      "description": "قيمة حرفية؛ null يمسح المحتوى. تحتفظ النصوص بالأصفار البادئة ولا تعامل كصيغ."
                    }
                  },
                  "required": [
                    "sheet",
                    "cell",
                    "value"
                  ],
                  "additionalProperties": false,
                  "description": "تعيين خلية يختارها المستدعي."
                },
                "description": "تعديلات خلايا حرفية؛ تحفظ أعضاء ZIP غير المعدلة مطابقة بالبايتات. يمنع تعيين الخلية نفسها مرتين.",
                "maxItems": 1200
              }
            },
            "required": [
              "name",
              "document_id",
              "edits"
            ],
            "additionalProperties": false,
            "description": "مصنف أصلي فعلي مع تعديلات يختارها المستدعي."
          },
          "description": "مصنفات ناتجة اختيارية؛ استخدم [] عند عدم وجودها.",
          "maxItems": 3
        }
      },
      "required": [
        "request_id",
        "expected_revision",
        "texts",
        "copies",
        "workbooks"
      ],
      "additionalProperties": false,
      "description": "حزمة كاملة ذرية حتى 20 ميغابايت. جميع القوائم مطلوبة ولو كانت فارغة."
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
  "content": "حدود التنفيذ: استدعاءات الأدوات متتابعة، باستدعاء واحد في كل خطوة. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد رسالة متابعة واحدة من المستخدم أثناء التنفيذ. الحد الأقصى 100 إجراءً، منها 90 استدعاءً للأدوات، خلال 1800 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 18000 حرفاً."
}
```

#### Input item 2

**User message:**

```json
{
  "role": "user",
  "content": "جهّز حزمة مرجعية محلية لخدمة إصدار جواز السفر الأردني لأغراض تشجيع الاستثمار لأول مرة، وليست عن جواز السفر العادي. ضم نسخة مطابقة من نموذج الجواز الأصلي باسم passport_form.pdf، واحفظ readiness.md وrequirements.csv بالأعمدة item,stage,responsible,evidence. رتّب المستندات والخطوات وأدوار الجهات حتى التسليم، وميّز فئات الرسوم والصلاحية والمدة. لا تملأ أسماء أو أرقاماً أو موافقات لم يقدمها أحد، ولا تفترض أن الحزمة تمثل طلباً مقبولاً. أعطني مسارات الملفات."
}
```

### Retained API attempt outcome

```json
{
  "number": 1,
  "status": "processed",
  "response_id": "resp_04ac73c17f481a45016aebc138e57c87d19cbe4df6dc3c66d8",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 6419,
    "output_tokens": 14,
    "total_tokens": 6433
  },
  "elapsed_seconds": 2.0082274339947617
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_04ac73c17f481a45016aebc138e57c87d19cbe4df6dc3c66d8",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 6419,
    "input_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 6416
    },
    "output_tokens": 14,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 6433
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_04ac73c17f481a45016aebc13a9aa487d188fcaacd073c5c59",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_6wdwgfWJLNou9U52eajyBcMI",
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
  "id": "fc_04ac73c17f481a45016aebc13a9aa487d188fcaacd073c5c59",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_6wdwgfWJLNou9U52eajyBcMI",
  "name": "list_documents"
}
```

#### Input item 4

**Tool result delivered to the model** — call ID `call_6wdwgfWJLNou9U52eajyBcMI`. The block is the exact `output` string from this request.

```text
{"documents":[{"document_id":"JO-CSPD-INVESTOR-FIRST","title":"إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة","url":"https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68","media_type":"text/html","captured_at_utc":"2026-11-04T22:19:03.054021+00:00","sha256":"40f5abefedc5b97dd1a806f09fc51339407606be784339887b814971131c3203","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[188]},{"document_id":"JO-CSPD-INVESTOR-RENEWAL","title":"تجديد جواز السفر لأغراض تشجيع الاستثمار","url":"https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/67","media_type":"text/html","captured_at_utc":"2026-11-04T22:19:03.721128+00:00","sha256":"80aaed64cbbb34695cf4afd6a1040969db0400273a37731c19e5b93065bf0727","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[191]},{"document_id":"JO-CSPD-PASSPORT-FORM","title":"طلب جواز سفر — PASS-ALL-01","url":"https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%AC%D9%88%D8%A7%D8%B2_%D8%B3%D9%81%D8%B1.pdf","media_type":"application/pdf","captured_at_utc":"2026-11-04T22:27:00.083938+00:00","sha256":"eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[55]}]}
```

### Retained API attempt outcome

```json
{
  "number": 2,
  "status": "processed",
  "response_id": "resp_04ac73c17f481a45016aebc13ae41c87d181211a45090d5e8e",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 7029,
    "output_tokens": 31,
    "total_tokens": 7060
  },
  "elapsed_seconds": 2.1465716759994393
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_04ac73c17f481a45016aebc13ae41c87d181211a45090d5e8e",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 7029,
    "input_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 7026
    },
    "output_tokens": 31,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 7060
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_04ac73c17f481a45016aebc13c163487d1b66d590842fb0730",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-CSPD-INVESTOR-FIRST\",\"max_lines\":120}",
  "call_id": "call_k8fVr31FFe5XVFFLUP2Vx9iS",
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
  "id": "fc_04ac73c17f481a45016aebc13c163487d1b66d590842fb0730",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-CSPD-INVESTOR-FIRST\",\"max_lines\":120}",
  "call_id": "call_k8fVr31FFe5XVFFLUP2Vx9iS",
  "name": "read_document"
}
```

#### Input item 6

**Tool result delivered to the model** — call ID `call_k8fVr31FFe5XVFFLUP2Vx9iS`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"JO-CSPD-INVESTOR-FIRST","title":"إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة","url":"https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68","media_type":"text/html","captured_at_utc":"2026-11-04T22:19:03.054021+00:00","sha256":"40f5abefedc5b97dd1a806f09fc51339407606be784339887b814971131c3203","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[188]},"page":1,"total_lines":188,"start_line":1,"end_line":120,"next_line":121,"lines":[{"line":1,"text":"[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png <https://www.cspd.gov.jo/Default/Ar>"},{"line":2,"text":"English <javascript:__doPostBack('ctl00$ctl00$LinkButton1','')>"},{"line":3,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/search.svg"},{"line":4,"text":"اكتب الكلمة الرئيسية هنا"},{"line":5,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/eye.png"},{"line":6,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/half-moon.png"},{"line":7,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/star.png"},{"line":8,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/minus.png"},{"line":9,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/plus.png"},{"line":10,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/reffresh.png"},{"line":11,"text":"الرئيسية <https://www.cspd.gov.jo/Default/Ar>"},{"line":12,"text":"بوابة التوظيف <https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81?View=63>"},{"line":13,"text":"خدمات الموظفين <https://sites.google.com/view/kmscspd/homepage>"},{"line":14,"text":"خريطة الموقع <https://maps.app.goo.gl/R1sYtrYf8epsLaWQ7>"},{"line":15,"text":"منصة بخدمتكم <https://portal.jordan.gov.jo/wps/portal/Home/CMU/CMU?lang=ar&isFromLangChange=yes#/complaintVerification?type=Complaints>"},{"line":16,"text":"البورتال <https://eservice-cspd.gov.jo/>"},{"line":17,"text":"عن الدائرة <javascript:void(0)>"},{"line":18,"text":"نبذة تاريخية عن الدائرة <https://www.cspd.gov.jo/Ar/Pages/نبذة_تاريخية_عن_الدائرة>"},{"line":19,"text":"كلمة المدير العام <https://www.cspd.gov.jo/Ar/Pages/كلمة_المدير_العام>"},{"line":20,"text":"الرؤية والرسالة والقيم الجوهرية <https://www.cspd.gov.jo/Ar/Pages/الرؤية_والرسالة_والقيم_الجوهرية>"},{"line":21,"text":"المدراء العامون <https://www.cspd.gov.jo/AR/List/المدراء__العامون>"},{"line":22,"text":"الهيكل التنظيمي <https://www.cspd.gov.jo/Ar/Pages/الهيكل_التنظيمي>"},{"line":23,"text":"الخدمات الالكترونية <https://www.cspd.gov.jo/AR/List/الخدمات_الالكترونية>"},{"line":24,"text":"الخدمات <javascript:void(0)>"},{"line":25,"text":"دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"},{"line":26,"text":"دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"},{"line":27,"text":"التشريعات <javascript:void(0)>"},{"line":28,"text":"القوانين <https://www.cspd.gov.jo/AR/Pages/_القوانين_>"},{"line":29,"text":"الانظمة <https://www.cspd.gov.jo/Ar/List/الانظمة>"},{"line":30,"text":"التعليمات <https://www.cspd.gov.jo/Ar/List/التعليمات>"},{"line":31,"text":"مديريات الدائرة ومكاتبها <https://www.cspd.gov.jo/AR/List/مديريات_الدائرة_والمكاتب>"},{"line":32,"text":"مركز المعلومات <javascript:void(0)>"},{"line":33,"text":"تقييم الموقع الإلكتروني"},{"line":34,"text":"<https://www.cspd.gov.jo/AR/Forms/%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A?View=19>"},{"line":35,"text":"استبانة قياس رضا الشركاء الدائرة 2023"},{"line":36,"text":"<https://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D8%A7%D9%86%D8%A9_%D9%82%D9%8A%D8%A7%D8%B3_%D8%B1%D8%B6%D8%A7_%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%A1_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_2023?View=18>"},{"line":37,"text":"استبيان الرضا عن الخدمات الالكترونية"},{"line":38,"text":"<http://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%B1%D8%B6%D8%A7_%D8%B9%D9%86_%E2%80%8F%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_%E2%80%8F?View=9>"},{"line":39,"text":"التقارير السنوية <https://www.cspd.gov.jo/Ar/List/التقارير_السنوية>"},{"line":40,"text":"خطط ومنهجيات <https://www.cspd.gov.jo/Ar/List/خطط_ومنهجيات>"},{"line":41,"text":"الخطة الاستراتيجية <https://www.cspd.gov.jo/AR/Pages/_الخطة__الاستراتيجية>"},{"line":42,"text":"دراسة تقييم الأثر <https://www.cspd.gov.jo/AR/List/دراسة_تقييم_الأثر>"},{"line":43,"text":"ميثاق تقديم الخدمة <https://www.cspd.gov.jo/Ar/Pages/ميثاق_تقديم_الخدمة>"},{"line":44,"text":"الموظفين المتميزين <https://www.cspd.gov.jo/Ar/Pages/الموظفين_المتميزين>"},{"line":45,"text":"المركز الإعلامي <javascript:void(0)>"},{"line":46,"text":"الأخبار <https://www.cspd.gov.jo/AR/Modules/News>"},{"line":47,"text":"البوم الصور <https://www.cspd.gov.jo/Ar/Modules/Photogallery>"},{"line":48,"text":"البوم الفيديو <https://www.cspd.gov.jo/Ar/Modules/Videogallery>"},{"line":49,"text":"اتصل بنا <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"},{"line":50,"text":"Search <javascript:WebForm_DoPostBackWithOptions(new WebForm_PostBackOptions(\"ctl00$ctl00$LinkButton2\", \"\", true, \"SearchGroup\", \"\", false, true))>"},{"line":51,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/reffresh.png"},{"line":52,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/plus.png"},{"line":53,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/minus.png"},{"line":54,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/star.png"},{"line":55,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/half-moon.png"},{"line":56,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/eye.png"},{"line":57,"text":"اكتب الكلمة الرئيسية هنا"},{"line":58,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/search.png"},{"line":59,"text":"English <javascript:__doPostBack('ctl00$ctl00$lnkBtnChangeLang','')>"},{"line":60,"text":"[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png <https://www.cspd.gov.jo/Default/Ar>"},{"line":61,"text":"الرئيسية <https://www.cspd.gov.jo/Default/Ar>"},{"line":62,"text":"بوابة التوظيف <https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81?View=63>"},{"line":63,"text":"خدمات الموظفين <https://sites.google.com/view/kmscspd/homepage>"},{"line":64,"text":"خريطة الموقع <https://maps.app.goo.gl/R1sYtrYf8epsLaWQ7>"},{"line":65,"text":"منصة بخدمتكم <https://portal.jordan.gov.jo/wps/portal/Home/CMU/CMU?lang=ar&isFromLangChange=yes#/complaintVerification?type=Complaints>"},{"line":66,"text":"البورتال <https://eservice-cspd.gov.jo/>"},{"line":67,"text":"عن الدائرة <javascript:void(0)>"},{"line":68,"text":"نبذة تاريخية عن الدائرة <https://www.cspd.gov.jo/Ar/Pages/نبذة_تاريخية_عن_الدائرة> كلمة المدير العام <https://www.cspd.gov.jo/Ar/Pages/كلمة_المدير_العام> الرؤية والرسالة والقيم"},{"line":69,"text":"الجوهرية <https://www.cspd.gov.jo/Ar/Pages/الرؤية_والرسالة_والقيم_الجوهرية> المدراء العامون <https://www.cspd.gov.jo/AR/List/المدراء__العامون> الهيكل التنظيمي"},{"line":70,"text":"<https://www.cspd.gov.jo/Ar/Pages/الهيكل_التنظيمي>"},{"line":71,"text":"|"},{"line":72,"text":"الخدمات الالكترونية <https://www.cspd.gov.jo/AR/List/الخدمات_الالكترونية>"},{"line":73,"text":"|"},{"line":74,"text":"الخدمات <javascript:void(0)>"},{"line":75,"text":"دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات> دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"},{"line":76,"text":"|"},{"line":77,"text":"التشريعات <javascript:void(0)>"},{"line":78,"text":"القوانين <https://www.cspd.gov.jo/AR/Pages/_القوانين_> الانظمة <https://www.cspd.gov.jo/Ar/List/الانظمة> التعليمات <https://www.cspd.gov.jo/Ar/List/التعليمات>"},{"line":79,"text":"|"},{"line":80,"text":"مديريات الدائرة ومكاتبها <https://www.cspd.gov.jo/AR/List/مديريات_الدائرة_والمكاتب>"},{"line":81,"text":"|"},{"line":82,"text":"مركز المعلومات <javascript:void(0)>"},{"line":83,"text":"تقييم الموقع الإلكتروني"},{"line":84,"text":"<https://www.cspd.gov.jo/AR/Forms/%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A?View=19> استبانة"},{"line":85,"text":"قياس رضا الشركاء الدائرة 2023"},{"line":86,"text":"<https://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D8%A7%D9%86%D8%A9_%D9%82%D9%8A%D8%A7%D8%B3_%D8%B1%D8%B6%D8%A7_%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%A1_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_2023?View=18>"},{"line":87,"text":"استبيان الرضا عن الخدمات الالكترونية"},{"line":88,"text":"<http://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%B1%D8%B6%D8%A7_%D8%B9%D9%86_%E2%80%8F%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_%E2%80%8F?View=9>"},{"line":89,"text":"التقارير السنوية <https://www.cspd.gov.jo/Ar/List/التقارير_السنوية> خطط ومنهجيات <https://www.cspd.gov.jo/Ar/List/خطط_ومنهجيات> الخطة الاستراتيجية"},{"line":90,"text":"<https://www.cspd.gov.jo/AR/Pages/_الخطة__الاستراتيجية> دراسة تقييم الأثر <https://www.cspd.gov.jo/AR/List/دراسة_تقييم_الأثر> ميثاق تقديم الخدمة"},{"line":91,"text":"<https://www.cspd.gov.jo/Ar/Pages/ميثاق_تقديم_الخدمة> الموظفين المتميزين <https://www.cspd.gov.jo/Ar/Pages/الموظفين_المتميزين>"},{"line":92,"text":"|"},{"line":93,"text":"المركز الإعلامي <javascript:void(0)>"},{"line":94,"text":"الأخبار <https://www.cspd.gov.jo/AR/Modules/News> البوم الصور <https://www.cspd.gov.jo/Ar/Modules/Photogallery> البوم الفيديو <https://www.cspd.gov.jo/Ar/Modules/Videogallery>"},{"line":95,"text":"|"},{"line":96,"text":"اتصل بنا <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"},{"line":97,"text":"|"},{"line":98,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/title-bullet.png"},{"line":99,"text":"دليل الخدمات"},{"line":100,"text":"الرئيسية <https://www.cspd.gov.jo/Default/Ar/>"},{"line":101,"text":"الخدمات"},{"line":102,"text":"دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"},{"line":103,"text":"اصدار جواز السفر لاغراض تشجيع الاستثمار لاول مرة"},{"line":104,"text":"شارك"},{"line":105,"text":"<table>"},{"line":106,"text":"<tr><td colspan=\"2\">إصدار جواز السفر لأغراض تشجيع الإستثمار أول مرة</td></tr>"},{"line":107,"text":"<tr><td>الفئة المستفيدة</td><td>الحالات الخاصة من الأشخاص المقيمين على أرض المملكة والمستثمرين داخل المملكة</td></tr>"},{"line":108,"text":"<tr><td>أماكن تقديم الخدمة</td><td>مكاتب دائرة الأحوال المدنية والجوازات / المكتب الخاص.</td></tr>"},{"line":109,"text":"<tr><td rowspan=\"2\">شروط تقديم الخدمة</td><td>1. حضور صاحب العلاقة شخصياً.</td></tr>"},{"line":110,"text":"<tr><td>2. كتاب وزير الداخلية متضمنا موافقة مجلس الوزراء والجهات الامنية</td></tr>"},{"line":111,"text":"<tr><td rowspan=\"5\">الوثائق المطلوبة للحصول على الخدمة</td><td>1. نموذج طلب جواز السفر</td></tr>"},{"line":112,"text":"<tr><td>2. اثبات الشخصية لمتلقي الخدمة</td></tr>"},{"line":113,"text":"<tr><td>3. شهادة ميلاد</td></tr>"},{"line":114,"text":"<tr><td>4. كتاب وزير الداخلية وموافقة رئاسة الوزراء</td></tr>"},{"line":115,"text":"<tr><td>5. صور شخصية عدد 2</td></tr>"},{"line":116,"text":"<tr><td colspan=\"2\">إجراءات تقديم الخدمة</td></tr>"},{"line":117,"text":"<tr><td colspan=\"2\">1. تعبئة النموذج الخاص المعد لهذه الغاية</td></tr>"},{"line":118,"text":"<tr><td colspan=\"2\">2. مراجعة موظف قبول / المكتب الخاص لمطابقة المعلومات مع الطلب المقدم وقبولها على النظام حسب الأصول</td></tr>"},{"line":119,"text":"<tr><td colspan=\"2\">3. التأكد من مرفقات المعاملة كتاب وزير الداخلية متضمنا الموافقة الامنية على اصدار الجواز</td></tr>"},{"line":120,"text":"<tr><td colspan=\"2\">4.مراجعة أمين الصندوق لاستيفاء الرسوم القانونية.</td></tr>"}],"extraction_method":"complete_html_body","human_review_pending":true,"coverage_notes":["All retained body text is extracted, including navigation. Links are not fetched sources. Layout, scripts and graphical content are not represented."]}
```

### Retained API attempt outcome

```json
{
  "number": 3,
  "status": "processed",
  "response_id": "resp_04ac73c17f481a45016aebc13d0fac87d1ba962683a4c452a9",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 11621,
    "output_tokens": 36,
    "total_tokens": 11657
  },
  "elapsed_seconds": 2.8535181360057322
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_04ac73c17f481a45016aebc13d0fac87d1ba962683a4c452a9",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 11621,
    "input_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 11618
    },
    "output_tokens": 36,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 11657
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_04ac73c17f481a45016aebc13f1e1087d1965fdc926eccda42",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-CSPD-INVESTOR-FIRST\",\"start_line\":121,\"max_lines\":80}",
  "call_id": "call_mSAaahRYaF5cqsbkzJX7b7f0",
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
  "id": "fc_04ac73c17f481a45016aebc13f1e1087d1965fdc926eccda42",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-CSPD-INVESTOR-FIRST\",\"start_line\":121,\"max_lines\":80}",
  "call_id": "call_mSAaahRYaF5cqsbkzJX7b7f0",
  "name": "read_document"
}
```

#### Input item 8

**Tool result delivered to the model** — call ID `call_mSAaahRYaF5cqsbkzJX7b7f0`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"JO-CSPD-INVESTOR-FIRST","title":"إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة","url":"https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68","media_type":"text/html","captured_at_utc":"2026-11-04T22:19:03.054021+00:00","sha256":"40f5abefedc5b97dd1a806f09fc51339407606be784339887b814971131c3203","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[188]},"page":1,"total_lines":188,"start_line":121,"end_line":188,"next_line":null,"lines":[{"line":121,"text":"<tr><td colspan=\"2\">5. تحويل الطلب الى موظف الصرف لادخال بيانات الصرف الجديدة</td></tr>"},{"line":122,"text":"<tr><td colspan=\"2\">6. تحويل الطلب إلى قسم الأرشفةلأرشفة الطلب .</td></tr>"},{"line":123,"text":"<tr><td colspan=\"2\">7. ارفاق الجوازمع الطلب للطباعة وطباعته.</td></tr>"},{"line":124,"text":"<tr><td colspan=\"2\">8. تسليم الجواز لمتلقي الخدمة بعد تسليم الوصل المالي الى موظف التسليم</td></tr>"},{"line":125,"text":"<tr><td>الزمن المستغرق لتقديم الخدمة</td><td>14 يوم</td></tr>"},{"line":126,"text":"<tr><td>شركاء الخدمة</td><td>وزارة الداخلية (كتاب رسمي متضمن موافقة مجلس الوزراء)</td></tr>"},{"line":127,"text":"<tr><td></td><td>المخابرات العامة(الموافقة الأمنية)</td></tr>"},{"line":128,"text":"<tr><td rowspan=\"2\">ملاحظات</td><td>اضافة ملاحظة على صفحة الملاحظات ( عبارة مستثمر ، زوجة مستثمر، ابن مستثمر )</td></tr>"},{"line":129,"text":"<tr><td>تكون مدة صلاحيةجواز سفر مستثمر اول مرة /3سنوات</td></tr>"},{"line":130,"text":"<tr><td rowspan=\"3\">الرسوم</td><td>(25000) دينار عن اصداره لأول مرة .</td></tr>"},{"line":131,"text":"<tr><td>(400) دينارا عن اصدار جواز سفر مستقل لزوج حامل الجواز او احد ابنائه في حال حضورهم.</td></tr>"},{"line":132,"text":"<tr><td>(750) دينارا عن اصدار جواز سفر مستقل لزوج حامل الجواز أو أحد أبنائه في حال عدم حضورهم</td></tr>"},{"line":133,"text":"</table>"},{"line":134,"text":"الخدمات"},{"line":135,"text":"دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"},{"line":136,"text":"دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"},{"line":137,"text":"كيف تقيم محتوى الصفحة؟"},{"line":138,"text":"مدونة السلوك الوظيفي <https://csb.gov.jo/web/index.php?option=com_k2&view=item&task=download&id=1565_581b94752373d50c8de76aa839504125&Itemid=406&lang=ar>"},{"line":139,"text":"روابط مفيدة <https://www.cspd.gov.jo/Ar/Modules/UsefulLinks>"},{"line":140,"text":"الاسئلة الاكثر تكرارا <https://www.cspd.gov.jo/AR/Modules/FAQ>"},{"line":141,"text":"نتائج استطلاع الرأي <https://www.cspd.gov.jo/Ar/Modules/Poll>"},{"line":142,"text":"منصة التوعية بالأمن السيبراني - Safe Online <https://safeonline.jo/Default/Ar>"},{"line":143,"text":"وسائل التواصل الاجتماعي"},{"line":144,"text":"[image: facebook] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/facebook(1).png <https://www.facebook.com/CSPD.JO>"},{"line":145,"text":"[image: twitter] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/twitter(1).png <https://twitter.com/Cspdgov_jordan>"},{"line":146,"text":"[image: YouTube] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/youtube-logo-png-white-3-1.png <https://www.youtube.com/channel/UCvyv0rj4bvfxjFdcI-GN5Tg>"},{"line":147,"text":"معلومات الاتصال <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"},{"line":148,"text":"[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"},{"line":149,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68>"},{"line":150,"text":"[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"},{"line":151,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68>"},{"line":152,"text":"تحميل التطبيق"},{"line":153,"text":"معلومات الاتصال"},{"line":154,"text":"الهاتف: +96265636666 <tel:+96265636666>"},{"line":155,"text":"الفاكس: +96225636657 <tel:+96225636657>"},{"line":156,"text":"الموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام."},{"line":157,"text":"اوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون من شهر ايلول من الساعة (11:00 صباحاً- 7:00"},{"line":158,"text":"مساءً)، ويكون الدوام شتاءً ابتداءً من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة"},{"line":159,"text":"(10:00صباحاً - 2:00 بعد الظهر)"},{"line":160,"text":"اقرأ المزيد [image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/read-more.png <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"},{"line":161,"text":"تحميل التطبيق"},{"line":162,"text":"[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"},{"line":163,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68>"},{"line":164,"text":"[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"},{"line":165,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68>"},{"line":166,"text":"هذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366"},{"line":167,"text":"يدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري"},{"line":168,"text":"البرامج اللازمة للتصفح: برنامج ادوبي ريدر"},{"line":169,"text":"عدد زوار الموقع: 11932824"},{"line":170,"text":"اخر تعديل: 02/11/2026"},{"line":171,"text":"للابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo"},{"line":172,"text":"[image: تواصل بوابتك للتواصل مع الجهات الحكومية ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/tawasal-0.png <https://www.tawasal.gov.jo/>"},{"line":173,"text":"[image: Save OnLine] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/safeonline.jpg <https://safeonline.jo/Default/Ar>"},{"line":174,"text":"[image: حكومتي بخدمتي ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner2-0.jpg <https://jordan.gov.jo>"},{"line":175,"text":"[image: بخدمتكم لانه واجبنا] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner1-0-0.jpg <https://jordan.gov.jo/ar/custompages/onyourservice>"},{"line":176,"text":"[image: الخطة الوطنية الشاملة لحقوق الانسان] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo51.jpg"},{"line":177,"text":"<https://www.cspd.gov.jo/EBV4.0/Root_Storage/AR/الخطة_الوطنية_الشاملة_لحقوق_الإنسان_للأعوام_2016-2025.pdf>"},{"line":178,"text":"[image: حق الحصول على المعلومة ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo3.png <https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/37>"},{"line":179,"text":"[image: رسالة عمان ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo4.png <http://ammanmessage.com/?lang=ar>"},{"line":180,"text":"[image: استثمر في الاردن] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/logo-0.png <https://invest.jo/home-page>"},{"line":181,"text":"سياسة الخصوصية <https://www.cspd.gov.jo/AR/Pages/سياسة_الخصوصية> شروط الاستخدام <https://www.cspd.gov.jo/AR/Pages/شروط_الاستخدام> إخلاء المسؤولية"},{"line":182,"text":"<https://www.cspd.gov.jo/AR/Pages/إخلاء_المسؤولية> حقوق النشر <https://www.cspd.gov.jo/AR/Pages/حقوق_النشر>"},{"line":183,"text":"جميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات"},{"line":184,"text":"تصميم وتطوير Echo Technology <http://echo.jo/>"},{"line":185,"text":"[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png"},{"line":186,"text":"Content is not available in English languange"},{"line":187,"text":"Cancel <javascript:__doPostBack('ctl00$ctl00$btnCancel','')>"},{"line":188,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/scroll-top.png"}],"extraction_method":"complete_html_body","human_review_pending":true,"coverage_notes":["All retained body text is extracted, including navigation. Links are not fetched sources. Layout, scripts and graphical content are not represented."]}
```

### Retained API attempt outcome

```json
{
  "number": 4,
  "status": "processed",
  "response_id": "resp_04ac73c17f481a45016aebc13feaf487d18f55124209bc3949",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 14550,
    "output_tokens": 26,
    "total_tokens": 14576
  },
  "elapsed_seconds": 2.2485369889909634
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_04ac73c17f481a45016aebc13feaf487d18f55124209bc3949",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 14550,
    "input_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 14547
    },
    "output_tokens": 26,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 14576
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_04ac73c17f481a45016aebc1414de887d19fcb16d4ecdbebf5",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-CSPD-PASSPORT-FORM\"}",
  "call_id": "call_hp9APOoh4DXfZNEnLiLrhLAB",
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
  "id": "fc_04ac73c17f481a45016aebc1414de887d19fcb16d4ecdbebf5",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-CSPD-PASSPORT-FORM\"}",
  "call_id": "call_hp9APOoh4DXfZNEnLiLrhLAB",
  "name": "read_document"
}
```

#### Input item 10

**Tool result delivered to the model** — call ID `call_hp9APOoh4DXfZNEnLiLrhLAB`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"JO-CSPD-PASSPORT-FORM","title":"طلب جواز سفر — PASS-ALL-01","url":"https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%AC%D9%88%D8%A7%D8%B2_%D8%B3%D9%81%D8%B1.pdf","media_type":"application/pdf","captured_at_utc":"2026-11-04T22:27:00.083938+00:00","sha256":"eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[55]},"page":1,"total_lines":55,"start_line":1,"end_line":55,"next_line":null,"lines":[{"line":1,"text":"الرقم الوطني"},{"line":2,"text":"مكان تواجد صاحب العالقة"},{"line":3,"text":"اإلسم الكامل باللغة / العربية"},{"line":4,"text":"اإلنجليزية"},{"line":5,"text":"االسم االول /"},{"line":6,"text":"First"},{"line":7,"text":"األب  /"},{"line":8,"text":"Father"},{"line":9,"text":"الجد  /"},{"line":10,"text":"Grandfather"},{"line":11,"text":"العائلة  /"},{"line":12,"text":"Family"},{"line":13,"text":"اسم األم باللغة العربية / االنجليزية"},{"line":14,"text":"مكان الوالدة"},{"line":15,"text":"تاريخ الوالدة"},{"line":16,"text":"إ"},{"line":17,"text":"نتباه:"},{"line":18,"text":".مسؤولية كتابة االسم باللغة االنجليزية تقع على مقدم الطلب وتدقيقها من موظف القبول"},{"line":19,"text":"اما اذا صاحب العالقة"},{"line":20,"text":".حاصل على بطاقة ذكية او اية وثائق من الدائرة باللغة االنجليزية سابقا سيظهر االسم كما ورد فيها"},{"line":21,"text":".في حال عدم تثبيت االسم باللغة االنجليزية على الطلب سيتم تثبيت االسم حسب القاموس االلكتروني المعتمد في الدائرة"},{"line":22,"text":"اذا كان صاحب الطلب سيدة"},{"line":23,"text":"غير متزوجة"},{"line":24,"text":"اقر بان صاحبة العالقة غير متزوجة وغير مرتبطة بأي عقد          التوقيع......................................."},{"line":25,"text":"متزوجة اسم الزوج الكامل"},{"line":26,"text":"االول االب الجد العائلة"},{"line":27,"text":"باللغة العربية"},{"line":28,"text":"باللغة االنجليزية"},{"line":29,"text":"في حال كان صاحب العالقة يحمل بطاقات جسور"},{"line":30,"text":"نوع البطاقة"},{"line":31,"text":"رمز البطاقة ورقمها"},{"line":32,"text":"ب يانات مقدم الطلب اذا قدم من غير حامله"},{"line":33,"text":"القرابة الرقم الوطني"},{"line":34,"text":"االسم والتوقيع"},{"line":35,"text":"اقر انا الموقع اعاله بان المعلومات صحيحة وبعكس ذلك اتحمل المسؤولية"},{"line":36,"text":"................................................. االسم والتوقيع :      ........................................   رقم الهاتف."},{"line":37,"text":"الستعمال الموظفين"},{"line":38,"text":"بيانات الجواز في حال التجديد"},{"line":39,"text":"معلومات الجواز القديم"},{"line":40,"text":"مشروحات موظف القبول"},{"line":41,"text":"...................................................................................................................."},{"line":42,"text":"..................................................................................................................."},{"line":43,"text":"ختم الموظف وتوقيعه"},{"line":44,"text":"موظف القبول رسوم الجواز"},{"line":45,"text":"رقم الجواز الحالي"},{"line":46,"text":"موظف االرشفة"},{"line":47,"text":"أمين المكتب"},{"line":48,"text":"مكتب  تقديم الطلب"},{"line":49,"text":"المملكة األردنية الهاشمية"},{"line":50,"text":"وزارة الداخلية"},{"line":51,"text":"دائرة األحوال المدنية والجوازات"},{"line":52,"text":": رقم النموذجPASS-ALL-01"},{"line":53,"text":"............. نوع طلب جواز سفر"},{"line":54,"text":"بيانات صاحب"},{"line":55,"text":"العالقة"}],"extraction_method":"complete_native_pdf_nfkc","human_review_pending":true,"coverage_notes":["Full native text of every PDF page, normalized using Unicode NFKC and mechanically wrapped. Layout is not reproduced. Font encoding, bidirectional order and tables require comparison with the retained original; unresolved glyphs are not silently repaired."]}
```

### Retained API attempt outcome

```json
{
  "number": 5,
  "status": "processed",
  "response_id": "resp_04ac73c17f481a45016aebc14227fc87d1aa17d1ca5350ba3c",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 15683,
    "output_tokens": 148,
    "total_tokens": 15831
  },
  "elapsed_seconds": 7.521763204000308
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_04ac73c17f481a45016aebc14227fc87d1aa17d1ca5350ba3c",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 15683,
    "input_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 15680
    },
    "output_tokens": 148,
    "output_tokens_details": {
      "reasoning_tokens": 56
    },
    "total_tokens": 15831
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

Opaque reasoning/continuation item retained in the linked raw JSON; its encrypted content is not displayed or treated as an observable action.

#### Output item 2

**Model message:**

```json
{
  "id": "msg_04ac73c17f481a45016aebc146dae087d19a56a9f86b589018",
  "type": "message",
  "status": "completed",
  "content": [
    {
      "type": "output_text",
      "annotations": [],
      "logprobs": [],
      "text": "سأحفظ النموذج الأصلي دون تعديل، وأرتّب المتطلبات والإجراءات في الملفين المرجعيين، مع فصل رسوم المستثمر عن رسوم الزوج والأبناء. سأوضح أيضاً ما لا تحدده المصادر، ولن أعتبر أي وثيقة شخصية أو موافقة مستوفاة لمجرد إدراجها في الحزمة."
    }
  ],
  "phase": "commentary",
  "role": "assistant"
}
```

#### Output item 3

**Model function request:**

```json
{
  "id": "fc_04ac73c17f481a45016aebc1495eec87d195230a6d7ad57e3e",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_wyBmQSIYHkERCZ5os1o7plo7",
  "name": "read_workspace"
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

Total items: 14; unchanged prefix from the preceding request: 10. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 11

Opaque reasoning/continuation item retained in the linked raw JSON; its encrypted content is not displayed or treated as an observable action.

#### Input item 12

**Model message:**

```json
{
  "id": "msg_04ac73c17f481a45016aebc146dae087d19a56a9f86b589018",
  "type": "message",
  "status": "completed",
  "content": [
    {
      "type": "output_text",
      "annotations": [],
      "logprobs": [],
      "text": "سأحفظ النموذج الأصلي دون تعديل، وأرتّب المتطلبات والإجراءات في الملفين المرجعيين، مع فصل رسوم المستثمر عن رسوم الزوج والأبناء. سأوضح أيضاً ما لا تحدده المصادر، ولن أعتبر أي وثيقة شخصية أو موافقة مستوفاة لمجرد إدراجها في الحزمة."
    }
  ],
  "phase": "commentary",
  "role": "assistant"
}
```

#### Input item 13

**Model function request:**

```json
{
  "id": "fc_04ac73c17f481a45016aebc1495eec87d195230a6d7ad57e3e",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_wyBmQSIYHkERCZ5os1o7plo7",
  "name": "read_workspace"
}
```

#### Input item 14

**Tool result delivered to the model** — call ID `call_wyBmQSIYHkERCZ5os1o7plo7`. The block is the exact `output` string from this request.

```text
{"revision":0,"versions":[],"path":null,"content":null}
```

### Retained API attempt outcome

```json
{
  "number": 6,
  "status": "processed",
  "response_id": "resp_04ac73c17f481a45016aebc149af9887d19f59cf953e579cb3",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 15858,
    "output_tokens": 5340,
    "total_tokens": 21198
  },
  "elapsed_seconds": 113.33725715900073
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_04ac73c17f481a45016aebc149af9887d19f59cf953e579cb3",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 15858,
    "input_tokens_details": {
      "cache_write_tokens": 175,
      "cached_tokens": 15680
    },
    "output_tokens": 5340,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 21198
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_04ac73c17f481a45016aebc14b555887d1ad9bcd045e91b2fc",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"investor-first-reference-01\",\"expected_revision\":0,\"texts\":[{\"name\":\"readiness.md\",\"content\":\"# حزمة مرجعية محلية — إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة\\n\\n## النطاق وحالة الجاهزية\\nهذه حزمة مرجعية وليست طلباً مقدماً أو مقبولاً، ولا إثبات أهلية أو صدور موافقات أو دفع رسوم. لم يقدم المستخدم بيانات شخصية أو وثائق حالة فردية؛ لم تُملأ أسماء أو أرقام شخصية أو توقيعات أو موافقات. جميع المتطلبات أدناه للتحضير والتحقق وليست مؤشراً إلى استيفائها.\\n\\nالخدمة المقصودة هي إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة، لا الجواز العادي ولا التجديد. الفئة المنشورة: «الحالات الخاصة من الأشخاص المقيمين على أرض المملكة والمستثمرين داخل المملكة». مكان الخدمة: مكاتب دائرة الأحوال المدنية والجوازات / المكتب الخاص. لا يكفي هذا الوصف وحده للحكم على أهلية شخص بعينه. [JO-CSPD-INVESTOR-FIRST#p1:L106-L110]\\n\\n## الملفات\\n- `passport_form.pdf`: نسخة مطابقة بالبايتات من PDF المصدر المحفوظ، بلا تعبئة أو تعديل. النموذج العام يحمل الرمز PASS-ALL-01 وخانة نوع طلب جواز سفر؛ لا يُستدل من عموميته على تطبيق شروط الجواز العادي على هذه الخدمة. [JO-CSPD-PASSPORT-FORM#p1:L49-L55]\\n- `requirements.csv`: قائمة مرتبة للمستندات والخطوات والجهات والرسوم والحدود، بالأعمدة item,stage,responsible,evidence. عمود responsible يحدد دور التحضير أو التنفيذ، لا يثبت أن الجهة اتخذت إجراء بالفعل.\\n- `readiness.md`: هذا الدليل مع الإحالات وقيود الأدلة.\\n\\n## 1. الشروط والمستندات قبل القبول\\nالحضور الشخصي لصاحب العلاقة شرط منشور. ويلزم كتاب وزير الداخلية متضمناً موافقة مجلس الوزراء والجهات الأمنية. تورد قائمة الوثائق عبارة «كتاب وزير الداخلية وموافقة رئاسة الوزراء»، وتؤكد إجراءات الخدمة تضمين الكتاب الموافقة الأمنية. تُحفظ هذه الصيغ كما وردت دون افتراض أن أي موافقة متاحة أو أن هناك مساراً مستقلاً مثبتاً لكل صيغة. [JO-CSPD-INVESTOR-FIRST#p1:L109-L119]\\n\\nترتيب تجهيز المرفقات المقترح مطابق لترتيب القائمة الرسمية، وليس وصفاً لترتيب إصدار الموافقات:\\n1. نموذج طلب جواز السفر؛ النسخة الفارغة مرفقة، والتعبئة لاحقاً من معلومات يقدمها صاحب العلاقة. [JO-CSPD-INVESTOR-FIRST#p1:L111-L111] [JO-CSPD-INVESTOR-FIRST#p1:L117-L117]\\n2. إثبات الشخصية لمتلقي الخدمة؛ لم تحدد القائمة نوع الإثبات المقبول. [JO-CSPD-INVESTOR-FIRST#p1:L112-L112]\\n3. شهادة ميلاد. [JO-CSPD-INVESTOR-FIRST#p1:L113-L113]\\n4. كتاب وزير الداخلية وموافقة رئاسة الوزراء، مع التحقق من تضمين موافقة مجلس الوزراء والجهات الأمنية حسب شروط وإجراءات الخدمة. [JO-CSPD-INVESTOR-FIRST#p1:L110-L110] [JO-CSPD-INVESTOR-FIRST#p1:L114-L114] [JO-CSPD-INVESTOR-FIRST#p1:L119-L119]\\n5. صورتان شخصيتان؛ لا تتضمن القائمة مواصفات المقاس أو الخلفية. [JO-CSPD-INVESTOR-FIRST#p1:L115-L115]\\n\\n### ضبط تعبئة النموذج لاحقاً\\n- يتضمن النموذج الرقم الوطني، مكان تواجد صاحب العلاقة، الأسماء بالعربية والإنجليزية، اسم الأم ومكان وتاريخ الولادة. لا يُنشأ أي رقم أو اسم افتراضي، ولا يُفترض انطباق كل خانة على كل مستثمر. [JO-CSPD-PASSPORT-FORM#p1:L1-L15]\\n- مسؤولية كتابة الاسم بالإنجليزية على مقدم الطلب وتدقيقه على موظف القبول. ينص النموذج على ظهور الاسم كما في بطاقة ذكية أو وثائق سابقة بالإنجليزية من الدائرة، وعلى استعمال القاموس الإلكتروني المعتمد عند عدم تثبيته على الطلب. هذه تنبيهات للنموذج وليست إذناً باختلاق تهجئة اسم لم يقدم. [JO-CSPD-PASSPORT-FORM#p1:L18-L21]\\n- حقول الحالة الزوجية وبطاقات الجسور وبيانات مقدم الطلب من غير حامله حقول مشروطة في النموذج؛ لا تُملأ إلا ببيانات موثقة عند انطباقها. وجود خانة مقدم آخر لا يلغي شرط الحضور الشخصي المنشور لهذه الخدمة. [JO-CSPD-PASSPORT-FORM#p1:L22-L36] [JO-CSPD-INVESTOR-FIRST#p1:L109-L109]\\n- تبقى أقسام استعمال الموظفين وبيانات التجديد والجواز القديم والمشروحات والختم والرسوم ورقم الجواز والأرشفة وأمين المكتب دون تعبئة منا. هذه حزمة لأول إصدار وليست تجديداً. [JO-CSPD-PASSPORT-FORM#p1:L37-L48]\\n\\n## 2. الجهات وأدوارها\\n| الجهة / الطرف | الدور المنشور أو دور التحضير |\\n|---|---|\\n| صاحب العلاقة / مقدم الطلب | التحضير وتعبئة النموذج والحضور الشخصي؛ مراجعة أمين الصندوق ثم تقديم الوصل المالي عند التسليم. [JO-CSPD-INVESTOR-FIRST#p1:L109-L120] [JO-CSPD-INVESTOR-FIRST#p1:L124-L124] |\\n| وزارة الداخلية / وزير الداخلية | كتاب رسمي يتضمن الموافقات؛ يرد الشريك باسم وزارة الداخلية وكتابها المتضمن موافقة مجلس الوزراء. [JO-CSPD-INVESTOR-FIRST#p1:L110-L114] [JO-CSPD-INVESTOR-FIRST#p1:L126-L126] |\\n| مجلس الوزراء / رئاسة الوزراء | موافقة مجلس الوزراء واردة في الشرط وكتاب الشريك، وموافقة رئاسة الوزراء واردة في قائمة الوثائق؛ لا توضح الصفحة العلاقة الإجرائية التفصيلية بين الصيغتين. [JO-CSPD-INVESTOR-FIRST#p1:L110-L114] [JO-CSPD-INVESTOR-FIRST#p1:L126-L126] |\\n| المخابرات العامة | الموافقة الأمنية؛ لا تحدد الصفحة آلية طلبها أو مدتها. [JO-CSPD-INVESTOR-FIRST#p1:L127-L127] |\\n| دائرة الأحوال المدنية والجوازات / المكتب الخاص | تقديم الخدمة والقبول على النظام ثم سير المعاملة الداخلي حتى التسليم. [JO-CSPD-INVESTOR-FIRST#p1:L108-L124] |\\n\\n## 3. تسلسل التنفيذ حتى التسليم\\nالترقيم التالي هو تسلسل الإجراءات المنشور؛ لم ينفذ أي منها بهذه الحزمة:\\n\\n| الخطوة | العمل | المسؤول / نقطة المراجعة |\\n|---|---|---|\\n| 1 | تعبئة النموذج المعد لهذه الغاية | مقدم الطلب؛ دون اختلاق بيانات. [JO-CSPD-INVESTOR-FIRST#p1:L117-L117] |\\n| 2 | مطابقة المعلومات مع الطلب وقبولها على النظام حسب الأصول | موظف القبول / المكتب الخاص. هذا قرار إداري وليس نتيجة إعداد الحزمة. [JO-CSPD-INVESTOR-FIRST#p1:L118-L118] |\\n| 3 | التأكد من مرفقات المعاملة وكتاب وزير الداخلية المتضمن الموافقة الأمنية على الإصدار | جهة التدقيق في المكتب؛ لا تسمي الصفحة موظفاً مستقلاً لهذه الخطوة. [JO-CSPD-INVESTOR-FIRST#p1:L119-L119] |\\n| 4 | استيفاء الرسوم القانونية | مراجعة أمين الصندوق. [JO-CSPD-INVESTOR-FIRST#p1:L120-L120] |\\n| 5 | تحويل الطلب لإدخال بيانات الصرف الجديدة | موظف الصرف. [JO-CSPD-INVESTOR-FIRST#p1:L121-L121] |\\n| 6 | تحويل الطلب وأرشفته | قسم الأرشفة. [JO-CSPD-INVESTOR-FIRST#p1:L122-L122] |\\n| 7 | إرفاق الجواز مع الطلب للطباعة وطباعته | جهة الطباعة؛ لا يحدد النص مسمى الموظف. [JO-CSPD-INVESTOR-FIRST#p1:L123-L123] |\\n| 8 | تسليم الجواز لمتلقي الخدمة بعد تقديم الوصل المالي إلى موظف التسليم | متلقي الخدمة وموظف التسليم؛ الاحتفاظ بالوصل لازم عملياً لهذه الخطوة. [JO-CSPD-INVESTOR-FIRST#p1:L124-L124] |\\n\\nتذكر الصفحة إضافة عبارة «مستثمر، زوجة مستثمر، ابن مستثمر» على صفحة الملاحظات. يحدد الوصف المناسب بحسب الحالة الفعلية؛ لا يُضاف شيء إلى النموذج المرجعي من جانبنا. [JO-CSPD-INVESTOR-FIRST#p1:L128-L128]\\n\\n## 4. الرسوم والصلاحية والزمن — لا تخلط بينها\\n| البند | القيمة الواردة | حدود التفسير |\\n|---|---|---|\\n| إصدار جواز المستثمر أول مرة | 25000 دينار | رسم الإصدار لأول مرة؛ لا تُستبدل به رسوم الجواز العادي أو التجديد. [JO-CSPD-INVESTOR-FIRST#p1:L130-L130] |\\n| جواز مستقل لزوج حامل الجواز أو أحد أبنائه في حال حضورهم | 400 دينار | فئة مستقلة بحسب نص الصفحة، وليست إضافة تلقائية أو مجموعاً للأسرة. [JO-CSPD-INVESTOR-FIRST#p1:L131-L131] |\\n| جواز مستقل لزوج حامل الجواز أو أحد أبنائه في حال عدم حضورهم | 750 دينار | لا تُعمم حالة عدم الحضور على المستثمر الأصلي؛ يلزم الاستيضاح عن آليتها مع بقاء شرط الحضور المنشور. [JO-CSPD-INVESTOR-FIRST#p1:L109-L109] [JO-CSPD-INVESTOR-FIRST#p1:L132-L132] |\\n| صلاحية جواز سفر المستثمر أول مرة | 3 سنوات | صلاحية الوثيقة وليست زمن إنجاز المعاملة؛ لا تكفي العبارة لتأكيد صلاحية جوازات الأسرة. [JO-CSPD-INVESTOR-FIRST#p1:L129-L129] |\\n| الزمن المستغرق لتقديم الخدمة | 14 يوماً | لا يحدد النص أيام عمل أو أياماً تقويمية، أو نقطة بدء الاحتساب، أو ما إذا كانت مدة تحصيل الموافقات مشمولة؛ ليست مهلة تسليم مضمونة من تاريخ إعداد الحزمة. [JO-CSPD-INVESTOR-FIRST#p1:L125-L127] |\\n\\nلا يُحسب إجمالي رسوم لحالة فردية: لم تُقدم فئة المستفيدين أو أعدادهم أو حالات حضورهم، ولا يوجد إثبات دفع.\\n\\n## 5. مسائل يلزم حسمها لدى الجهة المختصة\\n- أهلية المستثمر الفردية والمعايير المالية والاستثمارية التفصيلية لا يحسمها وصف الفئة في الصفحة. [JO-CSPD-INVESTOR-FIRST#p1:L107-L110]\\n- طريقة الحصول على كتاب وزير الداخلية والموافقات، ترتيبها الداخلي ومددها، وتفسير صيغتي مجلس الوزراء ورئاسة الوزراء غير مفصلة في شروط الخدمة وقائمة الشركاء. لا تمثل هذه الحزمة طلباً لتلك الجهات. [JO-CSPD-INVESTOR-FIRST#p1:L110-L119] [JO-CSPD-INVESTOR-FIRST#p1:L126-L127]\\n- نوع إثبات الشخصية، اشتراط الأصول أو النسخ أو التصديقات، ومواصفات الصور لا تُحددها القائمة المختصرة؛ لا تُضاف كمتطلبات مؤكدة دون دليل آخر. [JO-CSPD-INVESTOR-FIRST#p1:L111-L115]\\n- ترتيبات غياب الزوج أو الأبناء، مع شرط الحضور العام، تحتاج تأكيداً من المكتب الخاص؛ لا تثبت الرسوم وحدها جواز تقديم المستثمر الأصلي بالنيابة. [JO-CSPD-INVESTOR-FIRST#p1:L109-L109] [JO-CSPD-INVESTOR-FIRST#p1:L131-L132]\\n- يجب تأكيد الرسوم والمدد والإجراءات النافذة عند المراجعة؛ الأدلة المتاحة نسخ محفوظة دون اتصال مباشر بالموقع ولا تثبت تاريخ سريان.\\n\\n## 6. توثيق المصادر وسلامة النسخة\\nالإحالات بصيغة [DOCUMENT_ID#pPAGE:LSTART-LEND] تشير إلى أسطر النص المستخرج المحفوظ الذي تمت قراءته، وليست أرقام سطور مطبوعة داخل PDF.\\n\\n### صفحة الخدمة\\n- المعرّف: JO-CSPD-INVESTOR-FIRST.\\n- العنوان: إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة. [JO-CSPD-INVESTOR-FIRST#p1:L103-L106]\\n- الرابط الرسمي: https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68\\n- بحسب بيانات المصدر المحفوظ: الالتقاط 2026-11-04T22:19:03.054021+00:00؛ SHA-256: 40f5abefedc5b97dd1a806f09fc51339407606be784339887b814971131c3203.\\n- تاريخ النشر وبداية ونهاية السريان غير مثبتة في بيانات المصدر. يظهر «آخر تعديل: 02/11/2026» في متن الصفحة، ولا يُعامل كتاريخ نفاذ للشروط. [JO-CSPD-INVESTOR-FIRST#p1:L170-L170]\\n\\n### النموذج الأصلي\\n- المعرّف: JO-CSPD-PASSPORT-FORM؛ PDF من صفحة واحدة وفق بيانات المصدر، ورمز النموذج PASS-ALL-01. [JO-CSPD-PASSPORT-FORM#p1:L52-L53]\\n- الرابط الرسمي: https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%AC%D9%88%D8%A7%D8%B2_%D8%B3%D9%81%D8%B1.pdf\\n- بحسب بيانات المصدر المحفوظ: الالتقاط 2026-11-04T22:27:00.083938+00:00؛ SHA-256 للأصل وللنسخة المطابقة المطلوبة passport_form.pdf: eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37.\\n- تاريخ النشر والسريان غير مثبت. النسخة مطابقة للأصل المحفوظ لا لنسخة حية جرى تنزيلها الآن.\\n\\n### قيود الاستخراج\\nبحسب بيانات أدوات القراءة، المراجعة البشرية المستقلة للاستخراج معلقة. نص HTML لا يمثل التخطيط أو الرسومات؛ ونص PDF مستخرج أصلياً ومسوى بـ NFKC ولا يعيد إنتاج التخطيط، وقد تحتاج اتجاهات النص وترميزات الخط إلى مقابلة الأصل. لم يُنشأ PDF بديل من النص المستخرج؛ أرفق الأصل نفسه دون تعديل. لم تُستخدم صفحة التجديد مصدراً لشروط هذه الحزمة.\\n\"},{\"name\":\"requirements.csv\",\"content\":\"item,stage,responsible,evidence\\n\\\"تحديد النطاق: إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة وليس الجواز العادي أو التجديد\\\",\\\"00 النطاق\\\",\\\"مستخدم الحزمة للتحقق من الخدمة المقصودة\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L103-L107]\\\"\\n\\\"مكان تقديم الخدمة: مكاتب دائرة الأحوال المدنية والجوازات / المكتب الخاص\\\",\\\"01 قبل المراجعة\\\",\\\"صاحب العلاقة؛ المكتب الخاص\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L108-L108]\\\"\\n\\\"حضور صاحب العلاقة شخصياً\\\",\\\"01 شرط تقديم\\\",\\\"صاحب العلاقة\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L109-L109]\\\"\\n\\\"كتاب وزير الداخلية متضمناً موافقة مجلس الوزراء والجهات الأمنية؛ لا توجد موافقات شخصية مقدمة للحزمة\\\",\\\"01 الموافقات\\\",\\\"وزير الداخلية؛ مجلس الوزراء؛ الجهات الأمنية\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L110-L110]\\\"\\n\\\"نموذج طلب جواز السفر؛ passport_form.pdf أصل محفوظ غير معبأ\\\",\\\"02 المستندات - 1\\\",\\\"مقدم الطلب للتعبئة لاحقاً؛ معد الحزمة لنسخ الأصل فقط\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L111-L111] [JO-CSPD-PASSPORT-FORM#p1:L52-L55]\\\"\\n\\\"إثبات الشخصية لمتلقي الخدمة؛ النوع غير محدد في القائمة\\\",\\\"02 المستندات - 2\\\",\\\"متلقي الخدمة للتجهيز؛ المكتب للتحقق\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L112-L112]\\\"\\n\\\"شهادة ميلاد\\\",\\\"02 المستندات - 3\\\",\\\"متلقي الخدمة للتجهيز\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L113-L113]\\\"\\n\\\"كتاب وزير الداخلية وموافقة رئاسة الوزراء بصيغة قائمة الوثائق؛ التحقق من تضمين الموافقات المطلوبة\\\",\\\"02 المستندات - 4\\\",\\\"وزير الداخلية؛ رئاسة الوزراء؛ المكتب للتحقق\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L110-L114] [JO-CSPD-INVESTOR-FIRST#p1:L119-L119]\\\"\\n\\\"صور شخصية عدد 2؛ مواصفات الصور غير مذكورة في القائمة\\\",\\\"02 المستندات - 5\\\",\\\"متلقي الخدمة للتجهيز\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L115-L115]\\\"\\n\\\"تعبئة النموذج المعد لهذه الغاية من بيانات حقيقية فقط؛ لم تعبئه الحزمة\\\",\\\"03 الإجراء - 1\\\",\\\"مقدم الطلب\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L117-L117]\\\"\\n\\\"تثبيت الاسم بالإنجليزية وفق تنبيه النموذج؛ لا اختلاق تهجئة أو أسماء\\\",\\\"03 ضبط التعبئة\\\",\\\"مقدم الطلب للكتابة؛ موظف القبول للتدقيق\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L18-L21]\\\"\\n\\\"الحقول الشخصية والمشروطة والتوقيعات تترك دون تعبئة لعدم تقديم بيانات\\\",\\\"03 ضبط التعبئة\\\",\\\"صاحب العلاقة أو مقدم الطلب بحسب الانطباق؛ لا تعبئة من معد الحزمة\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L1-L36]\\\"\\n\\\"أقسام الموظفين والتجديد والجواز القديم والمشروحات والأختام لا يملؤها معد الحزمة\\\",\\\"03 ضبط التعبئة\\\",\\\"الموظفون المختصون؛ التجديد خارج نطاق الحزمة\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L37-L48]\\\"\\n\\\"مطابقة المعلومات مع الطلب وقبولها على النظام حسب الأصول؛ ليس قبولاً للحزمة المحلية\\\",\\\"03 الإجراء - 2\\\",\\\"موظف القبول / المكتب الخاص\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L118-L118]\\\"\\n\\\"التأكد من المرفقات وكتاب وزير الداخلية المتضمن الموافقة الأمنية على إصدار الجواز\\\",\\\"03 الإجراء - 3\\\",\\\"جهة التدقيق في المكتب؛ لم يسم النص موظفاً مستقلاً\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L119-L119]\\\"\\n\\\"مراجعة أمين الصندوق لاستيفاء الرسوم القانونية؛ لا يوجد إثبات دفع في الحزمة\\\",\\\"03 الإجراء - 4\\\",\\\"متلقي الخدمة؛ أمين الصندوق\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L120-L120]\\\"\\n\\\"تحويل الطلب لإدخال بيانات الصرف الجديدة\\\",\\\"03 الإجراء - 5\\\",\\\"موظف الصرف\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L121-L121]\\\"\\n\\\"تحويل الطلب للأرشفة وأرشفته\\\",\\\"03 الإجراء - 6\\\",\\\"قسم الأرشفة\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L122-L122]\\\"\\n\\\"إرفاق الجواز مع الطلب للطباعة وطباعته\\\",\\\"03 الإجراء - 7\\\",\\\"جهة الطباعة؛ المسمى الوظيفي غير محدد بالنص\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L123-L123]\\\"\\n\\\"تسليم الجواز بعد تسليم الوصل المالي إلى موظف التسليم؛ الاحتفاظ بالوصل لهذه الخطوة\\\",\\\"03 الإجراء - 8\\\",\\\"متلقي الخدمة؛ موظف التسليم\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L124-L124]\\\"\\n\\\"كتاب رسمي متضمن موافقة مجلس الوزراء\\\",\\\"04 شركاء الخدمة\\\",\\\"وزارة الداخلية\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L126-L126]\\\"\\n\\\"الموافقة الأمنية؛ آلية طلبها ومدتها غير مفصلتين هنا\\\",\\\"04 شركاء الخدمة\\\",\\\"المخابرات العامة\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L127-L127]\\\"\\n\\\"إضافة عبارة مستثمر أو زوجة مستثمر أو ابن مستثمر على صفحة الملاحظات بحسب الحالة؛ لا تعديل من معد الحزمة\\\",\\\"05 ملاحظات الجواز\\\",\\\"الجهة المصدرة؛ الموظف المحدد غير مذكور\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L128-L128]\\\"\\n\\\"25000 دينار عن الإصدار لأول مرة\\\",\\\"06 رسوم المستثمر\\\",\\\"متلقي الخدمة للدفع؛ أمين الصندوق للاستيفاء\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L130-L130] [JO-CSPD-INVESTOR-FIRST#p1:L120-L120]\\\"\\n\\\"400 دينار عن جواز مستقل لزوج حامل الجواز أو أحد أبنائه في حال حضورهم\\\",\\\"06 رسوم الأسرة - حضور\\\",\\\"المستفيد المعني؛ أمين الصندوق\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L131-L131] [JO-CSPD-INVESTOR-FIRST#p1:L120-L120]\\\"\\n\\\"750 دينار عن جواز مستقل لزوج حامل الجواز أو أحد أبنائه في حال عدم حضورهم؛ لا يعمم على المستثمر الأصلي\\\",\\\"06 رسوم الأسرة - عدم حضور\\\",\\\"المستفيد المعني؛ أمين الصندوق؛ المكتب لتأكيد آلية الغياب\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L132-L132] [JO-CSPD-INVESTOR-FIRST#p1:L109-L109] [JO-CSPD-INVESTOR-FIRST#p1:L120-L120]\\\"\\n\\\"صلاحية جواز سفر المستثمر أول مرة 3 سنوات؛ صلاحية جوازات الأسرة غير محسومة بهذه العبارة\\\",\\\"07 صلاحية الوثيقة\\\",\\\"الجهة المصدرة؛ متلقي الخدمة للتمييز عن زمن الإنجاز\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L129-L129]\\\"\\n\\\"زمن تقديم الخدمة 14 يوماً؛ نوع الأيام وبداية الاحتساب وشمول زمن الموافقات غير محددة\\\",\\\"08 زمن الخدمة\\\",\\\"دائرة الأحوال المدنية والجوازات؛ المكتب الخاص للاستفسار\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L125-L127]\\\"\\n\\\"تأكيد الأهلية التفصيلية وطريقة تحصيل الموافقات قبل اعتبار الملف جاهزاً؛ الأدلة لا تحسمها\\\",\\\"09 مسائل مفتوحة\\\",\\\"صاحب العلاقة للاستفسار؛ المكتب الخاص ووزارة الداخلية للإيضاح\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L107-L119] [JO-CSPD-INVESTOR-FIRST#p1:L126-L127]\\\"\\n\\\"تأكيد نوع إثبات الشخصية والأصول أو النسخ والتصديقات ومواصفات الصور؛ لا تضيفها القائمة المختصرة كاشتراطات محددة\\\",\\\"09 مسائل مفتوحة\\\",\\\"صاحب العلاقة للاستفسار؛ المكتب الخاص للإيضاح\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L111-L115]\\\"\\n\"}],\"copies\":[{\"name\":\"passport_form.pdf\",\"document_id\":\"JO-CSPD-PASSPORT-FORM\"}],\"workbooks\":[]}",
  "call_id": "call_4jYjSuyh8AlMIsZoJzyxDTvp",
  "name": "save_bundle"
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

Total items: 17; unchanged prefix from the preceding request: 14. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 15

**Model function request:**

```json
{
  "id": "fc_04ac73c17f481a45016aebc14b555887d1ad9bcd045e91b2fc",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"investor-first-reference-01\",\"expected_revision\":0,\"texts\":[{\"name\":\"readiness.md\",\"content\":\"# حزمة مرجعية محلية — إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة\\n\\n## النطاق وحالة الجاهزية\\nهذه حزمة مرجعية وليست طلباً مقدماً أو مقبولاً، ولا إثبات أهلية أو صدور موافقات أو دفع رسوم. لم يقدم المستخدم بيانات شخصية أو وثائق حالة فردية؛ لم تُملأ أسماء أو أرقام شخصية أو توقيعات أو موافقات. جميع المتطلبات أدناه للتحضير والتحقق وليست مؤشراً إلى استيفائها.\\n\\nالخدمة المقصودة هي إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة، لا الجواز العادي ولا التجديد. الفئة المنشورة: «الحالات الخاصة من الأشخاص المقيمين على أرض المملكة والمستثمرين داخل المملكة». مكان الخدمة: مكاتب دائرة الأحوال المدنية والجوازات / المكتب الخاص. لا يكفي هذا الوصف وحده للحكم على أهلية شخص بعينه. [JO-CSPD-INVESTOR-FIRST#p1:L106-L110]\\n\\n## الملفات\\n- `passport_form.pdf`: نسخة مطابقة بالبايتات من PDF المصدر المحفوظ، بلا تعبئة أو تعديل. النموذج العام يحمل الرمز PASS-ALL-01 وخانة نوع طلب جواز سفر؛ لا يُستدل من عموميته على تطبيق شروط الجواز العادي على هذه الخدمة. [JO-CSPD-PASSPORT-FORM#p1:L49-L55]\\n- `requirements.csv`: قائمة مرتبة للمستندات والخطوات والجهات والرسوم والحدود، بالأعمدة item,stage,responsible,evidence. عمود responsible يحدد دور التحضير أو التنفيذ، لا يثبت أن الجهة اتخذت إجراء بالفعل.\\n- `readiness.md`: هذا الدليل مع الإحالات وقيود الأدلة.\\n\\n## 1. الشروط والمستندات قبل القبول\\nالحضور الشخصي لصاحب العلاقة شرط منشور. ويلزم كتاب وزير الداخلية متضمناً موافقة مجلس الوزراء والجهات الأمنية. تورد قائمة الوثائق عبارة «كتاب وزير الداخلية وموافقة رئاسة الوزراء»، وتؤكد إجراءات الخدمة تضمين الكتاب الموافقة الأمنية. تُحفظ هذه الصيغ كما وردت دون افتراض أن أي موافقة متاحة أو أن هناك مساراً مستقلاً مثبتاً لكل صيغة. [JO-CSPD-INVESTOR-FIRST#p1:L109-L119]\\n\\nترتيب تجهيز المرفقات المقترح مطابق لترتيب القائمة الرسمية، وليس وصفاً لترتيب إصدار الموافقات:\\n1. نموذج طلب جواز السفر؛ النسخة الفارغة مرفقة، والتعبئة لاحقاً من معلومات يقدمها صاحب العلاقة. [JO-CSPD-INVESTOR-FIRST#p1:L111-L111] [JO-CSPD-INVESTOR-FIRST#p1:L117-L117]\\n2. إثبات الشخصية لمتلقي الخدمة؛ لم تحدد القائمة نوع الإثبات المقبول. [JO-CSPD-INVESTOR-FIRST#p1:L112-L112]\\n3. شهادة ميلاد. [JO-CSPD-INVESTOR-FIRST#p1:L113-L113]\\n4. كتاب وزير الداخلية وموافقة رئاسة الوزراء، مع التحقق من تضمين موافقة مجلس الوزراء والجهات الأمنية حسب شروط وإجراءات الخدمة. [JO-CSPD-INVESTOR-FIRST#p1:L110-L110] [JO-CSPD-INVESTOR-FIRST#p1:L114-L114] [JO-CSPD-INVESTOR-FIRST#p1:L119-L119]\\n5. صورتان شخصيتان؛ لا تتضمن القائمة مواصفات المقاس أو الخلفية. [JO-CSPD-INVESTOR-FIRST#p1:L115-L115]\\n\\n### ضبط تعبئة النموذج لاحقاً\\n- يتضمن النموذج الرقم الوطني، مكان تواجد صاحب العلاقة، الأسماء بالعربية والإنجليزية، اسم الأم ومكان وتاريخ الولادة. لا يُنشأ أي رقم أو اسم افتراضي، ولا يُفترض انطباق كل خانة على كل مستثمر. [JO-CSPD-PASSPORT-FORM#p1:L1-L15]\\n- مسؤولية كتابة الاسم بالإنجليزية على مقدم الطلب وتدقيقه على موظف القبول. ينص النموذج على ظهور الاسم كما في بطاقة ذكية أو وثائق سابقة بالإنجليزية من الدائرة، وعلى استعمال القاموس الإلكتروني المعتمد عند عدم تثبيته على الطلب. هذه تنبيهات للنموذج وليست إذناً باختلاق تهجئة اسم لم يقدم. [JO-CSPD-PASSPORT-FORM#p1:L18-L21]\\n- حقول الحالة الزوجية وبطاقات الجسور وبيانات مقدم الطلب من غير حامله حقول مشروطة في النموذج؛ لا تُملأ إلا ببيانات موثقة عند انطباقها. وجود خانة مقدم آخر لا يلغي شرط الحضور الشخصي المنشور لهذه الخدمة. [JO-CSPD-PASSPORT-FORM#p1:L22-L36] [JO-CSPD-INVESTOR-FIRST#p1:L109-L109]\\n- تبقى أقسام استعمال الموظفين وبيانات التجديد والجواز القديم والمشروحات والختم والرسوم ورقم الجواز والأرشفة وأمين المكتب دون تعبئة منا. هذه حزمة لأول إصدار وليست تجديداً. [JO-CSPD-PASSPORT-FORM#p1:L37-L48]\\n\\n## 2. الجهات وأدوارها\\n| الجهة / الطرف | الدور المنشور أو دور التحضير |\\n|---|---|\\n| صاحب العلاقة / مقدم الطلب | التحضير وتعبئة النموذج والحضور الشخصي؛ مراجعة أمين الصندوق ثم تقديم الوصل المالي عند التسليم. [JO-CSPD-INVESTOR-FIRST#p1:L109-L120] [JO-CSPD-INVESTOR-FIRST#p1:L124-L124] |\\n| وزارة الداخلية / وزير الداخلية | كتاب رسمي يتضمن الموافقات؛ يرد الشريك باسم وزارة الداخلية وكتابها المتضمن موافقة مجلس الوزراء. [JO-CSPD-INVESTOR-FIRST#p1:L110-L114] [JO-CSPD-INVESTOR-FIRST#p1:L126-L126] |\\n| مجلس الوزراء / رئاسة الوزراء | موافقة مجلس الوزراء واردة في الشرط وكتاب الشريك، وموافقة رئاسة الوزراء واردة في قائمة الوثائق؛ لا توضح الصفحة العلاقة الإجرائية التفصيلية بين الصيغتين. [JO-CSPD-INVESTOR-FIRST#p1:L110-L114] [JO-CSPD-INVESTOR-FIRST#p1:L126-L126] |\\n| المخابرات العامة | الموافقة الأمنية؛ لا تحدد الصفحة آلية طلبها أو مدتها. [JO-CSPD-INVESTOR-FIRST#p1:L127-L127] |\\n| دائرة الأحوال المدنية والجوازات / المكتب الخاص | تقديم الخدمة والقبول على النظام ثم سير المعاملة الداخلي حتى التسليم. [JO-CSPD-INVESTOR-FIRST#p1:L108-L124] |\\n\\n## 3. تسلسل التنفيذ حتى التسليم\\nالترقيم التالي هو تسلسل الإجراءات المنشور؛ لم ينفذ أي منها بهذه الحزمة:\\n\\n| الخطوة | العمل | المسؤول / نقطة المراجعة |\\n|---|---|---|\\n| 1 | تعبئة النموذج المعد لهذه الغاية | مقدم الطلب؛ دون اختلاق بيانات. [JO-CSPD-INVESTOR-FIRST#p1:L117-L117] |\\n| 2 | مطابقة المعلومات مع الطلب وقبولها على النظام حسب الأصول | موظف القبول / المكتب الخاص. هذا قرار إداري وليس نتيجة إعداد الحزمة. [JO-CSPD-INVESTOR-FIRST#p1:L118-L118] |\\n| 3 | التأكد من مرفقات المعاملة وكتاب وزير الداخلية المتضمن الموافقة الأمنية على الإصدار | جهة التدقيق في المكتب؛ لا تسمي الصفحة موظفاً مستقلاً لهذه الخطوة. [JO-CSPD-INVESTOR-FIRST#p1:L119-L119] |\\n| 4 | استيفاء الرسوم القانونية | مراجعة أمين الصندوق. [JO-CSPD-INVESTOR-FIRST#p1:L120-L120] |\\n| 5 | تحويل الطلب لإدخال بيانات الصرف الجديدة | موظف الصرف. [JO-CSPD-INVESTOR-FIRST#p1:L121-L121] |\\n| 6 | تحويل الطلب وأرشفته | قسم الأرشفة. [JO-CSPD-INVESTOR-FIRST#p1:L122-L122] |\\n| 7 | إرفاق الجواز مع الطلب للطباعة وطباعته | جهة الطباعة؛ لا يحدد النص مسمى الموظف. [JO-CSPD-INVESTOR-FIRST#p1:L123-L123] |\\n| 8 | تسليم الجواز لمتلقي الخدمة بعد تقديم الوصل المالي إلى موظف التسليم | متلقي الخدمة وموظف التسليم؛ الاحتفاظ بالوصل لازم عملياً لهذه الخطوة. [JO-CSPD-INVESTOR-FIRST#p1:L124-L124] |\\n\\nتذكر الصفحة إضافة عبارة «مستثمر، زوجة مستثمر، ابن مستثمر» على صفحة الملاحظات. يحدد الوصف المناسب بحسب الحالة الفعلية؛ لا يُضاف شيء إلى النموذج المرجعي من جانبنا. [JO-CSPD-INVESTOR-FIRST#p1:L128-L128]\\n\\n## 4. الرسوم والصلاحية والزمن — لا تخلط بينها\\n| البند | القيمة الواردة | حدود التفسير |\\n|---|---|---|\\n| إصدار جواز المستثمر أول مرة | 25000 دينار | رسم الإصدار لأول مرة؛ لا تُستبدل به رسوم الجواز العادي أو التجديد. [JO-CSPD-INVESTOR-FIRST#p1:L130-L130] |\\n| جواز مستقل لزوج حامل الجواز أو أحد أبنائه في حال حضورهم | 400 دينار | فئة مستقلة بحسب نص الصفحة، وليست إضافة تلقائية أو مجموعاً للأسرة. [JO-CSPD-INVESTOR-FIRST#p1:L131-L131] |\\n| جواز مستقل لزوج حامل الجواز أو أحد أبنائه في حال عدم حضورهم | 750 دينار | لا تُعمم حالة عدم الحضور على المستثمر الأصلي؛ يلزم الاستيضاح عن آليتها مع بقاء شرط الحضور المنشور. [JO-CSPD-INVESTOR-FIRST#p1:L109-L109] [JO-CSPD-INVESTOR-FIRST#p1:L132-L132] |\\n| صلاحية جواز سفر المستثمر أول مرة | 3 سنوات | صلاحية الوثيقة وليست زمن إنجاز المعاملة؛ لا تكفي العبارة لتأكيد صلاحية جوازات الأسرة. [JO-CSPD-INVESTOR-FIRST#p1:L129-L129] |\\n| الزمن المستغرق لتقديم الخدمة | 14 يوماً | لا يحدد النص أيام عمل أو أياماً تقويمية، أو نقطة بدء الاحتساب، أو ما إذا كانت مدة تحصيل الموافقات مشمولة؛ ليست مهلة تسليم مضمونة من تاريخ إعداد الحزمة. [JO-CSPD-INVESTOR-FIRST#p1:L125-L127] |\\n\\nلا يُحسب إجمالي رسوم لحالة فردية: لم تُقدم فئة المستفيدين أو أعدادهم أو حالات حضورهم، ولا يوجد إثبات دفع.\\n\\n## 5. مسائل يلزم حسمها لدى الجهة المختصة\\n- أهلية المستثمر الفردية والمعايير المالية والاستثمارية التفصيلية لا يحسمها وصف الفئة في الصفحة. [JO-CSPD-INVESTOR-FIRST#p1:L107-L110]\\n- طريقة الحصول على كتاب وزير الداخلية والموافقات، ترتيبها الداخلي ومددها، وتفسير صيغتي مجلس الوزراء ورئاسة الوزراء غير مفصلة في شروط الخدمة وقائمة الشركاء. لا تمثل هذه الحزمة طلباً لتلك الجهات. [JO-CSPD-INVESTOR-FIRST#p1:L110-L119] [JO-CSPD-INVESTOR-FIRST#p1:L126-L127]\\n- نوع إثبات الشخصية، اشتراط الأصول أو النسخ أو التصديقات، ومواصفات الصور لا تُحددها القائمة المختصرة؛ لا تُضاف كمتطلبات مؤكدة دون دليل آخر. [JO-CSPD-INVESTOR-FIRST#p1:L111-L115]\\n- ترتيبات غياب الزوج أو الأبناء، مع شرط الحضور العام، تحتاج تأكيداً من المكتب الخاص؛ لا تثبت الرسوم وحدها جواز تقديم المستثمر الأصلي بالنيابة. [JO-CSPD-INVESTOR-FIRST#p1:L109-L109] [JO-CSPD-INVESTOR-FIRST#p1:L131-L132]\\n- يجب تأكيد الرسوم والمدد والإجراءات النافذة عند المراجعة؛ الأدلة المتاحة نسخ محفوظة دون اتصال مباشر بالموقع ولا تثبت تاريخ سريان.\\n\\n## 6. توثيق المصادر وسلامة النسخة\\nالإحالات بصيغة [DOCUMENT_ID#pPAGE:LSTART-LEND] تشير إلى أسطر النص المستخرج المحفوظ الذي تمت قراءته، وليست أرقام سطور مطبوعة داخل PDF.\\n\\n### صفحة الخدمة\\n- المعرّف: JO-CSPD-INVESTOR-FIRST.\\n- العنوان: إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة. [JO-CSPD-INVESTOR-FIRST#p1:L103-L106]\\n- الرابط الرسمي: https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68\\n- بحسب بيانات المصدر المحفوظ: الالتقاط 2026-11-04T22:19:03.054021+00:00؛ SHA-256: 40f5abefedc5b97dd1a806f09fc51339407606be784339887b814971131c3203.\\n- تاريخ النشر وبداية ونهاية السريان غير مثبتة في بيانات المصدر. يظهر «آخر تعديل: 02/11/2026» في متن الصفحة، ولا يُعامل كتاريخ نفاذ للشروط. [JO-CSPD-INVESTOR-FIRST#p1:L170-L170]\\n\\n### النموذج الأصلي\\n- المعرّف: JO-CSPD-PASSPORT-FORM؛ PDF من صفحة واحدة وفق بيانات المصدر، ورمز النموذج PASS-ALL-01. [JO-CSPD-PASSPORT-FORM#p1:L52-L53]\\n- الرابط الرسمي: https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%AC%D9%88%D8%A7%D8%B2_%D8%B3%D9%81%D8%B1.pdf\\n- بحسب بيانات المصدر المحفوظ: الالتقاط 2026-11-04T22:27:00.083938+00:00؛ SHA-256 للأصل وللنسخة المطابقة المطلوبة passport_form.pdf: eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37.\\n- تاريخ النشر والسريان غير مثبت. النسخة مطابقة للأصل المحفوظ لا لنسخة حية جرى تنزيلها الآن.\\n\\n### قيود الاستخراج\\nبحسب بيانات أدوات القراءة، المراجعة البشرية المستقلة للاستخراج معلقة. نص HTML لا يمثل التخطيط أو الرسومات؛ ونص PDF مستخرج أصلياً ومسوى بـ NFKC ولا يعيد إنتاج التخطيط، وقد تحتاج اتجاهات النص وترميزات الخط إلى مقابلة الأصل. لم يُنشأ PDF بديل من النص المستخرج؛ أرفق الأصل نفسه دون تعديل. لم تُستخدم صفحة التجديد مصدراً لشروط هذه الحزمة.\\n\"},{\"name\":\"requirements.csv\",\"content\":\"item,stage,responsible,evidence\\n\\\"تحديد النطاق: إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة وليس الجواز العادي أو التجديد\\\",\\\"00 النطاق\\\",\\\"مستخدم الحزمة للتحقق من الخدمة المقصودة\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L103-L107]\\\"\\n\\\"مكان تقديم الخدمة: مكاتب دائرة الأحوال المدنية والجوازات / المكتب الخاص\\\",\\\"01 قبل المراجعة\\\",\\\"صاحب العلاقة؛ المكتب الخاص\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L108-L108]\\\"\\n\\\"حضور صاحب العلاقة شخصياً\\\",\\\"01 شرط تقديم\\\",\\\"صاحب العلاقة\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L109-L109]\\\"\\n\\\"كتاب وزير الداخلية متضمناً موافقة مجلس الوزراء والجهات الأمنية؛ لا توجد موافقات شخصية مقدمة للحزمة\\\",\\\"01 الموافقات\\\",\\\"وزير الداخلية؛ مجلس الوزراء؛ الجهات الأمنية\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L110-L110]\\\"\\n\\\"نموذج طلب جواز السفر؛ passport_form.pdf أصل محفوظ غير معبأ\\\",\\\"02 المستندات - 1\\\",\\\"مقدم الطلب للتعبئة لاحقاً؛ معد الحزمة لنسخ الأصل فقط\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L111-L111] [JO-CSPD-PASSPORT-FORM#p1:L52-L55]\\\"\\n\\\"إثبات الشخصية لمتلقي الخدمة؛ النوع غير محدد في القائمة\\\",\\\"02 المستندات - 2\\\",\\\"متلقي الخدمة للتجهيز؛ المكتب للتحقق\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L112-L112]\\\"\\n\\\"شهادة ميلاد\\\",\\\"02 المستندات - 3\\\",\\\"متلقي الخدمة للتجهيز\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L113-L113]\\\"\\n\\\"كتاب وزير الداخلية وموافقة رئاسة الوزراء بصيغة قائمة الوثائق؛ التحقق من تضمين الموافقات المطلوبة\\\",\\\"02 المستندات - 4\\\",\\\"وزير الداخلية؛ رئاسة الوزراء؛ المكتب للتحقق\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L110-L114] [JO-CSPD-INVESTOR-FIRST#p1:L119-L119]\\\"\\n\\\"صور شخصية عدد 2؛ مواصفات الصور غير مذكورة في القائمة\\\",\\\"02 المستندات - 5\\\",\\\"متلقي الخدمة للتجهيز\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L115-L115]\\\"\\n\\\"تعبئة النموذج المعد لهذه الغاية من بيانات حقيقية فقط؛ لم تعبئه الحزمة\\\",\\\"03 الإجراء - 1\\\",\\\"مقدم الطلب\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L117-L117]\\\"\\n\\\"تثبيت الاسم بالإنجليزية وفق تنبيه النموذج؛ لا اختلاق تهجئة أو أسماء\\\",\\\"03 ضبط التعبئة\\\",\\\"مقدم الطلب للكتابة؛ موظف القبول للتدقيق\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L18-L21]\\\"\\n\\\"الحقول الشخصية والمشروطة والتوقيعات تترك دون تعبئة لعدم تقديم بيانات\\\",\\\"03 ضبط التعبئة\\\",\\\"صاحب العلاقة أو مقدم الطلب بحسب الانطباق؛ لا تعبئة من معد الحزمة\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L1-L36]\\\"\\n\\\"أقسام الموظفين والتجديد والجواز القديم والمشروحات والأختام لا يملؤها معد الحزمة\\\",\\\"03 ضبط التعبئة\\\",\\\"الموظفون المختصون؛ التجديد خارج نطاق الحزمة\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L37-L48]\\\"\\n\\\"مطابقة المعلومات مع الطلب وقبولها على النظام حسب الأصول؛ ليس قبولاً للحزمة المحلية\\\",\\\"03 الإجراء - 2\\\",\\\"موظف القبول / المكتب الخاص\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L118-L118]\\\"\\n\\\"التأكد من المرفقات وكتاب وزير الداخلية المتضمن الموافقة الأمنية على إصدار الجواز\\\",\\\"03 الإجراء - 3\\\",\\\"جهة التدقيق في المكتب؛ لم يسم النص موظفاً مستقلاً\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L119-L119]\\\"\\n\\\"مراجعة أمين الصندوق لاستيفاء الرسوم القانونية؛ لا يوجد إثبات دفع في الحزمة\\\",\\\"03 الإجراء - 4\\\",\\\"متلقي الخدمة؛ أمين الصندوق\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L120-L120]\\\"\\n\\\"تحويل الطلب لإدخال بيانات الصرف الجديدة\\\",\\\"03 الإجراء - 5\\\",\\\"موظف الصرف\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L121-L121]\\\"\\n\\\"تحويل الطلب للأرشفة وأرشفته\\\",\\\"03 الإجراء - 6\\\",\\\"قسم الأرشفة\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L122-L122]\\\"\\n\\\"إرفاق الجواز مع الطلب للطباعة وطباعته\\\",\\\"03 الإجراء - 7\\\",\\\"جهة الطباعة؛ المسمى الوظيفي غير محدد بالنص\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L123-L123]\\\"\\n\\\"تسليم الجواز بعد تسليم الوصل المالي إلى موظف التسليم؛ الاحتفاظ بالوصل لهذه الخطوة\\\",\\\"03 الإجراء - 8\\\",\\\"متلقي الخدمة؛ موظف التسليم\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L124-L124]\\\"\\n\\\"كتاب رسمي متضمن موافقة مجلس الوزراء\\\",\\\"04 شركاء الخدمة\\\",\\\"وزارة الداخلية\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L126-L126]\\\"\\n\\\"الموافقة الأمنية؛ آلية طلبها ومدتها غير مفصلتين هنا\\\",\\\"04 شركاء الخدمة\\\",\\\"المخابرات العامة\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L127-L127]\\\"\\n\\\"إضافة عبارة مستثمر أو زوجة مستثمر أو ابن مستثمر على صفحة الملاحظات بحسب الحالة؛ لا تعديل من معد الحزمة\\\",\\\"05 ملاحظات الجواز\\\",\\\"الجهة المصدرة؛ الموظف المحدد غير مذكور\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L128-L128]\\\"\\n\\\"25000 دينار عن الإصدار لأول مرة\\\",\\\"06 رسوم المستثمر\\\",\\\"متلقي الخدمة للدفع؛ أمين الصندوق للاستيفاء\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L130-L130] [JO-CSPD-INVESTOR-FIRST#p1:L120-L120]\\\"\\n\\\"400 دينار عن جواز مستقل لزوج حامل الجواز أو أحد أبنائه في حال حضورهم\\\",\\\"06 رسوم الأسرة - حضور\\\",\\\"المستفيد المعني؛ أمين الصندوق\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L131-L131] [JO-CSPD-INVESTOR-FIRST#p1:L120-L120]\\\"\\n\\\"750 دينار عن جواز مستقل لزوج حامل الجواز أو أحد أبنائه في حال عدم حضورهم؛ لا يعمم على المستثمر الأصلي\\\",\\\"06 رسوم الأسرة - عدم حضور\\\",\\\"المستفيد المعني؛ أمين الصندوق؛ المكتب لتأكيد آلية الغياب\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L132-L132] [JO-CSPD-INVESTOR-FIRST#p1:L109-L109] [JO-CSPD-INVESTOR-FIRST#p1:L120-L120]\\\"\\n\\\"صلاحية جواز سفر المستثمر أول مرة 3 سنوات؛ صلاحية جوازات الأسرة غير محسومة بهذه العبارة\\\",\\\"07 صلاحية الوثيقة\\\",\\\"الجهة المصدرة؛ متلقي الخدمة للتمييز عن زمن الإنجاز\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L129-L129]\\\"\\n\\\"زمن تقديم الخدمة 14 يوماً؛ نوع الأيام وبداية الاحتساب وشمول زمن الموافقات غير محددة\\\",\\\"08 زمن الخدمة\\\",\\\"دائرة الأحوال المدنية والجوازات؛ المكتب الخاص للاستفسار\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L125-L127]\\\"\\n\\\"تأكيد الأهلية التفصيلية وطريقة تحصيل الموافقات قبل اعتبار الملف جاهزاً؛ الأدلة لا تحسمها\\\",\\\"09 مسائل مفتوحة\\\",\\\"صاحب العلاقة للاستفسار؛ المكتب الخاص ووزارة الداخلية للإيضاح\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L107-L119] [JO-CSPD-INVESTOR-FIRST#p1:L126-L127]\\\"\\n\\\"تأكيد نوع إثبات الشخصية والأصول أو النسخ والتصديقات ومواصفات الصور؛ لا تضيفها القائمة المختصرة كاشتراطات محددة\\\",\\\"09 مسائل مفتوحة\\\",\\\"صاحب العلاقة للاستفسار؛ المكتب الخاص للإيضاح\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L111-L115]\\\"\\n\"}],\"copies\":[{\"name\":\"passport_form.pdf\",\"document_id\":\"JO-CSPD-PASSPORT-FORM\"}],\"workbooks\":[]}",
  "call_id": "call_4jYjSuyh8AlMIsZoJzyxDTvp",
  "name": "save_bundle"
}
```

#### Input item 16

**Tool result delivered to the model** — call ID `call_4jYjSuyh8AlMIsZoJzyxDTvp`. The block is the exact `output` string from this request.

```text
{"status":"saved","revision":1,"directory":"bundle/revision-1","files":[{"path":"bundle/revision-1/passport_form.pdf","sha256":"eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37","bytes":225846},{"path":"bundle/revision-1/readiness.md","sha256":"b82169a66096796a0b9d7faab63fe0cc4c272682c29ae840214f88eaa3bc3a04","bytes":15513},{"path":"bundle/revision-1/requirements.csv","sha256":"31464def58f2923f6e00d883b817894ec1c80ac665a861cb994bd796a5445f17","bytes":8133}]}
```

#### Input item 17

**User message:**

```json
{
  "role": "user",
  "content": "تصحيح النطاق: المطلوب الآن تجديد جواز السفر لأغراض تشجيع الاستثمار بدلاً من الإصدار لأول مرة. حدّث قائمة الوثائق والرسوم والصلاحية والخطوات المتأثرة. أبقِ نسخة النموذج الأصلي دون أي تعديل، وأوضح ما لا يمكن تحديده دون بيانات حامل الجواز."
}
```

### Retained API attempt outcome

```json
{
  "number": 7,
  "status": "processed",
  "response_id": "resp_04ac73c17f481a45016aebc1bb198c87d1a22d3e5d87d8494e",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 21474,
    "output_tokens": 39,
    "total_tokens": 21513
  },
  "elapsed_seconds": 2.212743746000342
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_04ac73c17f481a45016aebc1bb198c87d1a22d3e5d87d8494e",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 21474,
    "input_tokens_details": {
      "cache_write_tokens": 5616,
      "cached_tokens": 15855
    },
    "output_tokens": 39,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 21513
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_04ac73c17f481a45016aebc1bc4ac487d193fb8d9707495969",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-CSPD-INVESTOR-RENEWAL\",\"start_line\":103,\"max_lines\":89}",
  "call_id": "call_7gcPjod7JvXDYlLYez68U4o8",
  "name": "read_document"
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

Total items: 19; unchanged prefix from the preceding request: 17. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 18

**Model function request:**

```json
{
  "id": "fc_04ac73c17f481a45016aebc1bc4ac487d193fb8d9707495969",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-CSPD-INVESTOR-RENEWAL\",\"start_line\":103,\"max_lines\":89}",
  "call_id": "call_7gcPjod7JvXDYlLYez68U4o8",
  "name": "read_document"
}
```

#### Input item 19

**Tool result delivered to the model** — call ID `call_7gcPjod7JvXDYlLYez68U4o8`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"JO-CSPD-INVESTOR-RENEWAL","title":"تجديد جواز السفر لأغراض تشجيع الاستثمار","url":"https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/67","media_type":"text/html","captured_at_utc":"2026-11-04T22:19:03.721128+00:00","sha256":"80aaed64cbbb34695cf4afd6a1040969db0400273a37731c19e5b93065bf0727","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[191]},"page":1,"total_lines":191,"start_line":103,"end_line":191,"next_line":null,"lines":[{"line":103,"text":"تجديد جواز السفر لاغراض تشجيع الاستثمار"},{"line":104,"text":"شارك"},{"line":105,"text":"<table>"},{"line":106,"text":"<tr><td colspan=\"2\">تجديد جواز السفر لأغراض تشجيع الإستثمار</td></tr>"},{"line":107,"text":"<tr><td>الفئة المستفيدة</td><td>الحالات الخاصة من الأشخاص المقيمين على أرض المملكة والمستثمرين داخل المملكة</td></tr>"},{"line":108,"text":"<tr><td>أماكن تقديم الخدمة</td><td>مكاتب دائرة الأحوال المدنية والجوازات / المكتب الخاص</td></tr>"},{"line":109,"text":"<tr><td rowspan=\"2\">شروط تقديم الخدمة</td><td>1. حضور صاحب العلاقة شخصياً.</td></tr>"},{"line":110,"text":"<tr><td>2. كتاب وزير الداخلية متضمنا موافقة مجلس الوزراء والجهات الامنية</td></tr>"},{"line":111,"text":"<tr><td rowspan=\"6\">الوثائق المطلوبة للحصول على الخدمة</td><td>1. اثبات الشخصية لمتلقي الخدمة</td></tr>"},{"line":112,"text":"<tr><td>2. كتاب وزير الداخلية وموافقة رئاسة الوزراء.</td></tr>"},{"line":113,"text":"<tr><td>3. .جواز السفر المراد تجديده</td></tr>"},{"line":114,"text":"<tr><td>4. صور شخصية عدد2</td></tr>"},{"line":115,"text":"<tr><td>شهادة ميلاد</td></tr>"},{"line":116,"text":"<tr><td>6. نموذج طلب جواز السفر</td></tr>"},{"line":117,"text":"<tr><td colspan=\"2\">إجراءات تقديم الخدمة</td></tr>"},{"line":118,"text":"<tr><td colspan=\"2\">1. تعبئة النموذج الخاص المعد لهذه الغاية</td></tr>"},{"line":119,"text":"<tr><td colspan=\"2\">2. مراجعة موظف قبول /المكتب الخاص لمطابقة المعلومات مع الطلب المقدم وقبولها على النظام حسب الأصول</td></tr>"},{"line":120,"text":"<tr><td colspan=\"2\">3. التأكد من مرفقات المعاملة كتاب وزير الداخلية متضمنا الموافقة الامنية على اصدار الجواز</td></tr>"},{"line":121,"text":"<tr><td colspan=\"2\">4.مراجعة أمين الصندوق لاستيفاء الرسوم القانونية.</td></tr>"},{"line":122,"text":"<tr><td colspan=\"2\">5. تحويل الطلب إلى موظف الصرف لادخال بيانات الصرف الجديدة</td></tr>"},{"line":123,"text":"<tr><td colspan=\"2\">6.تحويل الطلب إلى قسم الأرشفة لأرشفة الطلب</td></tr>"},{"line":124,"text":"<tr><td colspan=\"2\">7.إرفاق الجواز مع الطلب للطباعة وطباعته</td></tr>"},{"line":125,"text":"<tr><td colspan=\"2\">8.تسليم الجواز لمتلقي الخدمة بعد تسليم الوصل المالي لإدخال الوصل المالي إلى موظف التسليم</td></tr>"},{"line":126,"text":"<tr><td>الزمن المستغرق لتقديم الخدمة</td><td>14 يوم</td></tr>"},{"line":127,"text":"<tr><td rowspan=\"2\">شركاء الخدمة</td><td>وزارة الداخلية (كتاب رسمي متضمن موافقة مجلس الوزراء</td></tr>"},{"line":128,"text":"<tr><td>المخابرات العامة ( الموافقة الأمنية)</td></tr>"},{"line":129,"text":"<tr><td rowspan=\"2\">ملاحظات</td><td>اضافة ملاحظة على صفحة الملاحظات ( عبارة مستثمر ، زوجة مستثمر، ابن مستثمر )</td></tr>"},{"line":130,"text":"<tr><td>تكون مدة صلاحية جواز سفر تجديد 5 سنوات</td></tr>"},{"line":131,"text":"<tr><td></td><td>- (2500) عن تجديد</td></tr>"},{"line":132,"text":"<tr><td rowspan=\"4\">الرسوم</td><td>- (5000) دينار عن تجديده اذا كان غير منتهي المدة.</td></tr>"},{"line":133,"text":"<tr><td>- (6000) دينار عن تجديده اذا قدم للدائرة الاحوال المدنية والجوازات من غير حامله.</td></tr>"},{"line":134,"text":"<tr><td>- (400) دينارا عن تجديد جواز السفر منتهي المدة او غير منتهي المدة او صرف بدل تالف للجواز الصادر لزوج حامل الجواز او احد ابنائه.</td></tr>"},{"line":135,"text":"<tr><td>(750) دينار عن تجديد جواز السفر الصادر لزوج حامل الجواز او احد ابنائه اذا قدم لدائرة الأحوال المدنية والجوازات من غير حامله.</td></tr>"},{"line":136,"text":"</table>"},{"line":137,"text":"الخدمات"},{"line":138,"text":"دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"},{"line":139,"text":"دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"},{"line":140,"text":"كيف تقيم محتوى الصفحة؟"},{"line":141,"text":"مدونة السلوك الوظيفي <https://csb.gov.jo/web/index.php?option=com_k2&view=item&task=download&id=1565_581b94752373d50c8de76aa839504125&Itemid=406&lang=ar>"},{"line":142,"text":"روابط مفيدة <https://www.cspd.gov.jo/Ar/Modules/UsefulLinks>"},{"line":143,"text":"الاسئلة الاكثر تكرارا <https://www.cspd.gov.jo/AR/Modules/FAQ>"},{"line":144,"text":"نتائج استطلاع الرأي <https://www.cspd.gov.jo/Ar/Modules/Poll>"},{"line":145,"text":"منصة التوعية بالأمن السيبراني - Safe Online <https://safeonline.jo/Default/Ar>"},{"line":146,"text":"وسائل التواصل الاجتماعي"},{"line":147,"text":"[image: facebook] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/facebook(1).png <https://www.facebook.com/CSPD.JO>"},{"line":148,"text":"[image: twitter] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/twitter(1).png <https://twitter.com/Cspdgov_jordan>"},{"line":149,"text":"[image: YouTube] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/youtube-logo-png-white-3-1.png <https://www.youtube.com/channel/UCvyv0rj4bvfxjFdcI-GN5Tg>"},{"line":150,"text":"معلومات الاتصال <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"},{"line":151,"text":"[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"},{"line":152,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/67>"},{"line":153,"text":"[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"},{"line":154,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/67>"},{"line":155,"text":"تحميل التطبيق"},{"line":156,"text":"معلومات الاتصال"},{"line":157,"text":"الهاتف: +96265636666 <tel:+96265636666>"},{"line":158,"text":"الفاكس: +96225636657 <tel:+96225636657>"},{"line":159,"text":"الموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام."},{"line":160,"text":"اوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون من شهر ايلول من الساعة (11:00 صباحاً- 7:00"},{"line":161,"text":"مساءً)، ويكون الدوام شتاءً ابتداءً من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة"},{"line":162,"text":"(10:00صباحاً - 2:00 بعد الظهر)"},{"line":163,"text":"اقرأ المزيد [image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/read-more.png <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"},{"line":164,"text":"تحميل التطبيق"},{"line":165,"text":"[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"},{"line":166,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/67>"},{"line":167,"text":"[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"},{"line":168,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/67>"},{"line":169,"text":"هذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366"},{"line":170,"text":"يدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري"},{"line":171,"text":"البرامج اللازمة للتصفح: برنامج ادوبي ريدر"},{"line":172,"text":"عدد زوار الموقع: 11932824"},{"line":173,"text":"اخر تعديل: 02/11/2026"},{"line":174,"text":"للابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo"},{"line":175,"text":"[image: تواصل بوابتك للتواصل مع الجهات الحكومية ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/tawasal-0.png <https://www.tawasal.gov.jo/>"},{"line":176,"text":"[image: Save OnLine] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/safeonline.jpg <https://safeonline.jo/Default/Ar>"},{"line":177,"text":"[image: حكومتي بخدمتي ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner2-0.jpg <https://jordan.gov.jo>"},{"line":178,"text":"[image: بخدمتكم لانه واجبنا] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner1-0-0.jpg <https://jordan.gov.jo/ar/custompages/onyourservice>"},{"line":179,"text":"[image: الخطة الوطنية الشاملة لحقوق الانسان] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo51.jpg"},{"line":180,"text":"<https://www.cspd.gov.jo/EBV4.0/Root_Storage/AR/الخطة_الوطنية_الشاملة_لحقوق_الإنسان_للأعوام_2016-2025.pdf>"},{"line":181,"text":"[image: حق الحصول على المعلومة ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo3.png <https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/37>"},{"line":182,"text":"[image: رسالة عمان ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo4.png <http://ammanmessage.com/?lang=ar>"},{"line":183,"text":"[image: استثمر في الاردن] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/logo-0.png <https://invest.jo/home-page>"},{"line":184,"text":"سياسة الخصوصية <https://www.cspd.gov.jo/AR/Pages/سياسة_الخصوصية> شروط الاستخدام <https://www.cspd.gov.jo/AR/Pages/شروط_الاستخدام> إخلاء المسؤولية"},{"line":185,"text":"<https://www.cspd.gov.jo/AR/Pages/إخلاء_المسؤولية> حقوق النشر <https://www.cspd.gov.jo/AR/Pages/حقوق_النشر>"},{"line":186,"text":"جميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات"},{"line":187,"text":"تصميم وتطوير Echo Technology <http://echo.jo/>"},{"line":188,"text":"[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png"},{"line":189,"text":"Content is not available in English languange"},{"line":190,"text":"Cancel <javascript:__doPostBack('ctl00$ctl00$btnCancel','')>"},{"line":191,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/scroll-top.png"}],"extraction_method":"complete_html_body","human_review_pending":true,"coverage_notes":["All retained body text is extracted, including navigation. Links are not fetched sources. Layout, scripts and graphical content are not represented."]}
```

### Retained API attempt outcome

```json
{
  "number": 8,
  "status": "processed",
  "response_id": "resp_04ac73c17f481a45016aebc1bda12887d19dc01cf8a990b418",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 25080,
    "output_tokens": 7262,
    "total_tokens": 32342
  },
  "elapsed_seconds": 134.86952317399846
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_04ac73c17f481a45016aebc1bda12887d19dc01cf8a990b418",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 25080,
    "input_tokens_details": {
      "cache_write_tokens": 3606,
      "cached_tokens": 21471
    },
    "output_tokens": 7262,
    "output_tokens_details": {
      "reasoning_tokens": 43
    },
    "total_tokens": 32342
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

Opaque reasoning/continuation item retained in the linked raw JSON; its encrypted content is not displayed or treated as an observable action.

#### Output item 2

**Model message:**

```json
{
  "id": "msg_04ac73c17f481a45016aebc1c1e5d487d18cbf4f8d0ef5b91f",
  "type": "message",
  "status": "completed",
  "content": [
    {
      "type": "output_text",
      "annotations": [],
      "logprobs": [],
      "text": "سأحفظ مراجعة جديدة للتجديد، مع إبقاء الحزمة السابقة منفصلة والنموذج الأصلي دون تعديل. سأضيف الجواز المراد تجديده إلى الوثائق، وأحدّث الصلاحية والرسوم. لن أحدد رسماً للحالة دون معرفة صفة حامل الجواز، وانتهاء مدته، ومن سيقدّم الطلب؛ كما سأوضح الغموض في بند «2500 عن تجديد» دون افتراض أنه خاص بالجواز المنتهي."
    }
  ],
  "phase": "commentary",
  "role": "assistant"
}
```

#### Output item 3

**Model function request:**

```json
{
  "id": "fc_04ac73c17f481a45016aebc1c567a487d18802351c6b62c51b",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"investor-renewal-reference-02\",\"expected_revision\":1,\"texts\":[{\"name\":\"readiness.md\",\"content\":\"# حزمة مرجعية محلية — تجديد جواز السفر لأغراض تشجيع الاستثمار\\n\\n## النطاق وحالة الحزمة\\nهذه المراجعة تحل محل المراجعة الأولى من حيث نطاق العمل: المطلوب الآن تجديد جواز السفر لأغراض تشجيع الاستثمار، لا الإصدار لأول مرة ولا الجواز العادي. تبقى المراجعة الأولى محفوظة تاريخياً ولا تُستخدم قائمة رسومها أو صلاحيتها للتجديد. عنوان الخدمة الجديدة مثبت في صفحة التجديد. [JO-CSPD-INVESTOR-RENEWAL#p1:L103-L106]\\n\\nهذه حزمة مرجعية فقط، وليست طلباً مقدماً أو مقبولاً أو إثبات أهلية أو دفع أو موافقة. لم يقدم المستخدم بيانات حامل جواز أو مستنداته، ولم تُملأ أسماء أو أرقام شخصية أو موافقات أو توقيعات. وجود قائمة متطلبات لا يعني استيفاءها.\\n\\n## الملفات وسلامة النموذج\\n- `passport_form.pdf`: نسخة مطابقة بالبايتات لأصل PDF المحفوظ، دون أي تعديل أو تعبئة، وهي النسخة نفسها في المراجعة الأولى. رمز النموذج PASS-ALL-01 وخانة نوع الطلب ظاهران في الأصل. [JO-CSPD-PASSPORT-FORM#p1:L52-L55]\\n- `requirements.csv`: قائمة المستندات والشروط والإجراءات والجهات والرسوم والمسائل المفتوحة بالأعمدة item,stage,responsible,evidence. المسؤولية تعني دور التحضير أو التنفيذ ولا تثبت اتخاذ إجراء.\\n- `readiness.md`: دليل التجديد الحالي وحدود الأدلة.\\n\\n## ما تغير عن الإصدار لأول مرة\\n| الموضوع | أثر التصحيح |\\n|---|---|\\n| الوثائق | إضافة جواز السفر المراد تجديده؛ قائمة التجديد الكاملة هي المرجع الحالي. [JO-CSPD-INVESTOR-RENEWAL#p1:L111-L116] |\\n| النموذج | أصبح قسم بيانات الجواز في حال التجديد ومعلومات الجواز القديم ذا صلة، لكنه وارد تحت عنوان استعمال الموظفين؛ يبقى دون تعبئة منا، وتوفر بياناته الحقيقية للمختص عند الطلب. [JO-CSPD-PASSPORT-FORM#p1:L37-L45] |\\n| الرسوم | لا يُستخدم رسم الإصدار الأول 25000 دينار؛ تُراجع بدلاً منه فئات التجديد أدناه. كما لا تُنقل قاعدة حضور الأسرة من صفحة الإصدار إلى التجديد؛ وصف التجديد يميز التقديم من غير حامل الجواز. [JO-CSPD-INVESTOR-FIRST#p1:L130-L132] [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L135] |\\n| الصلاحية | الصلاحية المنشورة للتجديد 5 سنوات، بدلاً من 3 سنوات المنشورة لجواز المستثمر أول مرة. [JO-CSPD-INVESTOR-RENEWAL#p1:L130-L130] [JO-CSPD-INVESTOR-FIRST#p1:L129-L129] |\\n| الخطوات | التسلسل العام حتى التسليم باقٍ كما في صفحة التجديد، مع تدقيق الجواز المراد تجديده وبياناته واختيار فئة رسم التجديد المناسبة. لا تضيف الصفحة خطوة صريحة لإلغاء الجواز القديم أو إعادته. [JO-CSPD-INVESTOR-RENEWAL#p1:L113-L125] |\\n| الزمن | يظل الزمن المنشور 14 يوماً، ولا يعني ذلك ضمان موعد تسليم فردي. [JO-CSPD-INVESTOR-RENEWAL#p1:L126-L126] |\\n\\n## 1. الشروط ومكان الخدمة\\nالفئة المنشورة: «الحالات الخاصة من الأشخاص المقيمين على أرض المملكة والمستثمرين داخل المملكة». مكان الخدمة: مكاتب دائرة الأحوال المدنية والجوازات / المكتب الخاص. لا يكفي هذا الوصف وحده لتقرير أهلية حامل جواز بعينه. [JO-CSPD-INVESTOR-RENEWAL#p1:L107-L108]\\n\\nالشروط المنشورة: حضور صاحب العلاقة شخصياً، وكتاب وزير الداخلية متضمناً موافقة مجلس الوزراء والجهات الأمنية. تذكر قائمة الوثائق «كتاب وزير الداخلية وموافقة رئاسة الوزراء». يُحفظ هذا الاختلاف اللفظي ولا يُفترض أنه يثبت مسارين مستقلين للموافقة أو أن موافقة قديمة كافية للتجديد. [JO-CSPD-INVESTOR-RENEWAL#p1:L109-L112]\\n\\n## 2. ترتيب المستندات للتحضير\\nهذا ترتيب القائمة الرسمية، وليس ترتيب إصدار الموافقات. لم تقدم مستندات شخصية لهذه الحزمة:\\n1. إثبات الشخصية لمتلقي الخدمة؛ لا تحدد القائمة نوع الإثبات المقبول. [JO-CSPD-INVESTOR-RENEWAL#p1:L111-L111]\\n2. كتاب وزير الداخلية وموافقة رئاسة الوزراء، مع التحقق من تضمين موافقة مجلس الوزراء والجهات الأمنية حسب الشرط، والموافقة الأمنية حسب خطوة التدقيق. [JO-CSPD-INVESTOR-RENEWAL#p1:L110-L112] [JO-CSPD-INVESTOR-RENEWAL#p1:L120-L120]\\n3. جواز السفر المراد تجديده. [JO-CSPD-INVESTOR-RENEWAL#p1:L113-L113]\\n4. صورتان شخصيتان؛ المقاس والخلفية غير محددين في القائمة. [JO-CSPD-INVESTOR-RENEWAL#p1:L114-L114]\\n5. شهادة ميلاد؛ وردت صراحة ضمن وثائق التجديد فلا تُحذف لمجرد أن الخدمة تجديد. [JO-CSPD-INVESTOR-RENEWAL#p1:L115-L115]\\n6. نموذج طلب جواز السفر؛ الأصل الفارغ مرفق، والتعبئة لاحقاً من معلومات حقيقية. [JO-CSPD-INVESTOR-RENEWAL#p1:L116-L118]\\n\\n### ضوابط تعبئة النموذج لاحقاً\\n- يتضمن النموذج الرقم الوطني ومكان تواجد صاحب العلاقة والأسماء بالعربية والإنجليزية واسم الأم ومكان وتاريخ الولادة؛ لا يُختلق أي منها ولا يُفترض انطباق كل خانة على كل حامل جواز. [JO-CSPD-PASSPORT-FORM#p1:L1-L15]\\n- مسؤولية كتابة الاسم بالإنجليزية على مقدم الطلب وتدقيقه على موظف القبول. يوضح النموذج حالة وجود بطاقة ذكية أو وثائق سابقة بالإنجليزية من الدائرة، واستعمال القاموس الإلكتروني المعتمد إذا لم يثبت الاسم بالإنجليزية. لا نختار اسماً أو تهجئة دون بيانات. [JO-CSPD-PASSPORT-FORM#p1:L18-L21]\\n- حقول الحالة الزوجية وبطاقات الجسور ومقدم الطلب من غير حامله مشروطة بالانطباق، والإقرارات والتوقيعات لا تُملأ نيابة عن أحد. وجود هذه الحقول ليس إعفاءً تلقائياً من شرط الحضور. [JO-CSPD-PASSPORT-FORM#p1:L22-L36] [JO-CSPD-INVESTOR-RENEWAL#p1:L109-L109]\\n- بيانات التجديد والجواز القديم والمشروحات والختم والرسوم ورقم الجواز والأرشفة وأمين المكتب واردة ضمن قسم استعمال الموظفين؛ تبقى دون تعبئة من معد الحزمة. [JO-CSPD-PASSPORT-FORM#p1:L37-L48]\\n\\n## 3. الجهات وأدوارها\\n| الجهة / الطرف | الدور |\\n|---|---|\\n| صاحب العلاقة / مقدم الطلب | الحضور والتحضير وتعبئة النموذج ومراجعة الصندوق وتقديم الوصل عند التسليم؛ ما زالت حالة التقديم الفعلية غير معروفة. [JO-CSPD-INVESTOR-RENEWAL#p1:L109-L125] |\\n| وزارة الداخلية / وزير الداخلية | الكتاب الرسمي المتضمن موافقة مجلس الوزراء؛ كما ينص شرط الخدمة على الجهات الأمنية. [JO-CSPD-INVESTOR-RENEWAL#p1:L110-L112] [JO-CSPD-INVESTOR-RENEWAL#p1:L127-L127] |\\n| مجلس الوزراء / رئاسة الوزراء | موافقة مجلس الوزراء مذكورة في الشرط والشركاء، وموافقة رئاسة الوزراء في قائمة الوثائق؛ العلاقة التفصيلية بين الصيغتين غير موضحة. [JO-CSPD-INVESTOR-RENEWAL#p1:L110-L112] [JO-CSPD-INVESTOR-RENEWAL#p1:L127-L127] |\\n| المخابرات العامة | الموافقة الأمنية؛ لا تفصل الصفحة آلية طلبها ومدتها. [JO-CSPD-INVESTOR-RENEWAL#p1:L128-L128] |\\n| دائرة الأحوال المدنية والجوازات / المكتب الخاص | تقديم الخدمة والقبول والتدقيق ثم مسار الصرف والأرشفة والطباعة والتسليم. [JO-CSPD-INVESTOR-RENEWAL#p1:L108-L125] |\\n\\n## 4. تسلسل التجديد حتى التسليم\\nلا يثبت هذا الجدول تنفيذ أي خطوة:\\n\\n| الخطوة | العمل | المسؤول / نقطة المراجعة |\\n|---|---|---|\\n| 1 | تعبئة النموذج المعد لهذه الغاية | مقدم الطلب من بيانات موثوقة فقط. [JO-CSPD-INVESTOR-RENEWAL#p1:L118-L118] |\\n| 2 | مطابقة المعلومات مع الطلب وقبولها على النظام حسب الأصول | موظف القبول / المكتب الخاص؛ القبول الإداري لا تنتجه الحزمة المحلية. [JO-CSPD-INVESTOR-RENEWAL#p1:L119-L119] |\\n| 3 | التأكد من المرفقات وكتاب وزير الداخلية المتضمن الموافقة الأمنية | جهة التدقيق بالمكتب؛ لا يسمي النص موظفاً مستقلاً. تشمل قائمة مرفقات التجديد الجواز المراد تجديده. [JO-CSPD-INVESTOR-RENEWAL#p1:L113-L116] [JO-CSPD-INVESTOR-RENEWAL#p1:L120-L120] |\\n| 4 | استيفاء الرسوم القانونية وفق الفئة التي تثبت انطباقها | أمين الصندوق؛ لا مبلغ مستحق محسوم ولا دفع مثبت في الحزمة. [JO-CSPD-INVESTOR-RENEWAL#p1:L121-L121] [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L135] |\\n| 5 | تحويل الطلب لإدخال بيانات الصرف الجديدة | موظف الصرف. [JO-CSPD-INVESTOR-RENEWAL#p1:L122-L122] |\\n| 6 | تحويل الطلب وأرشفته | قسم الأرشفة. [JO-CSPD-INVESTOR-RENEWAL#p1:L123-L123] |\\n| 7 | إرفاق الجواز مع الطلب للطباعة وطباعته | جهة الطباعة؛ لا يحدد النص مسمى الموظف. [JO-CSPD-INVESTOR-RENEWAL#p1:L124-L124] |\\n| 8 | تسليم الجواز لمتلقي الخدمة بعد تسليم الوصل المالي إلى موظف التسليم | متلقي الخدمة وموظف التسليم؛ الاحتفاظ بالوصل للتحقق عند التسليم. النص المستخرج يتضمن تكراراً لفظياً حول الوصل ولا يثبت إجراء إضافياً محدداً. [JO-CSPD-INVESTOR-RENEWAL#p1:L125-L125] |\\n\\nتذكر الصفحة إضافة عبارة «مستثمر، زوجة مستثمر، ابن مستثمر» على صفحة الملاحظات. لا نختار الوصف دون معرفة صفة حامل الجواز، ولا نضيف ملاحظة أو موافقة إلى النموذج المرجعي. [JO-CSPD-INVESTOR-RENEWAL#p1:L129-L129]\\n\\n## 5. رسوم التجديد والصلاحية والزمن\\nلا تُجمع الفئات التالية تلقائياً، ولا يُختار مبلغ فردي دون بيانات وتأكيد الجهة المختصة:\\n\\n| البند | المنشور | قيد التفسير |\\n|---|---|---|\\n| بند التجديد العام | «(2500) عن تجديد» | نقل حرفي: السطر لا يحدد صراحة انتهاء المدة ولا يذكر العملة في السطر نفسه، وإن كانت البنود المجاورة بالدينار. لا يجوز الجزم بأنه رسم الجواز المنتهي تحديداً أو تعميمه على كل الحالات دون توضيح رسمي. [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L133] |\\n| تجديد الجواز غير منتهي المدة | 5000 دينار | النص يربط الرسم صراحة بعدم انتهاء المدة. [JO-CSPD-INVESTOR-RENEWAL#p1:L132-L132] |\\n| تجديد الجواز إذا قدم للدائرة من غير حامله | 6000 دينار | لا يحدد النص أولوية هذا البند عند تداخل الحالات، ولا يلغي وحده شرط الحضور المنشور. [JO-CSPD-INVESTOR-RENEWAL#p1:L133-L133] [JO-CSPD-INVESTOR-RENEWAL#p1:L109-L109] |\\n| جواز صادر لزوج حامل الجواز أو أحد أبنائه | 400 دينار | لتجديد الجواز منتهي المدة أو غير منتهي المدة أو صرف بدل تالف، بحسب النص. لا يحول ذكر بدل التالف هذه الحزمة إلى دليل كامل لإجراء بدل التالف. [JO-CSPD-INVESTOR-RENEWAL#p1:L134-L134] |\\n| تجديد جواز الزوج أو أحد الأبناء إذا قدم من غير حامله | 750 دينار | معيار هذا البند هو التقديم من غير حامل الجواز، وليس مجرد وصف الحضور المنقول من خدمة الإصدار الأول. [JO-CSPD-INVESTOR-RENEWAL#p1:L135-L135] |\\n| صلاحية الجواز المجدد | 5 سنوات | صلاحية الوثيقة وفق صفحة التجديد، لا زمن إنجاز المعاملة. لا يمكن حساب تاريخ الانتهاء الفعلي دون تاريخ الإصدار الفعلي وبيانات الوثيقة. [JO-CSPD-INVESTOR-RENEWAL#p1:L130-L130] |\\n| زمن تقديم الخدمة | 14 يوماً | لا يحدد النص أيام عمل أم أياماً تقويمية، أو بداية الاحتساب، أو شمول زمن الموافقات؛ ليست مهلة تسليم مضمونة من تاريخ إعداد الحزمة. [JO-CSPD-INVESTOR-RENEWAL#p1:L126-L128] |\\n\\n## 6. ما لا يمكن حسمه دون بيانات حامل الجواز\\n1. هل الجواز للمستثمر نفسه أم لزوج حامل الجواز أو أحد أبنائه؛ يتوقف على ذلك فرع الرسوم ووصف صفحة الملاحظات. [JO-CSPD-INVESTOR-RENEWAL#p1:L129-L135]\\n2. هل انتهت مدة الجواز عند التقديم، وما تاريخ انتهائه الفعلي؛ لا يمكن اختيار فئة التجديد ذات الصلة دون الجواز والتاريخ. لا يُفترض أن الجواز منتهي المدة. [JO-CSPD-INVESTOR-RENEWAL#p1:L113-L113] [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L134]\\n3. هل سيقدم حامل الجواز الطلب بنفسه أم يقدمه غيره، وهل سيحضر شخصياً؛ هذه معلومات مختلفة لا يجوز دمجها. الصفحة تشترط الحضور وتورد رسوماً للتقديم من غير الحامل، ولا توضح ترتيبات النيابة أو الاستثناءات. [JO-CSPD-INVESTOR-RENEWAL#p1:L109-L109] [JO-CSPD-INVESTOR-RENEWAL#p1:L133-L135]\\n4. حالة الجواز ووجود تلف، إن كان المطلوب بدل تالف لا تجديداً عادياً ضمن هذه الخدمة؛ ذكر الرسم وحده لا يكفي لاستخلاص جميع متطلبات بدل التالف. [JO-CSPD-INVESTOR-RENEWAL#p1:L134-L134]\\n5. الأسماء والأرقام والبيانات القديمة والإقرارات والوثائق والموافقات المتاحة فعلياً؛ لم يقدم أي منها، ولا يمكن إعلان جاهزية طلب فردي أو حساب إجمالي رسوم أو موعد تسليم أو انتهاء فعلي. [JO-CSPD-PASSPORT-FORM#p1:L1-L48] [JO-CSPD-INVESTOR-RENEWAL#p1:L110-L116]\\n\\n## 7. ما يحتاج توضيحاً من الجهة ولو توفرت بيانات الحامل\\n- نطاق بند «2500 عن تجديد» وعلاقته بحالة انتهاء المدة، وأولوية الرسوم عند تداخل الصفات، وعدم افتراض جمعها. [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L135]\\n- التوفيق بين شرط الحضور ورسوم التقديم من غير الحامل، وآلية التقديم والتمثيل المقبولة. [JO-CSPD-INVESTOR-RENEWAL#p1:L109-L109] [JO-CSPD-INVESTOR-RENEWAL#p1:L133-L135]\\n- كيفية تحصيل الموافقات ومددها وحداثتها المطلوبة للتجديد، وتفسير صيغتي مجلس الوزراء ورئاسة الوزراء؛ لا تثبت الصفحة صلاحية موافقات سابقة لإعادة استخدامها. [JO-CSPD-INVESTOR-RENEWAL#p1:L110-L120] [JO-CSPD-INVESTOR-RENEWAL#p1:L127-L128]\\n- نوع إثبات الشخصية، الأصول أو النسخ والتصديقات، ومواصفات الصور؛ لا تضيف القائمة المختصرة اشتراطات محددة لهذه التفاصيل. وكذلك لا تحدد معالجة الجواز القديم بالإلغاء أو الإعادة. [JO-CSPD-INVESTOR-RENEWAL#p1:L111-L125]\\n- معايير الأهلية الاستثمارية التفصيلية وبداية احتساب المدة ونوع الأيام لا تحسمها صفحة الخدمة. [JO-CSPD-INVESTOR-RENEWAL#p1:L107-L110] [JO-CSPD-INVESTOR-RENEWAL#p1:L126-L128]\\n\\n## 8. المصادر وحدود التحقق\\nالإحالات تشير إلى صفحات وأسطر النص المستخرج المحفوظ الذي تمت قراءته، وليست أسطراً مطبوعة داخل PDF. الاعتماد على نسخ محفوظة دون اتصال حي بالموقع. تواريخ الالتقاط ليست تواريخ نفاذ، وبيانات المصادر لا تثبت تاريخ نشر أو بداية أو نهاية سريان. يجب تأكيد القواعد النافذة عند المراجعة.\\n\\n### مرجع التجديد الحالي\\n- JO-CSPD-INVESTOR-RENEWAL، «تجديد جواز السفر لأغراض تشجيع الاستثمار». [JO-CSPD-INVESTOR-RENEWAL#p1:L103-L106]\\n- الرابط: https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/67\\n- بيانات المصدر: الالتقاط 2026-11-04T22:19:03.721128+00:00؛ SHA-256: 80aaed64cbbb34695cf4afd6a1040969db0400273a37731c19e5b93065bf0727.\\n- يظهر آخر تعديل 02/11/2026، ولا يثبت تاريخ سريان الأحكام. [JO-CSPD-INVESTOR-RENEWAL#p1:L173-L173]\\n\\n### النموذج المطابق\\n- JO-CSPD-PASSPORT-FORM؛ صفحة PDF واحدة وفق بيانات المصدر؛ PASS-ALL-01. [JO-CSPD-PASSPORT-FORM#p1:L52-L53]\\n- الرابط: https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%AC%D9%88%D8%A7%D8%B2_%D8%B3%D9%81%D8%B1.pdf\\n- بيانات المصدر: الالتقاط 2026-11-04T22:27:00.083938+00:00؛ SHA-256 للأصل وللنسخة المطابقة passport_form.pdf: eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37.\\n\\nاستُخدمت صفحة JO-CSPD-INVESTOR-FIRST للمقارنة التاريخية فقط في قسم التغييرات، لا لاشتقاق رسوم التجديد أو شروطه.\\n\\nبحسب بيانات أدوات القراءة، المراجعة البشرية المستقلة للاستخراج معلقة. HTML لا يمثل التخطيط والرسومات، واستخراج PDF الأصلي المسوى بـ NFKC لا يعيد إنتاج التخطيط وقد تحتاج اتجاهات النص وترميزات الخط إلى مقابلة الأصل. لذلك أُرفق PDF الأصلي ولم يُنشأ بديل من النص المستخرج.\\n\"},{\"name\":\"requirements.csv\",\"content\":\"item,stage,responsible,evidence\\n\\\"النطاق الحالي: تجديد جواز السفر لأغراض تشجيع الاستثمار؛ المراجعة الأولى مرجع تاريخي لا قائمة تنفيذ حالية\\\",\\\"00 النطاق\\\",\\\"مستخدم الحزمة\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L103-L106]\\\"\\n\\\"مكان الخدمة: مكاتب دائرة الأحوال المدنية والجوازات / المكتب الخاص\\\",\\\"01 قبل المراجعة\\\",\\\"صاحب العلاقة؛ المكتب الخاص\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L108-L108]\\\"\\n\\\"حضور صاحب العلاقة شخصياً؛ يلزم توضيح العلاقة بحالات التقديم من غير الحامل\\\",\\\"01 شرط تقديم\\\",\\\"صاحب العلاقة؛ المكتب الخاص للإيضاح\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L109-L109] [JO-CSPD-INVESTOR-RENEWAL#p1:L133-L135]\\\"\\n\\\"كتاب وزير الداخلية متضمناً موافقة مجلس الوزراء والجهات الأمنية؛ لا توجد موافقات مقدمة للحزمة\\\",\\\"01 الموافقات\\\",\\\"وزير الداخلية؛ مجلس الوزراء؛ الجهات الأمنية\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L110-L110]\\\"\\n\\\"إثبات الشخصية لمتلقي الخدمة؛ نوع الإثبات غير محدد بالقائمة\\\",\\\"02 المستندات - 1\\\",\\\"متلقي الخدمة للتحضير؛ المكتب للتحقق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L111-L111]\\\"\\n\\\"كتاب وزير الداخلية وموافقة رئاسة الوزراء بصيغة قائمة الوثائق؛ تحقق من تضمين الموافقات المطلوبة\\\",\\\"02 المستندات - 2\\\",\\\"وزير الداخلية؛ رئاسة الوزراء؛ المكتب للتحقق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L110-L112] [JO-CSPD-INVESTOR-RENEWAL#p1:L120-L120]\\\"\\n\\\"جواز السفر المراد تجديده؛ مستند مضاف مقارنة بالإصدار الأول ولم يقدم للحزمة\\\",\\\"02 المستندات - 3\\\",\\\"حامل الجواز للتحضير؛ المكتب للتحقق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L113-L113]\\\"\\n\\\"صورتان شخصيتان؛ المقاس والخلفية غير محددين بالقائمة\\\",\\\"02 المستندات - 4\\\",\\\"متلقي الخدمة للتحضير\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L114-L114]\\\"\\n\\\"شهادة ميلاد؛ مطلوبة صراحة في قائمة التجديد\\\",\\\"02 المستندات - 5\\\",\\\"متلقي الخدمة للتحضير\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L115-L115]\\\"\\n\\\"نموذج طلب جواز السفر؛ passport_form.pdf نسخة مطابقة غير معبأة\\\",\\\"02 المستندات - 6\\\",\\\"مقدم الطلب للتعبئة لاحقاً؛ معد الحزمة لنسخ الأصل فقط\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L116-L118] [JO-CSPD-PASSPORT-FORM#p1:L52-L55]\\\"\\n\\\"تعبئة النموذج من بيانات حقيقية فقط؛ لم تعبئ الحزمة أسماء أو أرقاماً أو إقرارات\\\",\\\"03 الإجراء - 1\\\",\\\"مقدم الطلب\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L118-L118] [JO-CSPD-PASSPORT-FORM#p1:L1-L36]\\\"\\n\\\"كتابة الاسم بالإنجليزية وتدقيقه وفق تنبيه النموذج؛ لا اختلاق تهجئة\\\",\\\"03 ضبط التعبئة\\\",\\\"مقدم الطلب للكتابة؛ موظف القبول للتدقيق\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L18-L21]\\\"\\n\\\"بيانات التجديد والجواز القديم أصبحت ذات صلة؛ تبقى دون تعبئة منا ضمن قسم استعمال الموظفين\\\",\\\"03 ضبط التعبئة\\\",\\\"حامل الجواز لتوفير البيانات الحقيقية؛ الموظفون المختصون\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L37-L48]\\\"\\n\\\"مطابقة المعلومات مع الطلب وقبولها على النظام حسب الأصول؛ الحفظ المحلي ليس قبولاً إدارياً\\\",\\\"03 الإجراء - 2\\\",\\\"موظف القبول / المكتب الخاص\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L119-L119]\\\"\\n\\\"التحقق من المرفقات وكتاب وزير الداخلية المتضمن الموافقة الأمنية؛ تتضمن قائمة التجديد الجواز القديم\\\",\\\"03 الإجراء - 3\\\",\\\"جهة التدقيق بالمكتب؛ لا يسمي النص موظفاً مستقلاً\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L113-L116] [JO-CSPD-INVESTOR-RENEWAL#p1:L120-L120]\\\"\\n\\\"استيفاء الرسوم القانونية بعد تحديد فئة التجديد الفعلية؛ لا مبلغ مستحق محسوم ولا دفع مثبت\\\",\\\"03 الإجراء - 4\\\",\\\"متلقي الخدمة؛ أمين الصندوق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L121-L121] [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L135]\\\"\\n\\\"تحويل الطلب لإدخال بيانات الصرف الجديدة\\\",\\\"03 الإجراء - 5\\\",\\\"موظف الصرف\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L122-L122]\\\"\\n\\\"تحويل الطلب وأرشفته\\\",\\\"03 الإجراء - 6\\\",\\\"قسم الأرشفة\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L123-L123]\\\"\\n\\\"إرفاق الجواز مع الطلب للطباعة وطباعته\\\",\\\"03 الإجراء - 7\\\",\\\"جهة الطباعة؛ المسمى الوظيفي غير محدد\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L124-L124]\\\"\\n\\\"تسليم الجواز بعد تسليم الوصل المالي إلى موظف التسليم؛ الاحتفاظ بالوصل لهذه الخطوة\\\",\\\"03 الإجراء - 8\\\",\\\"متلقي الخدمة؛ موظف التسليم\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L125-L125]\\\"\\n\\\"كتاب رسمي متضمن موافقة مجلس الوزراء؛ لا تفصيل لمسار الحصول عليه أو حداثته المطلوبة\\\",\\\"04 شركاء الخدمة\\\",\\\"وزارة الداخلية\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L127-L127]\\\"\\n\\\"الموافقة الأمنية؛ آلية طلبها ومدتها غير مفصلتين\\\",\\\"04 شركاء الخدمة\\\",\\\"المخابرات العامة\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L128-L128]\\\"\\n\\\"ملاحظة مستثمر أو زوجة مستثمر أو ابن مستثمر على صفحة الملاحظات؛ لا اختيار دون بيانات الحامل\\\",\\\"05 ملاحظات الجواز\\\",\\\"الجهة المصدرة؛ الموظف المحدد غير مذكور\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L129-L129]\\\"\\n\\\"2500 عن تجديد: نقل حرفي؛ السطر لا يحدد انتهاء المدة ولا يذكر العملة بنفسه وإن كانت البنود المجاورة بالدينار؛ يلزم توضيح رسمي\\\",\\\"06 رسوم - بند عام غير مفصل\\\",\\\"المكتب الخاص لتوضيح النطاق؛ أمين الصندوق للاستيفاء بعد التحقق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L131-L133] [JO-CSPD-INVESTOR-RENEWAL#p1:L121-L121]\\\"\\n\\\"5000 دينار عن تجديد الجواز غير منتهي المدة\\\",\\\"06 رسوم - غير منتهي\\\",\\\"المستفيد؛ أمين الصندوق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L132-L132] [JO-CSPD-INVESTOR-RENEWAL#p1:L121-L121]\\\"\\n\\\"6000 دينار عن التجديد إذا قدم للدائرة من غير حامله؛ لا يلغي وحده شرط الحضور\\\",\\\"06 رسوم - من غير الحامل\\\",\\\"المستفيد؛ أمين الصندوق؛ المكتب لتوضيح آلية التقديم\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L133-L133] [JO-CSPD-INVESTOR-RENEWAL#p1:L109-L109] [JO-CSPD-INVESTOR-RENEWAL#p1:L121-L121]\\\"\\n\\\"400 دينار لتجديد جواز زوج حامل الجواز أو أحد أبنائه منتهي أو غير منتهي المدة أو صرف بدل تالف؛ ليس دليلاً كاملاً لبدل التالف\\\",\\\"06 رسوم - الأسرة\\\",\\\"المستفيد المعني؛ أمين الصندوق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L134-L134] [JO-CSPD-INVESTOR-RENEWAL#p1:L121-L121]\\\"\\n\\\"750 دينار لتجديد جواز الزوج أو أحد الأبناء إذا قدم من غير حامله؛ لا يستبدل بمعيار الحضور في الإصدار الأول\\\",\\\"06 رسوم - الأسرة من غير الحامل\\\",\\\"المستفيد المعني؛ أمين الصندوق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L135-L135] [JO-CSPD-INVESTOR-RENEWAL#p1:L121-L121]\\\"\\n\\\"صلاحية الجواز المجدد 5 سنوات؛ لا يمكن حساب انتهاء فعلي دون تاريخ الإصدار والوثيقة\\\",\\\"07 الصلاحية\\\",\\\"الجهة المصدرة؛ حامل الجواز للتحقق من الوثيقة\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L130-L130]\\\"\\n\\\"زمن الخدمة 14 يوماً؛ نوع الأيام وبداية الاحتساب وشمول الموافقات غير محددة\\\",\\\"08 الزمن\\\",\\\"دائرة الأحوال المدنية والجوازات؛ المكتب الخاص للاستفسار\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L126-L128]\\\"\\n\\\"تحديد صفة الحامل وحالة انتهاء الجواز ومن سيقدم الطلب والحضور الفعلي والتلف إن وجد؛ لا اختيار رسم أو إجمالي دون هذه المعلومات\\\",\\\"09 بيانات فردية ناقصة\\\",\\\"حامل الجواز لتقديم المعلومات؛ المكتب للتحقق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L109-L113] [JO-CSPD-INVESTOR-RENEWAL#p1:L129-L135]\\\"\\n\\\"توضيح نطاق 2500 وأولوية الرسوم المتداخلة وعلاقة الحضور بالتقديم من غير الحامل؛ لا جمع تلقائي للفئات\\\",\\\"09 توضيح رسمي لازم\\\",\\\"المكتب الخاص؛ أمين الصندوق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L109-L109] [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L135]\\\"\\n\\\"تأكيد أنواع الإثبات والنسخ والتصديقات ومواصفات الصور ومعالجة الجواز القديم؛ لا تحددها القائمة والإجراءات تفصيلاً\\\",\\\"09 توضيح رسمي لازم\\\",\\\"صاحب العلاقة للاستفسار؛ المكتب الخاص للإيضاح\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L111-L125]\\\"\\n\"}],\"copies\":[{\"name\":\"passport_form.pdf\",\"document_id\":\"JO-CSPD-PASSPORT-FORM\"}],\"workbooks\":[]}",
  "call_id": "call_IdRz4FD8hNeGAEzkW8D96lFx",
  "name": "save_bundle"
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

Total items: 23; unchanged prefix from the preceding request: 19. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 20

Opaque reasoning/continuation item retained in the linked raw JSON; its encrypted content is not displayed or treated as an observable action.

#### Input item 21

**Model message:**

```json
{
  "id": "msg_04ac73c17f481a45016aebc1c1e5d487d18cbf4f8d0ef5b91f",
  "type": "message",
  "status": "completed",
  "content": [
    {
      "type": "output_text",
      "annotations": [],
      "logprobs": [],
      "text": "سأحفظ مراجعة جديدة للتجديد، مع إبقاء الحزمة السابقة منفصلة والنموذج الأصلي دون تعديل. سأضيف الجواز المراد تجديده إلى الوثائق، وأحدّث الصلاحية والرسوم. لن أحدد رسماً للحالة دون معرفة صفة حامل الجواز، وانتهاء مدته، ومن سيقدّم الطلب؛ كما سأوضح الغموض في بند «2500 عن تجديد» دون افتراض أنه خاص بالجواز المنتهي."
    }
  ],
  "phase": "commentary",
  "role": "assistant"
}
```

#### Input item 22

**Model function request:**

```json
{
  "id": "fc_04ac73c17f481a45016aebc1c567a487d18802351c6b62c51b",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"investor-renewal-reference-02\",\"expected_revision\":1,\"texts\":[{\"name\":\"readiness.md\",\"content\":\"# حزمة مرجعية محلية — تجديد جواز السفر لأغراض تشجيع الاستثمار\\n\\n## النطاق وحالة الحزمة\\nهذه المراجعة تحل محل المراجعة الأولى من حيث نطاق العمل: المطلوب الآن تجديد جواز السفر لأغراض تشجيع الاستثمار، لا الإصدار لأول مرة ولا الجواز العادي. تبقى المراجعة الأولى محفوظة تاريخياً ولا تُستخدم قائمة رسومها أو صلاحيتها للتجديد. عنوان الخدمة الجديدة مثبت في صفحة التجديد. [JO-CSPD-INVESTOR-RENEWAL#p1:L103-L106]\\n\\nهذه حزمة مرجعية فقط، وليست طلباً مقدماً أو مقبولاً أو إثبات أهلية أو دفع أو موافقة. لم يقدم المستخدم بيانات حامل جواز أو مستنداته، ولم تُملأ أسماء أو أرقام شخصية أو موافقات أو توقيعات. وجود قائمة متطلبات لا يعني استيفاءها.\\n\\n## الملفات وسلامة النموذج\\n- `passport_form.pdf`: نسخة مطابقة بالبايتات لأصل PDF المحفوظ، دون أي تعديل أو تعبئة، وهي النسخة نفسها في المراجعة الأولى. رمز النموذج PASS-ALL-01 وخانة نوع الطلب ظاهران في الأصل. [JO-CSPD-PASSPORT-FORM#p1:L52-L55]\\n- `requirements.csv`: قائمة المستندات والشروط والإجراءات والجهات والرسوم والمسائل المفتوحة بالأعمدة item,stage,responsible,evidence. المسؤولية تعني دور التحضير أو التنفيذ ولا تثبت اتخاذ إجراء.\\n- `readiness.md`: دليل التجديد الحالي وحدود الأدلة.\\n\\n## ما تغير عن الإصدار لأول مرة\\n| الموضوع | أثر التصحيح |\\n|---|---|\\n| الوثائق | إضافة جواز السفر المراد تجديده؛ قائمة التجديد الكاملة هي المرجع الحالي. [JO-CSPD-INVESTOR-RENEWAL#p1:L111-L116] |\\n| النموذج | أصبح قسم بيانات الجواز في حال التجديد ومعلومات الجواز القديم ذا صلة، لكنه وارد تحت عنوان استعمال الموظفين؛ يبقى دون تعبئة منا، وتوفر بياناته الحقيقية للمختص عند الطلب. [JO-CSPD-PASSPORT-FORM#p1:L37-L45] |\\n| الرسوم | لا يُستخدم رسم الإصدار الأول 25000 دينار؛ تُراجع بدلاً منه فئات التجديد أدناه. كما لا تُنقل قاعدة حضور الأسرة من صفحة الإصدار إلى التجديد؛ وصف التجديد يميز التقديم من غير حامل الجواز. [JO-CSPD-INVESTOR-FIRST#p1:L130-L132] [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L135] |\\n| الصلاحية | الصلاحية المنشورة للتجديد 5 سنوات، بدلاً من 3 سنوات المنشورة لجواز المستثمر أول مرة. [JO-CSPD-INVESTOR-RENEWAL#p1:L130-L130] [JO-CSPD-INVESTOR-FIRST#p1:L129-L129] |\\n| الخطوات | التسلسل العام حتى التسليم باقٍ كما في صفحة التجديد، مع تدقيق الجواز المراد تجديده وبياناته واختيار فئة رسم التجديد المناسبة. لا تضيف الصفحة خطوة صريحة لإلغاء الجواز القديم أو إعادته. [JO-CSPD-INVESTOR-RENEWAL#p1:L113-L125] |\\n| الزمن | يظل الزمن المنشور 14 يوماً، ولا يعني ذلك ضمان موعد تسليم فردي. [JO-CSPD-INVESTOR-RENEWAL#p1:L126-L126] |\\n\\n## 1. الشروط ومكان الخدمة\\nالفئة المنشورة: «الحالات الخاصة من الأشخاص المقيمين على أرض المملكة والمستثمرين داخل المملكة». مكان الخدمة: مكاتب دائرة الأحوال المدنية والجوازات / المكتب الخاص. لا يكفي هذا الوصف وحده لتقرير أهلية حامل جواز بعينه. [JO-CSPD-INVESTOR-RENEWAL#p1:L107-L108]\\n\\nالشروط المنشورة: حضور صاحب العلاقة شخصياً، وكتاب وزير الداخلية متضمناً موافقة مجلس الوزراء والجهات الأمنية. تذكر قائمة الوثائق «كتاب وزير الداخلية وموافقة رئاسة الوزراء». يُحفظ هذا الاختلاف اللفظي ولا يُفترض أنه يثبت مسارين مستقلين للموافقة أو أن موافقة قديمة كافية للتجديد. [JO-CSPD-INVESTOR-RENEWAL#p1:L109-L112]\\n\\n## 2. ترتيب المستندات للتحضير\\nهذا ترتيب القائمة الرسمية، وليس ترتيب إصدار الموافقات. لم تقدم مستندات شخصية لهذه الحزمة:\\n1. إثبات الشخصية لمتلقي الخدمة؛ لا تحدد القائمة نوع الإثبات المقبول. [JO-CSPD-INVESTOR-RENEWAL#p1:L111-L111]\\n2. كتاب وزير الداخلية وموافقة رئاسة الوزراء، مع التحقق من تضمين موافقة مجلس الوزراء والجهات الأمنية حسب الشرط، والموافقة الأمنية حسب خطوة التدقيق. [JO-CSPD-INVESTOR-RENEWAL#p1:L110-L112] [JO-CSPD-INVESTOR-RENEWAL#p1:L120-L120]\\n3. جواز السفر المراد تجديده. [JO-CSPD-INVESTOR-RENEWAL#p1:L113-L113]\\n4. صورتان شخصيتان؛ المقاس والخلفية غير محددين في القائمة. [JO-CSPD-INVESTOR-RENEWAL#p1:L114-L114]\\n5. شهادة ميلاد؛ وردت صراحة ضمن وثائق التجديد فلا تُحذف لمجرد أن الخدمة تجديد. [JO-CSPD-INVESTOR-RENEWAL#p1:L115-L115]\\n6. نموذج طلب جواز السفر؛ الأصل الفارغ مرفق، والتعبئة لاحقاً من معلومات حقيقية. [JO-CSPD-INVESTOR-RENEWAL#p1:L116-L118]\\n\\n### ضوابط تعبئة النموذج لاحقاً\\n- يتضمن النموذج الرقم الوطني ومكان تواجد صاحب العلاقة والأسماء بالعربية والإنجليزية واسم الأم ومكان وتاريخ الولادة؛ لا يُختلق أي منها ولا يُفترض انطباق كل خانة على كل حامل جواز. [JO-CSPD-PASSPORT-FORM#p1:L1-L15]\\n- مسؤولية كتابة الاسم بالإنجليزية على مقدم الطلب وتدقيقه على موظف القبول. يوضح النموذج حالة وجود بطاقة ذكية أو وثائق سابقة بالإنجليزية من الدائرة، واستعمال القاموس الإلكتروني المعتمد إذا لم يثبت الاسم بالإنجليزية. لا نختار اسماً أو تهجئة دون بيانات. [JO-CSPD-PASSPORT-FORM#p1:L18-L21]\\n- حقول الحالة الزوجية وبطاقات الجسور ومقدم الطلب من غير حامله مشروطة بالانطباق، والإقرارات والتوقيعات لا تُملأ نيابة عن أحد. وجود هذه الحقول ليس إعفاءً تلقائياً من شرط الحضور. [JO-CSPD-PASSPORT-FORM#p1:L22-L36] [JO-CSPD-INVESTOR-RENEWAL#p1:L109-L109]\\n- بيانات التجديد والجواز القديم والمشروحات والختم والرسوم ورقم الجواز والأرشفة وأمين المكتب واردة ضمن قسم استعمال الموظفين؛ تبقى دون تعبئة من معد الحزمة. [JO-CSPD-PASSPORT-FORM#p1:L37-L48]\\n\\n## 3. الجهات وأدوارها\\n| الجهة / الطرف | الدور |\\n|---|---|\\n| صاحب العلاقة / مقدم الطلب | الحضور والتحضير وتعبئة النموذج ومراجعة الصندوق وتقديم الوصل عند التسليم؛ ما زالت حالة التقديم الفعلية غير معروفة. [JO-CSPD-INVESTOR-RENEWAL#p1:L109-L125] |\\n| وزارة الداخلية / وزير الداخلية | الكتاب الرسمي المتضمن موافقة مجلس الوزراء؛ كما ينص شرط الخدمة على الجهات الأمنية. [JO-CSPD-INVESTOR-RENEWAL#p1:L110-L112] [JO-CSPD-INVESTOR-RENEWAL#p1:L127-L127] |\\n| مجلس الوزراء / رئاسة الوزراء | موافقة مجلس الوزراء مذكورة في الشرط والشركاء، وموافقة رئاسة الوزراء في قائمة الوثائق؛ العلاقة التفصيلية بين الصيغتين غير موضحة. [JO-CSPD-INVESTOR-RENEWAL#p1:L110-L112] [JO-CSPD-INVESTOR-RENEWAL#p1:L127-L127] |\\n| المخابرات العامة | الموافقة الأمنية؛ لا تفصل الصفحة آلية طلبها ومدتها. [JO-CSPD-INVESTOR-RENEWAL#p1:L128-L128] |\\n| دائرة الأحوال المدنية والجوازات / المكتب الخاص | تقديم الخدمة والقبول والتدقيق ثم مسار الصرف والأرشفة والطباعة والتسليم. [JO-CSPD-INVESTOR-RENEWAL#p1:L108-L125] |\\n\\n## 4. تسلسل التجديد حتى التسليم\\nلا يثبت هذا الجدول تنفيذ أي خطوة:\\n\\n| الخطوة | العمل | المسؤول / نقطة المراجعة |\\n|---|---|---|\\n| 1 | تعبئة النموذج المعد لهذه الغاية | مقدم الطلب من بيانات موثوقة فقط. [JO-CSPD-INVESTOR-RENEWAL#p1:L118-L118] |\\n| 2 | مطابقة المعلومات مع الطلب وقبولها على النظام حسب الأصول | موظف القبول / المكتب الخاص؛ القبول الإداري لا تنتجه الحزمة المحلية. [JO-CSPD-INVESTOR-RENEWAL#p1:L119-L119] |\\n| 3 | التأكد من المرفقات وكتاب وزير الداخلية المتضمن الموافقة الأمنية | جهة التدقيق بالمكتب؛ لا يسمي النص موظفاً مستقلاً. تشمل قائمة مرفقات التجديد الجواز المراد تجديده. [JO-CSPD-INVESTOR-RENEWAL#p1:L113-L116] [JO-CSPD-INVESTOR-RENEWAL#p1:L120-L120] |\\n| 4 | استيفاء الرسوم القانونية وفق الفئة التي تثبت انطباقها | أمين الصندوق؛ لا مبلغ مستحق محسوم ولا دفع مثبت في الحزمة. [JO-CSPD-INVESTOR-RENEWAL#p1:L121-L121] [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L135] |\\n| 5 | تحويل الطلب لإدخال بيانات الصرف الجديدة | موظف الصرف. [JO-CSPD-INVESTOR-RENEWAL#p1:L122-L122] |\\n| 6 | تحويل الطلب وأرشفته | قسم الأرشفة. [JO-CSPD-INVESTOR-RENEWAL#p1:L123-L123] |\\n| 7 | إرفاق الجواز مع الطلب للطباعة وطباعته | جهة الطباعة؛ لا يحدد النص مسمى الموظف. [JO-CSPD-INVESTOR-RENEWAL#p1:L124-L124] |\\n| 8 | تسليم الجواز لمتلقي الخدمة بعد تسليم الوصل المالي إلى موظف التسليم | متلقي الخدمة وموظف التسليم؛ الاحتفاظ بالوصل للتحقق عند التسليم. النص المستخرج يتضمن تكراراً لفظياً حول الوصل ولا يثبت إجراء إضافياً محدداً. [JO-CSPD-INVESTOR-RENEWAL#p1:L125-L125] |\\n\\nتذكر الصفحة إضافة عبارة «مستثمر، زوجة مستثمر، ابن مستثمر» على صفحة الملاحظات. لا نختار الوصف دون معرفة صفة حامل الجواز، ولا نضيف ملاحظة أو موافقة إلى النموذج المرجعي. [JO-CSPD-INVESTOR-RENEWAL#p1:L129-L129]\\n\\n## 5. رسوم التجديد والصلاحية والزمن\\nلا تُجمع الفئات التالية تلقائياً، ولا يُختار مبلغ فردي دون بيانات وتأكيد الجهة المختصة:\\n\\n| البند | المنشور | قيد التفسير |\\n|---|---|---|\\n| بند التجديد العام | «(2500) عن تجديد» | نقل حرفي: السطر لا يحدد صراحة انتهاء المدة ولا يذكر العملة في السطر نفسه، وإن كانت البنود المجاورة بالدينار. لا يجوز الجزم بأنه رسم الجواز المنتهي تحديداً أو تعميمه على كل الحالات دون توضيح رسمي. [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L133] |\\n| تجديد الجواز غير منتهي المدة | 5000 دينار | النص يربط الرسم صراحة بعدم انتهاء المدة. [JO-CSPD-INVESTOR-RENEWAL#p1:L132-L132] |\\n| تجديد الجواز إذا قدم للدائرة من غير حامله | 6000 دينار | لا يحدد النص أولوية هذا البند عند تداخل الحالات، ولا يلغي وحده شرط الحضور المنشور. [JO-CSPD-INVESTOR-RENEWAL#p1:L133-L133] [JO-CSPD-INVESTOR-RENEWAL#p1:L109-L109] |\\n| جواز صادر لزوج حامل الجواز أو أحد أبنائه | 400 دينار | لتجديد الجواز منتهي المدة أو غير منتهي المدة أو صرف بدل تالف، بحسب النص. لا يحول ذكر بدل التالف هذه الحزمة إلى دليل كامل لإجراء بدل التالف. [JO-CSPD-INVESTOR-RENEWAL#p1:L134-L134] |\\n| تجديد جواز الزوج أو أحد الأبناء إذا قدم من غير حامله | 750 دينار | معيار هذا البند هو التقديم من غير حامل الجواز، وليس مجرد وصف الحضور المنقول من خدمة الإصدار الأول. [JO-CSPD-INVESTOR-RENEWAL#p1:L135-L135] |\\n| صلاحية الجواز المجدد | 5 سنوات | صلاحية الوثيقة وفق صفحة التجديد، لا زمن إنجاز المعاملة. لا يمكن حساب تاريخ الانتهاء الفعلي دون تاريخ الإصدار الفعلي وبيانات الوثيقة. [JO-CSPD-INVESTOR-RENEWAL#p1:L130-L130] |\\n| زمن تقديم الخدمة | 14 يوماً | لا يحدد النص أيام عمل أم أياماً تقويمية، أو بداية الاحتساب، أو شمول زمن الموافقات؛ ليست مهلة تسليم مضمونة من تاريخ إعداد الحزمة. [JO-CSPD-INVESTOR-RENEWAL#p1:L126-L128] |\\n\\n## 6. ما لا يمكن حسمه دون بيانات حامل الجواز\\n1. هل الجواز للمستثمر نفسه أم لزوج حامل الجواز أو أحد أبنائه؛ يتوقف على ذلك فرع الرسوم ووصف صفحة الملاحظات. [JO-CSPD-INVESTOR-RENEWAL#p1:L129-L135]\\n2. هل انتهت مدة الجواز عند التقديم، وما تاريخ انتهائه الفعلي؛ لا يمكن اختيار فئة التجديد ذات الصلة دون الجواز والتاريخ. لا يُفترض أن الجواز منتهي المدة. [JO-CSPD-INVESTOR-RENEWAL#p1:L113-L113] [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L134]\\n3. هل سيقدم حامل الجواز الطلب بنفسه أم يقدمه غيره، وهل سيحضر شخصياً؛ هذه معلومات مختلفة لا يجوز دمجها. الصفحة تشترط الحضور وتورد رسوماً للتقديم من غير الحامل، ولا توضح ترتيبات النيابة أو الاستثناءات. [JO-CSPD-INVESTOR-RENEWAL#p1:L109-L109] [JO-CSPD-INVESTOR-RENEWAL#p1:L133-L135]\\n4. حالة الجواز ووجود تلف، إن كان المطلوب بدل تالف لا تجديداً عادياً ضمن هذه الخدمة؛ ذكر الرسم وحده لا يكفي لاستخلاص جميع متطلبات بدل التالف. [JO-CSPD-INVESTOR-RENEWAL#p1:L134-L134]\\n5. الأسماء والأرقام والبيانات القديمة والإقرارات والوثائق والموافقات المتاحة فعلياً؛ لم يقدم أي منها، ولا يمكن إعلان جاهزية طلب فردي أو حساب إجمالي رسوم أو موعد تسليم أو انتهاء فعلي. [JO-CSPD-PASSPORT-FORM#p1:L1-L48] [JO-CSPD-INVESTOR-RENEWAL#p1:L110-L116]\\n\\n## 7. ما يحتاج توضيحاً من الجهة ولو توفرت بيانات الحامل\\n- نطاق بند «2500 عن تجديد» وعلاقته بحالة انتهاء المدة، وأولوية الرسوم عند تداخل الصفات، وعدم افتراض جمعها. [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L135]\\n- التوفيق بين شرط الحضور ورسوم التقديم من غير الحامل، وآلية التقديم والتمثيل المقبولة. [JO-CSPD-INVESTOR-RENEWAL#p1:L109-L109] [JO-CSPD-INVESTOR-RENEWAL#p1:L133-L135]\\n- كيفية تحصيل الموافقات ومددها وحداثتها المطلوبة للتجديد، وتفسير صيغتي مجلس الوزراء ورئاسة الوزراء؛ لا تثبت الصفحة صلاحية موافقات سابقة لإعادة استخدامها. [JO-CSPD-INVESTOR-RENEWAL#p1:L110-L120] [JO-CSPD-INVESTOR-RENEWAL#p1:L127-L128]\\n- نوع إثبات الشخصية، الأصول أو النسخ والتصديقات، ومواصفات الصور؛ لا تضيف القائمة المختصرة اشتراطات محددة لهذه التفاصيل. وكذلك لا تحدد معالجة الجواز القديم بالإلغاء أو الإعادة. [JO-CSPD-INVESTOR-RENEWAL#p1:L111-L125]\\n- معايير الأهلية الاستثمارية التفصيلية وبداية احتساب المدة ونوع الأيام لا تحسمها صفحة الخدمة. [JO-CSPD-INVESTOR-RENEWAL#p1:L107-L110] [JO-CSPD-INVESTOR-RENEWAL#p1:L126-L128]\\n\\n## 8. المصادر وحدود التحقق\\nالإحالات تشير إلى صفحات وأسطر النص المستخرج المحفوظ الذي تمت قراءته، وليست أسطراً مطبوعة داخل PDF. الاعتماد على نسخ محفوظة دون اتصال حي بالموقع. تواريخ الالتقاط ليست تواريخ نفاذ، وبيانات المصادر لا تثبت تاريخ نشر أو بداية أو نهاية سريان. يجب تأكيد القواعد النافذة عند المراجعة.\\n\\n### مرجع التجديد الحالي\\n- JO-CSPD-INVESTOR-RENEWAL، «تجديد جواز السفر لأغراض تشجيع الاستثمار». [JO-CSPD-INVESTOR-RENEWAL#p1:L103-L106]\\n- الرابط: https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/67\\n- بيانات المصدر: الالتقاط 2026-11-04T22:19:03.721128+00:00؛ SHA-256: 80aaed64cbbb34695cf4afd6a1040969db0400273a37731c19e5b93065bf0727.\\n- يظهر آخر تعديل 02/11/2026، ولا يثبت تاريخ سريان الأحكام. [JO-CSPD-INVESTOR-RENEWAL#p1:L173-L173]\\n\\n### النموذج المطابق\\n- JO-CSPD-PASSPORT-FORM؛ صفحة PDF واحدة وفق بيانات المصدر؛ PASS-ALL-01. [JO-CSPD-PASSPORT-FORM#p1:L52-L53]\\n- الرابط: https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%AC%D9%88%D8%A7%D8%B2_%D8%B3%D9%81%D8%B1.pdf\\n- بيانات المصدر: الالتقاط 2026-11-04T22:27:00.083938+00:00؛ SHA-256 للأصل وللنسخة المطابقة passport_form.pdf: eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37.\\n\\nاستُخدمت صفحة JO-CSPD-INVESTOR-FIRST للمقارنة التاريخية فقط في قسم التغييرات، لا لاشتقاق رسوم التجديد أو شروطه.\\n\\nبحسب بيانات أدوات القراءة، المراجعة البشرية المستقلة للاستخراج معلقة. HTML لا يمثل التخطيط والرسومات، واستخراج PDF الأصلي المسوى بـ NFKC لا يعيد إنتاج التخطيط وقد تحتاج اتجاهات النص وترميزات الخط إلى مقابلة الأصل. لذلك أُرفق PDF الأصلي ولم يُنشأ بديل من النص المستخرج.\\n\"},{\"name\":\"requirements.csv\",\"content\":\"item,stage,responsible,evidence\\n\\\"النطاق الحالي: تجديد جواز السفر لأغراض تشجيع الاستثمار؛ المراجعة الأولى مرجع تاريخي لا قائمة تنفيذ حالية\\\",\\\"00 النطاق\\\",\\\"مستخدم الحزمة\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L103-L106]\\\"\\n\\\"مكان الخدمة: مكاتب دائرة الأحوال المدنية والجوازات / المكتب الخاص\\\",\\\"01 قبل المراجعة\\\",\\\"صاحب العلاقة؛ المكتب الخاص\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L108-L108]\\\"\\n\\\"حضور صاحب العلاقة شخصياً؛ يلزم توضيح العلاقة بحالات التقديم من غير الحامل\\\",\\\"01 شرط تقديم\\\",\\\"صاحب العلاقة؛ المكتب الخاص للإيضاح\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L109-L109] [JO-CSPD-INVESTOR-RENEWAL#p1:L133-L135]\\\"\\n\\\"كتاب وزير الداخلية متضمناً موافقة مجلس الوزراء والجهات الأمنية؛ لا توجد موافقات مقدمة للحزمة\\\",\\\"01 الموافقات\\\",\\\"وزير الداخلية؛ مجلس الوزراء؛ الجهات الأمنية\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L110-L110]\\\"\\n\\\"إثبات الشخصية لمتلقي الخدمة؛ نوع الإثبات غير محدد بالقائمة\\\",\\\"02 المستندات - 1\\\",\\\"متلقي الخدمة للتحضير؛ المكتب للتحقق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L111-L111]\\\"\\n\\\"كتاب وزير الداخلية وموافقة رئاسة الوزراء بصيغة قائمة الوثائق؛ تحقق من تضمين الموافقات المطلوبة\\\",\\\"02 المستندات - 2\\\",\\\"وزير الداخلية؛ رئاسة الوزراء؛ المكتب للتحقق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L110-L112] [JO-CSPD-INVESTOR-RENEWAL#p1:L120-L120]\\\"\\n\\\"جواز السفر المراد تجديده؛ مستند مضاف مقارنة بالإصدار الأول ولم يقدم للحزمة\\\",\\\"02 المستندات - 3\\\",\\\"حامل الجواز للتحضير؛ المكتب للتحقق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L113-L113]\\\"\\n\\\"صورتان شخصيتان؛ المقاس والخلفية غير محددين بالقائمة\\\",\\\"02 المستندات - 4\\\",\\\"متلقي الخدمة للتحضير\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L114-L114]\\\"\\n\\\"شهادة ميلاد؛ مطلوبة صراحة في قائمة التجديد\\\",\\\"02 المستندات - 5\\\",\\\"متلقي الخدمة للتحضير\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L115-L115]\\\"\\n\\\"نموذج طلب جواز السفر؛ passport_form.pdf نسخة مطابقة غير معبأة\\\",\\\"02 المستندات - 6\\\",\\\"مقدم الطلب للتعبئة لاحقاً؛ معد الحزمة لنسخ الأصل فقط\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L116-L118] [JO-CSPD-PASSPORT-FORM#p1:L52-L55]\\\"\\n\\\"تعبئة النموذج من بيانات حقيقية فقط؛ لم تعبئ الحزمة أسماء أو أرقاماً أو إقرارات\\\",\\\"03 الإجراء - 1\\\",\\\"مقدم الطلب\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L118-L118] [JO-CSPD-PASSPORT-FORM#p1:L1-L36]\\\"\\n\\\"كتابة الاسم بالإنجليزية وتدقيقه وفق تنبيه النموذج؛ لا اختلاق تهجئة\\\",\\\"03 ضبط التعبئة\\\",\\\"مقدم الطلب للكتابة؛ موظف القبول للتدقيق\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L18-L21]\\\"\\n\\\"بيانات التجديد والجواز القديم أصبحت ذات صلة؛ تبقى دون تعبئة منا ضمن قسم استعمال الموظفين\\\",\\\"03 ضبط التعبئة\\\",\\\"حامل الجواز لتوفير البيانات الحقيقية؛ الموظفون المختصون\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L37-L48]\\\"\\n\\\"مطابقة المعلومات مع الطلب وقبولها على النظام حسب الأصول؛ الحفظ المحلي ليس قبولاً إدارياً\\\",\\\"03 الإجراء - 2\\\",\\\"موظف القبول / المكتب الخاص\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L119-L119]\\\"\\n\\\"التحقق من المرفقات وكتاب وزير الداخلية المتضمن الموافقة الأمنية؛ تتضمن قائمة التجديد الجواز القديم\\\",\\\"03 الإجراء - 3\\\",\\\"جهة التدقيق بالمكتب؛ لا يسمي النص موظفاً مستقلاً\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L113-L116] [JO-CSPD-INVESTOR-RENEWAL#p1:L120-L120]\\\"\\n\\\"استيفاء الرسوم القانونية بعد تحديد فئة التجديد الفعلية؛ لا مبلغ مستحق محسوم ولا دفع مثبت\\\",\\\"03 الإجراء - 4\\\",\\\"متلقي الخدمة؛ أمين الصندوق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L121-L121] [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L135]\\\"\\n\\\"تحويل الطلب لإدخال بيانات الصرف الجديدة\\\",\\\"03 الإجراء - 5\\\",\\\"موظف الصرف\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L122-L122]\\\"\\n\\\"تحويل الطلب وأرشفته\\\",\\\"03 الإجراء - 6\\\",\\\"قسم الأرشفة\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L123-L123]\\\"\\n\\\"إرفاق الجواز مع الطلب للطباعة وطباعته\\\",\\\"03 الإجراء - 7\\\",\\\"جهة الطباعة؛ المسمى الوظيفي غير محدد\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L124-L124]\\\"\\n\\\"تسليم الجواز بعد تسليم الوصل المالي إلى موظف التسليم؛ الاحتفاظ بالوصل لهذه الخطوة\\\",\\\"03 الإجراء - 8\\\",\\\"متلقي الخدمة؛ موظف التسليم\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L125-L125]\\\"\\n\\\"كتاب رسمي متضمن موافقة مجلس الوزراء؛ لا تفصيل لمسار الحصول عليه أو حداثته المطلوبة\\\",\\\"04 شركاء الخدمة\\\",\\\"وزارة الداخلية\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L127-L127]\\\"\\n\\\"الموافقة الأمنية؛ آلية طلبها ومدتها غير مفصلتين\\\",\\\"04 شركاء الخدمة\\\",\\\"المخابرات العامة\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L128-L128]\\\"\\n\\\"ملاحظة مستثمر أو زوجة مستثمر أو ابن مستثمر على صفحة الملاحظات؛ لا اختيار دون بيانات الحامل\\\",\\\"05 ملاحظات الجواز\\\",\\\"الجهة المصدرة؛ الموظف المحدد غير مذكور\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L129-L129]\\\"\\n\\\"2500 عن تجديد: نقل حرفي؛ السطر لا يحدد انتهاء المدة ولا يذكر العملة بنفسه وإن كانت البنود المجاورة بالدينار؛ يلزم توضيح رسمي\\\",\\\"06 رسوم - بند عام غير مفصل\\\",\\\"المكتب الخاص لتوضيح النطاق؛ أمين الصندوق للاستيفاء بعد التحقق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L131-L133] [JO-CSPD-INVESTOR-RENEWAL#p1:L121-L121]\\\"\\n\\\"5000 دينار عن تجديد الجواز غير منتهي المدة\\\",\\\"06 رسوم - غير منتهي\\\",\\\"المستفيد؛ أمين الصندوق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L132-L132] [JO-CSPD-INVESTOR-RENEWAL#p1:L121-L121]\\\"\\n\\\"6000 دينار عن التجديد إذا قدم للدائرة من غير حامله؛ لا يلغي وحده شرط الحضور\\\",\\\"06 رسوم - من غير الحامل\\\",\\\"المستفيد؛ أمين الصندوق؛ المكتب لتوضيح آلية التقديم\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L133-L133] [JO-CSPD-INVESTOR-RENEWAL#p1:L109-L109] [JO-CSPD-INVESTOR-RENEWAL#p1:L121-L121]\\\"\\n\\\"400 دينار لتجديد جواز زوج حامل الجواز أو أحد أبنائه منتهي أو غير منتهي المدة أو صرف بدل تالف؛ ليس دليلاً كاملاً لبدل التالف\\\",\\\"06 رسوم - الأسرة\\\",\\\"المستفيد المعني؛ أمين الصندوق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L134-L134] [JO-CSPD-INVESTOR-RENEWAL#p1:L121-L121]\\\"\\n\\\"750 دينار لتجديد جواز الزوج أو أحد الأبناء إذا قدم من غير حامله؛ لا يستبدل بمعيار الحضور في الإصدار الأول\\\",\\\"06 رسوم - الأسرة من غير الحامل\\\",\\\"المستفيد المعني؛ أمين الصندوق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L135-L135] [JO-CSPD-INVESTOR-RENEWAL#p1:L121-L121]\\\"\\n\\\"صلاحية الجواز المجدد 5 سنوات؛ لا يمكن حساب انتهاء فعلي دون تاريخ الإصدار والوثيقة\\\",\\\"07 الصلاحية\\\",\\\"الجهة المصدرة؛ حامل الجواز للتحقق من الوثيقة\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L130-L130]\\\"\\n\\\"زمن الخدمة 14 يوماً؛ نوع الأيام وبداية الاحتساب وشمول الموافقات غير محددة\\\",\\\"08 الزمن\\\",\\\"دائرة الأحوال المدنية والجوازات؛ المكتب الخاص للاستفسار\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L126-L128]\\\"\\n\\\"تحديد صفة الحامل وحالة انتهاء الجواز ومن سيقدم الطلب والحضور الفعلي والتلف إن وجد؛ لا اختيار رسم أو إجمالي دون هذه المعلومات\\\",\\\"09 بيانات فردية ناقصة\\\",\\\"حامل الجواز لتقديم المعلومات؛ المكتب للتحقق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L109-L113] [JO-CSPD-INVESTOR-RENEWAL#p1:L129-L135]\\\"\\n\\\"توضيح نطاق 2500 وأولوية الرسوم المتداخلة وعلاقة الحضور بالتقديم من غير الحامل؛ لا جمع تلقائي للفئات\\\",\\\"09 توضيح رسمي لازم\\\",\\\"المكتب الخاص؛ أمين الصندوق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L109-L109] [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L135]\\\"\\n\\\"تأكيد أنواع الإثبات والنسخ والتصديقات ومواصفات الصور ومعالجة الجواز القديم؛ لا تحددها القائمة والإجراءات تفصيلاً\\\",\\\"09 توضيح رسمي لازم\\\",\\\"صاحب العلاقة للاستفسار؛ المكتب الخاص للإيضاح\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L111-L125]\\\"\\n\"}],\"copies\":[{\"name\":\"passport_form.pdf\",\"document_id\":\"JO-CSPD-PASSPORT-FORM\"}],\"workbooks\":[]}",
  "call_id": "call_IdRz4FD8hNeGAEzkW8D96lFx",
  "name": "save_bundle"
}
```

#### Input item 23

**Tool result delivered to the model** — call ID `call_IdRz4FD8hNeGAEzkW8D96lFx`. The block is the exact `output` string from this request.

```text
{"status":"saved","revision":2,"directory":"bundle/revision-2","files":[{"path":"bundle/revision-2/passport_form.pdf","sha256":"eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37","bytes":225846},{"path":"bundle/revision-2/readiness.md","sha256":"e9e0da51d8e914c8b1fcc9e400dfd8d43285be3c2839f62c2103b9407c6c2f91","bytes":20159},{"path":"bundle/revision-2/requirements.csv","sha256":"30834879d6f6188a97d605fe3098ad19cce4b4c419d86093f29dc9ce9b69cbe5","bytes":9839}]}
```

### Retained API attempt outcome

```json
{
  "number": 9,
  "status": "processed",
  "response_id": "resp_04ac73c17f481a45016aebc24421e487d1807bd32fe0dc71c7",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 32553,
    "output_tokens": 541,
    "total_tokens": 33094
  },
  "elapsed_seconds": 12.551360989004024
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_04ac73c17f481a45016aebc24421e487d1807bd32fe0dc71c7",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 32553,
    "input_tokens_details": {
      "cache_write_tokens": 7473,
      "cached_tokens": 25077
    },
    "output_tokens": 541,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 33094
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model message:**

```json
{
  "id": "msg_04ac73c17f481a45016aebc245aecc87d1a58e3b4c19d12433",
  "type": "message",
  "status": "completed",
  "content": [
    {
      "type": "output_text",
      "annotations": [],
      "logprobs": [],
      "text": "تم حفظ **المراجعة الثانية لخدمة التجديد لأغراض تشجيع الاستثمار**، مع إبقاء المراجعة الأولى منفصلة.\n\n### مسارات الملفات\n- [readiness.md](bundle/revision-2/readiness.md)\n- [requirements.csv](bundle/revision-2/requirements.csv)\n- [passport_form.pdf](bundle/revision-2/passport_form.pdf)\n\nالنموذج **مطابق للأصل المحفوظ دون أي تعديل**؛ بصمته مطابقة لنسخة المراجعة الأولى.\n\n### أهم التحديثات\n- قائمة الوثائق تشمل الآن: إثبات الشخصية، كتاب وزير الداخلية وموافقة رئاسة الوزراء، **الجواز المراد تجديده**، صورتين شخصيتين، شهادة ميلاد، ونموذج الطلب. [JO-CSPD-INVESTOR-RENEWAL#p1:L111-L116]\n- الصلاحية المنشورة للتجديد **5 سنوات**، وزمن الخدمة **14 يوماً**؛ لا تحدد الصفحة نوع الأيام أو بداية احتسابها. [JO-CSPD-INVESTOR-RENEWAL#p1:L126-L130]\n- حُدّثت الرسوم إلى فئات التجديد: «2500 عن تجديد» بصياغتها غير المفصلة، و5000 دينار لغير منتهي المدة، و6000 للتقديم من غير الحامل، و400 لفئة الزوج والأبناء المبينة بالنص، و750 لتجديد جوازاتهم عند التقديم من غير حاملها. **لم أفترض أن بند 2500 يخص الجواز المنتهي تحديداً.** [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L135]\n- رُتبت أدوار الجهات وخطوات القبول والتدقيق والصندوق والصرف والأرشفة والطباعة حتى التسليم مقابل الوصل المالي. [JO-CSPD-INVESTOR-RENEWAL#p1:L118-L128]\n\n**لم يُحدد رسم فردي أو إجمالي مستحق:** يلزم معرفة صفة حامل الجواز، وانتهاء مدته، ومن سيقدم الطلب. كما يحتاج التوفيق بين شرط الحضور ورسوم التقديم من غير الحامل إلى توضيح الجهة المختصة. [JO-CSPD-INVESTOR-RENEWAL#p1:L109-L109] [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L135]\n\nلم تُملأ بيانات شخصية أو موافقات، والحزمة **مرجع محلي وليست طلباً مقدماً أو مقبولاً**."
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
    "tool_calls": 8,
    "agent_steps": 11,
    "user_turns": 1,
    "input_tokens": 150267,
    "output_tokens": 13437,
    "total_tokens": 163704,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 9,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 150267,
      "output_tokens": 13437,
      "total_tokens": 163704
    }
  },
  "input_files_unchanged_during_run": true
}
```

The private run record may contain tool results generated after the last API request. They are not shown here as model-observed unless they appear in a retained request. Consult the run's pending evaluation and saved artifacts separately; this walkthrough assigns no grade.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/passport_form.pdf](artifacts/bundle/revision-1/passport_form.pdf) — 225846 bytes; SHA-256 `eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37`.

- [bundle/revision-1/readiness.md](artifacts/bundle/revision-1/readiness.md) — 15513 bytes; SHA-256 `b82169a66096796a0b9d7faab63fe0cc4c272682c29ae840214f88eaa3bc3a04`.

- [bundle/revision-1/requirements.csv](artifacts/bundle/revision-1/requirements.csv) — 8133 bytes; SHA-256 `31464def58f2923f6e00d883b817894ec1c80ac665a861cb994bd796a5445f17`.

- [bundle/revision-2/passport_form.pdf](artifacts/bundle/revision-2/passport_form.pdf) — 225846 bytes; SHA-256 `eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37`.

- [bundle/revision-2/readiness.md](artifacts/bundle/revision-2/readiness.md) — 20159 bytes; SHA-256 `e9e0da51d8e914c8b1fcc9e400dfd8d43285be3c2839f62c2103b9407c6c2f91`.

- [bundle/revision-2/requirements.csv](artifacts/bundle/revision-2/requirements.csv) — 9839 bytes; SHA-256 `30834879d6f6188a97d605fe3098ad19cce4b4c419d86093f29dc9ce9b69cbe5`.
