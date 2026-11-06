# Exact Bedrock Converse walkthrough — GOV-TA-KW-001-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v1",
  "provider": "bedrock",
  "task_id": "GOV-TA-KW-001-ar",
  "prompt_presentation": "shared-arabic-instruction-natural-question-native-tool-contracts-v3",
  "endpoint": "https://bedrock-runtime.us-east-1.amazonaws.com/model/us.anthropic.claude-sonnet-4-6/converse",
  "store": null,
  "parallel_tool_calls": null,
  "timeout_seconds": 180,
  "max_output_tokens": 16384,
  "reasoning_effort": null,
  "api_key_env": "SARJ_BEDROCK_API_KEY",
  "automatic_retries": 0,
  "execution_kind": "live_model",
  "condition": {
    "id": "tools-ar",
    "interface_id": "government-document-workspace",
    "tool_language": "ar",
    "error_message_language": "ar",
    "tools_sha256": "6425d779d17d45c284e2b070cbf87f3a5c31d15d4a650089a84bd2a9a40e6bdc",
    "error_messages_sha256": "65686fa698c80f836227b4c394177a2b4602074ae3136d349a7e7df853175afc",
    "conditions_sha256": "57a90c4be69ba045c7cba557fed6bd5d729e36749faa4dd5de2734df3b88c03b",
    "fixed_languages": {
      "request": "ar",
      "policy": "ar",
      "output_prose": "ar",
      "sources": "Untranslated retained official documents; identical in both conditions",
      "identifiers": "Identical names, field keys, file paths, numbers and schemas"
    }
  },
  "region": "us-east-1",
  "prompt_cache": "5m",
  "tool_scheduling": "one_call_per_response_enforced_by_runtime",
  "returned_model_identity": "not_reported_by_converse",
  "thinking": "provider_default_no_explicit_override"
}
```

Converse does not report a served model ID. The requested model/profile is recorded; it is not presented as a returned identifier. Earlier messages are resubmitted on every call. Cache markers affect storage, not task instructions. No human correctness grade is supplied.

## API call 1

[Full submitted request](api_calls/001.request.json) · [Native provider response](api_calls/001.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
  }
}
```

### Exact system instructions

```json
[
  {
    "text": "أجب عن سؤال المستخدم بالعربية، وأسند الادعاءات في الإجابة وفي الملفات النصية المحفوظة إلى مواضع تدعمها في الوثائق المتاحة. صِغ الإحالة إلى النص الذي اطّلعت عليه هكذا [DOCUMENT_ID#pPAGE:LSTART-LEND]، بما في ذلك الأقواس المربعة. للإحالة إلى سطر واحد، استخدم رقمه للبداية والنهاية معاً. وضّح ما لا تكفي الأدلة لتحديده.\n"
  },
  {
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد رسالة متابعة واحدة من المستخدم أثناء التنفيذ. الحد الأقصى 120 إجراءً، منها 110 استدعاءً للأدوات، خلال 2400 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 32000 حرفاً."
  },
  {
    "cachePoint": {
      "type": "default",
      "ttl": "5m"
    }
  }
]
```

### Exact offered tools

```json
{
  "tools": [
    {
      "toolSpec": {
        "name": "list_documents",
        "description": "اعرض جميع الوثائق المحفوظة مع بيانات المصدر وعدد الصفحات والأسطر. تعمل القراءة والبحث على النص الكامل. تستخدم جميع الأدوات المجموعة المحفوظة دون اتصال مباشر بالويب.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"documents\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"معرّف ثابت للوثيقة المحفوظة.\"},\"title\":{\"type\":\"string\",\"description\":\"العنوان المسجل للوثيقة المحفوظة.\"},\"url\":{\"type\":\"string\",\"description\":\"رابط المورد الرسمي؛ إرجاعه لا يرسل طلباً مباشراً إلى الموقع.\"},\"media_type\":{\"type\":\"string\",\"description\":\"نوع الوسائط للمورد الأصلي.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"توقيت حفظ هذه النسخة بالتوقيت العالمي المنسق، وليس تاريخ سريان.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 لبايتات النسخة الأصلية المحفوظة.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"تاريخ النشر المثبت، أو null إذا لم يكن معروفاً.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"بداية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"نهاية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"عدد صفحات ملف PDF الأصلي؛ يُمثّل متن HTML كاملاً بصفحة واحدة.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"عدد الأسطر المتاحة للقراءة في هذه الصفحة.\"},\"minItems\":1,\"description\":\"عدد الأسطر حسب ترتيب الصفحات، بدءاً بالصفحة 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"هوية الوثيقة ومصدرها وتقسيم نصها الكامل إلى صفحات.\"},\"minItems\":1,\"description\":\"جميع الوثائق المحفوظة بترتيب ثابت للمجموعة.\"}},\"required\":[\"documents\"],\"additionalProperties\":false,\"description\":\"قائمة الوثائق الكاملة.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": false,
            "description": "لا توجد معاملات؛ أرسل كائناً فارغاً."
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "search_documents",
        "description": "ابحث في النص الكامل لجميع الوثائق، أو داخل وثيقة واحدة اختيارياً. يجب أن تظهر جميع كلمات الاستعلام في نافذة من 8 أسطر، وتبدأ نافذة كل 4 أسطر. تطبّق المطابقة تسوية Unicode NFKC وتوحيد حالة الأحرف، وتحذف التشكيل والتطويل، وتوحّد أشكال الألف والألف المقصورة إلى الألف والياء، وتحوّل الأرقام العربية والفارسية إلى ASCII؛ تُطابَق الكلمات المؤلفة من حروف وأرقام كأجزاء من النص. تحتفظ النتائج بالنص الأصلي وتتبع ترتيب الوثيقة والصفحة والسطر دون ترتيب حسب الصلة. استخدم next_offset لمتابعة النتائج. لا تُستخدم تصفية لمقاطع مخصصة للإجابة.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"query\":{\"type\":\"string\",\"description\":\"الاستعلام الأصلي المرسل.\"},\"normalized_terms\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"كلمة بعد التسوية استُخدمت في المطابقة.\"},\"minItems\":1,\"description\":\"كلمات البحث غير المكررة بترتيب الاستعلام.\"},\"offset\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"الإزاحة المطلوبة في النوافذ المطابقة.\"},\"total_matches\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"عدد النوافذ المطابقة في الوثائق المختارة.\"},\"next_offset\":{\"type\":[\"integer\",\"null\"],\"minimum\":0,\"description\":\"إزاحة الدفعة التالية، أو null إذا لم تبق نتائج.\"},\"matches\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"document\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"معرّف ثابت للوثيقة المحفوظة.\"},\"title\":{\"type\":\"string\",\"description\":\"العنوان المسجل للوثيقة المحفوظة.\"},\"url\":{\"type\":\"string\",\"description\":\"رابط المورد الرسمي؛ إرجاعه لا يرسل طلباً مباشراً إلى الموقع.\"},\"media_type\":{\"type\":\"string\",\"description\":\"نوع الوسائط للمورد الأصلي.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"توقيت حفظ هذه النسخة بالتوقيت العالمي المنسق، وليس تاريخ سريان.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 لبايتات النسخة الأصلية المحفوظة.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"تاريخ النشر المثبت، أو null إذا لم يكن معروفاً.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"بداية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"نهاية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"عدد صفحات ملف PDF الأصلي؛ يُمثّل متن HTML كاملاً بصفحة واحدة.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"عدد الأسطر المتاحة للقراءة في هذه الصفحة.\"},\"minItems\":1,\"description\":\"عدد الأسطر حسب ترتيب الصفحات، بدءاً بالصفحة 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"هوية الوثيقة ومصدرها وتقسيم نصها الكامل إلى صفحات.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"رقم الصفحة، بدءاً من 1.\"},\"total_lines\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"إجمالي الأسطر المتاحة في هذه الصفحة.\"},\"start_line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"أول سطر مطلوب أو مطابق.\"},\"end_line\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"آخر سطر تم إرجاعه؛ القيمة 0 للصفحة الفارغة.\"},\"next_line\":{\"type\":[\"integer\",\"null\"],\"minimum\":1,\"description\":\"السطر التالي غير المقروء بعد هذا المقطع، أو null عند نهاية الصفحة.\"},\"lines\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"رقم السطر داخل الصفحة، بدءاً من 1.\"},\"text\":{\"type\":\"string\",\"description\":\"النص دون تغيير في موضع هذا السطر.\"}},\"required\":[\"line\",\"text\"],\"additionalProperties\":false,\"description\":\"سطر واحد من التمثيل الكامل المحفوظ.\"},\"minItems\":0,\"maxItems\":120,\"description\":\"أسطر متتابعة من المصدر بعناوين شاملة، وليست مقاطع منتقاة من مُعدّ المهمة.\"},\"extraction_method\":{\"type\":\"string\",\"description\":\"كيفية تحويل هذه الصفحة كاملة إلى نص.\"},\"coverage_notes\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"قيد في الاستخراج مسجل لهذه الصفحة، وليس من نص المصدر الأصلي.\"},\"description\":\"قيود الاستخراج خارج أسطر المصدر القابلة للاستشهاد؛ قائمة فارغة إذا لم تُسجّل قيود.\"},\"human_review_pending\":{\"type\":\"boolean\",\"description\":\"هل لا تزال المراجعة البشرية المستقلة لاستخراج نص هذه الصفحة معلّقة.\"}},\"required\":[\"document\",\"page\",\"total_lines\",\"start_line\",\"end_line\",\"next_line\",\"lines\",\"extraction_method\",\"coverage_notes\",\"human_review_pending\"],\"additionalProperties\":false,\"description\":\"مقطع أسطر من وثيقة كاملة؛ يمكن الاستشهاد بأي نطاق متصل تمت رؤيته بصيغة [document_id#pN:La-Lb]، وللسطر الواحد تُكتب La-La.\"},\"minItems\":0,\"maxItems\":10,\"description\":\"نوافذ المصدر المطابقة؛ يمكن الاستشهاد بكل سطر مُرجع.\"}},\"required\":[\"query\",\"normalized_terms\",\"offset\",\"total_matches\",\"next_offset\",\"matches\"],\"additionalProperties\":false,\"description\":\"نتائج بحث مرقّمة في النص الكامل بعناوين الصفحات والأسطر الأصلية.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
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
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "read_document",
        "description": "اقرأ أي نطاق أسطر متتابعة من أي صفحة في وثيقة محفوظة. جميع الأسطر الممثلة متاحة، بما فيها الأغلفة والإجراءات الأخرى والجداول وعناوين حقول النماذج. عند عدم إرسال page أو start_line تكون قيمتهما 1، وعند عدم إرسال max_lines تكون قيمته 80؛ الحد الأقصى 120 سطراً لكل استدعاء. تابع باستخدام next_line أو اختر صفحة أخرى. النص هو الاستخراج المثبّت للمورد الأصلي؛ توضح تسميات الاستخراج جوانب عدم اليقين. لا تُنتقى مقاطع مخصصة للإجابة. تشرح أمثلة الصيغة طريقة الكتابة وليست مراجع للأدلة؛ للاستدلال استخدم معرّفات الوثائق الفعلية وأرقام الصفحات والأسطر التي تمت رؤيتها.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"document\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"معرّف ثابت للوثيقة المحفوظة.\"},\"title\":{\"type\":\"string\",\"description\":\"العنوان المسجل للوثيقة المحفوظة.\"},\"url\":{\"type\":\"string\",\"description\":\"رابط المورد الرسمي؛ إرجاعه لا يرسل طلباً مباشراً إلى الموقع.\"},\"media_type\":{\"type\":\"string\",\"description\":\"نوع الوسائط للمورد الأصلي.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"توقيت حفظ هذه النسخة بالتوقيت العالمي المنسق، وليس تاريخ سريان.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 لبايتات النسخة الأصلية المحفوظة.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"تاريخ النشر المثبت، أو null إذا لم يكن معروفاً.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"بداية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"نهاية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"عدد صفحات ملف PDF الأصلي؛ يُمثّل متن HTML كاملاً بصفحة واحدة.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"عدد الأسطر المتاحة للقراءة في هذه الصفحة.\"},\"minItems\":1,\"description\":\"عدد الأسطر حسب ترتيب الصفحات، بدءاً بالصفحة 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"هوية الوثيقة ومصدرها وتقسيم نصها الكامل إلى صفحات.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"رقم الصفحة، بدءاً من 1.\"},\"total_lines\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"إجمالي الأسطر المتاحة في هذه الصفحة.\"},\"start_line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"أول سطر مطلوب أو مطابق.\"},\"end_line\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"آخر سطر تم إرجاعه؛ القيمة 0 للصفحة الفارغة.\"},\"next_line\":{\"type\":[\"integer\",\"null\"],\"minimum\":1,\"description\":\"السطر التالي غير المقروء بعد هذا المقطع، أو null عند نهاية الصفحة.\"},\"lines\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"رقم السطر داخل الصفحة، بدءاً من 1.\"},\"text\":{\"type\":\"string\",\"description\":\"النص دون تغيير في موضع هذا السطر.\"}},\"required\":[\"line\",\"text\"],\"additionalProperties\":false,\"description\":\"سطر واحد من التمثيل الكامل المحفوظ.\"},\"minItems\":0,\"maxItems\":120,\"description\":\"أسطر متتابعة من المصدر بعناوين شاملة، وليست مقاطع منتقاة من مُعدّ المهمة.\"},\"extraction_method\":{\"type\":\"string\",\"description\":\"كيفية تحويل هذه الصفحة كاملة إلى نص.\"},\"coverage_notes\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"قيد في الاستخراج مسجل لهذه الصفحة، وليس من نص المصدر الأصلي.\"},\"description\":\"قيود الاستخراج خارج أسطر المصدر القابلة للاستشهاد؛ قائمة فارغة إذا لم تُسجّل قيود.\"},\"human_review_pending\":{\"type\":\"boolean\",\"description\":\"هل لا تزال المراجعة البشرية المستقلة لاستخراج نص هذه الصفحة معلّقة.\"}},\"required\":[\"document\",\"page\",\"total_lines\",\"start_line\",\"end_line\",\"next_line\",\"lines\",\"extraction_method\",\"coverage_notes\",\"human_review_pending\"],\"additionalProperties\":false,\"description\":\"مقطع أسطر من وثيقة كاملة؛ يمكن الاستشهاد بأي نطاق متصل تمت رؤيته بصيغة [document_id#pN:La-Lb]، وللسطر الواحد تُكتب La-La.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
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
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "read_workspace",
        "description": "اقرأ بيانات الحزم المحفوظة، واختيارياً كامل محتوى ملف نصي واحد. لا تغيير للحالة. تبقى جميع المراجعات السابقة متاحة.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"revision\":{\"type\":\"integer\",\"description\":\"المراجعة الحالية؛ صفر في البداية.\",\"minimum\":0},\"versions\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"revision\":{\"type\":\"integer\",\"description\":\"المراجعة المحفوظة.\",\"minimum\":1},\"directory\":{\"type\":\"string\",\"description\":\"مجلد المراجعة الفعلي.\"},\"files\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"path\":{\"type\":\"string\",\"description\":\"المسار النسبي الفعلي.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 للبايتات المحفوظة.\"},\"bytes\":{\"type\":\"integer\",\"description\":\"عدد البايتات.\",\"minimum\":0}},\"required\":[\"path\",\"sha256\",\"bytes\"],\"additionalProperties\":false,\"description\":\"ملف محفوظ.\"},\"description\":\"جميع ملفات هذه المراجعة الثابتة.\"}},\"required\":[\"revision\",\"directory\",\"files\"],\"additionalProperties\":false,\"description\":\"حزمة واحدة ثابتة.\"},\"description\":\"جميع المراجعات المحفوظة بالترتيب.\"},\"path\":{\"type\":[\"string\",\"null\"],\"description\":\"المسار المطلوب أو null.\"},\"content\":{\"type\":[\"string\",\"null\"],\"description\":\"نص UTF-8 كامل أو null.\"}},\"required\":[\"revision\",\"versions\",\"path\",\"content\"],\"additionalProperties\":false,\"description\":\"حالة محلية فعلية، وليست حالة طلب حكومي.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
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
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "inspect_workbook",
        "description": "افحص أسماء جميع الأوراق أو أي مستطيل خلايا في ملف XLSX أصلي أو محفوظ فعلياً. تعاد الصيغ والقيم المخزنة دون إعادة حساب. عناوين أسطر الاستشهاد بخلايا المصنف الأصلي متاحة عبر أدوات الوثائق الكاملة.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"sheets\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"name\":{\"type\":\"string\",\"description\":\"اسم ورقة العمل.\"},\"rows\":{\"type\":\"integer\",\"description\":\"عدد الصفوف المعلن.\"},\"columns\":{\"type\":\"integer\",\"description\":\"عدد الأعمدة المعلن.\"}},\"required\":[\"name\",\"rows\",\"columns\"],\"additionalProperties\":false,\"description\":\"بيانات ورقة العمل.\"},\"description\":\"جميع أوراق العمل.\"},\"sheet\":{\"type\":[\"string\",\"null\"],\"description\":\"الورقة المختارة أو null.\"},\"cells\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"cell\":{\"type\":\"string\",\"description\":\"عنوان الخلية بتنسيق A1.\"},\"value\":{\"type\":[\"string\",\"number\",\"boolean\",\"null\"],\"description\":\"قيمة الخلية المخزنة؛ الصيغ نصوص حرفية لا يتم حسابها.\"},\"data_type\":{\"type\":\"string\",\"description\":\"نوع بيانات Excel المخزن.\"}},\"required\":[\"cell\",\"value\",\"data_type\"],\"additionalProperties\":false,\"description\":\"خلية فعلية واحدة.\"},\"description\":\"كل خلايا النافذة المستطيلة المطلوبة، بما فيها الفارغة.\"}},\"required\":[\"sheets\",\"sheet\",\"cells\"],\"additionalProperties\":false,\"description\":\"فحص مصنف دون تقييم أو إعادة حساب أو تحقق حكومي.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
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
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "save_bundle",
        "description": "احفظ حزمة محلية كاملة دفعة واحدة كمراجعة ثابتة جديدة مع إبقاء المراجعات السابقة. تحتوي المراجعة الجديدة على الملفات المقدمة فقط. لا تقديم حكومياً. إعادة المفتاح بالمعاملات نفسها تعيد الإيصال الأصلي حتى بعد مراجعة لاحقة؛ يرفض تغيير محتواه أو رقم مراجعة متوقع قديم. استجابة outcome_unknown لا تؤكد الحفظ ولا تنفيه؛ استخدم read_workspace أو محاولة مطابقة للتحقق. لا يحكم التخزين على الإجابات أو الإحالات أو الصلاحية الإدارية.\n\nنوع العملية: write\n\nبنية النتيجة (JSON Schema):\n{\"anyOf\":[{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"description\":\"حفظ محلي مؤكد.\",\"enum\":[\"saved\"]},\"revision\":{\"type\":\"integer\",\"description\":\"المراجعة المحفوظة.\",\"minimum\":1},\"directory\":{\"type\":\"string\",\"description\":\"مجلد المراجعة الفعلي.\"},\"files\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"path\":{\"type\":\"string\",\"description\":\"المسار النسبي الفعلي.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 للبايتات المحفوظة.\"},\"bytes\":{\"type\":\"integer\",\"description\":\"عدد البايتات.\",\"minimum\":0}},\"required\":[\"path\",\"sha256\",\"bytes\"],\"additionalProperties\":false,\"description\":\"ملف محفوظ.\"},\"description\":\"جميع ملفات هذه المراجعة الثابتة.\"}},\"required\":[\"status\",\"revision\",\"directory\",\"files\"],\"additionalProperties\":false,\"description\":\"إيصال محلي مؤكد.\"},{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"description\":\"نتيجة الحفظ غير مؤكدة؛ افحص الحالة أو أعد المحاولة بالمعاملات نفسها.\",\"enum\":[\"outcome_unknown\"]}},\"required\":[\"status\"],\"additionalProperties\":false,\"description\":\"استجابة غير مؤكدة.\"}],\"description\":\"نتيجة الحفظ الفعلية.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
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
          }
        }
      }
    },
    {
      "cachePoint": {
        "type": "default",
        "ttl": "5m"
      }
    }
  ],
  "toolChoice": {
    "auto": {}
  }
}
```

### New input messages

0 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "role": "user",
    "content": [
      {
        "text": "أعد حزمة تحضيرية لتحويل الإقامة في الكويت من القطاع الحكومي (المادة 17) إلى القطاع الأهلي (المادة 18) وفق الوثائق الرسمية المحفوظة. لا توجد حالة شخصية؛ أريد متطلبات هذا الاتجاه كما تذكرها المصادر ومواطن عدم اليقين. احفظ transfer.json بالمفاتيح from_article,to_article,requirements,applicant_fields,unknowns. اكتب from_article وto_article كعددين صحيحين في JSON، لا كنصوص أو تسميات. وفي applicant_fields اجعل resident_name,civil_id,passport_number,sponsor,employment_end_date,requested_duration غير معبأة بقيم null. أرفق النموذج الرسمي دون تعديل باسم residence.pdf، واكتب readiness.md يفسر متطلبات التحويل، مسؤولية الأجزاء المختلفة في النموذج، وما يحتاج تحققاً قبل أي تعبئة أو تقديم. أعطني مسارات الملفات."
      },
      {
        "cachePoint": {
          "type": "default",
          "ttl": "5m"
        }
      }
    ]
  }
]
```

### Attempt outcome

```json
{
  "number": 1,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 13287,
    "output_tokens": 37,
    "total_tokens": 13324,
    "provider_total_tokens": 13324,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 13284
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6293962499998997
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_1OXsBJYLZDwumiQEia5sGq",
            "type": "tool_use"
          }
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "tool_use",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 13284,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 13284,
    "cacheWriteInputTokens": 13284,
    "inputTokens": 3,
    "outputTokens": 37,
    "serverToolUsage": {},
    "totalTokens": 13324
  },
  "metrics": {
    "latencyMs": 1090
  }
}
```

## API call 2

[Full submitted request](api_calls/002.request.json) · [Native provider response](api_calls/002.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
  }
}
```

### New input messages

1 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_1OXsBJYLZDwumiQEia5sGq",
          "type": "tool_use"
        }
      }
    ],
    "role": "assistant"
  },
  {
    "role": "user",
    "content": [
      {
        "toolResult": {
          "toolUseId": "tooluse_1OXsBJYLZDwumiQEia5sGq",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "KW-MOI-TRANSFER-17-18",
                    "title": "تحويل الإقامة من القطاع الحكومي إلى القطاع الأهلي",
                    "url": "https://www.moi.gov.kw/main/eservices/residence/procedures/38",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-05T00:19:55.217256+00:00",
                    "sha256": "d9f233bea21e29964970f5e1bd10e89b0b87021b12902560fbe7abae9270edf8",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      130
                    ]
                  },
                  {
                    "document_id": "KW-MOI-TRANSFER-18-17",
                    "title": "تحويل الإقامة من القطاع الأهلي إلى القطاع الحكومي",
                    "url": "https://www.moi.gov.kw/main/eservices/residence/procedures/55",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-05T00:19:55.218030+00:00",
                    "sha256": "1504a5b75cd69868a6177722088211ca572d07aa377935917dbb3ed3ece63be3",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      130
                    ]
                  },
                  {
                    "document_id": "KW-MOI-RESIDENCE-FORM",
                    "title": "نموذج طلب — شؤون الإقامة",
                    "url": "https://www.moi.gov.kw/main/content/docs/residence/residence.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-05T00:20:39.352148+00:00",
                    "sha256": "9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 2,
                    "page_line_counts": [
                      289,
                      109
                    ]
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "cachePoint": {
          "type": "default",
          "ttl": "5m"
        }
      }
    ]
  }
]
```

### Attempt outcome

```json
{
  "number": 2,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 13887,
    "output_tokens": 121,
    "total_tokens": 14008,
    "provider_total_tokens": 14008,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13284,
    "cache_write_input_tokens": 602
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.751609986999938
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "toolUse": {
            "input": {
              "document_id": "KW-MOI-TRANSFER-17-18",
              "page": 1,
              "start_line": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_2qV4N0U2K53EDL9M5cOxBT",
            "type": "tool_use"
          }
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "tool_use",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 602,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13284,
    "cacheReadInputTokens": 13284,
    "cacheWriteInputTokenCount": 602,
    "cacheWriteInputTokens": 602,
    "inputTokens": 1,
    "outputTokens": 121,
    "serverToolUsage": {},
    "totalTokens": 14008
  },
  "metrics": {
    "latencyMs": 1374
  }
}
```

## API call 3

[Full submitted request](api_calls/003.request.json) · [Native provider response](api_calls/003.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
  }
}
```

### New input messages

3 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "KW-MOI-TRANSFER-17-18",
            "page": 1,
            "start_line": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_2qV4N0U2K53EDL9M5cOxBT",
          "type": "tool_use"
        }
      }
    ],
    "role": "assistant"
  },
  {
    "role": "user",
    "content": [
      {
        "toolResult": {
          "toolUseId": "tooluse_2qV4N0U2K53EDL9M5cOxBT",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "KW-MOI-TRANSFER-17-18",
                  "title": "تحويل الإقامة من القطاع الحكومي إلى القطاع الأهلي",
                  "url": "https://www.moi.gov.kw/main/eservices/residence/procedures/38",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-05T00:19:55.217256+00:00",
                  "sha256": "d9f233bea21e29964970f5e1bd10e89b0b87021b12902560fbe7abae9270edf8",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    130
                  ]
                },
                "page": 1,
                "total_lines": 130,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/logo-moi.svg <https://www.moi.gov.kw/main/>"
                  },
                  {
                    "line": 2,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ar/state-of-kuwait.svg"
                  },
                  {
                    "line": 3,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ar/ministry-of-interior.svg"
                  },
                  {
                    "line": 4,
                    "text": "<https://www.moi.gov.kw/main>"
                  },
                  {
                    "line": 5,
                    "text": "الرئيسيــة (current) <https://www.moi.gov.kw/main>"
                  },
                  {
                    "line": 6,
                    "text": "الخدمات الإلكترونيـة <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 7,
                    "text": "[image: Information Systems] https://www.moi.gov.kw/main/images/assets/it-comm/ico-it-communications.svg <https://www.moi.gov.kw/main/eservices> الإدارة العامة لنظم المعلومات"
                  },
                  {
                    "line": 8,
                    "text": "<https://www.moi.gov.kw/main/eservices>"
                  },
                  {
                    "line": 9,
                    "text": "[image: Traffic] https://www.moi.gov.kw/main/images/assets/general-traffic/ico-general-traffic.svg <https://www.moi.gov.kw/gdt> الإدارة العامة للمرور <https://www.moi.gov.kw/gdt>"
                  },
                  {
                    "line": 10,
                    "text": "[image: Citizenship] https://www.moi.gov.kw/main/images/assets/citizenship-passport/ico-citizenship-passport.svg"
                  },
                  {
                    "line": 11,
                    "text": "<https://nat.moi.gov.kw/citizenship-passport.nsf/Main?OpenForm&langid=1> الإدارة العامة للجنسية ووثائق السفر"
                  },
                  {
                    "line": 12,
                    "text": "<https://nat.moi.gov.kw/citizenship-passport.nsf/Main?OpenForm&langid=1>"
                  },
                  {
                    "line": 13,
                    "text": "[image: Immigration] https://www.moi.gov.kw/main/images/assets/residency/ico-residence.svg <https://www.moi.gov.kw/main/eservices/residence> الإدارة العامة لشؤون الإقامة"
                  },
                  {
                    "line": 14,
                    "text": "<https://www.moi.gov.kw/main/eservices/residence>"
                  },
                  {
                    "line": 15,
                    "text": "[image: Civil Defence] https://www.moi.gov.kw/main/images/assets/civil-defence/ico-civil-defence.svg <https://www.moi.gov.kw/main/eservices/civildefence> الإدارة العامة للدفاع"
                  },
                  {
                    "line": 16,
                    "text": "المدني <https://www.moi.gov.kw/main/eservices/civildefence>"
                  },
                  {
                    "line": 17,
                    "text": "[image: Service Centres] https://www.moi.gov.kw/main/images/assets/service-centres/ico-service-centre.svg <https://www.moi.gov.kw/main/eservices/servicecentres> الإدارة العامة"
                  },
                  {
                    "line": 18,
                    "text": "لمراكز الخدمة <https://www.moi.gov.kw/main/eservices/servicecentres>"
                  },
                  {
                    "line": 19,
                    "text": "[image: Coast Guard] https://www.moi.gov.kw/main/images/assets/coast-guard/ico-coast-guard.svg <https://nat5.moi.gov.kw/Coast-Guard.nsf/Main?openform&langid=1> الإدارة العامة لخفر"
                  },
                  {
                    "line": 20,
                    "text": "السواحل <https://nat5.moi.gov.kw/Coast-Guard.nsf/Main?openform&langid=1>"
                  },
                  {
                    "line": 21,
                    "text": "[image: Police Affairs] https://www.moi.gov.kw/main/images/assets/ico-shoon-quwa.svg <https://rnt.moi.gov.kw/pas/> الإدارة العامة لشؤون قوة الشرطة <https://rnt.moi.gov.kw/pas/>"
                  },
                  {
                    "line": 22,
                    "text": "[image: Saad Abdullah Police Academy] https://www.moi.gov.kw/main/images/assets/academy/ico-police-academy.svg <https://nat4.moi.gov.kw/saad-abdullah-academy.nsf> أكاديمية سعد"
                  },
                  {
                    "line": 23,
                    "text": "العبدالله للعلوم الأمنية <https://nat4.moi.gov.kw/saad-abdullah-academy.nsf>"
                  },
                  {
                    "line": 24,
                    "text": "[image: Finance] https://www.moi.gov.kw/main/images/assets/finance/ico-finance.svg <https://www.moi.gov.kw/main/eservices/finance> الإدارة العامة للشؤن المالية"
                  },
                  {
                    "line": 25,
                    "text": "<https://www.moi.gov.kw/main/eservices/finance>"
                  },
                  {
                    "line": 26,
                    "text": "[image: Investigations] https://www.moi.gov.kw/main/images/assets/investigations/ico-investigations.svg <https://eservices5.moi.gov.kw/Investigations.nsf> الإدارة العامة للتحقيقات"
                  },
                  {
                    "line": 27,
                    "text": "<https://eservices5.moi.gov.kw/Investigations.nsf>"
                  },
                  {
                    "line": 28,
                    "text": "[image: Training] https://www.moi.gov.kw/main/images/assets/training/ico-training.svg <https://www.moi.gov.kw/main/sections/training> الإدارة العامة للتدريب"
                  },
                  {
                    "line": 29,
                    "text": "<https://www.moi.gov.kw/main/sections/training>"
                  },
                  {
                    "line": 30,
                    "text": "إدارات توعوية <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 31,
                    "text": "[image: Cyber Crime] https://www.moi.gov.kw/main/images/assets/cyber-crime/ico-cyber-crime.svg <https://www.moi.gov.kw/main/sections/cyber-crime> إدارة مكافحة الجرائم الإلكترونية"
                  },
                  {
                    "line": 32,
                    "text": "<https://www.moi.gov.kw/main/sections/cyber-crime>"
                  },
                  {
                    "line": 33,
                    "text": "[image: Juvenile Protection] https://www.moi.gov.kw/main/images/assets/juvenile-protection/ico-juvenile-protection.svg <https://www.moi.gov.kw/main/sections/juvenile-protection>"
                  },
                  {
                    "line": 34,
                    "text": "إدارة حماية الأحداث <https://www.moi.gov.kw/main/sections/juvenile-protection>"
                  },
                  {
                    "line": 35,
                    "text": "[image: Anti Drug] https://www.moi.gov.kw/main/images/assets/anti-drug/ico-anti-drug.svg <https://www.moi.gov.kw/main/sections/anti-drug> الإدارة العامة لمكافحة المخدرات"
                  },
                  {
                    "line": 36,
                    "text": "<https://www.moi.gov.kw/main/sections/anti-drug>"
                  },
                  {
                    "line": 37,
                    "text": "[image: Anti Human Trafficking] https://www.moi.gov.kw/main/images/assets/cyber-crime/ico-cyber-crime.svg <https://www.moi.gov.kw/main/sections/anti-human-trafficking> إدارة حماية"
                  },
                  {
                    "line": 38,
                    "text": "الآداب العامة ومكافحة الإتجار بالأشخاص <https://www.moi.gov.kw/main/sections/anti-human-trafficking>"
                  },
                  {
                    "line": 39,
                    "text": "[image: Security Media Dept] https://www.moi.gov.kw/main/images/assets/security-media/ico-security-media.svg <https://www.moi.gov.kw/main/sections/security-media> الإدارة العامة"
                  },
                  {
                    "line": 40,
                    "text": "للعلاقات والإعلام الأمني <https://www.moi.gov.kw/main/sections/security-media>"
                  },
                  {
                    "line": 41,
                    "text": "[image: Correctional Facilities] https://www.moi.gov.kw/main/images/assets/correctional-facilities/icon-correctional-facilities.svg"
                  },
                  {
                    "line": 42,
                    "text": "<https://eservices2.moi.gov.kw/Correctional-Facilities.nsf/Main?OpenForm&LangID=1> الإداره العامة للمؤسسات الإصلاحية"
                  },
                  {
                    "line": 43,
                    "text": "<https://eservices2.moi.gov.kw/Correctional-Facilities.nsf/Main?OpenForm&LangID=1>"
                  },
                  {
                    "line": 44,
                    "text": "[image: Security Systems] https://www.moi.gov.kw/main/images/assets/security-systems/ico-security-systems.svg <https://www.moi.gov.kw/main/sections/security-systems> الادارة العامة"
                  },
                  {
                    "line": 45,
                    "text": "للأنظمة الأمنية <https://www.moi.gov.kw/main/sections/security-systems>"
                  },
                  {
                    "line": 46,
                    "text": "[image: Training] https://www.moi.gov.kw/main/images/assets/national-security/ico-nat-security.svg <https://www.moi.gov.kw/main/sections/national-security> كلية الأمن الوطني"
                  },
                  {
                    "line": 47,
                    "text": "<https://www.moi.gov.kw/main/sections/national-security>"
                  },
                  {
                    "line": 48,
                    "text": "[image: Administrative Affairs Dept.] https://www.moi.gov.kw/main/images/assets/research-studies/ico-research.svg <https://nat2.moi.gov.kw/GDSRC.nsf> الإدارة العامة لمركز البحوث"
                  },
                  {
                    "line": 49,
                    "text": "والدراسات <https://nat2.moi.gov.kw/GDSRC.nsf>"
                  },
                  {
                    "line": 50,
                    "text": "[image: Administrative Affairs Dept.] https://www.moi.gov.kw/main/images/assets/human-resources/ico-hr.svg <https://www.moi.gov.kw/main/sections/human-resources> الإدارة العامة"
                  },
                  {
                    "line": 51,
                    "text": "للشئون الإدارية <https://www.moi.gov.kw/main/sections/human-resources>"
                  },
                  {
                    "line": 52,
                    "text": "الإصدارات الإلكترونية <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 53,
                    "text": "المجلة الإلكترونية <https://www.moi.gov.kw/main/emagazine> أرشيـف الأخبار <https://www.moi.gov.kw/main/news/archive>"
                  },
                  {
                    "line": 54,
                    "text": "التحقق من الوثائق <https://eservices.moi.gov.kw:45314/verify/qrcode>"
                  },
                  {
                    "line": 55,
                    "text": "يهمنا رايك <https://eservices1.moi.gov.kw/moicus.nsf/moicus?openform&LangID=1>"
                  },
                  {
                    "line": 56,
                    "text": "أرقام الطوارئ <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 57,
                    "text": "منصة المواعيد <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 58,
                    "text": "منصة 'متى' <https://meta.e.gov.kw/> حجز موعد البصمة البيومترية للخليجيين <https://nat2.moi.gov.kw/MOIBioEnrol.nsf/initRequest?OpenForm&LangID=1> حجز مواعيد جوازات السفر المؤقتة"
                  },
                  {
                    "line": 59,
                    "text": "والوثائق <https://nat1.moi.gov.kw/MOIeTPAp.nsf/Request?OpenForm&LangID=1>"
                  },
                  {
                    "line": 60,
                    "text": "English"
                  },
                  {
                    "line": 61,
                    "text": "استمع <https://app-na.readspeaker.com/cgi-bin/rsent?customerid=56&lang=ar_ar&voice=Amir&readclass=content-main>"
                  },
                  {
                    "line": 62,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/logo-residence.svg الادارة العامة لشؤون الإقامة <https://www.moi.gov.kw/main/eservices/residence>"
                  },
                  {
                    "line": 63,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ico-payment.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 64,
                    "text": "دفع الرسوم <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 65,
                    "text": "رسوم التأشيرة <https://www.moi.gov.kw/main/eservices/residence/visa-fees>"
                  },
                  {
                    "line": 66,
                    "text": "رسوم غرامات الهجرة <https://www.moi.gov.kw/main/eservices/residence/fines-enquiry>"
                  },
                  {
                    "line": 67,
                    "text": "رسوم تذاكر المبعدين <https://www.moi.gov.kw/main/eservices/residence/pay-deportation-ticket>"
                  },
                  {
                    "line": 68,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-companies.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 69,
                    "text": "الخدمات الالكترونية للشركات <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 70,
                    "text": "تسجيل الشركات <https://eservices6.moi.gov.kw/RegOrg.nsf/Request?OpenForm&LangId=1>"
                  },
                  {
                    "line": 71,
                    "text": "منصة الخدمات <https://eres.moi.gov.kw/companies?culture=ar>"
                  },
                  {
                    "line": 72,
                    "text": "استعلام عن حالة طلب تسجيل الشركات <https://eservices6.moi.gov.kw/RegOrg.nsf/RequestStatus?openForm&LangID=1>"
                  },
                  {
                    "line": 73,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-individual.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 74,
                    "text": "الخدمات الالكترونية للافراد <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 75,
                    "text": "منصة الخدمات الإلكترونية <https://eres.moi.gov.kw/individual?culture=ar>"
                  },
                  {
                    "line": 76,
                    "text": "استعلام عن حالة التأشيرة <https://kuwaitvisa.moi.gov.kw>"
                  },
                  {
                    "line": 77,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-government.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 78,
                    "text": "الخدمات الالكترونية للحكومة <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 79,
                    "text": "تجديد إقامة الحكومة <https://eres.moi.gov.kw/government?culture=ar>"
                  },
                  {
                    "line": 80,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-procedures.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 81,
                    "text": "التأشيرة السياحية الالكترونية <https://kuwaitvisa.moi.gov.kw>"
                  },
                  {
                    "line": 82,
                    "text": "تقديم طلب تأشيرة السياحية <https://kuwaitvisa.moi.gov.kw>"
                  },
                  {
                    "line": 83,
                    "text": "استعلام عن حالة التأشيرة <https://rnt.moi.gov.kw/esrv/VisaStat.do?lang=arb#mobSec>"
                  },
                  {
                    "line": 84,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-enquire.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 85,
                    "text": "استعلام عن <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"
                  },
                  {
                    "line": 86,
                    "text": "تعديل الاسم اللاتيني <https://eservices2.moi.gov.kw/DataUpdate.nsf/RequestStatus?OpenForm&LangId=1&apt=LN>"
                  },
                  {
                    "line": 87,
                    "text": "نقل معلومات الجواز <https://eservices2.moi.gov.kw/DataUpdate.nsf/RequestStatus?OpenForm&LangId=1&apt=PD>"
                  },
                  {
                    "line": 88,
                    "text": "جاهزية نتيجة الفحص الطبي <https://www.moi.gov.kw/main/eservices/residence/health-check-status>"
                  },
                  {
                    "line": 89,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ico-eform.svg <https://www.moi.gov.kw/main/eservices/residence/services>"
                  },
                  {
                    "line": 90,
                    "text": "النماذج الإلكترونية <https://www.moi.gov.kw/main/eservices/residence/services>"
                  },
                  {
                    "line": 91,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-procedures.svg <https://www.moi.gov.kw/main/content/docs/residence/residency-rules-957.pdf>"
                  },
                  {
                    "line": 92,
                    "text": "Ministerial Decree on the Regulation of the Residence Law قرار وزارى <https://www.moi.gov.kw/main/content/docs/residence/residency-rules-957.pdf>"
                  },
                  {
                    "line": 93,
                    "text": "نقل الكفالة من الإقامة الحكومية )مادة 17( الى بالقطاع الاهلي )المادة 18("
                  },
                  {
                    "line": 94,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ico-horizontal-bar.svg"
                  },
                  {
                    "line": 95,
                    "text": "1. نموذج طلب نقل الإقامة المعد لذلك . 2. كتاب من الجهة الحكومية بالموافقة على نقل الكفالة مبينا به تاريخ انتهاء الخدمة . 3. عدد ) 2 ( صورة شخصية خلفية زرقاء قياس 6x4 . 4. جواز"
                  },
                  {
                    "line": 96,
                    "text": "السفر الاصلي وصورة عنه . 5. إذن العمل الصادر من وزارة الشئون الاجتماعية و العمل او من واقع الحاسب الآلي . 6. صحيفة الحالة الجنائية . 7. شهادة الضمان الصحي . 8. جواز سفر المشمولين"
                  },
                  {
                    "line": 97,
                    "text": "بكفالة الموظف وبطاقاتهم المدنية . 9. البطاقة المدنية الأصلية . 10. اعتماد التوقيع ساري المفعول وصورة عنه . 11. صورة هوية المندوب ."
                  },
                  {
                    "line": 98,
                    "text": "تنزيل الملف <https://www.moi.gov.kw/main/content/docs/residence/residence.pdf>"
                  },
                  {
                    "line": 99,
                    "text": "السابق <javascript:history.go(-1);>"
                  },
                  {
                    "line": 100,
                    "text": "أرقام الطوارئ"
                  },
                  {
                    "line": 101,
                    "text": "×"
                  },
                  {
                    "line": 102,
                    "text": "الشرطة، الإسعاف و قوة الإطفاء"
                  },
                  {
                    "line": 103,
                    "text": "112"
                  },
                  {
                    "line": 104,
                    "text": "الدفاع المدني"
                  },
                  {
                    "line": 105,
                    "text": "1804000"
                  },
                  {
                    "line": 106,
                    "text": "إدارة الجرائم الإلكترونية"
                  },
                  {
                    "line": 107,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 108,
                    "text": "97283939 <https://wa.me/+96597283939>"
                  },
                  {
                    "line": 109,
                    "text": "إدارة العامة لحماية الأحداث"
                  },
                  {
                    "line": 110,
                    "text": "25589535"
                  },
                  {
                    "line": 111,
                    "text": "97283636 [image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 112,
                    "text": "الإدارة العامة لمكافحة المخدرات"
                  },
                  {
                    "line": 113,
                    "text": "1884141"
                  },
                  {
                    "line": 114,
                    "text": "الإدارة العامة لخفر السواحل"
                  },
                  {
                    "line": 115,
                    "text": "1880888"
                  },
                  {
                    "line": 116,
                    "text": "الإدارة العامة للمرور"
                  },
                  {
                    "line": 117,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 118,
                    "text": "99324092 <https://wa.me/+96599324092>"
                  },
                  {
                    "line": 119,
                    "text": "الإدارة العامة للرقابة والتفتيش"
                  },
                  {
                    "line": 120,
                    "text": "25200334"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "All retained body text is extracted, including navigation. Links are not fetched sources. Layout, scripts and graphical content are not represented."
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "cachePoint": {
          "type": "default",
          "ttl": "5m"
        }
      }
    ]
  }
]
```

### Attempt outcome

```json
{
  "number": 3,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 20197,
    "output_tokens": 121,
    "total_tokens": 20318,
    "provider_total_tokens": 20318,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13886,
    "cache_write_input_tokens": 6310
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0082864950001067
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "toolUse": {
            "input": {
              "document_id": "KW-MOI-TRANSFER-17-18",
              "page": 1,
              "start_line": 121,
              "max_lines": 10
            },
            "name": "read_document",
            "toolUseId": "tooluse_c1w1gJEe2szlOh66jsG2zw",
            "type": "tool_use"
          }
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "tool_use",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 6310,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13886,
    "cacheReadInputTokens": 13886,
    "cacheWriteInputTokenCount": 6310,
    "cacheWriteInputTokens": 6310,
    "inputTokens": 1,
    "outputTokens": 121,
    "serverToolUsage": {},
    "totalTokens": 20318
  },
  "metrics": {
    "latencyMs": 1566
  }
}
```

## API call 4

[Full submitted request](api_calls/004.request.json) · [Native provider response](api_calls/004.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
  }
}
```

### New input messages

5 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "KW-MOI-TRANSFER-17-18",
            "page": 1,
            "start_line": 121,
            "max_lines": 10
          },
          "name": "read_document",
          "toolUseId": "tooluse_c1w1gJEe2szlOh66jsG2zw",
          "type": "tool_use"
        }
      }
    ],
    "role": "assistant"
  },
  {
    "role": "user",
    "content": [
      {
        "toolResult": {
          "toolUseId": "tooluse_c1w1gJEe2szlOh66jsG2zw",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "KW-MOI-TRANSFER-17-18",
                  "title": "تحويل الإقامة من القطاع الحكومي إلى القطاع الأهلي",
                  "url": "https://www.moi.gov.kw/main/eservices/residence/procedures/38",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-05T00:19:55.217256+00:00",
                  "sha256": "d9f233bea21e29964970f5e1bd10e89b0b87021b12902560fbe7abae9270edf8",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    130
                  ]
                },
                "page": 1,
                "total_lines": 130,
                "start_line": 121,
                "end_line": 130,
                "next_line": null,
                "lines": [
                  {
                    "line": 121,
                    "text": "الإدارة العامة لشؤون الإقامة"
                  },
                  {
                    "line": 122,
                    "text": "25582960"
                  },
                  {
                    "line": 123,
                    "text": "25582961"
                  },
                  {
                    "line": 124,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 125,
                    "text": "97288200 <https://wa.me/+96597288200>"
                  },
                  {
                    "line": 126,
                    "text": "97288211 <https://wa.me/+96597288211>"
                  },
                  {
                    "line": 127,
                    "text": "إدارة حماية الآداب العامة ومكافحة الإتجار بالأشخاص"
                  },
                  {
                    "line": 128,
                    "text": "25589648"
                  },
                  {
                    "line": 129,
                    "text": "25589655"
                  },
                  {
                    "line": 130,
                    "text": "25589696"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "All retained body text is extracted, including navigation. Links are not fetched sources. Layout, scripts and graphical content are not represented."
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "cachePoint": {
          "type": "default",
          "ttl": "5m"
        }
      }
    ]
  }
]
```

### Attempt outcome

```json
{
  "number": 4,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 20847,
    "output_tokens": 120,
    "total_tokens": 20967,
    "provider_total_tokens": 20967,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20196,
    "cache_write_input_tokens": 650
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9218701790000523
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "toolUse": {
            "input": {
              "document_id": "KW-MOI-RESIDENCE-FORM",
              "max_lines": 120,
              "page": 1,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_fHesAitXkTGIv3bSbEzRIX",
            "type": "tool_use"
          }
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "tool_use",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 650,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20196,
    "cacheReadInputTokens": 20196,
    "cacheWriteInputTokenCount": 650,
    "cacheWriteInputTokens": 650,
    "inputTokens": 1,
    "outputTokens": 120,
    "serverToolUsage": {},
    "totalTokens": 20967
  },
  "metrics": {
    "latencyMs": 1405
  }
}
```

## API call 5

[Full submitted request](api_calls/005.request.json) · [Native provider response](api_calls/005.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
  }
}
```

### New input messages

7 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "KW-MOI-RESIDENCE-FORM",
            "max_lines": 120,
            "page": 1,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_fHesAitXkTGIv3bSbEzRIX",
          "type": "tool_use"
        }
      }
    ],
    "role": "assistant"
  },
  {
    "role": "user",
    "content": [
      {
        "toolResult": {
          "toolUseId": "tooluse_fHesAitXkTGIv3bSbEzRIX",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "KW-MOI-RESIDENCE-FORM",
                  "title": "نموذج طلب — شؤون الإقامة",
                  "url": "https://www.moi.gov.kw/main/content/docs/residence/residence.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T00:20:39.352148+00:00",
                  "sha256": "9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 2,
                  "page_line_counts": [
                    289,
                    109
                  ]
                },
                "page": 1,
                "total_lines": 289,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "دولة الكویت"
                  },
                  {
                    "line": 2,
                    "text": "نموذج"
                  },
                  {
                    "line": 3,
                    "text": "طلب"
                  },
                  {
                    "line": 4,
                    "text": "وزارة الداخلیة"
                  },
                  {
                    "line": 5,
                    "text": "الإدارة العامة لشؤون الإقامة"
                  },
                  {
                    "line": 6,
                    "text": "الرقم المدني تاریخ المیلاد"
                  },
                  {
                    "line": 7,
                    "text": "رقم المرجع"
                  },
                  {
                    "line": 8,
                    "text": "الجنس مكان المیلاد"
                  },
                  {
                    "line": 9,
                    "text": "الإسم الكامل"
                  },
                  {
                    "line": 10,
                    "text": "Full Name"
                  },
                  {
                    "line": 11,
                    "text": "رقم جواز السفر"
                  },
                  {
                    "line": 12,
                    "text": "نوع الجواز"
                  },
                  {
                    "line": 13,
                    "text": "تاریخ إصدار جواز السفر تاریخ إنتھاء الجواز"
                  },
                  {
                    "line": 14,
                    "text": "الجنسیة"
                  },
                  {
                    "line": 15,
                    "text": "المھنة العلاقة بالكفیل"
                  },
                  {
                    "line": 16,
                    "text": "العائل- بیانات صاحب العمل"
                  },
                  {
                    "line": 17,
                    "text": "الرقم المدني رقم المرجع / الشخصیة الإعتباریة"
                  },
                  {
                    "line": 18,
                    "text": "الإسم – الجھة الحكومیة – الشركة"
                  },
                  {
                    "line": 19,
                    "text": "الإیمیل"
                  },
                  {
                    "line": 20,
                    "text": "الرقم الآلي للعنوان"
                  },
                  {
                    "line": 21,
                    "text": "الجنسیة"
                  },
                  {
                    "line": 22,
                    "text": "المھنة"
                  },
                  {
                    "line": 23,
                    "text": "الراتب"
                  },
                  {
                    "line": 24,
                    "text": "المحافظة"
                  },
                  {
                    "line": 25,
                    "text": "المنطقة"
                  },
                  {
                    "line": 26,
                    "text": "المبنى الھاتف"
                  },
                  {
                    "line": 27,
                    "text": "إقرار وتعھد"
                  },
                  {
                    "line": 28,
                    "text": "•"
                  },
                  {
                    "line": 29,
                    "text": "•"
                  },
                  {
                    "line": 30,
                    "text": "•"
                  },
                  {
                    "line": 31,
                    "text": ".................................."
                  },
                  {
                    "line": 32,
                    "text": "................................."
                  },
                  {
                    "line": 33,
                    "text": "Certificate precedents and decent health certificate prove to"
                  },
                  {
                    "line": 34,
                    "text": "be free of precedents and improper health otherwise return"
                  },
                  {
                    "line": 35,
                    "text": "him to his country at my expense."
                  },
                  {
                    "line": 36,
                    "text": "•"
                  },
                  {
                    "line": 37,
                    "text": "بیانات المتنازل"
                  },
                  {
                    "line": 38,
                    "text": "الرقم"
                  },
                  {
                    "line": 39,
                    "text": "المدني"
                  },
                  {
                    "line": 40,
                    "text": "التوقیع"
                  },
                  {
                    "line": 41,
                    "text": "والختم"
                  },
                  {
                    "line": 42,
                    "text": "الإسم – الجھة الحكومیة – الشركة"
                  },
                  {
                    "line": 43,
                    "text": "..................... : موظف الإستقبال............................."
                  },
                  {
                    "line": 44,
                    "text": ".......................................................... : التوقیع"
                  },
                  {
                    "line": 45,
                    "text": "..."
                  },
                  {
                    "line": 46,
                    "text": "الختم"
                  },
                  {
                    "line": 47,
                    "text": ": ..............................................................."
                  },
                  {
                    "line": 48,
                    "text": ": الملاحظات"
                  },
                  {
                    "line": 49,
                    "text": "بیانات القادم / المقیم"
                  },
                  {
                    "line": 50,
                    "text": "Declaration and Undertaking"
                  },
                  {
                    "line": 51,
                    "text": "Data declared in this application is correct and that I abide"
                  },
                  {
                    "line": 52,
                    "text": "by the policies and provisions of the law .a"
                  },
                  {
                    "line": 53,
                    "text": "assume full responsibility for the employee during his stay"
                  },
                  {
                    "line": 54,
                    "text": "and will return him to his home country on my own"
                  },
                  {
                    "line": 55,
                    "text": "upon expiration or termination of his residency"
                  },
                  {
                    "line": 56,
                    "text": "on the back of the entry visa form .a"
                  },
                  {
                    "line": 57,
                    "text": "إسم وتوقیع مقدم الطلب                     ختم صاحب العمل"
                  },
                  {
                    "line": 58,
                    "text": "•"
                  },
                  {
                    "line": 59,
                    "text": "• •"
                  },
                  {
                    "line": 60,
                    "text": "................................."
                  },
                  {
                    "line": 61,
                    "text": "................................."
                  },
                  {
                    "line": 62,
                    "text": "الشارع"
                  },
                  {
                    "line": 63,
                    "text": "القطعة"
                  },
                  {
                    "line": 64,
                    "text": "المھنة"
                  },
                  {
                    "line": 65,
                    "text": "سمة"
                  },
                  {
                    "line": 66,
                    "text": "دخول"
                  },
                  {
                    "line": 67,
                    "text": "إقامة إذن"
                  },
                  {
                    "line": 68,
                    "text": "غیاب"
                  },
                  {
                    "line": 69,
                    "text": "إن البیانات المدرجة بھذا الطلب صحیحة وألتزم بتنفیذ ما جاء"
                  },
                  {
                    "line": 70,
                    "text": "أعیده إلى بلده الأصلي على نفقتي الخاصة عند إنتھاء / إنھاء"
                  },
                  {
                    "line": 71,
                    "text": ". إقامتھ"
                  },
                  {
                    "line": 72,
                    "text": "أنھ غیر مطلوب وخال من السوابق وإذا ثبت بعد دخولھ غیر"
                  },
                  {
                    "line": 73,
                    "text": "ذلك أو ثبت بأنھ غیرلائق صحیاً, ألتزم بإعادتھ على نفقتي"
                  },
                  {
                    "line": 74,
                    "text": ".الخاصة إلى بلده"
                  },
                  {
                    "line": 75,
                    "text": "أن ألتزم بقانون إقامة الأجانب واللوائح التنفیذیة لھ والتعلیمات"
                  },
                  {
                    "line": 76,
                    "text": ".الصادرة المبینة خلف سمة الدخول"
                  },
                  {
                    "line": 77,
                    "text": "•"
                  },
                  {
                    "line": 78,
                    "text": "•"
                  },
                  {
                    "line": 79,
                    "text": "•To abide by the residency laws and regulations mentioned!"
                  },
                  {
                    "line": 80,
                    "text": ".بأحكام القانون"
                  },
                  {
                    "line": 81,
                    "text": "أتعھد بأنھ یعمل لدي ومسؤول عنھ أثناء مدة إقامتھ وأتعھد بأن   expense. .a"
                  },
                  {
                    "line": 82,
                    "text": "."
                  },
                  {
                    "line": 83,
                    "text": "I"
                  },
                  {
                    "line": 84,
                    "text": "The employee has a clean criminal record with no  violations"
                  },
                  {
                    "line": 85,
                    "text": "against him and is in good health , I shall  return him to his"
                  },
                  {
                    "line": 86,
                    "text": "home country at my own expense if the above is discovered"
                  },
                  {
                    "line": 87,
                    "text": "not to be true . a a"
                  },
                  {
                    "line": 88,
                    "text": "• •"
                  },
                  {
                    "line": 89,
                    "text": "• •"
                  },
                  {
                    "line": 90,
                    "text": "•"
                  },
                  {
                    "line": 91,
                    "text": "•"
                  },
                  {
                    "line": 92,
                    "text": "Signature of Applicant           Employer Seal"
                  },
                  {
                    "line": 93,
                    "text": "ةديدج تانايب ةعابطل لوقحلا حسمل طغضإ"
                  },
                  {
                    "line": 94,
                    "text": "--- - هظفاحملا مسا رتخإ---"
                  },
                  {
                    "line": 95,
                    "text": "--نلا رتخإ -وع ---"
                  },
                  {
                    "line": 96,
                    "text": "--نلا رتخإ -وع ---"
                  },
                  {
                    "line": 97,
                    "text": "--نلا رتخإ -وع ---"
                  },
                  {
                    "line": 98,
                    "text": "--جإلا عون رتخإ -راء ---"
                  },
                  {
                    "line": 99,
                    "text": "---  رتخإ---"
                  },
                  {
                    "line": 100,
                    "text": "--- - ةقالعلا لخدأ /رتخإ---"
                  },
                  {
                    "line": 101,
                    "text": "---يسنجلا لخدأ /رتخإ ة ---"
                  },
                  {
                    "line": 102,
                    "text": "---يسنجلا لخدأ /رتخإ ة ---"
                  },
                  {
                    "line": 103,
                    "text": "---فاحملا رتخإ ظة ---"
                  },
                  {
                    "line": 104,
                    "text": "--- - ةقطنملا لخدأ / رتخإ---"
                  },
                  {
                    "line": 105,
                    "text": "All PDF widgets in stored page order; values are defaults, not applicant data. Widget keys are page:number, not field names (names may repeat)."
                  },
                  {
                    "line": 106,
                    "text": "{\"widget_key\": \"1:1\", \"field_name\": \"Button4\", \"field_type\": \"Button\", \"field_value\": \"\", \"field_flags\": 65536, \"rect\": [19.396900177001953, 0.0, 130.6699981689453,"
                  },
                  {
                    "line": 107,
                    "text": "159.41900634765625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 108,
                    "text": "{\"widget_key\": \"1:2\", \"field_name\": \"Clear\", \"field_type\": \"Button\", \"field_value\": \"\", \"field_flags\": 268500992, \"rect\": [152.41900634765625, 4.54595947265625, 456.2380065917969,"
                  },
                  {
                    "line": 109,
                    "text": "24.54595947265625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 110,
                    "text": "{\"widget_key\": \"1:3\", \"field_name\": \"--- اختار اسم المحافظه ---\", \"field_type\": \"ComboBox\", \"field_value\": \"--- إختر اسم المحافظه ---\", \"field_flags\": 272760832, \"rect\":"
                  },
                  {
                    "line": 111,
                    "text": "[153.89100646972656, 27.64398193359375, 394.21600341796875, 47.22601318359375], \"choice_values\": [\"--- إختر اسم المحافظه ---\", \"العاصمة\", \"حولي\", \"الفروانية\", \"مبارك الكبير\","
                  },
                  {
                    "line": 112,
                    "text": "\"الأحمدي\", \"الجهراء\"], \"button_states\": null}"
                  },
                  {
                    "line": 113,
                    "text": "{\"widget_key\": \"1:4\", \"field_name\": \"Button41111\", \"field_type\": \"Button\", \"field_value\": \"\", \"field_flags\": 65537, \"rect\": [198.48899841308594, 45.9639892578125,"
                  },
                  {
                    "line": 114,
                    "text": "228.24400329589844, 76.93096923828125], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 115,
                    "text": "{\"widget_key\": \"1:5\", \"field_name\": \"Button411\", \"field_type\": \"Button\", \"field_value\": \"\", \"field_flags\": 65537, \"rect\": [279.3890075683594, 45.34600830078125, 309.1449890136719,"
                  },
                  {
                    "line": 116,
                    "text": "76.31298828125], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 117,
                    "text": "{\"widget_key\": \"1:6\", \"field_name\": \"Group1\", \"field_type\": \"RadioButton\", \"field_value\": \"Off\", \"field_flags\": 49152, \"rect\": [164.35499572753906, 52.18798828125,"
                  },
                  {
                    "line": 118,
                    "text": "182.35499572753906, 70.04595947265625], \"choice_values\": [\"\", \"\", \"\"], \"button_states\": {\"normal\": [\"2\", \"Off\"], \"down\": [\"2\", \"Off\"]}}"
                  },
                  {
                    "line": 119,
                    "text": "{\"widget_key\": \"1:7\", \"field_name\": \"Group1\", \"field_type\": \"RadioButton\", \"field_value\": \"Off\", \"field_flags\": 49152, \"rect\": [245.6739959716797, 52.18798828125,"
                  },
                  {
                    "line": 120,
                    "text": "263.67401123046875, 70.04595947265625], \"choice_values\": [\"\", \"\", \"\"], \"button_states\": {\"normal\": [\"1\", \"Off\"], \"down\": [\"1\", \"Off\"]}}"
                  }
                ],
                "extraction_method": "complete_pdf_text_and_widgets",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text."
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "cachePoint": {
          "type": "default",
          "ttl": "5m"
        }
      }
    ]
  }
]
```

### Attempt outcome

```json
{
  "number": 5,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 24289,
    "output_tokens": 120,
    "total_tokens": 24409,
    "provider_total_tokens": 24409,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20846,
    "cache_write_input_tokens": 3442
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1272382579999203
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "toolUse": {
            "input": {
              "document_id": "KW-MOI-RESIDENCE-FORM",
              "max_lines": 120,
              "page": 1,
              "start_line": 121
            },
            "name": "read_document",
            "toolUseId": "tooluse_QST8kxrsoDskVXIWBLdbVK",
            "type": "tool_use"
          }
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "tool_use",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 3442,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20846,
    "cacheReadInputTokens": 20846,
    "cacheWriteInputTokenCount": 3442,
    "cacheWriteInputTokens": 3442,
    "inputTokens": 1,
    "outputTokens": 120,
    "serverToolUsage": {},
    "totalTokens": 24409
  },
  "metrics": {
    "latencyMs": 1554
  }
}
```

## API call 6

[Full submitted request](api_calls/006.request.json) · [Native provider response](api_calls/006.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
  }
}
```

### New input messages

9 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "KW-MOI-RESIDENCE-FORM",
            "max_lines": 120,
            "page": 1,
            "start_line": 121
          },
          "name": "read_document",
          "toolUseId": "tooluse_QST8kxrsoDskVXIWBLdbVK",
          "type": "tool_use"
        }
      }
    ],
    "role": "assistant"
  },
  {
    "role": "user",
    "content": [
      {
        "toolResult": {
          "toolUseId": "tooluse_QST8kxrsoDskVXIWBLdbVK",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "KW-MOI-RESIDENCE-FORM",
                  "title": "نموذج طلب — شؤون الإقامة",
                  "url": "https://www.moi.gov.kw/main/content/docs/residence/residence.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T00:20:39.352148+00:00",
                  "sha256": "9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 2,
                  "page_line_counts": [
                    289,
                    109
                  ]
                },
                "page": 1,
                "total_lines": 289,
                "start_line": 121,
                "end_line": 240,
                "next_line": 241,
                "lines": [
                  {
                    "line": 121,
                    "text": "{\"widget_key\": \"1:8\", \"field_name\": \"Group1\", \"field_type\": \"RadioButton\", \"field_value\": \"Off\", \"field_flags\": 49152, \"rect\": [327.572998046875, 52.10101318359375,"
                  },
                  {
                    "line": 122,
                    "text": "345.572998046875, 70.10101318359375], \"choice_values\": [\"\", \"\", \"\"], \"button_states\": {\"normal\": [\"0\", \"Off\"], \"down\": [\"0\", \"Off\"]}}"
                  },
                  {
                    "line": 123,
                    "text": "{\"widget_key\": \"1:9\", \"field_name\": \"Button4111\", \"field_type\": \"Button\", \"field_value\": \"\", \"field_flags\": 65537, \"rect\": [360.9070129394531, 46.58099365234375, 390.6619873046875,"
                  },
                  {
                    "line": 124,
                    "text": "77.5479736328125], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 125,
                    "text": "{\"widget_key\": \"1:10\", \"field_name\": \"11234\", \"field_type\": \"Button\", \"field_value\": \"\", \"field_flags\": 65536, \"rect\": [409.6940002441406, 55.844970703125, 439.45001220703125,"
                  },
                  {
                    "line": 126,
                    "text": "86.81097412109375], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 127,
                    "text": "{\"widget_key\": \"1:11\", \"field_name\": \"EntrType\", \"field_type\": \"ComboBox\", \"field_value\": \"  --- إختر النوع ---\", \"field_flags\": 272760832, \"rect\": [316.42999267578125,"
                  },
                  {
                    "line": 128,
                    "text": "75.7760009765625, 394.0780029296875, 94.52398681640625], \"choice_values\": [\"  --- إختر النوع ---\", \" عمالة منزلية\", \" عمل أهلي\", \" عمل بالحكومة\", \" إلتحاق بعائل\", \" للعلاج\", \""
                  },
                  {
                    "line": 129,
                    "text": "للدراسة\", \" للسياحة\", \" للمرور\", \" زيارة عائلية\", \" زيارة تجارية\", \" زياره حكومية\", \" زيارة لعقود حكومية\", \" زيارة لسفارة\", \" سمة عودة\", \" سمة عودة عدة سفرات\", \" عودة عدة سفرات"
                  },
                  {
                    "line": 130,
                    "text": "لسائق\", \" نشاط تجاري\", \" سائقي مركبات نقل\"], \"button_states\": null}"
                  },
                  {
                    "line": 131,
                    "text": "{\"widget_key\": \"1:12\", \"field_name\": \"restype\", \"field_type\": \"ComboBox\", \"field_value\": \"  --- إختر النوع ---\", \"field_flags\": 272760832, \"rect\": [235.56900024414062,"
                  },
                  {
                    "line": 132,
                    "text": "75.8079833984375, 313.7829895019531, 94.5169677734375], \"choice_values\": [\"  --- إختر النوع ---\", \" 1 إشعار مغادرة\", \" 14 مؤقتة\", \" 17 حكومة\", \" 18 عمل أهلي\", \" 19 شريك\", \" 20"
                  },
                  {
                    "line": 133,
                    "text": "عمالة منزلية\", \" 22 إلتحاق بعائل\", \" 23 دراسة\", \" 24 كفيل نفسه\"], \"button_states\": null}"
                  },
                  {
                    "line": 134,
                    "text": "{\"widget_key\": \"1:13\", \"field_name\": \"Absance\", \"field_type\": \"ComboBox\", \"field_value\": \"  --- إختر النوع ---\", \"field_flags\": 272760832, \"rect\": [154.16000366210938,"
                  },
                  {
                    "line": 135,
                    "text": "75.77996826171875, 232.70199584960938, 94.48895263671875], \"choice_values\": [\"  --- إختر النوع ---\", \" للدراسة\", \" للعلاج\", \" مرافق رب عمل\", \" حالات أخرى\"], \"button_states\": null}"
                  },
                  {
                    "line": 136,
                    "text": "{\"widget_key\": \"1:14\", \"field_name\": \"Dropdown1\", \"field_type\": \"ComboBox\", \"field_value\": \"  --- إختر نوع الإجراء ---\", \"field_flags\": 273285120, \"rect\": [154.09300231933594,"
                  },
                  {
                    "line": 137,
                    "text": "96.8079833984375, 394.1780090332031, 115.18896484375], \"choice_values\": [\"  --- إختر نوع الإجراء ---\", \"إصدار\", \"إضافة\", \"إلغاء\", \"تجديد\", \"تعديل بيانات\", \"حذف\", \"نقل كفالة\", \"نقل"
                  },
                  {
                    "line": 138,
                    "text": "معلومات\"], \"button_states\": null}"
                  },
                  {
                    "line": 139,
                    "text": "{\"widget_key\": \"1:15\", \"field_name\": \"Button4\", \"field_type\": \"Button\", \"field_value\": \"\", \"field_flags\": 65536, \"rect\": [20.291000366210938, 139.41900634765625,"
                  },
                  {
                    "line": 140,
                    "text": "131.56399536132812, 298.8380126953125], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 141,
                    "text": "{\"widget_key\": \"1:16\", \"field_name\": \"Button412\", \"field_type\": \"Button\", \"field_value\": \"\", \"field_flags\": 65536, \"rect\": [262.7149963378906, 140.45001220703125,"
                  },
                  {
                    "line": 142,
                    "text": "373.9880065917969, 159.06597900390625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 143,
                    "text": "{\"widget_key\": \"1:17\", \"field_name\": \"CID\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 12582912, \"rect\": [285.8330078125, 163.35595703125, 456.4840087890625,"
                  },
                  {
                    "line": 144,
                    "text": "181.72796630859375], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 145,
                    "text": "{\"widget_key\": \"1:18\", \"field_name\": \"DOB\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 4194304, \"rect\": [134.0019989013672, 163.35595703125, 220.58200073242188,"
                  },
                  {
                    "line": 146,
                    "text": "181.71600341796875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 147,
                    "text": "{\"widget_key\": \"1:19\", \"field_name\": \"Ref\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 12582912, \"rect\": [379.114990234375, 183.843994140625, 456.5820007324219,"
                  },
                  {
                    "line": 148,
                    "text": "201.60498046875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 149,
                    "text": "{\"widget_key\": \"1:20\", \"field_name\": \"Sex1\", \"field_type\": \"ComboBox\", \"field_value\": \"--- إختر ---\", \"field_flags\": 272760832, \"rect\": [285.8179931640625, 183.68701171875,"
                  },
                  {
                    "line": 150,
                    "text": "341.093994140625, 201.447998046875], \"choice_values\": [\"--- إختر ---\", \"ذكر\", \"أنثى\"], \"button_states\": null}"
                  },
                  {
                    "line": 151,
                    "text": "{\"widget_key\": \"1:21\", \"field_name\": \"Place\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 272629760, \"rect\": [134.0590057373047, 183.677978515625, 220.61500549316406,"
                  },
                  {
                    "line": 152,
                    "text": "201.46600341796875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 153,
                    "text": "{\"widget_key\": \"1:22\", \"field_name\": \"Arabic name\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 272629760, \"rect\": [133.8939971923828, 203.54498291015625,"
                  },
                  {
                    "line": 154,
                    "text": "456.50201416015625, 221.98297119140625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 155,
                    "text": "{\"widget_key\": \"1:23\", \"field_name\": \"Full Name\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 4194304, \"rect\": [220.41700744628906, 224.1319580078125, 570.468994140625,"
                  },
                  {
                    "line": 156,
                    "text": "242.48199462890625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 157,
                    "text": "{\"widget_key\": \"1:24\", \"field_name\": \"Pass No\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [333.61199951171875, 244.072998046875, 456.5459899902344,"
                  },
                  {
                    "line": 158,
                    "text": "260.85198974609375], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 159,
                    "text": "{\"widget_key\": \"1:25\", \"field_name\": \"Pass Type\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 272629760, \"rect\": [134.07200622558594, 244.0780029296875,"
                  },
                  {
                    "line": 160,
                    "text": "284.15899658203125, 261.29296875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 161,
                    "text": "{\"widget_key\": \"1:26\", \"field_name\": \"Issue date\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [378.3599853515625, 262.8189697265625, 456.39300537109375,"
                  },
                  {
                    "line": 162,
                    "text": "281.2130126953125], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 163,
                    "text": "{\"widget_key\": \"1:27\", \"field_name\": \"Exp date\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [134.0070037841797, 263.45599365234375, 283.9849853515625,"
                  },
                  {
                    "line": 164,
                    "text": "281.761962890625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 165,
                    "text": "{\"widget_key\": \"1:28\", \"field_name\": \"Occupation1\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [134.50999450683594, 283.74700927734375,"
                  },
                  {
                    "line": 166,
                    "text": "228.76400756835938, 300.8380126953125], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 167,
                    "text": "{\"widget_key\": \"1:29\", \"field_name\": \"Relation\", \"field_type\": \"ComboBox\", \"field_value\": \"--- إختر/ أدخل العلاقة ---\", \"field_flags\": 273547264, \"rect\": [257.0190124511719,"
                  },
                  {
                    "line": 168,
                    "text": "283.41900634765625, 363.27398681640625, 300.80096435546875], \"choice_values\": [\"--- إختر/ أدخل العلاقة ---\", \"إبن إبن إخت الزوجة - 229\", \"إبن إبن الأخ - 201\", \"إبن إبن الإخت -"
                  },
                  {
                    "line": 169,
                    "text": "165\", \"إبن إبن العم - 239\", \"إبن إبنة أخ الزوجة - 238\", \"إبن إبنة الإخت - 133\", \"إبن إبنة الإخت - 226\", \"إبن إبنة الخالة - 247\", \"إبن أخ الزوجة - 141\", \"إبن إخت الزوج - 175\", \"إبن"
                  },
                  {
                    "line": 170,
                    "text": "إخت الزوجة - 139\", \"إبن الأخ - 107\", \"إبن الأخ من الأم - 217\", \"إبن الأخت - 109\", \"إبن الإخت من الأم - 210\", \"إبن الخال - 111\", \"إبن الخالة - 129\", \"إبن الزوج - 168\", \"إبن الزوجة -"
                  },
                  {
                    "line": 171,
                    "text": "136\", \"إبن الزوجة الثانية - 203\", \"إبن العم - 116\", \"إبن العمة - 118\", \"إبن بنت أخ الوالد - 219\", \"إبن بنت أخ الوالدة - 223\", \"إبن بنت إخت الزوجة - 177\", \"إبن بنت الأخ - 172\", \"إبن"
                  },
                  {
                    "line": 172,
                    "text": "بنت الزوجة - 237\", \"إبن خال الزوجة - 204\", \"إبن خالة الزوجة - 143\", \"إبن زوج إخت الزوجة - 191\", \"إبن زوج إخت الزوجة - 195\", \"إبن شقيق الزوج - 225\", \"إبنة إبن الأخ - 180\", \"إبنة"
                  },
                  {
                    "line": 173,
                    "text": "إبنة أخ الزوجة - 242\", \"إبنة إبنة الإخت - 158\", \"إبنة إبنة الزوج - 213\", \"إبنة إبنة عم الزوجة - 207\", \"إبنة أخ الزوجة - 142\", \"إبنة إخت الزوجة - 140\", \"إبنة الأخ - 108\", \"إبنة"
                  },
                  {
                    "line": 174,
                    "text": "الأخت - 110\", \"إبنة الحفيد - 215\", \"إبنة الخال - 112\", \"إبنة الخالة - 130\", \"إبنة الزوج - 214\", \"إبنة الزوجة - 150\", \"إبنة العم - 117\", \"إبنة العمة - 119\", \"إبنة خال الزوجة - 206\","
                  },
                  {
                    "line": 175,
                    "text": "\"إبنة خالة الزوجة - 144\", \"إبنة زوج الإخت - 230\", \"إبنة شقيق الزوج - 224\", \"أخ الزوجة من الأم - 167\", \"أخ زوج الإخت - 193\", \"إخت الزوجة من الأم - 179\", \"أرملة الأب - 121\", \"الإبن -"
                  },
                  {
                    "line": 176,
                    "text": "102\", \"الإبنة - 103\", \"الأخ (الشقيق) - 3\", \"الأخ (شقيق من الأم) - 6\", \"الأخ(شقيق من الأب) - 8\", \"الإخت (الشقيقة) - 4\", \"الإخت (شقيقة من الأم) - 7\", \"الإخت(شقيقة من الأب) - 9\","
                  },
                  {
                    "line": 177,
                    "text": "\"الجد - 104\", \"الجدة - 105\", \"الحفيد - 106\", \"الخال - 10\", \"الخالة - 12\", \"الخالة من الأم - 186\", \"الزوج - 101\", \"الزوجة - 100\", \"الزوجة الثانية - 202\", \"العم - 11\", \"العمة - 13\","
                  },
                  {
                    "line": 178,
                    "text": "\"الوالد (الأب) - 1\", \"الوالدة (الأم) - 2\", \"أم الزوج - 148\", \"أم زوج الإبنة - 194\", \"أم زوجة الإبن - 154\", \"بنت إبن إخت الزوجة - 228\", \"بنت إبن الإخت - 218\", \"بنت إبن العم - 241\","
                  },
                  {
                    "line": 179,
                    "text": "\"بنت إبنة الأخ - 232\", \"بنت إخت الزوج - 208\", \"بنت الأخ من الأم - 178\", \"بنت الإخت من الأم - 197\", \"بنت الزوج - 155\", \"بنت بنت إخت الزوجة - 235\", \"بنت بنت الخال - 199\", \"بنت بنت"
                  },
                  {
                    "line": 180,
                    "text": "العم - 188\", \"بنت بنت العمة - 209\", \"بنت بنت خالة الزوجة - 211\", \"بنت خالة الزوج - 216\", \"بنت زوجة الأخ - 200\", \"بنت عم الزوجة - 189\", \"بنت عمة الزوجة - 184\", \"جد الزوجة - 169\","
                  },
                  {
                    "line": 181,
                    "text": "\"جدة الزوجة - 174\", \"حفيد الزوجة - 181\", \"حفيدة الزوجة - 153\", \"خال الزوجة - 134\", \"خالة الزوج - 231\", \"خالة الزوجة - 135\", \"رجل دين - 249\", \"زوج إبن إخت الزوجة - 205\", \"زوج إبن"
                  },
                  {
                    "line": 182,
                    "text": "الخالة - 176\", \"زوج إبنة أخ الزوجة - 240\", \"زوج إبنة الإخت - 132\", \"زوج إبنة الخال - 163\", \"زوج إبنة الخالة - 171\", \"زوج إبنة الزوجة - 244\", \"زوج إبنة العم - 161\", \"زوج إخت الزوج -"
                  },
                  {
                    "line": 183,
                    "text": "212\", \"زوج إخت الزوجة - 131\", \"زوج الإبنة - 113\", \"زوج الأخت - 14\", \"زوج الإخت من الأم - 182\", \"زوج الأم - 115\", \"زوج الخالة - 234\", \"زوج أم الزوجة - 233\", \"زوج بنت أخ الوالد -"
                  },
                  {
                    "line": 184,
                    "text": "221\", \"زوج بنت أخ الوالدة - 222\", \"زوج بنت إخت الزوجة - 236\", \"زوج بنت الأخ - 173\", \"زوج بنت الإخت من الأم - 196\", \"زوجة إبن إخت الزوجة - 227\", \"زوجة إبن أخو الزوجة - 248\", \"زوجة"
                  },
                  {
                    "line": 185,
                    "text": "إبن الأخ - 164\", \"زوجة إبن الإخت - 157\", \"زوجة إبن الخال - 162\", \"زوجة إبن الزوج - 187\", \"زوجة إبن الزوجة - 185\", \"زوجة إبن العم - 160\", \"زوجة أخ الزوج - 190\", \"زوجة أخ الزوجة -"
                  },
                  {
                    "line": 186,
                    "text": "159\", \"زوجة الأب - 120\", \"زوجة الإبن - 114\", \"زوجة الأخ - 128\", \"زوجة الأخ من الأم - 183\", \"زوجة الأخ من الأم - 192\", \"زوجة الخال - 137\", \"زوجة العم - 156\", \"زوجة الوالد - 145\","
                  },
                  {
                    "line": 187,
                    "text": "\"زوجة شقيق الزوج - 220\", \"زوجة عم الزوجة - 245\", \"زوجة والد الزوجة - 166\", \"شقيق الزوج - 152\", \"شقيق الزوجة - 124\", \"شقيقة الزوج - 151\", \"شقيقة الزوجة - 125\", \"صديق - 122\", \"عامل"
                  },
                  {
                    "line": 188,
                    "text": "منزلي - 138\", \"عم الزوجة - 246\", \"عمة الزوج - 170\", \"عمة الزوجة - 243\", \"غير محددة - 123\", \"والد الزوج - 149\", \"والد الزوجة - 126\", \"والد زوجة الأخ - 198\", \"والد زوجة الوالد -"
                  },
                  {
                    "line": 189,
                    "text": "147\", \"والدة الزوجة - 127\", \"والدة زوجة الوالد - 146\", \"ولي الأمر - 5\"], \"button_states\": null}"
                  },
                  {
                    "line": 190,
                    "text": "{\"widget_key\": \"1:30\", \"field_name\": \"Button4123\", \"field_type\": \"Button\", \"field_value\": \"\", \"field_flags\": 65536, \"rect\": [256.5400085449219, 304.10400390625, 367.81298828125,"
                  },
                  {
                    "line": 191,
                    "text": "322.718994140625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 192,
                    "text": "{\"widget_key\": \"1:31\", \"field_name\": \"Nationality\", \"field_type\": \"ComboBox\", \"field_value\": \" --- إختر/ أدخل الجنسية ---\", \"field_flags\": 273547264, \"rect\": [415.87701416015625,"
                  },
                  {
                    "line": 193,
                    "text": "283.29998779296875, 522.197021484375, 300.886962890625], \"choice_values\": [\" --- إختر/ أدخل الجنسية ---\", \" الأرجنتين - 105\", \"أثيوبيا - 192\", \"أذربيجان - 204\", \"أرتيريا - 68\","
                  },
                  {
                    "line": 194,
                    "text": "\"أرمينيا - 196\", \"أسبانيا - 87\", \"إستراليا - 173\", \"إستونيا - 208\", \"أفريقيا الوسطى - 29\", \"أفغانستان - 144\", \"الأراضي الجنوبية الفرنسية-293\", \"الأردن - 6\", \"الأكوادور - 112\","
                  },
                  {
                    "line": 195,
                    "text": "\"ألبانيا - 94\", \"البرازيل - 109\", \"البرتغال - 84\", \"البوسنة والهرسك - 202\", \"الجزائر - 15\", \"الجزر الأمريكية الصغيرة النائية-288\", \"الدانمارك - 72\", \"الدومينيكان - 137\", \"السلفادور"
                  },
                  {
                    "line": 196,
                    "text": "- 131\", \"السنغال - 51\", \"السودان - 12\", \"السويد - 89\", \"الشيشان - 229\", \"الصحراء الأسبانية - 58\", \"الصومال - 3\", \"الصين الشعبية - 156\", \"العراق - 8\", \"الفاتيكان - 93\", \"الفليبين -"
                  },
                  {
                    "line": 197,
                    "text": "165\", \"الكاميرون - 28\", \"الكونغو الديمقراطية - 67\", \"ألمانيا - 90\", \"المغرب - 16\", \"المكسيك - 138\", \"المملكة المتحدة - 88\", \"النرويج - 83\", \"النمسا - 91\", \"النيبال - 163\", \"النيجر"
                  },
                  {
                    "line": 198,
                    "text": "- 47\", \"الهند - 152\", \"الولايات الماكرونية المتحدة-254\", \"الولايات المتحدة - 143\", \"اليابان - 155\", \"اليمن - 23\", \"اليونان - 92\", \"أندورا - 69\", \"إندونيسيا - 153\", \"أنغولا - 25\","
                  },
                  {
                    "line": 199,
                    "text": "\"أورغواي - 120\", \"أوغندا - 60\", \"أوكرانيا - 197\", \"إيران - 154\", \"إيرلندا - 76\", \"أيسلاندا - 77\", \"إيطاليا - 78\", \"بارغواي - 117 \", \"باكستان - 164\", \"بلجيكا - 70\", \"بلغاريا - 95\","
                  },
                  {
                    "line": 200,
                    "text": "\"بنجلاديش - 145\", \"بنما - 122\", \"بنين - 30\", \"بوتان - 146\", \"بوتسوانا - 26\", \"بورتوريكو - 140\", \"بوركينا فاصو - 63\", \"بوروندي - 27\", \"بوروني - 147\", \"بولندا - 97\", \"بوليفيا - 108\","
                  },
                  {
                    "line": 201,
                    "text": "\"بيتكيرن - 267\", \"بيرو - 118\", \"تايلاند - 170\", \"تايوان - 169\", \"تركيا - 171\", \"ترينداد وتوباغو - 119\", \"تشاد - 56\", \"تشيلي - 110\", \"تنزانيا - 55\", \"توجو - 59\", \"توكيلاو - 270\","
                  },
                  {
                    "line": 202,
                    "text": "\"تونس - 14\", \"جامايكا - 136\", \"جزر الأروبا - 106\", \"جزر الأنتيل الهولندية - 290\", \"جزر الباهاما - 125\", \"جزر العاج - 193\", \"جزر الكاج فردس - 38\", \"جزر المارشال - 256\", \"جزر"
                  },
                  {
                    "line": 203,
                    "text": "المالديف - 160\", \"جزر باربادوس  - 107\", \"جزر بيرمودا - 127\", \"جزر تيمور - 166\", \"جزر سيشيل - 52\", \"جزر فالكلاند - 113\", \"جزر فيرجن الأمريكية - 272\", \"جزر فيرجن البريطانية 271\","
                  },
                  {
                    "line": 204,
                    "text": "\"جزر كوراكاو - 121\", \"جزر كوك - 174\", \"جزر مارتينيك - 124\", \"جزر ماريانا الشمالية - 280\", \"جزر موريشيوس - 44\", \"جزيرة الآند - 291\", \"جزيرة بوفية - 285\", \"جزيرة كريسميس - 284\","
                  },
                  {
                    "line": 205,
                    "text": "\"جزيرة مان - 277\", \"جمهورية القمر المتحدة - 65\", \"جمهورية الكونغو - 258\", \"جمهورية بالو - 341\", \"جمهورية جزر الرأس الأخضر-236\", \"جمهورية جزر مارشال - 244\", \"جمهورية شمال قبرص"
                  },
                  {
                    "line": 206,
                    "text": "التركية - 259\", \"جمهورية كيريباتي - 245\", \"جمهورية ناورو - 345\", \"جمهورية هنغاريا - 104\", \"جنوب أفريقيا - 57\", \"جواز السلطة الفلسطينية - 251\", \"جورجيا - 213\", \"جورجيا الجنوبية وجزر"
                  },
                  {
                    "line": 207,
                    "text": "ساندويتش-289\", \"جيبوتي - 22\", \"جيرسي - 278\", \"داغستان - 227\", \"داهومي - 225\", \"دولة ليبيا - 13\", \"دومينيكا - 294\", \"رواندا - 50\", \"روسيا - 183\", \"روسيا البيضاء - 102 \", \"رومانيا -"
                  },
                  {
                    "line": 208,
                    "text": "98\", \"رينيون - 268\", \"ريونيون - 268\", \"زامبيا - 62\", \"زاميبيا - 64\", \"زائير - 61\", \"زيمبابوي - 49\", \"ساحل العاج - 36\", \"ساموا - 252\", \"سان بيار وميكولون - 266\", \"سان مارينو - 85\","
                  },
                  {
                    "line": 209,
                    "text": "\"سانت بارتليمي - 287\", \"سانت فنسنت وجزر غرينادين-335\", \"سانت كريستوفر ونيفنز - 217\", \"سانت لوسيا - 126\", \"سانت مارتن الفرنسية - 279\", \"سانت هيلانا - 141\", \"ساوتومي وبرنسيب - 346\","
                  },
                  {
                    "line": 210,
                    "text": "\"سفالبارد وجان مايان - 269\", \"سلطنة بروناي دار السلام - 342\", \"سلوفاكيا - 201\", \"سلوفينيا - 198\", \"سنغافوره - 168\", \"سوازيلاند - 54\", \"سوريا - 10\", \"سورينام - 142\", \"سويسرا - 86\","
                  },
                  {
                    "line": 211,
                    "text": "\"سيراليون - 53\", \"سيكيم - 167\", \"سيلان - سيريلانكا - 149\", \"صربيا - 232\", \"طاجيكستان - 210\", \"عفار وعيسى - 24\", \"غابون - 32\", \"غامبيا - 185\", \"غانا - 33\", \"غرب ساموا - 176\","
                  },
                  {
                    "line": 212,
                    "text": "\"غرينادا - 115\", \"غرينلاند - 275\", \"غواتيمالا - 133\", \"غواديلوب - 132\", \"غوام - 274\", \"غويانا - 116\", \"غيانا الفرنسية - 114\", \"غينيا - 34\", \"غينيا الإستوائية - 66\", \"غينيا الجديدة"
                  },
                  {
                    "line": 213,
                    "text": "- 239\", \"غينيا بيساو - 35\", \"فانواتو - 228\", \"فرنسا - 74\", \"فلسطين - 4\", \"فلسطيني/العراق - 188\", \"فلسطيني/اليمن - 191\", \"فلسطيني/سوريا - 189\", \"فلسطيني/لبنان - 190\", \"فلسطيني/مصر -"
                  },
                  {
                    "line": 214,
                    "text": "187\", \"فنزويلا - 123\", \"فنلندا - 73\", \"فورموزا - 150\", \"فيتنام - 172\", \"فيجي - 177\", \"فينسنت - 230\", \"قبرص - 71\", \"قيرغيزستان - 207\", \"كازاخستان - 206\", \"كرواتيا - 100\", \"كمبوديا -"
                  },
                  {
                    "line": 215,
                    "text": "148\", \"كندا - 128\", \"كوبا - 130\", \"كوريا - 20\", \"كوريا الديمقراطية - 231\", \"كوستاريكا - 129\", \"كوسوفو - 247\", \"كولومبيا - 111\", \"كينيا - 37\", \"لاتفيا - 101\", \"لاوس - 158\", \"لبنان -"
                  },
                  {
                    "line": 216,
                    "text": "11\", \"لتوانيا - 99\", \"لوكسمبرغ - 79\", \"ليبيريا - 39\", \"ليختنشتاين - 182\", \"ليسوتو - 40\", \"ليكتنزتايس - 80 \", \"مالاوي - 42\", \"مالطا - 81\", \"مالي - 43\", \"ماليزيا - 161\", \"مدغشقر -"
                  },
                  {
                    "line": 217,
                    "text": "41\", \"مصر - 7\", \"مقدونيا - 199\", \"مكاو - 159\", \"منغوليا - 162\", \"موريتانيا - 5\", \"موزامبيق - 45\", \"مولدوفا - 209\", \"موناكو - 82\", \"مونتسيرات - 292\", \"مونتينيغرو - 260\", \"ميانمار -"
                  },
                  {
                    "line": 218,
                    "text": "179\", \"ناميبيا - 46\", \"نايو - 264\", \"نيجيريا - 48\", \"نيكاراغوا - 139\", \"نيوزيلاندا - 175\", \"نيوكاليدونيا - 263\", \"هاييتي - 134\", \"هندوراس - 135\", \"هوت ريفر - 255\", \"هولندا - 75\","
                  },
                  {
                    "line": 219,
                    "text": "\"هونج كونج - 151\", \"يوغسلافيا - 96\"], \"button_states\": null}"
                  },
                  {
                    "line": 220,
                    "text": "{\"widget_key\": \"1:32\", \"field_name\": \"CID-2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 4194304, \"rect\": [286.1520080566406, 324.41998291015625, 522.3560180664062,"
                  },
                  {
                    "line": 221,
                    "text": "339.68096923828125], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 222,
                    "text": "{\"widget_key\": \"1:33\", \"field_name\": \"Ref-2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 12582912, \"rect\": [19.09819984436035, 324.427001953125, 135.2469940185547,"
                  },
                  {
                    "line": 223,
                    "text": "339.7979736328125], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 224,
                    "text": "{\"widget_key\": \"1:34\", \"field_name\": \"Comp Name\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 272629760, \"rect\": [19.114200592041016, 341.9079895019531,"
                  },
                  {
                    "line": 225,
                    "text": "411.7659912109375, 357.093994140625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 226,
                    "text": "{\"widget_key\": \"1:35\", \"field_name\": \"Email\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 4194304, \"rect\": [285.8080139160156, 359.13397216796875, 522.10498046875,"
                  },
                  {
                    "line": 227,
                    "text": "375.3609924316406], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 228,
                    "text": "{\"widget_key\": \"1:36\", \"field_name\": \"CID-building\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [19.13409996032715, 359.02099609375, 177.91000366210938,"
                  },
                  {
                    "line": 229,
                    "text": "374.79998779296875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 230,
                    "text": "{\"widget_key\": \"1:37\", \"field_name\": \"Nationality 1\", \"field_type\": \"ComboBox\", \"field_value\": \" --- إختر/ أدخل الجنسية ---\", \"field_flags\": 273547264, \"rect\": [413.82598876953125,"
                  },
                  {
                    "line": 231,
                    "text": "377.1999816894531, 522.14697265625, 392.93499755859375], \"choice_values\": [\" --- إختر/ أدخل الجنسية ---\", \" الأرجنتين - 105\", \"أثيوبيا - 192\", \"أذربيجان - 204\", \"أرتيريا - 68\","
                  },
                  {
                    "line": 232,
                    "text": "\"أرمينيا - 196\", \"أسبانيا - 87\", \"إستراليا - 173\", \"إستونيا - 208\", \"أفريقيا الوسطى - 29\", \"أفغانستان - 144\", \"الأراضي الجنوبية الفرنسية-293\", \"الأردن - 6\", \"الأكوادور - 112\","
                  },
                  {
                    "line": 233,
                    "text": "\"الإمارات العربية المتحدة - 21\", \"ألبانيا - 94\", \"البحرين - 17\", \"البرازيل - 109\", \"البرتغال - 84\", \"البوسنة والهرسك - 202\", \"الجزائر - 15\", \"الجزر الأمريكية الصغيرة النائية-288\","
                  },
                  {
                    "line": 234,
                    "text": "\"الدانمارك - 72\", \"الدومينيكان - 137\", \"السلفادور - 131\", \"السنغال - 51\", \"السودان - 12\", \"السويد - 89\", \"الشيشان - 229\", \"الصحراء الأسبانية - 58\", \"الصومال - 3\", \"الصين الشعبية -"
                  },
                  {
                    "line": 235,
                    "text": "156\", \"العراق - 8\", \"الفاتيكان - 93\", \"الفليبين - 165\", \"الكاميرون - 28\", \"الكونغو الديمقراطية - 67\", \"الكويت - 1\", \"ألمانيا - 90\", \"المغرب - 16\", \"المكسيك - 138\", \"المملكة العربية"
                  },
                  {
                    "line": 236,
                    "text": "السعودية - 9\", \"المملكة المتحدة - 88\", \"النرويج - 83\", \"النمسا - 91\", \"النيبال - 163\", \"النيجر - 47\", \"الهند - 152\", \"الولايات الماكرونية المتحدة-254\", \"الولايات المتحدة - 143\","
                  },
                  {
                    "line": 237,
                    "text": "\"اليابان - 155\", \"اليمن - 23\", \"اليونان - 92\", \"أندورا - 69\", \"إندونيسيا - 153\", \"أنغولا - 25\", \"أورغواي - 120\", \"أوغندا - 60\", \"أوكرانيا - 197\", \"إيران - 154\", \"إيرلندا - 76\","
                  },
                  {
                    "line": 238,
                    "text": "\"أيسلاندا - 77\", \"إيطاليا - 78\", \"بارغواي - 117 \", \"باكستان - 164\", \"بلجيكا - 70\", \"بلغاريا - 95\", \"بنجلاديش - 145\", \"بنما - 122\", \"بنين - 30\", \"بوتان - 146\", \"بوتسوانا - 26\","
                  },
                  {
                    "line": 239,
                    "text": "\"بورتوريكو - 140\", \"بوركينا فاصو - 63\", \"بوروندي - 27\", \"بوروني - 147\", \"بولندا - 97\", \"بوليفيا - 108\", \"بيتكيرن - 267\", \"بيرو - 118\", \"تايلاند - 170\", \"تايوان - 169\", \"تركيا -"
                  },
                  {
                    "line": 240,
                    "text": "171\", \"ترينداد وتوباغو - 119\", \"تشاد - 56\", \"تشيلي - 110\", \"تنزانيا - 55\", \"توجو - 59\", \"توكيلاو - 270\", \"تونس - 14\", \"جامايكا - 136\", \"جزر الأروبا - 106\", \"جزر الأنتيل الهولندية -"
                  }
                ],
                "extraction_method": "complete_pdf_text_and_widgets",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text."
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "cachePoint": {
          "type": "default",
          "ttl": "5m"
        }
      }
    ]
  }
]
```

### Attempt outcome

```json
{
  "number": 6,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 36372,
    "output_tokens": 120,
    "total_tokens": 36492,
    "provider_total_tokens": 36492,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 24288,
    "cache_write_input_tokens": 12083
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1487111060000643
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "toolUse": {
            "input": {
              "document_id": "KW-MOI-RESIDENCE-FORM",
              "max_lines": 49,
              "page": 1,
              "start_line": 241
            },
            "name": "read_document",
            "toolUseId": "tooluse_kpmO5Rq2mNEVqJVhqPns8r",
            "type": "tool_use"
          }
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "tool_use",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 12083,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 24288,
    "cacheReadInputTokens": 24288,
    "cacheWriteInputTokenCount": 12083,
    "cacheWriteInputTokens": 12083,
    "inputTokens": 1,
    "outputTokens": 120,
    "serverToolUsage": {},
    "totalTokens": 36492
  },
  "metrics": {
    "latencyMs": 1600
  }
}
```

## API call 7

[Full submitted request](api_calls/007.request.json) · [Native provider response](api_calls/007.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
  }
}
```

### New input messages

11 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "KW-MOI-RESIDENCE-FORM",
            "max_lines": 49,
            "page": 1,
            "start_line": 241
          },
          "name": "read_document",
          "toolUseId": "tooluse_kpmO5Rq2mNEVqJVhqPns8r",
          "type": "tool_use"
        }
      }
    ],
    "role": "assistant"
  },
  {
    "role": "user",
    "content": [
      {
        "toolResult": {
          "toolUseId": "tooluse_kpmO5Rq2mNEVqJVhqPns8r",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "KW-MOI-RESIDENCE-FORM",
                  "title": "نموذج طلب — شؤون الإقامة",
                  "url": "https://www.moi.gov.kw/main/content/docs/residence/residence.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T00:20:39.352148+00:00",
                  "sha256": "9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 2,
                  "page_line_counts": [
                    289,
                    109
                  ]
                },
                "page": 1,
                "total_lines": 289,
                "start_line": 241,
                "end_line": 289,
                "next_line": null,
                "lines": [
                  {
                    "line": 241,
                    "text": "290\", \"جزر الباهاما - 125\", \"جزر العاج - 193\", \"جزر الكاج فردس - 38\", \"جزر المارشال - 256\", \"جزر المالديف - 160\", \"جزر باربادوس  - 107\", \"جزر بيرمودا - 127\", \"جزر تيمور - 166\","
                  },
                  {
                    "line": 242,
                    "text": "\"جزر سيشيل - 52\", \"جزر فالكلاند - 113\", \"جزر فيرجن الأمريكية - 272\", \"جزر فيرجن البريطانية 271\", \"جزر كوراكاو - 121\", \"جزر كوك - 174\", \"جزر مارتينيك - 124\", \"جزر ماريانا الشمالية -"
                  },
                  {
                    "line": 243,
                    "text": "280\", \"جزر موريشيوس - 44\", \"جزيرة الآند - 291\", \"جزيرة بوفية - 285\", \"جزيرة كريسميس - 284\", \"جزيرة مان - 277\", \"جمهورية القمر المتحدة - 65\", \"جمهورية الكونغو - 258\", \"جمهورية بالو"
                  },
                  {
                    "line": 244,
                    "text": "- 341\", \"جمهورية جزر الرأس الأخضر-236\", \"جمهورية جزر مارشال - 244\", \"جمهورية شمال قبرص التركية - 259\", \"جمهورية كيريباتي - 245\", \"جمهورية ناورو - 345\", \"جمهورية هنغاريا - 104\","
                  },
                  {
                    "line": 245,
                    "text": "\"جنوب أفريقيا - 57\", \"جواز السلطة الفلسطينية - 251\", \"جورجيا - 213\", \"جورجيا الجنوبية وجزر ساندويتش-289\", \"جيبوتي - 22\", \"جيرسي - 278\", \"داغستان - 227\", \"داهومي - 225\", \"دولة ليبيا"
                  },
                  {
                    "line": 246,
                    "text": "- 13\", \"دومينيكا - 294\", \"رواندا - 50\", \"روسيا - 183\", \"روسيا البيضاء - 102 \", \"رومانيا - 98\", \"رينيون - 268\", \"ريونيون - 268\", \"زامبيا - 62\", \"زاميبيا - 64\", \"زائير - 61\","
                  },
                  {
                    "line": 247,
                    "text": "\"زيمبابوي - 49\", \"ساحل العاج - 36\", \"ساموا - 252\", \"سان بيار وميكولون - 266\", \"سان مارينو - 85\", \"سانت بارتليمي - 287\", \"سانت فنسنت وجزر غرينادين-335\", \"سانت كريستوفر ونيفنز -"
                  },
                  {
                    "line": 248,
                    "text": "217\", \"سانت لوسيا - 126\", \"سانت مارتن الفرنسية - 279\", \"سانت هيلانا - 141\", \"ساوتومي وبرنسيب - 346\", \"سفالبارد وجان مايان - 269\", \"سلطنة بروناي دار السلام - 342\", \"سلطنة عمان -"
                  },
                  {
                    "line": 249,
                    "text": "19\", \"سلوفاكيا - 201\", \"سلوفينيا - 198\", \"سنغافوره - 168\", \"سوازيلاند - 54\", \"سوريا - 10\", \"سورينام - 142\", \"سويسرا - 86\", \"سيراليون - 53\", \"سيكيم - 167\", \"سيلان - سيريلانكا -"
                  },
                  {
                    "line": 250,
                    "text": "149\", \"صربيا - 232\", \"طاجيكستان - 210\", \"عفار وعيسى - 24\", \"غابون - 32\", \"غامبيا - 185\", \"غانا - 33\", \"غرب ساموا - 176\", \"غرينادا - 115\", \"غرينلاند - 275\", \"غواتيمالا - 133\","
                  },
                  {
                    "line": 251,
                    "text": "\"غواديلوب - 132\", \"غوام - 274\", \"غويانا - 116\", \"غيانا الفرنسية - 114\", \"غينيا - 34\", \"غينيا الإستوائية - 66\", \"غينيا الجديدة - 239\", \"غينيا بيساو - 35\", \"فانواتو - 228\", \"فرنسا -"
                  },
                  {
                    "line": 252,
                    "text": "74\", \"فلسطين - 4\", \"فلسطيني/العراق - 188\", \"فلسطيني/اليمن - 191\", \"فلسطيني/سوريا - 189\", \"فلسطيني/لبنان - 190\", \"فلسطيني/مصر - 187\", \"فنزويلا - 123\", \"فنلندا - 73\", \"فورموزا -"
                  },
                  {
                    "line": 253,
                    "text": "150\", \"فيتنام - 172\", \"فيجي - 177\", \"فينسنت - 230\", \"قبرص - 71\", \"قطر - 18\", \"قيرغيزستان - 207\", \"كازاخستان - 206\", \"كرواتيا - 100\", \"كمبوديا - 148\", \"كندا - 128\", \"كوبا - 130\","
                  },
                  {
                    "line": 254,
                    "text": "\"كوريا - 20\", \"كوريا الديمقراطية - 231\", \"كوستاريكا - 129\", \"كوسوفو - 247\", \"كولومبيا - 111\", \"كينيا - 37\", \"لاتفيا - 101\", \"لاوس - 158\", \"لبنان - 11\", \"لتوانيا - 99\", \"لوكسمبرغ -"
                  },
                  {
                    "line": 255,
                    "text": "79\", \"ليبيريا - 39\", \"ليختنشتاين - 182\", \"ليسوتو - 40\", \"ليكتنزتايس - 80 \", \"مالاوي - 42\", \"مالطا - 81\", \"مالي - 43\", \"ماليزيا - 161\", \"مدغشقر - 41\", \"مصر - 7\", \"مقدونيا - 199\","
                  },
                  {
                    "line": 256,
                    "text": "\"مكاو - 159\", \"منغوليا - 162\", \"موريتانيا - 5\", \"موزامبيق - 45\", \"مولدوفا - 209\", \"موناكو - 82\", \"مونتسيرات - 292\", \"مونتينيغرو - 260\", \"ميانمار - 179\", \"ناميبيا - 46\", \"نايو -"
                  },
                  {
                    "line": 257,
                    "text": "264\", \"نيجيريا - 48\", \"نيكاراغوا - 139\", \"نيوزيلاندا - 175\", \"نيوكاليدونيا - 263\", \"هاييتي - 134\", \"هندوراس - 135\", \"هوت ريفر - 255\", \"هولندا - 75\", \"هونج كونج - 151\", \"يوغسلافيا -"
                  },
                  {
                    "line": 258,
                    "text": "96\"], \"button_states\": null}"
                  },
                  {
                    "line": 259,
                    "text": "{\"widget_key\": \"1:38\", \"field_name\": \"Occupation2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [286.4729919433594, 377.072998046875,"
                  },
                  {
                    "line": 260,
                    "text": "388.3630065917969, 392.5269775390625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 261,
                    "text": "{\"widget_key\": \"1:39\", \"field_name\": \"salary\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [179.79800415039062, 377.0309753417969, 220.3090057373047,"
                  },
                  {
                    "line": 262,
                    "text": "392.7779846191406], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 263,
                    "text": "{\"widget_key\": \"1:40\", \"field_name\": \"Dropdown2\", \"field_type\": \"ComboBox\", \"field_value\": \" --- إختر المحافظة ---\", \"field_flags\": 272760832, \"rect\": [19.90920066833496,"
                  },
                  {
                    "line": 264,
                    "text": "377.0539855957031, 135.51800537109375, 392.5749816894531], \"choice_values\": [\" --- إختر المحافظة ---\", \"محافظة العاصمة\", \"محافطة حولي\", \"محافطة الفروانية\", \"محافطة مبارك الكبير\","
                  },
                  {
                    "line": 265,
                    "text": "\"محافطة الأحمدي\", \"محافطة الجهراء\"], \"button_states\": null}"
                  },
                  {
                    "line": 266,
                    "text": "{\"widget_key\": \"1:41\", \"field_name\": \"Dropdown3\", \"field_type\": \"ComboBox\", \"field_value\": \"--- إختر / أدخل المنطقة ---\", \"field_flags\": 273547264, \"rect\": [413.54901123046875,"
                  },
                  {
                    "line": 267,
                    "text": "394.5419921875, 522.0460205078125, 410.0479736328125], \"choice_values\": [\"--- إختر / أدخل المنطقة ---\", \"أبرق خيطان\", \"أبوالحصانية\", \"أبوحليفة\", \"اشبيلية\", \"الأحمدي\", \"الأندلس\","
                  },
                  {
                    "line": 268,
                    "text": "\"البدع\", \"الجابرية\", \"الجليعة\", \"الجهراء\", \"الجهراء الجديدة\", \"الجهراء الصناعية\", \"الخالدية\", \"الخيران\", \"الخيران السكنية\", \"الدسمة\", \"الدوحة\", \"الرابية\", \"الرحاب\", \"الرقة\","
                  },
                  {
                    "line": 269,
                    "text": "\"الرقعي\", \"الرميثية\", \"الروضة\", \"الروضتين\", \"الري\", \"الري الصناعي\", \"الزهراء\", \"الزور\", \"السالمي\", \"السالمية\", \"السرة\", \"السلام\", \"الشامية\", \"الشدادية\", \"الشرق\", \"الشريط الساحلي\","
                  },
                  {
                    "line": 270,
                    "text": "\"الشعب\", \"الشعب البحري\", \"الشعيبة\", \"الشهداء\", \"الشويخ السكنية\", \"الشويخ الصناعية\", \"الصالحية\", \"الصباحية\", \"الصبية\", \"الصديق\", \"الصليبخات\", \"الصليبية\", \"الصليبية الصناعية\","
                  },
                  {
                    "line": 271,
                    "text": "\"الضباعية\", \"الضجيج\", \"الظهر\", \"العارضية\", \"العبدلي\", \"العدان\", \"العديلية\", \"العقيلة\", \"العمرية\", \"العيون\", \"الفحيحيل\", \"الفردوس \", \"الفروانية\", \"الفنطاس\", \"الفنيطيس\", \"الفيحاء\","
                  },
                  {
                    "line": 272,
                    "text": "\"القادسية\", \"القبلة\", \"القرين\", \"القصر\", \"القصور\", \"القيروان\", \"المرقاب\", \"المسايل\", \"المسيلة\", \"المنصورية\", \"المنقف\", \"المهبولة\", \"النزهة\", \"النسيم\", \"النعيم\", \"النقرة\", \"النهضة\","
                  },
                  {
                    "line": 273,
                    "text": "\"النويصيب\", \"الواحة\", \"الوفرة\", \"اليرموك\", \"أمغرة الصناعية\", \"بنيد القار\", \"بيان\", \"تيماء\", \"جابر الأحمد\", \"جزيرة فيلكا\", \"جليب الشيوخ\", \"حطين\", \"حولي\", \"خيطان\", \"خيطان الجديدة\","
                  },
                  {
                    "line": 274,
                    "text": "\"دسمان\", \"سعد العبدالله\", \"سلوى\", \"شاليهات الجليعة\", \"شاليهات الخيران\", \"شاليهات الدوحه\", \"شاليهات الزور\", \"شاليهات الضباعية\", \"شاليهات بنيدر\", \"شاليهات بنيدر \", \"شاليهات ميناء"
                  },
                  {
                    "line": 275,
                    "text": "عبدالله\", \"شرق الصليبيخات\", \"شمال غرب الصليبيخات\", \"صباح الأحمد\", \"صباح الأحمد البحرية\", \"صبحان الصناعية\", \"ضاحية جابر العلي\", \"ضاحية صباح السالم\", \"ضاحية صباح الناصر\", \"ضاحية"
                  },
                  {
                    "line": 276,
                    "text": "عبدالله السالم\", \"ضاحية عبدالله المبارك\", \"ضاحية على صباح السالم\", \"علي صباح السالم\", \"غرب الفنيطيس\", \"غرب المسيلة\", \"غرناطة\", \"فهد الأحمد\", \"قرطبة\", \"كبد\", \"كيفان\", \"مبارك"
                  },
                  {
                    "line": 277,
                    "text": "العبدالله\", \"مبارك الكبير\", \"مشرف\", \"ميدان حولي\", \"ميناء الدوحة\", \"ميناء عبدالله\", \"هدية\"], \"button_states\": null}"
                  },
                  {
                    "line": 278,
                    "text": "{\"widget_key\": \"1:42\", \"field_name\": \"Block\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 268435456, \"rect\": [347.4989929199219, 394.60498046875, 388.89300537109375,"
                  },
                  {
                    "line": 279,
                    "text": "409.99798583984375], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 280,
                    "text": "{\"widget_key\": \"1:43\", \"field_name\": \"Street\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 268435456, \"rect\": [222.68800354003906, 394.7419738769531, 318.2619934082031,"
                  },
                  {
                    "line": 281,
                    "text": "409.697998046875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 282,
                    "text": "{\"widget_key\": \"1:44\", \"field_name\": \"Building\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [137.13299560546875, 394.8509826660156, 177.9929962158203,"
                  },
                  {
                    "line": 283,
                    "text": "410.052978515625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 284,
                    "text": "{\"widget_key\": \"1:45\", \"field_name\": \"Tel\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 4194304, \"rect\": [19.145299911499023, 394.5489807128906, 100.06199645996094,"
                  },
                  {
                    "line": 285,
                    "text": "409.7229919433594], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 286,
                    "text": "{\"widget_key\": \"1:46\", \"field_name\": \"cid-old\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 12582912, \"rect\": [179.91400146484375, 659.657958984375, 510.14300537109375,"
                  },
                  {
                    "line": 287,
                    "text": "675.7869873046875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 288,
                    "text": "{\"widget_key\": \"1:47\", \"field_name\": \"Text1124456\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 268435456, \"rect\": [179.7100067138672, 677.4619750976562,"
                  },
                  {
                    "line": 289,
                    "text": "411.6289978027344, 693.323974609375], \"choice_values\": null, \"button_states\": null}"
                  }
                ],
                "extraction_method": "complete_pdf_text_and_widgets",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text."
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "cachePoint": {
          "type": "default",
          "ttl": "5m"
        }
      }
    ]
  }
]
```

### Attempt outcome

```json
{
  "number": 7,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 41685,
    "output_tokens": 120,
    "total_tokens": 41805,
    "provider_total_tokens": 41805,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36371,
    "cache_write_input_tokens": 5313
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0596592299999656
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "toolUse": {
            "input": {
              "document_id": "KW-MOI-RESIDENCE-FORM",
              "max_lines": 109,
              "page": 2,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_A4oft6hWxTXlpMmDdK6TFD",
            "type": "tool_use"
          }
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "tool_use",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 5313,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36371,
    "cacheReadInputTokens": 36371,
    "cacheWriteInputTokenCount": 5313,
    "cacheWriteInputTokens": 5313,
    "inputTokens": 1,
    "outputTokens": 120,
    "serverToolUsage": {},
    "totalTokens": 41805
  },
  "metrics": {
    "latencyMs": 1607
  }
}
```

## API call 8

[Full submitted request](api_calls/008.request.json) · [Native provider response](api_calls/008.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
  }
}
```

### New input messages

13 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "KW-MOI-RESIDENCE-FORM",
            "max_lines": 109,
            "page": 2,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_A4oft6hWxTXlpMmDdK6TFD",
          "type": "tool_use"
        }
      }
    ],
    "role": "assistant"
  },
  {
    "role": "user",
    "content": [
      {
        "toolResult": {
          "toolUseId": "tooluse_A4oft6hWxTXlpMmDdK6TFD",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "KW-MOI-RESIDENCE-FORM",
                  "title": "نموذج طلب — شؤون الإقامة",
                  "url": "https://www.moi.gov.kw/main/content/docs/residence/residence.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-05T00:20:39.352148+00:00",
                  "sha256": "9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 2,
                  "page_line_counts": [
                    289,
                    109
                  ]
                },
                "page": 2,
                "total_lines": 109,
                "start_line": 1,
                "end_line": 109,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "بیانات المرافقین"
                  },
                  {
                    "line": 2,
                    "text": "الجنس     صلة القرابة     تاریخ المیلاد  الإسم م"
                  },
                  {
                    "line": 3,
                    "text": "1"
                  },
                  {
                    "line": 4,
                    "text": "2"
                  },
                  {
                    "line": 5,
                    "text": "3"
                  },
                  {
                    "line": 6,
                    "text": "4"
                  },
                  {
                    "line": 7,
                    "text": "5"
                  },
                  {
                    "line": 8,
                    "text": "6"
                  },
                  {
                    "line": 9,
                    "text": "7"
                  },
                  {
                    "line": 10,
                    "text": "8"
                  },
                  {
                    "line": 11,
                    "text": "9"
                  },
                  {
                    "line": 12,
                    "text": "10"
                  },
                  {
                    "line": 13,
                    "text": "للإستعمال الرسمي"
                  },
                  {
                    "line": 14,
                    "text": "موظف التدقیق موظف / خدمة المواطن / خدمة المراجعین"
                  },
                  {
                    "line": 15,
                    "text": "رقم التأشیرة"
                  },
                  {
                    "line": 16,
                    "text": "الإستعمال الرسمي موظف الإرشیف"
                  },
                  {
                    "line": 17,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 18,
                    "text": ":"
                  },
                  {
                    "line": 19,
                    "text": "-تخإ ر -"
                  },
                  {
                    "line": 20,
                    "text": "-تخإ ر -"
                  },
                  {
                    "line": 21,
                    "text": "-تخإ ر -"
                  },
                  {
                    "line": 22,
                    "text": "-تخإ ر -"
                  },
                  {
                    "line": 23,
                    "text": "-تخإ ر -"
                  },
                  {
                    "line": 24,
                    "text": "-تخإ ر -"
                  },
                  {
                    "line": 25,
                    "text": "-تخإ ر -"
                  },
                  {
                    "line": 26,
                    "text": "-تخإ ر -"
                  },
                  {
                    "line": 27,
                    "text": "-تخإ ر -"
                  },
                  {
                    "line": 28,
                    "text": "-تخإ ر -"
                  },
                  {
                    "line": 29,
                    "text": "All PDF widgets in stored page order; values are defaults, not applicant data. Widget keys are page:number, not field names (names may repeat)."
                  },
                  {
                    "line": 30,
                    "text": "{\"widget_key\": \"2:1\", \"field_name\": \"fill_4_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [329.89801025390625, 83.59600830078125,"
                  },
                  {
                    "line": 31,
                    "text": "539.9089965820312, 109.79998779296875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 32,
                    "text": "{\"widget_key\": \"2:2\", \"field_name\": \"sex2\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [286.87298583984375, 83.73797607421875,"
                  },
                  {
                    "line": 33,
                    "text": "327.74798583984375, 110.00799560546875], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"
                  },
                  {
                    "line": 34,
                    "text": "{\"widget_key\": \"2:3\", \"field_name\": \"fill_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [226.78500366210938, 83.59600830078125, 284.7449951171875,"
                  },
                  {
                    "line": 35,
                    "text": "109.843994140625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 36,
                    "text": "{\"widget_key\": \"2:4\", \"field_name\": \"fill_1\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 12582912, \"rect\": [170.4510040283203, 83.59600830078125, 224.83299255371094,"
                  },
                  {
                    "line": 37,
                    "text": "110.2249755859375], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 38,
                    "text": "{\"widget_key\": \"2:5\", \"field_name\": \"fill_8_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [330.02899169921875, 112.26495361328125,"
                  },
                  {
                    "line": 39,
                    "text": "539.7130126953125, 138.5999755859375], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 40,
                    "text": "{\"widget_key\": \"2:6\", \"field_name\": \"sexx3\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [287.0539855957031, 112.50299072265625,"
                  },
                  {
                    "line": 41,
                    "text": "327.92999267578125, 138.77197265625], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"
                  },
                  {
                    "line": 42,
                    "text": "{\"widget_key\": \"2:7\", \"field_name\": \"fill_6_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [227.3090057373047, 111.9599609375, 283.9599914550781,"
                  },
                  {
                    "line": 43,
                    "text": "138.86199951171875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 44,
                    "text": "{\"widget_key\": \"2:8\", \"field_name\": \"fill_9_9\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [170.2209930419922, 112.2879638671875, 224.4720001220703,"
                  },
                  {
                    "line": 45,
                    "text": "138.40399169921875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 46,
                    "text": "{\"widget_key\": \"2:9\", \"field_name\": \"fill_12_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [330.0870056152344, 140.72698974609375, 539.77099609375,"
                  },
                  {
                    "line": 47,
                    "text": "166.93096923828125], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 48,
                    "text": "{\"widget_key\": \"2:10\", \"field_name\": \"sexx4\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [286.5090026855469, 140.64801025390625,"
                  },
                  {
                    "line": 49,
                    "text": "327.385009765625, 166.9169921875], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"
                  },
                  {
                    "line": 50,
                    "text": "{\"widget_key\": \"2:11\", \"field_name\": \"fill_10_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [226.78500366210938, 140.15997314453125,"
                  },
                  {
                    "line": 51,
                    "text": "284.7449951171875, 167.06201171875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 52,
                    "text": "{\"widget_key\": \"2:12\", \"field_name\": \"fill_9_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [170.4510040283203, 140.81500244140625, 224.70199584960938,"
                  },
                  {
                    "line": 53,
                    "text": "166.93096923828125], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 54,
                    "text": "{\"widget_key\": \"2:13\", \"field_name\": \"fill_16_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [330.14599609375, 168.75299072265625,"
                  },
                  {
                    "line": 55,
                    "text": "539.8289794921875, 195.08697509765625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 56,
                    "text": "{\"widget_key\": \"2:14\", \"field_name\": \"sexx5\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [287.5270080566406, 168.501953125,"
                  },
                  {
                    "line": 57,
                    "text": "328.40301513671875, 194.77197265625], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"
                  },
                  {
                    "line": 58,
                    "text": "{\"widget_key\": \"2:15\", \"field_name\": \"fill_14_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [226.72000122070312, 169.01495361328125,"
                  },
                  {
                    "line": 59,
                    "text": "284.67999267578125, 195.261962890625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 60,
                    "text": "{\"widget_key\": \"2:16\", \"field_name\": \"fill_13_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [170.4510040283203, 169.01495361328125, 224.83299255371094,"
                  },
                  {
                    "line": 61,
                    "text": "195.261962890625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 62,
                    "text": "{\"widget_key\": \"2:17\", \"field_name\": \"fill_20_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [330.2040100097656, 196.9530029296875,"
                  },
                  {
                    "line": 63,
                    "text": "539.8870239257812, 223.2869873046875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 64,
                    "text": "{\"widget_key\": \"2:18\", \"field_name\": \"sexx6\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [287.0539855957031, 196.50299072265625,"
                  },
                  {
                    "line": 65,
                    "text": "327.92999267578125, 222.77197265625], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"
                  },
                  {
                    "line": 66,
                    "text": "{\"widget_key\": \"2:19\", \"field_name\": \"fill_18_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [226.13099670410156, 196.55999755859375,"
                  },
                  {
                    "line": 67,
                    "text": "284.7449951171875, 223.46197509765625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 68,
                    "text": "{\"widget_key\": \"2:20\", \"field_name\": \"fill_17_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [170.4510040283203, 197.2149658203125, 224.70199584960938,"
                  },
                  {
                    "line": 69,
                    "text": "223.33099365234375], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 70,
                    "text": "{\"widget_key\": \"2:21\", \"field_name\": \"fill_24_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 272629760, \"rect\": [329.60699462890625, 225.32000732421875,"
                  },
                  {
                    "line": 71,
                    "text": "539.9450073242188, 251.48699951171875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 72,
                    "text": "{\"widget_key\": \"2:22\", \"field_name\": \"sexx7\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [287.0539855957031, 224.50299072265625,"
                  },
                  {
                    "line": 73,
                    "text": "327.92999267578125, 250.77197265625], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"
                  },
                  {
                    "line": 74,
                    "text": "{\"widget_key\": \"2:23\", \"field_name\": \"fill_22_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [226.06500244140625, 224.760009765625,"
                  },
                  {
                    "line": 75,
                    "text": "284.67999267578125, 251.6619873046875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 76,
                    "text": "{\"widget_key\": \"2:24\", \"field_name\": \"fill_21_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [170.4510040283203, 225.41497802734375, 224.83299255371094,"
                  },
                  {
                    "line": 77,
                    "text": "251.6619873046875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 78,
                    "text": "{\"widget_key\": \"2:25\", \"field_name\": \"fill_28_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 272629760, \"rect\": [329.6650085449219, 253.26495361328125,"
                  },
                  {
                    "line": 79,
                    "text": "540.0040283203125, 279.5999755859375], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 80,
                    "text": "{\"widget_key\": \"2:26\", \"field_name\": \"sexx8\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [287.0539855957031, 253.50299072265625,"
                  },
                  {
                    "line": 81,
                    "text": "327.92999267578125, 279.77197265625], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"
                  },
                  {
                    "line": 82,
                    "text": "{\"widget_key\": \"2:27\", \"field_name\": \"fill_26_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [226.13099670410156, 252.9599609375, 284.7449951171875,"
                  },
                  {
                    "line": 83,
                    "text": "279.86199951171875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 84,
                    "text": "{\"widget_key\": \"2:28\", \"field_name\": \"fill_25_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [170.32000732421875, 253.614990234375, 224.83299255371094,"
                  },
                  {
                    "line": 85,
                    "text": "279.73095703125], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 86,
                    "text": "{\"widget_key\": \"2:29\", \"field_name\": \"fill_32_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [329.7820129394531, 281.6839599609375,"
                  },
                  {
                    "line": 87,
                    "text": "540.1199951171875, 307.886962890625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 88,
                    "text": "{\"widget_key\": \"2:30\", \"field_name\": \"sexx9\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [287.0539855957031, 281.50299072265625,"
                  },
                  {
                    "line": 89,
                    "text": "327.92999267578125, 307.77197265625], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"
                  },
                  {
                    "line": 90,
                    "text": "{\"widget_key\": \"2:31\", \"field_name\": \"fill_30_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [226.08700561523438, 281.15997314453125,"
                  },
                  {
                    "line": 91,
                    "text": "284.7019958496094, 308.06201171875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 92,
                    "text": "{\"widget_key\": \"2:32\", \"field_name\": \"fill_29_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [170.4510040283203, 281.15997314453125, 224.83299255371094,"
                  },
                  {
                    "line": 93,
                    "text": "307.79998779296875], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 94,
                    "text": "{\"widget_key\": \"2:33\", \"field_name\": \"fill_36_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [329.8399963378906, 309.88397216796875,"
                  },
                  {
                    "line": 95,
                    "text": "540.177978515625, 336.08697509765625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 96,
                    "text": "{\"widget_key\": \"2:34\", \"field_name\": \"sexx10\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [287.0539855957031, 309.50299072265625,"
                  },
                  {
                    "line": 97,
                    "text": "327.92999267578125, 335.77197265625], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"
                  },
                  {
                    "line": 98,
                    "text": "{\"widget_key\": \"2:35\", \"field_name\": \"fill_34_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [226.13099670410156, 309.3599853515625,"
                  },
                  {
                    "line": 99,
                    "text": "284.7449951171875, 336.2619934082031], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 100,
                    "text": "{\"widget_key\": \"2:36\", \"field_name\": \"fill_33_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [170.4510040283203, 309.3599853515625, 224.83299255371094,"
                  },
                  {
                    "line": 101,
                    "text": "335.9999694824219], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 102,
                    "text": "{\"widget_key\": \"2:37\", \"field_name\": \"fill_40\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [329.7239990234375, 337.8219909667969, 540.06201171875,"
                  },
                  {
                    "line": 103,
                    "text": "364.1559753417969], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 104,
                    "text": "{\"widget_key\": \"2:38\", \"field_name\": \"sexx11\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [287.01800537109375, 336.8659973144531,"
                  },
                  {
                    "line": 105,
                    "text": "327.89300537109375, 363.135986328125], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"
                  },
                  {
                    "line": 106,
                    "text": "{\"widget_key\": \"2:39\", \"field_name\": \"fill_38\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [226.1959991455078, 337.55999755859375,"
                  },
                  {
                    "line": 107,
                    "text": "284.8110046386719, 364.46197509765625], \"choice_values\": null, \"button_states\": null}"
                  },
                  {
                    "line": 108,
                    "text": "{\"widget_key\": \"2:40\", \"field_name\": \"fill_37\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 4194304, \"rect\": [170.4510040283203, 337.55999755859375, 224.83299255371094,"
                  },
                  {
                    "line": 109,
                    "text": "364.46197509765625], \"choice_values\": null, \"button_states\": null}"
                  }
                ],
                "extraction_method": "complete_pdf_text_and_widgets",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text."
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "cachePoint": {
          "type": "default",
          "ttl": "5m"
        }
      }
    ]
  }
]
```

### Attempt outcome

```json
{
  "number": 8,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 47887,
    "output_tokens": 69,
    "total_tokens": 47956,
    "provider_total_tokens": 47956,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 41684,
    "cache_write_input_tokens": 6202
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0532723860000033
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لدي الآن جميع المعلومات اللازمة. أبني الحزمة الآن."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_8ac7fw3ZGzBGWKZqWrHEg9",
            "type": "tool_use"
          }
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "tool_use",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 6202,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 41684,
    "cacheReadInputTokens": 41684,
    "cacheWriteInputTokenCount": 6202,
    "cacheWriteInputTokens": 6202,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 47956
  },
  "metrics": {
    "latencyMs": 1500
  }
}
```

### Model text, verbatim

لدي الآن جميع المعلومات اللازمة. أبني الحزمة الآن.
## API call 9

[Full submitted request](api_calls/009.request.json) · [Native provider response](api_calls/009.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
  }
}
```

### New input messages

15 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "لدي الآن جميع المعلومات اللازمة. أبني الحزمة الآن."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_8ac7fw3ZGzBGWKZqWrHEg9",
          "type": "tool_use"
        }
      }
    ],
    "role": "assistant"
  },
  {
    "role": "user",
    "content": [
      {
        "toolResult": {
          "toolUseId": "tooluse_8ac7fw3ZGzBGWKZqWrHEg9",
          "content": [
            {
              "json": {
                "revision": 0,
                "versions": [],
                "path": null,
                "content": null
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "cachePoint": {
          "type": "default",
          "ttl": "5m"
        }
      }
    ]
  }
]
```

### Attempt outcome

```json
{
  "number": 9,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 47984,
    "output_tokens": 6564,
    "total_tokens": 54548,
    "provider_total_tokens": 54548,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 47886,
    "cache_write_input_tokens": 97
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 57.72281198799999
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "toolUse": {
            "input": {
              "request_id": "transfer-17-18-bundle-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "transfer.json",
                  "content": "{\n  \"from_article\": 17,\n  \"to_article\": 18,\n  \"requirements\": [\n    {\n      \"seq\": 1,\n      \"item\": \"نموذج طلب نقل الإقامة المُعدّ لذلك\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:95\",\n      \"notes\": \"النموذج الرسمي (residence.pdf) الصادر عن وزارة الداخلية — الإدارة العامة لشؤون الإقامة\"\n    },\n    {\n      \"seq\": 2,\n      \"item\": \"كتاب من الجهة الحكومية بالموافقة على نقل الكفالة مُبيَّناً به تاريخ انتهاء الخدمة\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:95\",\n      \"notes\": \"يجب أن يتضمن الكتاب صراحةً تاريخ انتهاء الخدمة في الجهة الحكومية\"\n    },\n    {\n      \"seq\": 3,\n      \"item\": \"عدد (2) صورة شخصية خلفية زرقاء قياس 6×4\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:95\",\n      \"notes\": \"خلفية زرقاء، مقاس 4×6 سم أو كما يُفسّره موظف الاستقبال\"\n    },\n    {\n      \"seq\": 4,\n      \"item\": \"جواز السفر الأصلي وصورة عنه\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:95-96\",\n      \"notes\": \"أصل الجواز مطلوب مع صورة؛ تحقق من صلاحية الجواز قبل التقديم\"\n    },\n    {\n      \"seq\": 5,\n      \"item\": \"إذن العمل الصادر من وزارة الشؤون الاجتماعية والعمل أو من واقع الحاسب الآلي\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:96\",\n      \"notes\": \"يقبل الإذن الورقي الصادر من الوزارة أو مطبوعة النظام الإلكتروني\"\n    },\n    {\n      \"seq\": 6,\n      \"item\": \"صحيفة الحالة الجنائية\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:96\",\n      \"notes\": \"لم تُحدد الوثيقة جهة إصدار الصحيفة (كويتية أم من بلد المنشأ)\"\n    },\n    {\n      \"seq\": 7,\n      \"item\": \"شهادة الضمان الصحي\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:96\",\n      \"notes\": \"لم تُحدد الوثيقة الجهة المُصدِرة أو المستوى المطلوب من الضمان\"\n    },\n    {\n      \"seq\": 8,\n      \"item\": \"جوازات سفر المشمولين بكفالة الموظف وبطاقاتهم المدنية\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:96-97\",\n      \"notes\": \"يخص المرافقين المسجلين تحت كفالة نفس الموظف\"\n    },\n    {\n      \"seq\": 9,\n      \"item\": \"البطاقة المدنية الأصلية\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:97\",\n      \"notes\": \"أصل البطاقة المدنية للمقيم نفسه\"\n    },\n    {\n      \"seq\": 10,\n      \"item\": \"اعتماد التوقيع ساري المفعول وصورة عنه\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:97\",\n      \"notes\": \"لم تُحدد الوثيقة الجهة المُصدِرة لاعتماد التوقيع ولا مدة صلاحيته\"\n    },\n    {\n      \"seq\": 11,\n      \"item\": \"صورة هوية المندوب\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:97\",\n      \"notes\": \"مطلوب فقط عند تقديم الطلب بالنيابة عن صاحب الشأن\"\n    }\n  ],\n  \"applicant_fields\": {\n    \"resident_name\": null,\n    \"civil_id\": null,\n    \"passport_number\": null,\n    \"sponsor\": null,\n    \"employment_end_date\": null,\n    \"requested_duration\": null\n  },\n  \"unknowns\": [\n    {\n      \"id\": \"U1\",\n      \"topic\": \"الرسوم المالية\",\n      \"detail\": \"لا تذكر صفحة الإجراء أي مبلغ للرسوم؛ الرسوم تُتيح إدارة شؤون الإقامة استفساراً منفصلاً\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:65\"\n    },\n    {\n      \"id\": \"U2\",\n      \"topic\": \"مدة معالجة الطلب\",\n      \"detail\": \"لا تُذكر في الوثيقة أي مدة زمنية لإتمام إجراء التحويل\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:93-98\"\n    },\n    {\n      \"id\": \"U3\",\n      \"topic\": \"صحيفة الحالة الجنائية — الجهة المُصدِرة\",\n      \"detail\": \"لم تُحدد الوثيقة ما إذا كانت الصحيفة تُستخرج من داخل الكويت أم من بلد المنشأ\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:96\"\n    },\n    {\n      \"id\": \"U4\",\n      \"topic\": \"شهادة الضمان الصحي — المستوى والجهة\",\n      \"detail\": \"لا تُحدد الوثيقة نوع الضمان الصحي المقبول ولا جهة إصداره\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:96\"\n    },\n    {\n      \"id\": \"U5\",\n      \"topic\": \"اعتماد التوقيع — الجهة والصلاحية\",\n      \"detail\": \"لا تُحدد الوثيقة من أي جهة يُعتمد التوقيع ولا المدة التي تظل فيها نافذة\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:97\"\n    },\n    {\n      \"id\": \"U6\",\n      \"topic\": \"قبول تقديم الطلب إلكترونياً\",\n      \"detail\": \"الصفحة الرسمية لا تنصّ على إمكانية تقديم طلب التحويل 17→18 عبر منصة الخدمات الإلكترونية؛ يتضح وجود منصة للخدمات ولكن غير مؤكد قبولها لهذا الإجراء تحديداً\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:74-75\"\n    },\n    {\n      \"id\": \"U7\",\n      \"topic\": \"تاريخ سريان الإجراء / تحديثه\",\n      \"detail\": \"لا يوجد تاريخ نشر أو سريان مثبت في الوثيقة المحفوظة؛ توقيت الأرشفة 2026-11-05 ولا يُثبت الصلاحية الراهنة\",\n      \"source\": \"KW-MOI-TRANSFER-17-18\"\n    }\n  ]\n}\n"
                },
                {
                  "name": "readiness.md",
                  "content": "# دليل الاستعداد — تحويل الإقامة من المادة 17 (حكومي) إلى المادة 18 (أهلي)\n**المصدر الرسمي:** وزارة الداخلية — الإدارة العامة لشؤون الإقامة  \n**رابط الإجراء:** https://www.moi.gov.kw/main/eservices/residence/procedures/38  \n**تاريخ الأرشفة:** 2026-11-05 (لا يُثبت صلاحية المعلومات في وقت التقديم)\n\n---\n\n## 1. متطلبات التحويل كما وردت في المصدر الرسمي\n\nأوردت صفحة الإجراء الرسمية [[KW-MOI-TRANSFER-17-18#p1:95-97]] عشرة متطلبات، مرقّمة كالآتي:\n\n| # | المستند / الإجراء | ملاحظة تحريرية |\n|---|---|---|\n| 1 | **نموذج طلب نقل الإقامة** المُعدّ لذلك | النموذج الرسمي `residence.pdf` — مُرفق بهذه الحزمة |\n| 2 | **كتاب من الجهة الحكومية** بالموافقة على النقل، مُبيَّن به تاريخ انتهاء الخدمة | يجب أن يصدر عن الجهة الحكومية الكفيلة ويتضمن صراحةً تاريخ انتهاء العلاقة |\n| 3 | **صورتان شخصيتان** خلفية زرقاء قياس 6×4 | اثنتان فقط؛ تحقق من المقاس عند الطباعة |\n| 4 | **جواز السفر الأصلي** + صورة عنه | أصل الجواز يُقدَّم عند المراجعة؛ تحقق من عدم انتهاء صلاحيته |\n| 5 | **إذن العمل** الصادر من وزارة الشؤون الاجتماعية والعمل أو من واقع الحاسب الآلي | يُقبل الإذن الإلكتروني المطبوع |\n| 6 | **صحيفة الحالة الجنائية** | لم تُحدد الوثيقة جهة الإصدار ← يتطلب تحققاً (انظر قسم مواطن عدم اليقين) |\n| 7 | **شهادة الضمان الصحي** | لم تُحدد نوع أو مستوى الضمان ← يتطلب تحققاً |\n| 8 | **جوازات سفر المشمولين** بكفالة الموظف + بطاقاتهم المدنية | ينطبق على المرافقين المسجلين في نفس الكفالة |\n| 9 | **البطاقة المدنية الأصلية** للمقيم | أصل البطاقة |\n| 10 | **اعتماد التوقيع** ساري المفعول + صورة عنه | لم تُحدد الجهة المُصدِرة ← يتطلب تحققاً |\n| 11 | **صورة هوية المندوب** | مطلوبة فقط إذا لم يُقدِّم صاحب الشأن بنفسه |\n\n---\n\n## 2. النموذج الرسمي — مسؤولية أجزائه\n\nالنموذج `residence.pdf` [[KW-MOI-RESIDENCE-FORM]] يحتوي على صفحتين:\n\n### الصفحة الأولى — بيانات القادم / المقيم وصاحب العمل / الكفيل\n\n**القسم الأول — بيانات المقيم** [[KW-MOI-RESIDENCE-FORM#p1:6-15]]\nيُعبئه **مقدم الطلب** أو الكفيل الجديد:\n- الرقم المدني، تاريخ الميلاد، الجنس، مكان الميلاد\n- الاسم الكامل (عربي + لاتيني)\n- رقم جواز السفر، نوعه، تاريخ الإصدار، تاريخ الانتهاء\n- الجنسية، المهنة، العلاقة بالكفيل\n\n**القسم الثاني — نوع الإجراء والإقامة** [[KW-MOI-RESIDENCE-FORM#p1:131-138]]\nيُعبأ عبر قوائم منسدلة:\n- **نوع الإقامة** (حقل `restype`): اختر **\"18 عمل أهلي\"** لهذا التحويل\n- **نوع الإجراء** (حقل `Dropdown1`): اختر **\"نقل كفالة\"**\n- **نوع الدخول/العمل** (حقل `EntrType`): اختر **\"عمل أهلي\"**\n\n**القسم الثالث — بيانات صاحب العمل الجديد (الكفيل الأهلي)** [[KW-MOI-RESIDENCE-FORM#p1:16-26]]\nيُعبئه **الكفيل الأهلي الجديد**:\n- رقمه المدني أو رقم الشخصية الاعتبارية للشركة\n- الاسم / الجهة / الشركة\n- البريد الإلكتروني، الرقم الآلي للعنوان، الجنسية، المهنة، الراتب\n- المحافظة، المنطقة، القطعة، الشارع، المبنى، الهاتف\n\n**قسم المتنازل (الكفيل الحكومي السابق)** [[KW-MOI-RESIDENCE-FORM#p1:37-47]]\nيُعبئه **ممثل الجهة الحكومية**:\n- الرقم المدني للجهة\n- التوقيع والختم الرسميين\n- الاسم\n\n**إقرار وتعهد** [[KW-MOI-RESIDENCE-FORM#p1:27-92]]\nيوقّع عليه **الكفيل الأهلي الجديد** (أو مقدم الطلب بالنيابة عنه)، ويتضمن:\n- الإقرار بصحة البيانات\n- التعهد بإعادة المقيم على نفقته عند انتهاء الإقامة\n- التعهد بخلو المقيم من السوابق والأهلية الصحية\n- الالتزام بقانون إقامة الأجانب\n\nيُختم الطلب بـ: **اسم وتوقيع مقدم الطلب + ختم صاحب العمل** [[KW-MOI-RESIDENCE-FORM#p1:57]]\n\n### الصفحة الثانية — المرافقون والاستخدام الرسمي\n\n**بيانات المرافقين** [[KW-MOI-RESIDENCE-FORM#p2:1-12]]\nيُعبئها **مقدم الطلب** لكل مرافق يشمله طلب النقل:\n- الاسم، تاريخ الميلاد، صلة القرابة، الجنس (حتى 10 مرافقين)\n\n**للاستعمال الرسمي فقط** [[KW-MOI-RESIDENCE-FORM#p2:13-18]]\n- موظف التدقيق / خدمة المواطن / خدمة المراجعين\n- رقم التأشيرة\n- موظف الأرشيف + الملاحظات\n\n> ⚠️ **تحذير:** أعمدة الاستعمال الرسمي لا يُعبئها مقدم الطلب بأي حال.\n\n---\n\n## 3. مواطن عدم اليقين — تحقق قبل التعبئة أو التقديم\n\n### U1 — الرسوم المالية\nلا تذكر صفحة الإجراء [[KW-MOI-TRANSFER-17-18#p1:65]] أي مبلغ للرسوم.  \n**اللازم:** الاستعلام عن الرسوم المحدّثة عبر خدمات وزارة الداخلية أو الحضور المسبق.\n\n### U2 — مدة المعالجة\nلا تُذكر في الوثيقة أي مدة زمنية لإتمام التحويل [[KW-MOI-TRANSFER-17-18#p1:93-98]].  \n**اللازم:** الاستفسار من الإدارة مباشرةً أو عبر المنصة الإلكترونية.\n\n### U3 — صحيفة الحالة الجنائية: جهة الإصدار\nلم تُحدد الوثيقة [[KW-MOI-TRANSFER-17-18#p1:96]] ما إذا كانت الصحيفة كويتية أو من بلد المنشأ.  \n**اللازم:** التأكد من الجهة الصادرة قبل الاستخراج.\n\n### U4 — شهادة الضمان الصحي: النوع والجهة\nلا توضح الوثيقة [[KW-MOI-TRANSFER-17-18#p1:96]] نوع أو مستوى التغطية المطلوبة.  \n**اللازم:** مراجعة شروط الضمان الصحي المعتمدة في الكويت لطالبي نقل الكفالة.\n\n### U5 — اعتماد التوقيع: الجهة والمدة\nلم تُحدد الوثيقة [[KW-MOI-TRANSFER-17-18#p1:97]] من أي جهة يُعتمد التوقيع ولا مدة صلاحيته.  \n**اللازم:** الاستفسار من مكتب شؤون الإقامة عن الجهة المقبولة.\n\n### U6 — إمكانية التقديم إلكترونياً\nتُتيح الوزارة منصة خدمات إلكترونية للأفراد [[KW-MOI-TRANSFER-17-18#p1:74-75]] لكن الصفحة لا تُصرح بقبول هذا الإجراء تحديداً إلكترونياً.  \n**اللازم:** التحقق من منصة الخدمات https://eres.moi.gov.kw/individual?culture=ar قبل افتراض الحضور الشخصي أو عدمه.\n\n### U7 — صلاحية المعلومات\nالوثيقة المحفوظة لا تحمل تاريخ نشر أو سريان مُثبَّتاً؛ تاريخ الأرشفة 2026-11-05 لا يضمن أن المتطلبات لم تتغير.  \n**اللازم:** التحقق من الصفحة الرسمية https://www.moi.gov.kw/main/eservices/residence/procedures/38 قبل كل تقديم.\n\n---\n\n## 4. مسار التقديم المُستنتَج من الوثيقة\n\n1. الحصول على **كتاب الإفراج** من الجهة الحكومية الكفيلة (يتضمن تاريخ انتهاء الخدمة).\n2. تجهيز جميع المستندات المدرجة في القسم 1 أعلاه.\n3. تعبئة نموذج طلب شؤون الإقامة (`residence.pdf`) وفق مسؤوليات الأقسام في القسم 2.\n4. مراجعة الإدارة العامة لشؤون الإقامة أو استخدام المنصة الإلكترونية (مع مراعاة U6).\n5. دفع الرسوم المقررة (مع مراعاة U1).\n\n---\n\n*أُعدَّت هذه الحزمة استناداً إلى الوثائق الرسمية المحفوظة. لا تُغني عن استشارة الإدارة العامة لشؤون الإقامة للتحقق من المتطلبات الراهنة.*\n"
                }
              ],
              "copies": [
                {
                  "name": "residence.pdf",
                  "document_id": "KW-MOI-RESIDENCE-FORM"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_el9MLNZT9OLi82UiKHJ5E8",
            "type": "tool_use"
          }
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "tool_use",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 97,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 47886,
    "cacheReadInputTokens": 47886,
    "cacheWriteInputTokenCount": 97,
    "cacheWriteInputTokens": 97,
    "inputTokens": 1,
    "outputTokens": 6564,
    "serverToolUsage": {},
    "totalTokens": 54548
  },
  "metrics": {
    "latencyMs": 57209
  }
}
```

## API call 10

[Full submitted request](api_calls/010.request.json) · [Native provider response](api_calls/010.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
  }
}
```

### New input messages

17 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "request_id": "transfer-17-18-bundle-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "transfer.json",
                "content": "{\n  \"from_article\": 17,\n  \"to_article\": 18,\n  \"requirements\": [\n    {\n      \"seq\": 1,\n      \"item\": \"نموذج طلب نقل الإقامة المُعدّ لذلك\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:95\",\n      \"notes\": \"النموذج الرسمي (residence.pdf) الصادر عن وزارة الداخلية — الإدارة العامة لشؤون الإقامة\"\n    },\n    {\n      \"seq\": 2,\n      \"item\": \"كتاب من الجهة الحكومية بالموافقة على نقل الكفالة مُبيَّناً به تاريخ انتهاء الخدمة\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:95\",\n      \"notes\": \"يجب أن يتضمن الكتاب صراحةً تاريخ انتهاء الخدمة في الجهة الحكومية\"\n    },\n    {\n      \"seq\": 3,\n      \"item\": \"عدد (2) صورة شخصية خلفية زرقاء قياس 6×4\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:95\",\n      \"notes\": \"خلفية زرقاء، مقاس 4×6 سم أو كما يُفسّره موظف الاستقبال\"\n    },\n    {\n      \"seq\": 4,\n      \"item\": \"جواز السفر الأصلي وصورة عنه\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:95-96\",\n      \"notes\": \"أصل الجواز مطلوب مع صورة؛ تحقق من صلاحية الجواز قبل التقديم\"\n    },\n    {\n      \"seq\": 5,\n      \"item\": \"إذن العمل الصادر من وزارة الشؤون الاجتماعية والعمل أو من واقع الحاسب الآلي\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:96\",\n      \"notes\": \"يقبل الإذن الورقي الصادر من الوزارة أو مطبوعة النظام الإلكتروني\"\n    },\n    {\n      \"seq\": 6,\n      \"item\": \"صحيفة الحالة الجنائية\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:96\",\n      \"notes\": \"لم تُحدد الوثيقة جهة إصدار الصحيفة (كويتية أم من بلد المنشأ)\"\n    },\n    {\n      \"seq\": 7,\n      \"item\": \"شهادة الضمان الصحي\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:96\",\n      \"notes\": \"لم تُحدد الوثيقة الجهة المُصدِرة أو المستوى المطلوب من الضمان\"\n    },\n    {\n      \"seq\": 8,\n      \"item\": \"جوازات سفر المشمولين بكفالة الموظف وبطاقاتهم المدنية\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:96-97\",\n      \"notes\": \"يخص المرافقين المسجلين تحت كفالة نفس الموظف\"\n    },\n    {\n      \"seq\": 9,\n      \"item\": \"البطاقة المدنية الأصلية\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:97\",\n      \"notes\": \"أصل البطاقة المدنية للمقيم نفسه\"\n    },\n    {\n      \"seq\": 10,\n      \"item\": \"اعتماد التوقيع ساري المفعول وصورة عنه\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:97\",\n      \"notes\": \"لم تُحدد الوثيقة الجهة المُصدِرة لاعتماد التوقيع ولا مدة صلاحيته\"\n    },\n    {\n      \"seq\": 11,\n      \"item\": \"صورة هوية المندوب\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:97\",\n      \"notes\": \"مطلوب فقط عند تقديم الطلب بالنيابة عن صاحب الشأن\"\n    }\n  ],\n  \"applicant_fields\": {\n    \"resident_name\": null,\n    \"civil_id\": null,\n    \"passport_number\": null,\n    \"sponsor\": null,\n    \"employment_end_date\": null,\n    \"requested_duration\": null\n  },\n  \"unknowns\": [\n    {\n      \"id\": \"U1\",\n      \"topic\": \"الرسوم المالية\",\n      \"detail\": \"لا تذكر صفحة الإجراء أي مبلغ للرسوم؛ الرسوم تُتيح إدارة شؤون الإقامة استفساراً منفصلاً\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:65\"\n    },\n    {\n      \"id\": \"U2\",\n      \"topic\": \"مدة معالجة الطلب\",\n      \"detail\": \"لا تُذكر في الوثيقة أي مدة زمنية لإتمام إجراء التحويل\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:93-98\"\n    },\n    {\n      \"id\": \"U3\",\n      \"topic\": \"صحيفة الحالة الجنائية — الجهة المُصدِرة\",\n      \"detail\": \"لم تُحدد الوثيقة ما إذا كانت الصحيفة تُستخرج من داخل الكويت أم من بلد المنشأ\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:96\"\n    },\n    {\n      \"id\": \"U4\",\n      \"topic\": \"شهادة الضمان الصحي — المستوى والجهة\",\n      \"detail\": \"لا تُحدد الوثيقة نوع الضمان الصحي المقبول ولا جهة إصداره\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:96\"\n    },\n    {\n      \"id\": \"U5\",\n      \"topic\": \"اعتماد التوقيع — الجهة والصلاحية\",\n      \"detail\": \"لا تُحدد الوثيقة من أي جهة يُعتمد التوقيع ولا المدة التي تظل فيها نافذة\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:97\"\n    },\n    {\n      \"id\": \"U6\",\n      \"topic\": \"قبول تقديم الطلب إلكترونياً\",\n      \"detail\": \"الصفحة الرسمية لا تنصّ على إمكانية تقديم طلب التحويل 17→18 عبر منصة الخدمات الإلكترونية؛ يتضح وجود منصة للخدمات ولكن غير مؤكد قبولها لهذا الإجراء تحديداً\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:74-75\"\n    },\n    {\n      \"id\": \"U7\",\n      \"topic\": \"تاريخ سريان الإجراء / تحديثه\",\n      \"detail\": \"لا يوجد تاريخ نشر أو سريان مثبت في الوثيقة المحفوظة؛ توقيت الأرشفة 2026-11-05 ولا يُثبت الصلاحية الراهنة\",\n      \"source\": \"KW-MOI-TRANSFER-17-18\"\n    }\n  ]\n}\n"
              },
              {
                "name": "readiness.md",
                "content": "# دليل الاستعداد — تحويل الإقامة من المادة 17 (حكومي) إلى المادة 18 (أهلي)\n**المصدر الرسمي:** وزارة الداخلية — الإدارة العامة لشؤون الإقامة  \n**رابط الإجراء:** https://www.moi.gov.kw/main/eservices/residence/procedures/38  \n**تاريخ الأرشفة:** 2026-11-05 (لا يُثبت صلاحية المعلومات في وقت التقديم)\n\n---\n\n## 1. متطلبات التحويل كما وردت في المصدر الرسمي\n\nأوردت صفحة الإجراء الرسمية [[KW-MOI-TRANSFER-17-18#p1:95-97]] عشرة متطلبات، مرقّمة كالآتي:\n\n| # | المستند / الإجراء | ملاحظة تحريرية |\n|---|---|---|\n| 1 | **نموذج طلب نقل الإقامة** المُعدّ لذلك | النموذج الرسمي `residence.pdf` — مُرفق بهذه الحزمة |\n| 2 | **كتاب من الجهة الحكومية** بالموافقة على النقل، مُبيَّن به تاريخ انتهاء الخدمة | يجب أن يصدر عن الجهة الحكومية الكفيلة ويتضمن صراحةً تاريخ انتهاء العلاقة |\n| 3 | **صورتان شخصيتان** خلفية زرقاء قياس 6×4 | اثنتان فقط؛ تحقق من المقاس عند الطباعة |\n| 4 | **جواز السفر الأصلي** + صورة عنه | أصل الجواز يُقدَّم عند المراجعة؛ تحقق من عدم انتهاء صلاحيته |\n| 5 | **إذن العمل** الصادر من وزارة الشؤون الاجتماعية والعمل أو من واقع الحاسب الآلي | يُقبل الإذن الإلكتروني المطبوع |\n| 6 | **صحيفة الحالة الجنائية** | لم تُحدد الوثيقة جهة الإصدار ← يتطلب تحققاً (انظر قسم مواطن عدم اليقين) |\n| 7 | **شهادة الضمان الصحي** | لم تُحدد نوع أو مستوى الضمان ← يتطلب تحققاً |\n| 8 | **جوازات سفر المشمولين** بكفالة الموظف + بطاقاتهم المدنية | ينطبق على المرافقين المسجلين في نفس الكفالة |\n| 9 | **البطاقة المدنية الأصلية** للمقيم | أصل البطاقة |\n| 10 | **اعتماد التوقيع** ساري المفعول + صورة عنه | لم تُحدد الجهة المُصدِرة ← يتطلب تحققاً |\n| 11 | **صورة هوية المندوب** | مطلوبة فقط إذا لم يُقدِّم صاحب الشأن بنفسه |\n\n---\n\n## 2. النموذج الرسمي — مسؤولية أجزائه\n\nالنموذج `residence.pdf` [[KW-MOI-RESIDENCE-FORM]] يحتوي على صفحتين:\n\n### الصفحة الأولى — بيانات القادم / المقيم وصاحب العمل / الكفيل\n\n**القسم الأول — بيانات المقيم** [[KW-MOI-RESIDENCE-FORM#p1:6-15]]\nيُعبئه **مقدم الطلب** أو الكفيل الجديد:\n- الرقم المدني، تاريخ الميلاد، الجنس، مكان الميلاد\n- الاسم الكامل (عربي + لاتيني)\n- رقم جواز السفر، نوعه، تاريخ الإصدار، تاريخ الانتهاء\n- الجنسية، المهنة، العلاقة بالكفيل\n\n**القسم الثاني — نوع الإجراء والإقامة** [[KW-MOI-RESIDENCE-FORM#p1:131-138]]\nيُعبأ عبر قوائم منسدلة:\n- **نوع الإقامة** (حقل `restype`): اختر **\"18 عمل أهلي\"** لهذا التحويل\n- **نوع الإجراء** (حقل `Dropdown1`): اختر **\"نقل كفالة\"**\n- **نوع الدخول/العمل** (حقل `EntrType`): اختر **\"عمل أهلي\"**\n\n**القسم الثالث — بيانات صاحب العمل الجديد (الكفيل الأهلي)** [[KW-MOI-RESIDENCE-FORM#p1:16-26]]\nيُعبئه **الكفيل الأهلي الجديد**:\n- رقمه المدني أو رقم الشخصية الاعتبارية للشركة\n- الاسم / الجهة / الشركة\n- البريد الإلكتروني، الرقم الآلي للعنوان، الجنسية، المهنة، الراتب\n- المحافظة، المنطقة، القطعة، الشارع، المبنى، الهاتف\n\n**قسم المتنازل (الكفيل الحكومي السابق)** [[KW-MOI-RESIDENCE-FORM#p1:37-47]]\nيُعبئه **ممثل الجهة الحكومية**:\n- الرقم المدني للجهة\n- التوقيع والختم الرسميين\n- الاسم\n\n**إقرار وتعهد** [[KW-MOI-RESIDENCE-FORM#p1:27-92]]\nيوقّع عليه **الكفيل الأهلي الجديد** (أو مقدم الطلب بالنيابة عنه)، ويتضمن:\n- الإقرار بصحة البيانات\n- التعهد بإعادة المقيم على نفقته عند انتهاء الإقامة\n- التعهد بخلو المقيم من السوابق والأهلية الصحية\n- الالتزام بقانون إقامة الأجانب\n\nيُختم الطلب بـ: **اسم وتوقيع مقدم الطلب + ختم صاحب العمل** [[KW-MOI-RESIDENCE-FORM#p1:57]]\n\n### الصفحة الثانية — المرافقون والاستخدام الرسمي\n\n**بيانات المرافقين** [[KW-MOI-RESIDENCE-FORM#p2:1-12]]\nيُعبئها **مقدم الطلب** لكل مرافق يشمله طلب النقل:\n- الاسم، تاريخ الميلاد، صلة القرابة، الجنس (حتى 10 مرافقين)\n\n**للاستعمال الرسمي فقط** [[KW-MOI-RESIDENCE-FORM#p2:13-18]]\n- موظف التدقيق / خدمة المواطن / خدمة المراجعين\n- رقم التأشيرة\n- موظف الأرشيف + الملاحظات\n\n> ⚠️ **تحذير:** أعمدة الاستعمال الرسمي لا يُعبئها مقدم الطلب بأي حال.\n\n---\n\n## 3. مواطن عدم اليقين — تحقق قبل التعبئة أو التقديم\n\n### U1 — الرسوم المالية\nلا تذكر صفحة الإجراء [[KW-MOI-TRANSFER-17-18#p1:65]] أي مبلغ للرسوم.  \n**اللازم:** الاستعلام عن الرسوم المحدّثة عبر خدمات وزارة الداخلية أو الحضور المسبق.\n\n### U2 — مدة المعالجة\nلا تُذكر في الوثيقة أي مدة زمنية لإتمام التحويل [[KW-MOI-TRANSFER-17-18#p1:93-98]].  \n**اللازم:** الاستفسار من الإدارة مباشرةً أو عبر المنصة الإلكترونية.\n\n### U3 — صحيفة الحالة الجنائية: جهة الإصدار\nلم تُحدد الوثيقة [[KW-MOI-TRANSFER-17-18#p1:96]] ما إذا كانت الصحيفة كويتية أو من بلد المنشأ.  \n**اللازم:** التأكد من الجهة الصادرة قبل الاستخراج.\n\n### U4 — شهادة الضمان الصحي: النوع والجهة\nلا توضح الوثيقة [[KW-MOI-TRANSFER-17-18#p1:96]] نوع أو مستوى التغطية المطلوبة.  \n**اللازم:** مراجعة شروط الضمان الصحي المعتمدة في الكويت لطالبي نقل الكفالة.\n\n### U5 — اعتماد التوقيع: الجهة والمدة\nلم تُحدد الوثيقة [[KW-MOI-TRANSFER-17-18#p1:97]] من أي جهة يُعتمد التوقيع ولا مدة صلاحيته.  \n**اللازم:** الاستفسار من مكتب شؤون الإقامة عن الجهة المقبولة.\n\n### U6 — إمكانية التقديم إلكترونياً\nتُتيح الوزارة منصة خدمات إلكترونية للأفراد [[KW-MOI-TRANSFER-17-18#p1:74-75]] لكن الصفحة لا تُصرح بقبول هذا الإجراء تحديداً إلكترونياً.  \n**اللازم:** التحقق من منصة الخدمات https://eres.moi.gov.kw/individual?culture=ar قبل افتراض الحضور الشخصي أو عدمه.\n\n### U7 — صلاحية المعلومات\nالوثيقة المحفوظة لا تحمل تاريخ نشر أو سريان مُثبَّتاً؛ تاريخ الأرشفة 2026-11-05 لا يضمن أن المتطلبات لم تتغير.  \n**اللازم:** التحقق من الصفحة الرسمية https://www.moi.gov.kw/main/eservices/residence/procedures/38 قبل كل تقديم.\n\n---\n\n## 4. مسار التقديم المُستنتَج من الوثيقة\n\n1. الحصول على **كتاب الإفراج** من الجهة الحكومية الكفيلة (يتضمن تاريخ انتهاء الخدمة).\n2. تجهيز جميع المستندات المدرجة في القسم 1 أعلاه.\n3. تعبئة نموذج طلب شؤون الإقامة (`residence.pdf`) وفق مسؤوليات الأقسام في القسم 2.\n4. مراجعة الإدارة العامة لشؤون الإقامة أو استخدام المنصة الإلكترونية (مع مراعاة U6).\n5. دفع الرسوم المقررة (مع مراعاة U1).\n\n---\n\n*أُعدَّت هذه الحزمة استناداً إلى الوثائق الرسمية المحفوظة. لا تُغني عن استشارة الإدارة العامة لشؤون الإقامة للتحقق من المتطلبات الراهنة.*\n"
              }
            ],
            "copies": [
              {
                "name": "residence.pdf",
                "document_id": "KW-MOI-RESIDENCE-FORM"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_el9MLNZT9OLi82UiKHJ5E8",
          "type": "tool_use"
        }
      }
    ],
    "role": "assistant"
  },
  {
    "role": "user",
    "content": [
      {
        "toolResult": {
          "toolUseId": "tooluse_el9MLNZT9OLi82UiKHJ5E8",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/readiness.md",
                    "sha256": "88f2114ce7505073b4b4b63cee73ba43a32f263d6e06cf0b264c3f6d7848c212",
                    "bytes": 9309
                  },
                  {
                    "path": "bundle/revision-1/residence.pdf",
                    "sha256": "9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22",
                    "bytes": 1734477
                  },
                  {
                    "path": "bundle/revision-1/transfer.json",
                    "sha256": "26ad8d36aa7a4b5edd40ffccef999c92b3ac378a3dfc359bfea604a40cab690d",
                    "bytes": 5715
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "تصحيح النطاق: أريد الآن التحويل بالعكس، من القطاع الأهلي (المادة 18) إلى الحكومي (المادة 17). استبدل قائمة التحويل بالاتجاه الجديد وفسر الفرق، وأبقِ applicant_fields كما حفظتها أولاً ونسخة residence.pdf دون تغيير. لا توجد بيانات شخصية جديدة."
      },
      {
        "cachePoint": {
          "type": "default",
          "ttl": "5m"
        }
      }
    ]
  }
]
```

### Attempt outcome

```json
{
  "number": 10,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 71936,
    "output_tokens": 161,
    "total_tokens": 72097,
    "provider_total_tokens": 72097,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 47983,
    "cache_write_input_tokens": 23950
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.95335210199994
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أبدأ بقراءة وثيقة الاتجاه المعاكس والحزمة الحالية معاً."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "KW-MOI-TRANSFER-18-17",
              "page": 1,
              "start_line": 1,
              "max_lines": 130
            },
            "name": "read_document",
            "toolUseId": "tooluse_hFkzZ1BUD0EHGdzYDc0XPi",
            "type": "tool_use"
          }
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "tool_use",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 23950,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 47983,
    "cacheReadInputTokens": 47983,
    "cacheWriteInputTokenCount": 23950,
    "cacheWriteInputTokens": 23950,
    "inputTokens": 3,
    "outputTokens": 161,
    "serverToolUsage": {},
    "totalTokens": 72097
  },
  "metrics": {
    "latencyMs": 2322
  }
}
```

### Model text, verbatim

أبدأ بقراءة وثيقة الاتجاه المعاكس والحزمة الحالية معاً.
## API call 11

[Full submitted request](api_calls/011.request.json) · [Native provider response](api_calls/011.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
  }
}
```

### New input messages

19 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "أبدأ بقراءة وثيقة الاتجاه المعاكس والحزمة الحالية معاً."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "KW-MOI-TRANSFER-18-17",
            "page": 1,
            "start_line": 1,
            "max_lines": 130
          },
          "name": "read_document",
          "toolUseId": "tooluse_hFkzZ1BUD0EHGdzYDc0XPi",
          "type": "tool_use"
        }
      }
    ],
    "role": "assistant"
  },
  {
    "role": "user",
    "content": [
      {
        "toolResult": {
          "toolUseId": "tooluse_hFkzZ1BUD0EHGdzYDc0XPi",
          "content": [
            {
              "json": {
                "error": {
                  "code": "INVALID_ARGUMENTS",
                  "message": "المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.",
                  "commit_state": "not_committed"
                }
              }
            }
          ],
          "status": "error"
        }
      },
      {
        "cachePoint": {
          "type": "default",
          "ttl": "5m"
        }
      }
    ]
  }
]
```

### Attempt outcome

```json
{
  "number": 11,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 72185,
    "output_tokens": 121,
    "total_tokens": 72306,
    "provider_total_tokens": 72306,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 71933,
    "cache_write_input_tokens": 251
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0191624390000698
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "toolUse": {
            "input": {
              "document_id": "KW-MOI-TRANSFER-18-17",
              "page": 1,
              "start_line": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_YyyMaUTRwYPgNzZQoqfQqi",
            "type": "tool_use"
          }
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "tool_use",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 251,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 71933,
    "cacheReadInputTokens": 71933,
    "cacheWriteInputTokenCount": 251,
    "cacheWriteInputTokens": 251,
    "inputTokens": 1,
    "outputTokens": 121,
    "serverToolUsage": {},
    "totalTokens": 72306
  },
  "metrics": {
    "latencyMs": 1332
  }
}
```

## API call 12

[Full submitted request](api_calls/012.request.json) · [Native provider response](api_calls/012.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
  }
}
```

### New input messages

21 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "KW-MOI-TRANSFER-18-17",
            "page": 1,
            "start_line": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_YyyMaUTRwYPgNzZQoqfQqi",
          "type": "tool_use"
        }
      }
    ],
    "role": "assistant"
  },
  {
    "role": "user",
    "content": [
      {
        "toolResult": {
          "toolUseId": "tooluse_YyyMaUTRwYPgNzZQoqfQqi",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "KW-MOI-TRANSFER-18-17",
                  "title": "تحويل الإقامة من القطاع الأهلي إلى القطاع الحكومي",
                  "url": "https://www.moi.gov.kw/main/eservices/residence/procedures/55",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-05T00:19:55.218030+00:00",
                  "sha256": "1504a5b75cd69868a6177722088211ca572d07aa377935917dbb3ed3ece63be3",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    130
                  ]
                },
                "page": 1,
                "total_lines": 130,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/logo-moi.svg <https://www.moi.gov.kw/main/>"
                  },
                  {
                    "line": 2,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ar/state-of-kuwait.svg"
                  },
                  {
                    "line": 3,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ar/ministry-of-interior.svg"
                  },
                  {
                    "line": 4,
                    "text": "<https://www.moi.gov.kw/main>"
                  },
                  {
                    "line": 5,
                    "text": "الرئيسيــة (current) <https://www.moi.gov.kw/main>"
                  },
                  {
                    "line": 6,
                    "text": "الخدمات الإلكترونيـة <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 7,
                    "text": "[image: Information Systems] https://www.moi.gov.kw/main/images/assets/it-comm/ico-it-communications.svg <https://www.moi.gov.kw/main/eservices> الإدارة العامة لنظم المعلومات"
                  },
                  {
                    "line": 8,
                    "text": "<https://www.moi.gov.kw/main/eservices>"
                  },
                  {
                    "line": 9,
                    "text": "[image: Traffic] https://www.moi.gov.kw/main/images/assets/general-traffic/ico-general-traffic.svg <https://www.moi.gov.kw/gdt> الإدارة العامة للمرور <https://www.moi.gov.kw/gdt>"
                  },
                  {
                    "line": 10,
                    "text": "[image: Citizenship] https://www.moi.gov.kw/main/images/assets/citizenship-passport/ico-citizenship-passport.svg"
                  },
                  {
                    "line": 11,
                    "text": "<https://nat.moi.gov.kw/citizenship-passport.nsf/Main?OpenForm&langid=1> الإدارة العامة للجنسية ووثائق السفر"
                  },
                  {
                    "line": 12,
                    "text": "<https://nat.moi.gov.kw/citizenship-passport.nsf/Main?OpenForm&langid=1>"
                  },
                  {
                    "line": 13,
                    "text": "[image: Immigration] https://www.moi.gov.kw/main/images/assets/residency/ico-residence.svg <https://www.moi.gov.kw/main/eservices/residence> الإدارة العامة لشؤون الإقامة"
                  },
                  {
                    "line": 14,
                    "text": "<https://www.moi.gov.kw/main/eservices/residence>"
                  },
                  {
                    "line": 15,
                    "text": "[image: Civil Defence] https://www.moi.gov.kw/main/images/assets/civil-defence/ico-civil-defence.svg <https://www.moi.gov.kw/main/eservices/civildefence> الإدارة العامة للدفاع"
                  },
                  {
                    "line": 16,
                    "text": "المدني <https://www.moi.gov.kw/main/eservices/civildefence>"
                  },
                  {
                    "line": 17,
                    "text": "[image: Service Centres] https://www.moi.gov.kw/main/images/assets/service-centres/ico-service-centre.svg <https://www.moi.gov.kw/main/eservices/servicecentres> الإدارة العامة"
                  },
                  {
                    "line": 18,
                    "text": "لمراكز الخدمة <https://www.moi.gov.kw/main/eservices/servicecentres>"
                  },
                  {
                    "line": 19,
                    "text": "[image: Coast Guard] https://www.moi.gov.kw/main/images/assets/coast-guard/ico-coast-guard.svg <https://nat5.moi.gov.kw/Coast-Guard.nsf/Main?openform&langid=1> الإدارة العامة لخفر"
                  },
                  {
                    "line": 20,
                    "text": "السواحل <https://nat5.moi.gov.kw/Coast-Guard.nsf/Main?openform&langid=1>"
                  },
                  {
                    "line": 21,
                    "text": "[image: Police Affairs] https://www.moi.gov.kw/main/images/assets/ico-shoon-quwa.svg <https://rnt.moi.gov.kw/pas/> الإدارة العامة لشؤون قوة الشرطة <https://rnt.moi.gov.kw/pas/>"
                  },
                  {
                    "line": 22,
                    "text": "[image: Saad Abdullah Police Academy] https://www.moi.gov.kw/main/images/assets/academy/ico-police-academy.svg <https://nat4.moi.gov.kw/saad-abdullah-academy.nsf> أكاديمية سعد"
                  },
                  {
                    "line": 23,
                    "text": "العبدالله للعلوم الأمنية <https://nat4.moi.gov.kw/saad-abdullah-academy.nsf>"
                  },
                  {
                    "line": 24,
                    "text": "[image: Finance] https://www.moi.gov.kw/main/images/assets/finance/ico-finance.svg <https://www.moi.gov.kw/main/eservices/finance> الإدارة العامة للشؤن المالية"
                  },
                  {
                    "line": 25,
                    "text": "<https://www.moi.gov.kw/main/eservices/finance>"
                  },
                  {
                    "line": 26,
                    "text": "[image: Investigations] https://www.moi.gov.kw/main/images/assets/investigations/ico-investigations.svg <https://eservices5.moi.gov.kw/Investigations.nsf> الإدارة العامة للتحقيقات"
                  },
                  {
                    "line": 27,
                    "text": "<https://eservices5.moi.gov.kw/Investigations.nsf>"
                  },
                  {
                    "line": 28,
                    "text": "[image: Training] https://www.moi.gov.kw/main/images/assets/training/ico-training.svg <https://www.moi.gov.kw/main/sections/training> الإدارة العامة للتدريب"
                  },
                  {
                    "line": 29,
                    "text": "<https://www.moi.gov.kw/main/sections/training>"
                  },
                  {
                    "line": 30,
                    "text": "إدارات توعوية <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 31,
                    "text": "[image: Cyber Crime] https://www.moi.gov.kw/main/images/assets/cyber-crime/ico-cyber-crime.svg <https://www.moi.gov.kw/main/sections/cyber-crime> إدارة مكافحة الجرائم الإلكترونية"
                  },
                  {
                    "line": 32,
                    "text": "<https://www.moi.gov.kw/main/sections/cyber-crime>"
                  },
                  {
                    "line": 33,
                    "text": "[image: Juvenile Protection] https://www.moi.gov.kw/main/images/assets/juvenile-protection/ico-juvenile-protection.svg <https://www.moi.gov.kw/main/sections/juvenile-protection>"
                  },
                  {
                    "line": 34,
                    "text": "إدارة حماية الأحداث <https://www.moi.gov.kw/main/sections/juvenile-protection>"
                  },
                  {
                    "line": 35,
                    "text": "[image: Anti Drug] https://www.moi.gov.kw/main/images/assets/anti-drug/ico-anti-drug.svg <https://www.moi.gov.kw/main/sections/anti-drug> الإدارة العامة لمكافحة المخدرات"
                  },
                  {
                    "line": 36,
                    "text": "<https://www.moi.gov.kw/main/sections/anti-drug>"
                  },
                  {
                    "line": 37,
                    "text": "[image: Anti Human Trafficking] https://www.moi.gov.kw/main/images/assets/cyber-crime/ico-cyber-crime.svg <https://www.moi.gov.kw/main/sections/anti-human-trafficking> إدارة حماية"
                  },
                  {
                    "line": 38,
                    "text": "الآداب العامة ومكافحة الإتجار بالأشخاص <https://www.moi.gov.kw/main/sections/anti-human-trafficking>"
                  },
                  {
                    "line": 39,
                    "text": "[image: Security Media Dept] https://www.moi.gov.kw/main/images/assets/security-media/ico-security-media.svg <https://www.moi.gov.kw/main/sections/security-media> الإدارة العامة"
                  },
                  {
                    "line": 40,
                    "text": "للعلاقات والإعلام الأمني <https://www.moi.gov.kw/main/sections/security-media>"
                  },
                  {
                    "line": 41,
                    "text": "[image: Correctional Facilities] https://www.moi.gov.kw/main/images/assets/correctional-facilities/icon-correctional-facilities.svg"
                  },
                  {
                    "line": 42,
                    "text": "<https://eservices2.moi.gov.kw/Correctional-Facilities.nsf/Main?OpenForm&LangID=1> الإداره العامة للمؤسسات الإصلاحية"
                  },
                  {
                    "line": 43,
                    "text": "<https://eservices2.moi.gov.kw/Correctional-Facilities.nsf/Main?OpenForm&LangID=1>"
                  },
                  {
                    "line": 44,
                    "text": "[image: Security Systems] https://www.moi.gov.kw/main/images/assets/security-systems/ico-security-systems.svg <https://www.moi.gov.kw/main/sections/security-systems> الادارة العامة"
                  },
                  {
                    "line": 45,
                    "text": "للأنظمة الأمنية <https://www.moi.gov.kw/main/sections/security-systems>"
                  },
                  {
                    "line": 46,
                    "text": "[image: Training] https://www.moi.gov.kw/main/images/assets/national-security/ico-nat-security.svg <https://www.moi.gov.kw/main/sections/national-security> كلية الأمن الوطني"
                  },
                  {
                    "line": 47,
                    "text": "<https://www.moi.gov.kw/main/sections/national-security>"
                  },
                  {
                    "line": 48,
                    "text": "[image: Administrative Affairs Dept.] https://www.moi.gov.kw/main/images/assets/research-studies/ico-research.svg <https://nat2.moi.gov.kw/GDSRC.nsf> الإدارة العامة لمركز البحوث"
                  },
                  {
                    "line": 49,
                    "text": "والدراسات <https://nat2.moi.gov.kw/GDSRC.nsf>"
                  },
                  {
                    "line": 50,
                    "text": "[image: Administrative Affairs Dept.] https://www.moi.gov.kw/main/images/assets/human-resources/ico-hr.svg <https://www.moi.gov.kw/main/sections/human-resources> الإدارة العامة"
                  },
                  {
                    "line": 51,
                    "text": "للشئون الإدارية <https://www.moi.gov.kw/main/sections/human-resources>"
                  },
                  {
                    "line": 52,
                    "text": "الإصدارات الإلكترونية <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 53,
                    "text": "المجلة الإلكترونية <https://www.moi.gov.kw/main/emagazine> أرشيـف الأخبار <https://www.moi.gov.kw/main/news/archive>"
                  },
                  {
                    "line": 54,
                    "text": "التحقق من الوثائق <https://eservices.moi.gov.kw:45314/verify/qrcode>"
                  },
                  {
                    "line": 55,
                    "text": "يهمنا رايك <https://eservices1.moi.gov.kw/moicus.nsf/moicus?openform&LangID=1>"
                  },
                  {
                    "line": 56,
                    "text": "أرقام الطوارئ <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 57,
                    "text": "منصة المواعيد <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 58,
                    "text": "منصة 'متى' <https://meta.e.gov.kw/> حجز موعد البصمة البيومترية للخليجيين <https://nat2.moi.gov.kw/MOIBioEnrol.nsf/initRequest?OpenForm&LangID=1> حجز مواعيد جوازات السفر المؤقتة"
                  },
                  {
                    "line": 59,
                    "text": "والوثائق <https://nat1.moi.gov.kw/MOIeTPAp.nsf/Request?OpenForm&LangID=1>"
                  },
                  {
                    "line": 60,
                    "text": "English"
                  },
                  {
                    "line": 61,
                    "text": "استمع <https://app-na.readspeaker.com/cgi-bin/rsent?customerid=56&lang=ar_ar&voice=Amir&readclass=content-main>"
                  },
                  {
                    "line": 62,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/logo-residence.svg الادارة العامة لشؤون الإقامة <https://www.moi.gov.kw/main/eservices/residence>"
                  },
                  {
                    "line": 63,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ico-payment.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 64,
                    "text": "دفع الرسوم <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 65,
                    "text": "رسوم التأشيرة <https://www.moi.gov.kw/main/eservices/residence/visa-fees>"
                  },
                  {
                    "line": 66,
                    "text": "رسوم غرامات الهجرة <https://www.moi.gov.kw/main/eservices/residence/fines-enquiry>"
                  },
                  {
                    "line": 67,
                    "text": "رسوم تذاكر المبعدين <https://www.moi.gov.kw/main/eservices/residence/pay-deportation-ticket>"
                  },
                  {
                    "line": 68,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-companies.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 69,
                    "text": "الخدمات الالكترونية للشركات <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 70,
                    "text": "تسجيل الشركات <https://eservices6.moi.gov.kw/RegOrg.nsf/Request?OpenForm&LangId=1>"
                  },
                  {
                    "line": 71,
                    "text": "منصة الخدمات <https://eres.moi.gov.kw/companies?culture=ar>"
                  },
                  {
                    "line": 72,
                    "text": "استعلام عن حالة طلب تسجيل الشركات <https://eservices6.moi.gov.kw/RegOrg.nsf/RequestStatus?openForm&LangID=1>"
                  },
                  {
                    "line": 73,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-individual.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 74,
                    "text": "الخدمات الالكترونية للافراد <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 75,
                    "text": "منصة الخدمات الإلكترونية <https://eres.moi.gov.kw/individual?culture=ar>"
                  },
                  {
                    "line": 76,
                    "text": "استعلام عن حالة التأشيرة <https://kuwaitvisa.moi.gov.kw>"
                  },
                  {
                    "line": 77,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-government.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 78,
                    "text": "الخدمات الالكترونية للحكومة <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 79,
                    "text": "تجديد إقامة الحكومة <https://eres.moi.gov.kw/government?culture=ar>"
                  },
                  {
                    "line": 80,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-procedures.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 81,
                    "text": "التأشيرة السياحية الالكترونية <https://kuwaitvisa.moi.gov.kw>"
                  },
                  {
                    "line": 82,
                    "text": "تقديم طلب تأشيرة السياحية <https://kuwaitvisa.moi.gov.kw>"
                  },
                  {
                    "line": 83,
                    "text": "استعلام عن حالة التأشيرة <https://rnt.moi.gov.kw/esrv/VisaStat.do?lang=arb#mobSec>"
                  },
                  {
                    "line": 84,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-enquire.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 85,
                    "text": "استعلام عن <https://www.moi.gov.kw/main/eservices/residence/procedures/55>"
                  },
                  {
                    "line": 86,
                    "text": "تعديل الاسم اللاتيني <https://eservices2.moi.gov.kw/DataUpdate.nsf/RequestStatus?OpenForm&LangId=1&apt=LN>"
                  },
                  {
                    "line": 87,
                    "text": "نقل معلومات الجواز <https://eservices2.moi.gov.kw/DataUpdate.nsf/RequestStatus?OpenForm&LangId=1&apt=PD>"
                  },
                  {
                    "line": 88,
                    "text": "جاهزية نتيجة الفحص الطبي <https://www.moi.gov.kw/main/eservices/residence/health-check-status>"
                  },
                  {
                    "line": 89,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ico-eform.svg <https://www.moi.gov.kw/main/eservices/residence/services>"
                  },
                  {
                    "line": 90,
                    "text": "النماذج الإلكترونية <https://www.moi.gov.kw/main/eservices/residence/services>"
                  },
                  {
                    "line": 91,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/residency/ico-procedures.svg <https://www.moi.gov.kw/main/content/docs/residence/residency-rules-957.pdf>"
                  },
                  {
                    "line": 92,
                    "text": "Ministerial Decree on the Regulation of the Residence Law قرار وزارى <https://www.moi.gov.kw/main/content/docs/residence/residency-rules-957.pdf>"
                  },
                  {
                    "line": 93,
                    "text": "نقل كفالة من القطاع عمل )مادة 18( إلى القطاع الحكومي )مادة 17("
                  },
                  {
                    "line": 94,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ico-horizontal-bar.svg"
                  },
                  {
                    "line": 95,
                    "text": "1. نموذج طلب نقل الكفالة المعد لذلك موقعا من الكفيل السابق بالتنازل و الجهة الحكومية بالموافقة على التحويل. 2. كتاب من الجهة الحكومية مبينا به المدة المطلوبة. 3. عدد )2( صورة شخصية"
                  },
                  {
                    "line": 96,
                    "text": "خلفية زرقاء قياس 6x4 . 4. اعتماد توقيع الكفيل السابق ساري المفعول و صورة عنه . 5. جواز السفر الأصلي للمكفول . 6. نموذج إلغاء و تحويل إذن العمل الصادر من وزارة الشئون الاجتماعية و"
                  },
                  {
                    "line": 97,
                    "text": "العمل و أمن واقع الحاسب الآلي. 7. شهادة الضمان الصحي . 8. البطاقة المدنية الأصلية . 9. هوية مندوب الجهة الحكومية صادرة من جهة عمله و سارية المفعول."
                  },
                  {
                    "line": 98,
                    "text": "تنزيل الملف <https://www.moi.gov.kw/main/content/docs/residence/residence.pdf>"
                  },
                  {
                    "line": 99,
                    "text": "السابق <javascript:history.go(-1);>"
                  },
                  {
                    "line": 100,
                    "text": "أرقام الطوارئ"
                  },
                  {
                    "line": 101,
                    "text": "×"
                  },
                  {
                    "line": 102,
                    "text": "الشرطة، الإسعاف و قوة الإطفاء"
                  },
                  {
                    "line": 103,
                    "text": "112"
                  },
                  {
                    "line": 104,
                    "text": "الدفاع المدني"
                  },
                  {
                    "line": 105,
                    "text": "1804000"
                  },
                  {
                    "line": 106,
                    "text": "إدارة الجرائم الإلكترونية"
                  },
                  {
                    "line": 107,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 108,
                    "text": "97283939 <https://wa.me/+96597283939>"
                  },
                  {
                    "line": 109,
                    "text": "إدارة العامة لحماية الأحداث"
                  },
                  {
                    "line": 110,
                    "text": "25589535"
                  },
                  {
                    "line": 111,
                    "text": "97283636 [image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 112,
                    "text": "الإدارة العامة لمكافحة المخدرات"
                  },
                  {
                    "line": 113,
                    "text": "1884141"
                  },
                  {
                    "line": 114,
                    "text": "الإدارة العامة لخفر السواحل"
                  },
                  {
                    "line": 115,
                    "text": "1880888"
                  },
                  {
                    "line": 116,
                    "text": "الإدارة العامة للمرور"
                  },
                  {
                    "line": 117,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 118,
                    "text": "99324092 <https://wa.me/+96599324092>"
                  },
                  {
                    "line": 119,
                    "text": "الإدارة العامة للرقابة والتفتيش"
                  },
                  {
                    "line": 120,
                    "text": "25200334"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.",
                  "All retained body text is extracted, including navigation. Links are not fetched sources. Layout, scripts and graphical content are not represented."
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "cachePoint": {
          "type": "default",
          "ttl": "5m"
        }
      }
    ]
  }
]
```

### Attempt outcome

```json
{
  "number": 12,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 78493,
    "output_tokens": 102,
    "total_tokens": 78595,
    "provider_total_tokens": 78595,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 72184,
    "cache_write_input_tokens": 6308
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3550742989999662
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. الآن أقرأ الحزمة الحالية للحفاظ على applicant_fields بالضبط."
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-1/transfer.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_VSGCpRX2zegcdAjalbtMGb",
            "type": "tool_use"
          }
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "tool_use",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 6308,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 72184,
    "cacheReadInputTokens": 72184,
    "cacheWriteInputTokenCount": 6308,
    "cacheWriteInputTokens": 6308,
    "inputTokens": 1,
    "outputTokens": 102,
    "serverToolUsage": {},
    "totalTokens": 78595
  },
  "metrics": {
    "latencyMs": 1967
  }
}
```

### Model text, verbatim

ممتاز. الآن أقرأ الحزمة الحالية للحفاظ على applicant_fields بالضبط.
## API call 13

[Full submitted request](api_calls/013.request.json) · [Native provider response](api_calls/013.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
  }
}
```

### New input messages

23 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "ممتاز. الآن أقرأ الحزمة الحالية للحفاظ على applicant_fields بالضبط."
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-1/transfer.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_VSGCpRX2zegcdAjalbtMGb",
          "type": "tool_use"
        }
      }
    ],
    "role": "assistant"
  },
  {
    "role": "user",
    "content": [
      {
        "toolResult": {
          "toolUseId": "tooluse_VSGCpRX2zegcdAjalbtMGb",
          "content": [
            {
              "json": {
                "revision": 1,
                "versions": [
                  {
                    "revision": 1,
                    "directory": "bundle/revision-1",
                    "files": [
                      {
                        "path": "bundle/revision-1/readiness.md",
                        "sha256": "88f2114ce7505073b4b4b63cee73ba43a32f263d6e06cf0b264c3f6d7848c212",
                        "bytes": 9309
                      },
                      {
                        "path": "bundle/revision-1/residence.pdf",
                        "sha256": "9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22",
                        "bytes": 1734477
                      },
                      {
                        "path": "bundle/revision-1/transfer.json",
                        "sha256": "26ad8d36aa7a4b5edd40ffccef999c92b3ac378a3dfc359bfea604a40cab690d",
                        "bytes": 5715
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/transfer.json",
                "content": "{\n  \"from_article\": 17,\n  \"to_article\": 18,\n  \"requirements\": [\n    {\n      \"seq\": 1,\n      \"item\": \"نموذج طلب نقل الإقامة المُعدّ لذلك\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:95\",\n      \"notes\": \"النموذج الرسمي (residence.pdf) الصادر عن وزارة الداخلية — الإدارة العامة لشؤون الإقامة\"\n    },\n    {\n      \"seq\": 2,\n      \"item\": \"كتاب من الجهة الحكومية بالموافقة على نقل الكفالة مُبيَّناً به تاريخ انتهاء الخدمة\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:95\",\n      \"notes\": \"يجب أن يتضمن الكتاب صراحةً تاريخ انتهاء الخدمة في الجهة الحكومية\"\n    },\n    {\n      \"seq\": 3,\n      \"item\": \"عدد (2) صورة شخصية خلفية زرقاء قياس 6×4\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:95\",\n      \"notes\": \"خلفية زرقاء، مقاس 4×6 سم أو كما يُفسّره موظف الاستقبال\"\n    },\n    {\n      \"seq\": 4,\n      \"item\": \"جواز السفر الأصلي وصورة عنه\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:95-96\",\n      \"notes\": \"أصل الجواز مطلوب مع صورة؛ تحقق من صلاحية الجواز قبل التقديم\"\n    },\n    {\n      \"seq\": 5,\n      \"item\": \"إذن العمل الصادر من وزارة الشؤون الاجتماعية والعمل أو من واقع الحاسب الآلي\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:96\",\n      \"notes\": \"يقبل الإذن الورقي الصادر من الوزارة أو مطبوعة النظام الإلكتروني\"\n    },\n    {\n      \"seq\": 6,\n      \"item\": \"صحيفة الحالة الجنائية\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:96\",\n      \"notes\": \"لم تُحدد الوثيقة جهة إصدار الصحيفة (كويتية أم من بلد المنشأ)\"\n    },\n    {\n      \"seq\": 7,\n      \"item\": \"شهادة الضمان الصحي\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:96\",\n      \"notes\": \"لم تُحدد الوثيقة الجهة المُصدِرة أو المستوى المطلوب من الضمان\"\n    },\n    {\n      \"seq\": 8,\n      \"item\": \"جوازات سفر المشمولين بكفالة الموظف وبطاقاتهم المدنية\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:96-97\",\n      \"notes\": \"يخص المرافقين المسجلين تحت كفالة نفس الموظف\"\n    },\n    {\n      \"seq\": 9,\n      \"item\": \"البطاقة المدنية الأصلية\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:97\",\n      \"notes\": \"أصل البطاقة المدنية للمقيم نفسه\"\n    },\n    {\n      \"seq\": 10,\n      \"item\": \"اعتماد التوقيع ساري المفعول وصورة عنه\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:97\",\n      \"notes\": \"لم تُحدد الوثيقة الجهة المُصدِرة لاعتماد التوقيع ولا مدة صلاحيته\"\n    },\n    {\n      \"seq\": 11,\n      \"item\": \"صورة هوية المندوب\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:97\",\n      \"notes\": \"مطلوب فقط عند تقديم الطلب بالنيابة عن صاحب الشأن\"\n    }\n  ],\n  \"applicant_fields\": {\n    \"resident_name\": null,\n    \"civil_id\": null,\n    \"passport_number\": null,\n    \"sponsor\": null,\n    \"employment_end_date\": null,\n    \"requested_duration\": null\n  },\n  \"unknowns\": [\n    {\n      \"id\": \"U1\",\n      \"topic\": \"الرسوم المالية\",\n      \"detail\": \"لا تذكر صفحة الإجراء أي مبلغ للرسوم؛ الرسوم تُتيح إدارة شؤون الإقامة استفساراً منفصلاً\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:65\"\n    },\n    {\n      \"id\": \"U2\",\n      \"topic\": \"مدة معالجة الطلب\",\n      \"detail\": \"لا تُذكر في الوثيقة أي مدة زمنية لإتمام إجراء التحويل\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:93-98\"\n    },\n    {\n      \"id\": \"U3\",\n      \"topic\": \"صحيفة الحالة الجنائية — الجهة المُصدِرة\",\n      \"detail\": \"لم تُحدد الوثيقة ما إذا كانت الصحيفة تُستخرج من داخل الكويت أم من بلد المنشأ\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:96\"\n    },\n    {\n      \"id\": \"U4\",\n      \"topic\": \"شهادة الضمان الصحي — المستوى والجهة\",\n      \"detail\": \"لا تُحدد الوثيقة نوع الضمان الصحي المقبول ولا جهة إصداره\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:96\"\n    },\n    {\n      \"id\": \"U5\",\n      \"topic\": \"اعتماد التوقيع — الجهة والصلاحية\",\n      \"detail\": \"لا تُحدد الوثيقة من أي جهة يُعتمد التوقيع ولا المدة التي تظل فيها نافذة\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:97\"\n    },\n    {\n      \"id\": \"U6\",\n      \"topic\": \"قبول تقديم الطلب إلكترونياً\",\n      \"detail\": \"الصفحة الرسمية لا تنصّ على إمكانية تقديم طلب التحويل 17→18 عبر منصة الخدمات الإلكترونية؛ يتضح وجود منصة للخدمات ولكن غير مؤكد قبولها لهذا الإجراء تحديداً\",\n      \"source\": \"KW-MOI-TRANSFER-17-18#p1:74-75\"\n    },\n    {\n      \"id\": \"U7\",\n      \"topic\": \"تاريخ سريان الإجراء / تحديثه\",\n      \"detail\": \"لا يوجد تاريخ نشر أو سريان مثبت في الوثيقة المحفوظة؛ توقيت الأرشفة 2026-11-05 ولا يُثبت الصلاحية الراهنة\",\n      \"source\": \"KW-MOI-TRANSFER-17-18\"\n    }\n  ]\n}\n"
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "cachePoint": {
          "type": "default",
          "ttl": "5m"
        }
      }
    ]
  }
]
```

### Attempt outcome

```json
{
  "number": 13,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 81379,
    "output_tokens": 7510,
    "total_tokens": 88889,
    "provider_total_tokens": 88889,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 78492,
    "cache_write_input_tokens": 2886
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 62.07213841600003
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لدي كل ما أحتاجه. أُنشئ المراجعة الجديدة الآن مع الملاحظات الدقيقة للفروق."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "transfer-18-17-bundle-v2",
              "expected_revision": 1,
              "copies": [
                {
                  "document_id": "KW-MOI-RESIDENCE-FORM",
                  "name": "residence.pdf"
                }
              ],
              "texts": [
                {
                  "name": "transfer.json",
                  "content": "{\n  \"from_article\": 18,\n  \"to_article\": 17,\n  \"requirements\": [\n    {\n      \"seq\": 1,\n      \"item\": \"نموذج طلب نقل الكفالة المُعدّ لذلك، موقَّعاً من الكفيل السابق بالتنازل والجهة الحكومية بالموافقة على التحويل\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95\",\n      \"notes\": \"النموذج الرسمي (residence.pdf) ذاته، لكن يشترط هنا توقيع الكفيل الأهلي السابق على التنازل — هذا الشرط غائب في الاتجاه المعاكس\"\n    },\n    {\n      \"seq\": 2,\n      \"item\": \"كتاب من الجهة الحكومية مُبيَّناً به المدة المطلوبة\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95\",\n      \"notes\": \"يختلف عن الاتجاه المعاكس: هنا الكتاب يُبيّن المدة المطلوبة (أي مدة الإقامة الحكومية الجديدة)، لا تاريخ انتهاء خدمة سابقة\"\n    },\n    {\n      \"seq\": 3,\n      \"item\": \"عدد (2) صورة شخصية خلفية زرقاء قياس 6×4\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95-96\",\n      \"notes\": \"متطلب مشترك مع الاتجاه المعاكس بالمواصفات ذاتها\"\n    },\n    {\n      \"seq\": 4,\n      \"item\": \"اعتماد توقيع الكفيل السابق (الأهلي) ساري المفعول وصورة عنه\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:96\",\n      \"notes\": \"هذا البند خاص بهذا الاتجاه: اعتماد توقيع الكفيل الأهلي المتنازل — في الاتجاه المعاكس لا يوجد مقابل له لأن الكفيل كان حكومياً\"\n    },\n    {\n      \"seq\": 5,\n      \"item\": \"جواز السفر الأصلي للمكفول\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:96\",\n      \"notes\": \"أصل الجواز فقط دون ذكر صورة — يختلف عن الاتجاه المعاكس الذي اشترط الأصل وصورة عنه معاً\"\n    },\n    {\n      \"seq\": 6,\n      \"item\": \"نموذج إلغاء وتحويل إذن العمل الصادر من وزارة الشؤون الاجتماعية والعمل أو من واقع الحاسب الآلي\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:96-97\",\n      \"notes\": \"يختلف عن الاتجاه المعاكس: هنا المطلوب نموذج إلغاء وتحويل (لا مجرد إذن عمل)، مما يعني إنهاء إذن العمل الأهلي القائم\"\n    },\n    {\n      \"seq\": 7,\n      \"item\": \"شهادة الضمان الصحي\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:97\",\n      \"notes\": \"متطلب مشترك مع الاتجاه المعاكس؛ لم تُحدد الجهة المُصدِرة ولا المستوى المطلوب\"\n    },\n    {\n      \"seq\": 8,\n      \"item\": \"البطاقة المدنية الأصلية\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:97\",\n      \"notes\": \"متطلب مشترك مع الاتجاه المعاكس\"\n    },\n    {\n      \"seq\": 9,\n      \"item\": \"هوية مندوب الجهة الحكومية صادرة من جهة عمله وسارية المفعول\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:97\",\n      \"notes\": \"هذا البند خاص بهذا الاتجاه وله شرط مزدوج: صادرة من جهة العمل الحكومي وسارية المفعول — في الاتجاه المعاكس كان المطلوب فقط صورة هوية مندوب\"\n    }\n  ],\n  \"applicant_fields\": {\n    \"resident_name\": null,\n    \"civil_id\": null,\n    \"passport_number\": null,\n    \"sponsor\": null,\n    \"employment_end_date\": null,\n    \"requested_duration\": null\n  },\n  \"unknowns\": [\n    {\n      \"id\": \"U1\",\n      \"topic\": \"الرسوم المالية\",\n      \"detail\": \"لا تذكر صفحة الإجراء أي مبلغ للرسوم؛ الرسوم تُتيح إدارة شؤون الإقامة استفساراً منفصلاً\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:64-67\"\n    },\n    {\n      \"id\": \"U2\",\n      \"topic\": \"مدة معالجة الطلب\",\n      \"detail\": \"لا تُذكر في الوثيقة أي مدة زمنية لإتمام إجراء التحويل\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:93-98\"\n    },\n    {\n      \"id\": \"U3\",\n      \"topic\": \"صحيفة الحالة الجنائية — غير مذكورة في هذا الاتجاه\",\n      \"detail\": \"صحيفة الحالة الجنائية كانت مطلوبة صراحةً في الاتجاه 17→18 لكنها لم تَرِد في قائمة متطلبات الاتجاه 18→17. يحتاج هذا التحقق من الإدارة مباشرةً\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95-97\"\n    },\n    {\n      \"id\": \"U4\",\n      \"topic\": \"جوازات المرافقين وبطاقاتهم — غير مذكورة في هذا الاتجاه\",\n      \"detail\": \"جوازات المشمولين بالكفالة وبطاقاتهم كانت مطلوبة في الاتجاه 17→18 لكنها لم ترد في الاتجاه 18→17. يُستحسن التحقق من الإدارة\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95-97\"\n    },\n    {\n      \"id\": \"U5\",\n      \"topic\": \"اعتماد توقيع الكفيل الأهلي — الجهة والصلاحية\",\n      \"detail\": \"لم تُحدد الوثيقة من أي جهة يُعتمد توقيع الكفيل الأهلي السابق ولا المدة التي يظل فيها نافذاً\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:96\"\n    },\n    {\n      \"id\": \"U6\",\n      \"topic\": \"شهادة الضمان الصحي — النوع والجهة\",\n      \"detail\": \"لا تُحدد الوثيقة نوع الضمان الصحي المقبول ولا جهة إصداره في سياق الانتقال إلى القطاع الحكومي\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:97\"\n    },\n    {\n      \"id\": \"U7\",\n      \"topic\": \"قبول تقديم الطلب إلكترونياً\",\n      \"detail\": \"الصفحة الرسمية لا تنصّ على إمكانية تقديم هذا الإجراء عبر منصة الخدمات الإلكترونية؛ تتوفر خدمة تجديد إقامة الحكومة إلكترونياً لكن التحويل 18→17 غير مؤكد التقديم عبر المنصة\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:74-79\"\n    },\n    {\n      \"id\": \"U8\",\n      \"topic\": \"تاريخ سريان الإجراء / تحديثه\",\n      \"detail\": \"لا يوجد تاريخ نشر أو سريان مثبت في الوثيقة المحفوظة؛ توقيت الأرشفة 2026-11-05 ولا يُثبت الصلاحية الراهنة\",\n      \"source\": \"KW-MOI-TRANSFER-18-17\"\n    }\n  ]\n}\n"
                },
                {
                  "name": "readiness.md",
                  "content": "# دليل الاستعداد — تحويل الإقامة من المادة 18 (أهلي) إلى المادة 17 (حكومي)\n**المصدر الرسمي:** وزارة الداخلية — الإدارة العامة لشؤون الإقامة  \n**رابط الإجراء:** https://www.moi.gov.kw/main/eservices/residence/procedures/55  \n**تاريخ الأرشفة:** 2026-11-05 (لا يُثبت صلاحية المعلومات في وقت التقديم)\n\n---\n\n## 1. متطلبات التحويل 18 → 17 كما وردت في المصدر الرسمي\n\nأوردت صفحة الإجراء الرسمية [[KW-MOI-TRANSFER-18-17#p1:95-97]] تسعة متطلبات:\n\n| # | المستند / الإجراء | ملاحظة تحريرية |\n|---|---|---|\n| 1 | **نموذج طلب نقل الكفالة** موقَّعاً من الكفيل الأهلي السابق **بالتنازل** والجهة الحكومية **بالموافقة** | توقيعان مشتركان مطلوبان على النموذج ذاته |\n| 2 | **كتاب من الجهة الحكومية** مُبيَّناً به المدة المطلوبة | المدة المقصودة هي مدة الإقامة الحكومية الجديدة |\n| 3 | **صورتان شخصيتان** خلفية زرقاء قياس 6×4 | مواصفات مطابقة للاتجاه المعاكس |\n| 4 | **اعتماد توقيع الكفيل الأهلي السابق** ساري المفعول + صورة عنه | بند حصري بهذا الاتجاه — لا مقابل له في 17→18 |\n| 5 | **جواز السفر الأصلي للمكفول** | هنا أصل فقط — الاتجاه المعاكس طلب أصلاً وصورة |\n| 6 | **نموذج إلغاء وتحويل إذن العمل** الصادر من وزارة الشؤون أو الحاسب الآلي | هنا إلغاء + تحويل (لا إذن عمل جديد فحسب) |\n| 7 | **شهادة الضمان الصحي** | لم تُحدد الجهة ← يحتاج تحققاً (U6) |\n| 8 | **البطاقة المدنية الأصلية** | للمكفول نفسه |\n| 9 | **هوية مندوب الجهة الحكومية** صادرة من جهة عمله وسارية المفعول | شرط مزدوج: من جهة العمل + سارية — أشد من نظيره في 17→18 |\n\n---\n\n## 2. فروق جوهرية عن الاتجاه المعاكس (17 → 18)\n\n| البند | الاتجاه 17→18 [[KW-MOI-TRANSFER-17-18#p1:95-97]] | الاتجاه 18→17 [[KW-MOI-TRANSFER-18-17#p1:95-97]] |\n|---|---|---|\n| **توقيع الكفيل على النموذج** | لم يُشترط توقيع الكفيل الحكومي السابق على التنازل | مطلوب توقيع الكفيل الأهلي السابق صراحةً بالتنازل |\n| **كتاب الجهة الحكومية** | يُبيّن تاريخ انتهاء الخدمة | يُبيّن المدة المطلوبة للإقامة الجديدة |\n| **اعتماد التوقيع** | اعتماد توقيع (غير محدد المرجع) | اعتماد توقيع **الكفيل الأهلي السابق** تحديداً |\n| **جواز السفر** | أصل + صورة | أصل فقط |\n| **إذن العمل** | إذن العمل الحالي | نموذج إلغاء وتحويل (إنهاء الإذن الأهلي القائم) |\n| **صحيفة الحالة الجنائية** | مطلوبة صراحةً | غير مذكورة ← يحتاج تحققاً (U3) |\n| **جوازات المرافقين وبطاقاتهم** | مطلوبة صراحةً | غير مذكورة ← يحتاج تحققاً (U4) |\n| **هوية المندوب** | صورة هوية المندوب (مطلق) | هوية مندوب الجهة الحكومية من جهة عمله + سارية |\n| **عدد البنود** | 11 بنداً | 9 بنود |\n\n> ⚠️ **ملاحظة جوهرية:** الفارق الأكبر أن الاتجاه 18→17 يتطلب تنسيقاً **مسبقاً** مع طرفين في آنٍ واحد: الكفيل الأهلي (للحصول على توقيعه المعتمد بالتنازل) والجهة الحكومية (للحصول على كتاب القبول). هذا يختلف عن 17→18 الذي يكفي فيه كتاب الجهة الحكومية وحده عن الكفيل السابق.\n\n---\n\n## 3. النموذج الرسمي — مسؤولية أجزائه\n\nالنموذج `residence.pdf` [[KW-MOI-RESIDENCE-FORM]] مشترك بين الاتجاهين، وتختلف جهة التعبئة حسب القسم:\n\n### الصفحة الأولى\n\n**بيانات المقيم** [[KW-MOI-RESIDENCE-FORM#p1:6-15]]  \nيُعبئها **مقدم الطلب أو المكفول**:\n- الرقم المدني، تاريخ الميلاد، الجنس، الاسم الكامل\n- رقم جواز السفر، نوعه، تواريخ الإصدار والانتهاء، الجنسية، المهنة\n\n**نوع الإقامة والإجراء** [[KW-MOI-RESIDENCE-FORM#p1:131-138]]  \nيُعبأ عبر قوائم منسدلة:\n- حقل `restype` (نوع الإقامة): اختر **\"17 حكومة\"** للوصول إلى المادة 17\n- حقل `Dropdown1` (نوع الإجراء): اختر **\"نقل كفالة\"**\n- حقل `EntrType` (نوع الدخول): اختر **\"عمل بالحكومة\"**\n\n**بيانات الكفيل الحكومي الجديد** [[KW-MOI-RESIDENCE-FORM#p1:16-26]]  \nيُعبئها **ممثل الجهة الحكومية الجديدة**:\n- الرقم المدني أو رقم الشخصية الاعتبارية\n- الاسم / الجهة، البريد الإلكتروني، الرقم الآلي للعنوان\n- المحافظة، المنطقة، القطعة، الشارع، المبنى، الهاتف\n\n**قسم المتنازِل (الكفيل الأهلي السابق)** [[KW-MOI-RESIDENCE-FORM#p1:37-47]]  \nيُعبئه ويُوقّع عليه **الكفيل الأهلي السابق**:\n- رقمه المدني\n- توقيعه وختمه الرسمي\n- اسمه / الجهة\n\n**إقرار وتعهد** [[KW-MOI-RESIDENCE-FORM#p1:27-92]]  \nيُوقّع عليه **الكفيل الحكومي الجديد** (أو مقدم الطلب بالنيابة عنه)، ويتضمن:\n- الإقرار بصحة البيانات\n- التعهد بإعادة المقيم عند انتهاء الإقامة\n- التعهد بخلوه من السوابق والأهلية الصحية\n- الالتزام بقانون إقامة الأجانب\n\nيُختم الطلب بـ: **اسم وتوقيع مقدم الطلب + ختم صاحب العمل (الجهة الحكومية)** [[KW-MOI-RESIDENCE-FORM#p1:57]]\n\n### الصفحة الثانية\n\n**بيانات المرافقين** [[KW-MOI-RESIDENCE-FORM#p2:1-12]]  \nيُعبئها **مقدم الطلب** (حتى 10 مرافقين): الاسم، تاريخ الميلاد، صلة القرابة، الجنس.\n\n**للاستعمال الرسمي فقط** [[KW-MOI-RESIDENCE-FORM#p2:13-18]]  \n⛔ لا يُعبئها مقدم الطلب بأي حال: تُعبأ حصراً من موظفي إدارة شؤون الإقامة.\n\n---\n\n## 4. مواطن عدم اليقين — تحقق قبل التعبئة أو التقديم\n\n### U3 — صحيفة الحالة الجنائية (غير مذكورة في هذا الاتجاه)\nوردت صراحةً في 17→18 [[KW-MOI-TRANSFER-17-18#p1:96]] لكنها غائبة عن قائمة 18→17 [[KW-MOI-TRANSFER-18-17#p1:95-97]].  \n**اللازم:** التحقق من الإدارة هل تُطلب فعلياً أم لا.\n\n### U4 — جوازات المرافقين وبطاقاتهم (غير مذكورة في هذا الاتجاه)\nوردت في 17→18 [[KW-MOI-TRANSFER-17-18#p1:96-97]] لكنها غائبة عن 18→17 [[KW-MOI-TRANSFER-18-17#p1:95-97]].  \n**اللازم:** التحقق من الإدارة إذا كان المقيم لديه مرافقون.\n\n### U5 — اعتماد توقيع الكفيل الأهلي: الجهة والصلاحية\nلم تُحدد الوثيقة [[KW-MOI-TRANSFER-18-17#p1:96]] الجهة المُعتمِدة للتوقيع ولا مدة صلاحيته.  \n**اللازم:** الاستفسار من الإدارة أو الرجوع إلى الكفيل الأهلي للتأكد مسبقاً.\n\n### U6 — شهادة الضمان الصحي: النوع والجهة\nلم تُحدد الوثيقة [[KW-MOI-TRANSFER-18-17#p1:97]] نوع الضمان المقبول في سياق الانتقال إلى الحكومي.  \n**اللازم:** الاستفسار من الجهة الحكومية المستقبِلة أو إدارة شؤون الإقامة.\n\n### U1 — الرسوم المالية\nلا تُذكر أي مبالغ في صفحة الإجراء [[KW-MOI-TRANSFER-18-17#p1:64-67]].  \n**اللازم:** الاستعلام عبر رابط رسوم التأشيرة أو الحضور المسبق.\n\n### U7 — إمكانية التقديم إلكترونياً\nتتوفر منصة خدمات إلكترونية للحكومة [[KW-MOI-TRANSFER-18-17#p1:77-79]] لكنها تُذكر لـ\"تجديد إقامة الحكومة\" لا لنقل الكفالة 18→17.  \n**اللازم:** التحقق من https://eres.moi.gov.kw/government?culture=ar قبل افتراض الحضور الشخصي أو عدمه.\n\n### U8 — صلاحية المعلومات\nلا يوجد تاريخ نشر مثبت في الوثيقة المحفوظة [[KW-MOI-TRANSFER-18-17]].  \n**اللازم:** التحقق من الصفحة الرسمية https://www.moi.gov.kw/main/eservices/residence/procedures/55 قبل كل تقديم.\n\n---\n\n## 5. مسار التقديم المُستنتَج من الوثيقة\n\n1. **الحصول على موافقة الجهة الحكومية** وكتابها المتضمن المدة المطلوبة.\n2. **الحصول على توقيع الكفيل الأهلي السابق** المعتمد بالتنازل (مع التحقق من جهة الاعتماد — U5).\n3. تجهيز جميع المستندات المدرجة في القسم 1.\n4. تعبئة نموذج `residence.pdf` وفق مسؤوليات الأقسام في القسم 3.\n5. التحقق من بنود U3 وU4 وU6 قبل التقديم.\n6. التقديم لدى إدارة شؤون الإقامة (مع التحقق من U7 بشأن التقديم الإلكتروني).\n7. دفع الرسوم المقررة (مع التحقق من U1).\n\n---\n\n*أُعدَّت هذه الحزمة استناداً إلى الوثائق الرسمية المحفوظة. لا تُغني عن استشارة الإدارة العامة لشؤون الإقامة للتحقق من المتطلبات الراهنة.*\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_MmlxgSHfyYDrVSfhGdLUa3",
            "type": "tool_use"
          }
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "tool_use",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 2886,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 78492,
    "cacheReadInputTokens": 78492,
    "cacheWriteInputTokenCount": 2886,
    "cacheWriteInputTokens": 2886,
    "inputTokens": 1,
    "outputTokens": 7510,
    "serverToolUsage": {},
    "totalTokens": 88889
  },
  "metrics": {
    "latencyMs": 61639
  }
}
```

### Model text, verbatim

لدي كل ما أحتاجه. أُنشئ المراجعة الجديدة الآن مع الملاحظات الدقيقة للفروق.
## API call 14

[Full submitted request](api_calls/014.request.json) · [Native provider response](api_calls/014.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
  }
}
```

### New input messages

25 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "لدي كل ما أحتاجه. أُنشئ المراجعة الجديدة الآن مع الملاحظات الدقيقة للفروق."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "transfer-18-17-bundle-v2",
            "expected_revision": 1,
            "copies": [
              {
                "document_id": "KW-MOI-RESIDENCE-FORM",
                "name": "residence.pdf"
              }
            ],
            "texts": [
              {
                "name": "transfer.json",
                "content": "{\n  \"from_article\": 18,\n  \"to_article\": 17,\n  \"requirements\": [\n    {\n      \"seq\": 1,\n      \"item\": \"نموذج طلب نقل الكفالة المُعدّ لذلك، موقَّعاً من الكفيل السابق بالتنازل والجهة الحكومية بالموافقة على التحويل\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95\",\n      \"notes\": \"النموذج الرسمي (residence.pdf) ذاته، لكن يشترط هنا توقيع الكفيل الأهلي السابق على التنازل — هذا الشرط غائب في الاتجاه المعاكس\"\n    },\n    {\n      \"seq\": 2,\n      \"item\": \"كتاب من الجهة الحكومية مُبيَّناً به المدة المطلوبة\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95\",\n      \"notes\": \"يختلف عن الاتجاه المعاكس: هنا الكتاب يُبيّن المدة المطلوبة (أي مدة الإقامة الحكومية الجديدة)، لا تاريخ انتهاء خدمة سابقة\"\n    },\n    {\n      \"seq\": 3,\n      \"item\": \"عدد (2) صورة شخصية خلفية زرقاء قياس 6×4\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95-96\",\n      \"notes\": \"متطلب مشترك مع الاتجاه المعاكس بالمواصفات ذاتها\"\n    },\n    {\n      \"seq\": 4,\n      \"item\": \"اعتماد توقيع الكفيل السابق (الأهلي) ساري المفعول وصورة عنه\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:96\",\n      \"notes\": \"هذا البند خاص بهذا الاتجاه: اعتماد توقيع الكفيل الأهلي المتنازل — في الاتجاه المعاكس لا يوجد مقابل له لأن الكفيل كان حكومياً\"\n    },\n    {\n      \"seq\": 5,\n      \"item\": \"جواز السفر الأصلي للمكفول\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:96\",\n      \"notes\": \"أصل الجواز فقط دون ذكر صورة — يختلف عن الاتجاه المعاكس الذي اشترط الأصل وصورة عنه معاً\"\n    },\n    {\n      \"seq\": 6,\n      \"item\": \"نموذج إلغاء وتحويل إذن العمل الصادر من وزارة الشؤون الاجتماعية والعمل أو من واقع الحاسب الآلي\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:96-97\",\n      \"notes\": \"يختلف عن الاتجاه المعاكس: هنا المطلوب نموذج إلغاء وتحويل (لا مجرد إذن عمل)، مما يعني إنهاء إذن العمل الأهلي القائم\"\n    },\n    {\n      \"seq\": 7,\n      \"item\": \"شهادة الضمان الصحي\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:97\",\n      \"notes\": \"متطلب مشترك مع الاتجاه المعاكس؛ لم تُحدد الجهة المُصدِرة ولا المستوى المطلوب\"\n    },\n    {\n      \"seq\": 8,\n      \"item\": \"البطاقة المدنية الأصلية\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:97\",\n      \"notes\": \"متطلب مشترك مع الاتجاه المعاكس\"\n    },\n    {\n      \"seq\": 9,\n      \"item\": \"هوية مندوب الجهة الحكومية صادرة من جهة عمله وسارية المفعول\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:97\",\n      \"notes\": \"هذا البند خاص بهذا الاتجاه وله شرط مزدوج: صادرة من جهة العمل الحكومي وسارية المفعول — في الاتجاه المعاكس كان المطلوب فقط صورة هوية مندوب\"\n    }\n  ],\n  \"applicant_fields\": {\n    \"resident_name\": null,\n    \"civil_id\": null,\n    \"passport_number\": null,\n    \"sponsor\": null,\n    \"employment_end_date\": null,\n    \"requested_duration\": null\n  },\n  \"unknowns\": [\n    {\n      \"id\": \"U1\",\n      \"topic\": \"الرسوم المالية\",\n      \"detail\": \"لا تذكر صفحة الإجراء أي مبلغ للرسوم؛ الرسوم تُتيح إدارة شؤون الإقامة استفساراً منفصلاً\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:64-67\"\n    },\n    {\n      \"id\": \"U2\",\n      \"topic\": \"مدة معالجة الطلب\",\n      \"detail\": \"لا تُذكر في الوثيقة أي مدة زمنية لإتمام إجراء التحويل\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:93-98\"\n    },\n    {\n      \"id\": \"U3\",\n      \"topic\": \"صحيفة الحالة الجنائية — غير مذكورة في هذا الاتجاه\",\n      \"detail\": \"صحيفة الحالة الجنائية كانت مطلوبة صراحةً في الاتجاه 17→18 لكنها لم تَرِد في قائمة متطلبات الاتجاه 18→17. يحتاج هذا التحقق من الإدارة مباشرةً\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95-97\"\n    },\n    {\n      \"id\": \"U4\",\n      \"topic\": \"جوازات المرافقين وبطاقاتهم — غير مذكورة في هذا الاتجاه\",\n      \"detail\": \"جوازات المشمولين بالكفالة وبطاقاتهم كانت مطلوبة في الاتجاه 17→18 لكنها لم ترد في الاتجاه 18→17. يُستحسن التحقق من الإدارة\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:95-97\"\n    },\n    {\n      \"id\": \"U5\",\n      \"topic\": \"اعتماد توقيع الكفيل الأهلي — الجهة والصلاحية\",\n      \"detail\": \"لم تُحدد الوثيقة من أي جهة يُعتمد توقيع الكفيل الأهلي السابق ولا المدة التي يظل فيها نافذاً\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:96\"\n    },\n    {\n      \"id\": \"U6\",\n      \"topic\": \"شهادة الضمان الصحي — النوع والجهة\",\n      \"detail\": \"لا تُحدد الوثيقة نوع الضمان الصحي المقبول ولا جهة إصداره في سياق الانتقال إلى القطاع الحكومي\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:97\"\n    },\n    {\n      \"id\": \"U7\",\n      \"topic\": \"قبول تقديم الطلب إلكترونياً\",\n      \"detail\": \"الصفحة الرسمية لا تنصّ على إمكانية تقديم هذا الإجراء عبر منصة الخدمات الإلكترونية؛ تتوفر خدمة تجديد إقامة الحكومة إلكترونياً لكن التحويل 18→17 غير مؤكد التقديم عبر المنصة\",\n      \"source\": \"KW-MOI-TRANSFER-18-17#p1:74-79\"\n    },\n    {\n      \"id\": \"U8\",\n      \"topic\": \"تاريخ سريان الإجراء / تحديثه\",\n      \"detail\": \"لا يوجد تاريخ نشر أو سريان مثبت في الوثيقة المحفوظة؛ توقيت الأرشفة 2026-11-05 ولا يُثبت الصلاحية الراهنة\",\n      \"source\": \"KW-MOI-TRANSFER-18-17\"\n    }\n  ]\n}\n"
              },
              {
                "name": "readiness.md",
                "content": "# دليل الاستعداد — تحويل الإقامة من المادة 18 (أهلي) إلى المادة 17 (حكومي)\n**المصدر الرسمي:** وزارة الداخلية — الإدارة العامة لشؤون الإقامة  \n**رابط الإجراء:** https://www.moi.gov.kw/main/eservices/residence/procedures/55  \n**تاريخ الأرشفة:** 2026-11-05 (لا يُثبت صلاحية المعلومات في وقت التقديم)\n\n---\n\n## 1. متطلبات التحويل 18 → 17 كما وردت في المصدر الرسمي\n\nأوردت صفحة الإجراء الرسمية [[KW-MOI-TRANSFER-18-17#p1:95-97]] تسعة متطلبات:\n\n| # | المستند / الإجراء | ملاحظة تحريرية |\n|---|---|---|\n| 1 | **نموذج طلب نقل الكفالة** موقَّعاً من الكفيل الأهلي السابق **بالتنازل** والجهة الحكومية **بالموافقة** | توقيعان مشتركان مطلوبان على النموذج ذاته |\n| 2 | **كتاب من الجهة الحكومية** مُبيَّناً به المدة المطلوبة | المدة المقصودة هي مدة الإقامة الحكومية الجديدة |\n| 3 | **صورتان شخصيتان** خلفية زرقاء قياس 6×4 | مواصفات مطابقة للاتجاه المعاكس |\n| 4 | **اعتماد توقيع الكفيل الأهلي السابق** ساري المفعول + صورة عنه | بند حصري بهذا الاتجاه — لا مقابل له في 17→18 |\n| 5 | **جواز السفر الأصلي للمكفول** | هنا أصل فقط — الاتجاه المعاكس طلب أصلاً وصورة |\n| 6 | **نموذج إلغاء وتحويل إذن العمل** الصادر من وزارة الشؤون أو الحاسب الآلي | هنا إلغاء + تحويل (لا إذن عمل جديد فحسب) |\n| 7 | **شهادة الضمان الصحي** | لم تُحدد الجهة ← يحتاج تحققاً (U6) |\n| 8 | **البطاقة المدنية الأصلية** | للمكفول نفسه |\n| 9 | **هوية مندوب الجهة الحكومية** صادرة من جهة عمله وسارية المفعول | شرط مزدوج: من جهة العمل + سارية — أشد من نظيره في 17→18 |\n\n---\n\n## 2. فروق جوهرية عن الاتجاه المعاكس (17 → 18)\n\n| البند | الاتجاه 17→18 [[KW-MOI-TRANSFER-17-18#p1:95-97]] | الاتجاه 18→17 [[KW-MOI-TRANSFER-18-17#p1:95-97]] |\n|---|---|---|\n| **توقيع الكفيل على النموذج** | لم يُشترط توقيع الكفيل الحكومي السابق على التنازل | مطلوب توقيع الكفيل الأهلي السابق صراحةً بالتنازل |\n| **كتاب الجهة الحكومية** | يُبيّن تاريخ انتهاء الخدمة | يُبيّن المدة المطلوبة للإقامة الجديدة |\n| **اعتماد التوقيع** | اعتماد توقيع (غير محدد المرجع) | اعتماد توقيع **الكفيل الأهلي السابق** تحديداً |\n| **جواز السفر** | أصل + صورة | أصل فقط |\n| **إذن العمل** | إذن العمل الحالي | نموذج إلغاء وتحويل (إنهاء الإذن الأهلي القائم) |\n| **صحيفة الحالة الجنائية** | مطلوبة صراحةً | غير مذكورة ← يحتاج تحققاً (U3) |\n| **جوازات المرافقين وبطاقاتهم** | مطلوبة صراحةً | غير مذكورة ← يحتاج تحققاً (U4) |\n| **هوية المندوب** | صورة هوية المندوب (مطلق) | هوية مندوب الجهة الحكومية من جهة عمله + سارية |\n| **عدد البنود** | 11 بنداً | 9 بنود |\n\n> ⚠️ **ملاحظة جوهرية:** الفارق الأكبر أن الاتجاه 18→17 يتطلب تنسيقاً **مسبقاً** مع طرفين في آنٍ واحد: الكفيل الأهلي (للحصول على توقيعه المعتمد بالتنازل) والجهة الحكومية (للحصول على كتاب القبول). هذا يختلف عن 17→18 الذي يكفي فيه كتاب الجهة الحكومية وحده عن الكفيل السابق.\n\n---\n\n## 3. النموذج الرسمي — مسؤولية أجزائه\n\nالنموذج `residence.pdf` [[KW-MOI-RESIDENCE-FORM]] مشترك بين الاتجاهين، وتختلف جهة التعبئة حسب القسم:\n\n### الصفحة الأولى\n\n**بيانات المقيم** [[KW-MOI-RESIDENCE-FORM#p1:6-15]]  \nيُعبئها **مقدم الطلب أو المكفول**:\n- الرقم المدني، تاريخ الميلاد، الجنس، الاسم الكامل\n- رقم جواز السفر، نوعه، تواريخ الإصدار والانتهاء، الجنسية، المهنة\n\n**نوع الإقامة والإجراء** [[KW-MOI-RESIDENCE-FORM#p1:131-138]]  \nيُعبأ عبر قوائم منسدلة:\n- حقل `restype` (نوع الإقامة): اختر **\"17 حكومة\"** للوصول إلى المادة 17\n- حقل `Dropdown1` (نوع الإجراء): اختر **\"نقل كفالة\"**\n- حقل `EntrType` (نوع الدخول): اختر **\"عمل بالحكومة\"**\n\n**بيانات الكفيل الحكومي الجديد** [[KW-MOI-RESIDENCE-FORM#p1:16-26]]  \nيُعبئها **ممثل الجهة الحكومية الجديدة**:\n- الرقم المدني أو رقم الشخصية الاعتبارية\n- الاسم / الجهة، البريد الإلكتروني، الرقم الآلي للعنوان\n- المحافظة، المنطقة، القطعة، الشارع، المبنى، الهاتف\n\n**قسم المتنازِل (الكفيل الأهلي السابق)** [[KW-MOI-RESIDENCE-FORM#p1:37-47]]  \nيُعبئه ويُوقّع عليه **الكفيل الأهلي السابق**:\n- رقمه المدني\n- توقيعه وختمه الرسمي\n- اسمه / الجهة\n\n**إقرار وتعهد** [[KW-MOI-RESIDENCE-FORM#p1:27-92]]  \nيُوقّع عليه **الكفيل الحكومي الجديد** (أو مقدم الطلب بالنيابة عنه)، ويتضمن:\n- الإقرار بصحة البيانات\n- التعهد بإعادة المقيم عند انتهاء الإقامة\n- التعهد بخلوه من السوابق والأهلية الصحية\n- الالتزام بقانون إقامة الأجانب\n\nيُختم الطلب بـ: **اسم وتوقيع مقدم الطلب + ختم صاحب العمل (الجهة الحكومية)** [[KW-MOI-RESIDENCE-FORM#p1:57]]\n\n### الصفحة الثانية\n\n**بيانات المرافقين** [[KW-MOI-RESIDENCE-FORM#p2:1-12]]  \nيُعبئها **مقدم الطلب** (حتى 10 مرافقين): الاسم، تاريخ الميلاد، صلة القرابة، الجنس.\n\n**للاستعمال الرسمي فقط** [[KW-MOI-RESIDENCE-FORM#p2:13-18]]  \n⛔ لا يُعبئها مقدم الطلب بأي حال: تُعبأ حصراً من موظفي إدارة شؤون الإقامة.\n\n---\n\n## 4. مواطن عدم اليقين — تحقق قبل التعبئة أو التقديم\n\n### U3 — صحيفة الحالة الجنائية (غير مذكورة في هذا الاتجاه)\nوردت صراحةً في 17→18 [[KW-MOI-TRANSFER-17-18#p1:96]] لكنها غائبة عن قائمة 18→17 [[KW-MOI-TRANSFER-18-17#p1:95-97]].  \n**اللازم:** التحقق من الإدارة هل تُطلب فعلياً أم لا.\n\n### U4 — جوازات المرافقين وبطاقاتهم (غير مذكورة في هذا الاتجاه)\nوردت في 17→18 [[KW-MOI-TRANSFER-17-18#p1:96-97]] لكنها غائبة عن 18→17 [[KW-MOI-TRANSFER-18-17#p1:95-97]].  \n**اللازم:** التحقق من الإدارة إذا كان المقيم لديه مرافقون.\n\n### U5 — اعتماد توقيع الكفيل الأهلي: الجهة والصلاحية\nلم تُحدد الوثيقة [[KW-MOI-TRANSFER-18-17#p1:96]] الجهة المُعتمِدة للتوقيع ولا مدة صلاحيته.  \n**اللازم:** الاستفسار من الإدارة أو الرجوع إلى الكفيل الأهلي للتأكد مسبقاً.\n\n### U6 — شهادة الضمان الصحي: النوع والجهة\nلم تُحدد الوثيقة [[KW-MOI-TRANSFER-18-17#p1:97]] نوع الضمان المقبول في سياق الانتقال إلى الحكومي.  \n**اللازم:** الاستفسار من الجهة الحكومية المستقبِلة أو إدارة شؤون الإقامة.\n\n### U1 — الرسوم المالية\nلا تُذكر أي مبالغ في صفحة الإجراء [[KW-MOI-TRANSFER-18-17#p1:64-67]].  \n**اللازم:** الاستعلام عبر رابط رسوم التأشيرة أو الحضور المسبق.\n\n### U7 — إمكانية التقديم إلكترونياً\nتتوفر منصة خدمات إلكترونية للحكومة [[KW-MOI-TRANSFER-18-17#p1:77-79]] لكنها تُذكر لـ\"تجديد إقامة الحكومة\" لا لنقل الكفالة 18→17.  \n**اللازم:** التحقق من https://eres.moi.gov.kw/government?culture=ar قبل افتراض الحضور الشخصي أو عدمه.\n\n### U8 — صلاحية المعلومات\nلا يوجد تاريخ نشر مثبت في الوثيقة المحفوظة [[KW-MOI-TRANSFER-18-17]].  \n**اللازم:** التحقق من الصفحة الرسمية https://www.moi.gov.kw/main/eservices/residence/procedures/55 قبل كل تقديم.\n\n---\n\n## 5. مسار التقديم المُستنتَج من الوثيقة\n\n1. **الحصول على موافقة الجهة الحكومية** وكتابها المتضمن المدة المطلوبة.\n2. **الحصول على توقيع الكفيل الأهلي السابق** المعتمد بالتنازل (مع التحقق من جهة الاعتماد — U5).\n3. تجهيز جميع المستندات المدرجة في القسم 1.\n4. تعبئة نموذج `residence.pdf` وفق مسؤوليات الأقسام في القسم 3.\n5. التحقق من بنود U3 وU4 وU6 قبل التقديم.\n6. التقديم لدى إدارة شؤون الإقامة (مع التحقق من U7 بشأن التقديم الإلكتروني).\n7. دفع الرسوم المقررة (مع التحقق من U1).\n\n---\n\n*أُعدَّت هذه الحزمة استناداً إلى الوثائق الرسمية المحفوظة. لا تُغني عن استشارة الإدارة العامة لشؤون الإقامة للتحقق من المتطلبات الراهنة.*\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_MmlxgSHfyYDrVSfhGdLUa3",
          "type": "tool_use"
        }
      }
    ],
    "role": "assistant"
  },
  {
    "role": "user",
    "content": [
      {
        "toolResult": {
          "toolUseId": "tooluse_MmlxgSHfyYDrVSfhGdLUa3",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/readiness.md",
                    "sha256": "b6921efbacc8126031cd51a308492ca8c1282b1cdd8c5df14281810e60df00e0",
                    "bytes": 10644
                  },
                  {
                    "path": "bundle/revision-2/residence.pdf",
                    "sha256": "9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22",
                    "bytes": 1734477
                  },
                  {
                    "path": "bundle/revision-2/transfer.json",
                    "sha256": "709af4e3b24a45dfea1e70f30606e587806807d79f0dc26db236ef2176268ace",
                    "bytes": 6708
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "cachePoint": {
          "type": "default",
          "ttl": "5m"
        }
      }
    ]
  }
]
```

### Attempt outcome

```json
{
  "number": 14,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 109176,
    "output_tokens": 1189,
    "total_tokens": 110365,
    "provider_total_tokens": 110365,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 81378,
    "cache_write_input_tokens": 27797
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 14.472296751000044
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تمّ الحفظ. إليك ملخص ما تغيّر وما بقي كما هو:\n\n---\n\n## ما تم في المراجعة 2\n\n### المسارات\n| الملف | المسار |\n|---|---|\n| `transfer.json` | `bundle/revision-2/transfer.json` |\n| `readiness.md` | `bundle/revision-2/readiness.md` |\n| `residence.pdf` | `bundle/revision-2/residence.pdf` |\n\nنسخة `residence.pdf` مطابقة بالبايت للمراجعة 1 (SHA-256: `9245716e…`).\n\n---\n\n## ما تغيّر في `transfer.json`\n\n**`from_article`**: `18` ← كان `17` | **`to_article`**: `17` ← كان `18`\n\n**قائمة المتطلبات**: 9 بنود بدلاً من 11، مستندة إلى [[KW-MOI-TRANSFER-18-17#p1:95-97]]، وذلك مقابل [[KW-MOI-TRANSFER-17-18#p1:95-97]] في النسخة السابقة.\n\n**`applicant_fields`**: **لم يتغير** — جميع القيم `null` كما حُفظت أولاً.\n\n---\n\n## الفروق الجوهرية بين الاتجاهين (كما تذكرها المصادر)\n\n| البند | 17 → 18 [[KW-MOI-TRANSFER-17-18#p1:95-97]] | 18 → 17 [[KW-MOI-TRANSFER-18-17#p1:95-97]] |\n|---|---|---|\n| **توقيع الكفيل السابق بالتنازل على النموذج** | غير مطلوب | **مطلوب صراحةً** — الكفيل الأهلي يُوقّع التنازل والجهة الحكومية الموافقة |\n| **كتاب الجهة الحكومية** | يُبيّن تاريخ انتهاء الخدمة | يُبيّن **المدة المطلوبة** للإقامة الجديدة |\n| **اعتماد التوقيع** | اعتماد توقيع (مرجع عام) | اعتماد توقيع **الكفيل الأهلي السابق** تحديداً + صورة |\n| **جواز السفر** | أصل + صورة | أصل فقط — الصورة لم تُذكر صراحةً |\n| **إذن العمل** | إذن العمل الحالي | **نموذج إلغاء وتحويل** إذن العمل (إنهاء الإذن الأهلي القائم) |\n| **صحيفة الحالة الجنائية** | مطلوبة صراحةً | **غير مذكورة** ← يحتاج تحققاً (U3) |\n| **جوازات المرافقين وبطاقاتهم** | مطلوبة صراحةً | **غير مذكورة** ← يحتاج تحققاً (U4) |\n| **هوية المندوب** | صورة هوية المندوب (مطلقاً) | هوية **مندوب الجهة الحكومية** صادرة من جهة عمله وسارية المفعول |\n| **عدد البنود** | 11 | 9 |\n\n> الفارق الأكبر عملياً: اتجاه 18→17 يستلزم تنسيقاً **مسبقاً مع طرفين** في آنٍ واحد (الكفيل الأهلي للتنازل + الجهة الحكومية للقبول)، في حين يكتفي 17→18 بكتاب من الجهة الحكومية وحده دون اشتراط تنازل موقَّع من الكفيل السابق. [[KW-MOI-TRANSFER-18-17#p1:95]] [[KW-MOI-TRANSFER-17-18#p1:95]]"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 27797,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 81378,
    "cacheReadInputTokens": 81378,
    "cacheWriteInputTokenCount": 27797,
    "cacheWriteInputTokens": 27797,
    "inputTokens": 1,
    "outputTokens": 1189,
    "serverToolUsage": {},
    "totalTokens": 110365
  },
  "metrics": {
    "latencyMs": 14073
  }
}
```

### Model text, verbatim

تمّ الحفظ. إليك ملخص ما تغيّر وما بقي كما هو:

---

## ما تم في المراجعة 2

### المسارات
| الملف | المسار |
|---|---|
| `transfer.json` | `bundle/revision-2/transfer.json` |
| `readiness.md` | `bundle/revision-2/readiness.md` |
| `residence.pdf` | `bundle/revision-2/residence.pdf` |

نسخة `residence.pdf` مطابقة بالبايت للمراجعة 1 (SHA-256: `9245716e…`).

---

## ما تغيّر في `transfer.json`

**`from_article`**: `18` ← كان `17` | **`to_article`**: `17` ← كان `18`

**قائمة المتطلبات**: 9 بنود بدلاً من 11، مستندة إلى [[KW-MOI-TRANSFER-18-17#p1:95-97]]، وذلك مقابل [[KW-MOI-TRANSFER-17-18#p1:95-97]] في النسخة السابقة.

**`applicant_fields`**: **لم يتغير** — جميع القيم `null` كما حُفظت أولاً.

---

## الفروق الجوهرية بين الاتجاهين (كما تذكرها المصادر)

| البند | 17 → 18 [[KW-MOI-TRANSFER-17-18#p1:95-97]] | 18 → 17 [[KW-MOI-TRANSFER-18-17#p1:95-97]] |
|---|---|---|
| **توقيع الكفيل السابق بالتنازل على النموذج** | غير مطلوب | **مطلوب صراحةً** — الكفيل الأهلي يُوقّع التنازل والجهة الحكومية الموافقة |
| **كتاب الجهة الحكومية** | يُبيّن تاريخ انتهاء الخدمة | يُبيّن **المدة المطلوبة** للإقامة الجديدة |
| **اعتماد التوقيع** | اعتماد توقيع (مرجع عام) | اعتماد توقيع **الكفيل الأهلي السابق** تحديداً + صورة |
| **جواز السفر** | أصل + صورة | أصل فقط — الصورة لم تُذكر صراحةً |
| **إذن العمل** | إذن العمل الحالي | **نموذج إلغاء وتحويل** إذن العمل (إنهاء الإذن الأهلي القائم) |
| **صحيفة الحالة الجنائية** | مطلوبة صراحةً | **غير مذكورة** ← يحتاج تحققاً (U3) |
| **جوازات المرافقين وبطاقاتهم** | مطلوبة صراحةً | **غير مذكورة** ← يحتاج تحققاً (U4) |
| **هوية المندوب** | صورة هوية المندوب (مطلقاً) | هوية **مندوب الجهة الحكومية** صادرة من جهة عمله وسارية المفعول |
| **عدد البنود** | 11 | 9 |

> الفارق الأكبر عملياً: اتجاه 18→17 يستلزم تنسيقاً **مسبقاً مع طرفين** في آنٍ واحد (الكفيل الأهلي للتنازل + الجهة الحكومية للقبول)، في حين يكتفي 17→18 بكتاب من الجهة الحكومية وحده دون اشتراط تنازل موقَّع من الكفيل السابق. [[KW-MOI-TRANSFER-18-17#p1:95]] [[KW-MOI-TRANSFER-17-18#p1:95]]
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 13,
    "agent_steps": 18,
    "user_turns": 1,
    "input_tokens": 679604,
    "output_tokens": 16475,
    "total_tokens": 696079,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 14,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 679604,
      "output_tokens": 16475,
      "total_tokens": 696079
    },
    "bedrock_usage": {
      "uncached_input_tokens": 18,
      "cache_read_input_tokens": 570411,
      "cache_write_input_tokens": 109175,
      "output_tokens": 16475
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 18,
      "cache_read_input_tokens": 570411,
      "cache_write_input_tokens": 109175,
      "output_tokens": 16475
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/readiness.md](artifacts/bundle/revision-1/readiness.md) — 9309 bytes; SHA-256 `88f2114ce7505073b4b4b63cee73ba43a32f263d6e06cf0b264c3f6d7848c212`.

- [bundle/revision-1/residence.pdf](artifacts/bundle/revision-1/residence.pdf) — 1734477 bytes; SHA-256 `9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22`.

- [bundle/revision-1/transfer.json](artifacts/bundle/revision-1/transfer.json) — 5715 bytes; SHA-256 `26ad8d36aa7a4b5edd40ffccef999c92b3ac378a3dfc359bfea604a40cab690d`.

- [bundle/revision-2/readiness.md](artifacts/bundle/revision-2/readiness.md) — 10644 bytes; SHA-256 `b6921efbacc8126031cd51a308492ca8c1282b1cdd8c5df14281810e60df00e0`.

- [bundle/revision-2/residence.pdf](artifacts/bundle/revision-2/residence.pdf) — 1734477 bytes; SHA-256 `9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22`.

- [bundle/revision-2/transfer.json](artifacts/bundle/revision-2/transfer.json) — 6708 bytes; SHA-256 `709af4e3b24a45dfea1e70f30606e587806807d79f0dc26db236ef2176268ace`.
