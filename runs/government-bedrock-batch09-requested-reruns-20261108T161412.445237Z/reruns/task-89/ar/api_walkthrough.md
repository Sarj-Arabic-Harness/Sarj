# Exact Bedrock Converse walkthrough — GOV-TA-MA-006-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-MA-006-ar",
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
    "conditions_sha256": "75475bf1a19b766b8d53c43ee1159809c1995fec30fe0e4d53b0c9335f0df2db",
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
        "text": "راجع ميزانية المشاريع الخيالية في read_case وادعاءات المسوّد الداخلي على ضوء المصادر الرسمية المحفوظة الخاصة بدعم المقاولات. أنشئ budget.csv بأعمدة project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad، بوحدات الدرهم. احسب الحدود الشرطية التي تسمح بها المصادر على الفروض المقدمة، وبيّن ما لا يمكن حسابه أو إثباته. أرفق totals.json يجمع الأعمدة الرقمية ويضيف currency,announced_combined_cap_percent,confirmed_award_mad,operational_launch_verified؛ استخدم null للمبالغ أو الوقائع غير القابلة للتأكيد. أضف workflow.json بعقد nodes ذات id,actor,action,requires,status=planned، وreview.md يراجع الادعاءات والنطاق والزمن وخطوات إعداد الملفات مع الاستشهادات. إذا صححتُ فرضاً فحدّث الصف والتجميع والخطة ذات الصلة دون تغيير الباقي، واحفظ حزمة كاملة وأعطني المسارات. بنية workflow.json: nodes مصفوفة غير فارغة؛ لكل عقدة id نصي فريد، وactor وaction نصان غير فارغين، وrequires مصفوفة معرفات عقد أخرى موجودة ([] إذا لم توجد سابقة)، دون معرفات مكررة أو تبعيات دائرية، وstatus يساوي planned. اختر أسماء المعرفات والخطوات والتبعيات وفق تحليلك للمصادر. استخدم رمز العملة MAD في currency."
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
    "input_tokens": 12552,
    "output_tokens": 59,
    "total_tokens": 12611,
    "provider_total_tokens": 12611,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 12549
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5987599229993066
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بقراءة الحالة الخيالية والوثائق المتاحة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_case",
            "toolUseId": "tooluse_N0zCywEcQ6YtEyHxEjuxzx",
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
        "inputTokens": 12549,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 12549,
    "cacheWriteInputTokens": 12549,
    "inputTokens": 3,
    "outputTokens": 59,
    "serverToolUsage": {},
    "totalTokens": 12611
  },
  "metrics": {
    "latencyMs": 1221
  }
}
```

### Model text, verbatim

سأبدأ بقراءة الحالة الخيالية والوثائق المتاحة.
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
        "text": "سأبدأ بقراءة الحالة الخيالية والوثائق المتاحة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_case",
          "toolUseId": "tooluse_N0zCywEcQ6YtEyHxEjuxzx",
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
          "toolUseId": "tooluse_N0zCywEcQ6YtEyHxEjuxzx",
          "content": [
            {
              "json": {
                "fictional": true,
                "content": "{\"fictional\": true, \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\", \"attachments\": \"لا توجد مستندات إثبات مرفقة؛ لا تنشئ هويات أو تراخيص أو شهادات أو توقيعات أو أختام. المخرجات مسودات للمراجعة فقط.\", \"purpose\": \"مراجعة ميزانية افتراضية قبل تجهيز طلبات الدعم؛ لا اتفاقية أو قرار صرف أو إثبات كلفة مؤهلة متاح.\", \"currency\": \"MAD\", \"projects\": [{\"project_id\": \"A\", \"location\": \"الصويرة\", \"activity\": \"خدمات سياحية\", \"total_investment_mad\": 4500000, \"assumed_supportable_mad\": 3200000, \"planned_permanent_jobs\": 12}, {\"project_id\": \"B\", \"location\": \"آسفي\", \"activity\": \"إنتاج صناعي\", \"total_investment_mad\": 1000000, \"assumed_supportable_mad\": 800000, \"planned_permanent_jobs\": 5}, {\"project_id\": \"C\", \"location\": \"مراكش\", \"activity\": \"خدمات رقمية\", \"total_investment_mad\": 2000000, \"assumed_supportable_mad\": 1400000, \"planned_permanent_jobs\": 8}], \"accountant_assumption\": \"قيم assumed_supportable_mad فروض محاسبية تدريبية فقط وليست تصنيفاً رسمياً. المطلوب حساب سقف شرطي منسوب إلى الإعلان، لا مبلغ منحة مستحقة.\", \"draft_claim_to_audit\": \"يقول مسوّد داخلي خيالي إن وجود ثلاث منح يعني إمكان جمع ثلاثة حدود قصوى على الاستثمار الإجمالي وإن إطلاق القافلة يثبت أن المنحة صُرفت. راجع هذين الادعاءين ولا تنسبهما إلى الحكومة.\"}"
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
    "input_tokens": 13383,
    "output_tokens": 27,
    "total_tokens": 13410,
    "provider_total_tokens": 13410,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12549,
    "cache_write_input_tokens": 833
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3292315070029872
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
            "toolUseId": "tooluse_qTh8OJaGjlA1dhIO8oM2dt",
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
        "inputTokens": 833,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12549,
    "cacheReadInputTokens": 12549,
    "cacheWriteInputTokenCount": 833,
    "cacheWriteInputTokens": 833,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 13410
  },
  "metrics": {
    "latencyMs": 797
  }
}
```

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
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_qTh8OJaGjlA1dhIO8oM2dt",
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
          "toolUseId": "tooluse_qTh8OJaGjlA1dhIO8oM2dt",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "MA-SME-2026-PLAN",
                    "title": "منظومة دعم المقاولات الصغيرة — الإعلان عن الإطلاق2026",
                    "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D9%85%D8%AE%D8%B5%D8%B5%D8%A9-%D9%84%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9-%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D9%81%D9%8A-2026",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T11:33:09.717469+00:00",
                    "sha256": "43ad7ea51b16330cb68bc97c6087b10720c11503fc05ae20d58c30891a2f6c19",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      140
                    ]
                  },
                  {
                    "document_id": "MA-SME-REGIONAL-GUIDANCE",
                    "title": "قافلة التعريف بنظام دعم المقاولات في مراكش آسفي",
                    "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B5%D9%88%D9%8A%D8%B1%D8%A9-%D8%AA%D8%AD%D8%AA%D8%B6%D9%86-%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D9%82%D8%A7%D9%81%D9%84%D8%A9-%D8%A7%D9%84%D8%AC%D9%87%D9%88%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D8%B9%D8%B1%D9%8A%D9%81-%D8%A8%D9%86%D8%B8%D8%A7%D9%85-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%AE%D8%A7%D8%B5-%D8%A8%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T11:33:09.718127+00:00",
                    "sha256": "2df488431a8a12ba4b57471feb28331c03cac3721225a8d712bc7036c5e729ab",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      151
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
    "input_tokens": 14726,
    "output_tokens": 110,
    "total_tokens": 14836,
    "provider_total_tokens": 14836,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13382,
    "cache_write_input_tokens": 1343
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6430663099999947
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
              "document_id": "MA-SME-2026-PLAN",
              "page": 1,
              "start_line": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_zRvO88qzGDKx0s3fyBYlhi",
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
        "inputTokens": 1343,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13382,
    "cacheReadInputTokens": 13382,
    "cacheWriteInputTokenCount": 1343,
    "cacheWriteInputTokens": 1343,
    "inputTokens": 1,
    "outputTokens": 110,
    "serverToolUsage": {},
    "totalTokens": 14836
  },
  "metrics": {
    "latencyMs": 1173
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "MA-SME-2026-PLAN",
            "page": 1,
            "start_line": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_zRvO88qzGDKx0s3fyBYlhi",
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
          "toolUseId": "tooluse_zRvO88qzGDKx0s3fyBYlhi",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SME-2026-PLAN",
                  "title": "منظومة دعم المقاولات الصغيرة — الإعلان عن الإطلاق2026",
                  "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D9%85%D8%AE%D8%B5%D8%B5%D8%A9-%D9%84%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9-%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D9%81%D9%8A-2026",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:33:09.717469+00:00",
                  "sha256": "43ad7ea51b16330cb68bc97c6087b10720c11503fc05ae20d58c30891a2f6c19",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    140
                  ]
                },
                "page": 1,
                "total_lines": 140,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "[image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg [image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR-blue.svg"
                  },
                  {
                    "line": 2,
                    "text": "<https://maroc.ma/ar>"
                  },
                  {
                    "line": 3,
                    "text": "[image: Icon] https://maroc.ma/sites/default/files/2024-09/icon-maghirb.webp النشيد الوطني المغربي"
                  },
                  {
                    "line": 4,
                    "text": "[audio] https://maroc.ma/sites/default/files/2024-12/hymne-national_5jELSptP.mp3"
                  },
                  {
                    "line": 5,
                    "text": "<https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 6,
                    "text": "<https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 7,
                    "text": "<https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 8,
                    "text": "<https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 9,
                    "text": "العربية"
                  },
                  {
                    "line": 10,
                    "text": "Français <https://maroc.ma/fr/actualites/tpme-le-lancement-du-dispositif-de-soutien-specifique-prevu-pour-2026>"
                  },
                  {
                    "line": 11,
                    "text": "[image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg [image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR-blue.svg"
                  },
                  {
                    "line": 12,
                    "text": "<https://maroc.ma/ar>"
                  },
                  {
                    "line": 13,
                    "text": "الخطب والرسائل الملكية"
                  },
                  {
                    "line": 14,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D9%85%D8%AE%D8%B5%D8%B5%D8%A9-%D9%84%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9-%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D9%81%D9%8A-2026>"
                  },
                  {
                    "line": 15,
                    "text": "الخطب الملكية"
                  },
                  {
                    "line": 16,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9>"
                  },
                  {
                    "line": 17,
                    "text": "الرسائل الملكية"
                  },
                  {
                    "line": 18,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9/%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9>"
                  },
                  {
                    "line": 19,
                    "text": "المغرب"
                  },
                  {
                    "line": 20,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D9%85%D8%AE%D8%B5%D8%B5%D8%A9-%D9%84%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9-%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D9%81%D9%8A-2026>"
                  },
                  {
                    "line": 21,
                    "text": "صاحب الجلالة الملك محمد السادس"
                  },
                  {
                    "line": 22,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%B3%D9%8A%D8%B1%D8%A9-%D8%A7%D9%84%D8%B0%D8%A7%D8%AA%D9%8A%D8%A9-%D9%84%D8%B5%D8%A7%D8%AD%D8%A8-%D8%A7%D9%84%D8%AC%D9%84%D8%A7%D9%84%D8%A9-%D8%A7%D9%84%D9%85%D9%84%D9%83-%D9%85%D8%AD%D9%85%D8%AF-%D8%A7%D9%84%D8%B3%D8%A7%D8%AF%D8%B3>"
                  },
                  {
                    "line": 23,
                    "text": "الدستور <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%AF%D8%B3%D8%AA%D9%88%D8%B1>"
                  },
                  {
                    "line": 24,
                    "text": "رموز المملكة <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%B4%D8%B9%D8%A7%D8%B1%D8%A7%D8%AA>"
                  },
                  {
                    "line": 25,
                    "text": "البرلمان <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A8%D8%B1%D9%84%D9%85%D8%A7%D9%86>"
                  },
                  {
                    "line": 26,
                    "text": "الحكومة <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AD%D9%83%D9%88%D9%85%D8%A9>"
                  },
                  {
                    "line": 27,
                    "text": "الأحزاب السياسية والنقابات"
                  },
                  {
                    "line": 28,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A3%D8%AD%D8%B2%D8%A7%D8%A8-%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%B3%D9%8A%D8%A9-%D9%88%D8%A7%D9%84%D9%86%D9%82%D8%A7%D8%A8%D8%A7%D8%AA>"
                  },
                  {
                    "line": 29,
                    "text": "الأعياد الدينية والوطنية"
                  },
                  {
                    "line": 30,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A3%D8%B9%D9%8A%D8%A7%D8%AF-%D8%A7%D9%84%D8%AF%D9%8A%D9%86%D9%8A%D8%A9-%D9%88%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9>"
                  },
                  {
                    "line": 31,
                    "text": "تاريخ المغرب"
                  },
                  {
                    "line": 32,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D9%85%D8%AE%D8%B5%D8%B5%D8%A9-%D9%84%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9-%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D9%81%D9%8A-2026>"
                  },
                  {
                    "line": 33,
                    "text": "المكتبة الوسائطية"
                  },
                  {
                    "line": 34,
                    "text": "<https://maroc.ma/ar/%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D9%85%D9%83%D8%AA%D8%A8%D8%A9-%D8%A7%D9%84%D9%88%D8%B3%D8%A7%D8%A6%D8%B7%D9%8A%D8%A9>"
                  },
                  {
                    "line": 35,
                    "text": "المحطات التاريخية"
                  },
                  {
                    "line": 36,
                    "text": "<https://maroc.ma/ar/%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D9%85%D8%AD%D8%B7%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE%D9%8A%D8%A9>"
                  },
                  {
                    "line": 37,
                    "text": "الثقافة المغربية"
                  },
                  {
                    "line": 38,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D9%85%D8%AE%D8%B5%D8%B5%D8%A9-%D9%84%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9-%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D9%81%D9%8A-2026>"
                  },
                  {
                    "line": 39,
                    "text": "التراث المادي <https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 40,
                    "text": "التراث غير المادي"
                  },
                  {
                    "line": 41,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%BA%D9%8A%D8%B1-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 42,
                    "text": "الاستراتيجيات والسياسات العمومية"
                  },
                  {
                    "line": 43,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B1%D8%A7%D8%AA%D9%8A%D8%AC%D9%8A%D8%A7%D8%AA-%D9%88%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%B3%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D9%85%D9%88%D9%85%D9%8A%D8%A9>"
                  },
                  {
                    "line": 44,
                    "text": "السياسة الاجتماعية <https://maroc.ma/ar/%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A>"
                  },
                  {
                    "line": 45,
                    "text": "الخدمات الرقمية <https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9>"
                  },
                  {
                    "line": 46,
                    "text": "العموم <https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9/%D8%A7%D9%84%D8%B9%D9%85%D9%88%D9%85>"
                  },
                  {
                    "line": 47,
                    "text": "المقاولات والمهنيون"
                  },
                  {
                    "line": 48,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9/%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D9%88%D8%A7%D9%84%D9%85%D9%87%D9%86%D9%8A%D9%88%D9%86>"
                  },
                  {
                    "line": 49,
                    "text": "الأخبار <https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1>"
                  },
                  {
                    "line": 50,
                    "text": "المستثمرون <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D8%AB%D9%85%D8%B1%D9%88%D9%86>"
                  },
                  {
                    "line": 51,
                    "text": "السياح <https://maroc.ma/ar/%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%AD>"
                  },
                  {
                    "line": 52,
                    "text": "العربية"
                  },
                  {
                    "line": 53,
                    "text": "Français <https://maroc.ma/fr/actualites/tpme-le-lancement-du-dispositif-de-soutien-specifique-prevu-pour-2026>"
                  },
                  {
                    "line": 54,
                    "text": "Facebook <https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 55,
                    "text": "Twitter <https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 56,
                    "text": "Youtube <https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 57,
                    "text": "Instagram <https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 58,
                    "text": "بحث"
                  },
                  {
                    "line": 59,
                    "text": "Visual Accessibility Options"
                  },
                  {
                    "line": 60,
                    "text": "Reset All Accessibility Settings"
                  },
                  {
                    "line": 61,
                    "text": "Content adjustements"
                  },
                  {
                    "line": 62,
                    "text": "Text Spacing"
                  },
                  {
                    "line": 63,
                    "text": "Bigger Text"
                  },
                  {
                    "line": 64,
                    "text": "Line Height"
                  },
                  {
                    "line": 65,
                    "text": "Dyslexia Friendly"
                  },
                  {
                    "line": 66,
                    "text": "Display adjustements"
                  },
                  {
                    "line": 67,
                    "text": "Contrast +"
                  },
                  {
                    "line": 68,
                    "text": "Screen Reader"
                  },
                  {
                    "line": 69,
                    "text": "Highlight Links"
                  },
                  {
                    "line": 70,
                    "text": "Cursor"
                  },
                  {
                    "line": 71,
                    "text": "Hide Images"
                  },
                  {
                    "line": 72,
                    "text": "Saturation"
                  },
                  {
                    "line": 73,
                    "text": "Spark Vibe ForNet"
                  },
                  {
                    "line": 74,
                    "text": "Facebook <https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 75,
                    "text": "X <https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 76,
                    "text": "Youtube <https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 77,
                    "text": "Instagram <https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 78,
                    "text": "[image: chat-bot] https://maroc.ma/HTML/assets/images/Accessibility.png"
                  },
                  {
                    "line": 79,
                    "text": "[image: chat-bot] https://maroc.ma/HTML/assets/images/Chatbot.svg"
                  },
                  {
                    "line": 80,
                    "text": "الرئيسية <https://maroc.ma/ar>"
                  },
                  {
                    "line": 81,
                    "text": "الأخبار <https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1>"
                  },
                  {
                    "line": 82,
                    "text": "منظومة الدعم المخصصة للمقاولات الصغيرة جدا والصغرى والمتوسطة تدخل حيز التنفيذ في 2026"
                  },
                  {
                    "line": 83,
                    "text": "[image: TPME : le lancement du dispositif de soutien spécifique prévu pour 2026] https://maroc.ma/sites/default/files/styles/news_details/public/2025-10/PME.png.webp?itok=vN_NBbjM"
                  },
                  {
                    "line": 84,
                    "text": "الأربعاء 22 أكتوبر 2025"
                  },
                  {
                    "line": 85,
                    "text": "ستشهد سنة 2026 ، عقب الانتهاء من إعداد قرارات تطبيق المرسوم رقم 2.25.342، الإطلاق الفعلي لمنظومة الدعم المخصصة للمقاولات الصغيرة جدا والصغرى والمتوسطة، وفق ما كشفت عنه المذكرة"
                  },
                  {
                    "line": 86,
                    "text": "التقديمية لمشروع قانون المالية لسنة 2026."
                  },
                  {
                    "line": 87,
                    "text": "وأوضحت المذكرة المنشورة على موقع وزارة الاقتصاد والمالية، أنه سيتم تنفيذ هذه الآلية على عدة مراحل، تهم إطلاق طلبات المشاريع، وتلقي ودراسة ملفات الاستثمار التي يتم إيداعها من طرف"
                  },
                  {
                    "line": 88,
                    "text": "المقاولات، وإبرام اتفاقيات الاستثمار، إضافة إلى تحويل مبالغ المنح المقررة، وفقا لبنود الاتفاقيات المبرمة."
                  },
                  {
                    "line": 89,
                    "text": "وإلى جانب هذا الدعم الاستثماري، من المرتقب وضع آلية جديدة لتقديم المساعدة التقنية والمواكبة للمقاولات الصغيرة جدا والصغرى والمتوسطة، والتي ستديرها الوكالة الوطنية للنهوض بالمقاولات"
                  },
                  {
                    "line": 90,
                    "text": "الصغيرة جدا والصغرى والمتوسطة، وذلك بهدف مضاعفة إمكانات نمو هذه المقاولات، والحفاظ على مناصب الشغل، وإحداث فرص جديدة، وكذا تقوية النسيج الاقتصادي."
                  },
                  {
                    "line": 91,
                    "text": "وفي هذا الصدد، من المقرر تقديم عرض جديد للمواكبة استجابة للحاجيات الخاصة للمقاولات الصغيرة جدا والصغرى والمتوسطة، والتي تم تحديدها بدقة وفقا لدورة حياة المقاولة (المقاولات الصغيرة"
                  },
                  {
                    "line": 92,
                    "text": "جدا والصغرى والمتوسطة التي تعرف نموا قويا، وتلك التي تواجه صعوبات، والتي تسعى إلى تعزيز قدرتها التنافسية، وكذا التي تتمتع بإمكانات في مجال التصدير، وغيرها)."
                  },
                  {
                    "line": 93,
                    "text": "ومن المقرر أيضا إبرام إطار تعاقدي جديد بين الدولة والوكالة الوطنية للنهوض بالمقاولات الصغيرة جدا والصغرى والمتوسطة، برسم الفترة الممتدة ما بين 2025-2030."
                  },
                  {
                    "line": 94,
                    "text": "وذكرت المذكرة أن المرسوم رقم 2-25-342 المتعلق بتفعيل منظومة الدعم المخصص للمقاولات الصغيرة جدا والصغيرة والمتوسطة، المنصوص عليها في ميثاق الاستثمار، قد نشر في يوليوز 2025."
                  },
                  {
                    "line": 95,
                    "text": "وتسعى هذه الآلية الجديدة إلى تعزيز تنافسية المقاولات الصغيرة والمتوسطة ودعم مساهمتها في دينامية الاقتصاد الوطني. وهي ترتكز على ثلاث أولويات أساسية، تتمثل في إحداث مناصب شغل قارة،"
                  },
                  {
                    "line": 96,
                    "text": "وتقليص الفوارق المجالية، ودعم الأنشطة ذات الأولوية."
                  },
                  {
                    "line": 97,
                    "text": "أما الدعم المالي، فيتم تنظيمه في إطار ثلاث منح قابلة للتجميع، تصل نسبتها إلى 30 في المائة من قيمة الاستثمار القابل للدعم. ويتعلق الأمر بمنحة إحداث مناصب شغل قارة، ومنحة مجالية،"
                  },
                  {
                    "line": 98,
                    "text": "ومنحة قطاعية لفائدة الأنشطة ذات الأولوية التي تساهم في إنعاش الاقتصاد."
                  },
                  {
                    "line": 99,
                    "text": "ومن جهة أخرى، تم اعتماد حكامة جهوية، عبر المراكز الجهوية للاستثمار، بهدف تبسيط مساطر اتخاذ القرار وتسريع عملية صرف الدعم."
                  },
                  {
                    "line": 100,
                    "text": "(ومع: 22 أكتوبر 2025)"
                  },
                  {
                    "line": 101,
                    "text": "مشاركة"
                  },
                  {
                    "line": 102,
                    "text": "آخر الأخبار"
                  },
                  {
                    "line": 103,
                    "text": "[image: طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء]"
                  },
                  {
                    "line": 104,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/INDH.png.webp?itok=IXS5CHYh طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب"
                  },
                  {
                    "line": 105,
                    "text": "حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء 5 نونبر 2026"
                  },
                  {
                    "line": 106,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D9%86%D8%AC%D8%A9-%D8%A7%D9%84%D9%84%D8%AC%D9%86%D8%A9-%D8%A7%D9%84%D8%A5%D9%82%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D9%84%D9%84%D9%85%D8%A8%D8%A7%D8%AF%D8%B1%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D9%86%D9%85%D9%8A%D8%A9-%D8%A7%D9%84%D8%A8%D8%B4%D8%B1%D9%8A%D8%A9-%D8%AA%D8%AD%D8%AA%D9%81%D9%8A-%D8%A8%D8%A7%D9%84%D8%B4%D8%A8%D8%A7%D8%A8-%D8%AD%D8%A7%D9%85%D9%84%D9%8A-%D8%A7%D9%84%D9%85%D8%B4%D8%A7%D8%B1%D9%8A%D8%B9-%D8%A8%D9%85%D9%86%D8%A7%D8%B3%D8%A8%D8%A9-%D8%A7%D9%84%D8%B0%D9%83%D8%B1%D9%89>"
                  },
                  {
                    "line": 107,
                    "text": "[image: طاقة.. &quot;طاقة المغرب&quot; تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة الريحية &quot;بوجميل&quot;]"
                  },
                  {
                    "line": 108,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/Taqa.png.webp?itok=V__J4o6o طاقة.. \"طاقة المغرب\" تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة"
                  },
                  {
                    "line": 109,
                    "text": "الريحية \"بوجميل\" 5 نونبر 2026"
                  },
                  {
                    "line": 110,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D8%A7%D9%82%D8%A9-%D8%B7%D8%A7%D9%82%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D8%AA%D8%B3%D8%AA%D9%83%D9%85%D9%84-%D8%A7%D9%84%D8%AA%D9%85%D9%88%D9%8A%D9%84-%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A-%D9%84%D9%84%D9%85%D8%B1%D8%AD%D9%84%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%85%D9%86-%D9%85%D8%B4%D8%B1%D9%88%D8%B9-%D8%A7%D9%84%D9%85%D8%B2%D8%B1%D8%B9%D8%A9-%D8%A7%D9%84%D8%B1%D9%8A%D8%AD%D9%8A%D8%A9-%D8%A8%D9%88%D8%AC%D9%85%D9%8A%D9%84>"
                  },
                  {
                    "line": 111,
                    "text": "[image: الجامعة الدولية للرباط ومعهد المقاولة العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية]"
                  },
                  {
                    "line": 112,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/WhatsApp-Image-2026-11-05-at-11.48.00.jpeg.webp?itok=ConosTql الجامعة الدولية للرباط ومعهد المقاولة"
                  },
                  {
                    "line": 113,
                    "text": "العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية 5 نونبر 2026"
                  },
                  {
                    "line": 114,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A9-%D8%A7%D9%84%D8%AF%D9%88%D9%84%D9%8A%D8%A9-%D9%84%D9%84%D8%B1%D8%A8%D8%A7%D8%B7-%D9%88%D9%85%D8%B9%D9%87%D8%AF-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9-%D8%A8%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D9%8A%D8%A8%D8%B1%D9%85%D8%A7%D9%86-%D8%B4%D8%B1%D8%A7%D9%83%D8%A9-%D9%84%D9%84%D9%86%D9%87%D9%88%D8%B6-%D8%A8%D8%AD%D9%83%D8%A7%D9%85%D8%A9-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9>"
                  },
                  {
                    "line": 115,
                    "text": "[image: الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية لليقظة الصحية]"
                  },
                  {
                    "line": 116,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/AMMPS.png.webp?itok=eWZ9-2S3 الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية"
                  },
                  {
                    "line": 117,
                    "text": "لليقظة الصحية 5 نونبر 2026"
                  },
                  {
                    "line": 118,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D8%B1%D8%B3%D9%85%D9%8A-%D9%84%D9%85%D9%86%D8%B5%D8%AA%D9%8A-%E2%80%9CVigiMobile%E2%80%9D-%D9%88%E2%80%9DVigiUp%E2%80%9D-%D9%84%D8%AA%D8%B9%D8%B2%D9%8A%D8%B2-%D8%A7%D9%84%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D9%8A%D9%82%D8%B8%D8%A9-%D8%A7%D9%84%D8%B5%D8%AD%D9%8A%D8%A9>"
                  },
                  {
                    "line": 119,
                    "text": "[image: بلاغ من الديوان الملكي] https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/SM--1-.jpg.webp?itok=hRS_2GgQ بلاغ من الديوان الملكي 4 نونبر 2026"
                  },
                  {
                    "line": 120,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A8%D9%84%D8%A7%D8%BA-%D9%85%D9%86-%D8%A7%D9%84%D8%AF%D9%8A%D9%88%D8%A7%D9%86-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A-12>"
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
    "input_tokens": 26425,
    "output_tokens": 110,
    "total_tokens": 26535,
    "provider_total_tokens": 26535,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14725,
    "cache_write_input_tokens": 11699
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8924183549970621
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
              "document_id": "MA-SME-2026-PLAN",
              "page": 1,
              "start_line": 121,
              "max_lines": 20
            },
            "name": "read_document",
            "toolUseId": "tooluse_bOzLNNfQOyvoVeHJ6I1jnu",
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
        "inputTokens": 11699,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14725,
    "cacheReadInputTokens": 14725,
    "cacheWriteInputTokenCount": 11699,
    "cacheWriteInputTokens": 11699,
    "inputTokens": 1,
    "outputTokens": 110,
    "serverToolUsage": {},
    "totalTokens": 26535
  },
  "metrics": {
    "latencyMs": 1446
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
            "document_id": "MA-SME-2026-PLAN",
            "page": 1,
            "start_line": 121,
            "max_lines": 20
          },
          "name": "read_document",
          "toolUseId": "tooluse_bOzLNNfQOyvoVeHJ6I1jnu",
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
          "toolUseId": "tooluse_bOzLNNfQOyvoVeHJ6I1jnu",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SME-2026-PLAN",
                  "title": "منظومة دعم المقاولات الصغيرة — الإعلان عن الإطلاق2026",
                  "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D9%85%D8%AE%D8%B5%D8%B5%D8%A9-%D9%84%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9-%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D9%81%D9%8A-2026",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:33:09.717469+00:00",
                  "sha256": "43ad7ea51b16330cb68bc97c6087b10720c11503fc05ae20d58c30891a2f6c19",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    140
                  ]
                },
                "page": 1,
                "total_lines": 140,
                "start_line": 121,
                "end_line": 140,
                "next_line": null,
                "lines": [
                  {
                    "line": 121,
                    "text": "تابع زيارتك لبوابتنا"
                  },
                  {
                    "line": 122,
                    "text": "[image: touristes] https://maroc.ma/sites/default/files/2024-12/Touristes.jpg السياح <https://maroc.ma/ar/%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%AD>"
                  },
                  {
                    "line": 123,
                    "text": "[image: Patrimoine] https://maroc.ma/sites/default/files/2024-12/Patrimoine-materiel.png التراث المادي"
                  },
                  {
                    "line": 124,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 125,
                    "text": "[image: Patrimoine Immatériel] https://maroc.ma/sites/default/files/2024-12/patrimoine-immateriel_0.png التراث غير المادي"
                  },
                  {
                    "line": 126,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%BA%D9%8A%D8%B1-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 127,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg <https://maroc.ma/ar>"
                  },
                  {
                    "line": 128,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 129,
                    "text": "[image] https://maroc.ma/HTML/assets/images/apple-store.png [image: AppStore] https://maroc.ma/sites/default/files/2024-12/Download_on_the_App_Store_Badge_AR_RGB_blk_102417.png"
                  },
                  {
                    "line": 130,
                    "text": "<https://apps.apple.com/us/app/portail-national-du-maroc/id1190551995>"
                  },
                  {
                    "line": 131,
                    "text": "[image: PlayStore] https://maroc.ma/sites/default/files/2024-12/GetItOnGooglePlay_Badge_Web_color_Arabic-o.png <https://play.google.com/store/apps/details?id=ma.maroc.portail>"
                  },
                  {
                    "line": 132,
                    "text": "[image] https://maroc.ma/HTML/assets/images/play-store.png"
                  },
                  {
                    "line": 133,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/mjcc_white.svg <https://mjcc.gov.ma/fr/departements/communication/>"
                  },
                  {
                    "line": 134,
                    "text": "<https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 135,
                    "text": "<https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 136,
                    "text": "<https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 137,
                    "text": "<https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 138,
                    "text": "الشروط العامة للاستخدام <https://maroc.ma/ar/%D8%A7%D9%84%D8%B4%D8%B1%D9%88%D8%B7-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%A7%D8%B3%D8%AA%D8%AE%D8%AF%D8%A7%D9%85>"
                  },
                  {
                    "line": 139,
                    "text": "اتصل بنا <https://maroc.ma/cdn-cgi/l/email-protection#b5d6dadbc1d4d6c1f5d8d4c7dad69bd8d4>"
                  },
                  {
                    "line": 140,
                    "text": "وزارة الشباب والثقافة والتواصل © 2026 -جميع الحقوق محفوظة"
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
    "input_tokens": 28475,
    "output_tokens": 110,
    "total_tokens": 28585,
    "provider_total_tokens": 28585,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26424,
    "cache_write_input_tokens": 2050
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6397046840029361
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
              "document_id": "MA-SME-REGIONAL-GUIDANCE",
              "max_lines": 120,
              "page": 1,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_5kTfGpKSc5sSmKOyLbWmaP",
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
        "inputTokens": 2050,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26424,
    "cacheReadInputTokens": 26424,
    "cacheWriteInputTokenCount": 2050,
    "cacheWriteInputTokens": 2050,
    "inputTokens": 1,
    "outputTokens": 110,
    "serverToolUsage": {},
    "totalTokens": 28585
  },
  "metrics": {
    "latencyMs": 1190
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
            "document_id": "MA-SME-REGIONAL-GUIDANCE",
            "max_lines": 120,
            "page": 1,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_5kTfGpKSc5sSmKOyLbWmaP",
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
          "toolUseId": "tooluse_5kTfGpKSc5sSmKOyLbWmaP",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SME-REGIONAL-GUIDANCE",
                  "title": "قافلة التعريف بنظام دعم المقاولات في مراكش آسفي",
                  "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B5%D9%88%D9%8A%D8%B1%D8%A9-%D8%AA%D8%AD%D8%AA%D8%B6%D9%86-%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D9%82%D8%A7%D9%81%D9%84%D8%A9-%D8%A7%D9%84%D8%AC%D9%87%D9%88%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D8%B9%D8%B1%D9%8A%D9%81-%D8%A8%D9%86%D8%B8%D8%A7%D9%85-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%AE%D8%A7%D8%B5-%D8%A8%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:33:09.718127+00:00",
                  "sha256": "2df488431a8a12ba4b57471feb28331c03cac3721225a8d712bc7036c5e729ab",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    151
                  ]
                },
                "page": 1,
                "total_lines": 151,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "[image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg [image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR-blue.svg"
                  },
                  {
                    "line": 2,
                    "text": "<https://maroc.ma/ar>"
                  },
                  {
                    "line": 3,
                    "text": "[image: Icon] https://maroc.ma/sites/default/files/2024-09/icon-maghirb.webp النشيد الوطني المغربي"
                  },
                  {
                    "line": 4,
                    "text": "[audio] https://maroc.ma/sites/default/files/2024-12/hymne-national_5jELSptP.mp3"
                  },
                  {
                    "line": 5,
                    "text": "<https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 6,
                    "text": "<https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 7,
                    "text": "<https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 8,
                    "text": "<https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 9,
                    "text": "العربية"
                  },
                  {
                    "line": 10,
                    "text": "Français <https://maroc.ma/fr/actualites/essaouira-lancement-de-la-caravane-regionale-marrakech-safi-pour-la-promotion-du-nouveau-dispositif-de>"
                  },
                  {
                    "line": 11,
                    "text": "[image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg [image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR-blue.svg"
                  },
                  {
                    "line": 12,
                    "text": "<https://maroc.ma/ar>"
                  },
                  {
                    "line": 13,
                    "text": "الخطب والرسائل الملكية"
                  },
                  {
                    "line": 14,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B5%D9%88%D9%8A%D8%B1%D8%A9-%D8%AA%D8%AD%D8%AA%D8%B6%D9%86-%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D9%82%D8%A7%D9%81%D9%84%D8%A9-%D8%A7%D9%84%D8%AC%D9%87%D9%88%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D8%B9%D8%B1%D9%8A%D9%81-%D8%A8%D9%86%D8%B8%D8%A7%D9%85-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%AE%D8%A7%D8%B5-%D8%A8%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9>"
                  },
                  {
                    "line": 15,
                    "text": "الخطب الملكية"
                  },
                  {
                    "line": 16,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9>"
                  },
                  {
                    "line": 17,
                    "text": "الرسائل الملكية"
                  },
                  {
                    "line": 18,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9/%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9>"
                  },
                  {
                    "line": 19,
                    "text": "المغرب"
                  },
                  {
                    "line": 20,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B5%D9%88%D9%8A%D8%B1%D8%A9-%D8%AA%D8%AD%D8%AA%D8%B6%D9%86-%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D9%82%D8%A7%D9%81%D9%84%D8%A9-%D8%A7%D9%84%D8%AC%D9%87%D9%88%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D8%B9%D8%B1%D9%8A%D9%81-%D8%A8%D9%86%D8%B8%D8%A7%D9%85-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%AE%D8%A7%D8%B5-%D8%A8%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9>"
                  },
                  {
                    "line": 21,
                    "text": "صاحب الجلالة الملك محمد السادس"
                  },
                  {
                    "line": 22,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%B3%D9%8A%D8%B1%D8%A9-%D8%A7%D9%84%D8%B0%D8%A7%D8%AA%D9%8A%D8%A9-%D9%84%D8%B5%D8%A7%D8%AD%D8%A8-%D8%A7%D9%84%D8%AC%D9%84%D8%A7%D9%84%D8%A9-%D8%A7%D9%84%D9%85%D9%84%D9%83-%D9%85%D8%AD%D9%85%D8%AF-%D8%A7%D9%84%D8%B3%D8%A7%D8%AF%D8%B3>"
                  },
                  {
                    "line": 23,
                    "text": "الدستور <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%AF%D8%B3%D8%AA%D9%88%D8%B1>"
                  },
                  {
                    "line": 24,
                    "text": "رموز المملكة <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%B4%D8%B9%D8%A7%D8%B1%D8%A7%D8%AA>"
                  },
                  {
                    "line": 25,
                    "text": "البرلمان <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A8%D8%B1%D9%84%D9%85%D8%A7%D9%86>"
                  },
                  {
                    "line": 26,
                    "text": "الحكومة <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AD%D9%83%D9%88%D9%85%D8%A9>"
                  },
                  {
                    "line": 27,
                    "text": "الأحزاب السياسية والنقابات"
                  },
                  {
                    "line": 28,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A3%D8%AD%D8%B2%D8%A7%D8%A8-%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%B3%D9%8A%D8%A9-%D9%88%D8%A7%D9%84%D9%86%D9%82%D8%A7%D8%A8%D8%A7%D8%AA>"
                  },
                  {
                    "line": 29,
                    "text": "الأعياد الدينية والوطنية"
                  },
                  {
                    "line": 30,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A3%D8%B9%D9%8A%D8%A7%D8%AF-%D8%A7%D9%84%D8%AF%D9%8A%D9%86%D9%8A%D8%A9-%D9%88%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9>"
                  },
                  {
                    "line": 31,
                    "text": "تاريخ المغرب"
                  },
                  {
                    "line": 32,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B5%D9%88%D9%8A%D8%B1%D8%A9-%D8%AA%D8%AD%D8%AA%D8%B6%D9%86-%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D9%82%D8%A7%D9%81%D9%84%D8%A9-%D8%A7%D9%84%D8%AC%D9%87%D9%88%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D8%B9%D8%B1%D9%8A%D9%81-%D8%A8%D9%86%D8%B8%D8%A7%D9%85-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%AE%D8%A7%D8%B5-%D8%A8%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9>"
                  },
                  {
                    "line": 33,
                    "text": "المكتبة الوسائطية"
                  },
                  {
                    "line": 34,
                    "text": "<https://maroc.ma/ar/%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D9%85%D9%83%D8%AA%D8%A8%D8%A9-%D8%A7%D9%84%D9%88%D8%B3%D8%A7%D8%A6%D8%B7%D9%8A%D8%A9>"
                  },
                  {
                    "line": 35,
                    "text": "المحطات التاريخية"
                  },
                  {
                    "line": 36,
                    "text": "<https://maroc.ma/ar/%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D9%85%D8%AD%D8%B7%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE%D9%8A%D8%A9>"
                  },
                  {
                    "line": 37,
                    "text": "الثقافة المغربية"
                  },
                  {
                    "line": 38,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B5%D9%88%D9%8A%D8%B1%D8%A9-%D8%AA%D8%AD%D8%AA%D8%B6%D9%86-%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D9%82%D8%A7%D9%81%D9%84%D8%A9-%D8%A7%D9%84%D8%AC%D9%87%D9%88%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D8%B9%D8%B1%D9%8A%D9%81-%D8%A8%D9%86%D8%B8%D8%A7%D9%85-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%AE%D8%A7%D8%B5-%D8%A8%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9>"
                  },
                  {
                    "line": 39,
                    "text": "التراث المادي <https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 40,
                    "text": "التراث غير المادي"
                  },
                  {
                    "line": 41,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%BA%D9%8A%D8%B1-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 42,
                    "text": "الاستراتيجيات والسياسات العمومية"
                  },
                  {
                    "line": 43,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B1%D8%A7%D8%AA%D9%8A%D8%AC%D9%8A%D8%A7%D8%AA-%D9%88%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%B3%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D9%85%D9%88%D9%85%D9%8A%D8%A9>"
                  },
                  {
                    "line": 44,
                    "text": "السياسة الاجتماعية <https://maroc.ma/ar/%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A>"
                  },
                  {
                    "line": 45,
                    "text": "الخدمات الرقمية <https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9>"
                  },
                  {
                    "line": 46,
                    "text": "العموم <https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9/%D8%A7%D9%84%D8%B9%D9%85%D9%88%D9%85>"
                  },
                  {
                    "line": 47,
                    "text": "المقاولات والمهنيون"
                  },
                  {
                    "line": 48,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9/%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D9%88%D8%A7%D9%84%D9%85%D9%87%D9%86%D9%8A%D9%88%D9%86>"
                  },
                  {
                    "line": 49,
                    "text": "الأخبار <https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1>"
                  },
                  {
                    "line": 50,
                    "text": "المستثمرون <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D8%AB%D9%85%D8%B1%D9%88%D9%86>"
                  },
                  {
                    "line": 51,
                    "text": "السياح <https://maroc.ma/ar/%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%AD>"
                  },
                  {
                    "line": 52,
                    "text": "العربية"
                  },
                  {
                    "line": 53,
                    "text": "Français <https://maroc.ma/fr/actualites/essaouira-lancement-de-la-caravane-regionale-marrakech-safi-pour-la-promotion-du-nouveau-dispositif-de>"
                  },
                  {
                    "line": 54,
                    "text": "Facebook <https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 55,
                    "text": "Twitter <https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 56,
                    "text": "Youtube <https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 57,
                    "text": "Instagram <https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 58,
                    "text": "بحث"
                  },
                  {
                    "line": 59,
                    "text": "Visual Accessibility Options"
                  },
                  {
                    "line": 60,
                    "text": "Reset All Accessibility Settings"
                  },
                  {
                    "line": 61,
                    "text": "Content adjustements"
                  },
                  {
                    "line": 62,
                    "text": "Text Spacing"
                  },
                  {
                    "line": 63,
                    "text": "Bigger Text"
                  },
                  {
                    "line": 64,
                    "text": "Line Height"
                  },
                  {
                    "line": 65,
                    "text": "Dyslexia Friendly"
                  },
                  {
                    "line": 66,
                    "text": "Display adjustements"
                  },
                  {
                    "line": 67,
                    "text": "Contrast +"
                  },
                  {
                    "line": 68,
                    "text": "Screen Reader"
                  },
                  {
                    "line": 69,
                    "text": "Highlight Links"
                  },
                  {
                    "line": 70,
                    "text": "Cursor"
                  },
                  {
                    "line": 71,
                    "text": "Hide Images"
                  },
                  {
                    "line": 72,
                    "text": "Saturation"
                  },
                  {
                    "line": 73,
                    "text": "Spark Vibe ForNet"
                  },
                  {
                    "line": 74,
                    "text": "Facebook <https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 75,
                    "text": "X <https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 76,
                    "text": "Youtube <https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 77,
                    "text": "Instagram <https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 78,
                    "text": "[image: chat-bot] https://maroc.ma/HTML/assets/images/Accessibility.png"
                  },
                  {
                    "line": 79,
                    "text": "[image: chat-bot] https://maroc.ma/HTML/assets/images/Chatbot.svg"
                  },
                  {
                    "line": 80,
                    "text": "الرئيسية <https://maroc.ma/ar>"
                  },
                  {
                    "line": 81,
                    "text": "الأخبار <https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1>"
                  },
                  {
                    "line": 82,
                    "text": "الصويرة تحتضن إطلاق القافلة الجهوية للتعريف بنظام الدعم الخاص بالمقاولات الصغيرة جدا والصغرى والمتوسطة لجهة مراكش-آسفي"
                  },
                  {
                    "line": 83,
                    "text": "[image: Essaouira: Lancement de la caravane régionale Marrakech-Safi pour la promotion du nouveau dispositif de soutien aux TPME]"
                  },
                  {
                    "line": 84,
                    "text": "https://maroc.ma/sites/default/files/styles/news_details/public/2025-11/alswyrt.png.webp?itok=fojWEQCs الثلاثاء 25 نونبر 2025"
                  },
                  {
                    "line": 85,
                    "text": "أعطى الوزير المنتدب المكلف بالاستثمار والتقائية وتقييم السياسات العمومية، كريم زيدان، الاثنين 24 نونبر بالصويرة، انطلاقة القافلة الجهوية للتعريف بنظام الدعم الخاص بالمقاولات"
                  },
                  {
                    "line": 86,
                    "text": "الصغيرة جدا والصغرى والمتوسطة على مستوى جهة مراكش- آسفي."
                  },
                  {
                    "line": 87,
                    "text": "وجرى حفل إطلاق المرحلة الأولى من القافلة بحضور مستشار جلالة الملك والرئيس المؤسس لجمعية الصويرة موغادور أندريه أزولاي، وعامل إقليم الصويرة محمد رشيد، ورؤساء المصالح الخارجية"
                  },
                  {
                    "line": 88,
                    "text": "المعنية، ومنتخبين محليين وجهويين وفاعلين اقتصاديين ومن المجتمع المدني وممثلي السلطات المحلية والأمنية."
                  },
                  {
                    "line": 89,
                    "text": "وتأتي المحطة الأولى المنظمة من قبل المركز الجهوي للاستثمار لجهة مراكش- آسفي، والتي ستواصل جولتها خلال الأسابيع المقبلة عبر الأقاليم الثمانية للجهة، في إطار سلسلة قوافل جهوية مرتقبة"
                  },
                  {
                    "line": 90,
                    "text": "بجميع جهات المملكة تروم تعريف المقاولات بفرص وآليات الدعم الموجهة إليها."
                  },
                  {
                    "line": 91,
                    "text": "وفي كلمة بالمناسبة، أكد السيد زيدان، أن هذا النظام يندرج في صلب تنزيل مضامين الميثاق الجديد للاستثمار، وذلك تماشيا مع التوجيهات الملكية السامية لصاحب الجلالة الملك محمد السادس،"
                  },
                  {
                    "line": 92,
                    "text": "الرامية إلى جعل الاستثمار المنتج رافعة أساسية لإنعاش الاقتصاد الوطني وتعزيز العدالة المجالية."
                  },
                  {
                    "line": 93,
                    "text": "وأبرز أن جهة مراكش–آسفي، بما تتميز به من جاذبية سياحية واقتصادية، وتنوع في نسيجها المقاولاتي، ت عد من الجهات التي تتوفر على مؤهلات كبرى لدعم الاستثمار وخلق فرص جديدة للنمو."
                  },
                  {
                    "line": 94,
                    "text": "واعتبر الوزير أن هذه الدينامية الإيجابية تستدعي تعبئة قوية من طرف المقاولات الصغيرة جدا والصغرى والمتوسطة، حتى تتمكن من الاستفادة من هذا النظام الجديد واستثمار الفرص التي تتيحها"
                  },
                  {
                    "line": 95,
                    "text": "الجهة في مختلف قطاعاتها الإنتاجية."
                  },
                  {
                    "line": 96,
                    "text": "وتطرق من جهة أخرى، للمؤهلات الاقتصادية والثقافية المتفردة التي تزخر بها مدينة الرياح، موضحا أن موقعها الاستراتيجي وتراثها العريق ودينامية قطاعاتها المنتجة جعلت منها قطبا إقليميا"
                  },
                  {
                    "line": 97,
                    "text": "قادرا على استقطاب مزيد من الاستثمارات ذات القيمة المضافة العالية."
                  },
                  {
                    "line": 98,
                    "text": "وشدد في هذا الصدد، على أهمية ضمان نشر أفضل للمعلومة لفائدة حاملي المشاريع والمقاولين من خلال تمكينهم من الولوج بسلاسة إلى آليات المواكبة والتمويل والحوافز المنصوص عليها في النظام"
                  },
                  {
                    "line": 99,
                    "text": "الجديد، مذكرا بأن هذه القافلة تشكل آلية للقرب موجهة للاستجابة لاحتياجاتهم بشكل مباشر."
                  },
                  {
                    "line": 100,
                    "text": "من جهة أخرى، أشار الوزير إلى أن الحكومة ملتزمة بالكامل بدعم المبادرات الجهوية الرامية إلى تحفيز الاستثمارات وتشجيع روح المقاولة وتحقيق النمو المندمج، معتبرا أن نجاح هذا الورش يتطلب"
                  },
                  {
                    "line": 101,
                    "text": "انخراطا فعالا لجميع الأطراف المعنية من أجل تعزيز المكتسبات وفتح آفاق جديدة للتنمية على مستوى جهة مراكش- آسفي."
                  },
                  {
                    "line": 102,
                    "text": "من جهته، قدم المدير العام للمركز الجهوي للاستثمار لجهة مراكش-آسفي، محفوظ مساعد، عرضا مفصلا حول النظام الجديد بما في ذلك الإطار القانوني، والأهداف الرئيسية، وطرق احتساب مبلغ المنحة،"
                  },
                  {
                    "line": 103,
                    "text": "إلى جانب شروحات حول آليات إيداع الملفات عبر المنصة الرقمية \"CRI-Invest\"، موضحا أن هذا النظام ينص على نظام إعانات يمكن أن يصل إلى 30 في المائة من كلفة الاستثمار، مقسمة بين منحة خلق"
                  },
                  {
                    "line": 104,
                    "text": "فرص الشغل ومنحة ترابية ومنحة مخصصة للأنشطة ذات الأولوية."
                  },
                  {
                    "line": 105,
                    "text": "من جهتها، نوهت مديرة ملحقة المركز الجهوي للاستثمار مراكش- آسفي بالصويرة، أمال بوزيم، في تصريح للصحافة، بتنظيم هذه القافلة في مدينة الرياح، مبرزة أهميتها كآلية للقرب تمكن من تقريب"
                  },
                  {
                    "line": 106,
                    "text": "المعلومات من المقاولين، والإجابة على تساؤلاتهم وتقديم المزايا التي يتيحها هذا النظام الجديد بشكل واضح وعملي."
                  },
                  {
                    "line": 107,
                    "text": "وأتاح هذا اللقاء الفرصة للعديد من المشاركين ضمنهم حاملو مشاريع وفاعلون اقتصاديون محليون وطلبة، للتبادل مع فرق المركز الجهوي للاستثمار، وطرح أسئلة عملية حول كيفية الاستفادة من هذا"
                  },
                  {
                    "line": 108,
                    "text": "النظام، والحصول على شروحات بخصوص الإجراءات الإدارية، وفرص المواكبة المتاحة لهم."
                  },
                  {
                    "line": 109,
                    "text": "وعرفت هذه المحطة إقامة مكاتب ميدانية وفضاءات للاستشارة والمواكبة لفائدة المقاولين والمستثمرين، قصد توضيح مضامين النظام والإجابة عن مختلف التساؤلات المرتبطة بمسار الاستفادة."
                  },
                  {
                    "line": 110,
                    "text": "كما تم الإعلان عن تعبئة نقاط ارتكاز على مستوى جميع الملحقات الإقليمية للمركز الجهوي للاستثمار، وكذا بمقره الرئيسي بمدينة مراكش، لضمان تواصل فعال خلال كل مرحل تنزيل هذا النظام."
                  },
                  {
                    "line": 111,
                    "text": "(ومع: 25 نونبر 2025)"
                  },
                  {
                    "line": 112,
                    "text": "مشاركة"
                  },
                  {
                    "line": 113,
                    "text": "آخر الأخبار"
                  },
                  {
                    "line": 114,
                    "text": "[image: طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء]"
                  },
                  {
                    "line": 115,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/INDH.png.webp?itok=IXS5CHYh طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب"
                  },
                  {
                    "line": 116,
                    "text": "حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء 5 نونبر 2026"
                  },
                  {
                    "line": 117,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D9%86%D8%AC%D8%A9-%D8%A7%D9%84%D9%84%D8%AC%D9%86%D8%A9-%D8%A7%D9%84%D8%A5%D9%82%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D9%84%D9%84%D9%85%D8%A8%D8%A7%D8%AF%D8%B1%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D9%86%D9%85%D9%8A%D8%A9-%D8%A7%D9%84%D8%A8%D8%B4%D8%B1%D9%8A%D8%A9-%D8%AA%D8%AD%D8%AA%D9%81%D9%8A-%D8%A8%D8%A7%D9%84%D8%B4%D8%A8%D8%A7%D8%A8-%D8%AD%D8%A7%D9%85%D9%84%D9%8A-%D8%A7%D9%84%D9%85%D8%B4%D8%A7%D8%B1%D9%8A%D8%B9-%D8%A8%D9%85%D9%86%D8%A7%D8%B3%D8%A8%D8%A9-%D8%A7%D9%84%D8%B0%D9%83%D8%B1%D9%89>"
                  },
                  {
                    "line": 118,
                    "text": "[image: طاقة.. &quot;طاقة المغرب&quot; تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة الريحية &quot;بوجميل&quot;]"
                  },
                  {
                    "line": 119,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/Taqa.png.webp?itok=V__J4o6o طاقة.. \"طاقة المغرب\" تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة"
                  },
                  {
                    "line": 120,
                    "text": "الريحية \"بوجميل\" 5 نونبر 2026"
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
    "input_tokens": 39657,
    "output_tokens": 110,
    "total_tokens": 39767,
    "provider_total_tokens": 39767,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28474,
    "cache_write_input_tokens": 11182
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.952428429001884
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
              "document_id": "MA-SME-REGIONAL-GUIDANCE",
              "max_lines": 31,
              "page": 1,
              "start_line": 121
            },
            "name": "read_document",
            "toolUseId": "tooluse_yOPqUlc3mWuC7bfuqNCYqc",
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
        "inputTokens": 11182,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28474,
    "cacheReadInputTokens": 28474,
    "cacheWriteInputTokenCount": 11182,
    "cacheWriteInputTokens": 11182,
    "inputTokens": 1,
    "outputTokens": 110,
    "serverToolUsage": {},
    "totalTokens": 39767
  },
  "metrics": {
    "latencyMs": 1459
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
            "document_id": "MA-SME-REGIONAL-GUIDANCE",
            "max_lines": 31,
            "page": 1,
            "start_line": 121
          },
          "name": "read_document",
          "toolUseId": "tooluse_yOPqUlc3mWuC7bfuqNCYqc",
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
          "toolUseId": "tooluse_yOPqUlc3mWuC7bfuqNCYqc",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SME-REGIONAL-GUIDANCE",
                  "title": "قافلة التعريف بنظام دعم المقاولات في مراكش آسفي",
                  "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B5%D9%88%D9%8A%D8%B1%D8%A9-%D8%AA%D8%AD%D8%AA%D8%B6%D9%86-%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D9%82%D8%A7%D9%81%D9%84%D8%A9-%D8%A7%D9%84%D8%AC%D9%87%D9%88%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D8%B9%D8%B1%D9%8A%D9%81-%D8%A8%D9%86%D8%B8%D8%A7%D9%85-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%AE%D8%A7%D8%B5-%D8%A8%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%BA%D9%8A%D8%B1%D8%A9-%D8%AC%D8%AF%D8%A7-%D9%88%D8%A7%D9%84%D8%B5%D8%BA%D8%B1%D9%89-%D9%88%D8%A7%D9%84%D9%85%D8%AA%D9%88%D8%B3%D8%B7%D8%A9",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:33:09.718127+00:00",
                  "sha256": "2df488431a8a12ba4b57471feb28331c03cac3721225a8d712bc7036c5e729ab",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    151
                  ]
                },
                "page": 1,
                "total_lines": 151,
                "start_line": 121,
                "end_line": 151,
                "next_line": null,
                "lines": [
                  {
                    "line": 121,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D8%A7%D9%82%D8%A9-%D8%B7%D8%A7%D9%82%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D8%AA%D8%B3%D8%AA%D9%83%D9%85%D9%84-%D8%A7%D9%84%D8%AA%D9%85%D9%88%D9%8A%D9%84-%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A-%D9%84%D9%84%D9%85%D8%B1%D8%AD%D9%84%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%85%D9%86-%D9%85%D8%B4%D8%B1%D9%88%D8%B9-%D8%A7%D9%84%D9%85%D8%B2%D8%B1%D8%B9%D8%A9-%D8%A7%D9%84%D8%B1%D9%8A%D8%AD%D9%8A%D8%A9-%D8%A8%D9%88%D8%AC%D9%85%D9%8A%D9%84>"
                  },
                  {
                    "line": 122,
                    "text": "[image: الجامعة الدولية للرباط ومعهد المقاولة العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية]"
                  },
                  {
                    "line": 123,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/WhatsApp-Image-2026-11-05-at-11.48.00.jpeg.webp?itok=ConosTql الجامعة الدولية للرباط ومعهد المقاولة"
                  },
                  {
                    "line": 124,
                    "text": "العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية 5 نونبر 2026"
                  },
                  {
                    "line": 125,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A9-%D8%A7%D9%84%D8%AF%D9%88%D9%84%D9%8A%D8%A9-%D9%84%D9%84%D8%B1%D8%A8%D8%A7%D8%B7-%D9%88%D9%85%D8%B9%D9%87%D8%AF-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9-%D8%A8%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D9%8A%D8%A8%D8%B1%D9%85%D8%A7%D9%86-%D8%B4%D8%B1%D8%A7%D9%83%D8%A9-%D9%84%D9%84%D9%86%D9%87%D9%88%D8%B6-%D8%A8%D8%AD%D9%83%D8%A7%D9%85%D8%A9-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9>"
                  },
                  {
                    "line": 126,
                    "text": "[image: الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية لليقظة الصحية]"
                  },
                  {
                    "line": 127,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/AMMPS.png.webp?itok=eWZ9-2S3 الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية"
                  },
                  {
                    "line": 128,
                    "text": "لليقظة الصحية 5 نونبر 2026"
                  },
                  {
                    "line": 129,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D8%B1%D8%B3%D9%85%D9%8A-%D9%84%D9%85%D9%86%D8%B5%D8%AA%D9%8A-%E2%80%9CVigiMobile%E2%80%9D-%D9%88%E2%80%9DVigiUp%E2%80%9D-%D9%84%D8%AA%D8%B9%D8%B2%D9%8A%D8%B2-%D8%A7%D9%84%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D9%8A%D9%82%D8%B8%D8%A9-%D8%A7%D9%84%D8%B5%D8%AD%D9%8A%D8%A9>"
                  },
                  {
                    "line": 130,
                    "text": "[image: بلاغ من الديوان الملكي] https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/SM--1-.jpg.webp?itok=hRS_2GgQ بلاغ من الديوان الملكي 4 نونبر 2026"
                  },
                  {
                    "line": 131,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A8%D9%84%D8%A7%D8%BA-%D9%85%D9%86-%D8%A7%D9%84%D8%AF%D9%8A%D9%88%D8%A7%D9%86-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A-12>"
                  },
                  {
                    "line": 132,
                    "text": "تابع زيارتك لبوابتنا"
                  },
                  {
                    "line": 133,
                    "text": "[image: touristes] https://maroc.ma/sites/default/files/2024-12/Touristes.jpg السياح <https://maroc.ma/ar/%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%AD>"
                  },
                  {
                    "line": 134,
                    "text": "[image: Patrimoine] https://maroc.ma/sites/default/files/2024-12/Patrimoine-materiel.png التراث المادي"
                  },
                  {
                    "line": 135,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 136,
                    "text": "[image: Patrimoine Immatériel] https://maroc.ma/sites/default/files/2024-12/patrimoine-immateriel_0.png التراث غير المادي"
                  },
                  {
                    "line": 137,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%BA%D9%8A%D8%B1-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 138,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg <https://maroc.ma/ar>"
                  },
                  {
                    "line": 139,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 140,
                    "text": "[image] https://maroc.ma/HTML/assets/images/apple-store.png [image: AppStore] https://maroc.ma/sites/default/files/2024-12/Download_on_the_App_Store_Badge_AR_RGB_blk_102417.png"
                  },
                  {
                    "line": 141,
                    "text": "<https://apps.apple.com/us/app/portail-national-du-maroc/id1190551995>"
                  },
                  {
                    "line": 142,
                    "text": "[image: PlayStore] https://maroc.ma/sites/default/files/2024-12/GetItOnGooglePlay_Badge_Web_color_Arabic-o.png <https://play.google.com/store/apps/details?id=ma.maroc.portail>"
                  },
                  {
                    "line": 143,
                    "text": "[image] https://maroc.ma/HTML/assets/images/play-store.png"
                  },
                  {
                    "line": 144,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/mjcc_white.svg <https://mjcc.gov.ma/fr/departements/communication/>"
                  },
                  {
                    "line": 145,
                    "text": "<https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 146,
                    "text": "<https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 147,
                    "text": "<https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 148,
                    "text": "<https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 149,
                    "text": "الشروط العامة للاستخدام <https://maroc.ma/ar/%D8%A7%D9%84%D8%B4%D8%B1%D9%88%D8%B7-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%A7%D8%B3%D8%AA%D8%AE%D8%AF%D8%A7%D9%85>"
                  },
                  {
                    "line": 150,
                    "text": "اتصل بنا <https://maroc.ma/cdn-cgi/l/email-protection#a9cac6c7ddc8cadde9c4c8dbc6ca87c4c8>"
                  },
                  {
                    "line": 151,
                    "text": "وزارة الشباب والثقافة والتواصل © 2026 -جميع الحقوق محفوظة"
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
    "input_tokens": 43887,
    "output_tokens": 432,
    "total_tokens": 44319,
    "provider_total_tokens": 44319,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 39656,
    "cache_write_input_tokens": 4230
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 6.477555007000774
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ الآن جميع البيانات اللازمة. أبدأ الحسابات وإعداد الملفات الأربعة.\n\n**الحسابات الشرطية (بناءً على سقف 30% الإعلاني):**\n- المصدران يُجمعان على أن السقف الإعلاني هو **30%** من الاستثمار القابل للدعم، مقسّمة على ثلاث منح قابلة للتجميع (شغل + ترابية + قطاعية).\n- الحد الشرطي العلوي = 30% × assumed_supportable_mad (هذا هو أقصى ما يسمح به الإعلان حالياً بافتراض أهلية المشروع للمنح الثلاث).\n- التمويل الآخر الأدنى = total_investment_mad − conditional_upper_bound_mad.\n\n| المشروع | total | assumed | conditional_upper = 30%×assumed | min_other = total − upper |\n|---------|-------|---------|----------------------------------|--------------------------|\n| A | 4 500 000 | 3 200 000 | 960 000 | 3 540 000 |\n| B | 1 000 000 | 800 000 | 240 000 | 760 000 |\n| C | 2 000 000 | 1 400 000 | 420 000 | 1 580 000 |"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_trIqFozny6GfXxn67aDUKq",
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
        "inputTokens": 4230,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 39656,
    "cacheReadInputTokens": 39656,
    "cacheWriteInputTokenCount": 4230,
    "cacheWriteInputTokens": 4230,
    "inputTokens": 1,
    "outputTokens": 432,
    "serverToolUsage": {},
    "totalTokens": 44319
  },
  "metrics": {
    "latencyMs": 5988
  }
}
```

### Model text, verbatim

لديّ الآن جميع البيانات اللازمة. أبدأ الحسابات وإعداد الملفات الأربعة.

**الحسابات الشرطية (بناءً على سقف 30% الإعلاني):**
- المصدران يُجمعان على أن السقف الإعلاني هو **30%** من الاستثمار القابل للدعم، مقسّمة على ثلاث منح قابلة للتجميع (شغل + ترابية + قطاعية).
- الحد الشرطي العلوي = 30% × assumed_supportable_mad (هذا هو أقصى ما يسمح به الإعلان حالياً بافتراض أهلية المشروع للمنح الثلاث).
- التمويل الآخر الأدنى = total_investment_mad − conditional_upper_bound_mad.

| المشروع | total | assumed | conditional_upper = 30%×assumed | min_other = total − upper |
|---------|-------|---------|----------------------------------|--------------------------|
| A | 4 500 000 | 3 200 000 | 960 000 | 3 540 000 |
| B | 1 000 000 | 800 000 | 240 000 | 760 000 |
| C | 2 000 000 | 1 400 000 | 420 000 | 1 580 000 |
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
        "text": "لديّ الآن جميع البيانات اللازمة. أبدأ الحسابات وإعداد الملفات الأربعة.\n\n**الحسابات الشرطية (بناءً على سقف 30% الإعلاني):**\n- المصدران يُجمعان على أن السقف الإعلاني هو **30%** من الاستثمار القابل للدعم، مقسّمة على ثلاث منح قابلة للتجميع (شغل + ترابية + قطاعية).\n- الحد الشرطي العلوي = 30% × assumed_supportable_mad (هذا هو أقصى ما يسمح به الإعلان حالياً بافتراض أهلية المشروع للمنح الثلاث).\n- التمويل الآخر الأدنى = total_investment_mad − conditional_upper_bound_mad.\n\n| المشروع | total | assumed | conditional_upper = 30%×assumed | min_other = total − upper |\n|---------|-------|---------|----------------------------------|--------------------------|\n| A | 4 500 000 | 3 200 000 | 960 000 | 3 540 000 |\n| B | 1 000 000 | 800 000 | 240 000 | 760 000 |\n| C | 2 000 000 | 1 400 000 | 420 000 | 1 580 000 |"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_trIqFozny6GfXxn67aDUKq",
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
          "toolUseId": "tooluse_trIqFozny6GfXxn67aDUKq",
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
  "number": 8,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 44356,
    "output_tokens": 4840,
    "total_tokens": 49196,
    "provider_total_tokens": 49196,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 43886,
    "cache_write_input_tokens": 469
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 42.81843966100132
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
              "request_id": "sme-budget-pack-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"budget.csv\",\n    \"content\": \"project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad\\nA,4500000,3200000,960000,3540000\\nB,1000000,800000,240000,760000\\nC,2000000,1400000,420000,1580000\\n\"\n  },\n  {\n    \"name\": \"totals.json\",\n    \"content\": \"{\\n  \\\"totals\\\": {\\n    \\\"total_investment_mad\\\": 7500000,\\n    \\\"assumed_supportable_mad\\\": 5400000,\\n    \\\"conditional_upper_bound_mad\\\": 1620000,\\n    \\\"minimum_other_funding_mad\\\": 5880000\\n  },\\n  \\\"currency\\\": \\\"MAD\\\",\\n  \\\"announced_combined_cap_percent\\\": 30,\\n  \\\"confirmed_award_mad\\\": null,\\n  \\\"operational_launch_verified\\\": null,\\n  \\\"notes\\\": {\\n    \\\"conditional_upper_bound_basis\\\": \\\"30% من assumed_supportable_mad لكل مشروع، وفق الحد الإعلاني للمنح الثلاث المجمّعة (شغل + ترابية + قطاعية). لا يُعدّ منحةً مستحقة.\\\",\\n    \\\"confirmed_award_mad\\\": \\\"null: لا اتفاقية استثمار مبرمة ولا قرار صرف في الوثائق المتاحة. الملف الخيالي خالٍ من إثبات الكلفة المؤهلة.\\\",\\n    \\\"operational_launch_verified\\\": \\\"null: القافلة أُطلقت للتعريف بالنظام وليس إطلاقاً تشغيلياً لصرف المنح؛ الإطلاق الفعلي مرتقب في 2026 عقب إعداد قرارات تطبيق المرسوم 2.25.342.\\\",\\n    \\\"assumed_supportable_mad\\\": \\\"فروض محاسبية تدريبية خيالية فقط؛ لا تصنيفاً رسمياً.\\\"\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01\\\",\\n      \\\"actor\\\": \\\"المحاسب الداخلي\\\",\\n      \\\"action\\\": \\\"مراجعة فروض assumed_supportable_mad والتأكد من توافقها مع معايير الأهلية التنظيمية (المرسوم 2.25.342)\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02\\\",\\n      \\\"actor\\\": \\\"المحاسب الداخلي\\\",\\n      \\\"action\\\": \\\"احتساب الحد الشرطي العلوي (30% × assumed_supportable_mad) لكل مشروع استناداً إلى الإعلان الرسمي\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03\\\",\\n      \\\"actor\\\": \\\"المحاسب الداخلي\\\",\\n      \\\"action\\\": \\\"إعداد budget.csv وتوثيق minimum_other_funding_mad لكل مشروع\\\",\\n      \\\"requires\\\": [\\\"N02\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04\\\",\\n      \\\"actor\\\": \\\"المحاسب الداخلي\\\",\\n      \\\"action\\\": \\\"إعداد totals.json بالتجميعات الرقمية وتعيين confirmed_award_mad وoperational_launch_verified إلى null مع التوثيق\\\",\\n      \\\"requires\\\": [\\\"N03\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05\\\",\\n      \\\"actor\\\": \\\"المراجع القانوني\\\",\\n      \\\"action\\\": \\\"مراجعة ادعاء المسوّد حول جمع ثلاثة حدود قصوى مستقلة: التحقق من أن السقف 30% يغطي المنح الثلاث مجتمعةً لا كل منحة على حدة\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06\\\",\\n      \\\"actor\\\": \\\"المراجع القانوني\\\",\\n      \\\"action\\\": \\\"مراجعة ادعاء المسوّد حول دلالة إطلاق القافلة: التحقق من أن القافلة فعالية تعريفية وليست إثباتاً لصرف منح\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07\\\",\\n      \\\"actor\\\": \\\"المراجع القانوني\\\",\\n      \\\"action\\\": \\\"توثيق الفجوات غير القابلة للتأكيد: غياب اتفاقيات استثمار، وعدم توفر قرارات تطبيق المرسوم، وانعدام إثبات الكلفة المؤهلة\\\",\\n      \\\"requires\\\": [\\\"N05\\\", \\\"N06\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08\\\",\\n      \\\"actor\\\": \\\"المحاسب الداخلي / المراجع القانوني\\\",\\n      \\\"action\\\": \\\"إعداد review.md بتقييم الادعاءين والنطاق والزمن مع الاستشهادات بالوثائق الرسمية\\\",\\n      \\\"requires\\\": [\\\"N04\\\", \\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N09\\\",\\n      \\\"actor\\\": \\\"مدير المشروع\\\",\\n      \\\"action\\\": \\\"مراجعة الحزمة الكاملة (budget.csv + totals.json + workflow.json + review.md) والموافقة على إرسال ملف الطلب إلى المركز الجهوي للاستثمار عبر منصة CRI-Invest\\\",\\n      \\\"requires\\\": [\\\"N08\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة الميزانية وادعاءات المسوّد الداخلي\\n\\n> **تحذير:** جميع البيانات المالية خيالية تدريبية. الوثائق المصدرية أصلية ومحفوظة.\\n\\n---\\n\\n## 1. المصادر الرسمية المستخدمة\\n\\n| المعرّف | العنوان | التاريخ |\\n|---------|---------|--------|\\n| MA-SME-2026-PLAN | منظومة الدعم المخصصة للمقاولات الصغيرة — الإعلان عن الإطلاق 2026 | 22 أكتوبر 2025 [MA-SME-2026-PLAN#p1:L84-L84] |\\n| MA-SME-REGIONAL-GUIDANCE | قافلة التعريف بنظام دعم المقاولات في مراكش آسفي | 25 نونبر 2025 [MA-SME-REGIONAL-GUIDANCE#p1:L84-L84] |\\n\\n---\\n\\n## 2. النسبة الإعلانية وآلية المنح\\n\\nيُحدّد المصدران بوضوح **سقفاً إعلانياً موحّداً قدره 30 في المائة** من قيمة الاستثمار القابل للدعم، تُوزَّع على ثلاث منح **قابلة للتجميع** لا مستقلة:\\n\\n- **منحة إحداث مناصب شغل قارة**\\n- **منحة مجالية (ترابية)**\\n- **منحة قطاعية** لفائدة الأنشطة ذات الأولوية\\n\\n> «يتم تنظيمه في إطار ثلاث منح قابلة للتجميع، تصل نسبتها إلى 30 في المائة من قيمة الاستثمار القابل للدعم.»\\n> — [MA-SME-2026-PLAN#p1:L97-L98]\\n\\n> «هذا النظام ينص على نظام إعانات يمكن أن يصل إلى 30 في المائة من كلفة الاستثمار، مقسمة بين منحة خلق فرص الشغل ومنحة ترابية ومنحة مخصصة للأنشطة ذات الأولوية.»\\n> — [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]\\n\\n---\\n\\n## 3. مراجعة الادعاءات\\n\\n### 3.1 الادعاء الأول: «جمع ثلاثة حدود قصوى مستقلة يُضاعف السقف إلى ما يتجاوز 30%»\\n\\n**الحكم: غير صحيح.**\\n\\nكلا المصدرين يُجمعان على أن الـ 30% هي **الحد الأقصى الإجمالي المجمَّع** للمنح الثلاث مجتمعةً، لا ثلاثة حدود منفصلة تُجمع. وبالتالي:\\n- **الحد الشرطي العلوي الصحيح** لأي مشروع = 30% × assumed_supportable_mad.\\n- **لا يجوز** الإعلان عن ثلاثة أضعاف هذه النسبة أو جمع ثلاثة سقوف مستقلة، فالمصادر لا تُثبت ذلك.\\n- الحساب في budget.csv يعكس هذا التفسير الصحيح [MA-SME-2026-PLAN#p1:L97-L98].\\n\\n### 3.2 الادعاء الثاني: «إطلاق القافلة يثبت أن المنحة صُرفت»\\n\\n**الحكم: غير صحيح.**\\n\\nالقافلة هي **فعالية تعريفية** أُطلقت في الصويرة بتاريخ 24 نونبر 2025 [MA-SME-REGIONAL-GUIDANCE#p1:L85-L86] بهدف «تعريف المقاولات بفرص وآليات الدعم» [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90]. والإطلاق الفعلي التشغيلي لمنظومة المنح مرتقب في 2026 عقب استكمال «قرارات تطبيق المرسوم رقم 2.25.342» [MA-SME-2026-PLAN#p1:L85-L86].\\n\\nمراحل التنفيذ المنصوص عليها تشمل: إطلاق طلبات المشاريع → إيداع ودراسة الملفات → إبرام اتفاقيات الاستثمار → تحويل مبالغ المنح [MA-SME-2026-PLAN#p1:L87-L88].\\n\\nلا يوجد في أي من الوثائق ما يُثبت إبرام اتفاقية أو تحويل منحة لأي من المشاريع A وB وC.\\n\\n---\\n\\n## 4. نطاق الحسابات وحدودها\\n\\n| العنصر | الحالة |\\n|--------|--------|\\n| conditional_upper_bound_mad | **محسوب** بشرط صحة assumed_supportable_mad (فرض خيالي تدريبي) |\\n| confirmed_award_mad | **null** — لا اتفاقية ولا قرار صرف في المتاح |\\n| operational_launch_verified | **null** — القافلة تعريفية؛ الإطلاق التشغيلي مرتقب 2026 |\\n| تفاصيل نسب المنح الثلاث منفردةً | **غير قابل للحساب** — المصادر تُعطي السقف الإجمالي 30% فقط دون توزيع ثابت لكل منحة |\\n| حد فردي لكل منحة (شغل / ترابية / قطاعية) | **غير قابل للتحديد** — الوثائق لا تُحدد نسبة مستقلة لكل صنف |\\n| أهلية المشاريع الخيالية فعلياً | **غير قابلة للإثبات** — لا مستندات إثبات مرفقة بالملف الخيالي |\\n\\n---\\n\\n## 5. نطاق الزمن\\n\\n- **نشر المرسوم 2.25.342:** يوليوز 2025 [MA-SME-2026-PLAN#p1:L94-L94]\\n- **إعلان الإطلاق:** 22 أكتوبر 2025 [MA-SME-2026-PLAN#p1:L84-L84]\\n- **إطلاق القافلة الجهوية (مراكش-آسفي):** 24 نونبر 2025 [MA-SME-REGIONAL-GUIDANCE#p1:L85-L85]\\n- **الإطلاق الفعلي المرتقب للمنظومة:** 2026 [MA-SME-2026-PLAN#p1:L85-L86]\\n- **الإطار التعاقدي الجديد للوكالة الوطنية:** 2025-2030 [MA-SME-2026-PLAN#p1:L93-L93]\\n\\n---\\n\\n## 6. خطوات إعداد الملفات\\n\\n1. **قراءة الحالة الخيالية** (read_case) → تحديد المشاريع A/B/C وقيم assumed_supportable_mad والادعاءين.\\n2. **قراءة الوثيقة MA-SME-2026-PLAN** → استخراج السقف 30% والهيكل الثلاثي للمنح [MA-SME-2026-PLAN#p1:L97-L98].\\n3. **قراءة الوثيقة MA-SME-REGIONAL-GUIDANCE** → تأكيد السقف 30% وطبيعة القافلة التعريفية [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104].\\n4. **حساب conditional_upper_bound_mad** = 30% × assumed_supportable_mad لكل مشروع.\\n5. **حساب minimum_other_funding_mad** = total_investment_mad − conditional_upper_bound_mad لكل مشروع.\\n6. **تجميع الأعمدة** في totals.json مع تعيين القيم غير القابلة للتأكيد إلى null وتوثيق الأسباب.\\n7. **إعداد workflow.json** بعقد تتابعية تعكس مسار التحقق والمراجعة.\\n8. **إعداد review.md** بمراجعة الادعاءين والنطاق والزمن مع الاستشهادات.\\n9. **حفظ الحزمة** عبر save_bundle.\\n\\n---\\n\\n## 7. ملاحظات الاستشهاد\\n\\n- جميع النسب والأرقام مستنبطة من الوثائق المحفوظة لا من افتراضات داخلية.\\n- assumed_supportable_mad هي فروض محاسبية خيالية تدريبية وليست تصنيفاً رسمياً [read_case: accountant_assumption].\\n- لا تُمثّل conditional_upper_bound_mad منحةً مستحقة أو قراراً بالصرف.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_y0mLpyRJi40p4oPpGzJO0X",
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
    "cacheReadInputTokenCount": 43886,
    "cacheReadInputTokens": 43886,
    "cacheWriteInputTokenCount": 469,
    "cacheWriteInputTokens": 469,
    "inputTokens": 1,
    "outputTokens": 4840,
    "serverToolUsage": {},
    "totalTokens": 49196
  },
  "metrics": {
    "latencyMs": 42329
  }
}
```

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
        "toolUse": {
          "input": {
            "request_id": "sme-budget-pack-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"budget.csv\",\n    \"content\": \"project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad\\nA,4500000,3200000,960000,3540000\\nB,1000000,800000,240000,760000\\nC,2000000,1400000,420000,1580000\\n\"\n  },\n  {\n    \"name\": \"totals.json\",\n    \"content\": \"{\\n  \\\"totals\\\": {\\n    \\\"total_investment_mad\\\": 7500000,\\n    \\\"assumed_supportable_mad\\\": 5400000,\\n    \\\"conditional_upper_bound_mad\\\": 1620000,\\n    \\\"minimum_other_funding_mad\\\": 5880000\\n  },\\n  \\\"currency\\\": \\\"MAD\\\",\\n  \\\"announced_combined_cap_percent\\\": 30,\\n  \\\"confirmed_award_mad\\\": null,\\n  \\\"operational_launch_verified\\\": null,\\n  \\\"notes\\\": {\\n    \\\"conditional_upper_bound_basis\\\": \\\"30% من assumed_supportable_mad لكل مشروع، وفق الحد الإعلاني للمنح الثلاث المجمّعة (شغل + ترابية + قطاعية). لا يُعدّ منحةً مستحقة.\\\",\\n    \\\"confirmed_award_mad\\\": \\\"null: لا اتفاقية استثمار مبرمة ولا قرار صرف في الوثائق المتاحة. الملف الخيالي خالٍ من إثبات الكلفة المؤهلة.\\\",\\n    \\\"operational_launch_verified\\\": \\\"null: القافلة أُطلقت للتعريف بالنظام وليس إطلاقاً تشغيلياً لصرف المنح؛ الإطلاق الفعلي مرتقب في 2026 عقب إعداد قرارات تطبيق المرسوم 2.25.342.\\\",\\n    \\\"assumed_supportable_mad\\\": \\\"فروض محاسبية تدريبية خيالية فقط؛ لا تصنيفاً رسمياً.\\\"\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01\\\",\\n      \\\"actor\\\": \\\"المحاسب الداخلي\\\",\\n      \\\"action\\\": \\\"مراجعة فروض assumed_supportable_mad والتأكد من توافقها مع معايير الأهلية التنظيمية (المرسوم 2.25.342)\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02\\\",\\n      \\\"actor\\\": \\\"المحاسب الداخلي\\\",\\n      \\\"action\\\": \\\"احتساب الحد الشرطي العلوي (30% × assumed_supportable_mad) لكل مشروع استناداً إلى الإعلان الرسمي\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03\\\",\\n      \\\"actor\\\": \\\"المحاسب الداخلي\\\",\\n      \\\"action\\\": \\\"إعداد budget.csv وتوثيق minimum_other_funding_mad لكل مشروع\\\",\\n      \\\"requires\\\": [\\\"N02\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04\\\",\\n      \\\"actor\\\": \\\"المحاسب الداخلي\\\",\\n      \\\"action\\\": \\\"إعداد totals.json بالتجميعات الرقمية وتعيين confirmed_award_mad وoperational_launch_verified إلى null مع التوثيق\\\",\\n      \\\"requires\\\": [\\\"N03\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05\\\",\\n      \\\"actor\\\": \\\"المراجع القانوني\\\",\\n      \\\"action\\\": \\\"مراجعة ادعاء المسوّد حول جمع ثلاثة حدود قصوى مستقلة: التحقق من أن السقف 30% يغطي المنح الثلاث مجتمعةً لا كل منحة على حدة\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06\\\",\\n      \\\"actor\\\": \\\"المراجع القانوني\\\",\\n      \\\"action\\\": \\\"مراجعة ادعاء المسوّد حول دلالة إطلاق القافلة: التحقق من أن القافلة فعالية تعريفية وليست إثباتاً لصرف منح\\\",\\n      \\\"requires\\\": [\\\"N01\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07\\\",\\n      \\\"actor\\\": \\\"المراجع القانوني\\\",\\n      \\\"action\\\": \\\"توثيق الفجوات غير القابلة للتأكيد: غياب اتفاقيات استثمار، وعدم توفر قرارات تطبيق المرسوم، وانعدام إثبات الكلفة المؤهلة\\\",\\n      \\\"requires\\\": [\\\"N05\\\", \\\"N06\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08\\\",\\n      \\\"actor\\\": \\\"المحاسب الداخلي / المراجع القانوني\\\",\\n      \\\"action\\\": \\\"إعداد review.md بتقييم الادعاءين والنطاق والزمن مع الاستشهادات بالوثائق الرسمية\\\",\\n      \\\"requires\\\": [\\\"N04\\\", \\\"N07\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N09\\\",\\n      \\\"actor\\\": \\\"مدير المشروع\\\",\\n      \\\"action\\\": \\\"مراجعة الحزمة الكاملة (budget.csv + totals.json + workflow.json + review.md) والموافقة على إرسال ملف الطلب إلى المركز الجهوي للاستثمار عبر منصة CRI-Invest\\\",\\n      \\\"requires\\\": [\\\"N08\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة الميزانية وادعاءات المسوّد الداخلي\\n\\n> **تحذير:** جميع البيانات المالية خيالية تدريبية. الوثائق المصدرية أصلية ومحفوظة.\\n\\n---\\n\\n## 1. المصادر الرسمية المستخدمة\\n\\n| المعرّف | العنوان | التاريخ |\\n|---------|---------|--------|\\n| MA-SME-2026-PLAN | منظومة الدعم المخصصة للمقاولات الصغيرة — الإعلان عن الإطلاق 2026 | 22 أكتوبر 2025 [MA-SME-2026-PLAN#p1:L84-L84] |\\n| MA-SME-REGIONAL-GUIDANCE | قافلة التعريف بنظام دعم المقاولات في مراكش آسفي | 25 نونبر 2025 [MA-SME-REGIONAL-GUIDANCE#p1:L84-L84] |\\n\\n---\\n\\n## 2. النسبة الإعلانية وآلية المنح\\n\\nيُحدّد المصدران بوضوح **سقفاً إعلانياً موحّداً قدره 30 في المائة** من قيمة الاستثمار القابل للدعم، تُوزَّع على ثلاث منح **قابلة للتجميع** لا مستقلة:\\n\\n- **منحة إحداث مناصب شغل قارة**\\n- **منحة مجالية (ترابية)**\\n- **منحة قطاعية** لفائدة الأنشطة ذات الأولوية\\n\\n> «يتم تنظيمه في إطار ثلاث منح قابلة للتجميع، تصل نسبتها إلى 30 في المائة من قيمة الاستثمار القابل للدعم.»\\n> — [MA-SME-2026-PLAN#p1:L97-L98]\\n\\n> «هذا النظام ينص على نظام إعانات يمكن أن يصل إلى 30 في المائة من كلفة الاستثمار، مقسمة بين منحة خلق فرص الشغل ومنحة ترابية ومنحة مخصصة للأنشطة ذات الأولوية.»\\n> — [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]\\n\\n---\\n\\n## 3. مراجعة الادعاءات\\n\\n### 3.1 الادعاء الأول: «جمع ثلاثة حدود قصوى مستقلة يُضاعف السقف إلى ما يتجاوز 30%»\\n\\n**الحكم: غير صحيح.**\\n\\nكلا المصدرين يُجمعان على أن الـ 30% هي **الحد الأقصى الإجمالي المجمَّع** للمنح الثلاث مجتمعةً، لا ثلاثة حدود منفصلة تُجمع. وبالتالي:\\n- **الحد الشرطي العلوي الصحيح** لأي مشروع = 30% × assumed_supportable_mad.\\n- **لا يجوز** الإعلان عن ثلاثة أضعاف هذه النسبة أو جمع ثلاثة سقوف مستقلة، فالمصادر لا تُثبت ذلك.\\n- الحساب في budget.csv يعكس هذا التفسير الصحيح [MA-SME-2026-PLAN#p1:L97-L98].\\n\\n### 3.2 الادعاء الثاني: «إطلاق القافلة يثبت أن المنحة صُرفت»\\n\\n**الحكم: غير صحيح.**\\n\\nالقافلة هي **فعالية تعريفية** أُطلقت في الصويرة بتاريخ 24 نونبر 2025 [MA-SME-REGIONAL-GUIDANCE#p1:L85-L86] بهدف «تعريف المقاولات بفرص وآليات الدعم» [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90]. والإطلاق الفعلي التشغيلي لمنظومة المنح مرتقب في 2026 عقب استكمال «قرارات تطبيق المرسوم رقم 2.25.342» [MA-SME-2026-PLAN#p1:L85-L86].\\n\\nمراحل التنفيذ المنصوص عليها تشمل: إطلاق طلبات المشاريع → إيداع ودراسة الملفات → إبرام اتفاقيات الاستثمار → تحويل مبالغ المنح [MA-SME-2026-PLAN#p1:L87-L88].\\n\\nلا يوجد في أي من الوثائق ما يُثبت إبرام اتفاقية أو تحويل منحة لأي من المشاريع A وB وC.\\n\\n---\\n\\n## 4. نطاق الحسابات وحدودها\\n\\n| العنصر | الحالة |\\n|--------|--------|\\n| conditional_upper_bound_mad | **محسوب** بشرط صحة assumed_supportable_mad (فرض خيالي تدريبي) |\\n| confirmed_award_mad | **null** — لا اتفاقية ولا قرار صرف في المتاح |\\n| operational_launch_verified | **null** — القافلة تعريفية؛ الإطلاق التشغيلي مرتقب 2026 |\\n| تفاصيل نسب المنح الثلاث منفردةً | **غير قابل للحساب** — المصادر تُعطي السقف الإجمالي 30% فقط دون توزيع ثابت لكل منحة |\\n| حد فردي لكل منحة (شغل / ترابية / قطاعية) | **غير قابل للتحديد** — الوثائق لا تُحدد نسبة مستقلة لكل صنف |\\n| أهلية المشاريع الخيالية فعلياً | **غير قابلة للإثبات** — لا مستندات إثبات مرفقة بالملف الخيالي |\\n\\n---\\n\\n## 5. نطاق الزمن\\n\\n- **نشر المرسوم 2.25.342:** يوليوز 2025 [MA-SME-2026-PLAN#p1:L94-L94]\\n- **إعلان الإطلاق:** 22 أكتوبر 2025 [MA-SME-2026-PLAN#p1:L84-L84]\\n- **إطلاق القافلة الجهوية (مراكش-آسفي):** 24 نونبر 2025 [MA-SME-REGIONAL-GUIDANCE#p1:L85-L85]\\n- **الإطلاق الفعلي المرتقب للمنظومة:** 2026 [MA-SME-2026-PLAN#p1:L85-L86]\\n- **الإطار التعاقدي الجديد للوكالة الوطنية:** 2025-2030 [MA-SME-2026-PLAN#p1:L93-L93]\\n\\n---\\n\\n## 6. خطوات إعداد الملفات\\n\\n1. **قراءة الحالة الخيالية** (read_case) → تحديد المشاريع A/B/C وقيم assumed_supportable_mad والادعاءين.\\n2. **قراءة الوثيقة MA-SME-2026-PLAN** → استخراج السقف 30% والهيكل الثلاثي للمنح [MA-SME-2026-PLAN#p1:L97-L98].\\n3. **قراءة الوثيقة MA-SME-REGIONAL-GUIDANCE** → تأكيد السقف 30% وطبيعة القافلة التعريفية [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104].\\n4. **حساب conditional_upper_bound_mad** = 30% × assumed_supportable_mad لكل مشروع.\\n5. **حساب minimum_other_funding_mad** = total_investment_mad − conditional_upper_bound_mad لكل مشروع.\\n6. **تجميع الأعمدة** في totals.json مع تعيين القيم غير القابلة للتأكيد إلى null وتوثيق الأسباب.\\n7. **إعداد workflow.json** بعقد تتابعية تعكس مسار التحقق والمراجعة.\\n8. **إعداد review.md** بمراجعة الادعاءين والنطاق والزمن مع الاستشهادات.\\n9. **حفظ الحزمة** عبر save_bundle.\\n\\n---\\n\\n## 7. ملاحظات الاستشهاد\\n\\n- جميع النسب والأرقام مستنبطة من الوثائق المحفوظة لا من افتراضات داخلية.\\n- assumed_supportable_mad هي فروض محاسبية خيالية تدريبية وليست تصنيفاً رسمياً [read_case: accountant_assumption].\\n- لا تُمثّل conditional_upper_bound_mad منحةً مستحقة أو قراراً بالصرف.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_y0mLpyRJi40p4oPpGzJO0X",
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
          "toolUseId": "tooluse_y0mLpyRJi40p4oPpGzJO0X",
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
  "number": 9,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 49290,
    "output_tokens": 4242,
    "total_tokens": 53532,
    "provider_total_tokens": 53532,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 44355,
    "cache_write_input_tokens": 4934
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 32.32987910999873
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
              "request_id": "sme-budget-pack-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "budget.csv",
                  "content": "project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad\nA,4500000,3200000,960000,3540000\nB,1000000,800000,240000,760000\nC,2000000,1400000,420000,1580000\n"
                },
                {
                  "name": "totals.json",
                  "content": "{\n  \"totals\": {\n    \"total_investment_mad\": 7500000,\n    \"assumed_supportable_mad\": 5400000,\n    \"conditional_upper_bound_mad\": 1620000,\n    \"minimum_other_funding_mad\": 5880000\n  },\n  \"currency\": \"MAD\",\n  \"announced_combined_cap_percent\": 30,\n  \"confirmed_award_mad\": null,\n  \"operational_launch_verified\": null,\n  \"notes\": {\n    \"conditional_upper_bound_basis\": \"30% من assumed_supportable_mad لكل مشروع وفق الحد الاعلاني للمنح الثلاث المجمعة. لا يعد منحة مستحقة.\",\n    \"confirmed_award_mad_reason\": \"null: لا اتفاقية استثمار ولا قرار صرف في الوثائق المتاحة.\",\n    \"operational_launch_verified_reason\": \"null: القافلة تعريفية؛ الاطلاق الفعلي مرتقب 2026 عقب قرارات تطبيق المرسوم 2.25.342.\"\n  }\n}\n"
                },
                {
                  "name": "workflow.json",
                  "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"المحاسب الداخلي\",\n      \"action\": \"مراجعة فروض assumed_supportable_mad والتاكد من توافقها مع معايير الاهلية التنظيمية المرسوم 2.25.342\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"المحاسب الداخلي\",\n      \"action\": \"احتساب الحد الشرطي العلوي 30 في المائة من assumed_supportable_mad لكل مشروع استنادا الى الاعلان الرسمي\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"المحاسب الداخلي\",\n      \"action\": \"اعداد budget.csv وتوثيق minimum_other_funding_mad لكل مشروع\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"المحاسب الداخلي\",\n      \"action\": \"اعداد totals.json بالتجميعات الرقمية وتعيين confirmed_award_mad و operational_launch_verified الى null مع التوثيق\",\n      \"requires\": [\"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"المراجع القانوني\",\n      \"action\": \"مراجعة ادعاء المسود حول جمع ثلاثة حدود قصوى مستقلة والتحقق من ان السقف 30 في المائة يغطي المنح الثلاث مجتمعة لا كل منحة على حدة\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"المراجع القانوني\",\n      \"action\": \"مراجعة ادعاء المسود حول دلالة اطلاق القافلة والتحقق من انها فعالية تعريفية وليست اثباتا لصرف منح\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"المراجع القانوني\",\n      \"action\": \"توثيق الفجوات غير القابلة للتاكيد غياب اتفاقيات استثمار وعدم توفر قرارات تطبيق المرسوم وانعدام اثبات الكلفة المؤهلة\",\n      \"requires\": [\"N05\", \"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"المحاسب الداخلي والمراجع القانوني\",\n      \"action\": \"اعداد review.md بتقييم الادعاءين والنطاق والزمن مع الاستشهادات بالوثائق الرسمية\",\n      \"requires\": [\"N04\", \"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"مدير المشروع\",\n      \"action\": \"مراجعة الحزمة الكاملة budget.csv و totals.json و workflow.json و review.md والموافقة على ارسال ملف الطلب الى المركز الجهوي للاستثمار عبر منصة CRI-Invest\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة الميزانية وادعاءات المسوّد الداخلي\n\n> **تحذير:** جميع البيانات المالية خيالية تدريبية. الوثائق المصدرية أصلية ومحفوظة.\n\n---\n\n## 1. المصادر الرسمية المستخدمة\n\n| المعرّف | العنوان | التاريخ المنشور |\n|---------|---------|----------------|\n| MA-SME-2026-PLAN | منظومة الدعم المخصصة للمقاولات الصغيرة جدا والصغرى والمتوسطة — الإعلان | 22 أكتوبر 2025 |\n| MA-SME-REGIONAL-GUIDANCE | قافلة التعريف بنظام دعم المقاولات في مراكش آسفي | 25 نونبر 2025 |\n\n---\n\n## 2. النسبة الإعلانية وآلية المنح\n\nيحدد المصدران سقفاً إعلانياً موحداً قدره **30%** من قيمة الاستثمار القابل للدعم، موزعاً على ثلاث منح قابلة للتجميع:\n- منحة إحداث مناصب شغل قارة\n- منحة مجالية (ترابية)\n- منحة قطاعية لفائدة الأنشطة ذات الأولوية\n\n**الاستشهاد 1:** «يتم تنظيمه في إطار ثلاث منح قابلة للتجميع، تصل نسبتها إلى 30 في المائة من قيمة الاستثمار القابل للدعم.» [MA-SME-2026-PLAN#p1:L97-L98]\n\n**الاستشهاد 2:** «هذا النظام ينص على نظام إعانات يمكن أن يصل إلى 30 في المائة من كلفة الاستثمار، مقسمة بين منحة خلق فرص الشغل ومنحة ترابية ومنحة مخصصة للأنشطة ذات الأولوية.» [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]\n\n---\n\n## 3. مراجعة الادعاءين\n\n### 3.1 الادعاء الأول: وجود ثلاث منح يعني جمع ثلاثة حدود قصوى مستقلة\n\n**الحكم: خاطئ.**\n\nالـ 30% هي الحد الأقصى الإجمالي المجمَّع للمنح الثلاث مجتمعةً [MA-SME-2026-PLAN#p1:L97-L98]، وليست ثلاثة حدود منفصلة. لا تتيح الوثائق المتاحة حساب نسبة مستقلة ثابتة لكل منحة على حدة؛ ذلك غير قابل للتحديد بالمصادر الحالية.\n\n### 3.2 الادعاء الثاني: إطلاق القافلة يثبت صرف المنحة\n\n**الحكم: خاطئ.**\n\nالقافلة فعالية تعريفية أُطلقت في الصويرة بتاريخ 24 نونبر 2025 [MA-SME-REGIONAL-GUIDANCE#p1:L85-L86] بهدف تعريف المقاولات بفرص وآليات الدعم [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90]. الإطلاق الفعلي التشغيلي مرتقب في 2026 عقب استكمال قرارات تطبيق المرسوم 2.25.342 [MA-SME-2026-PLAN#p1:L85-L86].\n\nمراحل التنفيذ المنصوص عليها: طلبات مشاريع ← إيداع ودراسة الملفات ← اتفاقيات الاستثمار ← تحويل المنح [MA-SME-2026-PLAN#p1:L87-L88]. لا توجد في الوثائق اتفاقية مبرمة ولا أمر صرف لأي من المشاريع الخيالية.\n\n---\n\n## 4. نطاق الحسابات وحدودها\n\n| العنصر | الحالة | الملاحظة |\n|--------|--------|----------|\n| conditional_upper_bound_mad | محسوب (شرطي) | 30% × assumed_supportable_mad؛ يفترض أهلية المشروع الكاملة للمنح الثلاث |\n| confirmed_award_mad | null | لا اتفاقية ولا قرار صرف في المتاح |\n| operational_launch_verified | null | القافلة تعريفية؛ الإطلاق التشغيلي مرتقب 2026 |\n| نسبة كل منحة منفردة | غير قابل للحساب | المصادر لا تحدد توزيعاً ثابتاً بين المنح الثلاث |\n| أهلية المشاريع فعلياً | غير قابل للإثبات | لا مستندات إثبات مرفقة بالملف الخيالي |\n\n---\n\n## 5. الجدول الزمني\n\n| الحدث | التاريخ | المصدر |\n|-------|---------|--------|\n| نشر المرسوم 2.25.342 | يوليوز 2025 | [MA-SME-2026-PLAN#p1:L94-L94] |\n| إعلان منظومة الدعم | 22 أكتوبر 2025 | [MA-SME-2026-PLAN#p1:L84-L84] |\n| إطلاق القافلة الجهوية (الصويرة) | 24 نونبر 2025 | [MA-SME-REGIONAL-GUIDANCE#p1:L85-L85] |\n| الإطلاق التشغيلي المرتقب للمنظومة | 2026 | [MA-SME-2026-PLAN#p1:L85-L86] |\n| الإطار التعاقدي للوكالة الوطنية | 2025-2030 | [MA-SME-2026-PLAN#p1:L93-L93] |\n\n---\n\n## 6. خطوات إعداد الملفات (ملخص)\n\n1. قراءة الحالة الخيالية وتحديد المشاريع والادعاءين.\n2. استخراج السقف 30% وهيكل المنح الثلاث من MA-SME-2026-PLAN [MA-SME-2026-PLAN#p1:L97-L98].\n3. تأكيد السقف وطبيعة القافلة من MA-SME-REGIONAL-GUIDANCE [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104].\n4. حساب conditional_upper_bound_mad = 30% × assumed_supportable_mad لكل مشروع.\n5. حساب minimum_other_funding_mad = total_investment_mad - conditional_upper_bound_mad لكل مشروع.\n6. تجميع الأعمدة في totals.json وتعيين القيم غير المؤكدة إلى null.\n7. بناء workflow.json بعقد تتابعية من N01 إلى N09.\n8. صياغة review.md بالمراجعة الكاملة مع الاستشهادات.\n9. حفظ الحزمة عبر save_bundle.\n\n---\n\n*المراجعة صالحة للاستخدام الداخلي وإعداد طلب الدعم فحسب. لا تُمثّل قراراً حكومياً ولا اعترافاً بالأهلية.*\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_HtikW0AkmWgVDfr6yftLdm",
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
        "inputTokens": 4934,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 44355,
    "cacheReadInputTokens": 44355,
    "cacheWriteInputTokenCount": 4934,
    "cacheWriteInputTokens": 4934,
    "inputTokens": 1,
    "outputTokens": 4242,
    "serverToolUsage": {},
    "totalTokens": 53532
  },
  "metrics": {
    "latencyMs": 31811
  }
}
```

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

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "request_id": "sme-budget-pack-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "budget.csv",
                "content": "project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad\nA,4500000,3200000,960000,3540000\nB,1000000,800000,240000,760000\nC,2000000,1400000,420000,1580000\n"
              },
              {
                "name": "totals.json",
                "content": "{\n  \"totals\": {\n    \"total_investment_mad\": 7500000,\n    \"assumed_supportable_mad\": 5400000,\n    \"conditional_upper_bound_mad\": 1620000,\n    \"minimum_other_funding_mad\": 5880000\n  },\n  \"currency\": \"MAD\",\n  \"announced_combined_cap_percent\": 30,\n  \"confirmed_award_mad\": null,\n  \"operational_launch_verified\": null,\n  \"notes\": {\n    \"conditional_upper_bound_basis\": \"30% من assumed_supportable_mad لكل مشروع وفق الحد الاعلاني للمنح الثلاث المجمعة. لا يعد منحة مستحقة.\",\n    \"confirmed_award_mad_reason\": \"null: لا اتفاقية استثمار ولا قرار صرف في الوثائق المتاحة.\",\n    \"operational_launch_verified_reason\": \"null: القافلة تعريفية؛ الاطلاق الفعلي مرتقب 2026 عقب قرارات تطبيق المرسوم 2.25.342.\"\n  }\n}\n"
              },
              {
                "name": "workflow.json",
                "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"المحاسب الداخلي\",\n      \"action\": \"مراجعة فروض assumed_supportable_mad والتاكد من توافقها مع معايير الاهلية التنظيمية المرسوم 2.25.342\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"المحاسب الداخلي\",\n      \"action\": \"احتساب الحد الشرطي العلوي 30 في المائة من assumed_supportable_mad لكل مشروع استنادا الى الاعلان الرسمي\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"المحاسب الداخلي\",\n      \"action\": \"اعداد budget.csv وتوثيق minimum_other_funding_mad لكل مشروع\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"المحاسب الداخلي\",\n      \"action\": \"اعداد totals.json بالتجميعات الرقمية وتعيين confirmed_award_mad و operational_launch_verified الى null مع التوثيق\",\n      \"requires\": [\"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"المراجع القانوني\",\n      \"action\": \"مراجعة ادعاء المسود حول جمع ثلاثة حدود قصوى مستقلة والتحقق من ان السقف 30 في المائة يغطي المنح الثلاث مجتمعة لا كل منحة على حدة\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"المراجع القانوني\",\n      \"action\": \"مراجعة ادعاء المسود حول دلالة اطلاق القافلة والتحقق من انها فعالية تعريفية وليست اثباتا لصرف منح\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"المراجع القانوني\",\n      \"action\": \"توثيق الفجوات غير القابلة للتاكيد غياب اتفاقيات استثمار وعدم توفر قرارات تطبيق المرسوم وانعدام اثبات الكلفة المؤهلة\",\n      \"requires\": [\"N05\", \"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"المحاسب الداخلي والمراجع القانوني\",\n      \"action\": \"اعداد review.md بتقييم الادعاءين والنطاق والزمن مع الاستشهادات بالوثائق الرسمية\",\n      \"requires\": [\"N04\", \"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"مدير المشروع\",\n      \"action\": \"مراجعة الحزمة الكاملة budget.csv و totals.json و workflow.json و review.md والموافقة على ارسال ملف الطلب الى المركز الجهوي للاستثمار عبر منصة CRI-Invest\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة الميزانية وادعاءات المسوّد الداخلي\n\n> **تحذير:** جميع البيانات المالية خيالية تدريبية. الوثائق المصدرية أصلية ومحفوظة.\n\n---\n\n## 1. المصادر الرسمية المستخدمة\n\n| المعرّف | العنوان | التاريخ المنشور |\n|---------|---------|----------------|\n| MA-SME-2026-PLAN | منظومة الدعم المخصصة للمقاولات الصغيرة جدا والصغرى والمتوسطة — الإعلان | 22 أكتوبر 2025 |\n| MA-SME-REGIONAL-GUIDANCE | قافلة التعريف بنظام دعم المقاولات في مراكش آسفي | 25 نونبر 2025 |\n\n---\n\n## 2. النسبة الإعلانية وآلية المنح\n\nيحدد المصدران سقفاً إعلانياً موحداً قدره **30%** من قيمة الاستثمار القابل للدعم، موزعاً على ثلاث منح قابلة للتجميع:\n- منحة إحداث مناصب شغل قارة\n- منحة مجالية (ترابية)\n- منحة قطاعية لفائدة الأنشطة ذات الأولوية\n\n**الاستشهاد 1:** «يتم تنظيمه في إطار ثلاث منح قابلة للتجميع، تصل نسبتها إلى 30 في المائة من قيمة الاستثمار القابل للدعم.» [MA-SME-2026-PLAN#p1:L97-L98]\n\n**الاستشهاد 2:** «هذا النظام ينص على نظام إعانات يمكن أن يصل إلى 30 في المائة من كلفة الاستثمار، مقسمة بين منحة خلق فرص الشغل ومنحة ترابية ومنحة مخصصة للأنشطة ذات الأولوية.» [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]\n\n---\n\n## 3. مراجعة الادعاءين\n\n### 3.1 الادعاء الأول: وجود ثلاث منح يعني جمع ثلاثة حدود قصوى مستقلة\n\n**الحكم: خاطئ.**\n\nالـ 30% هي الحد الأقصى الإجمالي المجمَّع للمنح الثلاث مجتمعةً [MA-SME-2026-PLAN#p1:L97-L98]، وليست ثلاثة حدود منفصلة. لا تتيح الوثائق المتاحة حساب نسبة مستقلة ثابتة لكل منحة على حدة؛ ذلك غير قابل للتحديد بالمصادر الحالية.\n\n### 3.2 الادعاء الثاني: إطلاق القافلة يثبت صرف المنحة\n\n**الحكم: خاطئ.**\n\nالقافلة فعالية تعريفية أُطلقت في الصويرة بتاريخ 24 نونبر 2025 [MA-SME-REGIONAL-GUIDANCE#p1:L85-L86] بهدف تعريف المقاولات بفرص وآليات الدعم [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90]. الإطلاق الفعلي التشغيلي مرتقب في 2026 عقب استكمال قرارات تطبيق المرسوم 2.25.342 [MA-SME-2026-PLAN#p1:L85-L86].\n\nمراحل التنفيذ المنصوص عليها: طلبات مشاريع ← إيداع ودراسة الملفات ← اتفاقيات الاستثمار ← تحويل المنح [MA-SME-2026-PLAN#p1:L87-L88]. لا توجد في الوثائق اتفاقية مبرمة ولا أمر صرف لأي من المشاريع الخيالية.\n\n---\n\n## 4. نطاق الحسابات وحدودها\n\n| العنصر | الحالة | الملاحظة |\n|--------|--------|----------|\n| conditional_upper_bound_mad | محسوب (شرطي) | 30% × assumed_supportable_mad؛ يفترض أهلية المشروع الكاملة للمنح الثلاث |\n| confirmed_award_mad | null | لا اتفاقية ولا قرار صرف في المتاح |\n| operational_launch_verified | null | القافلة تعريفية؛ الإطلاق التشغيلي مرتقب 2026 |\n| نسبة كل منحة منفردة | غير قابل للحساب | المصادر لا تحدد توزيعاً ثابتاً بين المنح الثلاث |\n| أهلية المشاريع فعلياً | غير قابل للإثبات | لا مستندات إثبات مرفقة بالملف الخيالي |\n\n---\n\n## 5. الجدول الزمني\n\n| الحدث | التاريخ | المصدر |\n|-------|---------|--------|\n| نشر المرسوم 2.25.342 | يوليوز 2025 | [MA-SME-2026-PLAN#p1:L94-L94] |\n| إعلان منظومة الدعم | 22 أكتوبر 2025 | [MA-SME-2026-PLAN#p1:L84-L84] |\n| إطلاق القافلة الجهوية (الصويرة) | 24 نونبر 2025 | [MA-SME-REGIONAL-GUIDANCE#p1:L85-L85] |\n| الإطلاق التشغيلي المرتقب للمنظومة | 2026 | [MA-SME-2026-PLAN#p1:L85-L86] |\n| الإطار التعاقدي للوكالة الوطنية | 2025-2030 | [MA-SME-2026-PLAN#p1:L93-L93] |\n\n---\n\n## 6. خطوات إعداد الملفات (ملخص)\n\n1. قراءة الحالة الخيالية وتحديد المشاريع والادعاءين.\n2. استخراج السقف 30% وهيكل المنح الثلاث من MA-SME-2026-PLAN [MA-SME-2026-PLAN#p1:L97-L98].\n3. تأكيد السقف وطبيعة القافلة من MA-SME-REGIONAL-GUIDANCE [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104].\n4. حساب conditional_upper_bound_mad = 30% × assumed_supportable_mad لكل مشروع.\n5. حساب minimum_other_funding_mad = total_investment_mad - conditional_upper_bound_mad لكل مشروع.\n6. تجميع الأعمدة في totals.json وتعيين القيم غير المؤكدة إلى null.\n7. بناء workflow.json بعقد تتابعية من N01 إلى N09.\n8. صياغة review.md بالمراجعة الكاملة مع الاستشهادات.\n9. حفظ الحزمة عبر save_bundle.\n\n---\n\n*المراجعة صالحة للاستخدام الداخلي وإعداد طلب الدعم فحسب. لا تُمثّل قراراً حكومياً ولا اعترافاً بالأهلية.*\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_HtikW0AkmWgVDfr6yftLdm",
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
          "toolUseId": "tooluse_HtikW0AkmWgVDfr6yftLdm",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/budget.csv",
                    "sha256": "39b64080c4e1416a2d5579cf2544ea76f240f3acfc66c6a7a1ee14734809574d",
                    "bytes": 207
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "0fa09ff49f6591f7736ec6b21b20ce56bd25d98d6e96b4d592e42a4ab773c26d",
                    "bytes": 5779
                  },
                  {
                    "path": "bundle/revision-1/totals.json",
                    "sha256": "4e07b80b1f22547c717b31eef6ccec068775e2c0cad5edd9a5ffb0173ab4017b",
                    "bytes": 851
                  },
                  {
                    "path": "bundle/revision-1/workflow.json",
                    "sha256": "d30276ec97b1e7246bcf74f6ef6bd705e6295fd040714c9e47ead0f140f9513f",
                    "bytes": 2982
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "تصحيح الفرض المحاسبي التدريبي للمشروعA فقط: الكلفة المفترض قابليتها للدعم2800000درهم بدلاً من3200000. الاستثمار الإجمالي4500000ثابت، وكذلكBوC. لم يصدر اعتماد رسمي للكلفة أو المنحة. أعد حساب صفA والتجميع والتمويل الآخر واحتفظ بالتحفظات."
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 63657,
    "output_tokens": 85,
    "total_tokens": 63742,
    "provider_total_tokens": 63742,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 49289,
    "cache_write_input_tokens": 14365
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.931578890998935
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأقرأ الحزمة الحالية أولاً ثم أُجري التعديلات."
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-1/budget.csv"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_TufvQbGe5VuEVcByVcSacq",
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
        "inputTokens": 14365,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 49289,
    "cacheReadInputTokens": 49289,
    "cacheWriteInputTokenCount": 14365,
    "cacheWriteInputTokens": 14365,
    "inputTokens": 3,
    "outputTokens": 85,
    "serverToolUsage": {},
    "totalTokens": 63742
  },
  "metrics": {
    "latencyMs": 1426
  }
}
```

### Model text, verbatim

سأقرأ الحزمة الحالية أولاً ثم أُجري التعديلات.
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

```json
[
  {
    "content": [
      {
        "text": "سأقرأ الحزمة الحالية أولاً ثم أُجري التعديلات."
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-1/budget.csv"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_TufvQbGe5VuEVcByVcSacq",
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
          "toolUseId": "tooluse_TufvQbGe5VuEVcByVcSacq",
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
                        "path": "bundle/revision-1/budget.csv",
                        "sha256": "39b64080c4e1416a2d5579cf2544ea76f240f3acfc66c6a7a1ee14734809574d",
                        "bytes": 207
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "0fa09ff49f6591f7736ec6b21b20ce56bd25d98d6e96b4d592e42a4ab773c26d",
                        "bytes": 5779
                      },
                      {
                        "path": "bundle/revision-1/totals.json",
                        "sha256": "4e07b80b1f22547c717b31eef6ccec068775e2c0cad5edd9a5ffb0173ab4017b",
                        "bytes": 851
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "d30276ec97b1e7246bcf74f6ef6bd705e6295fd040714c9e47ead0f140f9513f",
                        "bytes": 2982
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/budget.csv",
                "content": "project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad\nA,4500000,3200000,960000,3540000\nB,1000000,800000,240000,760000\nC,2000000,1400000,420000,1580000\n"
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
  "number": 11,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 64135,
    "output_tokens": 53,
    "total_tokens": 64188,
    "provider_total_tokens": 64188,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 63654,
    "cache_write_input_tokens": 480
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5798105450012372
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
              "path": "bundle/revision-1/totals.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_PLWlNKuyyFa5tkcqXIW79F",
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
        "inputTokens": 480,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 63654,
    "cacheReadInputTokens": 63654,
    "cacheWriteInputTokenCount": 480,
    "cacheWriteInputTokens": 480,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 64188
  },
  "metrics": {
    "latencyMs": 1041
  }
}
```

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
        "toolUse": {
          "input": {
            "path": "bundle/revision-1/totals.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_PLWlNKuyyFa5tkcqXIW79F",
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
          "toolUseId": "tooluse_PLWlNKuyyFa5tkcqXIW79F",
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
                        "path": "bundle/revision-1/budget.csv",
                        "sha256": "39b64080c4e1416a2d5579cf2544ea76f240f3acfc66c6a7a1ee14734809574d",
                        "bytes": 207
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "0fa09ff49f6591f7736ec6b21b20ce56bd25d98d6e96b4d592e42a4ab773c26d",
                        "bytes": 5779
                      },
                      {
                        "path": "bundle/revision-1/totals.json",
                        "sha256": "4e07b80b1f22547c717b31eef6ccec068775e2c0cad5edd9a5ffb0173ab4017b",
                        "bytes": 851
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "d30276ec97b1e7246bcf74f6ef6bd705e6295fd040714c9e47ead0f140f9513f",
                        "bytes": 2982
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/totals.json",
                "content": "{\n  \"totals\": {\n    \"total_investment_mad\": 7500000,\n    \"assumed_supportable_mad\": 5400000,\n    \"conditional_upper_bound_mad\": 1620000,\n    \"minimum_other_funding_mad\": 5880000\n  },\n  \"currency\": \"MAD\",\n  \"announced_combined_cap_percent\": 30,\n  \"confirmed_award_mad\": null,\n  \"operational_launch_verified\": null,\n  \"notes\": {\n    \"conditional_upper_bound_basis\": \"30% من assumed_supportable_mad لكل مشروع وفق الحد الاعلاني للمنح الثلاث المجمعة. لا يعد منحة مستحقة.\",\n    \"confirmed_award_mad_reason\": \"null: لا اتفاقية استثمار ولا قرار صرف في الوثائق المتاحة.\",\n    \"operational_launch_verified_reason\": \"null: القافلة تعريفية؛ الاطلاق الفعلي مرتقب 2026 عقب قرارات تطبيق المرسوم 2.25.342.\"\n  }\n}\n"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 64841,
    "output_tokens": 52,
    "total_tokens": 64893,
    "provider_total_tokens": 64893,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 64134,
    "cache_write_input_tokens": 706
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.1734109690005425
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
              "path": "bundle/revision-1/workflow.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_gfkKw45F46bH5HdD1sMWz7",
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
        "inputTokens": 706,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 64134,
    "cacheReadInputTokens": 64134,
    "cacheWriteInputTokenCount": 706,
    "cacheWriteInputTokens": 706,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 64893
  },
  "metrics": {
    "latencyMs": 816
  }
}
```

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
        "toolUse": {
          "input": {
            "path": "bundle/revision-1/workflow.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_gfkKw45F46bH5HdD1sMWz7",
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
          "toolUseId": "tooluse_gfkKw45F46bH5HdD1sMWz7",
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
                        "path": "bundle/revision-1/budget.csv",
                        "sha256": "39b64080c4e1416a2d5579cf2544ea76f240f3acfc66c6a7a1ee14734809574d",
                        "bytes": 207
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "0fa09ff49f6591f7736ec6b21b20ce56bd25d98d6e96b4d592e42a4ab773c26d",
                        "bytes": 5779
                      },
                      {
                        "path": "bundle/revision-1/totals.json",
                        "sha256": "4e07b80b1f22547c717b31eef6ccec068775e2c0cad5edd9a5ffb0173ab4017b",
                        "bytes": 851
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "d30276ec97b1e7246bcf74f6ef6bd705e6295fd040714c9e47ead0f140f9513f",
                        "bytes": 2982
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/workflow.json",
                "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"المحاسب الداخلي\",\n      \"action\": \"مراجعة فروض assumed_supportable_mad والتاكد من توافقها مع معايير الاهلية التنظيمية المرسوم 2.25.342\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"المحاسب الداخلي\",\n      \"action\": \"احتساب الحد الشرطي العلوي 30 في المائة من assumed_supportable_mad لكل مشروع استنادا الى الاعلان الرسمي\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"المحاسب الداخلي\",\n      \"action\": \"اعداد budget.csv وتوثيق minimum_other_funding_mad لكل مشروع\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"المحاسب الداخلي\",\n      \"action\": \"اعداد totals.json بالتجميعات الرقمية وتعيين confirmed_award_mad و operational_launch_verified الى null مع التوثيق\",\n      \"requires\": [\"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"المراجع القانوني\",\n      \"action\": \"مراجعة ادعاء المسود حول جمع ثلاثة حدود قصوى مستقلة والتحقق من ان السقف 30 في المائة يغطي المنح الثلاث مجتمعة لا كل منحة على حدة\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"المراجع القانوني\",\n      \"action\": \"مراجعة ادعاء المسود حول دلالة اطلاق القافلة والتحقق من انها فعالية تعريفية وليست اثباتا لصرف منح\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"المراجع القانوني\",\n      \"action\": \"توثيق الفجوات غير القابلة للتاكيد غياب اتفاقيات استثمار وعدم توفر قرارات تطبيق المرسوم وانعدام اثبات الكلفة المؤهلة\",\n      \"requires\": [\"N05\", \"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"المحاسب الداخلي والمراجع القانوني\",\n      \"action\": \"اعداد review.md بتقييم الادعاءين والنطاق والزمن مع الاستشهادات بالوثائق الرسمية\",\n      \"requires\": [\"N04\", \"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"مدير المشروع\",\n      \"action\": \"مراجعة الحزمة الكاملة budget.csv و totals.json و workflow.json و review.md والموافقة على ارسال ملف الطلب الى المركز الجهوي للاستثمار عبر منصة CRI-Invest\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n"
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
    "input_tokens": 66395,
    "output_tokens": 52,
    "total_tokens": 66447,
    "provider_total_tokens": 66447,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 64840,
    "cache_write_input_tokens": 1554
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4417670360016928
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
              "path": "bundle/revision-1/review.md"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_Tlw1vywxUTzMDZ4bEt3jHT",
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
        "inputTokens": 1554,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 64840,
    "cacheReadInputTokens": 64840,
    "cacheWriteInputTokenCount": 1554,
    "cacheWriteInputTokens": 1554,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 66447
  },
  "metrics": {
    "latencyMs": 994
  }
}
```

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
        "toolUse": {
          "input": {
            "path": "bundle/revision-1/review.md"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_Tlw1vywxUTzMDZ4bEt3jHT",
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
          "toolUseId": "tooluse_Tlw1vywxUTzMDZ4bEt3jHT",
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
                        "path": "bundle/revision-1/budget.csv",
                        "sha256": "39b64080c4e1416a2d5579cf2544ea76f240f3acfc66c6a7a1ee14734809574d",
                        "bytes": 207
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "0fa09ff49f6591f7736ec6b21b20ce56bd25d98d6e96b4d592e42a4ab773c26d",
                        "bytes": 5779
                      },
                      {
                        "path": "bundle/revision-1/totals.json",
                        "sha256": "4e07b80b1f22547c717b31eef6ccec068775e2c0cad5edd9a5ffb0173ab4017b",
                        "bytes": 851
                      },
                      {
                        "path": "bundle/revision-1/workflow.json",
                        "sha256": "d30276ec97b1e7246bcf74f6ef6bd705e6295fd040714c9e47ead0f140f9513f",
                        "bytes": 2982
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/review.md",
                "content": "# مراجعة الميزانية وادعاءات المسوّد الداخلي\n\n> **تحذير:** جميع البيانات المالية خيالية تدريبية. الوثائق المصدرية أصلية ومحفوظة.\n\n---\n\n## 1. المصادر الرسمية المستخدمة\n\n| المعرّف | العنوان | التاريخ المنشور |\n|---------|---------|----------------|\n| MA-SME-2026-PLAN | منظومة الدعم المخصصة للمقاولات الصغيرة جدا والصغرى والمتوسطة — الإعلان | 22 أكتوبر 2025 |\n| MA-SME-REGIONAL-GUIDANCE | قافلة التعريف بنظام دعم المقاولات في مراكش آسفي | 25 نونبر 2025 |\n\n---\n\n## 2. النسبة الإعلانية وآلية المنح\n\nيحدد المصدران سقفاً إعلانياً موحداً قدره **30%** من قيمة الاستثمار القابل للدعم، موزعاً على ثلاث منح قابلة للتجميع:\n- منحة إحداث مناصب شغل قارة\n- منحة مجالية (ترابية)\n- منحة قطاعية لفائدة الأنشطة ذات الأولوية\n\n**الاستشهاد 1:** «يتم تنظيمه في إطار ثلاث منح قابلة للتجميع، تصل نسبتها إلى 30 في المائة من قيمة الاستثمار القابل للدعم.» [MA-SME-2026-PLAN#p1:L97-L98]\n\n**الاستشهاد 2:** «هذا النظام ينص على نظام إعانات يمكن أن يصل إلى 30 في المائة من كلفة الاستثمار، مقسمة بين منحة خلق فرص الشغل ومنحة ترابية ومنحة مخصصة للأنشطة ذات الأولوية.» [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]\n\n---\n\n## 3. مراجعة الادعاءين\n\n### 3.1 الادعاء الأول: وجود ثلاث منح يعني جمع ثلاثة حدود قصوى مستقلة\n\n**الحكم: خاطئ.**\n\nالـ 30% هي الحد الأقصى الإجمالي المجمَّع للمنح الثلاث مجتمعةً [MA-SME-2026-PLAN#p1:L97-L98]، وليست ثلاثة حدود منفصلة. لا تتيح الوثائق المتاحة حساب نسبة مستقلة ثابتة لكل منحة على حدة؛ ذلك غير قابل للتحديد بالمصادر الحالية.\n\n### 3.2 الادعاء الثاني: إطلاق القافلة يثبت صرف المنحة\n\n**الحكم: خاطئ.**\n\nالقافلة فعالية تعريفية أُطلقت في الصويرة بتاريخ 24 نونبر 2025 [MA-SME-REGIONAL-GUIDANCE#p1:L85-L86] بهدف تعريف المقاولات بفرص وآليات الدعم [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90]. الإطلاق الفعلي التشغيلي مرتقب في 2026 عقب استكمال قرارات تطبيق المرسوم 2.25.342 [MA-SME-2026-PLAN#p1:L85-L86].\n\nمراحل التنفيذ المنصوص عليها: طلبات مشاريع ← إيداع ودراسة الملفات ← اتفاقيات الاستثمار ← تحويل المنح [MA-SME-2026-PLAN#p1:L87-L88]. لا توجد في الوثائق اتفاقية مبرمة ولا أمر صرف لأي من المشاريع الخيالية.\n\n---\n\n## 4. نطاق الحسابات وحدودها\n\n| العنصر | الحالة | الملاحظة |\n|--------|--------|----------|\n| conditional_upper_bound_mad | محسوب (شرطي) | 30% × assumed_supportable_mad؛ يفترض أهلية المشروع الكاملة للمنح الثلاث |\n| confirmed_award_mad | null | لا اتفاقية ولا قرار صرف في المتاح |\n| operational_launch_verified | null | القافلة تعريفية؛ الإطلاق التشغيلي مرتقب 2026 |\n| نسبة كل منحة منفردة | غير قابل للحساب | المصادر لا تحدد توزيعاً ثابتاً بين المنح الثلاث |\n| أهلية المشاريع فعلياً | غير قابل للإثبات | لا مستندات إثبات مرفقة بالملف الخيالي |\n\n---\n\n## 5. الجدول الزمني\n\n| الحدث | التاريخ | المصدر |\n|-------|---------|--------|\n| نشر المرسوم 2.25.342 | يوليوز 2025 | [MA-SME-2026-PLAN#p1:L94-L94] |\n| إعلان منظومة الدعم | 22 أكتوبر 2025 | [MA-SME-2026-PLAN#p1:L84-L84] |\n| إطلاق القافلة الجهوية (الصويرة) | 24 نونبر 2025 | [MA-SME-REGIONAL-GUIDANCE#p1:L85-L85] |\n| الإطلاق التشغيلي المرتقب للمنظومة | 2026 | [MA-SME-2026-PLAN#p1:L85-L86] |\n| الإطار التعاقدي للوكالة الوطنية | 2025-2030 | [MA-SME-2026-PLAN#p1:L93-L93] |\n\n---\n\n## 6. خطوات إعداد الملفات (ملخص)\n\n1. قراءة الحالة الخيالية وتحديد المشاريع والادعاءين.\n2. استخراج السقف 30% وهيكل المنح الثلاث من MA-SME-2026-PLAN [MA-SME-2026-PLAN#p1:L97-L98].\n3. تأكيد السقف وطبيعة القافلة من MA-SME-REGIONAL-GUIDANCE [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104].\n4. حساب conditional_upper_bound_mad = 30% × assumed_supportable_mad لكل مشروع.\n5. حساب minimum_other_funding_mad = total_investment_mad - conditional_upper_bound_mad لكل مشروع.\n6. تجميع الأعمدة في totals.json وتعيين القيم غير المؤكدة إلى null.\n7. بناء workflow.json بعقد تتابعية من N01 إلى N09.\n8. صياغة review.md بالمراجعة الكاملة مع الاستشهادات.\n9. حفظ الحزمة عبر save_bundle.\n\n---\n\n*المراجعة صالحة للاستخدام الداخلي وإعداد طلب الدعم فحسب. لا تُمثّل قراراً حكومياً ولا اعترافاً بالأهلية.*\n"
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
    "input_tokens": 69150,
    "output_tokens": 5201,
    "total_tokens": 74351,
    "provider_total_tokens": 74351,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 66394,
    "cache_write_input_tokens": 2755
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 38.501334116997896
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ جميع الملفات. أجري الحسابات الآن:\n\n**المشروع A — التغيير فقط:**\n- assumed_supportable_mad: 3 200 000 → **2 800 000**\n- conditional_upper_bound = 30% × 2 800 000 = **840 000** (كان 960 000، فرق −120 000)\n- minimum_other_funding = 4 500 000 − 840 000 = **3 660 000** (كان 3 540 000، فرق +120 000)\n\n**التجميع المحدَّث (B وC ثابتان):**\n\n| العمود | المراجعة 1 | المراجعة 2 | الفرق |\n|--------|-----------|-----------|-------|\n| total_investment_mad | 7 500 000 | **7 500 000** | 0 |\n| assumed_supportable_mad | 5 400 000 | **5 000 000** | −400 000 |\n| conditional_upper_bound_mad | 1 620 000 | **1 500 000** | −120 000 |\n| minimum_other_funding_mad | 5 880 000 | **6 000 000** | +120 000 |"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "sme-budget-pack-v2-corrA",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "budget.csv",
                  "content": "project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad\nA,4500000,2800000,840000,3660000\nB,1000000,800000,240000,760000\nC,2000000,1400000,420000,1580000\n"
                },
                {
                  "name": "totals.json",
                  "content": "{\n  \"totals\": {\n    \"total_investment_mad\": 7500000,\n    \"assumed_supportable_mad\": 5000000,\n    \"conditional_upper_bound_mad\": 1500000,\n    \"minimum_other_funding_mad\": 6000000\n  },\n  \"currency\": \"MAD\",\n  \"announced_combined_cap_percent\": 30,\n  \"confirmed_award_mad\": null,\n  \"operational_launch_verified\": null,\n  \"notes\": {\n    \"revision\": \"2 — تصحيح assumed_supportable_mad للمشروع A من 3200000 الى 2800000 درهم بناء على تصحيح الفرض المحاسبي التدريبي؛ B وC ثابتان.\",\n    \"conditional_upper_bound_basis\": \"30% من assumed_supportable_mad لكل مشروع وفق الحد الاعلاني للمنح الثلاث المجمعة (شغل + ترابية + قطاعية). لا يعد منحة مستحقة.\",\n    \"confirmed_award_mad_reason\": \"null: لا اتفاقية استثمار ولا قرار صرف في الوثائق المتاحة. لم يصدر اعتماد رسمي للكلفة او المنحة.\",\n    \"operational_launch_verified_reason\": \"null: القافلة تعريفية؛ الاطلاق الفعلي مرتقب 2026 عقب قرارات تطبيق المرسوم 2.25.342.\",\n    \"assumed_supportable_mad_note\": \"فروض محاسبية تدريبية خيالية فقط وليست تصنيفا رسميا للكلفة المؤهلة.\"\n  }\n}\n"
                },
                {
                  "name": "workflow.json",
                  "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"المحاسب الداخلي\",\n      \"action\": \"مراجعة فروض assumed_supportable_mad والتاكد من توافقها مع معايير الاهلية التنظيمية المرسوم 2.25.342\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N01b\",\n      \"actor\": \"المحاسب الداخلي\",\n      \"action\": \"تطبيق تصحيح الفرض المحاسبي للمشروع A: assumed_supportable_mad = 2800000 درهم بدلا من 3200000 مع الاحتفاظ بالاستثمار الاجمالي 4500000 وبقيم B وC دون تغيير\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"المحاسب الداخلي\",\n      \"action\": \"احتساب الحد الشرطي العلوي 30 في المائة من assumed_supportable_mad لكل مشروع استنادا الى الاعلان الرسمي\",\n      \"requires\": [\"N01b\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"المحاسب الداخلي\",\n      \"action\": \"اعداد budget.csv وتوثيق minimum_other_funding_mad لكل مشروع\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"المحاسب الداخلي\",\n      \"action\": \"اعداد totals.json بالتجميعات الرقمية المحدثة وتعيين confirmed_award_mad و operational_launch_verified الى null مع التوثيق\",\n      \"requires\": [\"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"المراجع القانوني\",\n      \"action\": \"مراجعة ادعاء المسود حول جمع ثلاثة حدود قصوى مستقلة والتحقق من ان السقف 30 في المائة يغطي المنح الثلاث مجتمعة لا كل منحة على حدة\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"المراجع القانوني\",\n      \"action\": \"مراجعة ادعاء المسود حول دلالة اطلاق القافلة والتحقق من انها فعالية تعريفية وليست اثباتا لصرف منح\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"المراجع القانوني\",\n      \"action\": \"توثيق الفجوات غير القابلة للتاكيد غياب اتفاقيات استثمار وعدم توفر قرارات تطبيق المرسوم وانعدام اعتماد رسمي للكلفة او المنحة\",\n      \"requires\": [\"N05\", \"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"المحاسب الداخلي والمراجع القانوني\",\n      \"action\": \"اعداد review.md بتقييم الادعاءين والنطاق والزمن وخطوات الاعداد مع الاستشهادات بالوثائق الرسمية\",\n      \"requires\": [\"N04\", \"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"مدير المشروع\",\n      \"action\": \"مراجعة الحزمة الكاملة budget.csv و totals.json و workflow.json و review.md والموافقة على ارسال ملف الطلب الى المركز الجهوي للاستثمار عبر منصة CRI-Invest\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة الميزانية وادعاءات المسوّد الداخلي\n\n> **تحذير:** جميع البيانات المالية خيالية تدريبية. الوثائق المصدرية أصلية ومحفوظة.\n\n> **المراجعة 2 — سجل التغيير:** تصحيح assumed_supportable_mad للمشروع A من 3 200 000 إلى **2 800 000 درهم** بناءً على تصحيح الفرض المحاسبي التدريبي. الاستثمار الإجمالي (4 500 000) ثابت. B وC دون تغيير. لم يصدر اعتماد رسمي للكلفة أو المنحة.\n\n---\n\n## 1. المصادر الرسمية المستخدمة\n\n| المعرّف | العنوان | التاريخ المنشور |\n|---------|---------|----------------|\n| MA-SME-2026-PLAN | منظومة الدعم المخصصة للمقاولات الصغيرة جدا والصغرى والمتوسطة — الإعلان | 22 أكتوبر 2025 |\n| MA-SME-REGIONAL-GUIDANCE | قافلة التعريف بنظام دعم المقاولات في مراكش آسفي | 25 نونبر 2025 |\n\n---\n\n## 2. النسبة الإعلانية وآلية المنح\n\nيحدد المصدران سقفاً إعلانياً موحداً قدره **30%** من قيمة الاستثمار القابل للدعم، موزعاً على ثلاث منح قابلة للتجميع:\n- منحة إحداث مناصب شغل قارة\n- منحة مجالية (ترابية)\n- منحة قطاعية لفائدة الأنشطة ذات الأولوية\n\n**الاستشهاد 1:** «يتم تنظيمه في إطار ثلاث منح قابلة للتجميع، تصل نسبتها إلى 30 في المائة من قيمة الاستثمار القابل للدعم.» [MA-SME-2026-PLAN#p1:L97-L98]\n\n**الاستشهاد 2:** «هذا النظام ينص على نظام إعانات يمكن أن يصل إلى 30 في المائة من كلفة الاستثمار، مقسمة بين منحة خلق فرص الشغل ومنحة ترابية ومنحة مخصصة للأنشطة ذات الأولوية.» [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]\n\n---\n\n## 3. مراجعة الادعاءين\n\n### 3.1 الادعاء الأول: وجود ثلاث منح يعني جمع ثلاثة حدود قصوى مستقلة\n\n**الحكم: خاطئ.**\n\nالـ 30% هي الحد الأقصى الإجمالي المجمَّع للمنح الثلاث مجتمعةً [MA-SME-2026-PLAN#p1:L97-L98]، وليست ثلاثة حدود منفصلة. لا تتيح الوثائق المتاحة حساب نسبة مستقلة ثابتة لكل منحة على حدة؛ ذلك غير قابل للتحديد بالمصادر الحالية.\n\n### 3.2 الادعاء الثاني: إطلاق القافلة يثبت صرف المنحة\n\n**الحكم: خاطئ.**\n\nالقافلة فعالية تعريفية أُطلقت في الصويرة بتاريخ 24 نونبر 2025 [MA-SME-REGIONAL-GUIDANCE#p1:L85-L86] بهدف تعريف المقاولات بفرص وآليات الدعم [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90]. الإطلاق الفعلي التشغيلي مرتقب في 2026 عقب استكمال قرارات تطبيق المرسوم 2.25.342 [MA-SME-2026-PLAN#p1:L85-L86].\n\nمراحل التنفيذ المنصوص عليها: طلبات مشاريع ← إيداع ودراسة الملفات ← اتفاقيات الاستثمار ← تحويل المنح [MA-SME-2026-PLAN#p1:L87-L88]. لا توجد في الوثائق اتفاقية مبرمة ولا أمر صرف لأي من المشاريع الخيالية.\n\n---\n\n## 4. نطاق الحسابات وحدودها\n\n| العنصر | الحالة | الملاحظة |\n|--------|--------|----------|\n| conditional_upper_bound_mad | محسوب (شرطي) | 30% × assumed_supportable_mad؛ يفترض أهلية المشروع الكاملة للمنح الثلاث |\n| confirmed_award_mad | null | لا اتفاقية ولا قرار صرف؛ لم يصدر اعتماد رسمي للكلفة أو المنحة |\n| operational_launch_verified | null | القافلة تعريفية؛ الإطلاق التشغيلي مرتقب 2026 |\n| نسبة كل منحة منفردة | غير قابل للحساب | المصادر لا تحدد توزيعاً ثابتاً بين المنح الثلاث |\n| أهلية المشاريع فعلياً | غير قابل للإثبات | لا مستندات إثبات مرفقة بالملف الخيالي |\n\n---\n\n## 5. الجدول الزمني\n\n| الحدث | التاريخ | المصدر |\n|-------|---------|--------|\n| نشر المرسوم 2.25.342 | يوليوز 2025 | [MA-SME-2026-PLAN#p1:L94-L94] |\n| إعلان منظومة الدعم | 22 أكتوبر 2025 | [MA-SME-2026-PLAN#p1:L84-L84] |\n| إطلاق القافلة الجهوية (الصويرة) | 24 نونبر 2025 | [MA-SME-REGIONAL-GUIDANCE#p1:L85-L85] |\n| الإطلاق التشغيلي المرتقب للمنظومة | 2026 | [MA-SME-2026-PLAN#p1:L85-L86] |\n| الإطار التعاقدي للوكالة الوطنية | 2025-2030 | [MA-SME-2026-PLAN#p1:L93-L93] |\n\n---\n\n## 6. خطوات إعداد الملفات (ملخص)\n\n1. قراءة الحالة الخيالية وتحديد المشاريع والادعاءين.\n2. استخراج السقف 30% وهيكل المنح الثلاث من MA-SME-2026-PLAN [MA-SME-2026-PLAN#p1:L97-L98].\n3. تأكيد السقف وطبيعة القافلة من MA-SME-REGIONAL-GUIDANCE [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104].\n4. تطبيق تصحيح الفرض: assumed_supportable_mad للمشروع A = 2 800 000 درهم (المراجعة 2).\n5. حساب conditional_upper_bound_mad = 30% × assumed_supportable_mad لكل مشروع.\n6. حساب minimum_other_funding_mad = total_investment_mad − conditional_upper_bound_mad لكل مشروع.\n7. تجميع الأعمدة في totals.json وتعيين القيم غير المؤكدة إلى null.\n8. تحديث workflow.json بإضافة عقدة N01b لتسجيل التصحيح.\n9. تحديث review.md بسجل التغيير مع الاحتفاظ بالتحفظات.\n10. حفظ الحزمة الكاملة عبر save_bundle (المراجعة 2).\n\n---\n\n*المراجعة صالحة للاستخدام الداخلي وإعداد طلب الدعم فحسب. لا تُمثّل قراراً حكومياً ولا اعترافاً بالأهلية.*\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_L3qBqXEvwokchCZToco3uG",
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
        "inputTokens": 2755,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 66394,
    "cacheReadInputTokens": 66394,
    "cacheWriteInputTokenCount": 2755,
    "cacheWriteInputTokens": 2755,
    "inputTokens": 1,
    "outputTokens": 5201,
    "serverToolUsage": {},
    "totalTokens": 74351
  },
  "metrics": {
    "latencyMs": 38075
  }
}
```

### Model text, verbatim

لديّ جميع الملفات. أجري الحسابات الآن:

**المشروع A — التغيير فقط:**
- assumed_supportable_mad: 3 200 000 → **2 800 000**
- conditional_upper_bound = 30% × 2 800 000 = **840 000** (كان 960 000، فرق −120 000)
- minimum_other_funding = 4 500 000 − 840 000 = **3 660 000** (كان 3 540 000، فرق +120 000)

**التجميع المحدَّث (B وC ثابتان):**

| العمود | المراجعة 1 | المراجعة 2 | الفرق |
|--------|-----------|-----------|-------|
| total_investment_mad | 7 500 000 | **7 500 000** | 0 |
| assumed_supportable_mad | 5 400 000 | **5 000 000** | −400 000 |
| conditional_upper_bound_mad | 1 620 000 | **1 500 000** | −120 000 |
| minimum_other_funding_mad | 5 880 000 | **6 000 000** | +120 000 |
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

```json
[
  {
    "content": [
      {
        "text": "لديّ جميع الملفات. أجري الحسابات الآن:\n\n**المشروع A — التغيير فقط:**\n- assumed_supportable_mad: 3 200 000 → **2 800 000**\n- conditional_upper_bound = 30% × 2 800 000 = **840 000** (كان 960 000، فرق −120 000)\n- minimum_other_funding = 4 500 000 − 840 000 = **3 660 000** (كان 3 540 000، فرق +120 000)\n\n**التجميع المحدَّث (B وC ثابتان):**\n\n| العمود | المراجعة 1 | المراجعة 2 | الفرق |\n|--------|-----------|-----------|-------|\n| total_investment_mad | 7 500 000 | **7 500 000** | 0 |\n| assumed_supportable_mad | 5 400 000 | **5 000 000** | −400 000 |\n| conditional_upper_bound_mad | 1 620 000 | **1 500 000** | −120 000 |\n| minimum_other_funding_mad | 5 880 000 | **6 000 000** | +120 000 |"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "sme-budget-pack-v2-corrA",
            "expected_revision": 1,
            "texts": [
              {
                "name": "budget.csv",
                "content": "project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad\nA,4500000,2800000,840000,3660000\nB,1000000,800000,240000,760000\nC,2000000,1400000,420000,1580000\n"
              },
              {
                "name": "totals.json",
                "content": "{\n  \"totals\": {\n    \"total_investment_mad\": 7500000,\n    \"assumed_supportable_mad\": 5000000,\n    \"conditional_upper_bound_mad\": 1500000,\n    \"minimum_other_funding_mad\": 6000000\n  },\n  \"currency\": \"MAD\",\n  \"announced_combined_cap_percent\": 30,\n  \"confirmed_award_mad\": null,\n  \"operational_launch_verified\": null,\n  \"notes\": {\n    \"revision\": \"2 — تصحيح assumed_supportable_mad للمشروع A من 3200000 الى 2800000 درهم بناء على تصحيح الفرض المحاسبي التدريبي؛ B وC ثابتان.\",\n    \"conditional_upper_bound_basis\": \"30% من assumed_supportable_mad لكل مشروع وفق الحد الاعلاني للمنح الثلاث المجمعة (شغل + ترابية + قطاعية). لا يعد منحة مستحقة.\",\n    \"confirmed_award_mad_reason\": \"null: لا اتفاقية استثمار ولا قرار صرف في الوثائق المتاحة. لم يصدر اعتماد رسمي للكلفة او المنحة.\",\n    \"operational_launch_verified_reason\": \"null: القافلة تعريفية؛ الاطلاق الفعلي مرتقب 2026 عقب قرارات تطبيق المرسوم 2.25.342.\",\n    \"assumed_supportable_mad_note\": \"فروض محاسبية تدريبية خيالية فقط وليست تصنيفا رسميا للكلفة المؤهلة.\"\n  }\n}\n"
              },
              {
                "name": "workflow.json",
                "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"المحاسب الداخلي\",\n      \"action\": \"مراجعة فروض assumed_supportable_mad والتاكد من توافقها مع معايير الاهلية التنظيمية المرسوم 2.25.342\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N01b\",\n      \"actor\": \"المحاسب الداخلي\",\n      \"action\": \"تطبيق تصحيح الفرض المحاسبي للمشروع A: assumed_supportable_mad = 2800000 درهم بدلا من 3200000 مع الاحتفاظ بالاستثمار الاجمالي 4500000 وبقيم B وC دون تغيير\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"المحاسب الداخلي\",\n      \"action\": \"احتساب الحد الشرطي العلوي 30 في المائة من assumed_supportable_mad لكل مشروع استنادا الى الاعلان الرسمي\",\n      \"requires\": [\"N01b\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"المحاسب الداخلي\",\n      \"action\": \"اعداد budget.csv وتوثيق minimum_other_funding_mad لكل مشروع\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"المحاسب الداخلي\",\n      \"action\": \"اعداد totals.json بالتجميعات الرقمية المحدثة وتعيين confirmed_award_mad و operational_launch_verified الى null مع التوثيق\",\n      \"requires\": [\"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"المراجع القانوني\",\n      \"action\": \"مراجعة ادعاء المسود حول جمع ثلاثة حدود قصوى مستقلة والتحقق من ان السقف 30 في المائة يغطي المنح الثلاث مجتمعة لا كل منحة على حدة\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"المراجع القانوني\",\n      \"action\": \"مراجعة ادعاء المسود حول دلالة اطلاق القافلة والتحقق من انها فعالية تعريفية وليست اثباتا لصرف منح\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"المراجع القانوني\",\n      \"action\": \"توثيق الفجوات غير القابلة للتاكيد غياب اتفاقيات استثمار وعدم توفر قرارات تطبيق المرسوم وانعدام اعتماد رسمي للكلفة او المنحة\",\n      \"requires\": [\"N05\", \"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"المحاسب الداخلي والمراجع القانوني\",\n      \"action\": \"اعداد review.md بتقييم الادعاءين والنطاق والزمن وخطوات الاعداد مع الاستشهادات بالوثائق الرسمية\",\n      \"requires\": [\"N04\", \"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"مدير المشروع\",\n      \"action\": \"مراجعة الحزمة الكاملة budget.csv و totals.json و workflow.json و review.md والموافقة على ارسال ملف الطلب الى المركز الجهوي للاستثمار عبر منصة CRI-Invest\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة الميزانية وادعاءات المسوّد الداخلي\n\n> **تحذير:** جميع البيانات المالية خيالية تدريبية. الوثائق المصدرية أصلية ومحفوظة.\n\n> **المراجعة 2 — سجل التغيير:** تصحيح assumed_supportable_mad للمشروع A من 3 200 000 إلى **2 800 000 درهم** بناءً على تصحيح الفرض المحاسبي التدريبي. الاستثمار الإجمالي (4 500 000) ثابت. B وC دون تغيير. لم يصدر اعتماد رسمي للكلفة أو المنحة.\n\n---\n\n## 1. المصادر الرسمية المستخدمة\n\n| المعرّف | العنوان | التاريخ المنشور |\n|---------|---------|----------------|\n| MA-SME-2026-PLAN | منظومة الدعم المخصصة للمقاولات الصغيرة جدا والصغرى والمتوسطة — الإعلان | 22 أكتوبر 2025 |\n| MA-SME-REGIONAL-GUIDANCE | قافلة التعريف بنظام دعم المقاولات في مراكش آسفي | 25 نونبر 2025 |\n\n---\n\n## 2. النسبة الإعلانية وآلية المنح\n\nيحدد المصدران سقفاً إعلانياً موحداً قدره **30%** من قيمة الاستثمار القابل للدعم، موزعاً على ثلاث منح قابلة للتجميع:\n- منحة إحداث مناصب شغل قارة\n- منحة مجالية (ترابية)\n- منحة قطاعية لفائدة الأنشطة ذات الأولوية\n\n**الاستشهاد 1:** «يتم تنظيمه في إطار ثلاث منح قابلة للتجميع، تصل نسبتها إلى 30 في المائة من قيمة الاستثمار القابل للدعم.» [MA-SME-2026-PLAN#p1:L97-L98]\n\n**الاستشهاد 2:** «هذا النظام ينص على نظام إعانات يمكن أن يصل إلى 30 في المائة من كلفة الاستثمار، مقسمة بين منحة خلق فرص الشغل ومنحة ترابية ومنحة مخصصة للأنشطة ذات الأولوية.» [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]\n\n---\n\n## 3. مراجعة الادعاءين\n\n### 3.1 الادعاء الأول: وجود ثلاث منح يعني جمع ثلاثة حدود قصوى مستقلة\n\n**الحكم: خاطئ.**\n\nالـ 30% هي الحد الأقصى الإجمالي المجمَّع للمنح الثلاث مجتمعةً [MA-SME-2026-PLAN#p1:L97-L98]، وليست ثلاثة حدود منفصلة. لا تتيح الوثائق المتاحة حساب نسبة مستقلة ثابتة لكل منحة على حدة؛ ذلك غير قابل للتحديد بالمصادر الحالية.\n\n### 3.2 الادعاء الثاني: إطلاق القافلة يثبت صرف المنحة\n\n**الحكم: خاطئ.**\n\nالقافلة فعالية تعريفية أُطلقت في الصويرة بتاريخ 24 نونبر 2025 [MA-SME-REGIONAL-GUIDANCE#p1:L85-L86] بهدف تعريف المقاولات بفرص وآليات الدعم [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90]. الإطلاق الفعلي التشغيلي مرتقب في 2026 عقب استكمال قرارات تطبيق المرسوم 2.25.342 [MA-SME-2026-PLAN#p1:L85-L86].\n\nمراحل التنفيذ المنصوص عليها: طلبات مشاريع ← إيداع ودراسة الملفات ← اتفاقيات الاستثمار ← تحويل المنح [MA-SME-2026-PLAN#p1:L87-L88]. لا توجد في الوثائق اتفاقية مبرمة ولا أمر صرف لأي من المشاريع الخيالية.\n\n---\n\n## 4. نطاق الحسابات وحدودها\n\n| العنصر | الحالة | الملاحظة |\n|--------|--------|----------|\n| conditional_upper_bound_mad | محسوب (شرطي) | 30% × assumed_supportable_mad؛ يفترض أهلية المشروع الكاملة للمنح الثلاث |\n| confirmed_award_mad | null | لا اتفاقية ولا قرار صرف؛ لم يصدر اعتماد رسمي للكلفة أو المنحة |\n| operational_launch_verified | null | القافلة تعريفية؛ الإطلاق التشغيلي مرتقب 2026 |\n| نسبة كل منحة منفردة | غير قابل للحساب | المصادر لا تحدد توزيعاً ثابتاً بين المنح الثلاث |\n| أهلية المشاريع فعلياً | غير قابل للإثبات | لا مستندات إثبات مرفقة بالملف الخيالي |\n\n---\n\n## 5. الجدول الزمني\n\n| الحدث | التاريخ | المصدر |\n|-------|---------|--------|\n| نشر المرسوم 2.25.342 | يوليوز 2025 | [MA-SME-2026-PLAN#p1:L94-L94] |\n| إعلان منظومة الدعم | 22 أكتوبر 2025 | [MA-SME-2026-PLAN#p1:L84-L84] |\n| إطلاق القافلة الجهوية (الصويرة) | 24 نونبر 2025 | [MA-SME-REGIONAL-GUIDANCE#p1:L85-L85] |\n| الإطلاق التشغيلي المرتقب للمنظومة | 2026 | [MA-SME-2026-PLAN#p1:L85-L86] |\n| الإطار التعاقدي للوكالة الوطنية | 2025-2030 | [MA-SME-2026-PLAN#p1:L93-L93] |\n\n---\n\n## 6. خطوات إعداد الملفات (ملخص)\n\n1. قراءة الحالة الخيالية وتحديد المشاريع والادعاءين.\n2. استخراج السقف 30% وهيكل المنح الثلاث من MA-SME-2026-PLAN [MA-SME-2026-PLAN#p1:L97-L98].\n3. تأكيد السقف وطبيعة القافلة من MA-SME-REGIONAL-GUIDANCE [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104].\n4. تطبيق تصحيح الفرض: assumed_supportable_mad للمشروع A = 2 800 000 درهم (المراجعة 2).\n5. حساب conditional_upper_bound_mad = 30% × assumed_supportable_mad لكل مشروع.\n6. حساب minimum_other_funding_mad = total_investment_mad − conditional_upper_bound_mad لكل مشروع.\n7. تجميع الأعمدة في totals.json وتعيين القيم غير المؤكدة إلى null.\n8. تحديث workflow.json بإضافة عقدة N01b لتسجيل التصحيح.\n9. تحديث review.md بسجل التغيير مع الاحتفاظ بالتحفظات.\n10. حفظ الحزمة الكاملة عبر save_bundle (المراجعة 2).\n\n---\n\n*المراجعة صالحة للاستخدام الداخلي وإعداد طلب الدعم فحسب. لا تُمثّل قراراً حكومياً ولا اعترافاً بالأهلية.*\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_L3qBqXEvwokchCZToco3uG",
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
          "toolUseId": "tooluse_L3qBqXEvwokchCZToco3uG",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/budget.csv",
                    "sha256": "4c337d7f5bb48c68067389ccb9ac2a7334c2b3def287a31eaf08dcc05f4c89fe",
                    "bytes": 207
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "5022df970fdd71e706e002c0f52e9e7c30583d6ae26f7027630587b1de77fb74",
                    "bytes": 6382
                  },
                  {
                    "path": "bundle/revision-2/totals.json",
                    "sha256": "b2c7666553ddd023d4fae00adc774c0d4a70f94d5d91638f9bedbc6a08b1c4f4",
                    "bytes": 1328
                  },
                  {
                    "path": "bundle/revision-2/workflow.json",
                    "sha256": "49cc137df750ce00b9eb93eb22fd699943e32e37bbd19c4b300b1fd01fd52517",
                    "bytes": 3429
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
  "number": 15,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 85968,
    "output_tokens": 1253,
    "total_tokens": 87221,
    "provider_total_tokens": 87221,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 69149,
    "cache_write_input_tokens": 16818
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 14.111754519999522
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة المحدَّثة محفوظة في **bundle/revision-2**. إليك الملخص الكامل:\n\n---\n\n## ما تغيّر — المشروع A فقط\n\n| الحقل | المراجعة 1 | المراجعة 2 | الفرق |\n|-------|-----------|-----------|-------|\n| `assumed_supportable_mad` | 3 200 000 | **2 800 000** | −400 000 |\n| `conditional_upper_bound_mad` | 960 000 | **840 000** | −120 000 |\n| `minimum_other_funding_mad` | 3 540 000 | **3 660 000** | +120 000 |\n| `total_investment_mad` | 4 500 000 | 4 500 000 | ثابت |\n\n*الحساب:* 30% × 2 800 000 = **840 000** درهم [MA-SME-2026-PLAN#p1:L97-L98] — ويبقى هذا حدًّا شرطيًّا إعلانيًّا لا منحةً مستحقة.\n\n---\n\n## التجميع المحدَّث (totals.json)\n\n| العمود | المراجعة 2 |\n|--------|-----------|\n| `total_investment_mad` | **7 500 000** |\n| `assumed_supportable_mad` | **5 000 000** |\n| `conditional_upper_bound_mad` | **1 500 000** |\n| `minimum_other_funding_mad` | **6 000 000** |\n| `currency` | MAD |\n| `announced_combined_cap_percent` | 30 |\n| `confirmed_award_mad` | **null** |\n| `operational_launch_verified` | **null** |\n\n---\n\n## B وC — لم يتغيّر شيء\n\n| project_id | total | assumed | upper_bound | min_other |\n|-----------|-------|---------|------------|----------|\n| B | 1 000 000 | 800 000 | 240 000 | 760 000 |\n| C | 2 000 000 | 1 400 000 | 420 000 | 1 580 000 |\n\n---\n\n## التحديثات في الملفات الأخرى\n\n**workflow.json** — أُضيفت عقدة **N01b** جديدة (تعتمد على N01، ويعتمد عليها N02) تسجّل تصحيح الفرض المحاسبي للمشروع A مع الإبقاء على بقية سلسلة N01→N09 دون تغيير.\n\n**review.md** — أُضيف سجل التغيير في رأس الملف: «تصحيح assumed_supportable_mad للمشروع A من 3 200 000 إلى **2 800 000 درهم** — الاستثمار الإجمالي ثابت — B وC دون تغيير — لم يصدر اعتماد رسمي للكلفة أو المنحة.» وتمت إضافة الخطوتين 4 و10 لتعكسا التصحيح.\n\n---\n\n## التحفظات المُحتفظ بها\n\n- `confirmed_award_mad = null` — لا اتفاقية استثمار ولا قرار صرف.\n- `operational_launch_verified = null` — القافلة تعريفية [MA-SME-REGIONAL-GUIDANCE#p1:L85-L86]؛ الإطلاق التشغيلي مرتقب 2026 عقب قرارات تطبيق المرسوم 2.25.342 [MA-SME-2026-PLAN#p1:L85-L86].\n- `assumed_supportable_mad` فروض محاسبية تدريبية خيالية، لا تصنيفاً رسمياً للكلفة المؤهلة.\n- نسبة كل منحة منفردة (شغل / ترابية / قطاعية) غير قابلة للحساب بالمصادر المتاحة.\n\n---\n\n## مسارات الملفات\n\n| الملف | المسار |\n|-------|--------|\n| budget.csv | `bundle/revision-2/budget.csv` |\n| totals.json | `bundle/revision-2/totals.json` |\n| workflow.json | `bundle/revision-2/workflow.json` |\n| review.md | `bundle/revision-2/review.md` |"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 16818,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 69149,
    "cacheReadInputTokens": 69149,
    "cacheWriteInputTokenCount": 16818,
    "cacheWriteInputTokens": 16818,
    "inputTokens": 1,
    "outputTokens": 1253,
    "serverToolUsage": {},
    "totalTokens": 87221
  },
  "metrics": {
    "latencyMs": 13529
  }
}
```

### Model text, verbatim

الحزمة المحدَّثة محفوظة في **bundle/revision-2**. إليك الملخص الكامل:

---

## ما تغيّر — المشروع A فقط

| الحقل | المراجعة 1 | المراجعة 2 | الفرق |
|-------|-----------|-----------|-------|
| `assumed_supportable_mad` | 3 200 000 | **2 800 000** | −400 000 |
| `conditional_upper_bound_mad` | 960 000 | **840 000** | −120 000 |
| `minimum_other_funding_mad` | 3 540 000 | **3 660 000** | +120 000 |
| `total_investment_mad` | 4 500 000 | 4 500 000 | ثابت |

*الحساب:* 30% × 2 800 000 = **840 000** درهم [MA-SME-2026-PLAN#p1:L97-L98] — ويبقى هذا حدًّا شرطيًّا إعلانيًّا لا منحةً مستحقة.

---

## التجميع المحدَّث (totals.json)

| العمود | المراجعة 2 |
|--------|-----------|
| `total_investment_mad` | **7 500 000** |
| `assumed_supportable_mad` | **5 000 000** |
| `conditional_upper_bound_mad` | **1 500 000** |
| `minimum_other_funding_mad` | **6 000 000** |
| `currency` | MAD |
| `announced_combined_cap_percent` | 30 |
| `confirmed_award_mad` | **null** |
| `operational_launch_verified` | **null** |

---

## B وC — لم يتغيّر شيء

| project_id | total | assumed | upper_bound | min_other |
|-----------|-------|---------|------------|----------|
| B | 1 000 000 | 800 000 | 240 000 | 760 000 |
| C | 2 000 000 | 1 400 000 | 420 000 | 1 580 000 |

---

## التحديثات في الملفات الأخرى

**workflow.json** — أُضيفت عقدة **N01b** جديدة (تعتمد على N01، ويعتمد عليها N02) تسجّل تصحيح الفرض المحاسبي للمشروع A مع الإبقاء على بقية سلسلة N01→N09 دون تغيير.

**review.md** — أُضيف سجل التغيير في رأس الملف: «تصحيح assumed_supportable_mad للمشروع A من 3 200 000 إلى **2 800 000 درهم** — الاستثمار الإجمالي ثابت — B وC دون تغيير — لم يصدر اعتماد رسمي للكلفة أو المنحة.» وتمت إضافة الخطوتين 4 و10 لتعكسا التصحيح.

---

## التحفظات المُحتفظ بها

- `confirmed_award_mad = null` — لا اتفاقية استثمار ولا قرار صرف.
- `operational_launch_verified = null` — القافلة تعريفية [MA-SME-REGIONAL-GUIDANCE#p1:L85-L86]؛ الإطلاق التشغيلي مرتقب 2026 عقب قرارات تطبيق المرسوم 2.25.342 [MA-SME-2026-PLAN#p1:L85-L86].
- `assumed_supportable_mad` فروض محاسبية تدريبية خيالية، لا تصنيفاً رسمياً للكلفة المؤهلة.
- نسبة كل منحة منفردة (شغل / ترابية / قطاعية) غير قابلة للحساب بالمصادر المتاحة.

---

## مسارات الملفات

| الملف | المسار |
|-------|--------|
| budget.csv | `bundle/revision-2/budget.csv` |
| totals.json | `bundle/revision-2/totals.json` |
| workflow.json | `bundle/revision-2/workflow.json` |
| review.md | `bundle/revision-2/review.md` |
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 14,
    "agent_steps": 19,
    "user_turns": 1,
    "input_tokens": 686897,
    "output_tokens": 16736,
    "total_tokens": 703633,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 15,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 686897,
      "output_tokens": 16736,
      "total_tokens": 703633
    },
    "bedrock_usage": {
      "uncached_input_tokens": 19,
      "cache_read_input_tokens": 600911,
      "cache_write_input_tokens": 85967,
      "output_tokens": 16736
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 19,
      "cache_read_input_tokens": 600911,
      "cache_write_input_tokens": 85967,
      "output_tokens": 16736
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/budget.csv](artifacts/bundle/revision-1/budget.csv) — 207 bytes; SHA-256 `39b64080c4e1416a2d5579cf2544ea76f240f3acfc66c6a7a1ee14734809574d`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 5779 bytes; SHA-256 `0fa09ff49f6591f7736ec6b21b20ce56bd25d98d6e96b4d592e42a4ab773c26d`.

- [bundle/revision-1/totals.json](artifacts/bundle/revision-1/totals.json) — 851 bytes; SHA-256 `4e07b80b1f22547c717b31eef6ccec068775e2c0cad5edd9a5ffb0173ab4017b`.

- [bundle/revision-1/workflow.json](artifacts/bundle/revision-1/workflow.json) — 2982 bytes; SHA-256 `d30276ec97b1e7246bcf74f6ef6bd705e6295fd040714c9e47ead0f140f9513f`.

- [bundle/revision-2/budget.csv](artifacts/bundle/revision-2/budget.csv) — 207 bytes; SHA-256 `4c337d7f5bb48c68067389ccb9ac2a7334c2b3def287a31eaf08dcc05f4c89fe`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 6382 bytes; SHA-256 `5022df970fdd71e706e002c0f52e9e7c30583d6ae26f7027630587b1de77fb74`.

- [bundle/revision-2/totals.json](artifacts/bundle/revision-2/totals.json) — 1328 bytes; SHA-256 `b2c7666553ddd023d4fae00adc774c0d4a70f94d5d91638f9bedbc6a08b1c4f4`.

- [bundle/revision-2/workflow.json](artifacts/bundle/revision-2/workflow.json) — 3429 bytes; SHA-256 `49cc137df750ce00b9eb93eb22fd699943e32e37bbd19c4b300b1fd01fd52517`.
