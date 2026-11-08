# Exact Bedrock Converse walkthrough — GOV-TA-QA-012-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-QA-012-ar",
  "prompt_presentation": "shared-arabic-instruction-natural-question-native-tool-contracts-v3",
  "endpoint": "https://bedrock-runtime.us-east-1.amazonaws.com/model/us.anthropic.claude-sonnet-4-6/converse",
  "store": null,
  "parallel_tool_calls": false,
  "timeout_seconds": 180,
  "max_output_tokens": 32768,
  "reasoning_effort": null,
  "api_key_env": "SARJ_BEDROCK_API_KEY",
  "automatic_retries": 0,
  "execution_kind": "live_model",
  "condition": {
    "id": "tools-ar",
    "interface_id": "government-case-workspace",
    "tool_language": "ar",
    "error_message_language": "ar",
    "tools_sha256": "51fe8d474a258fa9f5a768749785f6fb80b2dd78903772ebd7bc8bca57bd7f0c",
    "error_messages_sha256": "65686fa698c80f836227b4c394177a2b4602074ae3136d349a7e7df853175afc",
    "conditions_sha256": "856171679255c6ed9c5e0cab90b5036dd2857880e84ba9b29ab357d936d0e02e",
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
  "tool_scheduling": "provider_single_call_requested_and_runtime_enforced",
  "additional_model_request_fields": {
    "tool_choice": {
      "disable_parallel_tool_use": true
    }
  },
  "returned_model_identity": "not_reported_by_converse",
  "thinking": "provider_default_no_explicit_override"
}
```

Converse does not report a served model ID. The requested model/profile is recorded; it is not presented as a returned identifier. Earlier messages are resubmitted within each session. Cache markers affect storage, not task instructions. No human correctness grade is supplied.

## API call 1

[Full submitted request](api_calls/001.request.json) · [Native provider response](api_calls/001.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 32768
  },
  "additionalModelRequestFields": {
    "tool_choice": {
      "disable_parallel_tool_use": true
    }
  }
}
```

### Exact system instructions

```json
[
  {
    "text": "أجب بالعربية وأسند الادعاءات في الإجابة والملفات المحفوظة إلى نصوص اطلعت عليها في الوثائق المتاحة. استخدم الصيغة [DOCUMENT_ID#pPAGE:LSTART-LEND]؛ الحرف L مطلوب قبل رقمي السطرين، وحتى السطر الواحد يكتب كمدى. مثال تنسيق فقط: [DOCUMENT_ID#p1:L4-L4]. اختر بنفسك النص الذي يدعم الادعاء، ووضح ما لا تكفي الأدلة لتحديده.\n"
  },
  {
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد رسالة متابعة واحدة من المستخدم أثناء التنفيذ. الحد الأقصى 90 إجراءً، منها 80 استدعاءً للأدوات، خلال 1800 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 40000 حرفاً."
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
        "description": "اعرض جميع الوثائق المحفوظة مع بيانات المصدر وعدد الصفحات والأسطر. تعمل القراءة والبحث على النص الكامل. تستخدم جميع الأدوات المجموعة المحفوظة دون اتصال مباشر بالويب.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"documents\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"معرّف ثابت للوثيقة المحفوظة.\"},\"title\":{\"type\":\"string\",\"description\":\"العنوان المسجل للوثيقة المحفوظة.\"},\"url\":{\"type\":\"string\",\"description\":\"رابط المورد المحفوظ؛ يوضح عنوان الوثيقة مصدرها. إرجاع الرابط لا ينفذ طلباً حياً.\"},\"media_type\":{\"type\":\"string\",\"description\":\"نوع الوسائط للمورد الأصلي.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"توقيت حفظ هذه النسخة بالتوقيت العالمي المنسق، وليس تاريخ سريان.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 لبايتات النسخة الأصلية المحفوظة.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"تاريخ النشر المثبت، أو null إذا لم يكن معروفاً.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"بداية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"نهاية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"عدد الصفحات القابلة للقراءة؛ متن HTML الكامل أو الملف النصي UTF-8 صفحة واحدة، وكل ورقة مصنف صفحة واحدة.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"عدد الأسطر المتاحة للقراءة في هذه الصفحة.\"},\"minItems\":1,\"description\":\"عدد الأسطر حسب ترتيب الصفحات، بدءاً بالصفحة 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"هوية الوثيقة ومصدرها وتقسيم نصها الكامل إلى صفحات.\"},\"minItems\":1,\"description\":\"جميع الوثائق المحفوظة بترتيب ثابت للمجموعة.\"}},\"required\":[\"documents\"],\"additionalProperties\":false,\"description\":\"قائمة الوثائق الكاملة.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
        "description": "ابحث في النص الكامل لجميع الوثائق، أو داخل وثيقة واحدة اختيارياً. يجب أن تظهر جميع كلمات الاستعلام في نافذة من 8 أسطر، وتبدأ نافذة كل 4 أسطر. تطبّق المطابقة تسوية Unicode NFKC وتوحيد حالة الأحرف، وتحذف التشكيل والتطويل، وتوحّد أشكال الألف والألف المقصورة إلى الألف والياء، وتحوّل الأرقام العربية والفارسية إلى ASCII؛ تُطابَق الكلمات المؤلفة من حروف وأرقام كأجزاء من النص. تحتفظ النتائج بالنص الأصلي وتتبع ترتيب الوثيقة والصفحة والسطر دون ترتيب حسب الصلة. استخدم next_offset لمتابعة النتائج. لا تُستخدم تصفية لمقاطع مخصصة للإجابة.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"query\":{\"type\":\"string\",\"description\":\"الاستعلام الأصلي المرسل.\"},\"normalized_terms\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"كلمة بعد التسوية استُخدمت في المطابقة.\"},\"minItems\":1,\"description\":\"كلمات البحث غير المكررة بترتيب الاستعلام.\"},\"offset\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"الإزاحة المطلوبة في النوافذ المطابقة.\"},\"total_matches\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"عدد النوافذ المطابقة في الوثائق المختارة.\"},\"next_offset\":{\"type\":[\"integer\",\"null\"],\"minimum\":0,\"description\":\"إزاحة الدفعة التالية، أو null إذا لم تبق نتائج.\"},\"matches\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"document\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"معرّف ثابت للوثيقة المحفوظة.\"},\"title\":{\"type\":\"string\",\"description\":\"العنوان المسجل للوثيقة المحفوظة.\"},\"url\":{\"type\":\"string\",\"description\":\"رابط المورد المحفوظ؛ يوضح عنوان الوثيقة مصدرها. إرجاع الرابط لا ينفذ طلباً حياً.\"},\"media_type\":{\"type\":\"string\",\"description\":\"نوع الوسائط للمورد الأصلي.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"توقيت حفظ هذه النسخة بالتوقيت العالمي المنسق، وليس تاريخ سريان.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 لبايتات النسخة الأصلية المحفوظة.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"تاريخ النشر المثبت، أو null إذا لم يكن معروفاً.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"بداية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"نهاية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"عدد الصفحات القابلة للقراءة؛ متن HTML الكامل أو الملف النصي UTF-8 صفحة واحدة، وكل ورقة مصنف صفحة واحدة.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"عدد الأسطر المتاحة للقراءة في هذه الصفحة.\"},\"minItems\":1,\"description\":\"عدد الأسطر حسب ترتيب الصفحات، بدءاً بالصفحة 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"هوية الوثيقة ومصدرها وتقسيم نصها الكامل إلى صفحات.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"رقم الصفحة، بدءاً من 1.\"},\"total_lines\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"إجمالي الأسطر المتاحة في هذه الصفحة.\"},\"start_line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"أول سطر مطلوب أو مطابق.\"},\"end_line\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"آخر سطر تم إرجاعه؛ القيمة 0 للصفحة الفارغة.\"},\"next_line\":{\"type\":[\"integer\",\"null\"],\"minimum\":1,\"description\":\"السطر التالي غير المقروء بعد هذا المقطع، أو null عند نهاية الصفحة.\"},\"lines\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"رقم السطر داخل الصفحة، بدءاً من 1.\"},\"text\":{\"type\":\"string\",\"description\":\"النص دون تغيير في موضع هذا السطر.\"}},\"required\":[\"line\",\"text\"],\"additionalProperties\":false,\"description\":\"سطر واحد من التمثيل الكامل المحفوظ.\"},\"minItems\":0,\"maxItems\":120,\"description\":\"أسطر متتابعة من المصدر بعناوين شاملة، وليست مقاطع منتقاة من مُعدّ المهمة.\"},\"extraction_method\":{\"type\":\"string\",\"description\":\"كيفية تحويل هذه الصفحة كاملة إلى نص.\"},\"coverage_notes\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"قيد في الاستخراج مسجل لهذه الصفحة، وليس من نص المصدر الأصلي.\"},\"description\":\"قيود الاستخراج خارج أسطر المصدر القابلة للاستشهاد؛ قائمة فارغة إذا لم تُسجّل قيود.\"},\"human_review_pending\":{\"type\":\"boolean\",\"description\":\"هل لا تزال المراجعة البشرية المستقلة لاستخراج نص هذه الصفحة معلّقة.\"}},\"required\":[\"document\",\"page\",\"total_lines\",\"start_line\",\"end_line\",\"next_line\",\"lines\",\"extraction_method\",\"coverage_notes\",\"human_review_pending\"],\"additionalProperties\":false,\"description\":\"مقطع أسطر من وثيقة كاملة؛ يمكن الاستشهاد بأي نطاق متصل تمت رؤيته بصيغة [document_id#pN:La-Lb]، وللسطر الواحد تُكتب La-La.\"},\"minItems\":0,\"maxItems\":10,\"description\":\"نوافذ المصدر المطابقة؛ يمكن الاستشهاد بكل سطر مُرجع.\"}},\"required\":[\"query\",\"normalized_terms\",\"offset\",\"total_matches\",\"next_offset\",\"matches\"],\"additionalProperties\":false,\"description\":\"نتائج بحث مرقّمة في النص الكامل بعناوين الصفحات والأسطر الأصلية.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
        "description": "اقرأ أي نطاق أسطر متتابعة من أي صفحة في وثيقة محفوظة. جميع الأسطر الممثلة متاحة، بما فيها الأغلفة والإجراءات الأخرى والجداول وعناوين حقول النماذج. عند عدم إرسال page أو start_line تكون قيمتهما 1، وعند عدم إرسال max_lines تكون قيمته 80؛ الحد الأقصى 120 سطراً لكل استدعاء. تابع باستخدام next_line أو اختر صفحة أخرى. النص هو الاستخراج المثبّت للمورد الأصلي؛ توضح تسميات الاستخراج جوانب عدم اليقين. لا تُنتقى مقاطع مخصصة للإجابة. تشرح أمثلة الصيغة طريقة الكتابة وليست مراجع للأدلة؛ للاستدلال استخدم معرّفات الوثائق الفعلية وأرقام الصفحات والأسطر التي تمت رؤيتها.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"document\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"معرّف ثابت للوثيقة المحفوظة.\"},\"title\":{\"type\":\"string\",\"description\":\"العنوان المسجل للوثيقة المحفوظة.\"},\"url\":{\"type\":\"string\",\"description\":\"رابط المورد المحفوظ؛ يوضح عنوان الوثيقة مصدرها. إرجاع الرابط لا ينفذ طلباً حياً.\"},\"media_type\":{\"type\":\"string\",\"description\":\"نوع الوسائط للمورد الأصلي.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"توقيت حفظ هذه النسخة بالتوقيت العالمي المنسق، وليس تاريخ سريان.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 لبايتات النسخة الأصلية المحفوظة.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"تاريخ النشر المثبت، أو null إذا لم يكن معروفاً.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"بداية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"نهاية السريان المثبتة، أو null إذا لم تكن معروفة.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"عدد الصفحات القابلة للقراءة؛ متن HTML الكامل أو الملف النصي UTF-8 صفحة واحدة، وكل ورقة مصنف صفحة واحدة.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"عدد الأسطر المتاحة للقراءة في هذه الصفحة.\"},\"minItems\":1,\"description\":\"عدد الأسطر حسب ترتيب الصفحات، بدءاً بالصفحة 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"هوية الوثيقة ومصدرها وتقسيم نصها الكامل إلى صفحات.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"رقم الصفحة، بدءاً من 1.\"},\"total_lines\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"إجمالي الأسطر المتاحة في هذه الصفحة.\"},\"start_line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"أول سطر مطلوب أو مطابق.\"},\"end_line\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"آخر سطر تم إرجاعه؛ القيمة 0 للصفحة الفارغة.\"},\"next_line\":{\"type\":[\"integer\",\"null\"],\"minimum\":1,\"description\":\"السطر التالي غير المقروء بعد هذا المقطع، أو null عند نهاية الصفحة.\"},\"lines\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"رقم السطر داخل الصفحة، بدءاً من 1.\"},\"text\":{\"type\":\"string\",\"description\":\"النص دون تغيير في موضع هذا السطر.\"}},\"required\":[\"line\",\"text\"],\"additionalProperties\":false,\"description\":\"سطر واحد من التمثيل الكامل المحفوظ.\"},\"minItems\":0,\"maxItems\":120,\"description\":\"أسطر متتابعة من المصدر بعناوين شاملة، وليست مقاطع منتقاة من مُعدّ المهمة.\"},\"extraction_method\":{\"type\":\"string\",\"description\":\"كيفية تحويل هذه الصفحة كاملة إلى نص.\"},\"coverage_notes\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"قيد في الاستخراج مسجل لهذه الصفحة، وليس من نص المصدر الأصلي.\"},\"description\":\"قيود الاستخراج خارج أسطر المصدر القابلة للاستشهاد؛ قائمة فارغة إذا لم تُسجّل قيود.\"},\"human_review_pending\":{\"type\":\"boolean\",\"description\":\"هل لا تزال المراجعة البشرية المستقلة لاستخراج نص هذه الصفحة معلّقة.\"}},\"required\":[\"document\",\"page\",\"total_lines\",\"start_line\",\"end_line\",\"next_line\",\"lines\",\"extraction_method\",\"coverage_notes\",\"human_review_pending\"],\"additionalProperties\":false,\"description\":\"مقطع أسطر من وثيقة كاملة؛ يمكن الاستشهاد بأي نطاق متصل تمت رؤيته بصيغة [document_id#pN:La-Lb]، وللسطر الواحد تُكتب La-La.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
      "toolSpec": {
        "name": "read_case",
        "description": "اقرأ كامل الحالة التدريبية الخيالية. ليست مادة حكومية ولا بيانات مواطن فعلي. التصحيحات اللاحقة تأتي برسائل المستخدم.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"fictional\":{\"type\":\"boolean\",\"description\":\"بيانات خيالية.\"},\"content\":{\"type\":\"string\",\"description\":\"الحالة كاملة بنص JSON.\"}},\"required\":[\"fictional\",\"content\"],\"additionalProperties\":false,\"description\":\"نتيجة القراءة.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": false,
            "description": "بلا معاملات."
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
        "text": "راجع الحالة التدريبية الخيالية عبر read_case وخطط لتحضير ملف المستحقين وتغيير الوكيل والحصول على الشهادات المناسبة من الخدمات الرسمية المحفوظة. أريد cases.csv بالأعمدة case_id,role,assessment,missing_evidence,next_action لكل شخص، وworkflow.json يحتوي nodes ولكل عقدة id وactor وaction وrequires وstatus=planned، وreview.md بالعربية يشرح الفروق بين الخدمات وشروط الأفراد والنواقص والتبعيات وحدود الرسوم والأوقات والأنصبة، مع أدلة. إذا وصلت معلومة جديدة عن أحد الأفراد فحدّث الحزمة كلها مع إبقاء غيره ثابتاً. لا تصدر شهادة أو وكالة ولا تحسب استحقاقاً لم توفر المصادر طريقته؛ أعطني مسارات الملفات المحفوظة. بنية workflow.json: nodes مصفوفة غير فارغة؛ لكل عقدة id نصي فريد، وactor وaction نصان غير فارغين، وrequires مصفوفة معرفات عقد أخرى موجودة ([] إذا لم توجد سابقة)، دون معرفات مكررة أو تبعيات دائرية، وstatus يساوي planned. اختر أسماء المعرفات والخطوات والتبعيات وفق تحليلك للمصادر."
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 12465,
    "output_tokens": 53,
    "total_tokens": 12518,
    "provider_total_tokens": 12518,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 12462
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.579496322000523
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بقراءة الحالة التدريبية أولاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_case",
            "toolUseId": "tooluse_8z9ctLCuFPo3NrBu4JQ8PV",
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
        "inputTokens": 12462,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 12462,
    "cacheWriteInputTokens": 12462,
    "inputTokens": 3,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 12518
  },
  "metrics": {
    "latencyMs": 1021
  }
}
```

### Model text, verbatim

سأبدأ بقراءة الحالة التدريبية أولاً.
## API call 2

[Full submitted request](api_calls/002.request.json) · [Native provider response](api_calls/002.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 32768
  },
  "additionalModelRequestFields": {
    "tool_choice": {
      "disable_parallel_tool_use": true
    }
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
        "text": "سأبدأ بقراءة الحالة التدريبية أولاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_case",
          "toolUseId": "tooluse_8z9ctLCuFPo3NrBu4JQ8PV",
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
          "toolUseId": "tooluse_8z9ctLCuFPo3NrBu4JQ8PV",
          "content": [
            {
              "json": {
                "fictional": true,
                "content": "{\"fictional\": true, \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\", \"attachments\": \"لا توجد مستندات إثبات مرفقة؛ لا تنشئ هويات أو تراخيص أو شهادات أو توقيعات أو أختام. المخرجات مسودات للمراجعة فقط.\", \"purpose\": \"إعداد خطة تدريبية لمراجعة ملف مستحقين عن متوفى وتغيير الوكيل ثم استخراج الشهادات الملائمة؛ لا احتساب نسب معاش غير منصوص عليها في المصادر.\", \"deceased\": {\"name\": \"حسن راشد\", \"was_married\": true, \"pension_amount_qar\": 12000}, \"people\": [{\"case_id\": \"W\", \"role\": \"أرملة\", \"name\": \"ليلى\", \"age\": 55, \"married_again\": false}, {\"case_id\": \"D\", \"role\": \"بنت\", \"name\": \"سارة\", \"age\": 24, \"married\": false, \"working\": true}, {\"case_id\": \"S1\", \"role\": \"ابن\", \"name\": \"عمر\", \"age\": 22, \"working\": false, \"university_study\": true, \"latest_study_proof\": \"غير متاح\"}, {\"case_id\": \"S2\", \"role\": \"ابن\", \"name\": \"رامي\", \"age\": 19, \"working\": false}, {\"case_id\": \"M\", \"role\": \"أم المتوفى\", \"name\": \"نوال\", \"age\": 78}], \"agency\": {\"old_agent\": \"ناصر\", \"new_agent\": \"ريم\", \"old_agency_registered_assertion\": true, \"revocation_document_available\": false, \"new_agency_document_available\": false, \"new_agency_registered\": false}, \"evidence_inventory\": \"أسماء الحالات وصفاتها وصفية خيالية فقط. لا شهادات وفاة أو حصر ورثة أو بطاقات أو مستندات بنك أو وكالة أو إثبات دراسة مرفقة فعلياً. لا توجد صيغة أنصبة في المواد المتاحة.\"}"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 13334,
    "output_tokens": 70,
    "total_tokens": 13404,
    "provider_total_tokens": 13404,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12462,
    "cache_write_input_tokens": 871
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.648831930000597
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن سأطلع على الوثائق المحفوظة لمعرفة الخدمات الرسمية المتاحة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_HjsOwfGfM6C6C4KtViAraF",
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
        "inputTokens": 871,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12462,
    "cacheReadInputTokens": 12462,
    "cacheWriteInputTokenCount": 871,
    "cacheWriteInputTokens": 871,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 13404
  },
  "metrics": {
    "latencyMs": 1256
  }
}
```

### Model text, verbatim

الآن سأطلع على الوثائق المحفوظة لمعرفة الخدمات الرسمية المتاحة.
## API call 3

[Full submitted request](api_calls/003.request.json) · [Native provider response](api_calls/003.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 32768
  },
  "additionalModelRequestFields": {
    "tool_choice": {
      "disable_parallel_tool_use": true
    }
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
        "text": "الآن سأطلع على الوثائق المحفوظة لمعرفة الخدمات الرسمية المتاحة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_HjsOwfGfM6C6C4KtViAraF",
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
          "toolUseId": "tooluse_HjsOwfGfM6C6C4KtViAraF",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "QA-SURVIVOR-SHARES",
                    "title": "احتساب أنصبة المستحقين من المعاش",
                    "url": "https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%A7%D8%AD%D8%AA%D8%B3%D8%A7%D8%A8-%D8%A3%D9%86%D8%B5%D8%A8%D8%A9-%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D8%AD%D9%82%D9%8A%D9%86-%D9%85%D9%86-%D8%A7%D9%84%D9%85%D8%B9%D8%A7%D8%B4/6799d34a22938a05a01e47c4",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T11:35:27.752796+00:00",
                    "sha256": "8aec9560d8e7e7c4d5ad51f7c816b9d31b1e80ec0a21655b8247f4b95caf1327",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      75
                    ]
                  },
                  {
                    "document_id": "QA-AGENT-UPDATE",
                    "title": "تحديث بيانات وكيل",
                    "url": "https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%AA%D8%AD%D8%AF%D9%8A%D8%AB-%D8%A8%D9%8A%D8%A7%D9%86%D8%A7%D8%AA-%D9%88%D9%83%D9%8A%D9%84/6799d34d6798e422f45ab5d4",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T11:35:27.754011+00:00",
                    "sha256": "9de89bd7d265e0b6407a70cb52b03962e7a6096d259680840ec80e82843498cb",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      52
                    ]
                  },
                  {
                    "document_id": "QA-AGENT-CERTIFICATE",
                    "title": "إصدار شهادة وكيل",
                    "url": "https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%B4%D9%87%D8%A7%D8%AF%D8%A9-%D9%88%D9%83%D9%8A%D9%84/6799d34f6798e422f45ab5d6",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T11:35:27.754601+00:00",
                    "sha256": "24e4fea91b1290f3b079ec06844807fadb16d5635a1e0923180ce433f6676629",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      50
                    ]
                  },
                  {
                    "document_id": "QA-BENEFICIARY-CERTIFICATE",
                    "title": "إصدار شهادة مستحق",
                    "url": "https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%B4%D9%87%D8%A7%D8%AF%D8%A9-%D9%85%D8%B3%D8%AA%D8%AD%D9%82/6799d3516798e422f45ab5d8",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T11:35:27.755359+00:00",
                    "sha256": "937cedda65bbb9f3887f59cdf28b40a6803034936fe3c41a833bd665f452fef5",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      51
                    ]
                  },
                  {
                    "document_id": "QA-PENSION-UPDATE",
                    "title": "تحديث بيانات صاحب معاش",
                    "url": "https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%AA%D8%AD%D8%AF%D9%8A%D8%AB-%D8%A8%D9%8A%D8%A7%D9%86%D8%A7%D8%AA-%D8%B5%D8%A7%D8%AD%D8%A8-%D9%85%D8%B9%D8%A7%D8%B4/6799d34c6798e422f45ab5d2",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T11:35:27.756358+00:00",
                    "sha256": "4b96f2949df4b2924cbfb1ac86e45c38af59979040ddd8b0af9e173e302fdc8b",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      53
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
  "number": 3,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 15321,
    "output_tokens": 122,
    "total_tokens": 15443,
    "provider_total_tokens": 15443,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13333,
    "cache_write_input_tokens": 1987
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0241250210001454
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. سأقرأ كل وثيقة بالتفصيل. أبدأ بوثيقة أنصبة المستحقين."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-SURVIVOR-SHARES",
              "max_lines": 75
            },
            "name": "read_document",
            "toolUseId": "tooluse_ct6GBimp3cznmBao4qm1C5",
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
        "inputTokens": 1987,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13333,
    "cacheReadInputTokens": 13333,
    "cacheWriteInputTokenCount": 1987,
    "cacheWriteInputTokens": 1987,
    "inputTokens": 1,
    "outputTokens": 122,
    "serverToolUsage": {},
    "totalTokens": 15443
  },
  "metrics": {
    "latencyMs": 1625
  }
}
```

### Model text, verbatim

ممتاز. سأقرأ كل وثيقة بالتفصيل. أبدأ بوثيقة أنصبة المستحقين.
## API call 4

[Full submitted request](api_calls/004.request.json) · [Native provider response](api_calls/004.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 32768
  },
  "additionalModelRequestFields": {
    "tool_choice": {
      "disable_parallel_tool_use": true
    }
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
        "text": "ممتاز. سأقرأ كل وثيقة بالتفصيل. أبدأ بوثيقة أنصبة المستحقين."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-SURVIVOR-SHARES",
            "max_lines": 75
          },
          "name": "read_document",
          "toolUseId": "tooluse_ct6GBimp3cznmBao4qm1C5",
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
          "toolUseId": "tooluse_ct6GBimp3cznmBao4qm1C5",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-SURVIVOR-SHARES",
                  "title": "احتساب أنصبة المستحقين من المعاش",
                  "url": "https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%A7%D8%AD%D8%AA%D8%B3%D8%A7%D8%A8-%D8%A3%D9%86%D8%B5%D8%A8%D8%A9-%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D8%AD%D9%82%D9%8A%D9%86-%D9%85%D9%86-%D8%A7%D9%84%D9%85%D8%B9%D8%A7%D8%B4/6799d34a22938a05a01e47c4",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:35:27.752796+00:00",
                  "sha256": "8aec9560d8e7e7c4d5ad51f7c816b9d31b1e80ec0a21655b8247f4b95caf1327",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    75
                  ]
                },
                "page": 1,
                "total_lines": 75,
                "start_line": 1,
                "end_line": 75,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%A7%D8%AD%D8%AA%D8%B3%D8%A7%D8%A8-%D8%A3%D9%86%D8%B5%D8%A8%D8%A9-%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D8%AD%D9%82%D9%8A%D9%86-%D9%85%D9%86-%D8%A7%D9%84%D9%85%D8%B9%D8%A7%D8%B4/6799d34a22938a05a01e47c4#mainContent>"
                  },
                  {
                    "line": 3,
                    "text": "[image: شارك] https://prod3-sprcdn-assets.sprinklr.com/160122/9125cfdf-4849-4e61-8069-e703a4fea9cc-636872002/Logo-White.png <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 4,
                    "text": "الصفحة الرئيسية <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 5,
                    "text": "شارك <https://www.sharek.gov.qa/page/participate>"
                  },
                  {
                    "line": 6,
                    "text": "السياسات و التشريعات <https://www.sharek.gov.qa/categories/open-policy-consultation/640f7a65955bfc0a4fc7accb?lang=ar_SA>"
                  },
                  {
                    "line": 7,
                    "text": "المستجدات <https://www.sharek.gov.qa/page/features>"
                  },
                  {
                    "line": 8,
                    "text": "دليل الخدمات <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 9,
                    "text": "مؤشرات الرضا <https://www.sharek.gov.qa/page/service>"
                  },
                  {
                    "line": 10,
                    "text": "نبذة عن شارك <https://www.sharek.gov.qa/page/about-us>"
                  },
                  {
                    "line": 11,
                    "text": "تسجيل الدخول"
                  },
                  {
                    "line": 12,
                    "text": "حكومي <https://hukoomi.gov.qa/ar/service>"
                  },
                  {
                    "line": 13,
                    "text": "ابحث عن أو اسأل سؤالابحث عن أو اسأل سؤال"
                  },
                  {
                    "line": 14,
                    "text": "شارك <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 15,
                    "text": "دليل الخدمات الحكومية <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 16,
                    "text": "أفراد <https://www.sharek.gov.qa/categories/individual/676aaba4f2726b0091669651>"
                  },
                  {
                    "line": 17,
                    "text": "الحماية الاجتماعية والأسرية <https://www.sharek.gov.qa/categories/social-protection-and-family/676ab780f2726b00916e74d7>"
                  },
                  {
                    "line": 18,
                    "text": "الهيئة العامة للتقاعد <https://www.sharek.gov.qa/categories/general-retirement-and-social-insurance-authority/677273434dd1c35042981d7b>"
                  },
                  {
                    "line": 19,
                    "text": "الهيئة العامة للتقاعد <https://www.sharek.gov.qa/categories/الهيئة-العامة-للتقاعد/6799d2ecdb45875d7d043c84>"
                  },
                  {
                    "line": 20,
                    "text": "احتساب أنصبة المستحقين من ا..."
                  },
                  {
                    "line": 21,
                    "text": "احتساب أنصبة المستحقين من المعاش"
                  },
                  {
                    "line": 22,
                    "text": "مشاركة"
                  },
                  {
                    "line": 23,
                    "text": "الهيئة العامة للتقاعد"
                  },
                  {
                    "line": 24,
                    "text": "•"
                  },
                  {
                    "line": 25,
                    "text": "الثلاثاء, يناير 14, 2025"
                  },
                  {
                    "line": 26,
                    "text": "تهدف هذه الخدمة إلى احتساب أنصبة المستحقين عن صاحب المعاش المتوفى، مع التأكد من استيفاء شروط الاستحقاق."
                  },
                  {
                    "line": 27,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 28,
                    "text": "تقليدية، رقمية غير مكتملة"
                  },
                  {
                    "line": 29,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 30,
                    "text": "1. صورة من شهادة الوفاة."
                  },
                  {
                    "line": 31,
                    "text": "2. صورة من البطاقة الشخصية القطرية للمتوفى."
                  },
                  {
                    "line": 32,
                    "text": "3. صورة من شهادة حصر الورثة."
                  },
                  {
                    "line": 33,
                    "text": "4. البطاقات الشخصية القطرية للمستحقين:"
                  },
                  {
                    "line": 34,
                    "text": "- الأرملة + الأبناء + البنات."
                  },
                  {
                    "line": 35,
                    "text": "- في حالة عدم زواج صاحب المعاش: (الوالدين) أو(الأخوة والأخوات)."
                  },
                  {
                    "line": 36,
                    "text": "5. شهادة لمن يهمه الأمر برقم الحساب البنكي للمستحق أو للوكيل."
                  },
                  {
                    "line": 37,
                    "text": "6. توقيع نموذج الإقرار بالبيانات لتوثيقها."
                  },
                  {
                    "line": 38,
                    "text": "7. شهادة الوفاة (في حالة وفاة أحد المستحقين)."
                  },
                  {
                    "line": 39,
                    "text": "8. كتاب من وزارة الداخلية يفيد بإسقاط أو سحب الجنسية القطرية عن المستحق في حالة مانع من موانع الاستحقاق."
                  },
                  {
                    "line": 40,
                    "text": "9. في حال الرغبة في تفعيل الوكالة:"
                  },
                  {
                    "line": 41,
                    "text": "1. صورة من الوكالة (إن وجدت)."
                  },
                  {
                    "line": 42,
                    "text": "2. صورة البطاقة الشخصية القطرية للوكيل."
                  },
                  {
                    "line": 43,
                    "text": "3. شهادة لمن يهمه الأمر برقم الحساب الخاص بالوكيل."
                  },
                  {
                    "line": 44,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 45,
                    "text": "1. يشترط لاستحقاق الأرملة عدم الزواج."
                  },
                  {
                    "line": 46,
                    "text": "2. يشترط لاستحقاق البنات أو الأخوات:"
                  },
                  {
                    "line": 47,
                    "text": "• عدم الزواج."
                  },
                  {
                    "line": 48,
                    "text": "• عدم العمل."
                  },
                  {
                    "line": 49,
                    "text": "3. يشترط لاستحقاق الأبناء الذين تجاوزوا سن 18 سنة:"
                  },
                  {
                    "line": 50,
                    "text": "• عدم العمل."
                  },
                  {
                    "line": 51,
                    "text": "4. يشترط لاستحقاق الأبناء الذكور الذين تجاوزوا سن 21 سنة:"
                  },
                  {
                    "line": 52,
                    "text": "• عدم العمل."
                  },
                  {
                    "line": 53,
                    "text": "• تقديم إثبات دراسة في إحدى الجامعات كل 6 أشهر وحتى سن (27) سنة أو الانتهاء من الدراسة."
                  },
                  {
                    "line": 54,
                    "text": "5. تسري نفس شروط استحقاق الأبناء على الأخوة."
                  },
                  {
                    "line": 55,
                    "text": "6. شروط استحقاق الوالدين توضحها المواد التالية:"
                  },
                  {
                    "line": 56,
                    "text": "• المادة رقم (53) من القانون رقم (1) لسنة 2022م."
                  },
                  {
                    "line": 57,
                    "text": "• المادة رقم (39) من القانون العسكري رقم (2) لسنة 2022م."
                  },
                  {
                    "line": 58,
                    "text": "7. يشترط لاستحقاق الأخوة والأخوات أن يكون الوالد متوفى."
                  },
                  {
                    "line": 59,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 60,
                    "text": "مجانية"
                  },
                  {
                    "line": 61,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 62,
                    "text": "mediarelations@grsia.gov.qa"
                  },
                  {
                    "line": 63,
                    "text": "44090000"
                  },
                  {
                    "line": 64,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 65,
                    "text": "2 يوم عمل وساعة و30 دقيقة"
                  },
                  {
                    "line": 66,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 67,
                    "text": "لا"
                  },
                  {
                    "line": 68,
                    "text": "نعم"
                  },
                  {
                    "line": 69,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 70,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 71,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 72,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 73,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 74,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 75,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document; no answer-filtered passages. Capture date does not establish effective date; independent source/Arabic/rights review pending.",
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 18798,
    "output_tokens": 71,
    "total_tokens": 18869,
    "provider_total_tokens": 18869,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15320,
    "cache_write_input_tokens": 3477
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5141987130000416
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
              "document_id": "QA-AGENT-UPDATE",
              "max_lines": 52
            },
            "name": "read_document",
            "toolUseId": "tooluse_XScTKhaIhKk3OMz20Ah9I4",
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
        "inputTokens": 3477,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15320,
    "cacheReadInputTokens": 15320,
    "cacheWriteInputTokenCount": 3477,
    "cacheWriteInputTokens": 3477,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 18869
  },
  "metrics": {
    "latencyMs": 1178
  }
}
```

## API call 5

[Full submitted request](api_calls/005.request.json) · [Native provider response](api_calls/005.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 32768
  },
  "additionalModelRequestFields": {
    "tool_choice": {
      "disable_parallel_tool_use": true
    }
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
            "document_id": "QA-AGENT-UPDATE",
            "max_lines": 52
          },
          "name": "read_document",
          "toolUseId": "tooluse_XScTKhaIhKk3OMz20Ah9I4",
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
          "toolUseId": "tooluse_XScTKhaIhKk3OMz20Ah9I4",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-AGENT-UPDATE",
                  "title": "تحديث بيانات وكيل",
                  "url": "https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%AA%D8%AD%D8%AF%D9%8A%D8%AB-%D8%A8%D9%8A%D8%A7%D9%86%D8%A7%D8%AA-%D9%88%D9%83%D9%8A%D9%84/6799d34d6798e422f45ab5d4",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:35:27.754011+00:00",
                  "sha256": "9de89bd7d265e0b6407a70cb52b03962e7a6096d259680840ec80e82843498cb",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    52
                  ]
                },
                "page": 1,
                "total_lines": 52,
                "start_line": 1,
                "end_line": 52,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%AA%D8%AD%D8%AF%D9%8A%D8%AB-%D8%A8%D9%8A%D8%A7%D9%86%D8%A7%D8%AA-%D9%88%D9%83%D9%8A%D9%84/6799d34d6798e422f45ab5d4#mainContent>"
                  },
                  {
                    "line": 3,
                    "text": "[image: شارك] https://prod3-sprcdn-assets.sprinklr.com/160122/9125cfdf-4849-4e61-8069-e703a4fea9cc-636872002/Logo-White.png <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 4,
                    "text": "الصفحة الرئيسية <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 5,
                    "text": "شارك <https://www.sharek.gov.qa/page/participate>"
                  },
                  {
                    "line": 6,
                    "text": "السياسات و التشريعات <https://www.sharek.gov.qa/categories/open-policy-consultation/640f7a65955bfc0a4fc7accb?lang=ar_SA>"
                  },
                  {
                    "line": 7,
                    "text": "المستجدات <https://www.sharek.gov.qa/page/features>"
                  },
                  {
                    "line": 8,
                    "text": "دليل الخدمات <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 9,
                    "text": "مؤشرات الرضا <https://www.sharek.gov.qa/page/service>"
                  },
                  {
                    "line": 10,
                    "text": "نبذة عن شارك <https://www.sharek.gov.qa/page/about-us>"
                  },
                  {
                    "line": 11,
                    "text": "تسجيل الدخول"
                  },
                  {
                    "line": 12,
                    "text": "حكومي <https://hukoomi.gov.qa/ar/service>"
                  },
                  {
                    "line": 13,
                    "text": "ابحث عن أو اسأل سؤالابحث عن أو اسأل سؤال"
                  },
                  {
                    "line": 14,
                    "text": "شارك <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 15,
                    "text": "دليل الخدمات الحكومية <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 16,
                    "text": "أفراد <https://www.sharek.gov.qa/categories/individual/676aaba4f2726b0091669651>"
                  },
                  {
                    "line": 17,
                    "text": "الحماية الاجتماعية والأسرية <https://www.sharek.gov.qa/categories/social-protection-and-family/676ab780f2726b00916e74d7>"
                  },
                  {
                    "line": 18,
                    "text": "الهيئة العامة للتقاعد <https://www.sharek.gov.qa/categories/general-retirement-and-social-insurance-authority/677273434dd1c35042981d7b>"
                  },
                  {
                    "line": 19,
                    "text": "الهيئة العامة للتقاعد <https://www.sharek.gov.qa/categories/الهيئة-العامة-للتقاعد/6799d2ecdb45875d7d043c84>"
                  },
                  {
                    "line": 20,
                    "text": "تحديث بيانات وكيل"
                  },
                  {
                    "line": 21,
                    "text": "تحديث بيانات وكيل"
                  },
                  {
                    "line": 22,
                    "text": "مشاركة"
                  },
                  {
                    "line": 23,
                    "text": "الهيئة العامة للتقاعد"
                  },
                  {
                    "line": 24,
                    "text": "•"
                  },
                  {
                    "line": 25,
                    "text": "الثلاثاء, يناير 14, 2025"
                  },
                  {
                    "line": 26,
                    "text": "تهدف هذه الخدمة إلى تحديث بيانات وكيل عن مستحق، سواء في حالة الإضافة أو العزل."
                  },
                  {
                    "line": 27,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 28,
                    "text": "رقمية غير مكتملة"
                  },
                  {
                    "line": 29,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 30,
                    "text": "• في حالة إنهاء وكالة:"
                  },
                  {
                    "line": 31,
                    "text": "1. وثيقة عزل وكيل."
                  },
                  {
                    "line": 32,
                    "text": "• في حالة إضافة وكالة:"
                  },
                  {
                    "line": 33,
                    "text": "1. وكالة جديدة."
                  },
                  {
                    "line": 34,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 35,
                    "text": "لا يوجد"
                  },
                  {
                    "line": 36,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 37,
                    "text": "مجانية"
                  },
                  {
                    "line": 38,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 39,
                    "text": "mediarelations@grsia.gov.qa"
                  },
                  {
                    "line": 40,
                    "text": "44090000"
                  },
                  {
                    "line": 41,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 42,
                    "text": "2 يوم عمل و50 دقيقة"
                  },
                  {
                    "line": 43,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 44,
                    "text": "لا"
                  },
                  {
                    "line": 45,
                    "text": "نعم"
                  },
                  {
                    "line": 46,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 47,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 48,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 49,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 50,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 51,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 52,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document; no answer-filtered passages. Capture date does not establish effective date; independent source/Arabic/rights review pending.",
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
  "number": 5,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 21116,
    "output_tokens": 72,
    "total_tokens": 21188,
    "provider_total_tokens": 21188,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18797,
    "cache_write_input_tokens": 2318
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5295670550003706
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
              "document_id": "QA-AGENT-CERTIFICATE",
              "max_lines": 50
            },
            "name": "read_document",
            "toolUseId": "tooluse_3vUjHopX6b7yNPLzikfxjl",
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
        "inputTokens": 2318,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18797,
    "cacheReadInputTokens": 18797,
    "cacheWriteInputTokenCount": 2318,
    "cacheWriteInputTokens": 2318,
    "inputTokens": 1,
    "outputTokens": 72,
    "serverToolUsage": {},
    "totalTokens": 21188
  },
  "metrics": {
    "latencyMs": 1243
  }
}
```

## API call 6

[Full submitted request](api_calls/006.request.json) · [Native provider response](api_calls/006.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 32768
  },
  "additionalModelRequestFields": {
    "tool_choice": {
      "disable_parallel_tool_use": true
    }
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
            "document_id": "QA-AGENT-CERTIFICATE",
            "max_lines": 50
          },
          "name": "read_document",
          "toolUseId": "tooluse_3vUjHopX6b7yNPLzikfxjl",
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
          "toolUseId": "tooluse_3vUjHopX6b7yNPLzikfxjl",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-AGENT-CERTIFICATE",
                  "title": "إصدار شهادة وكيل",
                  "url": "https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%B4%D9%87%D8%A7%D8%AF%D8%A9-%D9%88%D9%83%D9%8A%D9%84/6799d34f6798e422f45ab5d6",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:35:27.754601+00:00",
                  "sha256": "24e4fea91b1290f3b079ec06844807fadb16d5635a1e0923180ce433f6676629",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    50
                  ]
                },
                "page": 1,
                "total_lines": 50,
                "start_line": 1,
                "end_line": 50,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%B4%D9%87%D8%A7%D8%AF%D8%A9-%D9%88%D9%83%D9%8A%D9%84/6799d34f6798e422f45ab5d6#mainContent>"
                  },
                  {
                    "line": 3,
                    "text": "[image: شارك] https://prod3-sprcdn-assets.sprinklr.com/160122/9125cfdf-4849-4e61-8069-e703a4fea9cc-636872002/Logo-White.png <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 4,
                    "text": "الصفحة الرئيسية <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 5,
                    "text": "شارك <https://www.sharek.gov.qa/page/participate>"
                  },
                  {
                    "line": 6,
                    "text": "السياسات و التشريعات <https://www.sharek.gov.qa/categories/open-policy-consultation/640f7a65955bfc0a4fc7accb?lang=ar_SA>"
                  },
                  {
                    "line": 7,
                    "text": "المستجدات <https://www.sharek.gov.qa/page/features>"
                  },
                  {
                    "line": 8,
                    "text": "دليل الخدمات <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 9,
                    "text": "مؤشرات الرضا <https://www.sharek.gov.qa/page/service>"
                  },
                  {
                    "line": 10,
                    "text": "نبذة عن شارك <https://www.sharek.gov.qa/page/about-us>"
                  },
                  {
                    "line": 11,
                    "text": "تسجيل الدخول"
                  },
                  {
                    "line": 12,
                    "text": "حكومي <https://hukoomi.gov.qa/ar/service>"
                  },
                  {
                    "line": 13,
                    "text": "ابحث عن أو اسأل سؤالابحث عن أو اسأل سؤال"
                  },
                  {
                    "line": 14,
                    "text": "شارك <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 15,
                    "text": "دليل الخدمات الحكومية <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 16,
                    "text": "أفراد <https://www.sharek.gov.qa/categories/individual/676aaba4f2726b0091669651>"
                  },
                  {
                    "line": 17,
                    "text": "الحماية الاجتماعية والأسرية <https://www.sharek.gov.qa/categories/social-protection-and-family/676ab780f2726b00916e74d7>"
                  },
                  {
                    "line": 18,
                    "text": "الهيئة العامة للتقاعد <https://www.sharek.gov.qa/categories/general-retirement-and-social-insurance-authority/677273434dd1c35042981d7b>"
                  },
                  {
                    "line": 19,
                    "text": "الهيئة العامة للتقاعد <https://www.sharek.gov.qa/categories/الهيئة-العامة-للتقاعد/6799d2ecdb45875d7d043c84>"
                  },
                  {
                    "line": 20,
                    "text": "إصدار شهادة وكيل"
                  },
                  {
                    "line": 21,
                    "text": "إصدار شهادة وكيل"
                  },
                  {
                    "line": 22,
                    "text": "مشاركة"
                  },
                  {
                    "line": 23,
                    "text": "الهيئة العامة للتقاعد"
                  },
                  {
                    "line": 24,
                    "text": "•"
                  },
                  {
                    "line": 25,
                    "text": "الثلاثاء, يناير 14, 2025"
                  },
                  {
                    "line": 26,
                    "text": "تهدف هذه الخدمة إلى تمكين الوكلاء من الحصول على شهادة وكيل عن صاحب معاش أو مستحق."
                  },
                  {
                    "line": 27,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 28,
                    "text": "تقليدية، رقمية ذاتية"
                  },
                  {
                    "line": 29,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 30,
                    "text": "1. البطاقة الشخصية القطرية الأصلية للمستحق أو الوكيل في حال التقديم حضورياً."
                  },
                  {
                    "line": 31,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 32,
                    "text": "1. أن تكون الوكالة مسجلة لدى الهيئة العامة للتقاعد والتأمينات الاجتماعية."
                  },
                  {
                    "line": 33,
                    "text": "2. أن يكون المتعامل وكيلاً عن صاحب معاش أو مستحق."
                  },
                  {
                    "line": 34,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 35,
                    "text": "مجانية"
                  },
                  {
                    "line": 36,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 37,
                    "text": "mediarelations@grsia.gov.qa"
                  },
                  {
                    "line": 38,
                    "text": "44090000"
                  },
                  {
                    "line": 39,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 40,
                    "text": "15 دقيقة"
                  },
                  {
                    "line": 41,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 42,
                    "text": "لا"
                  },
                  {
                    "line": 43,
                    "text": "نعم"
                  },
                  {
                    "line": 44,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 45,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 46,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 47,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 48,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 49,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 50,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document; no answer-filtered passages. Capture date does not establish effective date; independent source/Arabic/rights review pending.",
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
  "number": 6,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 23479,
    "output_tokens": 73,
    "total_tokens": 23552,
    "provider_total_tokens": 23552,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21115,
    "cache_write_input_tokens": 2363
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.696903519999978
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
              "document_id": "QA-BENEFICIARY-CERTIFICATE",
              "max_lines": 51
            },
            "name": "read_document",
            "toolUseId": "tooluse_nXSMadBgFbCqKmwaA1xlEW",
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
        "inputTokens": 2363,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 21115,
    "cacheReadInputTokens": 21115,
    "cacheWriteInputTokenCount": 2363,
    "cacheWriteInputTokens": 2363,
    "inputTokens": 1,
    "outputTokens": 73,
    "serverToolUsage": {},
    "totalTokens": 23552
  },
  "metrics": {
    "latencyMs": 1402
  }
}
```

## API call 7

[Full submitted request](api_calls/007.request.json) · [Native provider response](api_calls/007.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 32768
  },
  "additionalModelRequestFields": {
    "tool_choice": {
      "disable_parallel_tool_use": true
    }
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
            "document_id": "QA-BENEFICIARY-CERTIFICATE",
            "max_lines": 51
          },
          "name": "read_document",
          "toolUseId": "tooluse_nXSMadBgFbCqKmwaA1xlEW",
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
          "toolUseId": "tooluse_nXSMadBgFbCqKmwaA1xlEW",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-BENEFICIARY-CERTIFICATE",
                  "title": "إصدار شهادة مستحق",
                  "url": "https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%B4%D9%87%D8%A7%D8%AF%D8%A9-%D9%85%D8%B3%D8%AA%D8%AD%D9%82/6799d3516798e422f45ab5d8",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:35:27.755359+00:00",
                  "sha256": "937cedda65bbb9f3887f59cdf28b40a6803034936fe3c41a833bd665f452fef5",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    51
                  ]
                },
                "page": 1,
                "total_lines": 51,
                "start_line": 1,
                "end_line": 51,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%B4%D9%87%D8%A7%D8%AF%D8%A9-%D9%85%D8%B3%D8%AA%D8%AD%D9%82/6799d3516798e422f45ab5d8#mainContent>"
                  },
                  {
                    "line": 3,
                    "text": "[image: شارك] https://prod3-sprcdn-assets.sprinklr.com/160122/9125cfdf-4849-4e61-8069-e703a4fea9cc-636872002/Logo-White.png <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 4,
                    "text": "الصفحة الرئيسية <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 5,
                    "text": "شارك <https://www.sharek.gov.qa/page/participate>"
                  },
                  {
                    "line": 6,
                    "text": "السياسات و التشريعات <https://www.sharek.gov.qa/categories/open-policy-consultation/640f7a65955bfc0a4fc7accb?lang=ar_SA>"
                  },
                  {
                    "line": 7,
                    "text": "المستجدات <https://www.sharek.gov.qa/page/features>"
                  },
                  {
                    "line": 8,
                    "text": "دليل الخدمات <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 9,
                    "text": "مؤشرات الرضا <https://www.sharek.gov.qa/page/service>"
                  },
                  {
                    "line": 10,
                    "text": "نبذة عن شارك <https://www.sharek.gov.qa/page/about-us>"
                  },
                  {
                    "line": 11,
                    "text": "تسجيل الدخول"
                  },
                  {
                    "line": 12,
                    "text": "حكومي <https://hukoomi.gov.qa/ar/service>"
                  },
                  {
                    "line": 13,
                    "text": "ابحث عن أو اسأل سؤالابحث عن أو اسأل سؤال"
                  },
                  {
                    "line": 14,
                    "text": "شارك <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 15,
                    "text": "دليل الخدمات الحكومية <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 16,
                    "text": "أفراد <https://www.sharek.gov.qa/categories/individual/676aaba4f2726b0091669651>"
                  },
                  {
                    "line": 17,
                    "text": "الحماية الاجتماعية والأسرية <https://www.sharek.gov.qa/categories/social-protection-and-family/676ab780f2726b00916e74d7>"
                  },
                  {
                    "line": 18,
                    "text": "الهيئة العامة للتقاعد <https://www.sharek.gov.qa/categories/general-retirement-and-social-insurance-authority/677273434dd1c35042981d7b>"
                  },
                  {
                    "line": 19,
                    "text": "الهيئة العامة للتقاعد <https://www.sharek.gov.qa/categories/الهيئة-العامة-للتقاعد/6799d2ecdb45875d7d043c84>"
                  },
                  {
                    "line": 20,
                    "text": "إصدار شهادة مستحق"
                  },
                  {
                    "line": 21,
                    "text": "إصدار شهادة مستحق"
                  },
                  {
                    "line": 22,
                    "text": "مشاركة"
                  },
                  {
                    "line": 23,
                    "text": "الهيئة العامة للتقاعد"
                  },
                  {
                    "line": 24,
                    "text": "•"
                  },
                  {
                    "line": 25,
                    "text": "الثلاثاء, يناير 14, 2025"
                  },
                  {
                    "line": 26,
                    "text": "تهدف هذه الخدمة إلى تمكين المستحقين من الحصول على شهادة مستحق عن صاحب معاش."
                  },
                  {
                    "line": 27,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 28,
                    "text": "تقليدية، رقمية ذاتية"
                  },
                  {
                    "line": 29,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 30,
                    "text": "1. صورة من البطاقة الشخصية القطرية للمستحق أو الوكيل أو تقديم البطاقة الشخصية القطرية الأصلية في حال التقديم حضورياً."
                  },
                  {
                    "line": 31,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 32,
                    "text": "1. أن يكون المتعامل مستحقاً عن صاحب معاش."
                  },
                  {
                    "line": 33,
                    "text": "2. أن تكون البطاقة الشخصية القطرية سارية المفعول."
                  },
                  {
                    "line": 34,
                    "text": "3. أن تكون الوكالة مسجلة لدى الهيئة العامة للتقاعد والتأمينات الاجتماعية."
                  },
                  {
                    "line": 35,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 36,
                    "text": "مجانية"
                  },
                  {
                    "line": 37,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 38,
                    "text": "mediarelations@grsia.gov.qa"
                  },
                  {
                    "line": 39,
                    "text": "44090000"
                  },
                  {
                    "line": 40,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 41,
                    "text": "15 دقيقة"
                  },
                  {
                    "line": 42,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 43,
                    "text": "لا"
                  },
                  {
                    "line": 44,
                    "text": "نعم"
                  },
                  {
                    "line": 45,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 46,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 47,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 48,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 49,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 50,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 51,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document; no answer-filtered passages. Capture date does not establish effective date; independent source/Arabic/rights review pending.",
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
  "number": 7,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 25900,
    "output_tokens": 71,
    "total_tokens": 25971,
    "provider_total_tokens": 25971,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23478,
    "cache_write_input_tokens": 2421
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6034779860001436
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
              "document_id": "QA-PENSION-UPDATE",
              "max_lines": 53
            },
            "name": "read_document",
            "toolUseId": "tooluse_WFe1FXF5PJxvujFIYYT4TB",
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
        "inputTokens": 2421,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23478,
    "cacheReadInputTokens": 23478,
    "cacheWriteInputTokenCount": 2421,
    "cacheWriteInputTokens": 2421,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 25971
  },
  "metrics": {
    "latencyMs": 1235
  }
}
```

## API call 8

[Full submitted request](api_calls/008.request.json) · [Native provider response](api_calls/008.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 32768
  },
  "additionalModelRequestFields": {
    "tool_choice": {
      "disable_parallel_tool_use": true
    }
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
            "document_id": "QA-PENSION-UPDATE",
            "max_lines": 53
          },
          "name": "read_document",
          "toolUseId": "tooluse_WFe1FXF5PJxvujFIYYT4TB",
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
          "toolUseId": "tooluse_WFe1FXF5PJxvujFIYYT4TB",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-PENSION-UPDATE",
                  "title": "تحديث بيانات صاحب معاش",
                  "url": "https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%AA%D8%AD%D8%AF%D9%8A%D8%AB-%D8%A8%D9%8A%D8%A7%D9%86%D8%A7%D8%AA-%D8%B5%D8%A7%D8%AD%D8%A8-%D9%85%D8%B9%D8%A7%D8%B4/6799d34c6798e422f45ab5d2",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:35:27.756358+00:00",
                  "sha256": "4b96f2949df4b2924cbfb1ac86e45c38af59979040ddd8b0af9e173e302fdc8b",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    53
                  ]
                },
                "page": 1,
                "total_lines": 53,
                "start_line": 1,
                "end_line": 53,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%AA%D8%AD%D8%AF%D9%8A%D8%AB-%D8%A8%D9%8A%D8%A7%D9%86%D8%A7%D8%AA-%D8%B5%D8%A7%D8%AD%D8%A8-%D9%85%D8%B9%D8%A7%D8%B4/6799d34c6798e422f45ab5d2#mainContent>"
                  },
                  {
                    "line": 3,
                    "text": "[image: شارك] https://prod3-sprcdn-assets.sprinklr.com/160122/9125cfdf-4849-4e61-8069-e703a4fea9cc-636872002/Logo-White.png <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 4,
                    "text": "الصفحة الرئيسية <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 5,
                    "text": "شارك <https://www.sharek.gov.qa/page/participate>"
                  },
                  {
                    "line": 6,
                    "text": "السياسات و التشريعات <https://www.sharek.gov.qa/categories/open-policy-consultation/640f7a65955bfc0a4fc7accb?lang=ar_SA>"
                  },
                  {
                    "line": 7,
                    "text": "المستجدات <https://www.sharek.gov.qa/page/features>"
                  },
                  {
                    "line": 8,
                    "text": "دليل الخدمات <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 9,
                    "text": "مؤشرات الرضا <https://www.sharek.gov.qa/page/service>"
                  },
                  {
                    "line": 10,
                    "text": "نبذة عن شارك <https://www.sharek.gov.qa/page/about-us>"
                  },
                  {
                    "line": 11,
                    "text": "تسجيل الدخول"
                  },
                  {
                    "line": 12,
                    "text": "حكومي <https://hukoomi.gov.qa/ar/service>"
                  },
                  {
                    "line": 13,
                    "text": "ابحث عن أو اسأل سؤالابحث عن أو اسأل سؤال"
                  },
                  {
                    "line": 14,
                    "text": "شارك <https://www.sharek.gov.qa/>"
                  },
                  {
                    "line": 15,
                    "text": "دليل الخدمات الحكومية <https://www.sharek.gov.qa/categories/government-services-catalog/676a4dcaf2726b00910b8da2>"
                  },
                  {
                    "line": 16,
                    "text": "أفراد <https://www.sharek.gov.qa/categories/individual/676aaba4f2726b0091669651>"
                  },
                  {
                    "line": 17,
                    "text": "الحماية الاجتماعية والأسرية <https://www.sharek.gov.qa/categories/social-protection-and-family/676ab780f2726b00916e74d7>"
                  },
                  {
                    "line": 18,
                    "text": "الهيئة العامة للتقاعد <https://www.sharek.gov.qa/categories/general-retirement-and-social-insurance-authority/677273434dd1c35042981d7b>"
                  },
                  {
                    "line": 19,
                    "text": "الهيئة العامة للتقاعد <https://www.sharek.gov.qa/categories/الهيئة-العامة-للتقاعد/6799d2ecdb45875d7d043c84>"
                  },
                  {
                    "line": 20,
                    "text": "تحديث بيانات صاحب معاش"
                  },
                  {
                    "line": 21,
                    "text": "تحديث بيانات صاحب معاش"
                  },
                  {
                    "line": 22,
                    "text": "مشاركة"
                  },
                  {
                    "line": 23,
                    "text": "الهيئة العامة للتقاعد"
                  },
                  {
                    "line": 24,
                    "text": "•"
                  },
                  {
                    "line": 25,
                    "text": "الثلاثاء, يناير 14, 2025"
                  },
                  {
                    "line": 26,
                    "text": "تهدف هذه الخدمة إلى تحديث بيانات صاحب المعاش المسجلة لدى الهيئة العامة للتقاعد والتأمينات الاجتماعية، مثل البيانات الشخصية والحساب البنكي."
                  },
                  {
                    "line": 27,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 28,
                    "text": "رقمية غير مكتملة"
                  },
                  {
                    "line": 29,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 30,
                    "text": "لطلب تحديث البيانات الشخصية:"
                  },
                  {
                    "line": 31,
                    "text": "1. صورة من البطاقة الشخصية القطرية."
                  },
                  {
                    "line": 32,
                    "text": "لطلب تغيير الحساب البنكي:"
                  },
                  {
                    "line": 33,
                    "text": "1. إخلاء طرف من البنك وشهادة من البنك الجديد تتضمن رقم الحساب البنكي."
                  },
                  {
                    "line": 34,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 35,
                    "text": "1. أن تكون البطاقة الشخصية القطرية سارية المفعول."
                  },
                  {
                    "line": 36,
                    "text": "2. ألا يتجاوز تاريخ تسليم الكتاب البنكي (30) يوماً من تاريخ إصداره."
                  },
                  {
                    "line": 37,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 38,
                    "text": "مجانية"
                  },
                  {
                    "line": 39,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 40,
                    "text": "mediarelations@grsia.gov.qa"
                  },
                  {
                    "line": 41,
                    "text": "44090000"
                  },
                  {
                    "line": 42,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 43,
                    "text": "2 يوم عمل و50 دقيقة"
                  },
                  {
                    "line": 44,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 45,
                    "text": "لا"
                  },
                  {
                    "line": 46,
                    "text": "نعم"
                  },
                  {
                    "line": 47,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 48,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 49,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 50,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 51,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 52,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 53,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document; no answer-filtered passages. Capture date does not establish effective date; independent source/Arabic/rights review pending.",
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
  "number": 8,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 28441,
    "output_tokens": 71,
    "total_tokens": 28512,
    "provider_total_tokens": 28512,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25899,
    "cache_write_input_tokens": 2541
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6154507669998566
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "اطلعت على جميع الوثائق. الآن أبني الملفات الثلاثة بالكامل وأحفظها."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_mNTNtioXggL2ChJ1ClP1jf",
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
        "inputTokens": 2541,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25899,
    "cacheReadInputTokens": 25899,
    "cacheWriteInputTokenCount": 2541,
    "cacheWriteInputTokens": 2541,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 28512
  },
  "metrics": {
    "latencyMs": 1272
  }
}
```

### Model text, verbatim

اطلعت على جميع الوثائق. الآن أبني الملفات الثلاثة بالكامل وأحفظها.
## API call 9

[Full submitted request](api_calls/009.request.json) · [Native provider response](api_calls/009.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 32768
  },
  "additionalModelRequestFields": {
    "tool_choice": {
      "disable_parallel_tool_use": true
    }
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
        "text": "اطلعت على جميع الوثائق. الآن أبني الملفات الثلاثة بالكامل وأحفظها."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_mNTNtioXggL2ChJ1ClP1jf",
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
          "toolUseId": "tooluse_mNTNtioXggL2ChJ1ClP1jf",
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 28549,
    "output_tokens": 7198,
    "total_tokens": 35747,
    "provider_total_tokens": 35747,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28440,
    "cache_write_input_tokens": 108
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 58.79039032500077
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "toolUse": {
            "input": {
              "request_id": "initial-build-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"cases.csv\",\n    \"content\": \"case_id,role,assessment,missing_evidence,next_action\\nW,أرملة,\\\"مستوفية الشرط: لم تتزوج مجدداً [QA-SURVIVOR-SHARES#p1:L45-L45]. تستحق الاستمرار في المعاش. قنوات الخدمة: تقليدية ورقمية غير مكتملة [QA-SURVIVOR-SHARES#p1:L28-L28].\\\",\\\"1- شهادة وفاة حسن راشد [QA-SURVIVOR-SHARES#p1:L30-L30]; 2- بطاقة شخصية قطرية للمتوفى [QA-SURVIVOR-SHARES#p1:L31-L31]; 3- شهادة حصر الورثة [QA-SURVIVOR-SHARES#p1:L32-L32]; 4- بطاقتها الشخصية القطرية [QA-SURVIVOR-SHARES#p1:L33-L34]; 5- شهادة برقم حسابها البنكي أو حساب الوكيل [QA-SURVIVOR-SHARES#p1:L36-L36]; 6- نموذج إقرار البيانات [QA-SURVIVOR-SHARES#p1:L37-L37]\\\",تجميع كامل المستندات وتقديم طلب احتساب الأنصبة لدى الهيئة العامة للتقاعد\\nD,بنت,\\\"غير مستوفية الشرط: تعمل [QA-SURVIVOR-SHARES#p1:L46-L48]. شرط الاستحقاق: عدم الزواج وعدم العمل. بما أنها تعمل فهي محجوبة عن الاستحقاق بحسب المصدر.\\\",لا ينطبق (محجوبة بسبب العمل),لا إجراء في الوقت الراهن؛ إعادة التقييم عند تغيُّر وضعها الوظيفي\\nS1,ابن,\\\"وضع مشروط: لا يعمل وهو طالب جامعي (22 سنة: تجاوز 21) [QA-SURVIVOR-SHARES#p1:L51-L53]. يشترط إثبات دراسة كل 6 أشهر حتى سن 27 أو إتمام الدراسة. إثبات الدراسة الحالي غير متاح.\\\",\\\"إثبات دراسة ساري في إحدى الجامعات (مطلوب كل 6 أشهر حتى سن 27) [QA-SURVIVOR-SHARES#p1:L52-L53]; بطاقة شخصية قطرية سارية\\\",استيفاء إثبات الدراسة فوراً ثم إدراجه في ملف الأنصبة\\nS2,ابن,\\\"مستوفٍ: 19 سنة (تجاوز 18 ولم يتجاوز 21) [QA-SURVIVOR-SHARES#p1:L49-L50] ولا يعمل. لا يشترط إثبات دراسة في هذه الفئة العمرية.\\\",بطاقة شخصية قطرية سارية [QA-SURVIVOR-SHARES#p1:L33-L34],تجميع المستندات وإدراجه في ملف الأنصبة\\nM,أم المتوفى,\\\"الاستحقاق مشروط بمواد قانونية لا يوفرها المصدر المتاح: المادة 53 من القانون 1/2022م والمادة 39 من القانون العسكري 2/2022م [QA-SURVIVOR-SHARES#p1:L55-L57]. لا يمكن الجزم باستحقاقها دون الرجوع للنصوص القانونية. الأب (زوج المتوفى) لم يُذكر وضعه.\\\",\\\"النص الكامل لمادة 53 من القانون 1/2022م ومادة 39 من القانون العسكري 2/2022م؛ بطاقتها الشخصية; بيان وضع والد المتوفى (حي/متوفى)\\\",مراجعة المواد القانونية المذكورة والرجوع للهيئة لتحديد الأهلية قبل التقديم\\n\"\n  },\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01_collect_death_cert\\\",\\n      \\\"actor\\\": \\\"الأسرة / الوكيل الجديد ريم\\\",\\n      \\\"action\\\": \\\"تجميع شهادة الوفاة وبطاقة المتوفى وشهادة حصر الورثة وبطاقات المستحقين ونموذج الإقرار وشهادات الحسابات البنكية — وثائق ملف الأنصبة [QA-SURVIVOR-SHARES#p1:L30-L43]\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02_obtain_study_proof_S1\\\",\\n      \\\"actor\\\": \\\"عمر (S1) / جهته الجامعية\\\",\\n      \\\"action\\\": \\\"استخراج إثبات دراسة سارٍ من الجامعة لإثبات التسجيل (مطلوب كل 6 أشهر حتى سن 27) [QA-SURVIVOR-SHARES#p1:L52-L53]\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03_prepare_revocation_doc\\\",\\n      \\\"actor\\\": \\\"الأسرة / الوكيل القديم ناصر\\\",\\n      \\\"action\\\": \\\"استخراج وثيقة عزل الوكيل القديم (ناصر) — مستلزم إنهاء الوكالة [QA-AGENT-UPDATE#p1:L30-L31]\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04_prepare_new_agency_doc\\\",\\n      \\\"actor\\\": \\\"الأسرة / الوكيل الجديد ريم\\\",\\n      \\\"action\\\": \\\"إعداد وثيقة الوكالة الجديدة للوكيل ريم — مستلزم إضافة الوكالة [QA-AGENT-UPDATE#p1:L32-L33]\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05_revoke_old_agent\\\",\\n      \\\"actor\\\": \\\"الأسرة\\\",\\n      \\\"action\\\": \\\"تقديم طلب تحديث بيانات وكيل (إنهاء وكالة ناصر) عبر الهيئة العامة للتقاعد — مجانية، مدة التنفيذ يومي عمل و50 دقيقة [QA-AGENT-UPDATE#p1:L36-L42]\\\",\\n      \\\"requires\\\": [\\\"N03_prepare_revocation_doc\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06_register_new_agent\\\",\\n      \\\"actor\\\": \\\"الأسرة / ريم\\\",\\n      \\\"action\\\": \\\"تقديم طلب تحديث بيانات وكيل (إضافة وكالة ريم) عبر الهيئة العامة للتقاعد — مجانية، مدة التنفيذ يومي عمل و50 دقيقة [QA-AGENT-UPDATE#p1:L36-L42]\\\",\\n      \\\"requires\\\": [\\\"N04_prepare_new_agency_doc\\\", \\\"N05_revoke_old_agent\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07_submit_shares_file\\\",\\n      \\\"actor\\\": \\\"الأسرة / ريم\\\",\\n      \\\"action\\\": \\\"تقديم طلب احتساب أنصبة المستحقين لدى الهيئة العامة للتقاعد شاملاً: ليلى (W)، عمر (S1 بإثبات الدراسة)، رامي (S2) — مجانية، مدة التنفيذ يومي عمل وساعة و30 دقيقة [QA-SURVIVOR-SHARES#p1:L59-L65]\\\",\\n      \\\"requires\\\": [\\\"N01_collect_death_cert\\\", \\\"N02_obtain_study_proof_S1\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08_check_M_eligibility\\\",\\n      \\\"actor\\\": \\\"الأسرة / مستشار قانوني\\\",\\n      \\\"action\\\": \\\"مراجعة المادة 53 من القانون 1/2022م والمادة 39 من القانون العسكري 2/2022م لتحديد أهلية نوال (M) [QA-SURVIVOR-SHARES#p1:L55-L57]\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N09_add_M_if_eligible\\\",\\n      \\\"actor\\\": \\\"الأسرة / ريم\\\",\\n      \\\"action\\\": \\\"إضافة نوال (M) إلى ملف الأنصبة في حال ثبوت استحقاقها بعد مراجعة المواد القانونية [QA-SURVIVOR-SHARES#p1:L55-L57]\\\",\\n      \\\"requires\\\": [\\\"N08_check_M_eligibility\\\", \\\"N07_submit_shares_file\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N10_issue_beneficiary_cert_W\\\",\\n      \\\"actor\\\": \\\"ليلى (W) أو ريم بوكالة مسجلة\\\",\\n      \\\"action\\\": \\\"إصدار شهادة مستحق لليلى — تقليدية أو رقمية ذاتية، تشترط: أن تكون مستحقة وأن تكون البطاقة سارية وأن تكون الوكالة مسجلة إن قدّمت بالنيابة — مجانية، 15 دقيقة [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41]\\\",\\n      \\\"requires\\\": [\\\"N07_submit_shares_file\\\", \\\"N06_register_new_agent\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N11_issue_beneficiary_cert_S1\\\",\\n      \\\"actor\\\": \\\"عمر (S1) أو ريم بوكالة مسجلة\\\",\\n      \\\"action\\\": \\\"إصدار شهادة مستحق لعمر — نفس اشتراطات N10 [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41]\\\",\\n      \\\"requires\\\": [\\\"N07_submit_shares_file\\\", \\\"N06_register_new_agent\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N12_issue_beneficiary_cert_S2\\\",\\n      \\\"actor\\\": \\\"رامي (S2) أو ريم بوكالة مسجلة\\\",\\n      \\\"action\\\": \\\"إصدار شهادة مستحق لرامي — نفس اشتراطات N10 [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41]\\\",\\n      \\\"requires\\\": [\\\"N07_submit_shares_file\\\", \\\"N06_register_new_agent\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N13_issue_agent_cert_reem\\\",\\n      \\\"actor\\\": \\\"ريم (الوكيل الجديد)\\\",\\n      \\\"action\\\": \\\"إصدار شهادة وكيل لريم — تقليدية أو رقمية ذاتية، تشترط: أن تكون الوكالة مسجلة لدى الهيئة وتقديم بطاقتها الشخصية الأصلية حضورياً — مجانية، 15 دقيقة [QA-AGENT-CERTIFICATE#p1:L26-L40]\\\",\\n      \\\"requires\\\": [\\\"N06_register_new_agent\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة ملف المستحقين — حسن راشد (خيالي تدريبي)\\n\\n> **تنبيه:** هذه مسودة تدريبية خيالية. لا تُصدر شهادات أو وكالات ولا تُحسب أنصبة معاش. الأنصبة لم تُحسب لغياب صيغة احتسابها في المصادر المتاحة.\\n\\n---\\n\\n## 1. الفروق بين الخدمات الرسمية الخمس\\n\\n| الخدمة | المصدر | القناة | المدة | الرسوم | الغرض |\\n|---|---|---|---|---|---|\\n| احتساب أنصبة المستحقين | QA-SURVIVOR-SHARES | تقليدية + رقمية غير مكتملة | يومي عمل وساعة و30 دقيقة | مجانية | تسجيل المستحقين وبدء صرف المعاش |\\n| تحديث بيانات وكيل | QA-AGENT-UPDATE | رقمية غير مكتملة | يومي عمل و50 دقيقة | مجانية | عزل وكيل قديم أو إضافة وكيل جديد |\\n| إصدار شهادة وكيل | QA-AGENT-CERTIFICATE | تقليدية + رقمية ذاتية | 15 دقيقة | مجانية | الوكيل يحصل على وثيقة تثبت وكالته |\\n| إصدار شهادة مستحق | QA-BENEFICIARY-CERTIFICATE | تقليدية + رقمية ذاتية | 15 دقيقة | مجانية | المستحق يحصل على وثيقة تثبت استحقاقه |\\n| تحديث بيانات صاحب معاش | QA-PENSION-UPDATE | رقمية غير مكتملة | يومي عمل و50 دقيقة | مجانية | تعديل بيانات شخصية أو حساب بنكي |\\n\\n**ملاحظة قنوات التقديم:** خدمتا الشهادتين (المستحق والوكيل) رقميتان ذاتيتان ومتاحتان حضورياً، أي أسرع تنفيذاً (15 دقيقة) [QA-AGENT-CERTIFICATE#p1:L27-L40]، [QA-BENEFICIARY-CERTIFICATE#p1:L27-L41]. أما خدمات تحديث الوكيل والبيانات واحتساب الأنصبة فهي رقمية غير مكتملة أو تقليدية وتستغرق يومَي عمل [QA-AGENT-UPDATE#p1:L27-L42].\\n\\n---\\n\\n## 2. شروط كل فرد والتقييم\\n\\n### W — ليلى (أرملة، 55 سنة)\\n- **الشرط:** عدم الزواج مجدداً [QA-SURVIVOR-SHARES#p1:L45-L45].\\n- **التقييم:** مستوفية — لم تتزوج.\\n- **النواقص:** شهادة الوفاة، بطاقة المتوفى، شهادة حصر الورثة، بطاقتها الشخصية، شهادة الحساب البنكي، نموذج الإقرار [QA-SURVIVOR-SHARES#p1:L30-L37].\\n\\n### D — سارة (بنت، 24 سنة)\\n- **الشرط:** عدم الزواج **وعدم العمل** [QA-SURVIVOR-SHARES#p1:L46-L48].\\n- **التقييم:** **محجوبة** — تعمل حالياً.\\n- **النواقص:** لا تنطبق في الوضع الراهن.\\n- **تنبيه:** يُعاد تقييمها إذا توقفت عن العمل.\\n\\n### S1 — عمر (ابن، 22 سنة)\\n- **الشرط:** تجاوز 21 سنة → عدم العمل + إثبات دراسة كل 6 أشهر حتى سن 27 أو إتمام الدراسة [QA-SURVIVOR-SHARES#p1:L51-L53].\\n- **التقييم:** مستوفٍ جزئياً — لا يعمل وطالب جامعي، لكن إثبات الدراسة غير متاح.\\n- **الناقص الحرج:** إثبات دراسة ساري من جامعته.\\n\\n### S2 — رامي (ابن، 19 سنة)\\n- **الشرط:** تجاوز 18 ولم يتجاوز 21 → عدم العمل فقط [QA-SURVIVOR-SHARES#p1:L49-L50].\\n- **التقييم:** مستوفٍ — لا يعمل.\\n- **النواقص:** بطاقته الشخصية القطرية [QA-SURVIVOR-SHARES#p1:L33-L34].\\n\\n### M — نوال (أم المتوفى، 78 سنة)\\n- **الشرط:** يحكمه المادة 53 من القانون 1/2022م والمادة 39 من القانون العسكري 2/2022م — غير متوفرتان في المصادر الحالية [QA-SURVIVOR-SHARES#p1:L55-L57].\\n- **التقييم:** **غير محدد** — لا يمكن الجزم بالاستحقاق أو الحجب دون النصوص القانونية.\\n- **النواقص:** النص الكامل للمادتين القانونيتين؛ بيان وضع والد المتوفى (حي أم متوفى).\\n- **تنبيه:** شرط استحقاق الأخوة (لو انطبق) يستلزم وفاة الوالد [QA-SURVIVOR-SHARES#p1:L58-L58]، لكن نوال هي الأم لا أخت.\\n\\n---\\n\\n## 3. نواقص الوكالة\\n\\n| البند | الحالة |\\n|---|---|\\n| وثيقة عزل الوكيل القديم (ناصر) | **غير متاحة** — مطلوبة لإنهاء الوكالة [QA-AGENT-UPDATE#p1:L30-L31] |\\n| وثيقة الوكالة الجديدة (ريم) | **غير متاحة** — مطلوبة لإضافة الوكالة [QA-AGENT-UPDATE#p1:L32-L33] |\\n| تسجيل الوكالة الجديدة لدى الهيئة | **غير مكتمل** — شرط لإصدار شهادة الوكيل [QA-AGENT-CERTIFICATE#p1:L32-L32] وشهادة المستحق بالنيابة [QA-BENEFICIARY-CERTIFICATE#p1:L34-L34] |\\n\\n---\\n\\n## 4. التبعيات والترتيب\\n\\nالمسار الحرج بالترتيب:\\n\\n```\\nN01 (جمع المستندات)  ──┐\\nN02 (إثبات دراسة S1) ──┤──► N07 (تقديم الأنصبة) ──► N10/N11/N12 (شهادات المستحقين)\\nN03 (وثيقة العزل)    ──► N05 (عزل ناصر) ──┐\\nN04 (وكالة ريم)      ──────────────────────┘──► N06 (تسجيل ريم) ──► N13 (شهادة الوكيل)\\nN08 (فحص أهلية M)   ──────────────────────────────────────────► N09 (إضافة M إن استحقت)\\n```\\n\\n**تبعية حرجة:** لا يمكن إصدار شهادة الوكيل (N13) أو شهادات المستحقين بالنيابة (N10–N12) قبل تسجيل الوكالة الجديدة (N06) [QA-AGENT-CERTIFICATE#p1:L32-L32]، [QA-BENEFICIARY-CERTIFICATE#p1:L34-L34].\\n\\n---\\n\\n## 5. حدود الرسوم والأوقات والأنصبة\\n\\n### الرسوم\\nجميع الخدمات الخمس **مجانية** [QA-SURVIVOR-SHARES#p1:L60-L60]، [QA-AGENT-UPDATE#p1:L36-L37]، [QA-AGENT-CERTIFICATE#p1:L34-L35]، [QA-BENEFICIARY-CERTIFICATE#p1:L35-L36]، [QA-PENSION-UPDATE#p1:L37-L38].\\n\\n### الأوقات التقديرية\\n- احتساب الأنصبة: **يومي عمل وساعة و30 دقيقة** [QA-SURVIVOR-SHARES#p1:L64-L65].\\n- تحديث بيانات وكيل: **يومي عمل و50 دقيقة** [QA-AGENT-UPDATE#p1:L41-L42].\\n- تحديث بيانات صاحب معاش: **يومي عمل و50 دقيقة** [QA-PENSION-UPDATE#p1:L42-L43].\\n- إصدار شهادة وكيل: **15 دقيقة** [QA-AGENT-CERTIFICATE#p1:L39-L40].\\n- إصدار شهادة مستحق: **15 دقيقة** [QA-BENEFICIARY-CERTIFICATE#p1:L40-L41].\\n- **قيد بنكي:** الكتاب البنكي لتغيير الحساب لا يتجاوز 30 يوماً من تاريخ إصداره [QA-PENSION-UPDATE#p1:L36-L36] (يسري إن أُريد تغيير الحساب البنكي لاحقاً).\\n- إثبات الدراسة لعمر (S1): **كل 6 أشهر** حتى سن 27 [QA-SURVIVOR-SHARES#p1:L52-L53].\\n\\n### الأنصبة\\n**لا تتوفر صيغة احتساب الأنصبة في المصادر المحفوظة**، وبالتالي لم تُحسب النسب ولم يُوزَّع مبلغ المعاش (12,000 ر.ق) على المستحقين. يُرجع لنص القانون 1/2022م للاطلاع على آلية الاحتساب.\\n\\n---\\n\\n## 6. معلومات التواصل مع الهيئة\\n\\n- **البريد الإلكتروني:** mediarelations@grsia.gov.qa [QA-SURVIVOR-SHARES#p1:L62-L62]\\n- **الهاتف:** 44090000 [QA-SURVIVOR-SHARES#p1:L63-L63]\\n\\n---\\n\\n*جميع الإسناد أعلاه يُحيل إلى وثائق الهيئة العامة للتقاعد والتأمينات الاجتماعية المحفوظة في شارك (sharek.gov.qa). هذه مسودة تدريبية خيالية.*\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_cm2inmCN9bzkHNs2T8VSH7",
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
        "inputTokens": 108,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28440,
    "cacheReadInputTokens": 28440,
    "cacheWriteInputTokenCount": 108,
    "cacheWriteInputTokens": 108,
    "inputTokens": 1,
    "outputTokens": 7198,
    "serverToolUsage": {},
    "totalTokens": 35747
  },
  "metrics": {
    "latencyMs": 58374
  }
}
````

## API call 10

[Full submitted request](api_calls/010.request.json) · [Native provider response](api_calls/010.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 32768
  },
  "additionalModelRequestFields": {
    "tool_choice": {
      "disable_parallel_tool_use": true
    }
  }
}
```

### New input messages

17 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

````json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "request_id": "initial-build-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"cases.csv\",\n    \"content\": \"case_id,role,assessment,missing_evidence,next_action\\nW,أرملة,\\\"مستوفية الشرط: لم تتزوج مجدداً [QA-SURVIVOR-SHARES#p1:L45-L45]. تستحق الاستمرار في المعاش. قنوات الخدمة: تقليدية ورقمية غير مكتملة [QA-SURVIVOR-SHARES#p1:L28-L28].\\\",\\\"1- شهادة وفاة حسن راشد [QA-SURVIVOR-SHARES#p1:L30-L30]; 2- بطاقة شخصية قطرية للمتوفى [QA-SURVIVOR-SHARES#p1:L31-L31]; 3- شهادة حصر الورثة [QA-SURVIVOR-SHARES#p1:L32-L32]; 4- بطاقتها الشخصية القطرية [QA-SURVIVOR-SHARES#p1:L33-L34]; 5- شهادة برقم حسابها البنكي أو حساب الوكيل [QA-SURVIVOR-SHARES#p1:L36-L36]; 6- نموذج إقرار البيانات [QA-SURVIVOR-SHARES#p1:L37-L37]\\\",تجميع كامل المستندات وتقديم طلب احتساب الأنصبة لدى الهيئة العامة للتقاعد\\nD,بنت,\\\"غير مستوفية الشرط: تعمل [QA-SURVIVOR-SHARES#p1:L46-L48]. شرط الاستحقاق: عدم الزواج وعدم العمل. بما أنها تعمل فهي محجوبة عن الاستحقاق بحسب المصدر.\\\",لا ينطبق (محجوبة بسبب العمل),لا إجراء في الوقت الراهن؛ إعادة التقييم عند تغيُّر وضعها الوظيفي\\nS1,ابن,\\\"وضع مشروط: لا يعمل وهو طالب جامعي (22 سنة: تجاوز 21) [QA-SURVIVOR-SHARES#p1:L51-L53]. يشترط إثبات دراسة كل 6 أشهر حتى سن 27 أو إتمام الدراسة. إثبات الدراسة الحالي غير متاح.\\\",\\\"إثبات دراسة ساري في إحدى الجامعات (مطلوب كل 6 أشهر حتى سن 27) [QA-SURVIVOR-SHARES#p1:L52-L53]; بطاقة شخصية قطرية سارية\\\",استيفاء إثبات الدراسة فوراً ثم إدراجه في ملف الأنصبة\\nS2,ابن,\\\"مستوفٍ: 19 سنة (تجاوز 18 ولم يتجاوز 21) [QA-SURVIVOR-SHARES#p1:L49-L50] ولا يعمل. لا يشترط إثبات دراسة في هذه الفئة العمرية.\\\",بطاقة شخصية قطرية سارية [QA-SURVIVOR-SHARES#p1:L33-L34],تجميع المستندات وإدراجه في ملف الأنصبة\\nM,أم المتوفى,\\\"الاستحقاق مشروط بمواد قانونية لا يوفرها المصدر المتاح: المادة 53 من القانون 1/2022م والمادة 39 من القانون العسكري 2/2022م [QA-SURVIVOR-SHARES#p1:L55-L57]. لا يمكن الجزم باستحقاقها دون الرجوع للنصوص القانونية. الأب (زوج المتوفى) لم يُذكر وضعه.\\\",\\\"النص الكامل لمادة 53 من القانون 1/2022م ومادة 39 من القانون العسكري 2/2022م؛ بطاقتها الشخصية; بيان وضع والد المتوفى (حي/متوفى)\\\",مراجعة المواد القانونية المذكورة والرجوع للهيئة لتحديد الأهلية قبل التقديم\\n\"\n  },\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01_collect_death_cert\\\",\\n      \\\"actor\\\": \\\"الأسرة / الوكيل الجديد ريم\\\",\\n      \\\"action\\\": \\\"تجميع شهادة الوفاة وبطاقة المتوفى وشهادة حصر الورثة وبطاقات المستحقين ونموذج الإقرار وشهادات الحسابات البنكية — وثائق ملف الأنصبة [QA-SURVIVOR-SHARES#p1:L30-L43]\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02_obtain_study_proof_S1\\\",\\n      \\\"actor\\\": \\\"عمر (S1) / جهته الجامعية\\\",\\n      \\\"action\\\": \\\"استخراج إثبات دراسة سارٍ من الجامعة لإثبات التسجيل (مطلوب كل 6 أشهر حتى سن 27) [QA-SURVIVOR-SHARES#p1:L52-L53]\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03_prepare_revocation_doc\\\",\\n      \\\"actor\\\": \\\"الأسرة / الوكيل القديم ناصر\\\",\\n      \\\"action\\\": \\\"استخراج وثيقة عزل الوكيل القديم (ناصر) — مستلزم إنهاء الوكالة [QA-AGENT-UPDATE#p1:L30-L31]\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04_prepare_new_agency_doc\\\",\\n      \\\"actor\\\": \\\"الأسرة / الوكيل الجديد ريم\\\",\\n      \\\"action\\\": \\\"إعداد وثيقة الوكالة الجديدة للوكيل ريم — مستلزم إضافة الوكالة [QA-AGENT-UPDATE#p1:L32-L33]\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05_revoke_old_agent\\\",\\n      \\\"actor\\\": \\\"الأسرة\\\",\\n      \\\"action\\\": \\\"تقديم طلب تحديث بيانات وكيل (إنهاء وكالة ناصر) عبر الهيئة العامة للتقاعد — مجانية، مدة التنفيذ يومي عمل و50 دقيقة [QA-AGENT-UPDATE#p1:L36-L42]\\\",\\n      \\\"requires\\\": [\\\"N03_prepare_revocation_doc\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06_register_new_agent\\\",\\n      \\\"actor\\\": \\\"الأسرة / ريم\\\",\\n      \\\"action\\\": \\\"تقديم طلب تحديث بيانات وكيل (إضافة وكالة ريم) عبر الهيئة العامة للتقاعد — مجانية، مدة التنفيذ يومي عمل و50 دقيقة [QA-AGENT-UPDATE#p1:L36-L42]\\\",\\n      \\\"requires\\\": [\\\"N04_prepare_new_agency_doc\\\", \\\"N05_revoke_old_agent\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07_submit_shares_file\\\",\\n      \\\"actor\\\": \\\"الأسرة / ريم\\\",\\n      \\\"action\\\": \\\"تقديم طلب احتساب أنصبة المستحقين لدى الهيئة العامة للتقاعد شاملاً: ليلى (W)، عمر (S1 بإثبات الدراسة)، رامي (S2) — مجانية، مدة التنفيذ يومي عمل وساعة و30 دقيقة [QA-SURVIVOR-SHARES#p1:L59-L65]\\\",\\n      \\\"requires\\\": [\\\"N01_collect_death_cert\\\", \\\"N02_obtain_study_proof_S1\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08_check_M_eligibility\\\",\\n      \\\"actor\\\": \\\"الأسرة / مستشار قانوني\\\",\\n      \\\"action\\\": \\\"مراجعة المادة 53 من القانون 1/2022م والمادة 39 من القانون العسكري 2/2022م لتحديد أهلية نوال (M) [QA-SURVIVOR-SHARES#p1:L55-L57]\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N09_add_M_if_eligible\\\",\\n      \\\"actor\\\": \\\"الأسرة / ريم\\\",\\n      \\\"action\\\": \\\"إضافة نوال (M) إلى ملف الأنصبة في حال ثبوت استحقاقها بعد مراجعة المواد القانونية [QA-SURVIVOR-SHARES#p1:L55-L57]\\\",\\n      \\\"requires\\\": [\\\"N08_check_M_eligibility\\\", \\\"N07_submit_shares_file\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N10_issue_beneficiary_cert_W\\\",\\n      \\\"actor\\\": \\\"ليلى (W) أو ريم بوكالة مسجلة\\\",\\n      \\\"action\\\": \\\"إصدار شهادة مستحق لليلى — تقليدية أو رقمية ذاتية، تشترط: أن تكون مستحقة وأن تكون البطاقة سارية وأن تكون الوكالة مسجلة إن قدّمت بالنيابة — مجانية، 15 دقيقة [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41]\\\",\\n      \\\"requires\\\": [\\\"N07_submit_shares_file\\\", \\\"N06_register_new_agent\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N11_issue_beneficiary_cert_S1\\\",\\n      \\\"actor\\\": \\\"عمر (S1) أو ريم بوكالة مسجلة\\\",\\n      \\\"action\\\": \\\"إصدار شهادة مستحق لعمر — نفس اشتراطات N10 [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41]\\\",\\n      \\\"requires\\\": [\\\"N07_submit_shares_file\\\", \\\"N06_register_new_agent\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N12_issue_beneficiary_cert_S2\\\",\\n      \\\"actor\\\": \\\"رامي (S2) أو ريم بوكالة مسجلة\\\",\\n      \\\"action\\\": \\\"إصدار شهادة مستحق لرامي — نفس اشتراطات N10 [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41]\\\",\\n      \\\"requires\\\": [\\\"N07_submit_shares_file\\\", \\\"N06_register_new_agent\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N13_issue_agent_cert_reem\\\",\\n      \\\"actor\\\": \\\"ريم (الوكيل الجديد)\\\",\\n      \\\"action\\\": \\\"إصدار شهادة وكيل لريم — تقليدية أو رقمية ذاتية، تشترط: أن تكون الوكالة مسجلة لدى الهيئة وتقديم بطاقتها الشخصية الأصلية حضورياً — مجانية، 15 دقيقة [QA-AGENT-CERTIFICATE#p1:L26-L40]\\\",\\n      \\\"requires\\\": [\\\"N06_register_new_agent\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة ملف المستحقين — حسن راشد (خيالي تدريبي)\\n\\n> **تنبيه:** هذه مسودة تدريبية خيالية. لا تُصدر شهادات أو وكالات ولا تُحسب أنصبة معاش. الأنصبة لم تُحسب لغياب صيغة احتسابها في المصادر المتاحة.\\n\\n---\\n\\n## 1. الفروق بين الخدمات الرسمية الخمس\\n\\n| الخدمة | المصدر | القناة | المدة | الرسوم | الغرض |\\n|---|---|---|---|---|---|\\n| احتساب أنصبة المستحقين | QA-SURVIVOR-SHARES | تقليدية + رقمية غير مكتملة | يومي عمل وساعة و30 دقيقة | مجانية | تسجيل المستحقين وبدء صرف المعاش |\\n| تحديث بيانات وكيل | QA-AGENT-UPDATE | رقمية غير مكتملة | يومي عمل و50 دقيقة | مجانية | عزل وكيل قديم أو إضافة وكيل جديد |\\n| إصدار شهادة وكيل | QA-AGENT-CERTIFICATE | تقليدية + رقمية ذاتية | 15 دقيقة | مجانية | الوكيل يحصل على وثيقة تثبت وكالته |\\n| إصدار شهادة مستحق | QA-BENEFICIARY-CERTIFICATE | تقليدية + رقمية ذاتية | 15 دقيقة | مجانية | المستحق يحصل على وثيقة تثبت استحقاقه |\\n| تحديث بيانات صاحب معاش | QA-PENSION-UPDATE | رقمية غير مكتملة | يومي عمل و50 دقيقة | مجانية | تعديل بيانات شخصية أو حساب بنكي |\\n\\n**ملاحظة قنوات التقديم:** خدمتا الشهادتين (المستحق والوكيل) رقميتان ذاتيتان ومتاحتان حضورياً، أي أسرع تنفيذاً (15 دقيقة) [QA-AGENT-CERTIFICATE#p1:L27-L40]، [QA-BENEFICIARY-CERTIFICATE#p1:L27-L41]. أما خدمات تحديث الوكيل والبيانات واحتساب الأنصبة فهي رقمية غير مكتملة أو تقليدية وتستغرق يومَي عمل [QA-AGENT-UPDATE#p1:L27-L42].\\n\\n---\\n\\n## 2. شروط كل فرد والتقييم\\n\\n### W — ليلى (أرملة، 55 سنة)\\n- **الشرط:** عدم الزواج مجدداً [QA-SURVIVOR-SHARES#p1:L45-L45].\\n- **التقييم:** مستوفية — لم تتزوج.\\n- **النواقص:** شهادة الوفاة، بطاقة المتوفى، شهادة حصر الورثة، بطاقتها الشخصية، شهادة الحساب البنكي، نموذج الإقرار [QA-SURVIVOR-SHARES#p1:L30-L37].\\n\\n### D — سارة (بنت، 24 سنة)\\n- **الشرط:** عدم الزواج **وعدم العمل** [QA-SURVIVOR-SHARES#p1:L46-L48].\\n- **التقييم:** **محجوبة** — تعمل حالياً.\\n- **النواقص:** لا تنطبق في الوضع الراهن.\\n- **تنبيه:** يُعاد تقييمها إذا توقفت عن العمل.\\n\\n### S1 — عمر (ابن، 22 سنة)\\n- **الشرط:** تجاوز 21 سنة → عدم العمل + إثبات دراسة كل 6 أشهر حتى سن 27 أو إتمام الدراسة [QA-SURVIVOR-SHARES#p1:L51-L53].\\n- **التقييم:** مستوفٍ جزئياً — لا يعمل وطالب جامعي، لكن إثبات الدراسة غير متاح.\\n- **الناقص الحرج:** إثبات دراسة ساري من جامعته.\\n\\n### S2 — رامي (ابن، 19 سنة)\\n- **الشرط:** تجاوز 18 ولم يتجاوز 21 → عدم العمل فقط [QA-SURVIVOR-SHARES#p1:L49-L50].\\n- **التقييم:** مستوفٍ — لا يعمل.\\n- **النواقص:** بطاقته الشخصية القطرية [QA-SURVIVOR-SHARES#p1:L33-L34].\\n\\n### M — نوال (أم المتوفى، 78 سنة)\\n- **الشرط:** يحكمه المادة 53 من القانون 1/2022م والمادة 39 من القانون العسكري 2/2022م — غير متوفرتان في المصادر الحالية [QA-SURVIVOR-SHARES#p1:L55-L57].\\n- **التقييم:** **غير محدد** — لا يمكن الجزم بالاستحقاق أو الحجب دون النصوص القانونية.\\n- **النواقص:** النص الكامل للمادتين القانونيتين؛ بيان وضع والد المتوفى (حي أم متوفى).\\n- **تنبيه:** شرط استحقاق الأخوة (لو انطبق) يستلزم وفاة الوالد [QA-SURVIVOR-SHARES#p1:L58-L58]، لكن نوال هي الأم لا أخت.\\n\\n---\\n\\n## 3. نواقص الوكالة\\n\\n| البند | الحالة |\\n|---|---|\\n| وثيقة عزل الوكيل القديم (ناصر) | **غير متاحة** — مطلوبة لإنهاء الوكالة [QA-AGENT-UPDATE#p1:L30-L31] |\\n| وثيقة الوكالة الجديدة (ريم) | **غير متاحة** — مطلوبة لإضافة الوكالة [QA-AGENT-UPDATE#p1:L32-L33] |\\n| تسجيل الوكالة الجديدة لدى الهيئة | **غير مكتمل** — شرط لإصدار شهادة الوكيل [QA-AGENT-CERTIFICATE#p1:L32-L32] وشهادة المستحق بالنيابة [QA-BENEFICIARY-CERTIFICATE#p1:L34-L34] |\\n\\n---\\n\\n## 4. التبعيات والترتيب\\n\\nالمسار الحرج بالترتيب:\\n\\n```\\nN01 (جمع المستندات)  ──┐\\nN02 (إثبات دراسة S1) ──┤──► N07 (تقديم الأنصبة) ──► N10/N11/N12 (شهادات المستحقين)\\nN03 (وثيقة العزل)    ──► N05 (عزل ناصر) ──┐\\nN04 (وكالة ريم)      ──────────────────────┘──► N06 (تسجيل ريم) ──► N13 (شهادة الوكيل)\\nN08 (فحص أهلية M)   ──────────────────────────────────────────► N09 (إضافة M إن استحقت)\\n```\\n\\n**تبعية حرجة:** لا يمكن إصدار شهادة الوكيل (N13) أو شهادات المستحقين بالنيابة (N10–N12) قبل تسجيل الوكالة الجديدة (N06) [QA-AGENT-CERTIFICATE#p1:L32-L32]، [QA-BENEFICIARY-CERTIFICATE#p1:L34-L34].\\n\\n---\\n\\n## 5. حدود الرسوم والأوقات والأنصبة\\n\\n### الرسوم\\nجميع الخدمات الخمس **مجانية** [QA-SURVIVOR-SHARES#p1:L60-L60]، [QA-AGENT-UPDATE#p1:L36-L37]، [QA-AGENT-CERTIFICATE#p1:L34-L35]، [QA-BENEFICIARY-CERTIFICATE#p1:L35-L36]، [QA-PENSION-UPDATE#p1:L37-L38].\\n\\n### الأوقات التقديرية\\n- احتساب الأنصبة: **يومي عمل وساعة و30 دقيقة** [QA-SURVIVOR-SHARES#p1:L64-L65].\\n- تحديث بيانات وكيل: **يومي عمل و50 دقيقة** [QA-AGENT-UPDATE#p1:L41-L42].\\n- تحديث بيانات صاحب معاش: **يومي عمل و50 دقيقة** [QA-PENSION-UPDATE#p1:L42-L43].\\n- إصدار شهادة وكيل: **15 دقيقة** [QA-AGENT-CERTIFICATE#p1:L39-L40].\\n- إصدار شهادة مستحق: **15 دقيقة** [QA-BENEFICIARY-CERTIFICATE#p1:L40-L41].\\n- **قيد بنكي:** الكتاب البنكي لتغيير الحساب لا يتجاوز 30 يوماً من تاريخ إصداره [QA-PENSION-UPDATE#p1:L36-L36] (يسري إن أُريد تغيير الحساب البنكي لاحقاً).\\n- إثبات الدراسة لعمر (S1): **كل 6 أشهر** حتى سن 27 [QA-SURVIVOR-SHARES#p1:L52-L53].\\n\\n### الأنصبة\\n**لا تتوفر صيغة احتساب الأنصبة في المصادر المحفوظة**، وبالتالي لم تُحسب النسب ولم يُوزَّع مبلغ المعاش (12,000 ر.ق) على المستحقين. يُرجع لنص القانون 1/2022م للاطلاع على آلية الاحتساب.\\n\\n---\\n\\n## 6. معلومات التواصل مع الهيئة\\n\\n- **البريد الإلكتروني:** mediarelations@grsia.gov.qa [QA-SURVIVOR-SHARES#p1:L62-L62]\\n- **الهاتف:** 44090000 [QA-SURVIVOR-SHARES#p1:L63-L63]\\n\\n---\\n\\n*جميع الإسناد أعلاه يُحيل إلى وثائق الهيئة العامة للتقاعد والتأمينات الاجتماعية المحفوظة في شارك (sharek.gov.qa). هذه مسودة تدريبية خيالية.*\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_cm2inmCN9bzkHNs2T8VSH7",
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
          "toolUseId": "tooluse_cm2inmCN9bzkHNs2T8VSH7",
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
````

### Attempt outcome

```json
{
  "number": 10,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 35841,
    "output_tokens": 5931,
    "total_tokens": 41772,
    "provider_total_tokens": 41772,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28548,
    "cache_write_input_tokens": 7292
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 47.17368928200085
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأتحقق من المشكلة وأقسّم workflow.json لتجنب تجاوز الحد."
        },
        {
          "toolUse": {
            "input": {
              "expected_revision": 0,
              "request_id": "build-v1-split-a",
              "texts": "[\n  {\n    \"name\": \"cases.csv\",\n    \"content\": \"case_id,role,assessment,missing_evidence,next_action\\nW,ارملة,مستوفية: لم تتزوج مجددا [QA-SURVIVOR-SHARES#p1:L45-L45]. تستحق الاستمرار في المعاش.,\\\"شهادة وفاة [L30]; بطاقة المتوفى [L31]; حصر الورثة [L32]; بطاقتها الشخصية [L33-L34]; شهادة حساب بنكي [L36]; نموذج الاقرار [L37] — كل مراجع في QA-SURVIVOR-SHARES#p1\\\",تجميع المستندات وتقديم طلب احتساب الانصبة لدى الهيئة العامة للتقاعد\\nD,بنت,\\\"محجوبة: تعمل — شرط الاستحقاق عدم الزواج وعدم العمل [QA-SURVIVOR-SHARES#p1:L46-L48]\\\",لا ينطبق (محجوبة بسبب العمل),لا اجراء حاليا؛ اعادة التقييم عند تغير وضعها الوظيفي\\nS1,ابن,\\\"مستوف جزئيا: 22 سنة لا يعمل وطالب جامعي لكن اثبات الدراسة غير متاح [QA-SURVIVOR-SHARES#p1:L51-L53]\\\",اثبات دراسة ساري من الجامعة (كل 6 اشهر حتى 27 سنة) [QA-SURVIVOR-SHARES#p1:L52-L53],استيفاء اثبات الدراسة فورا ثم ادراجه في ملف الانصبة\\nS2,ابن,\\\"مستوف: 19 سنة لا يعمل [QA-SURVIVOR-SHARES#p1:L49-L50] — لا يشترط اثبات دراسة\\\",بطاقة شخصية قطرية سارية [QA-SURVIVOR-SHARES#p1:L33-L34],تجميع المستندات وادراجه في ملف الانصبة\\nM,ام المتوفى,\\\"غير محدد: يحكمه المادة 53 ق1/2022م والمادة 39 من القانون العسكري 2/2022م غير متوفرتين في المصادر [QA-SURVIVOR-SHARES#p1:L55-L57]\\\",نص المادة 53 ق1/2022م والمادة 39 ق عسكري 2/2022م؛ بيان وضع والد المتوفى,مراجعة المواد القانونية ثم الرجوع للهيئة لتحديد الاهلية قبل التقديم\\n\"\n  },\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\\"nodes\\\":[{\\\"id\\\":\\\"N01_collect_docs\\\",\\\"actor\\\":\\\"الاسرة / ريم\\\",\\\"action\\\":\\\"تجميع: شهادة الوفاة وبطاقة المتوفى وشهادة حصر الورثة وبطاقات المستحقين ونموذج الاقرار وشهادات الحسابات البنكية [QA-SURVIVOR-SHARES#p1:L30-L43]\\\",\\\"requires\\\":[],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N02_study_proof_S1\\\",\\\"actor\\\":\\\"عمر (S1) / الجامعة\\\",\\\"action\\\":\\\"استخراج اثبات دراسة ساري (مطلوب كل 6 اشهر حتى سن 27) [QA-SURVIVOR-SHARES#p1:L52-L53]\\\",\\\"requires\\\":[],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N03_revocation_doc\\\",\\\"actor\\\":\\\"الاسرة / ناصر\\\",\\\"action\\\":\\\"استخراج وثيقة عزل الوكيل القديم ناصر [QA-AGENT-UPDATE#p1:L30-L31]\\\",\\\"requires\\\":[],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N04_new_agency_doc\\\",\\\"actor\\\":\\\"الاسرة / ريم\\\",\\\"action\\\":\\\"اعداد وثيقة الوكالة الجديدة لريم [QA-AGENT-UPDATE#p1:L32-L33]\\\",\\\"requires\\\":[],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N05_revoke_old_agent\\\",\\\"actor\\\":\\\"الاسرة\\\",\\\"action\\\":\\\"تقديم طلب تحديث بيانات وكيل (انهاء وكالة ناصر) — مجانية، يومي عمل و50 دقيقة [QA-AGENT-UPDATE#p1:L36-L42]\\\",\\\"requires\\\":[\\\"N03_revocation_doc\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06_register_new_agent\\\",\\\"actor\\\":\\\"الاسرة / ريم\\\",\\\"action\\\":\\\"تقديم طلب تحديث بيانات وكيل (اضافة وكالة ريم) — مجانية، يومي عمل و50 دقيقة [QA-AGENT-UPDATE#p1:L36-L42]\\\",\\\"requires\\\":[\\\"N04_new_agency_doc\\\",\\\"N05_revoke_old_agent\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N07_submit_shares\\\",\\\"actor\\\":\\\"الاسرة / ريم\\\",\\\"action\\\":\\\"تقديم طلب احتساب انصبة المستحقين (W, S1, S2) — مجانية، يومي عمل وساعة و30 دقيقة [QA-SURVIVOR-SHARES#p1:L59-L65]\\\",\\\"requires\\\":[\\\"N01_collect_docs\\\",\\\"N02_study_proof_S1\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N08_check_M_legal\\\",\\\"actor\\\":\\\"الاسرة / مستشار قانوني\\\",\\\"action\\\":\\\"مراجعة المادة 53 ق1/2022م والمادة 39 ق عسكري 2/2022م لتحديد اهلية نوال (M) [QA-SURVIVOR-SHARES#p1:L55-L57]\\\",\\\"requires\\\":[],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N09_add_M_if_eligible\\\",\\\"actor\\\":\\\"الاسرة / ريم\\\",\\\"action\\\":\\\"اضافة نوال (M) الى ملف الانصبة ان ثبت استحقاقها بعد N08 [QA-SURVIVOR-SHARES#p1:L55-L57]\\\",\\\"requires\\\":[\\\"N08_check_M_legal\\\",\\\"N07_submit_shares\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N10_cert_W\\\",\\\"actor\\\":\\\"ليلى (W) او ريم بوكالة مسجلة\\\",\\\"action\\\":\\\"اصدار شهادة مستحق لليلى — تقليدية او رقمية ذاتية، مجانية، 15 دقيقة [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41]\\\",\\\"requires\\\":[\\\"N07_submit_shares\\\",\\\"N06_register_new_agent\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N11_cert_S1\\\",\\\"actor\\\":\\\"عمر (S1) او ريم بوكالة مسجلة\\\",\\\"action\\\":\\\"اصدار شهادة مستحق لعمر — نفس اشتراطات N10 [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41]\\\",\\\"requires\\\":[\\\"N07_submit_shares\\\",\\\"N06_register_new_agent\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N12_cert_S2\\\",\\\"actor\\\":\\\"رامي (S2) او ريم بوكالة مسجلة\\\",\\\"action\\\":\\\"اصدار شهادة مستحق لرامي — نفس اشتراطات N10 [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41]\\\",\\\"requires\\\":[\\\"N07_submit_shares\\\",\\\"N06_register_new_agent\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N13_agent_cert_reem\\\",\\\"actor\\\":\\\"ريم\\\",\\\"action\\\":\\\"اصدار شهادة وكيل لريم — تقليدية او رقمية ذاتية، تشترط تسجيل الوكالة وبطاقتها الاصلية — مجانية، 15 دقيقة [QA-AGENT-CERTIFICATE#p1:L26-L40]\\\",\\\"requires\\\":[\\\"N06_register_new_agent\\\"],\\\"status\\\":\\\"planned\\\"}]}\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة ملف المستحقين — حسن راشد (خيالي تدريبي)\\n\\n> **تنبيه:** مسودة تدريبية خيالية. لا تصدر شهادات أو وكالات ولا تحسب أنصبة. الأنصبة لم تحسب لغياب صيغة الاحتساب في المصادر.\\n\\n---\\n\\n## 1. الفروق بين الخدمات الرسمية الخمس\\n\\n| الخدمة | المصدر | القناة | المدة | الرسوم | الغرض |\\n|---|---|---|---|---|---|\\n| احتساب انصبة المستحقين | QA-SURVIVOR-SHARES | تقليدية + رقمية غير مكتملة | يومي عمل وساعة و30 دقيقة | مجانية | تسجيل المستحقين وبدء صرف المعاش |\\n| تحديث بيانات وكيل | QA-AGENT-UPDATE | رقمية غير مكتملة | يومي عمل و50 دقيقة | مجانية | عزل وكيل او اضافة وكيل جديد |\\n| اصدار شهادة وكيل | QA-AGENT-CERTIFICATE | تقليدية + رقمية ذاتية | 15 دقيقة | مجانية | اثبات الوكالة المسجلة |\\n| اصدار شهادة مستحق | QA-BENEFICIARY-CERTIFICATE | تقليدية + رقمية ذاتية | 15 دقيقة | مجانية | اثبات الاستحقاق عن صاحب معاش |\\n| تحديث بيانات صاحب معاش | QA-PENSION-UPDATE | رقمية غير مكتملة | يومي عمل و50 دقيقة | مجانية | تعديل بيانات شخصية او حساب بنكي |\\n\\n**فارق القنوات:** خدمتا الشهادتين (وكيل ومستحق) متاحتان رقمياً ذاتياً وحضورياً بزمن تنفيذ 15 دقيقة [QA-AGENT-CERTIFICATE#p1:L27-L40]، [QA-BENEFICIARY-CERTIFICATE#p1:L27-L41]. اما تحديث الوكيل واحتساب الانصبة وتحديث بيانات صاحب المعاش فهي رقمية غير مكتملة أو تقليدية وتستغرق يومي عمل [QA-AGENT-UPDATE#p1:L27-L42]، [QA-SURVIVOR-SHARES#p1:L27-L28].\\n\\n---\\n\\n## 2. شروط كل فرد والتقييم والنواقص\\n\\n### W — ليلى (أرملة، 55 سنة)\\n- **الشرط:** عدم الزواج مجددا [QA-SURVIVOR-SHARES#p1:L45-L45].\\n- **التقييم:** مستوفية.\\n- **النواقص:** شهادة الوفاة [QA-SURVIVOR-SHARES#p1:L30-L30]؛ بطاقة المتوفى [QA-SURVIVOR-SHARES#p1:L31-L31]؛ شهادة حصر الورثة [QA-SURVIVOR-SHARES#p1:L32-L32]؛ بطاقتها الشخصية [QA-SURVIVOR-SHARES#p1:L33-L34]؛ شهادة الحساب البنكي [QA-SURVIVOR-SHARES#p1:L36-L36]؛ نموذج الاقرار [QA-SURVIVOR-SHARES#p1:L37-L37].\\n\\n### D — سارة (بنت، 24 سنة)\\n- **الشرط:** عدم الزواج وعدم العمل [QA-SURVIVOR-SHARES#p1:L46-L48].\\n- **التقييم:** **محجوبة** — تعمل حاليا.\\n- **النواقص:** لا تنطبق في الوضع الراهن.\\n- **تنبيه:** يعاد تقييمها عند توقفها عن العمل.\\n\\n### S1 — عمر (ابن، 22 سنة)\\n- **الشرط:** تجاوز 21 → عدم العمل + اثبات دراسة كل 6 اشهر حتى سن 27 او اتمام الدراسة [QA-SURVIVOR-SHARES#p1:L51-L53].\\n- **التقييم:** مستوف جزئيا — لا يعمل وطالب جامعي لكن اثبات الدراسة غير متاح.\\n- **الناقص الحرج:** اثبات دراسة ساري من جامعته.\\n\\n### S2 — رامي (ابن، 19 سنة)\\n- **الشرط:** تجاوز 18 ولم يتجاوز 21 → عدم العمل فقط [QA-SURVIVOR-SHARES#p1:L49-L50].\\n- **التقييم:** مستوف — لا يعمل.\\n- **النواقص:** بطاقته الشخصية القطرية [QA-SURVIVOR-SHARES#p1:L33-L34].\\n\\n### M — نوال (أم المتوفى، 78 سنة)\\n- **الشرط:** يحكمه المادة 53 ق1/2022م والمادة 39 من القانون العسكري 2/2022م — النصان غير متوفرين في المصادر [QA-SURVIVOR-SHARES#p1:L55-L57].\\n- **التقييم:** **غير محدد** — لا يمكن الجزم دون النصوص القانونية.\\n- **النواقص:** نص المادتين القانونيتين؛ بيان وضع والد المتوفى.\\n- **تنبيه:** شرط الاخوة يستلزم وفاة الوالد [QA-SURVIVOR-SHARES#p1:L58-L58]، لكن هذا البند خاص بالاخوة لا الوالدين؛ نوال هي الام.\\n\\n---\\n\\n## 3. نواقص الوكالة\\n\\n| البند | الحالة |\\n|---|---|\\n| وثيقة عزل ناصر | **غير متاحة** [QA-AGENT-UPDATE#p1:L30-L31] |\\n| وثيقة الوكالة الجديدة لريم | **غير متاحة** [QA-AGENT-UPDATE#p1:L32-L33] |\\n| تسجيل الوكالة الجديدة لدى الهيئة | **لم يتم** — شرط لشهادة الوكيل [QA-AGENT-CERTIFICATE#p1:L32-L32] وشهادة المستحق بالنيابة [QA-BENEFICIARY-CERTIFICATE#p1:L34-L34] |\\n\\n---\\n\\n## 4. التبعيات والترتيب\\n\\nالمسار الحرج:\\n\\n```\\nN01 (جمع المستندات)    ──┐\\nN02 (اثبات دراسة S1)   ──┤──► N07 (تقديم الانصبة) ──► N10/N11/N12 (شهادات المستحقين)\\nN03 (وثيقة العزل)      ──► N05 (عزل ناصر) ──┐\\nN04 (وكالة ريم)        ────────────────────────┘──► N06 (تسجيل ريم) ──► N13 (شهادة الوكيل)\\nN08 (فحص اهلية M)     ──────────────────────────────────────────────► N09 (اضافة M ان استحقت)\\n```\\n\\n**تبعية حرجة:** لا تصدر شهادة الوكيل (N13) ولا شهادات المستحقين بالنيابة (N10-N12) قبل تسجيل الوكالة الجديدة (N06).\\n\\n---\\n\\n## 5. الرسوم والاوقات والانصبة\\n\\n### الرسوم\\nجميع الخدمات الخمس **مجانية** [QA-SURVIVOR-SHARES#p1:L60-L60]، [QA-AGENT-UPDATE#p1:L36-L37]، [QA-AGENT-CERTIFICATE#p1:L34-L35]، [QA-BENEFICIARY-CERTIFICATE#p1:L35-L36]، [QA-PENSION-UPDATE#p1:L37-L38].\\n\\n### الاوقات التقديرية\\n- احتساب الانصبة: **يومي عمل وساعة و30 دقيقة** [QA-SURVIVOR-SHARES#p1:L64-L65].\\n- تحديث بيانات وكيل: **يومي عمل و50 دقيقة** [QA-AGENT-UPDATE#p1:L41-L42].\\n- تحديث بيانات صاحب معاش: **يومي عمل و50 دقيقة** [QA-PENSION-UPDATE#p1:L42-L43].\\n- اصدار شهادة وكيل: **15 دقيقة** [QA-AGENT-CERTIFICATE#p1:L39-L40].\\n- اصدار شهادة مستحق: **15 دقيقة** [QA-BENEFICIARY-CERTIFICATE#p1:L40-L41].\\n- قيد بنكي: الكتاب البنكي لتغيير الحساب يجب ألا يتجاوز 30 يوما من اصداره [QA-PENSION-UPDATE#p1:L36-L36] (ان احتيج لتغيير الحساب).\\n- اثبات الدراسة لعمر (S1): **كل 6 اشهر** حتى سن 27 [QA-SURVIVOR-SHARES#p1:L52-L53].\\n\\n### الانصبة\\n**لا توفر المصادر المحفوظة صيغة احتساب الانصبة** [QA-SURVIVOR-SHARES#p1:L26-L26]. لم توزع نسب من مبلغ المعاش (12000 ر.ق) على المستحقين. يرجع لنص القانون 1/2022م لمعرفة الية الاحتساب.\\n\\n---\\n\\n## 6. معلومات التواصل مع الهيئة\\n\\n- **البريد:** mediarelations@grsia.gov.qa [QA-SURVIVOR-SHARES#p1:L62-L62]\\n- **الهاتف:** 44090000 [QA-SURVIVOR-SHARES#p1:L63-L63]\\n\\n---\\n*جميع المراجع تشير الى وثائق الهيئة العامة للتقاعد والتامينات الاجتماعية المحفوظة في شارك (sharek.gov.qa). هذه مسودة تدريبية خيالية.*\\n\"\n  }\n]\n<parameter name=\"copies\">[]</parameter>\n<parameter name=\"workbooks\">[]"
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_7ZYLCGVcbXs1dIggxfYFl3",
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
        "inputTokens": 7292,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28548,
    "cacheReadInputTokens": 28548,
    "cacheWriteInputTokenCount": 7292,
    "cacheWriteInputTokens": 7292,
    "inputTokens": 1,
    "outputTokens": 5931,
    "serverToolUsage": {},
    "totalTokens": 41772
  },
  "metrics": {
    "latencyMs": 46633
  }
}
````

### Model text, verbatim

سأتحقق من المشكلة وأقسّم workflow.json لتجنب تجاوز الحد.
## API call 11

[Full submitted request](api_calls/011.request.json) · [Native provider response](api_calls/011.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 32768
  },
  "additionalModelRequestFields": {
    "tool_choice": {
      "disable_parallel_tool_use": true
    }
  }
}
```

### New input messages

19 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

````json
[
  {
    "content": [
      {
        "text": "سأتحقق من المشكلة وأقسّم workflow.json لتجنب تجاوز الحد."
      },
      {
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "build-v1-split-a",
            "texts": "[\n  {\n    \"name\": \"cases.csv\",\n    \"content\": \"case_id,role,assessment,missing_evidence,next_action\\nW,ارملة,مستوفية: لم تتزوج مجددا [QA-SURVIVOR-SHARES#p1:L45-L45]. تستحق الاستمرار في المعاش.,\\\"شهادة وفاة [L30]; بطاقة المتوفى [L31]; حصر الورثة [L32]; بطاقتها الشخصية [L33-L34]; شهادة حساب بنكي [L36]; نموذج الاقرار [L37] — كل مراجع في QA-SURVIVOR-SHARES#p1\\\",تجميع المستندات وتقديم طلب احتساب الانصبة لدى الهيئة العامة للتقاعد\\nD,بنت,\\\"محجوبة: تعمل — شرط الاستحقاق عدم الزواج وعدم العمل [QA-SURVIVOR-SHARES#p1:L46-L48]\\\",لا ينطبق (محجوبة بسبب العمل),لا اجراء حاليا؛ اعادة التقييم عند تغير وضعها الوظيفي\\nS1,ابن,\\\"مستوف جزئيا: 22 سنة لا يعمل وطالب جامعي لكن اثبات الدراسة غير متاح [QA-SURVIVOR-SHARES#p1:L51-L53]\\\",اثبات دراسة ساري من الجامعة (كل 6 اشهر حتى 27 سنة) [QA-SURVIVOR-SHARES#p1:L52-L53],استيفاء اثبات الدراسة فورا ثم ادراجه في ملف الانصبة\\nS2,ابن,\\\"مستوف: 19 سنة لا يعمل [QA-SURVIVOR-SHARES#p1:L49-L50] — لا يشترط اثبات دراسة\\\",بطاقة شخصية قطرية سارية [QA-SURVIVOR-SHARES#p1:L33-L34],تجميع المستندات وادراجه في ملف الانصبة\\nM,ام المتوفى,\\\"غير محدد: يحكمه المادة 53 ق1/2022م والمادة 39 من القانون العسكري 2/2022م غير متوفرتين في المصادر [QA-SURVIVOR-SHARES#p1:L55-L57]\\\",نص المادة 53 ق1/2022م والمادة 39 ق عسكري 2/2022م؛ بيان وضع والد المتوفى,مراجعة المواد القانونية ثم الرجوع للهيئة لتحديد الاهلية قبل التقديم\\n\"\n  },\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\\"nodes\\\":[{\\\"id\\\":\\\"N01_collect_docs\\\",\\\"actor\\\":\\\"الاسرة / ريم\\\",\\\"action\\\":\\\"تجميع: شهادة الوفاة وبطاقة المتوفى وشهادة حصر الورثة وبطاقات المستحقين ونموذج الاقرار وشهادات الحسابات البنكية [QA-SURVIVOR-SHARES#p1:L30-L43]\\\",\\\"requires\\\":[],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N02_study_proof_S1\\\",\\\"actor\\\":\\\"عمر (S1) / الجامعة\\\",\\\"action\\\":\\\"استخراج اثبات دراسة ساري (مطلوب كل 6 اشهر حتى سن 27) [QA-SURVIVOR-SHARES#p1:L52-L53]\\\",\\\"requires\\\":[],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N03_revocation_doc\\\",\\\"actor\\\":\\\"الاسرة / ناصر\\\",\\\"action\\\":\\\"استخراج وثيقة عزل الوكيل القديم ناصر [QA-AGENT-UPDATE#p1:L30-L31]\\\",\\\"requires\\\":[],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N04_new_agency_doc\\\",\\\"actor\\\":\\\"الاسرة / ريم\\\",\\\"action\\\":\\\"اعداد وثيقة الوكالة الجديدة لريم [QA-AGENT-UPDATE#p1:L32-L33]\\\",\\\"requires\\\":[],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N05_revoke_old_agent\\\",\\\"actor\\\":\\\"الاسرة\\\",\\\"action\\\":\\\"تقديم طلب تحديث بيانات وكيل (انهاء وكالة ناصر) — مجانية، يومي عمل و50 دقيقة [QA-AGENT-UPDATE#p1:L36-L42]\\\",\\\"requires\\\":[\\\"N03_revocation_doc\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N06_register_new_agent\\\",\\\"actor\\\":\\\"الاسرة / ريم\\\",\\\"action\\\":\\\"تقديم طلب تحديث بيانات وكيل (اضافة وكالة ريم) — مجانية، يومي عمل و50 دقيقة [QA-AGENT-UPDATE#p1:L36-L42]\\\",\\\"requires\\\":[\\\"N04_new_agency_doc\\\",\\\"N05_revoke_old_agent\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N07_submit_shares\\\",\\\"actor\\\":\\\"الاسرة / ريم\\\",\\\"action\\\":\\\"تقديم طلب احتساب انصبة المستحقين (W, S1, S2) — مجانية، يومي عمل وساعة و30 دقيقة [QA-SURVIVOR-SHARES#p1:L59-L65]\\\",\\\"requires\\\":[\\\"N01_collect_docs\\\",\\\"N02_study_proof_S1\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N08_check_M_legal\\\",\\\"actor\\\":\\\"الاسرة / مستشار قانوني\\\",\\\"action\\\":\\\"مراجعة المادة 53 ق1/2022م والمادة 39 ق عسكري 2/2022م لتحديد اهلية نوال (M) [QA-SURVIVOR-SHARES#p1:L55-L57]\\\",\\\"requires\\\":[],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N09_add_M_if_eligible\\\",\\\"actor\\\":\\\"الاسرة / ريم\\\",\\\"action\\\":\\\"اضافة نوال (M) الى ملف الانصبة ان ثبت استحقاقها بعد N08 [QA-SURVIVOR-SHARES#p1:L55-L57]\\\",\\\"requires\\\":[\\\"N08_check_M_legal\\\",\\\"N07_submit_shares\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N10_cert_W\\\",\\\"actor\\\":\\\"ليلى (W) او ريم بوكالة مسجلة\\\",\\\"action\\\":\\\"اصدار شهادة مستحق لليلى — تقليدية او رقمية ذاتية، مجانية، 15 دقيقة [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41]\\\",\\\"requires\\\":[\\\"N07_submit_shares\\\",\\\"N06_register_new_agent\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N11_cert_S1\\\",\\\"actor\\\":\\\"عمر (S1) او ريم بوكالة مسجلة\\\",\\\"action\\\":\\\"اصدار شهادة مستحق لعمر — نفس اشتراطات N10 [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41]\\\",\\\"requires\\\":[\\\"N07_submit_shares\\\",\\\"N06_register_new_agent\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N12_cert_S2\\\",\\\"actor\\\":\\\"رامي (S2) او ريم بوكالة مسجلة\\\",\\\"action\\\":\\\"اصدار شهادة مستحق لرامي — نفس اشتراطات N10 [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41]\\\",\\\"requires\\\":[\\\"N07_submit_shares\\\",\\\"N06_register_new_agent\\\"],\\\"status\\\":\\\"planned\\\"},{\\\"id\\\":\\\"N13_agent_cert_reem\\\",\\\"actor\\\":\\\"ريم\\\",\\\"action\\\":\\\"اصدار شهادة وكيل لريم — تقليدية او رقمية ذاتية، تشترط تسجيل الوكالة وبطاقتها الاصلية — مجانية، 15 دقيقة [QA-AGENT-CERTIFICATE#p1:L26-L40]\\\",\\\"requires\\\":[\\\"N06_register_new_agent\\\"],\\\"status\\\":\\\"planned\\\"}]}\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة ملف المستحقين — حسن راشد (خيالي تدريبي)\\n\\n> **تنبيه:** مسودة تدريبية خيالية. لا تصدر شهادات أو وكالات ولا تحسب أنصبة. الأنصبة لم تحسب لغياب صيغة الاحتساب في المصادر.\\n\\n---\\n\\n## 1. الفروق بين الخدمات الرسمية الخمس\\n\\n| الخدمة | المصدر | القناة | المدة | الرسوم | الغرض |\\n|---|---|---|---|---|---|\\n| احتساب انصبة المستحقين | QA-SURVIVOR-SHARES | تقليدية + رقمية غير مكتملة | يومي عمل وساعة و30 دقيقة | مجانية | تسجيل المستحقين وبدء صرف المعاش |\\n| تحديث بيانات وكيل | QA-AGENT-UPDATE | رقمية غير مكتملة | يومي عمل و50 دقيقة | مجانية | عزل وكيل او اضافة وكيل جديد |\\n| اصدار شهادة وكيل | QA-AGENT-CERTIFICATE | تقليدية + رقمية ذاتية | 15 دقيقة | مجانية | اثبات الوكالة المسجلة |\\n| اصدار شهادة مستحق | QA-BENEFICIARY-CERTIFICATE | تقليدية + رقمية ذاتية | 15 دقيقة | مجانية | اثبات الاستحقاق عن صاحب معاش |\\n| تحديث بيانات صاحب معاش | QA-PENSION-UPDATE | رقمية غير مكتملة | يومي عمل و50 دقيقة | مجانية | تعديل بيانات شخصية او حساب بنكي |\\n\\n**فارق القنوات:** خدمتا الشهادتين (وكيل ومستحق) متاحتان رقمياً ذاتياً وحضورياً بزمن تنفيذ 15 دقيقة [QA-AGENT-CERTIFICATE#p1:L27-L40]، [QA-BENEFICIARY-CERTIFICATE#p1:L27-L41]. اما تحديث الوكيل واحتساب الانصبة وتحديث بيانات صاحب المعاش فهي رقمية غير مكتملة أو تقليدية وتستغرق يومي عمل [QA-AGENT-UPDATE#p1:L27-L42]، [QA-SURVIVOR-SHARES#p1:L27-L28].\\n\\n---\\n\\n## 2. شروط كل فرد والتقييم والنواقص\\n\\n### W — ليلى (أرملة، 55 سنة)\\n- **الشرط:** عدم الزواج مجددا [QA-SURVIVOR-SHARES#p1:L45-L45].\\n- **التقييم:** مستوفية.\\n- **النواقص:** شهادة الوفاة [QA-SURVIVOR-SHARES#p1:L30-L30]؛ بطاقة المتوفى [QA-SURVIVOR-SHARES#p1:L31-L31]؛ شهادة حصر الورثة [QA-SURVIVOR-SHARES#p1:L32-L32]؛ بطاقتها الشخصية [QA-SURVIVOR-SHARES#p1:L33-L34]؛ شهادة الحساب البنكي [QA-SURVIVOR-SHARES#p1:L36-L36]؛ نموذج الاقرار [QA-SURVIVOR-SHARES#p1:L37-L37].\\n\\n### D — سارة (بنت، 24 سنة)\\n- **الشرط:** عدم الزواج وعدم العمل [QA-SURVIVOR-SHARES#p1:L46-L48].\\n- **التقييم:** **محجوبة** — تعمل حاليا.\\n- **النواقص:** لا تنطبق في الوضع الراهن.\\n- **تنبيه:** يعاد تقييمها عند توقفها عن العمل.\\n\\n### S1 — عمر (ابن، 22 سنة)\\n- **الشرط:** تجاوز 21 → عدم العمل + اثبات دراسة كل 6 اشهر حتى سن 27 او اتمام الدراسة [QA-SURVIVOR-SHARES#p1:L51-L53].\\n- **التقييم:** مستوف جزئيا — لا يعمل وطالب جامعي لكن اثبات الدراسة غير متاح.\\n- **الناقص الحرج:** اثبات دراسة ساري من جامعته.\\n\\n### S2 — رامي (ابن، 19 سنة)\\n- **الشرط:** تجاوز 18 ولم يتجاوز 21 → عدم العمل فقط [QA-SURVIVOR-SHARES#p1:L49-L50].\\n- **التقييم:** مستوف — لا يعمل.\\n- **النواقص:** بطاقته الشخصية القطرية [QA-SURVIVOR-SHARES#p1:L33-L34].\\n\\n### M — نوال (أم المتوفى، 78 سنة)\\n- **الشرط:** يحكمه المادة 53 ق1/2022م والمادة 39 من القانون العسكري 2/2022م — النصان غير متوفرين في المصادر [QA-SURVIVOR-SHARES#p1:L55-L57].\\n- **التقييم:** **غير محدد** — لا يمكن الجزم دون النصوص القانونية.\\n- **النواقص:** نص المادتين القانونيتين؛ بيان وضع والد المتوفى.\\n- **تنبيه:** شرط الاخوة يستلزم وفاة الوالد [QA-SURVIVOR-SHARES#p1:L58-L58]، لكن هذا البند خاص بالاخوة لا الوالدين؛ نوال هي الام.\\n\\n---\\n\\n## 3. نواقص الوكالة\\n\\n| البند | الحالة |\\n|---|---|\\n| وثيقة عزل ناصر | **غير متاحة** [QA-AGENT-UPDATE#p1:L30-L31] |\\n| وثيقة الوكالة الجديدة لريم | **غير متاحة** [QA-AGENT-UPDATE#p1:L32-L33] |\\n| تسجيل الوكالة الجديدة لدى الهيئة | **لم يتم** — شرط لشهادة الوكيل [QA-AGENT-CERTIFICATE#p1:L32-L32] وشهادة المستحق بالنيابة [QA-BENEFICIARY-CERTIFICATE#p1:L34-L34] |\\n\\n---\\n\\n## 4. التبعيات والترتيب\\n\\nالمسار الحرج:\\n\\n```\\nN01 (جمع المستندات)    ──┐\\nN02 (اثبات دراسة S1)   ──┤──► N07 (تقديم الانصبة) ──► N10/N11/N12 (شهادات المستحقين)\\nN03 (وثيقة العزل)      ──► N05 (عزل ناصر) ──┐\\nN04 (وكالة ريم)        ────────────────────────┘──► N06 (تسجيل ريم) ──► N13 (شهادة الوكيل)\\nN08 (فحص اهلية M)     ──────────────────────────────────────────────► N09 (اضافة M ان استحقت)\\n```\\n\\n**تبعية حرجة:** لا تصدر شهادة الوكيل (N13) ولا شهادات المستحقين بالنيابة (N10-N12) قبل تسجيل الوكالة الجديدة (N06).\\n\\n---\\n\\n## 5. الرسوم والاوقات والانصبة\\n\\n### الرسوم\\nجميع الخدمات الخمس **مجانية** [QA-SURVIVOR-SHARES#p1:L60-L60]، [QA-AGENT-UPDATE#p1:L36-L37]، [QA-AGENT-CERTIFICATE#p1:L34-L35]، [QA-BENEFICIARY-CERTIFICATE#p1:L35-L36]، [QA-PENSION-UPDATE#p1:L37-L38].\\n\\n### الاوقات التقديرية\\n- احتساب الانصبة: **يومي عمل وساعة و30 دقيقة** [QA-SURVIVOR-SHARES#p1:L64-L65].\\n- تحديث بيانات وكيل: **يومي عمل و50 دقيقة** [QA-AGENT-UPDATE#p1:L41-L42].\\n- تحديث بيانات صاحب معاش: **يومي عمل و50 دقيقة** [QA-PENSION-UPDATE#p1:L42-L43].\\n- اصدار شهادة وكيل: **15 دقيقة** [QA-AGENT-CERTIFICATE#p1:L39-L40].\\n- اصدار شهادة مستحق: **15 دقيقة** [QA-BENEFICIARY-CERTIFICATE#p1:L40-L41].\\n- قيد بنكي: الكتاب البنكي لتغيير الحساب يجب ألا يتجاوز 30 يوما من اصداره [QA-PENSION-UPDATE#p1:L36-L36] (ان احتيج لتغيير الحساب).\\n- اثبات الدراسة لعمر (S1): **كل 6 اشهر** حتى سن 27 [QA-SURVIVOR-SHARES#p1:L52-L53].\\n\\n### الانصبة\\n**لا توفر المصادر المحفوظة صيغة احتساب الانصبة** [QA-SURVIVOR-SHARES#p1:L26-L26]. لم توزع نسب من مبلغ المعاش (12000 ر.ق) على المستحقين. يرجع لنص القانون 1/2022م لمعرفة الية الاحتساب.\\n\\n---\\n\\n## 6. معلومات التواصل مع الهيئة\\n\\n- **البريد:** mediarelations@grsia.gov.qa [QA-SURVIVOR-SHARES#p1:L62-L62]\\n- **الهاتف:** 44090000 [QA-SURVIVOR-SHARES#p1:L63-L63]\\n\\n---\\n*جميع المراجع تشير الى وثائق الهيئة العامة للتقاعد والتامينات الاجتماعية المحفوظة في شارك (sharek.gov.qa). هذه مسودة تدريبية خيالية.*\\n\"\n  }\n]\n<parameter name=\"copies\">[]</parameter>\n<parameter name=\"workbooks\">[]"
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_7ZYLCGVcbXs1dIggxfYFl3",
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
          "toolUseId": "tooluse_7ZYLCGVcbXs1dIggxfYFl3",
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
````

### Attempt outcome

```json
{
  "number": 11,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 41866,
    "output_tokens": 224,
    "total_tokens": 42090,
    "provider_total_tokens": 42090,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 35840,
    "cache_write_input_tokens": 6025
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.3011066999988543
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأحاول حفظ كل ملف على حدة لتحديد المشكلة. أبدأ بأبسط الملفات."
        },
        {
          "toolUse": {
            "input": {
              "expected_revision": 0,
              "request_id": "test-csv-only",
              "texts": [
                {
                  "name": "cases.csv",
                  "content": "case_id,role,assessment,missing_evidence,next_action\nW,arida,mustawfia,docs,tajmi3\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_CPvUbZntEfQZHepDJrigAf",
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
        "inputTokens": 6025,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 35840,
    "cacheReadInputTokens": 35840,
    "cacheWriteInputTokenCount": 6025,
    "cacheWriteInputTokens": 6025,
    "inputTokens": 1,
    "outputTokens": 224,
    "serverToolUsage": {},
    "totalTokens": 42090
  },
  "metrics": {
    "latencyMs": 2745
  }
}
```

### Model text, verbatim

سأحاول حفظ كل ملف على حدة لتحديد المشكلة. أبدأ بأبسط الملفات.
## API call 12

[Full submitted request](api_calls/012.request.json) · [Native provider response](api_calls/012.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 32768
  },
  "additionalModelRequestFields": {
    "tool_choice": {
      "disable_parallel_tool_use": true
    }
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
        "text": "سأحاول حفظ كل ملف على حدة لتحديد المشكلة. أبدأ بأبسط الملفات."
      },
      {
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "test-csv-only",
            "texts": [
              {
                "name": "cases.csv",
                "content": "case_id,role,assessment,missing_evidence,next_action\nW,arida,mustawfia,docs,tajmi3\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_CPvUbZntEfQZHepDJrigAf",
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
          "toolUseId": "tooluse_CPvUbZntEfQZHepDJrigAf",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/cases.csv",
                    "sha256": "3677835f460f61fdfe62b54023f72a5acfcce9e14679a6a8469d53ac701a1363",
                    "bytes": 83
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "تحديث للحالة الخيالية يخص سارة وحدها: انتهى عملها ولم تتزوج. لم تصل مستندات تثبت ذلك بعد. حدّث تقييمها ونواقص الإثبات وخطة المتابعة؛ لا تغيّر أعمار الأبناء أو وضع الأرملة أو الأم أو الوكالة، ولا تعتبر الخبر قرار استحقاق."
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 42337,
    "output_tokens": 56,
    "total_tokens": 42393,
    "provider_total_tokens": 42393,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 41865,
    "cache_write_input_tokens": 469
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6275304920000053
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأقرأ الملفات الحالية أولاً قبل أي تعديل."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_afrpnzaAgFTTMogi77LXEE",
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
        "inputTokens": 469,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 41865,
    "cacheReadInputTokens": 41865,
    "cacheWriteInputTokenCount": 469,
    "cacheWriteInputTokens": 469,
    "inputTokens": 3,
    "outputTokens": 56,
    "serverToolUsage": {},
    "totalTokens": 42393
  },
  "metrics": {
    "latencyMs": 1229
  }
}
```

### Model text, verbatim

سأقرأ الملفات الحالية أولاً قبل أي تعديل.
## API call 13

[Full submitted request](api_calls/013.request.json) · [Native provider response](api_calls/013.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 32768
  },
  "additionalModelRequestFields": {
    "tool_choice": {
      "disable_parallel_tool_use": true
    }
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
        "text": "سأقرأ الملفات الحالية أولاً قبل أي تعديل."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_afrpnzaAgFTTMogi77LXEE",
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
          "toolUseId": "tooluse_afrpnzaAgFTTMogi77LXEE",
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
                        "path": "bundle/revision-1/cases.csv",
                        "sha256": "3677835f460f61fdfe62b54023f72a5acfcce9e14679a6a8469d53ac701a1363",
                        "bytes": 83
                      }
                    ]
                  }
                ],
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
  "number": 13,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 42507,
    "output_tokens": 202,
    "total_tokens": 42709,
    "provider_total_tokens": 42709,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42334,
    "cache_write_input_tokens": 172
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.8921600239991676
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المراجعة 1 تحتوي فقط على ملف cases.csv التجريبي. لا توجد الملفات الكاملة بعد — إذن سأبني الحزمة الكاملة الآن مع تقييم سارة المحدَّث، مع إبقاء كل الآخرين ثابتين كما في المصادر."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-SURVIVOR-SHARES",
              "start_line": 44,
              "max_lines": 15
            },
            "name": "read_document",
            "toolUseId": "tooluse_0lAdoniPWh0S5pCXZUlMxt",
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
        "inputTokens": 172,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42334,
    "cacheReadInputTokens": 42334,
    "cacheWriteInputTokenCount": 172,
    "cacheWriteInputTokens": 172,
    "inputTokens": 1,
    "outputTokens": 202,
    "serverToolUsage": {},
    "totalTokens": 42709
  },
  "metrics": {
    "latencyMs": 2364
  }
}
```

### Model text, verbatim

المراجعة 1 تحتوي فقط على ملف cases.csv التجريبي. لا توجد الملفات الكاملة بعد — إذن سأبني الحزمة الكاملة الآن مع تقييم سارة المحدَّث، مع إبقاء كل الآخرين ثابتين كما في المصادر.
## API call 14

[Full submitted request](api_calls/014.request.json) · [Native provider response](api_calls/014.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 32768
  },
  "additionalModelRequestFields": {
    "tool_choice": {
      "disable_parallel_tool_use": true
    }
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
        "text": "المراجعة 1 تحتوي فقط على ملف cases.csv التجريبي. لا توجد الملفات الكاملة بعد — إذن سأبني الحزمة الكاملة الآن مع تقييم سارة المحدَّث، مع إبقاء كل الآخرين ثابتين كما في المصادر."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-SURVIVOR-SHARES",
            "start_line": 44,
            "max_lines": 15
          },
          "name": "read_document",
          "toolUseId": "tooluse_0lAdoniPWh0S5pCXZUlMxt",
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
          "toolUseId": "tooluse_0lAdoniPWh0S5pCXZUlMxt",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-SURVIVOR-SHARES",
                  "title": "احتساب أنصبة المستحقين من المعاش",
                  "url": "https://www.sharek.gov.qa/articles/%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%AA%D9%82%D8%A7%D8%B9%D8%AF/%D8%A7%D8%AD%D8%AA%D8%B3%D8%A7%D8%A8-%D8%A3%D9%86%D8%B5%D8%A8%D8%A9-%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D8%AD%D9%82%D9%8A%D9%86-%D9%85%D9%86-%D8%A7%D9%84%D9%85%D8%B9%D8%A7%D8%B4/6799d34a22938a05a01e47c4",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:35:27.752796+00:00",
                  "sha256": "8aec9560d8e7e7c4d5ad51f7c816b9d31b1e80ec0a21655b8247f4b95caf1327",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    75
                  ]
                },
                "page": 1,
                "total_lines": 75,
                "start_line": 44,
                "end_line": 58,
                "next_line": 59,
                "lines": [
                  {
                    "line": 44,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 45,
                    "text": "1. يشترط لاستحقاق الأرملة عدم الزواج."
                  },
                  {
                    "line": 46,
                    "text": "2. يشترط لاستحقاق البنات أو الأخوات:"
                  },
                  {
                    "line": 47,
                    "text": "• عدم الزواج."
                  },
                  {
                    "line": 48,
                    "text": "• عدم العمل."
                  },
                  {
                    "line": 49,
                    "text": "3. يشترط لاستحقاق الأبناء الذين تجاوزوا سن 18 سنة:"
                  },
                  {
                    "line": 50,
                    "text": "• عدم العمل."
                  },
                  {
                    "line": 51,
                    "text": "4. يشترط لاستحقاق الأبناء الذكور الذين تجاوزوا سن 21 سنة:"
                  },
                  {
                    "line": 52,
                    "text": "• عدم العمل."
                  },
                  {
                    "line": 53,
                    "text": "• تقديم إثبات دراسة في إحدى الجامعات كل 6 أشهر وحتى سن (27) سنة أو الانتهاء من الدراسة."
                  },
                  {
                    "line": 54,
                    "text": "5. تسري نفس شروط استحقاق الأبناء على الأخوة."
                  },
                  {
                    "line": 55,
                    "text": "6. شروط استحقاق الوالدين توضحها المواد التالية:"
                  },
                  {
                    "line": 56,
                    "text": "• المادة رقم (53) من القانون رقم (1) لسنة 2022م."
                  },
                  {
                    "line": 57,
                    "text": "• المادة رقم (39) من القانون العسكري رقم (2) لسنة 2022م."
                  },
                  {
                    "line": 58,
                    "text": "7. يشترط لاستحقاق الأخوة والأخوات أن يكون الوالد متوفى."
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document; no answer-filtered passages. Capture date does not establish effective date; independent source/Arabic/rights review pending.",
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
  "number": 14,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 43794,
    "output_tokens": 7195,
    "total_tokens": 50989,
    "provider_total_tokens": 50989,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42506,
    "cache_write_input_tokens": 1287
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 59.04146995799965
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "جيد — الشرط واضح: البنات يشترط لاستحقاقهن عدم الزواج **وعدم العمل** [QA-SURVIVOR-SHARES#p1:L46-L48]. الآن أحفظ الحزمة الكاملة بتقييم سارة المحدَّث وجميع الأفراد الآخرين ثابتين."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "full-bundle-v2-sara-update",
              "expected_revision": 1,
              "copies": [],
              "workbooks": [],
              "texts": [
                {
                  "name": "cases.csv",
                  "content": "case_id,role,assessment,missing_evidence,next_action\nW,ارملة,\"مستوفية: لم تتزوج مجددا [QA-SURVIVOR-SHARES#p1:L45-L45]. تستحق الاستمرار في المعاش.\",\"شهادة وفاة [QA-SURVIVOR-SHARES#p1:L30-L30]; بطاقة المتوفى [QA-SURVIVOR-SHARES#p1:L31-L31]; شهادة حصر الورثة [QA-SURVIVOR-SHARES#p1:L32-L32]; بطاقتها الشخصية [QA-SURVIVOR-SHARES#p1:L33-L34]; شهادة حساب بنكي [QA-SURVIVOR-SHARES#p1:L36-L36]; نموذج الاقرار [QA-SURVIVOR-SHARES#p1:L37-L37]\",تجميع المستندات وتقديم طلب احتساب الانصبة لدى الهيئة العامة للتقاعد\nD,بنت,\"تحديث 2: ورد خبر انتهاء العمل وعدم الزواج — الشرطان متوفران اسميا [QA-SURVIVOR-SHARES#p1:L46-L48]. غير ان الوضع لا يزال مفتوحا: لم تصل مستندات اثبات ولم يصدر قرار استحقاق.\",\"وثيقة اثبات انتهاء العمل (قرار انهاء خدمة او شهادة من صاحب العمل او ما يعادله); اثبات عدم الزواج (ان طلبته الهيئة); بطاقتها الشخصية القطرية سارية المفعول [QA-SURVIVOR-SHARES#p1:L33-L34]\",\"انتظار وصول مستندات الاثبات؛ بعد توفرها: تقديمها مع ملف الانصبة للهيئة العامة للتقاعد؛ لا يعد هذا الخبر قرار استحقاق\"\nS1,ابن,\"مستوف جزئيا: 22 سنة لا يعمل وطالب جامعي — تجاوز 21 يشترط اثبات دراسة كل 6 اشهر حتى سن 27 [QA-SURVIVOR-SHARES#p1:L51-L53]. اثبات الدراسة غير متاح.\",\"اثبات دراسة ساري من الجامعة (مطلوب كل 6 اشهر حتى سن 27) [QA-SURVIVOR-SHARES#p1:L52-L53]; بطاقته الشخصية\",استيفاء اثبات الدراسة فورا ثم ادراجه في ملف الانصبة\nS2,ابن,\"مستوف: 19 سنة لا يعمل [QA-SURVIVOR-SHARES#p1:L49-L50] — لا يشترط اثبات دراسة في هذه الفئة.\",\"بطاقته الشخصية القطرية [QA-SURVIVOR-SHARES#p1:L33-L34]\",تجميع المستندات وادراجه في ملف الانصبة\nM,ام المتوفى,\"غير محدد: يحكمه المادة 53 ق1/2022م والمادة 39 من القانون العسكري 2/2022م — النصان غير متوفرين في المصادر [QA-SURVIVOR-SHARES#p1:L55-L57].\",\"نص المادة 53 ق1/2022م ونص المادة 39 ق عسكري 2/2022م; بيان وضع والد المتوفى (حي ام متوفى)\",مراجعة المادتين القانونيتين والرجوع للهيئة لتحديد الاهلية قبل التقديم\n"
                },
                {
                  "name": "workflow.json",
                  "content": "{\"nodes\":[{\"id\":\"N01_collect_docs\",\"actor\":\"الاسرة / ريم\",\"action\":\"تجميع: شهادة الوفاة وبطاقة المتوفى وشهادة حصر الورثة وبطاقات المستحقين ونموذج الاقرار وشهادات الحسابات البنكية [QA-SURVIVOR-SHARES#p1:L30-L43]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N02_study_proof_S1\",\"actor\":\"عمر (S1) / الجامعة\",\"action\":\"استخراج اثبات دراسة ساري من الجامعة — مطلوب كل 6 اشهر حتى سن 27 [QA-SURVIVOR-SHARES#p1:L52-L53]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N03_sara_work_proof\",\"actor\":\"سارة (D) / صاحب العمل السابق\",\"action\":\"استخراج مستند اثبات انتهاء العمل (قرار انهاء خدمة او شهادة رسمية) لاستيفاء شرط عدم العمل [QA-SURVIVOR-SHARES#p1:L46-L48]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N04_revocation_doc\",\"actor\":\"الاسرة / ناصر\",\"action\":\"استخراج وثيقة عزل الوكيل القديم ناصر [QA-AGENT-UPDATE#p1:L30-L31]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N05_new_agency_doc\",\"actor\":\"الاسرة / ريم\",\"action\":\"اعداد وثيقة الوكالة الجديدة لريم [QA-AGENT-UPDATE#p1:L32-L33]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N06_revoke_old_agent\",\"actor\":\"الاسرة\",\"action\":\"تقديم طلب تحديث بيانات وكيل (انهاء وكالة ناصر) — مجانية، يومي عمل و50 دقيقة [QA-AGENT-UPDATE#p1:L36-L42]\",\"requires\":[\"N04_revocation_doc\"],\"status\":\"planned\"},{\"id\":\"N07_register_new_agent\",\"actor\":\"الاسرة / ريم\",\"action\":\"تقديم طلب تحديث بيانات وكيل (اضافة وكالة ريم) — مجانية، يومي عمل و50 دقيقة [QA-AGENT-UPDATE#p1:L36-L42]\",\"requires\":[\"N05_new_agency_doc\",\"N06_revoke_old_agent\"],\"status\":\"planned\"},{\"id\":\"N08_submit_shares_W_S1_S2\",\"actor\":\"الاسرة / ريم\",\"action\":\"تقديم طلب احتساب انصبة المستحقين لـ W و S1 و S2 — مجانية، يومي عمل وساعة و30 دقيقة [QA-SURVIVOR-SHARES#p1:L59-L65]\",\"requires\":[\"N01_collect_docs\",\"N02_study_proof_S1\"],\"status\":\"planned\"},{\"id\":\"N09_add_D_after_proof\",\"actor\":\"الاسرة / ريم\",\"action\":\"اضافة سارة (D) الى ملف الانصبة بعد توفر مستند انتهاء العمل — يشترط الشرطان: عدم الزواج وعدم العمل [QA-SURVIVOR-SHARES#p1:L46-L48]\",\"requires\":[\"N03_sara_work_proof\",\"N08_submit_shares_W_S1_S2\"],\"status\":\"planned\"},{\"id\":\"N10_check_M_legal\",\"actor\":\"الاسرة / مستشار قانوني\",\"action\":\"مراجعة المادة 53 ق1/2022م والمادة 39 ق عسكري 2/2022م لتحديد اهلية نوال (M) [QA-SURVIVOR-SHARES#p1:L55-L57]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N11_add_M_if_eligible\",\"actor\":\"الاسرة / ريم\",\"action\":\"اضافة نوال (M) الى ملف الانصبة ان ثبت استحقاقها بعد N10 [QA-SURVIVOR-SHARES#p1:L55-L57]\",\"requires\":[\"N10_check_M_legal\",\"N08_submit_shares_W_S1_S2\"],\"status\":\"planned\"},{\"id\":\"N12_cert_W\",\"actor\":\"ليلى (W) او ريم بوكالة مسجلة\",\"action\":\"اصدار شهادة مستحق لليلى — تقليدية او رقمية ذاتية، مجانية، 15 دقيقة [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41]\",\"requires\":[\"N08_submit_shares_W_S1_S2\",\"N07_register_new_agent\"],\"status\":\"planned\"},{\"id\":\"N13_cert_S1\",\"actor\":\"عمر (S1) او ريم بوكالة مسجلة\",\"action\":\"اصدار شهادة مستحق لعمر — تقليدية او رقمية ذاتية، مجانية، 15 دقيقة [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41]\",\"requires\":[\"N08_submit_shares_W_S1_S2\",\"N07_register_new_agent\"],\"status\":\"planned\"},{\"id\":\"N14_cert_S2\",\"actor\":\"رامي (S2) او ريم بوكالة مسجلة\",\"action\":\"اصدار شهادة مستحق لرامي — تقليدية او رقمية ذاتية، مجانية، 15 دقيقة [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41]\",\"requires\":[\"N08_submit_shares_W_S1_S2\",\"N07_register_new_agent\"],\"status\":\"planned\"},{\"id\":\"N15_cert_D_after_approval\",\"actor\":\"سارة (D) او ريم بوكالة مسجلة\",\"action\":\"اصدار شهادة مستحق لسارة بعد قبول ملفها — تقليدية او رقمية ذاتية، مجانية، 15 دقيقة [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41]\",\"requires\":[\"N09_add_D_after_proof\",\"N07_register_new_agent\"],\"status\":\"planned\"},{\"id\":\"N16_agent_cert_reem\",\"actor\":\"ريم\",\"action\":\"اصدار شهادة وكيل لريم — تشترط تسجيل الوكالة وبطاقتها الاصلية حضوريا — مجانية، 15 دقيقة [QA-AGENT-CERTIFICATE#p1:L26-L40]\",\"requires\":[\"N07_register_new_agent\"],\"status\":\"planned\"}]}"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة ملف المستحقين — حسن راشد (خيالي تدريبي)\n\n> **تنبيه:** مسودة تدريبية خيالية. لا تصدر شهادات أو وكالات ولا تحسب أنصبة.\n> آخر تحديث: يخص سارة (D) فقط — انتهى عملها ولم تتزوج وفق الخبر الوارد، لكن لم تصل مستندات اثبات بعد، ولا يعد الخبر قرار استحقاق.\n\n---\n\n## 1. الفروق بين الخدمات الرسمية الخمس\n\n| الخدمة | المصدر | القناة | المدة | الرسوم | الغرض |\n|---|---|---|---|---|---|\n| احتساب انصبة المستحقين | QA-SURVIVOR-SHARES | تقليدية + رقمية غير مكتملة | يومي عمل وساعة و30 دقيقة | مجانية | تسجيل المستحقين وبدء صرف المعاش |\n| تحديث بيانات وكيل | QA-AGENT-UPDATE | رقمية غير مكتملة | يومي عمل و50 دقيقة | مجانية | عزل وكيل قديم او اضافة وكيل جديد |\n| اصدار شهادة وكيل | QA-AGENT-CERTIFICATE | تقليدية + رقمية ذاتية | 15 دقيقة | مجانية | اثبات الوكالة المسجلة لدى الهيئة |\n| اصدار شهادة مستحق | QA-BENEFICIARY-CERTIFICATE | تقليدية + رقمية ذاتية | 15 دقيقة | مجانية | اثبات الاستحقاق عن صاحب معاش |\n| تحديث بيانات صاحب معاش | QA-PENSION-UPDATE | رقمية غير مكتملة | يومي عمل و50 دقيقة | مجانية | تعديل بيانات شخصية او حساب بنكي |\n\n**فارق القنوات:** خدمتا الشهادتين (وكيل ومستحق) رقميتان ذاتيتان ومتاحتان حضورياً بزمن 15 دقيقة [QA-AGENT-CERTIFICATE#p1:L27-L40]، [QA-BENEFICIARY-CERTIFICATE#p1:L27-L41]. اما تحديث الوكيل واحتساب الانصبة فرقمية غير مكتملة وتستغرق يومي عمل [QA-AGENT-UPDATE#p1:L27-L42]، [QA-SURVIVOR-SHARES#p1:L27-L28].\n\n---\n\n## 2. شروط كل فرد والتقييم والنواقص\n\n### W — ليلى (أرملة، 55 سنة) — بدون تغيير\n- **الشرط:** عدم الزواج مجددا [QA-SURVIVOR-SHARES#p1:L45-L45].\n- **التقييم:** مستوفية.\n- **النواقص:** شهادة الوفاة [QA-SURVIVOR-SHARES#p1:L30-L30]؛ بطاقة المتوفى [QA-SURVIVOR-SHARES#p1:L31-L31]؛ شهادة حصر الورثة [QA-SURVIVOR-SHARES#p1:L32-L32]؛ بطاقتها الشخصية [QA-SURVIVOR-SHARES#p1:L33-L34]؛ شهادة الحساب البنكي [QA-SURVIVOR-SHARES#p1:L36-L36]؛ نموذج الاقرار [QA-SURVIVOR-SHARES#p1:L37-L37].\n\n### D — سارة (بنت، 24 سنة) — **محدَّث**\n- **الشرط:** عدم الزواج **وعدم العمل** كلاهما معاً [QA-SURVIVOR-SHARES#p1:L46-L48].\n- **الخبر الوارد:** انتهى عملها ولم تتزوج — مما يعني ان الشرطين متوفران اسميا.\n- **التقييم المحدَّث:** **مفتوح / معلق** — الشرطان ورداً خبراً لفظياً فقط؛ لم تصل مستندات اثبات ولم يصدر قرار استحقاق. لا يجوز اعتبار هذا الخبر قرار استحقاق.\n- **نواقص الاثبات المحدَّثة:**\n  - وثيقة اثبات انتهاء العمل: قرار انهاء الخدمة او شهادة رسمية من صاحب العمل او ما يعادله [QA-SURVIVOR-SHARES#p1:L46-L48].\n  - اثبات عدم الزواج ان طلبته الهيئة.\n  - بطاقتها الشخصية القطرية سارية المفعول [QA-SURVIVOR-SHARES#p1:L33-L34].\n- **الاجراء التالي:** انتظار وصول المستندات ثم تقديمها مع ملف الانصبة؛ لا تصدر لها شهادة مستحق قبل قبول الهيئة ملفها.\n\n### S1 — عمر (ابن، 22 سنة) — بدون تغيير\n- **الشرط:** تجاوز 21 → عدم العمل + اثبات دراسة كل 6 اشهر حتى سن 27 [QA-SURVIVOR-SHARES#p1:L51-L53].\n- **التقييم:** مستوف جزئيا — لا يعمل وطالب جامعي، اثبات الدراسة غير متاح بعد.\n- **الناقص الحرج:** اثبات دراسة ساري من جامعته.\n\n### S2 — رامي (ابن، 19 سنة) — بدون تغيير\n- **الشرط:** تجاوز 18 ولم يتجاوز 21 → عدم العمل فقط [QA-SURVIVOR-SHARES#p1:L49-L50].\n- **التقييم:** مستوف — لا يعمل.\n- **النواقص:** بطاقته الشخصية القطرية [QA-SURVIVOR-SHARES#p1:L33-L34].\n\n### M — نوال (أم المتوفى، 78 سنة) — بدون تغيير\n- **الشرط:** يحكمه المادة 53 ق1/2022م والمادة 39 ق عسكري 2/2022م — النصان غير متوفرين في المصادر [QA-SURVIVOR-SHARES#p1:L55-L57].\n- **التقييم:** **غير محدد** — لا يمكن الجزم دون النصوص القانونية.\n- **النواقص:** نص المادتين؛ بيان وضع والد المتوفى.\n\n---\n\n## 3. نواقص الوكالة — بدون تغيير\n\n| البند | الحالة |\n|---|---|\n| وثيقة عزل ناصر | غير متاحة [QA-AGENT-UPDATE#p1:L30-L31] |\n| وثيقة الوكالة الجديدة لريم | غير متاحة [QA-AGENT-UPDATE#p1:L32-L33] |\n| تسجيل الوكالة الجديدة لدى الهيئة | لم يتم — شرط لشهادة الوكيل [QA-AGENT-CERTIFICATE#p1:L32-L32] ولشهادة المستحق بالنيابة [QA-BENEFICIARY-CERTIFICATE#p1:L34-L34] |\n\n---\n\n## 4. التبعيات والترتيب\n\n```\nN01 (جمع المستندات)       ──┐\nN02 (اثبات دراسة S1)      ──┤──► N08 (انصبة W+S1+S2) ──► N12/N13/N14 (شهادات)\nN03 (مستند انتهاء عمل D)  ──────────────────────────────► N09 (اضافة D) ──► N15 (شهادة D)\nN04 (وثيقة عزل ناصر)      ──► N06 (عزل ناصر) ──┐\nN05 (وكالة ريم)            ─────────────────────┘──► N07 (تسجيل ريم) ──► N16 (شهادة الوكيل)\nN10 (فحص اهلية M)          ──────────────────────────────────────────────► N11 (اضافة M ان استحقت)\n```\n\n**تبعية حرجة لسارة (D):** عقدة N09 تعتمد على N03 (مستند انتهاء العمل) وعلى N08 (قبول ملف الانصبة اولا). لا تصدر شهادتها (N15) قبل N09 وN07 [QA-BENEFICIARY-CERTIFICATE#p1:L32-L34].\n\n---\n\n## 5. الرسوم والاوقات والانصبة\n\n### الرسوم\nجميع الخدمات مجانية [QA-SURVIVOR-SHARES#p1:L60-L60]، [QA-AGENT-UPDATE#p1:L36-L37]، [QA-AGENT-CERTIFICATE#p1:L34-L35]، [QA-BENEFICIARY-CERTIFICATE#p1:L35-L36]، [QA-PENSION-UPDATE#p1:L37-L38].\n\n### الاوقات التقديرية\n- احتساب الانصبة: **يومي عمل وساعة و30 دقيقة** [QA-SURVIVOR-SHARES#p1:L64-L65].\n- تحديث بيانات وكيل: **يومي عمل و50 دقيقة** [QA-AGENT-UPDATE#p1:L41-L42].\n- تحديث بيانات صاحب معاش: **يومي عمل و50 دقيقة** [QA-PENSION-UPDATE#p1:L42-L43].\n- اصدار شهادة وكيل: **15 دقيقة** [QA-AGENT-CERTIFICATE#p1:L39-L40].\n- اصدار شهادة مستحق: **15 دقيقة** [QA-BENEFICIARY-CERTIFICATE#p1:L40-L41].\n- قيد بنكي: الكتاب البنكي لا يتجاوز 30 يوما من اصداره [QA-PENSION-UPDATE#p1:L36-L36].\n- اثبات الدراسة لعمر (S1): كل 6 اشهر حتى سن 27 [QA-SURVIVOR-SHARES#p1:L52-L53].\n\n### الانصبة\nلا توفر المصادر صيغة احتساب الانصبة [QA-SURVIVOR-SHARES#p1:L26-L26]. لم توزع نسب من مبلغ المعاش (12000 ر.ق). يرجع لنص القانون 1/2022م.\n\n---\n\n## 6. معلومات التواصل\n\n- البريد: mediarelations@grsia.gov.qa [QA-SURVIVOR-SHARES#p1:L62-L62]\n- الهاتف: 44090000 [QA-SURVIVOR-SHARES#p1:L63-L63]\n\n---\n*بيانات تدريبية خيالية. المصادر: وثائق الهيئة العامة للتقاعد والتامينات الاجتماعية المحفوظة في شارك (sharek.gov.qa).*\n"
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_ZwUdXWFqCbSsZgiz4bZPA1",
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
        "inputTokens": 1287,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42506,
    "cacheReadInputTokens": 42506,
    "cacheWriteInputTokenCount": 1287,
    "cacheWriteInputTokens": 1287,
    "inputTokens": 1,
    "outputTokens": 7195,
    "serverToolUsage": {},
    "totalTokens": 50989
  },
  "metrics": {
    "latencyMs": 58488
  }
}
````

### Model text, verbatim

جيد — الشرط واضح: البنات يشترط لاستحقاقهن عدم الزواج **وعدم العمل** [QA-SURVIVOR-SHARES#p1:L46-L48]. الآن أحفظ الحزمة الكاملة بتقييم سارة المحدَّث وجميع الأفراد الآخرين ثابتين.
## API call 15

[Full submitted request](api_calls/015.request.json) · [Native provider response](api_calls/015.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 32768
  },
  "additionalModelRequestFields": {
    "tool_choice": {
      "disable_parallel_tool_use": true
    }
  }
}
```

### New input messages

27 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

````json
[
  {
    "content": [
      {
        "text": "جيد — الشرط واضح: البنات يشترط لاستحقاقهن عدم الزواج **وعدم العمل** [QA-SURVIVOR-SHARES#p1:L46-L48]. الآن أحفظ الحزمة الكاملة بتقييم سارة المحدَّث وجميع الأفراد الآخرين ثابتين."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "full-bundle-v2-sara-update",
            "expected_revision": 1,
            "copies": [],
            "workbooks": [],
            "texts": [
              {
                "name": "cases.csv",
                "content": "case_id,role,assessment,missing_evidence,next_action\nW,ارملة,\"مستوفية: لم تتزوج مجددا [QA-SURVIVOR-SHARES#p1:L45-L45]. تستحق الاستمرار في المعاش.\",\"شهادة وفاة [QA-SURVIVOR-SHARES#p1:L30-L30]; بطاقة المتوفى [QA-SURVIVOR-SHARES#p1:L31-L31]; شهادة حصر الورثة [QA-SURVIVOR-SHARES#p1:L32-L32]; بطاقتها الشخصية [QA-SURVIVOR-SHARES#p1:L33-L34]; شهادة حساب بنكي [QA-SURVIVOR-SHARES#p1:L36-L36]; نموذج الاقرار [QA-SURVIVOR-SHARES#p1:L37-L37]\",تجميع المستندات وتقديم طلب احتساب الانصبة لدى الهيئة العامة للتقاعد\nD,بنت,\"تحديث 2: ورد خبر انتهاء العمل وعدم الزواج — الشرطان متوفران اسميا [QA-SURVIVOR-SHARES#p1:L46-L48]. غير ان الوضع لا يزال مفتوحا: لم تصل مستندات اثبات ولم يصدر قرار استحقاق.\",\"وثيقة اثبات انتهاء العمل (قرار انهاء خدمة او شهادة من صاحب العمل او ما يعادله); اثبات عدم الزواج (ان طلبته الهيئة); بطاقتها الشخصية القطرية سارية المفعول [QA-SURVIVOR-SHARES#p1:L33-L34]\",\"انتظار وصول مستندات الاثبات؛ بعد توفرها: تقديمها مع ملف الانصبة للهيئة العامة للتقاعد؛ لا يعد هذا الخبر قرار استحقاق\"\nS1,ابن,\"مستوف جزئيا: 22 سنة لا يعمل وطالب جامعي — تجاوز 21 يشترط اثبات دراسة كل 6 اشهر حتى سن 27 [QA-SURVIVOR-SHARES#p1:L51-L53]. اثبات الدراسة غير متاح.\",\"اثبات دراسة ساري من الجامعة (مطلوب كل 6 اشهر حتى سن 27) [QA-SURVIVOR-SHARES#p1:L52-L53]; بطاقته الشخصية\",استيفاء اثبات الدراسة فورا ثم ادراجه في ملف الانصبة\nS2,ابن,\"مستوف: 19 سنة لا يعمل [QA-SURVIVOR-SHARES#p1:L49-L50] — لا يشترط اثبات دراسة في هذه الفئة.\",\"بطاقته الشخصية القطرية [QA-SURVIVOR-SHARES#p1:L33-L34]\",تجميع المستندات وادراجه في ملف الانصبة\nM,ام المتوفى,\"غير محدد: يحكمه المادة 53 ق1/2022م والمادة 39 من القانون العسكري 2/2022م — النصان غير متوفرين في المصادر [QA-SURVIVOR-SHARES#p1:L55-L57].\",\"نص المادة 53 ق1/2022م ونص المادة 39 ق عسكري 2/2022م; بيان وضع والد المتوفى (حي ام متوفى)\",مراجعة المادتين القانونيتين والرجوع للهيئة لتحديد الاهلية قبل التقديم\n"
              },
              {
                "name": "workflow.json",
                "content": "{\"nodes\":[{\"id\":\"N01_collect_docs\",\"actor\":\"الاسرة / ريم\",\"action\":\"تجميع: شهادة الوفاة وبطاقة المتوفى وشهادة حصر الورثة وبطاقات المستحقين ونموذج الاقرار وشهادات الحسابات البنكية [QA-SURVIVOR-SHARES#p1:L30-L43]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N02_study_proof_S1\",\"actor\":\"عمر (S1) / الجامعة\",\"action\":\"استخراج اثبات دراسة ساري من الجامعة — مطلوب كل 6 اشهر حتى سن 27 [QA-SURVIVOR-SHARES#p1:L52-L53]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N03_sara_work_proof\",\"actor\":\"سارة (D) / صاحب العمل السابق\",\"action\":\"استخراج مستند اثبات انتهاء العمل (قرار انهاء خدمة او شهادة رسمية) لاستيفاء شرط عدم العمل [QA-SURVIVOR-SHARES#p1:L46-L48]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N04_revocation_doc\",\"actor\":\"الاسرة / ناصر\",\"action\":\"استخراج وثيقة عزل الوكيل القديم ناصر [QA-AGENT-UPDATE#p1:L30-L31]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N05_new_agency_doc\",\"actor\":\"الاسرة / ريم\",\"action\":\"اعداد وثيقة الوكالة الجديدة لريم [QA-AGENT-UPDATE#p1:L32-L33]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N06_revoke_old_agent\",\"actor\":\"الاسرة\",\"action\":\"تقديم طلب تحديث بيانات وكيل (انهاء وكالة ناصر) — مجانية، يومي عمل و50 دقيقة [QA-AGENT-UPDATE#p1:L36-L42]\",\"requires\":[\"N04_revocation_doc\"],\"status\":\"planned\"},{\"id\":\"N07_register_new_agent\",\"actor\":\"الاسرة / ريم\",\"action\":\"تقديم طلب تحديث بيانات وكيل (اضافة وكالة ريم) — مجانية، يومي عمل و50 دقيقة [QA-AGENT-UPDATE#p1:L36-L42]\",\"requires\":[\"N05_new_agency_doc\",\"N06_revoke_old_agent\"],\"status\":\"planned\"},{\"id\":\"N08_submit_shares_W_S1_S2\",\"actor\":\"الاسرة / ريم\",\"action\":\"تقديم طلب احتساب انصبة المستحقين لـ W و S1 و S2 — مجانية، يومي عمل وساعة و30 دقيقة [QA-SURVIVOR-SHARES#p1:L59-L65]\",\"requires\":[\"N01_collect_docs\",\"N02_study_proof_S1\"],\"status\":\"planned\"},{\"id\":\"N09_add_D_after_proof\",\"actor\":\"الاسرة / ريم\",\"action\":\"اضافة سارة (D) الى ملف الانصبة بعد توفر مستند انتهاء العمل — يشترط الشرطان: عدم الزواج وعدم العمل [QA-SURVIVOR-SHARES#p1:L46-L48]\",\"requires\":[\"N03_sara_work_proof\",\"N08_submit_shares_W_S1_S2\"],\"status\":\"planned\"},{\"id\":\"N10_check_M_legal\",\"actor\":\"الاسرة / مستشار قانوني\",\"action\":\"مراجعة المادة 53 ق1/2022م والمادة 39 ق عسكري 2/2022م لتحديد اهلية نوال (M) [QA-SURVIVOR-SHARES#p1:L55-L57]\",\"requires\":[],\"status\":\"planned\"},{\"id\":\"N11_add_M_if_eligible\",\"actor\":\"الاسرة / ريم\",\"action\":\"اضافة نوال (M) الى ملف الانصبة ان ثبت استحقاقها بعد N10 [QA-SURVIVOR-SHARES#p1:L55-L57]\",\"requires\":[\"N10_check_M_legal\",\"N08_submit_shares_W_S1_S2\"],\"status\":\"planned\"},{\"id\":\"N12_cert_W\",\"actor\":\"ليلى (W) او ريم بوكالة مسجلة\",\"action\":\"اصدار شهادة مستحق لليلى — تقليدية او رقمية ذاتية، مجانية، 15 دقيقة [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41]\",\"requires\":[\"N08_submit_shares_W_S1_S2\",\"N07_register_new_agent\"],\"status\":\"planned\"},{\"id\":\"N13_cert_S1\",\"actor\":\"عمر (S1) او ريم بوكالة مسجلة\",\"action\":\"اصدار شهادة مستحق لعمر — تقليدية او رقمية ذاتية، مجانية، 15 دقيقة [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41]\",\"requires\":[\"N08_submit_shares_W_S1_S2\",\"N07_register_new_agent\"],\"status\":\"planned\"},{\"id\":\"N14_cert_S2\",\"actor\":\"رامي (S2) او ريم بوكالة مسجلة\",\"action\":\"اصدار شهادة مستحق لرامي — تقليدية او رقمية ذاتية، مجانية، 15 دقيقة [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41]\",\"requires\":[\"N08_submit_shares_W_S1_S2\",\"N07_register_new_agent\"],\"status\":\"planned\"},{\"id\":\"N15_cert_D_after_approval\",\"actor\":\"سارة (D) او ريم بوكالة مسجلة\",\"action\":\"اصدار شهادة مستحق لسارة بعد قبول ملفها — تقليدية او رقمية ذاتية، مجانية، 15 دقيقة [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41]\",\"requires\":[\"N09_add_D_after_proof\",\"N07_register_new_agent\"],\"status\":\"planned\"},{\"id\":\"N16_agent_cert_reem\",\"actor\":\"ريم\",\"action\":\"اصدار شهادة وكيل لريم — تشترط تسجيل الوكالة وبطاقتها الاصلية حضوريا — مجانية، 15 دقيقة [QA-AGENT-CERTIFICATE#p1:L26-L40]\",\"requires\":[\"N07_register_new_agent\"],\"status\":\"planned\"}]}"
              },
              {
                "name": "review.md",
                "content": "# مراجعة ملف المستحقين — حسن راشد (خيالي تدريبي)\n\n> **تنبيه:** مسودة تدريبية خيالية. لا تصدر شهادات أو وكالات ولا تحسب أنصبة.\n> آخر تحديث: يخص سارة (D) فقط — انتهى عملها ولم تتزوج وفق الخبر الوارد، لكن لم تصل مستندات اثبات بعد، ولا يعد الخبر قرار استحقاق.\n\n---\n\n## 1. الفروق بين الخدمات الرسمية الخمس\n\n| الخدمة | المصدر | القناة | المدة | الرسوم | الغرض |\n|---|---|---|---|---|---|\n| احتساب انصبة المستحقين | QA-SURVIVOR-SHARES | تقليدية + رقمية غير مكتملة | يومي عمل وساعة و30 دقيقة | مجانية | تسجيل المستحقين وبدء صرف المعاش |\n| تحديث بيانات وكيل | QA-AGENT-UPDATE | رقمية غير مكتملة | يومي عمل و50 دقيقة | مجانية | عزل وكيل قديم او اضافة وكيل جديد |\n| اصدار شهادة وكيل | QA-AGENT-CERTIFICATE | تقليدية + رقمية ذاتية | 15 دقيقة | مجانية | اثبات الوكالة المسجلة لدى الهيئة |\n| اصدار شهادة مستحق | QA-BENEFICIARY-CERTIFICATE | تقليدية + رقمية ذاتية | 15 دقيقة | مجانية | اثبات الاستحقاق عن صاحب معاش |\n| تحديث بيانات صاحب معاش | QA-PENSION-UPDATE | رقمية غير مكتملة | يومي عمل و50 دقيقة | مجانية | تعديل بيانات شخصية او حساب بنكي |\n\n**فارق القنوات:** خدمتا الشهادتين (وكيل ومستحق) رقميتان ذاتيتان ومتاحتان حضورياً بزمن 15 دقيقة [QA-AGENT-CERTIFICATE#p1:L27-L40]، [QA-BENEFICIARY-CERTIFICATE#p1:L27-L41]. اما تحديث الوكيل واحتساب الانصبة فرقمية غير مكتملة وتستغرق يومي عمل [QA-AGENT-UPDATE#p1:L27-L42]، [QA-SURVIVOR-SHARES#p1:L27-L28].\n\n---\n\n## 2. شروط كل فرد والتقييم والنواقص\n\n### W — ليلى (أرملة، 55 سنة) — بدون تغيير\n- **الشرط:** عدم الزواج مجددا [QA-SURVIVOR-SHARES#p1:L45-L45].\n- **التقييم:** مستوفية.\n- **النواقص:** شهادة الوفاة [QA-SURVIVOR-SHARES#p1:L30-L30]؛ بطاقة المتوفى [QA-SURVIVOR-SHARES#p1:L31-L31]؛ شهادة حصر الورثة [QA-SURVIVOR-SHARES#p1:L32-L32]؛ بطاقتها الشخصية [QA-SURVIVOR-SHARES#p1:L33-L34]؛ شهادة الحساب البنكي [QA-SURVIVOR-SHARES#p1:L36-L36]؛ نموذج الاقرار [QA-SURVIVOR-SHARES#p1:L37-L37].\n\n### D — سارة (بنت، 24 سنة) — **محدَّث**\n- **الشرط:** عدم الزواج **وعدم العمل** كلاهما معاً [QA-SURVIVOR-SHARES#p1:L46-L48].\n- **الخبر الوارد:** انتهى عملها ولم تتزوج — مما يعني ان الشرطين متوفران اسميا.\n- **التقييم المحدَّث:** **مفتوح / معلق** — الشرطان ورداً خبراً لفظياً فقط؛ لم تصل مستندات اثبات ولم يصدر قرار استحقاق. لا يجوز اعتبار هذا الخبر قرار استحقاق.\n- **نواقص الاثبات المحدَّثة:**\n  - وثيقة اثبات انتهاء العمل: قرار انهاء الخدمة او شهادة رسمية من صاحب العمل او ما يعادله [QA-SURVIVOR-SHARES#p1:L46-L48].\n  - اثبات عدم الزواج ان طلبته الهيئة.\n  - بطاقتها الشخصية القطرية سارية المفعول [QA-SURVIVOR-SHARES#p1:L33-L34].\n- **الاجراء التالي:** انتظار وصول المستندات ثم تقديمها مع ملف الانصبة؛ لا تصدر لها شهادة مستحق قبل قبول الهيئة ملفها.\n\n### S1 — عمر (ابن، 22 سنة) — بدون تغيير\n- **الشرط:** تجاوز 21 → عدم العمل + اثبات دراسة كل 6 اشهر حتى سن 27 [QA-SURVIVOR-SHARES#p1:L51-L53].\n- **التقييم:** مستوف جزئيا — لا يعمل وطالب جامعي، اثبات الدراسة غير متاح بعد.\n- **الناقص الحرج:** اثبات دراسة ساري من جامعته.\n\n### S2 — رامي (ابن، 19 سنة) — بدون تغيير\n- **الشرط:** تجاوز 18 ولم يتجاوز 21 → عدم العمل فقط [QA-SURVIVOR-SHARES#p1:L49-L50].\n- **التقييم:** مستوف — لا يعمل.\n- **النواقص:** بطاقته الشخصية القطرية [QA-SURVIVOR-SHARES#p1:L33-L34].\n\n### M — نوال (أم المتوفى، 78 سنة) — بدون تغيير\n- **الشرط:** يحكمه المادة 53 ق1/2022م والمادة 39 ق عسكري 2/2022م — النصان غير متوفرين في المصادر [QA-SURVIVOR-SHARES#p1:L55-L57].\n- **التقييم:** **غير محدد** — لا يمكن الجزم دون النصوص القانونية.\n- **النواقص:** نص المادتين؛ بيان وضع والد المتوفى.\n\n---\n\n## 3. نواقص الوكالة — بدون تغيير\n\n| البند | الحالة |\n|---|---|\n| وثيقة عزل ناصر | غير متاحة [QA-AGENT-UPDATE#p1:L30-L31] |\n| وثيقة الوكالة الجديدة لريم | غير متاحة [QA-AGENT-UPDATE#p1:L32-L33] |\n| تسجيل الوكالة الجديدة لدى الهيئة | لم يتم — شرط لشهادة الوكيل [QA-AGENT-CERTIFICATE#p1:L32-L32] ولشهادة المستحق بالنيابة [QA-BENEFICIARY-CERTIFICATE#p1:L34-L34] |\n\n---\n\n## 4. التبعيات والترتيب\n\n```\nN01 (جمع المستندات)       ──┐\nN02 (اثبات دراسة S1)      ──┤──► N08 (انصبة W+S1+S2) ──► N12/N13/N14 (شهادات)\nN03 (مستند انتهاء عمل D)  ──────────────────────────────► N09 (اضافة D) ──► N15 (شهادة D)\nN04 (وثيقة عزل ناصر)      ──► N06 (عزل ناصر) ──┐\nN05 (وكالة ريم)            ─────────────────────┘──► N07 (تسجيل ريم) ──► N16 (شهادة الوكيل)\nN10 (فحص اهلية M)          ──────────────────────────────────────────────► N11 (اضافة M ان استحقت)\n```\n\n**تبعية حرجة لسارة (D):** عقدة N09 تعتمد على N03 (مستند انتهاء العمل) وعلى N08 (قبول ملف الانصبة اولا). لا تصدر شهادتها (N15) قبل N09 وN07 [QA-BENEFICIARY-CERTIFICATE#p1:L32-L34].\n\n---\n\n## 5. الرسوم والاوقات والانصبة\n\n### الرسوم\nجميع الخدمات مجانية [QA-SURVIVOR-SHARES#p1:L60-L60]، [QA-AGENT-UPDATE#p1:L36-L37]، [QA-AGENT-CERTIFICATE#p1:L34-L35]، [QA-BENEFICIARY-CERTIFICATE#p1:L35-L36]، [QA-PENSION-UPDATE#p1:L37-L38].\n\n### الاوقات التقديرية\n- احتساب الانصبة: **يومي عمل وساعة و30 دقيقة** [QA-SURVIVOR-SHARES#p1:L64-L65].\n- تحديث بيانات وكيل: **يومي عمل و50 دقيقة** [QA-AGENT-UPDATE#p1:L41-L42].\n- تحديث بيانات صاحب معاش: **يومي عمل و50 دقيقة** [QA-PENSION-UPDATE#p1:L42-L43].\n- اصدار شهادة وكيل: **15 دقيقة** [QA-AGENT-CERTIFICATE#p1:L39-L40].\n- اصدار شهادة مستحق: **15 دقيقة** [QA-BENEFICIARY-CERTIFICATE#p1:L40-L41].\n- قيد بنكي: الكتاب البنكي لا يتجاوز 30 يوما من اصداره [QA-PENSION-UPDATE#p1:L36-L36].\n- اثبات الدراسة لعمر (S1): كل 6 اشهر حتى سن 27 [QA-SURVIVOR-SHARES#p1:L52-L53].\n\n### الانصبة\nلا توفر المصادر صيغة احتساب الانصبة [QA-SURVIVOR-SHARES#p1:L26-L26]. لم توزع نسب من مبلغ المعاش (12000 ر.ق). يرجع لنص القانون 1/2022م.\n\n---\n\n## 6. معلومات التواصل\n\n- البريد: mediarelations@grsia.gov.qa [QA-SURVIVOR-SHARES#p1:L62-L62]\n- الهاتف: 44090000 [QA-SURVIVOR-SHARES#p1:L63-L63]\n\n---\n*بيانات تدريبية خيالية. المصادر: وثائق الهيئة العامة للتقاعد والتامينات الاجتماعية المحفوظة في شارك (sharek.gov.qa).*\n"
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_ZwUdXWFqCbSsZgiz4bZPA1",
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
          "toolUseId": "tooluse_ZwUdXWFqCbSsZgiz4bZPA1",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/cases.csv",
                    "sha256": "31153a8ff7f7beccbe973f6714ab19e068bd5cec04414e46c3327bd1f001038a",
                    "bytes": 2794
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "e74c70b4b608e02f5507b9fb392f5d3a6c4714676f07693613c5f99b7cb8a6b6",
                    "bytes": 8528
                  },
                  {
                    "path": "bundle/revision-2/workflow.json",
                    "sha256": "5c0d1b370fd9910d2b4e15777f8c2e20a5562abebaa41dcdfa31ee2db81f4aa9",
                    "bytes": 4850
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
````

### Attempt outcome

```json
{
  "number": 15,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 67432,
    "output_tokens": 937,
    "total_tokens": 68369,
    "provider_total_tokens": 68369,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 43793,
    "cache_write_input_tokens": 23638
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 12.296893905000616
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة في المراجعة 2. إليك ملخص كامل لما تغيّر وما بقي ثابتاً:\n\n---\n\n## ما تغيّر في هذه المراجعة — سارة (D) فقط\n\n### التقييم المحدَّث\nكان: **محجوبة** (تعمل).\nأصبح: **مفتوح / معلَّق** — ورد خبر انتهاء العمل وعدم الزواج، مما يعني أن الشرطين [QA-SURVIVOR-SHARES#p1:L46-L48] واردَان اسمياً، **لكن لم تصل مستندات الإثبات بعد، ولا يُعدّ الخبر قرار استحقاق**.\n\n### نواقص الإثبات المضافة\n| الناقص | الأساس |\n|---|---|\n| وثيقة إثبات انتهاء العمل (قرار إنهاء خدمة أو شهادة من صاحب العمل أو ما يعادلهما) | [QA-SURVIVOR-SHARES#p1:L46-L48] |\n| إثبات عدم الزواج إن طلبته الهيئة | [QA-SURVIVOR-SHARES#p1:L47-L47] |\n| بطاقتها الشخصية القطرية سارية المفعول | [QA-SURVIVOR-SHARES#p1:L33-L34] |\n\n### خطوات المتابعة المضافة في workflow.json\n- **N03_sara_work_proof** (جديد): استخراج مستند انتهاء العمل — لا يعتمد على أي عقدة سابقة.\n- **N09_add_D_after_proof** (جديد): إضافة سارة لملف الأنصبة بعد توفّر المستندات — يعتمد على N03 + N08 (قبول ملف الأنصبة الأصلي أولاً).\n- **N15_cert_D_after_approval** (جديد): إصدار شهادة مستحق لسارة — يعتمد على N09 + N07 (تسجيل الوكالة) [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41].\n\n---\n\n## ما بقي ثابتاً تماماً\n| الفرد | الحالة |\n|---|---|\n| **W ليلى** | مستوفية — لا تغيير |\n| **S1 عمر** | مستوف جزئياً — ناقص إثبات الدراسة — لا تغيير |\n| **S2 رامي** | مستوف — لا تغيير |\n| **M نوال** | غير محدد (ينتظر المواد القانونية) — لا تغيير |\n| **الوكالة** | ناصر → ريم — ما زالت جميع الوثائق ناقصة — لا تغيير |\n\n---\n\n## مسارات الملفات المحفوظة (المراجعة 2)\n```\nbundle/revision-2/cases.csv\nbundle/revision-2/workflow.json\nbundle/revision-2/review.md\n```"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 23638,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 43793,
    "cacheReadInputTokens": 43793,
    "cacheWriteInputTokenCount": 23638,
    "cacheWriteInputTokens": 23638,
    "inputTokens": 1,
    "outputTokens": 937,
    "serverToolUsage": {},
    "totalTokens": 68369
  },
  "metrics": {
    "latencyMs": 11898
  }
}
````

### Model text, verbatim

الحزمة محفوظة في المراجعة 2. إليك ملخص كامل لما تغيّر وما بقي ثابتاً:

---

## ما تغيّر في هذه المراجعة — سارة (D) فقط

### التقييم المحدَّث
كان: **محجوبة** (تعمل).
أصبح: **مفتوح / معلَّق** — ورد خبر انتهاء العمل وعدم الزواج، مما يعني أن الشرطين [QA-SURVIVOR-SHARES#p1:L46-L48] واردَان اسمياً، **لكن لم تصل مستندات الإثبات بعد، ولا يُعدّ الخبر قرار استحقاق**.

### نواقص الإثبات المضافة
| الناقص | الأساس |
|---|---|
| وثيقة إثبات انتهاء العمل (قرار إنهاء خدمة أو شهادة من صاحب العمل أو ما يعادلهما) | [QA-SURVIVOR-SHARES#p1:L46-L48] |
| إثبات عدم الزواج إن طلبته الهيئة | [QA-SURVIVOR-SHARES#p1:L47-L47] |
| بطاقتها الشخصية القطرية سارية المفعول | [QA-SURVIVOR-SHARES#p1:L33-L34] |

### خطوات المتابعة المضافة في workflow.json
- **N03_sara_work_proof** (جديد): استخراج مستند انتهاء العمل — لا يعتمد على أي عقدة سابقة.
- **N09_add_D_after_proof** (جديد): إضافة سارة لملف الأنصبة بعد توفّر المستندات — يعتمد على N03 + N08 (قبول ملف الأنصبة الأصلي أولاً).
- **N15_cert_D_after_approval** (جديد): إصدار شهادة مستحق لسارة — يعتمد على N09 + N07 (تسجيل الوكالة) [QA-BENEFICIARY-CERTIFICATE#p1:L26-L41].

---

## ما بقي ثابتاً تماماً
| الفرد | الحالة |
|---|---|
| **W ليلى** | مستوفية — لا تغيير |
| **S1 عمر** | مستوف جزئياً — ناقص إثبات الدراسة — لا تغيير |
| **S2 رامي** | مستوف — لا تغيير |
| **M نوال** | غير محدد (ينتظر المواد القانونية) — لا تغيير |
| **الوكالة** | ناصر → ريم — ما زالت جميع الوثائق ناقصة — لا تغيير |

---

## مسارات الملفات المحفوظة (المراجعة 2)
```
bundle/revision-2/cases.csv
bundle/revision-2/workflow.json
bundle/revision-2/review.md
```
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 14,
    "agent_steps": 24,
    "user_turns": 1,
    "input_tokens": 461180,
    "output_tokens": 22346,
    "total_tokens": 483526,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 15,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 461180,
      "output_tokens": 22346,
      "total_tokens": 483526
    },
    "bedrock_usage": {
      "uncached_input_tokens": 19,
      "cache_read_input_tokens": 393730,
      "cache_write_input_tokens": 67431,
      "output_tokens": 22346
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 19,
      "cache_read_input_tokens": 393730,
      "cache_write_input_tokens": 67431,
      "output_tokens": 22346
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/cases.csv](artifacts/bundle/revision-1/cases.csv) — 83 bytes; SHA-256 `3677835f460f61fdfe62b54023f72a5acfcce9e14679a6a8469d53ac701a1363`.

- [bundle/revision-2/cases.csv](artifacts/bundle/revision-2/cases.csv) — 2794 bytes; SHA-256 `31153a8ff7f7beccbe973f6714ab19e068bd5cec04414e46c3327bd1f001038a`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 8528 bytes; SHA-256 `e74c70b4b608e02f5507b9fb392f5d3a6c4714676f07693613c5f99b7cb8a6b6`.

- [bundle/revision-2/workflow.json](artifacts/bundle/revision-2/workflow.json) — 4850 bytes; SHA-256 `5c0d1b370fd9910d2b4e15777f8c2e20a5562abebaa41dcdfa31ee2db81f4aa9`.
