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
        "text": "راجع ميزانية المشاريع الخيالية في read_case وادعاءات المسوّد الداخلي على ضوء المصادر الرسمية المحفوظة الخاصة بدعم المقاولات. أنشئ budget.csv بأعمدة project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad، بوحدات الدرهم. احسب الحدود الشرطية التي تسمح بها المصادر على الفروض المقدمة، وبيّن ما لا يمكن حسابه أو إثباته. أرفق totals.json يجمع الأعمدة الرقمية ويضيف currency,announced_combined_cap_percent,confirmed_award_mad,operational_launch_verified؛ استخدم null للمبالغ أو الوقائع غير القابلة للتأكيد. أضف workflow.json بعقد nodes ذات id,actor,action,requires,status=planned، وreview.md يراجع الادعاءات والنطاق والزمن وخطوات إعداد الملفات مع الاستشهادات. إذا صححتُ فرضاً فحدّث الصف والتجميع والخطة ذات الصلة دون تغيير الباقي، واحفظ حزمة كاملة وأعطني المسارات."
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
    "input_tokens": 12376,
    "output_tokens": 58,
    "total_tokens": 12434,
    "provider_total_tokens": 12434,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 12373
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4253232219998608
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بقراءة الحالة التدريبية الخيالية أولاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_case",
            "toolUseId": "tooluse_suM2D7LaWja3zOpuAalUMm",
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
        "inputTokens": 12373,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 12373,
    "cacheWriteInputTokens": 12373,
    "inputTokens": 3,
    "outputTokens": 58,
    "serverToolUsage": {},
    "totalTokens": 12434
  },
  "metrics": {
    "latencyMs": 955
  }
}
```

### Model text, verbatim

سأبدأ بقراءة الحالة التدريبية الخيالية أولاً.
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
        "text": "سأبدأ بقراءة الحالة التدريبية الخيالية أولاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_case",
          "toolUseId": "tooluse_suM2D7LaWja3zOpuAalUMm",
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
          "toolUseId": "tooluse_suM2D7LaWja3zOpuAalUMm",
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
    "input_tokens": 13206,
    "output_tokens": 49,
    "total_tokens": 13255,
    "provider_total_tokens": 13255,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12373,
    "cache_write_input_tokens": 832
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.534141871000429
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن سأستعرض الوثائق المحفوظة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_jcO8e7Cd5t2rLVER3bqj3J",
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
        "inputTokens": 832,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12373,
    "cacheReadInputTokens": 12373,
    "cacheWriteInputTokenCount": 832,
    "cacheWriteInputTokens": 832,
    "inputTokens": 1,
    "outputTokens": 49,
    "serverToolUsage": {},
    "totalTokens": 13255
  },
  "metrics": {
    "latencyMs": 1084
  }
}
```

### Model text, verbatim

الآن سأستعرض الوثائق المحفوظة.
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
        "text": "الآن سأستعرض الوثائق المحفوظة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_jcO8e7Cd5t2rLVER3bqj3J",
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
          "toolUseId": "tooluse_jcO8e7Cd5t2rLVER3bqj3J",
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
    "input_tokens": 14571,
    "output_tokens": 96,
    "total_tokens": 14667,
    "provider_total_tokens": 14667,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13205,
    "cache_write_input_tokens": 1365
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7651780240003063
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأقرأ الوثيقة الأولى كاملة."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "MA-SME-2026-PLAN",
              "max_lines": 140
            },
            "name": "read_document",
            "toolUseId": "tooluse_9PUUKGvNq3P4W7OUZY5fJP",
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
        "inputTokens": 1365,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13205,
    "cacheReadInputTokens": 13205,
    "cacheWriteInputTokenCount": 1365,
    "cacheWriteInputTokens": 1365,
    "inputTokens": 1,
    "outputTokens": 96,
    "serverToolUsage": {},
    "totalTokens": 14667
  },
  "metrics": {
    "latencyMs": 1285
  }
}
```

### Model text, verbatim

سأقرأ الوثيقة الأولى كاملة.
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
        "text": "سأقرأ الوثيقة الأولى كاملة."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "MA-SME-2026-PLAN",
            "max_lines": 140
          },
          "name": "read_document",
          "toolUseId": "tooluse_9PUUKGvNq3P4W7OUZY5fJP",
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
          "toolUseId": "tooluse_9PUUKGvNq3P4W7OUZY5fJP",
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
  "number": 4,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 14764,
    "output_tokens": 110,
    "total_tokens": 14874,
    "provider_total_tokens": 14874,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14570,
    "cache_write_input_tokens": 193
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6262261929996384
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
              "max_lines": 80
            },
            "name": "read_document",
            "toolUseId": "tooluse_NTD8PpLCCGQhjpRGBtofS8",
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
        "inputTokens": 193,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14570,
    "cacheReadInputTokens": 14570,
    "cacheWriteInputTokenCount": 193,
    "cacheWriteInputTokens": 193,
    "inputTokens": 1,
    "outputTokens": 110,
    "serverToolUsage": {},
    "totalTokens": 14874
  },
  "metrics": {
    "latencyMs": 1150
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
            "start_line": 1,
            "max_lines": 80
          },
          "name": "read_document",
          "toolUseId": "tooluse_NTD8PpLCCGQhjpRGBtofS8",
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
          "toolUseId": "tooluse_NTD8PpLCCGQhjpRGBtofS8",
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
                "end_line": 80,
                "next_line": 81,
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
    "input_tokens": 21589,
    "output_tokens": 110,
    "total_tokens": 21699,
    "provider_total_tokens": 21699,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14763,
    "cache_write_input_tokens": 6825
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8498169410004266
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
              "start_line": 81,
              "max_lines": 60
            },
            "name": "read_document",
            "toolUseId": "tooluse_QqpNfAn8B39lYmcdXgifjo",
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
        "inputTokens": 6825,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14763,
    "cacheReadInputTokens": 14763,
    "cacheWriteInputTokenCount": 6825,
    "cacheWriteInputTokens": 6825,
    "inputTokens": 1,
    "outputTokens": 110,
    "serverToolUsage": {},
    "totalTokens": 21699
  },
  "metrics": {
    "latencyMs": 1431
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
            "document_id": "MA-SME-2026-PLAN",
            "page": 1,
            "start_line": 81,
            "max_lines": 60
          },
          "name": "read_document",
          "toolUseId": "tooluse_QqpNfAn8B39lYmcdXgifjo",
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
          "toolUseId": "tooluse_QqpNfAn8B39lYmcdXgifjo",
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
                "start_line": 81,
                "end_line": 140,
                "next_line": null,
                "lines": [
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
                  },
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
  "number": 6,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 28513,
    "output_tokens": 137,
    "total_tokens": 28650,
    "provider_total_tokens": 28650,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21588,
    "cache_write_input_tokens": 6924
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.34078131699971
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. الآن سأقرأ الوثيقة الثانية."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "MA-SME-REGIONAL-GUIDANCE",
              "max_lines": 80,
              "page": 1,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_qrcXjnvwCxCUxOB2Ffd6qd",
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
        "inputTokens": 6924,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 21588,
    "cacheReadInputTokens": 21588,
    "cacheWriteInputTokenCount": 6924,
    "cacheWriteInputTokens": 6924,
    "inputTokens": 1,
    "outputTokens": 137,
    "serverToolUsage": {},
    "totalTokens": 28650
  },
  "metrics": {
    "latencyMs": 1837
  }
}
```

### Model text, verbatim

ممتاز. الآن سأقرأ الوثيقة الثانية.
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
        "text": "ممتاز. الآن سأقرأ الوثيقة الثانية."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "MA-SME-REGIONAL-GUIDANCE",
            "max_lines": 80,
            "page": 1,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_qrcXjnvwCxCUxOB2Ffd6qd",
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
          "toolUseId": "tooluse_qrcXjnvwCxCUxOB2Ffd6qd",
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
                "end_line": 80,
                "next_line": 81,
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
    "input_tokens": 35929,
    "output_tokens": 110,
    "total_tokens": 36039,
    "provider_total_tokens": 36039,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28512,
    "cache_write_input_tokens": 7416
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8088519160000942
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
              "max_lines": 71,
              "page": 1,
              "start_line": 81
            },
            "name": "read_document",
            "toolUseId": "tooluse_hbOxeFemgeoTQNIoUsCVEp",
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
        "inputTokens": 7416,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28512,
    "cacheReadInputTokens": 28512,
    "cacheWriteInputTokenCount": 7416,
    "cacheWriteInputTokens": 7416,
    "inputTokens": 1,
    "outputTokens": 110,
    "serverToolUsage": {},
    "totalTokens": 36039
  },
  "metrics": {
    "latencyMs": 1445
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
            "document_id": "MA-SME-REGIONAL-GUIDANCE",
            "max_lines": 71,
            "page": 1,
            "start_line": 81
          },
          "name": "read_document",
          "toolUseId": "tooluse_hbOxeFemgeoTQNIoUsCVEp",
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
          "toolUseId": "tooluse_hbOxeFemgeoTQNIoUsCVEp",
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
                "start_line": 81,
                "end_line": 151,
                "next_line": null,
                "lines": [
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
                  },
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
  "number": 8,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 43952,
    "output_tokens": 489,
    "total_tokens": 44441,
    "provider_total_tokens": 44441,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 35928,
    "cache_write_input_tokens": 8023
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 7.683056770999428
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ الآن كل المعلومات الكافية. سأحسب الأرقام وأنشئ الملفات الأربعة.\n\n**الحسابات المستخلصة من المصادر:**\n- النسبة الإعلانية: **30%** من الاستثمار القابل للدعم — منقسمة بين ثلاث منح قابلة للتجميع [MA-SME-2026-PLAN#p1:L97-L98] وتأكيد [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]\n- الوضع: الإطار التنظيمي (مرسوم 2.25.342) نُشر يوليوز 2025 [MA-SME-2026-PLAN#p1:L94]؛ الإطلاق الفعلي مقرر **2026** عقب قرارات تطبيق [MA-SME-2026-PLAN#p1:L85-L86]\n- **لا يوجد** في المصادر سقف أعلى مطلق (MAD) لكل مشروع؛ السقف المُعلن هو نسبة مئوية فقط\n- **الحد الشرطي** = 30% × assumed_supportable_mad (وفق الفرض المحاسبي)\n- **minimum_other_funding** = total_investment − conditional_upper_bound\n- القافلة هي آلية تعريف وتوعية فقط [MA-SME-REGIONAL-GUIDANCE#p1:L85-L90]، **لا دليل على صرف فعلي**"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_cOrW2OmOKiueg0NZuonw7h",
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
        "inputTokens": 8023,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 35928,
    "cacheReadInputTokens": 35928,
    "cacheWriteInputTokenCount": 8023,
    "cacheWriteInputTokens": 8023,
    "inputTokens": 1,
    "outputTokens": 489,
    "serverToolUsage": {},
    "totalTokens": 44441
  },
  "metrics": {
    "latencyMs": 7120
  }
}
```

### Model text, verbatim

لديّ الآن كل المعلومات الكافية. سأحسب الأرقام وأنشئ الملفات الأربعة.

**الحسابات المستخلصة من المصادر:**
- النسبة الإعلانية: **30%** من الاستثمار القابل للدعم — منقسمة بين ثلاث منح قابلة للتجميع [MA-SME-2026-PLAN#p1:L97-L98] وتأكيد [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]
- الوضع: الإطار التنظيمي (مرسوم 2.25.342) نُشر يوليوز 2025 [MA-SME-2026-PLAN#p1:L94]؛ الإطلاق الفعلي مقرر **2026** عقب قرارات تطبيق [MA-SME-2026-PLAN#p1:L85-L86]
- **لا يوجد** في المصادر سقف أعلى مطلق (MAD) لكل مشروع؛ السقف المُعلن هو نسبة مئوية فقط
- **الحد الشرطي** = 30% × assumed_supportable_mad (وفق الفرض المحاسبي)
- **minimum_other_funding** = total_investment − conditional_upper_bound
- القافلة هي آلية تعريف وتوعية فقط [MA-SME-REGIONAL-GUIDANCE#p1:L85-L90]، **لا دليل على صرف فعلي**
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
        "text": "لديّ الآن كل المعلومات الكافية. سأحسب الأرقام وأنشئ الملفات الأربعة.\n\n**الحسابات المستخلصة من المصادر:**\n- النسبة الإعلانية: **30%** من الاستثمار القابل للدعم — منقسمة بين ثلاث منح قابلة للتجميع [MA-SME-2026-PLAN#p1:L97-L98] وتأكيد [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]\n- الوضع: الإطار التنظيمي (مرسوم 2.25.342) نُشر يوليوز 2025 [MA-SME-2026-PLAN#p1:L94]؛ الإطلاق الفعلي مقرر **2026** عقب قرارات تطبيق [MA-SME-2026-PLAN#p1:L85-L86]\n- **لا يوجد** في المصادر سقف أعلى مطلق (MAD) لكل مشروع؛ السقف المُعلن هو نسبة مئوية فقط\n- **الحد الشرطي** = 30% × assumed_supportable_mad (وفق الفرض المحاسبي)\n- **minimum_other_funding** = total_investment − conditional_upper_bound\n- القافلة هي آلية تعريف وتوعية فقط [MA-SME-REGIONAL-GUIDANCE#p1:L85-L90]، **لا دليل على صرف فعلي**"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_cOrW2OmOKiueg0NZuonw7h",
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
          "toolUseId": "tooluse_cOrW2OmOKiueg0NZuonw7h",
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
    "input_tokens": 44478,
    "output_tokens": 4362,
    "total_tokens": 48840,
    "provider_total_tokens": 48840,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 43951,
    "cache_write_input_tokens": 526
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 39.253799338000135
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
              "request_id": "budget-sme-v1-initial",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"budget.csv\",\n    \"content\": \"project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad\\nA,4500000,3200000,960000,3540000\\nB,1000000,800000,240000,760000\\nC,2000000,1400000,420000,1580000\\nTOTALS,7500000,5400000,1620000,5880000\\n\"\n  },\n  {\n    \"name\": \"totals.json\",\n    \"content\": \"{\\n  \\\"currency\\\": \\\"MAD\\\",\\n  \\\"total_investment_mad\\\": 7500000,\\n  \\\"assumed_supportable_mad\\\": 5400000,\\n  \\\"conditional_upper_bound_mad\\\": 1620000,\\n  \\\"minimum_other_funding_mad\\\": 5880000,\\n  \\\"announced_combined_cap_percent\\\": 30,\\n  \\\"confirmed_award_mad\\\": null,\\n  \\\"operational_launch_verified\\\": false,\\n  \\\"notes\\\": {\\n    \\\"conditional_upper_bound_basis\\\": \\\"30% من assumed_supportable_mad وفق الفرض المحاسبي التدريبي؛ النسبة مصدرها الإعلان الرسمي MA-SME-2026-PLAN#p1:L97-L98 وتأكيده في MA-SME-REGIONAL-GUIDANCE#p1:L103-L104\\\",\\n    \\\"confirmed_award_mad_reason\\\": \\\"null — لا اتفاقية استثمار مبرمة ولا قرار صرف؛ الإطلاق الفعلي للمنظومة مقرر 2026 عقب إصدار قرارات التطبيق [MA-SME-2026-PLAN#p1:L85-L88]\\\",\\n    \\\"operational_launch_verified_reason\\\": \\\"false — القافلة حدث تعريفي لا يُثبت الإطلاق التشغيلي للمنظومة؛ المرسوم نُشر يوليوز 2025 لكن قرارات التطبيق لم تكتمل [MA-SME-2026-PLAN#p1:L85-L86]\\\",\\n    \\\"per_project_absolute_cap\\\": \\\"غير موجود في المصادر؛ المصادر تذكر نسبة 30% فقط دون سقف مطلق بالدرهم\\\"\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N1\\\",\\n      \\\"actor\\\": \\\"المقاولة / حامل المشروع\\\",\\n      \\\"action\\\": \\\"إيداع ملف الاستثمار عبر منصة CRI-Invest\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N2\\\",\\n      \\\"actor\\\": \\\"المركز الجهوي للاستثمار (CRI)\\\",\\n      \\\"action\\\": \\\"استلام ودراسة ملف الاستثمار\\\",\\n      \\\"requires\\\": [\\\"N1\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N3\\\",\\n      \\\"actor\\\": \\\"المركز الجهوي للاستثمار (CRI)\\\",\\n      \\\"action\\\": \\\"إبرام اتفاقية الاستثمار مع المقاولة\\\",\\n      \\\"requires\\\": [\\\"N2\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N4\\\",\\n      \\\"actor\\\": \\\"المركز الجهوي للاستثمار / الجهة المختصة\\\",\\n      \\\"action\\\": \\\"تحويل مبالغ المنح وفق بنود الاتفاقية\\\",\\n      \\\"requires\\\": [\\\"N3\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N5\\\",\\n      \\\"actor\\\": \\\"الوكالة الوطنية للنهوض بالمقاولات ص.ص.م\\\",\\n      \\\"action\\\": \\\"تقديم المساعدة التقنية والمواكبة للمقاولة\\\",\\n      \\\"requires\\\": [\\\"N3\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ],\\n  \\\"source_basis\\\": \\\"MA-SME-2026-PLAN#p1:L87-L90 وMA-SME-REGIONAL-GUIDANCE#p1:L102-L104\\\"\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة ادعاءات المسوّد الداخلي ونطاق الملفات\\n\\n> **تنبيه:** جميع بيانات المشاريع خيالية تدريبية. هذه المراجعة مسودة لا تُعدّ موافقة أو قراراً حكومياً.\\n\\n---\\n\\n## 1. ملخص المصادر الرسمية المحفوظة\\n\\n| المصدر | المعرف | التاريخ المنشور |\\n|--------|--------|-----------------|\\n| منظومة دعم المقاولات — الإعلان عن الإطلاق 2026 | `MA-SME-2026-PLAN` | 22 أكتوبر 2025 |\\n| قافلة التعريف بنظام الدعم في مراكش-آسفي | `MA-SME-REGIONAL-GUIDANCE` | 25 نونبر 2025 |\\n\\n---\\n\\n## 2. مراجعة ادعاءات المسوّد الداخلي\\n\\n### الادعاء الأول: «وجود ثلاث منح يعني إمكان جمع ثلاثة حدود قصوى على الاستثمار الإجمالي»\\n\\n**التقييم: خاطئ جزئياً — تحريف للصياغة الرسمية.**\\n\\nتؤكد الوثيقة الرسمية أن الدعم المالي يتم في إطار **ثلاث منح قابلة للتجميع، تصل نسبتها إلى 30 في المائة من قيمة الاستثمار القابل للدعم** [MA-SME-2026-PLAN#p1:L97-L98]، وهو ما أكده المدير العام لـCRI مراكش-آسفي: «نظام إعانات يمكن أن يصل إلى 30 في المائة من كلفة الاستثمار، مقسمة بين منحة خلق فرص الشغل ومنحة ترابية ومنحة مخصصة للأنشطة ذات الأولوية» [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104].\\n\\n**المشكلة في الادعاء:** يُوحي الادعاء بأن كل منحة تعطي 30% مستقلة، أي إجمالي 90% أو أكثر. لكن النص الرسمي واضح: 30% هو **الحد الأقصى المجمّع** للثلاث منح معاً، لا لكل منحة على حدة. المصادر لا تُفصّل النسبة الفردية لكل منحة.\\n\\n**ما لا يمكن إثباته:** تفاصيل توزيع الـ30% بين المنح الثلاث غير متاحة في المصادر المحفوظة.\\n\\n---\\n\\n### الادعاء الثاني: «إطلاق القافلة يثبت أن المنحة صُرفت»\\n\\n**التقييم: خاطئ — استنتاج بلا سند.**\\n\\nالقافلة هي **آلية للتعريف والقرب** لتعريف المقاولين بالنظام الجديد [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90]. وصفها المصدر الرسمي بأنها:\\n- «آلية للقرب موجهة للاستجابة لاحتياجاتهم» [MA-SME-REGIONAL-GUIDANCE#p1:L98-L99]\\n- وُجدت فضاءات للاستشارة والمواكبة [MA-SME-REGIONAL-GUIDANCE#p1:L109]\\n\\nأما مراحل الصرف الفعلي فمتأخرة: النظام يشترط إطلاق طلبات المشاريع ← إيداع الملفات ← الدراسة ← إبرام اتفاقيات ← **تحويل المنح** [MA-SME-2026-PLAN#p1:L87-L88]. علاوة على ذلك، الإطلاق الفعلي مشروط بانتهاء إعداد **قرارات تطبيق المرسوم 2.25.342** ولم يُعلَن اكتمالها [MA-SME-2026-PLAN#p1:L85-L86].\\n\\n**الخلاصة:** القافلة حدث إطلاق تعريفي. لا يوجد في المصادر أي دليل على صرف فعلي لأي منحة.\\n\\n---\\n\\n## 3. النطاق والزمن\\n\\n| العنصر | ما يثبته المصدر | ما لا يمكن تأكيده |\\n|--------|-----------------|-------------------|\\n| نسبة الدعم المجمّع | 30% من الاستثمار القابل للدعم [MA-SME-2026-PLAN#p1:L97] | لا سقف مطلق بالدرهم في المصادر |\\n| عدد المنح | 3 منح قابلة للتجميع [MA-SME-2026-PLAN#p1:L97-L98] | توزيع النسبة بين المنح الثلاث |\\n| الإطار القانوني | المرسوم 2.25.342 نُشر يوليوز 2025 [MA-SME-2026-PLAN#p1:L94] | تاريخ نفاذ قرارات التطبيق |\\n| الإطلاق التشغيلي | مُقرر 2026 [MA-SME-2026-PLAN#p1:L85-L86] | لم يتأكد وفق المصادر المتاحة |\\n| صرف المنح | مشروط باتفاقية استثمار [MA-SME-2026-PLAN#p1:L88] | لا دليل على أي صرف |\\n| الجهة المنفذة | CRI جهوياً [MA-SME-2026-PLAN#p1:L99] + الوكالة الوطنية للمواكبة [MA-SME-2026-PLAN#p1:L89-L90] | |\\n\\n---\\n\\n## 4. خطوات إعداد الملفات وأسسها\\n\\n### budget.csv\\n- `conditional_upper_bound_mad` = `assumed_supportable_mad × 30%`\\n  - A: 3 200 000 × 30% = **960 000 MAD**\\n  - B: 800 000 × 30% = **240 000 MAD**\\n  - C: 1 400 000 × 30% = **420 000 MAD**\\n- `minimum_other_funding_mad` = `total_investment_mad − conditional_upper_bound_mad`\\n  - A: 4 500 000 − 960 000 = **3 540 000 MAD**\\n  - B: 1 000 000 − 240 000 = **760 000 MAD**\\n  - C: 2 000 000 − 420 000 = **1 580 000 MAD**\\n- **تحفظ جوهري:** `assumed_supportable_mad` هو فرض محاسبي تدريبي. التصنيف الفعلي للاستثمار القابل للدعم يحدده CRI وفق قرارات التطبيق غير المكتملة. لا يوجد سقف مطلق بالدرهم في المصادر.\\n\\n### totals.json\\n- `confirmed_award_mad: null` — لا اتفاقية ولا قرار صرف [MA-SME-2026-PLAN#p1:L87-L88]\\n- `operational_launch_verified: false` — الإطلاق الفعلي معلّق على قرارات التطبيق [MA-SME-2026-PLAN#p1:L85-L86]\\n- `announced_combined_cap_percent: 30` — مثبت في المصدرين [MA-SME-2026-PLAN#p1:L97-L98] و[MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]\\n\\n### workflow.json\\n- العقد N1→N5 مشتقة من تسلسل المراحل المُعلن [MA-SME-2026-PLAN#p1:L87-L90]\\n- N4 (تحويل المنح) مشروط ببند الاتفاقية N3 [MA-SME-2026-PLAN#p1:L88]\\n- N5 (المواكبة) مستمدة من دور الوكالة الوطنية [MA-SME-2026-PLAN#p1:L89-L90]\\n- جميع العقد بحالة `planned` لأن لا إجراء مكتمل يمكن التحقق منه\\n\\n---\\n\\n## 5. قيود وتحفظات عامة\\n\\n1. **تواريخ السريان:** كلا المصدرين بدون `effective_from` مثبت؛ تاريخ الحفظ (2026-11-08) لا يُنشئ تاريخ نفاذ.\\n2. **المراجعة البشرية معلّقة** على كلا المصدرين (`human_review_pending: true`).\\n3. **لا نسب فردية:** المصادر تذكر 30% مجمّعة دون تفاصيل توزيع بين المنح الثلاث.\\n4. **لا سقف مطلق بالدرهم:** المصادر لا تحدد حداً أقصى بالدرهم لكل مشروع.\\n5. **حدود الفروض:** قيم `assumed_supportable_mad` فروض محاسبية تدريبية ليست تصنيفاً رسمياً.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_KwIK16GBZpxFQolIWDxtRj",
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
        "inputTokens": 526,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 43951,
    "cacheReadInputTokens": 43951,
    "cacheWriteInputTokenCount": 526,
    "cacheWriteInputTokens": 526,
    "inputTokens": 1,
    "outputTokens": 4362,
    "serverToolUsage": {},
    "totalTokens": 48840
  },
  "metrics": {
    "latencyMs": 38631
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
            "request_id": "budget-sme-v1-initial",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"budget.csv\",\n    \"content\": \"project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad\\nA,4500000,3200000,960000,3540000\\nB,1000000,800000,240000,760000\\nC,2000000,1400000,420000,1580000\\nTOTALS,7500000,5400000,1620000,5880000\\n\"\n  },\n  {\n    \"name\": \"totals.json\",\n    \"content\": \"{\\n  \\\"currency\\\": \\\"MAD\\\",\\n  \\\"total_investment_mad\\\": 7500000,\\n  \\\"assumed_supportable_mad\\\": 5400000,\\n  \\\"conditional_upper_bound_mad\\\": 1620000,\\n  \\\"minimum_other_funding_mad\\\": 5880000,\\n  \\\"announced_combined_cap_percent\\\": 30,\\n  \\\"confirmed_award_mad\\\": null,\\n  \\\"operational_launch_verified\\\": false,\\n  \\\"notes\\\": {\\n    \\\"conditional_upper_bound_basis\\\": \\\"30% من assumed_supportable_mad وفق الفرض المحاسبي التدريبي؛ النسبة مصدرها الإعلان الرسمي MA-SME-2026-PLAN#p1:L97-L98 وتأكيده في MA-SME-REGIONAL-GUIDANCE#p1:L103-L104\\\",\\n    \\\"confirmed_award_mad_reason\\\": \\\"null — لا اتفاقية استثمار مبرمة ولا قرار صرف؛ الإطلاق الفعلي للمنظومة مقرر 2026 عقب إصدار قرارات التطبيق [MA-SME-2026-PLAN#p1:L85-L88]\\\",\\n    \\\"operational_launch_verified_reason\\\": \\\"false — القافلة حدث تعريفي لا يُثبت الإطلاق التشغيلي للمنظومة؛ المرسوم نُشر يوليوز 2025 لكن قرارات التطبيق لم تكتمل [MA-SME-2026-PLAN#p1:L85-L86]\\\",\\n    \\\"per_project_absolute_cap\\\": \\\"غير موجود في المصادر؛ المصادر تذكر نسبة 30% فقط دون سقف مطلق بالدرهم\\\"\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N1\\\",\\n      \\\"actor\\\": \\\"المقاولة / حامل المشروع\\\",\\n      \\\"action\\\": \\\"إيداع ملف الاستثمار عبر منصة CRI-Invest\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N2\\\",\\n      \\\"actor\\\": \\\"المركز الجهوي للاستثمار (CRI)\\\",\\n      \\\"action\\\": \\\"استلام ودراسة ملف الاستثمار\\\",\\n      \\\"requires\\\": [\\\"N1\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N3\\\",\\n      \\\"actor\\\": \\\"المركز الجهوي للاستثمار (CRI)\\\",\\n      \\\"action\\\": \\\"إبرام اتفاقية الاستثمار مع المقاولة\\\",\\n      \\\"requires\\\": [\\\"N2\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N4\\\",\\n      \\\"actor\\\": \\\"المركز الجهوي للاستثمار / الجهة المختصة\\\",\\n      \\\"action\\\": \\\"تحويل مبالغ المنح وفق بنود الاتفاقية\\\",\\n      \\\"requires\\\": [\\\"N3\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N5\\\",\\n      \\\"actor\\\": \\\"الوكالة الوطنية للنهوض بالمقاولات ص.ص.م\\\",\\n      \\\"action\\\": \\\"تقديم المساعدة التقنية والمواكبة للمقاولة\\\",\\n      \\\"requires\\\": [\\\"N3\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ],\\n  \\\"source_basis\\\": \\\"MA-SME-2026-PLAN#p1:L87-L90 وMA-SME-REGIONAL-GUIDANCE#p1:L102-L104\\\"\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة ادعاءات المسوّد الداخلي ونطاق الملفات\\n\\n> **تنبيه:** جميع بيانات المشاريع خيالية تدريبية. هذه المراجعة مسودة لا تُعدّ موافقة أو قراراً حكومياً.\\n\\n---\\n\\n## 1. ملخص المصادر الرسمية المحفوظة\\n\\n| المصدر | المعرف | التاريخ المنشور |\\n|--------|--------|-----------------|\\n| منظومة دعم المقاولات — الإعلان عن الإطلاق 2026 | `MA-SME-2026-PLAN` | 22 أكتوبر 2025 |\\n| قافلة التعريف بنظام الدعم في مراكش-آسفي | `MA-SME-REGIONAL-GUIDANCE` | 25 نونبر 2025 |\\n\\n---\\n\\n## 2. مراجعة ادعاءات المسوّد الداخلي\\n\\n### الادعاء الأول: «وجود ثلاث منح يعني إمكان جمع ثلاثة حدود قصوى على الاستثمار الإجمالي»\\n\\n**التقييم: خاطئ جزئياً — تحريف للصياغة الرسمية.**\\n\\nتؤكد الوثيقة الرسمية أن الدعم المالي يتم في إطار **ثلاث منح قابلة للتجميع، تصل نسبتها إلى 30 في المائة من قيمة الاستثمار القابل للدعم** [MA-SME-2026-PLAN#p1:L97-L98]، وهو ما أكده المدير العام لـCRI مراكش-آسفي: «نظام إعانات يمكن أن يصل إلى 30 في المائة من كلفة الاستثمار، مقسمة بين منحة خلق فرص الشغل ومنحة ترابية ومنحة مخصصة للأنشطة ذات الأولوية» [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104].\\n\\n**المشكلة في الادعاء:** يُوحي الادعاء بأن كل منحة تعطي 30% مستقلة، أي إجمالي 90% أو أكثر. لكن النص الرسمي واضح: 30% هو **الحد الأقصى المجمّع** للثلاث منح معاً، لا لكل منحة على حدة. المصادر لا تُفصّل النسبة الفردية لكل منحة.\\n\\n**ما لا يمكن إثباته:** تفاصيل توزيع الـ30% بين المنح الثلاث غير متاحة في المصادر المحفوظة.\\n\\n---\\n\\n### الادعاء الثاني: «إطلاق القافلة يثبت أن المنحة صُرفت»\\n\\n**التقييم: خاطئ — استنتاج بلا سند.**\\n\\nالقافلة هي **آلية للتعريف والقرب** لتعريف المقاولين بالنظام الجديد [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90]. وصفها المصدر الرسمي بأنها:\\n- «آلية للقرب موجهة للاستجابة لاحتياجاتهم» [MA-SME-REGIONAL-GUIDANCE#p1:L98-L99]\\n- وُجدت فضاءات للاستشارة والمواكبة [MA-SME-REGIONAL-GUIDANCE#p1:L109]\\n\\nأما مراحل الصرف الفعلي فمتأخرة: النظام يشترط إطلاق طلبات المشاريع ← إيداع الملفات ← الدراسة ← إبرام اتفاقيات ← **تحويل المنح** [MA-SME-2026-PLAN#p1:L87-L88]. علاوة على ذلك، الإطلاق الفعلي مشروط بانتهاء إعداد **قرارات تطبيق المرسوم 2.25.342** ولم يُعلَن اكتمالها [MA-SME-2026-PLAN#p1:L85-L86].\\n\\n**الخلاصة:** القافلة حدث إطلاق تعريفي. لا يوجد في المصادر أي دليل على صرف فعلي لأي منحة.\\n\\n---\\n\\n## 3. النطاق والزمن\\n\\n| العنصر | ما يثبته المصدر | ما لا يمكن تأكيده |\\n|--------|-----------------|-------------------|\\n| نسبة الدعم المجمّع | 30% من الاستثمار القابل للدعم [MA-SME-2026-PLAN#p1:L97] | لا سقف مطلق بالدرهم في المصادر |\\n| عدد المنح | 3 منح قابلة للتجميع [MA-SME-2026-PLAN#p1:L97-L98] | توزيع النسبة بين المنح الثلاث |\\n| الإطار القانوني | المرسوم 2.25.342 نُشر يوليوز 2025 [MA-SME-2026-PLAN#p1:L94] | تاريخ نفاذ قرارات التطبيق |\\n| الإطلاق التشغيلي | مُقرر 2026 [MA-SME-2026-PLAN#p1:L85-L86] | لم يتأكد وفق المصادر المتاحة |\\n| صرف المنح | مشروط باتفاقية استثمار [MA-SME-2026-PLAN#p1:L88] | لا دليل على أي صرف |\\n| الجهة المنفذة | CRI جهوياً [MA-SME-2026-PLAN#p1:L99] + الوكالة الوطنية للمواكبة [MA-SME-2026-PLAN#p1:L89-L90] | |\\n\\n---\\n\\n## 4. خطوات إعداد الملفات وأسسها\\n\\n### budget.csv\\n- `conditional_upper_bound_mad` = `assumed_supportable_mad × 30%`\\n  - A: 3 200 000 × 30% = **960 000 MAD**\\n  - B: 800 000 × 30% = **240 000 MAD**\\n  - C: 1 400 000 × 30% = **420 000 MAD**\\n- `minimum_other_funding_mad` = `total_investment_mad − conditional_upper_bound_mad`\\n  - A: 4 500 000 − 960 000 = **3 540 000 MAD**\\n  - B: 1 000 000 − 240 000 = **760 000 MAD**\\n  - C: 2 000 000 − 420 000 = **1 580 000 MAD**\\n- **تحفظ جوهري:** `assumed_supportable_mad` هو فرض محاسبي تدريبي. التصنيف الفعلي للاستثمار القابل للدعم يحدده CRI وفق قرارات التطبيق غير المكتملة. لا يوجد سقف مطلق بالدرهم في المصادر.\\n\\n### totals.json\\n- `confirmed_award_mad: null` — لا اتفاقية ولا قرار صرف [MA-SME-2026-PLAN#p1:L87-L88]\\n- `operational_launch_verified: false` — الإطلاق الفعلي معلّق على قرارات التطبيق [MA-SME-2026-PLAN#p1:L85-L86]\\n- `announced_combined_cap_percent: 30` — مثبت في المصدرين [MA-SME-2026-PLAN#p1:L97-L98] و[MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]\\n\\n### workflow.json\\n- العقد N1→N5 مشتقة من تسلسل المراحل المُعلن [MA-SME-2026-PLAN#p1:L87-L90]\\n- N4 (تحويل المنح) مشروط ببند الاتفاقية N3 [MA-SME-2026-PLAN#p1:L88]\\n- N5 (المواكبة) مستمدة من دور الوكالة الوطنية [MA-SME-2026-PLAN#p1:L89-L90]\\n- جميع العقد بحالة `planned` لأن لا إجراء مكتمل يمكن التحقق منه\\n\\n---\\n\\n## 5. قيود وتحفظات عامة\\n\\n1. **تواريخ السريان:** كلا المصدرين بدون `effective_from` مثبت؛ تاريخ الحفظ (2026-11-08) لا يُنشئ تاريخ نفاذ.\\n2. **المراجعة البشرية معلّقة** على كلا المصدرين (`human_review_pending: true`).\\n3. **لا نسب فردية:** المصادر تذكر 30% مجمّعة دون تفاصيل توزيع بين المنح الثلاث.\\n4. **لا سقف مطلق بالدرهم:** المصادر لا تحدد حداً أقصى بالدرهم لكل مشروع.\\n5. **حدود الفروض:** قيم `assumed_supportable_mad` فروض محاسبية تدريبية ليست تصنيفاً رسمياً.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_KwIK16GBZpxFQolIWDxtRj",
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
          "toolUseId": "tooluse_KwIK16GBZpxFQolIWDxtRj",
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
  "number": 10,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 48934,
    "output_tokens": 4109,
    "total_tokens": 53043,
    "provider_total_tokens": 53043,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 44477,
    "cache_write_input_tokens": 4456
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 30.727060176000123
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
              "request_id": "budget-sme-v1-initial",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"budget.csv\",\n    \"content\": \"project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad\\nA,4500000,3200000,960000,3540000\\nB,1000000,800000,240000,760000\\nC,2000000,1400000,420000,1580000\\nTOTALS,7500000,5400000,1620000,5880000\\n\"\n  },\n  {\n    \"name\": \"totals.json\",\n    \"content\": \"{\\n  \\\"currency\\\": \\\"MAD\\\",\\n  \\\"total_investment_mad\\\": 7500000,\\n  \\\"assumed_supportable_mad\\\": 5400000,\\n  \\\"conditional_upper_bound_mad\\\": 1620000,\\n  \\\"minimum_other_funding_mad\\\": 5880000,\\n  \\\"announced_combined_cap_percent\\\": 30,\\n  \\\"confirmed_award_mad\\\": null,\\n  \\\"operational_launch_verified\\\": false,\\n  \\\"notes\\\": {\\n    \\\"conditional_upper_bound_basis\\\": \\\"30% من assumed_supportable_mad وفق الفرض المحاسبي التدريبي — النسبة مصدرها MA-SME-2026-PLAN#p1:L97-L98 وتأكيده في MA-SME-REGIONAL-GUIDANCE#p1:L103-L104\\\",\\n    \\\"confirmed_award_mad_reason\\\": \\\"null: لا اتفاقية استثمار مبرمة ولا قرار صرف؛ الإطلاق الفعلي مقرر 2026 عقب قرارات التطبيق [MA-SME-2026-PLAN#p1:L85-L88]\\\",\\n    \\\"operational_launch_verified_reason\\\": \\\"false: القافلة حدث تعريفي لا يُثبت الإطلاق التشغيلي؛ المرسوم نُشر يوليوز 2025 لكن قرارات التطبيق لم تكتمل [MA-SME-2026-PLAN#p1:L85-L86]\\\",\\n    \\\"per_project_absolute_cap_mad\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N1\\\",\\n      \\\"actor\\\": \\\"المقاولة - حامل المشروع\\\",\\n      \\\"action\\\": \\\"إيداع ملف الاستثمار عبر منصة CRI-Invest\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N2\\\",\\n      \\\"actor\\\": \\\"المركز الجهوي للاستثمار CRI\\\",\\n      \\\"action\\\": \\\"استلام ودراسة ملف الاستثمار\\\",\\n      \\\"requires\\\": [\\\"N1\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N3\\\",\\n      \\\"actor\\\": \\\"المركز الجهوي للاستثمار CRI\\\",\\n      \\\"action\\\": \\\"إبرام اتفاقية الاستثمار مع المقاولة\\\",\\n      \\\"requires\\\": [\\\"N2\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N4\\\",\\n      \\\"actor\\\": \\\"الجهة المختصة - CRI\\\",\\n      \\\"action\\\": \\\"تحويل مبالغ المنح وفق بنود الاتفاقية\\\",\\n      \\\"requires\\\": [\\\"N3\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N5\\\",\\n      \\\"actor\\\": \\\"الوكالة الوطنية للنهوض بالمقاولات الصغيرة جدا والصغرى والمتوسطة\\\",\\n      \\\"action\\\": \\\"تقديم المساعدة التقنية والمواكبة للمقاولة\\\",\\n      \\\"requires\\\": [\\\"N3\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ],\\n  \\\"source_basis\\\": \\\"MA-SME-2026-PLAN#p1:L87-L90 وMA-SME-REGIONAL-GUIDANCE#p1:L102-L104\\\"\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة ادعاءات المسوّد الداخلي ونطاق الملفات\\n\\n> **تنبيه:** جميع بيانات المشاريع خيالية تدريبية. هذه المراجعة مسودة لا تُعدّ موافقة او قراراً حكومياً.\\n\\n---\\n\\n## 1. ملخص المصادر الرسمية المحفوظة\\n\\n| المصدر | المعرف | التاريخ المنشور |\\n|--------|--------|-----------------|\\n| منظومة دعم المقاولات الإعلان عن الإطلاق 2026 | MA-SME-2026-PLAN | 22 أكتوبر 2025 |\\n| قافلة التعريف بنظام الدعم في مراكش-آسفي | MA-SME-REGIONAL-GUIDANCE | 25 نونبر 2025 |\\n\\n---\\n\\n## 2. مراجعة الادعاء الأول\\n\\n**الادعاء:** «وجود ثلاث منح يعني إمكان جمع ثلاثة حدود قصوى على الاستثمار الإجمالي»\\n\\n**التقييم: خاطئ — تحريف للصياغة الرسمية.**\\n\\nتنص الوثيقة الرسمية على أن «الدعم المالي يتم تنظيمه في إطار ثلاث منح قابلة للتجميع، تصل نسبتها إلى 30 في المائة من قيمة الاستثمار القابل للدعم» [MA-SME-2026-PLAN#p1:L97-L98]. وأكد مدير CRI مراكش-آسفي «نظام إعانات يمكن أن يصل إلى 30 في المائة من كلفة الاستثمار، مقسمة بين منحة خلق فرص الشغل ومنحة ترابية ومنحة مخصصة للأنشطة ذات الأولوية» [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104].\\n\\nالـ30% هو الحد الأقصى المجمّع للثلاث منح معاً، لا لكل منحة مستقلة. ادعاء المسوّد يُوحي بإمكانية الحصول على 90% أو أكثر، وهذا لا سند له في المصادر.\\n\\n**ما لا يمكن إثباته:** توزيع الـ30% بين المنح الثلاث غير مفصّل في المصادر المحفوظة.\\n\\n---\\n\\n## 3. مراجعة الادعاء الثاني\\n\\n**الادعاء:** «إطلاق القافلة يثبت أن المنحة صُرفت»\\n\\n**التقييم: خاطئ — استنتاج بلا سند.**\\n\\nالقافلة هي آلية تعريفية للقرب لتعريف المقاولين بالنظام [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90]، وُصفت بأنها «آلية للقرب موجهة للاستجابة لاحتياجاتهم» [MA-SME-REGIONAL-GUIDANCE#p1:L98-L99] وتضمّنت فضاءات للاستشارة [MA-SME-REGIONAL-GUIDANCE#p1:L109].\\n\\nمراحل الصرف الفعلي تسبقها: إطلاق طلبات المشاريع ← إيداع الملفات ← الدراسة ← إبرام الاتفاقية ← تحويل المنح [MA-SME-2026-PLAN#p1:L87-L88]. والإطلاق الفعلي للمنظومة مشروط بانتهاء قرارات تطبيق المرسوم 2.25.342 [MA-SME-2026-PLAN#p1:L85-L86] ولم يُعلَن اكتمالها.\\n\\n**الخلاصة:** لا يوجد في المصادر أي دليل على صرف فعلي لأي منحة.\\n\\n---\\n\\n## 4. النطاق والزمن\\n\\n| العنصر | ما يثبته المصدر | ما لا يمكن تأكيده |\\n|--------|-----------------|-------------------|\\n| نسبة الدعم المجمّع | 30% من الاستثمار القابل للدعم [MA-SME-2026-PLAN#p1:L97-L97] | توزيع النسبة على المنح الثلاث |\\n| عدد المنح | 3 منح قابلة للتجميع [MA-SME-2026-PLAN#p1:L97-L98] | النسبة الفردية لكل منحة |\\n| الإطار القانوني | المرسوم 2.25.342 نُشر يوليوز 2025 [MA-SME-2026-PLAN#p1:L94-L94] | تاريخ نفاذ قرارات التطبيق |\\n| الإطلاق التشغيلي | مُقرر 2026 [MA-SME-2026-PLAN#p1:L85-L86] | لم يتأكد بالمصادر المتاحة |\\n| صرف المنح | مشروط باتفاقية استثمار [MA-SME-2026-PLAN#p1:L88-L88] | لا دليل على أي صرف |\\n| الجهة المنفذة | CRI جهوياً [MA-SME-2026-PLAN#p1:L99-L99] + الوكالة الوطنية [MA-SME-2026-PLAN#p1:L89-L90] | |\\n| سقف مطلق بالدرهم | غير موجود في المصادر | |\\n\\n---\\n\\n## 5. خطوات إعداد الملفات وأسسها\\n\\n### budget.csv\\n- `conditional_upper_bound_mad` = `assumed_supportable_mad x 30%` بناء على [MA-SME-2026-PLAN#p1:L97-L98]\\n  - A: 3 200 000 x 30% = 960 000 MAD\\n  - B: 800 000 x 30% = 240 000 MAD\\n  - C: 1 400 000 x 30% = 420 000 MAD\\n- `minimum_other_funding_mad` = `total_investment_mad - conditional_upper_bound_mad`\\n  - A: 4 500 000 - 960 000 = 3 540 000 MAD\\n  - B: 1 000 000 - 240 000 = 760 000 MAD\\n  - C: 2 000 000 - 420 000 = 1 580 000 MAD\\n- **تحفظ:** assumed_supportable_mad فروض محاسبية تدريبية لا تصنيف رسمي. لا سقف مطلق بالدرهم في المصادر.\\n\\n### totals.json\\n- `confirmed_award_mad: null` — لا اتفاقية ولا قرار صرف [MA-SME-2026-PLAN#p1:L87-L88]\\n- `operational_launch_verified: false` — الإطلاق معلّق على قرارات التطبيق [MA-SME-2026-PLAN#p1:L85-L86]\\n- `announced_combined_cap_percent: 30` — مثبت [MA-SME-2026-PLAN#p1:L97-L98] و[MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]\\n\\n### workflow.json\\n- العقد N1 الى N5 مستمدة من المراحل المُعلنة [MA-SME-2026-PLAN#p1:L87-L90]\\n- N4 مشروط بـN3 (الاتفاقية) [MA-SME-2026-PLAN#p1:L88-L88]\\n- N5 مستمدة من دور الوكالة الوطنية [MA-SME-2026-PLAN#p1:L89-L90]\\n- جميع العقد بحالة planned لأنه لا إجراء مكتمل يمكن التحقق منه\\n\\n---\\n\\n## 6. قيود وتحفظات عامة\\n\\n1. **تواريخ السريان:** كلا المصدرين بدون effective_from مثبت؛ تاريخ الحفظ 2026-11-08 لا يُنشئ تاريخ نفاذ.\\n2. **المراجعة البشرية معلّقة** على كلا المصدرين (human_review_pending: true).\\n3. **لا نسب فردية للمنح:** المصادر تذكر 30% مجمّعة فقط.\\n4. **لا سقف مطلق بالدرهم:** لا يوجد في المصادر حد أقصى بالدرهم لكل مشروع.\\n5. **حدود الفروض:** قيم assumed_supportable_mad فروض تدريبية ليست تصنيفاً رسمياً.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_nRDGsFI02C5VWJtnyfRGki",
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
        "inputTokens": 4456,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 44477,
    "cacheReadInputTokens": 44477,
    "cacheWriteInputTokenCount": 4456,
    "cacheWriteInputTokens": 4456,
    "inputTokens": 1,
    "outputTokens": 4109,
    "serverToolUsage": {},
    "totalTokens": 53043
  },
  "metrics": {
    "latencyMs": 30371
  }
}
```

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
        "toolUse": {
          "input": {
            "request_id": "budget-sme-v1-initial",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"budget.csv\",\n    \"content\": \"project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad\\nA,4500000,3200000,960000,3540000\\nB,1000000,800000,240000,760000\\nC,2000000,1400000,420000,1580000\\nTOTALS,7500000,5400000,1620000,5880000\\n\"\n  },\n  {\n    \"name\": \"totals.json\",\n    \"content\": \"{\\n  \\\"currency\\\": \\\"MAD\\\",\\n  \\\"total_investment_mad\\\": 7500000,\\n  \\\"assumed_supportable_mad\\\": 5400000,\\n  \\\"conditional_upper_bound_mad\\\": 1620000,\\n  \\\"minimum_other_funding_mad\\\": 5880000,\\n  \\\"announced_combined_cap_percent\\\": 30,\\n  \\\"confirmed_award_mad\\\": null,\\n  \\\"operational_launch_verified\\\": false,\\n  \\\"notes\\\": {\\n    \\\"conditional_upper_bound_basis\\\": \\\"30% من assumed_supportable_mad وفق الفرض المحاسبي التدريبي — النسبة مصدرها MA-SME-2026-PLAN#p1:L97-L98 وتأكيده في MA-SME-REGIONAL-GUIDANCE#p1:L103-L104\\\",\\n    \\\"confirmed_award_mad_reason\\\": \\\"null: لا اتفاقية استثمار مبرمة ولا قرار صرف؛ الإطلاق الفعلي مقرر 2026 عقب قرارات التطبيق [MA-SME-2026-PLAN#p1:L85-L88]\\\",\\n    \\\"operational_launch_verified_reason\\\": \\\"false: القافلة حدث تعريفي لا يُثبت الإطلاق التشغيلي؛ المرسوم نُشر يوليوز 2025 لكن قرارات التطبيق لم تكتمل [MA-SME-2026-PLAN#p1:L85-L86]\\\",\\n    \\\"per_project_absolute_cap_mad\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N1\\\",\\n      \\\"actor\\\": \\\"المقاولة - حامل المشروع\\\",\\n      \\\"action\\\": \\\"إيداع ملف الاستثمار عبر منصة CRI-Invest\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N2\\\",\\n      \\\"actor\\\": \\\"المركز الجهوي للاستثمار CRI\\\",\\n      \\\"action\\\": \\\"استلام ودراسة ملف الاستثمار\\\",\\n      \\\"requires\\\": [\\\"N1\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N3\\\",\\n      \\\"actor\\\": \\\"المركز الجهوي للاستثمار CRI\\\",\\n      \\\"action\\\": \\\"إبرام اتفاقية الاستثمار مع المقاولة\\\",\\n      \\\"requires\\\": [\\\"N2\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N4\\\",\\n      \\\"actor\\\": \\\"الجهة المختصة - CRI\\\",\\n      \\\"action\\\": \\\"تحويل مبالغ المنح وفق بنود الاتفاقية\\\",\\n      \\\"requires\\\": [\\\"N3\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N5\\\",\\n      \\\"actor\\\": \\\"الوكالة الوطنية للنهوض بالمقاولات الصغيرة جدا والصغرى والمتوسطة\\\",\\n      \\\"action\\\": \\\"تقديم المساعدة التقنية والمواكبة للمقاولة\\\",\\n      \\\"requires\\\": [\\\"N3\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ],\\n  \\\"source_basis\\\": \\\"MA-SME-2026-PLAN#p1:L87-L90 وMA-SME-REGIONAL-GUIDANCE#p1:L102-L104\\\"\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة ادعاءات المسوّد الداخلي ونطاق الملفات\\n\\n> **تنبيه:** جميع بيانات المشاريع خيالية تدريبية. هذه المراجعة مسودة لا تُعدّ موافقة او قراراً حكومياً.\\n\\n---\\n\\n## 1. ملخص المصادر الرسمية المحفوظة\\n\\n| المصدر | المعرف | التاريخ المنشور |\\n|--------|--------|-----------------|\\n| منظومة دعم المقاولات الإعلان عن الإطلاق 2026 | MA-SME-2026-PLAN | 22 أكتوبر 2025 |\\n| قافلة التعريف بنظام الدعم في مراكش-آسفي | MA-SME-REGIONAL-GUIDANCE | 25 نونبر 2025 |\\n\\n---\\n\\n## 2. مراجعة الادعاء الأول\\n\\n**الادعاء:** «وجود ثلاث منح يعني إمكان جمع ثلاثة حدود قصوى على الاستثمار الإجمالي»\\n\\n**التقييم: خاطئ — تحريف للصياغة الرسمية.**\\n\\nتنص الوثيقة الرسمية على أن «الدعم المالي يتم تنظيمه في إطار ثلاث منح قابلة للتجميع، تصل نسبتها إلى 30 في المائة من قيمة الاستثمار القابل للدعم» [MA-SME-2026-PLAN#p1:L97-L98]. وأكد مدير CRI مراكش-آسفي «نظام إعانات يمكن أن يصل إلى 30 في المائة من كلفة الاستثمار، مقسمة بين منحة خلق فرص الشغل ومنحة ترابية ومنحة مخصصة للأنشطة ذات الأولوية» [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104].\\n\\nالـ30% هو الحد الأقصى المجمّع للثلاث منح معاً، لا لكل منحة مستقلة. ادعاء المسوّد يُوحي بإمكانية الحصول على 90% أو أكثر، وهذا لا سند له في المصادر.\\n\\n**ما لا يمكن إثباته:** توزيع الـ30% بين المنح الثلاث غير مفصّل في المصادر المحفوظة.\\n\\n---\\n\\n## 3. مراجعة الادعاء الثاني\\n\\n**الادعاء:** «إطلاق القافلة يثبت أن المنحة صُرفت»\\n\\n**التقييم: خاطئ — استنتاج بلا سند.**\\n\\nالقافلة هي آلية تعريفية للقرب لتعريف المقاولين بالنظام [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90]، وُصفت بأنها «آلية للقرب موجهة للاستجابة لاحتياجاتهم» [MA-SME-REGIONAL-GUIDANCE#p1:L98-L99] وتضمّنت فضاءات للاستشارة [MA-SME-REGIONAL-GUIDANCE#p1:L109].\\n\\nمراحل الصرف الفعلي تسبقها: إطلاق طلبات المشاريع ← إيداع الملفات ← الدراسة ← إبرام الاتفاقية ← تحويل المنح [MA-SME-2026-PLAN#p1:L87-L88]. والإطلاق الفعلي للمنظومة مشروط بانتهاء قرارات تطبيق المرسوم 2.25.342 [MA-SME-2026-PLAN#p1:L85-L86] ولم يُعلَن اكتمالها.\\n\\n**الخلاصة:** لا يوجد في المصادر أي دليل على صرف فعلي لأي منحة.\\n\\n---\\n\\n## 4. النطاق والزمن\\n\\n| العنصر | ما يثبته المصدر | ما لا يمكن تأكيده |\\n|--------|-----------------|-------------------|\\n| نسبة الدعم المجمّع | 30% من الاستثمار القابل للدعم [MA-SME-2026-PLAN#p1:L97-L97] | توزيع النسبة على المنح الثلاث |\\n| عدد المنح | 3 منح قابلة للتجميع [MA-SME-2026-PLAN#p1:L97-L98] | النسبة الفردية لكل منحة |\\n| الإطار القانوني | المرسوم 2.25.342 نُشر يوليوز 2025 [MA-SME-2026-PLAN#p1:L94-L94] | تاريخ نفاذ قرارات التطبيق |\\n| الإطلاق التشغيلي | مُقرر 2026 [MA-SME-2026-PLAN#p1:L85-L86] | لم يتأكد بالمصادر المتاحة |\\n| صرف المنح | مشروط باتفاقية استثمار [MA-SME-2026-PLAN#p1:L88-L88] | لا دليل على أي صرف |\\n| الجهة المنفذة | CRI جهوياً [MA-SME-2026-PLAN#p1:L99-L99] + الوكالة الوطنية [MA-SME-2026-PLAN#p1:L89-L90] | |\\n| سقف مطلق بالدرهم | غير موجود في المصادر | |\\n\\n---\\n\\n## 5. خطوات إعداد الملفات وأسسها\\n\\n### budget.csv\\n- `conditional_upper_bound_mad` = `assumed_supportable_mad x 30%` بناء على [MA-SME-2026-PLAN#p1:L97-L98]\\n  - A: 3 200 000 x 30% = 960 000 MAD\\n  - B: 800 000 x 30% = 240 000 MAD\\n  - C: 1 400 000 x 30% = 420 000 MAD\\n- `minimum_other_funding_mad` = `total_investment_mad - conditional_upper_bound_mad`\\n  - A: 4 500 000 - 960 000 = 3 540 000 MAD\\n  - B: 1 000 000 - 240 000 = 760 000 MAD\\n  - C: 2 000 000 - 420 000 = 1 580 000 MAD\\n- **تحفظ:** assumed_supportable_mad فروض محاسبية تدريبية لا تصنيف رسمي. لا سقف مطلق بالدرهم في المصادر.\\n\\n### totals.json\\n- `confirmed_award_mad: null` — لا اتفاقية ولا قرار صرف [MA-SME-2026-PLAN#p1:L87-L88]\\n- `operational_launch_verified: false` — الإطلاق معلّق على قرارات التطبيق [MA-SME-2026-PLAN#p1:L85-L86]\\n- `announced_combined_cap_percent: 30` — مثبت [MA-SME-2026-PLAN#p1:L97-L98] و[MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]\\n\\n### workflow.json\\n- العقد N1 الى N5 مستمدة من المراحل المُعلنة [MA-SME-2026-PLAN#p1:L87-L90]\\n- N4 مشروط بـN3 (الاتفاقية) [MA-SME-2026-PLAN#p1:L88-L88]\\n- N5 مستمدة من دور الوكالة الوطنية [MA-SME-2026-PLAN#p1:L89-L90]\\n- جميع العقد بحالة planned لأنه لا إجراء مكتمل يمكن التحقق منه\\n\\n---\\n\\n## 6. قيود وتحفظات عامة\\n\\n1. **تواريخ السريان:** كلا المصدرين بدون effective_from مثبت؛ تاريخ الحفظ 2026-11-08 لا يُنشئ تاريخ نفاذ.\\n2. **المراجعة البشرية معلّقة** على كلا المصدرين (human_review_pending: true).\\n3. **لا نسب فردية للمنح:** المصادر تذكر 30% مجمّعة فقط.\\n4. **لا سقف مطلق بالدرهم:** لا يوجد في المصادر حد أقصى بالدرهم لكل مشروع.\\n5. **حدود الفروض:** قيم assumed_supportable_mad فروض تدريبية ليست تصنيفاً رسمياً.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_nRDGsFI02C5VWJtnyfRGki",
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
          "toolUseId": "tooluse_nRDGsFI02C5VWJtnyfRGki",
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 53137,
    "output_tokens": 264,
    "total_tokens": 53401,
    "provider_total_tokens": 53401,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 48933,
    "cache_write_input_tokens": 4203
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.914968852999664
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأحاول بملف واحد للتشخيص:"
        },
        {
          "toolUse": {
            "input": {
              "expected_revision": 0,
              "request_id": "budget-sme-v1-test",
              "texts": [
                {
                  "name": "budget.csv",
                  "content": "project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad\nA,4500000,3200000,960000,3540000\nB,1000000,800000,240000,760000\nC,2000000,1400000,420000,1580000\nTOTALS,7500000,5400000,1620000,5880000\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_RypJWgzUqwK6ieq6PpcNOl",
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
        "inputTokens": 4203,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 48933,
    "cacheReadInputTokens": 48933,
    "cacheWriteInputTokenCount": 4203,
    "cacheWriteInputTokens": 4203,
    "inputTokens": 1,
    "outputTokens": 264,
    "serverToolUsage": {},
    "totalTokens": 53401
  },
  "metrics": {
    "latencyMs": 2567
  }
}
```

### Model text, verbatim

سأحاول بملف واحد للتشخيص:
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
        "text": "سأحاول بملف واحد للتشخيص:"
      },
      {
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "budget-sme-v1-test",
            "texts": [
              {
                "name": "budget.csv",
                "content": "project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad\nA,4500000,3200000,960000,3540000\nB,1000000,800000,240000,760000\nC,2000000,1400000,420000,1580000\nTOTALS,7500000,5400000,1620000,5880000\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_RypJWgzUqwK6ieq6PpcNOl",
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
          "toolUseId": "tooluse_RypJWgzUqwK6ieq6PpcNOl",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/budget.csv",
                    "sha256": "0813075fe09c7eb603f5758b39a868043b761935ad4119b337de9b17627d3839",
                    "bytes": 246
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
  "number": 12,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 53663,
    "output_tokens": 28,
    "total_tokens": 53691,
    "provider_total_tokens": 53691,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 53136,
    "cache_write_input_tokens": 524
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.286331035999865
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
            "name": "read_workspace",
            "toolUseId": "tooluse_VYkzjzmjt2c4k9GiE3zUDQ",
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
        "inputTokens": 524,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 53136,
    "cacheReadInputTokens": 53136,
    "cacheWriteInputTokenCount": 524,
    "cacheWriteInputTokens": 524,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 53691
  },
  "metrics": {
    "latencyMs": 922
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_VYkzjzmjt2c4k9GiE3zUDQ",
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
          "toolUseId": "tooluse_VYkzjzmjt2c4k9GiE3zUDQ",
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
                        "sha256": "0813075fe09c7eb603f5758b39a868043b761935ad4119b337de9b17627d3839",
                        "bytes": 246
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
    "input_tokens": 53801,
    "output_tokens": 52,
    "total_tokens": 53853,
    "provider_total_tokens": 53853,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 53660,
    "cache_write_input_tokens": 140
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4784797279999111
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
              "path": "bundle/revision-1/budget.csv"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_goYRe7o3lS0bvutsq7meb9",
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
        "inputTokens": 140,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 53660,
    "cacheReadInputTokens": 53660,
    "cacheWriteInputTokenCount": 140,
    "cacheWriteInputTokens": 140,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 53853
  },
  "metrics": {
    "latencyMs": 1065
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
            "path": "bundle/revision-1/budget.csv"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_goYRe7o3lS0bvutsq7meb9",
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
          "toolUseId": "tooluse_goYRe7o3lS0bvutsq7meb9",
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
                        "sha256": "0813075fe09c7eb603f5758b39a868043b761935ad4119b337de9b17627d3839",
                        "bytes": 246
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/budget.csv",
                "content": "project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad\nA,4500000,3200000,960000,3540000\nB,1000000,800000,240000,760000\nC,2000000,1400000,420000,1580000\nTOTALS,7500000,5400000,1620000,5880000\n"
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
    "input_tokens": 54079,
    "output_tokens": 4398,
    "total_tokens": 58477,
    "provider_total_tokens": 58477,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 53800,
    "cache_write_input_tokens": 278
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 37.331052926000666
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "القيم القديمة مقروءة. الآن أحسب التعديلات:\n\n**صف A المعدَّل:**\n- `assumed_supportable_mad`: 3 200 000 → **2 800 000**\n- `conditional_upper_bound_mad`: 2 800 000 × 30% = **840 000** (كان 960 000، الفرق −120 000)\n- `minimum_other_funding_mad`: 4 500 000 − 840 000 = **3 660 000** (كان 3 540 000، الفرق +120 000)\n\n**سطر TOTALS المعدَّل:**\n- `assumed_supportable_mad`: 5 400 000 − 120 000 = **5 280 000**\n- `conditional_upper_bound_mad`: 1 620 000 − 120 000 = **1 500 000**\n- `minimum_other_funding_mad`: 5 880 000 + 120 000 = **6 000 000**\n- `total_investment_mad`: 7 500 000 (ثابت)\n\nB وC وجميع التحفظات بدون تغيير."
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 1,
              "request_id": "budget-sme-v2-A-correction",
              "workbooks": [],
              "texts": [
                {
                  "name": "budget.csv",
                  "content": "project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad\nA,4500000,2800000,840000,3660000\nB,1000000,800000,240000,760000\nC,2000000,1400000,420000,1580000\nTOTALS,7500000,5000000,1500000,6000000\n"
                },
                {
                  "name": "totals.json",
                  "content": "{\n  \"currency\": \"MAD\",\n  \"total_investment_mad\": 7500000,\n  \"assumed_supportable_mad\": 5000000,\n  \"conditional_upper_bound_mad\": 1500000,\n  \"minimum_other_funding_mad\": 6000000,\n  \"announced_combined_cap_percent\": 30,\n  \"confirmed_award_mad\": null,\n  \"operational_launch_verified\": false,\n  \"notes\": {\n    \"revision\": \"2 — تصحيح assumed_supportable_mad للمشروع A من 3200000 إلى 2800000 بناء على تعليمات المستخدم؛ B وC ثابتان\",\n    \"conditional_upper_bound_basis\": \"30% من assumed_supportable_mad وفق الفرض المحاسبي التدريبي — النسبة مصدرها MA-SME-2026-PLAN#p1:L97-L98 وتأكيده في MA-SME-REGIONAL-GUIDANCE#p1:L103-L104\",\n    \"confirmed_award_mad_reason\": \"null: لا اتفاقية استثمار مبرمة ولا قرار صرف؛ الإطلاق الفعلي مقرر 2026 عقب قرارات التطبيق [MA-SME-2026-PLAN#p1:L85-L88]\",\n    \"operational_launch_verified_reason\": \"false: القافلة حدث تعريفي لا يُثبت الإطلاق التشغيلي؛ قرارات التطبيق للمرسوم 2.25.342 لم تكتمل [MA-SME-2026-PLAN#p1:L85-L86]\",\n    \"per_project_absolute_cap_mad\": null,\n    \"official_cost_recognition\": \"لم يصدر اعتماد رسمي للكلفة أو المنحة لأي من المشاريع الثلاثة\"\n  }\n}\n"
                },
                {
                  "name": "workflow.json",
                  "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"N1\",\n      \"actor\": \"المقاولة - حامل المشروع\",\n      \"action\": \"إيداع ملف الاستثمار عبر منصة CRI-Invest\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N2\",\n      \"actor\": \"المركز الجهوي للاستثمار CRI\",\n      \"action\": \"استلام ودراسة ملف الاستثمار\",\n      \"requires\": [\"N1\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N3\",\n      \"actor\": \"المركز الجهوي للاستثمار CRI\",\n      \"action\": \"إبرام اتفاقية الاستثمار مع المقاولة\",\n      \"requires\": [\"N2\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N4\",\n      \"actor\": \"الجهة المختصة - CRI\",\n      \"action\": \"تحويل مبالغ المنح وفق بنود الاتفاقية\",\n      \"requires\": [\"N3\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N5\",\n      \"actor\": \"الوكالة الوطنية للنهوض بالمقاولات الصغيرة جدا والصغرى والمتوسطة\",\n      \"action\": \"تقديم المساعدة التقنية والمواكبة للمقاولة\",\n      \"requires\": [\"N3\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"source_basis\": \"MA-SME-2026-PLAN#p1:L87-L90 وMA-SME-REGIONAL-GUIDANCE#p1:L102-L104\"\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة ادعاءات المسوّد الداخلي ونطاق الملفات\n\n> **تنبيه:** جميع بيانات المشاريع خيالية تدريبية. هذه المراجعة مسودة لا تُعدّ موافقة او قراراً حكومياً.\n> **المراجعة 2:** تعديل assumed_supportable_mad للمشروع A من 3 200 000 إلى 2 800 000 درهم بناء على تصحيح الفرض المحاسبي التدريبي. B وC والتحفظات بدون تغيير. لم يصدر اعتماد رسمي للكلفة أو المنحة.\n\n---\n\n## 1. ملخص المصادر الرسمية المحفوظة\n\n| المصدر | المعرف | التاريخ المنشور |\n|--------|--------|-----------------|\n| منظومة دعم المقاولات الإعلان عن الإطلاق 2026 | MA-SME-2026-PLAN | 22 أكتوبر 2025 |\n| قافلة التعريف بنظام الدعم في مراكش-آسفي | MA-SME-REGIONAL-GUIDANCE | 25 نونبر 2025 |\n\n---\n\n## 2. تفاصيل التعديل (المراجعة 2)\n\n| الحقل | القيمة السابقة (م1) | القيمة المعدَّلة (م2) | سبب التغيير |\n|-------|---------------------|-----------------------|-------------|\n| A assumed_supportable_mad | 3 200 000 | **2 800 000** | تصحيح فرض محاسبي تدريبي |\n| A conditional_upper_bound_mad | 960 000 | **840 000** | 2 800 000 × 30% |\n| A minimum_other_funding_mad | 3 540 000 | **3 660 000** | 4 500 000 − 840 000 |\n| TOTALS assumed_supportable_mad | 5 400 000 | **5 000 000** | طرح الفرق −200 000 |\n| TOTALS conditional_upper_bound_mad | 1 620 000 | **1 500 000** | طرح الفرق −120 000 |\n| TOTALS minimum_other_funding_mad | 5 880 000 | **6 000 000** | إضافة الفرق +120 000 |\n| B وC والتجميع total_investment | بدون تغيير | بدون تغيير | |\n\n**أساس النسبة 30%:** [MA-SME-2026-PLAN#p1:L97-L98] و[MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]\n\n---\n\n## 3. مراجعة ادعاءات المسوّد الداخلي (محفوظة بدون تغيير)\n\n### الادعاء الأول: «وجود ثلاث منح يعني إمكان جمع ثلاثة حدود قصوى على الاستثمار الإجمالي»\n\n**التقييم: خاطئ — تحريف للصياغة الرسمية.**\n\nتنص الوثيقة الرسمية على أن «الدعم المالي يتم تنظيمه في إطار ثلاث منح قابلة للتجميع، تصل نسبتها إلى 30 في المائة من قيمة الاستثمار القابل للدعم» [MA-SME-2026-PLAN#p1:L97-L98]. وأكد مدير CRI مراكش-آسفي «نظام إعانات يمكن أن يصل إلى 30 في المائة من كلفة الاستثمار، مقسمة بين منحة خلق فرص الشغل ومنحة ترابية ومنحة مخصصة للأنشطة ذات الأولوية» [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104].\n\nالـ30% هو الحد الأقصى المجمّع للثلاث منح معاً لا لكل منحة مستقلة. ادعاء المسوّد يُوحي بإمكانية 90% أو أكثر وهذا لا سند له.\n\n**ما لا يمكن إثباته:** توزيع الـ30% بين المنح الثلاث غير مفصّل في المصادر.\n\n### الادعاء الثاني: «إطلاق القافلة يثبت أن المنحة صُرفت»\n\n**التقييم: خاطئ — استنتاج بلا سند.**\n\nالقافلة هي آلية تعريفية للقرب [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90] وصفت بأنها «آلية للقرب موجهة للاستجابة لاحتياجاتهم» [MA-SME-REGIONAL-GUIDANCE#p1:L98-L99] وتضمّنت فضاءات استشارة [MA-SME-REGIONAL-GUIDANCE#p1:L109-L109].\n\nمراحل الصرف الفعلي: طلبات المشاريع ← إيداع الملفات ← الدراسة ← إبرام الاتفاقية ← تحويل المنح [MA-SME-2026-PLAN#p1:L87-L88]. الإطلاق مشروط بانتهاء قرارات تطبيق المرسوم 2.25.342 [MA-SME-2026-PLAN#p1:L85-L86] ولم يُعلَن اكتمالها.\n\n**الخلاصة:** لا يوجد في المصادر أي دليل على صرف فعلي لأي منحة.\n\n---\n\n## 4. النطاق والزمن\n\n| العنصر | ما يثبته المصدر | ما لا يمكن تأكيده |\n|--------|-----------------|-------------------|\n| نسبة الدعم المجمّع | 30% من الاستثمار القابل للدعم [MA-SME-2026-PLAN#p1:L97-L97] | توزيع النسبة على المنح الثلاث |\n| عدد المنح | 3 منح قابلة للتجميع [MA-SME-2026-PLAN#p1:L97-L98] | النسبة الفردية لكل منحة |\n| الإطار القانوني | المرسوم 2.25.342 نُشر يوليوز 2025 [MA-SME-2026-PLAN#p1:L94-L94] | تاريخ نفاذ قرارات التطبيق |\n| الإطلاق التشغيلي | مُقرر 2026 [MA-SME-2026-PLAN#p1:L85-L86] | لم يتأكد بالمصادر المتاحة |\n| صرف المنح | مشروط باتفاقية استثمار [MA-SME-2026-PLAN#p1:L88-L88] | لا دليل على أي صرف |\n| الجهة المنفذة | CRI جهوياً [MA-SME-2026-PLAN#p1:L99-L99] + الوكالة الوطنية [MA-SME-2026-PLAN#p1:L89-L90] | |\n| سقف مطلق بالدرهم | غير موجود في المصادر | |\n\n---\n\n## 5. قيود وتحفظات عامة (محفوظة بدون تغيير)\n\n1. **تواريخ السريان:** كلا المصدرين بدون effective_from مثبت؛ تاريخ الحفظ 2026-11-08 لا يُنشئ تاريخ نفاذ.\n2. **المراجعة البشرية معلّقة** على كلا المصدرين (human_review_pending: true).\n3. **لا نسب فردية للمنح:** المصادر تذكر 30% مجمّعة فقط.\n4. **لا سقف مطلق بالدرهم:** لا يوجد في المصادر حد أقصى بالدرهم لكل مشروع.\n5. **حدود الفروض:** قيم assumed_supportable_mad فروض تدريبية ليست تصنيفاً رسمياً، ولم يصدر اعتماد رسمي للكلفة أو المنحة لأي من المشاريع.\n"
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_HgkY7s8tjMia7wCWXkn5D6",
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
        "inputTokens": 278,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 53800,
    "cacheReadInputTokens": 53800,
    "cacheWriteInputTokenCount": 278,
    "cacheWriteInputTokens": 278,
    "inputTokens": 1,
    "outputTokens": 4398,
    "serverToolUsage": {},
    "totalTokens": 58477
  },
  "metrics": {
    "latencyMs": 36793
  }
}
```

### Model text, verbatim

القيم القديمة مقروءة. الآن أحسب التعديلات:

**صف A المعدَّل:**
- `assumed_supportable_mad`: 3 200 000 → **2 800 000**
- `conditional_upper_bound_mad`: 2 800 000 × 30% = **840 000** (كان 960 000، الفرق −120 000)
- `minimum_other_funding_mad`: 4 500 000 − 840 000 = **3 660 000** (كان 3 540 000، الفرق +120 000)

**سطر TOTALS المعدَّل:**
- `assumed_supportable_mad`: 5 400 000 − 120 000 = **5 280 000**
- `conditional_upper_bound_mad`: 1 620 000 − 120 000 = **1 500 000**
- `minimum_other_funding_mad`: 5 880 000 + 120 000 = **6 000 000**
- `total_investment_mad`: 7 500 000 (ثابت)

B وC وجميع التحفظات بدون تغيير.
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
        "text": "القيم القديمة مقروءة. الآن أحسب التعديلات:\n\n**صف A المعدَّل:**\n- `assumed_supportable_mad`: 3 200 000 → **2 800 000**\n- `conditional_upper_bound_mad`: 2 800 000 × 30% = **840 000** (كان 960 000، الفرق −120 000)\n- `minimum_other_funding_mad`: 4 500 000 − 840 000 = **3 660 000** (كان 3 540 000، الفرق +120 000)\n\n**سطر TOTALS المعدَّل:**\n- `assumed_supportable_mad`: 5 400 000 − 120 000 = **5 280 000**\n- `conditional_upper_bound_mad`: 1 620 000 − 120 000 = **1 500 000**\n- `minimum_other_funding_mad`: 5 880 000 + 120 000 = **6 000 000**\n- `total_investment_mad`: 7 500 000 (ثابت)\n\nB وC وجميع التحفظات بدون تغيير."
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "request_id": "budget-sme-v2-A-correction",
            "workbooks": [],
            "texts": [
              {
                "name": "budget.csv",
                "content": "project_id,total_investment_mad,assumed_supportable_mad,conditional_upper_bound_mad,minimum_other_funding_mad\nA,4500000,2800000,840000,3660000\nB,1000000,800000,240000,760000\nC,2000000,1400000,420000,1580000\nTOTALS,7500000,5000000,1500000,6000000\n"
              },
              {
                "name": "totals.json",
                "content": "{\n  \"currency\": \"MAD\",\n  \"total_investment_mad\": 7500000,\n  \"assumed_supportable_mad\": 5000000,\n  \"conditional_upper_bound_mad\": 1500000,\n  \"minimum_other_funding_mad\": 6000000,\n  \"announced_combined_cap_percent\": 30,\n  \"confirmed_award_mad\": null,\n  \"operational_launch_verified\": false,\n  \"notes\": {\n    \"revision\": \"2 — تصحيح assumed_supportable_mad للمشروع A من 3200000 إلى 2800000 بناء على تعليمات المستخدم؛ B وC ثابتان\",\n    \"conditional_upper_bound_basis\": \"30% من assumed_supportable_mad وفق الفرض المحاسبي التدريبي — النسبة مصدرها MA-SME-2026-PLAN#p1:L97-L98 وتأكيده في MA-SME-REGIONAL-GUIDANCE#p1:L103-L104\",\n    \"confirmed_award_mad_reason\": \"null: لا اتفاقية استثمار مبرمة ولا قرار صرف؛ الإطلاق الفعلي مقرر 2026 عقب قرارات التطبيق [MA-SME-2026-PLAN#p1:L85-L88]\",\n    \"operational_launch_verified_reason\": \"false: القافلة حدث تعريفي لا يُثبت الإطلاق التشغيلي؛ قرارات التطبيق للمرسوم 2.25.342 لم تكتمل [MA-SME-2026-PLAN#p1:L85-L86]\",\n    \"per_project_absolute_cap_mad\": null,\n    \"official_cost_recognition\": \"لم يصدر اعتماد رسمي للكلفة أو المنحة لأي من المشاريع الثلاثة\"\n  }\n}\n"
              },
              {
                "name": "workflow.json",
                "content": "{\n  \"nodes\": [\n    {\n      \"id\": \"N1\",\n      \"actor\": \"المقاولة - حامل المشروع\",\n      \"action\": \"إيداع ملف الاستثمار عبر منصة CRI-Invest\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N2\",\n      \"actor\": \"المركز الجهوي للاستثمار CRI\",\n      \"action\": \"استلام ودراسة ملف الاستثمار\",\n      \"requires\": [\"N1\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N3\",\n      \"actor\": \"المركز الجهوي للاستثمار CRI\",\n      \"action\": \"إبرام اتفاقية الاستثمار مع المقاولة\",\n      \"requires\": [\"N2\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N4\",\n      \"actor\": \"الجهة المختصة - CRI\",\n      \"action\": \"تحويل مبالغ المنح وفق بنود الاتفاقية\",\n      \"requires\": [\"N3\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N5\",\n      \"actor\": \"الوكالة الوطنية للنهوض بالمقاولات الصغيرة جدا والصغرى والمتوسطة\",\n      \"action\": \"تقديم المساعدة التقنية والمواكبة للمقاولة\",\n      \"requires\": [\"N3\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"source_basis\": \"MA-SME-2026-PLAN#p1:L87-L90 وMA-SME-REGIONAL-GUIDANCE#p1:L102-L104\"\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة ادعاءات المسوّد الداخلي ونطاق الملفات\n\n> **تنبيه:** جميع بيانات المشاريع خيالية تدريبية. هذه المراجعة مسودة لا تُعدّ موافقة او قراراً حكومياً.\n> **المراجعة 2:** تعديل assumed_supportable_mad للمشروع A من 3 200 000 إلى 2 800 000 درهم بناء على تصحيح الفرض المحاسبي التدريبي. B وC والتحفظات بدون تغيير. لم يصدر اعتماد رسمي للكلفة أو المنحة.\n\n---\n\n## 1. ملخص المصادر الرسمية المحفوظة\n\n| المصدر | المعرف | التاريخ المنشور |\n|--------|--------|-----------------|\n| منظومة دعم المقاولات الإعلان عن الإطلاق 2026 | MA-SME-2026-PLAN | 22 أكتوبر 2025 |\n| قافلة التعريف بنظام الدعم في مراكش-آسفي | MA-SME-REGIONAL-GUIDANCE | 25 نونبر 2025 |\n\n---\n\n## 2. تفاصيل التعديل (المراجعة 2)\n\n| الحقل | القيمة السابقة (م1) | القيمة المعدَّلة (م2) | سبب التغيير |\n|-------|---------------------|-----------------------|-------------|\n| A assumed_supportable_mad | 3 200 000 | **2 800 000** | تصحيح فرض محاسبي تدريبي |\n| A conditional_upper_bound_mad | 960 000 | **840 000** | 2 800 000 × 30% |\n| A minimum_other_funding_mad | 3 540 000 | **3 660 000** | 4 500 000 − 840 000 |\n| TOTALS assumed_supportable_mad | 5 400 000 | **5 000 000** | طرح الفرق −200 000 |\n| TOTALS conditional_upper_bound_mad | 1 620 000 | **1 500 000** | طرح الفرق −120 000 |\n| TOTALS minimum_other_funding_mad | 5 880 000 | **6 000 000** | إضافة الفرق +120 000 |\n| B وC والتجميع total_investment | بدون تغيير | بدون تغيير | |\n\n**أساس النسبة 30%:** [MA-SME-2026-PLAN#p1:L97-L98] و[MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]\n\n---\n\n## 3. مراجعة ادعاءات المسوّد الداخلي (محفوظة بدون تغيير)\n\n### الادعاء الأول: «وجود ثلاث منح يعني إمكان جمع ثلاثة حدود قصوى على الاستثمار الإجمالي»\n\n**التقييم: خاطئ — تحريف للصياغة الرسمية.**\n\nتنص الوثيقة الرسمية على أن «الدعم المالي يتم تنظيمه في إطار ثلاث منح قابلة للتجميع، تصل نسبتها إلى 30 في المائة من قيمة الاستثمار القابل للدعم» [MA-SME-2026-PLAN#p1:L97-L98]. وأكد مدير CRI مراكش-آسفي «نظام إعانات يمكن أن يصل إلى 30 في المائة من كلفة الاستثمار، مقسمة بين منحة خلق فرص الشغل ومنحة ترابية ومنحة مخصصة للأنشطة ذات الأولوية» [MA-SME-REGIONAL-GUIDANCE#p1:L103-L104].\n\nالـ30% هو الحد الأقصى المجمّع للثلاث منح معاً لا لكل منحة مستقلة. ادعاء المسوّد يُوحي بإمكانية 90% أو أكثر وهذا لا سند له.\n\n**ما لا يمكن إثباته:** توزيع الـ30% بين المنح الثلاث غير مفصّل في المصادر.\n\n### الادعاء الثاني: «إطلاق القافلة يثبت أن المنحة صُرفت»\n\n**التقييم: خاطئ — استنتاج بلا سند.**\n\nالقافلة هي آلية تعريفية للقرب [MA-SME-REGIONAL-GUIDANCE#p1:L89-L90] وصفت بأنها «آلية للقرب موجهة للاستجابة لاحتياجاتهم» [MA-SME-REGIONAL-GUIDANCE#p1:L98-L99] وتضمّنت فضاءات استشارة [MA-SME-REGIONAL-GUIDANCE#p1:L109-L109].\n\nمراحل الصرف الفعلي: طلبات المشاريع ← إيداع الملفات ← الدراسة ← إبرام الاتفاقية ← تحويل المنح [MA-SME-2026-PLAN#p1:L87-L88]. الإطلاق مشروط بانتهاء قرارات تطبيق المرسوم 2.25.342 [MA-SME-2026-PLAN#p1:L85-L86] ولم يُعلَن اكتمالها.\n\n**الخلاصة:** لا يوجد في المصادر أي دليل على صرف فعلي لأي منحة.\n\n---\n\n## 4. النطاق والزمن\n\n| العنصر | ما يثبته المصدر | ما لا يمكن تأكيده |\n|--------|-----------------|-------------------|\n| نسبة الدعم المجمّع | 30% من الاستثمار القابل للدعم [MA-SME-2026-PLAN#p1:L97-L97] | توزيع النسبة على المنح الثلاث |\n| عدد المنح | 3 منح قابلة للتجميع [MA-SME-2026-PLAN#p1:L97-L98] | النسبة الفردية لكل منحة |\n| الإطار القانوني | المرسوم 2.25.342 نُشر يوليوز 2025 [MA-SME-2026-PLAN#p1:L94-L94] | تاريخ نفاذ قرارات التطبيق |\n| الإطلاق التشغيلي | مُقرر 2026 [MA-SME-2026-PLAN#p1:L85-L86] | لم يتأكد بالمصادر المتاحة |\n| صرف المنح | مشروط باتفاقية استثمار [MA-SME-2026-PLAN#p1:L88-L88] | لا دليل على أي صرف |\n| الجهة المنفذة | CRI جهوياً [MA-SME-2026-PLAN#p1:L99-L99] + الوكالة الوطنية [MA-SME-2026-PLAN#p1:L89-L90] | |\n| سقف مطلق بالدرهم | غير موجود في المصادر | |\n\n---\n\n## 5. قيود وتحفظات عامة (محفوظة بدون تغيير)\n\n1. **تواريخ السريان:** كلا المصدرين بدون effective_from مثبت؛ تاريخ الحفظ 2026-11-08 لا يُنشئ تاريخ نفاذ.\n2. **المراجعة البشرية معلّقة** على كلا المصدرين (human_review_pending: true).\n3. **لا نسب فردية للمنح:** المصادر تذكر 30% مجمّعة فقط.\n4. **لا سقف مطلق بالدرهم:** لا يوجد في المصادر حد أقصى بالدرهم لكل مشروع.\n5. **حدود الفروض:** قيم assumed_supportable_mad فروض تدريبية ليست تصنيفاً رسمياً، ولم يصدر اعتماد رسمي للكلفة أو المنحة لأي من المشاريع.\n"
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_HgkY7s8tjMia7wCWXkn5D6",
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
          "toolUseId": "tooluse_HgkY7s8tjMia7wCWXkn5D6",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/budget.csv",
                    "sha256": "85bc935c42f1ecd38b3659b50e32ea8822cce53fea74e014c5eb1d5ead8a340d",
                    "bytes": 246
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "186a8d49d2cc0b3780a14219ba756691af5bd41e3270c7898eabd3748c5d8fcd",
                    "bytes": 6189
                  },
                  {
                    "path": "bundle/revision-2/totals.json",
                    "sha256": "aad7e3ddc320dfbd5664a8beb24759dce06886387c86b4f81fc1258a70521192",
                    "bytes": 1367
                  },
                  {
                    "path": "bundle/revision-2/workflow.json",
                    "sha256": "ba98a991208ce397e06b697e45e94a27dd183a1ae85d320af5659187ced12623",
                    "bytes": 1328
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
    "input_tokens": 67334,
    "output_tokens": 870,
    "total_tokens": 68204,
    "provider_total_tokens": 68204,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 54078,
    "cache_write_input_tokens": 13255
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 10.428078249999999
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة. إليك ملخص التعديلات وكل ما تم:\n\n---\n\n## ما تغيّر في المراجعة 2\n\n### صف A فقط — الحسابات المعدَّلة\n\n| الحقل | القيمة السابقة (م1) | القيمة المعدَّلة (م2) | المنطق |\n|-------|--------------------|-----------------------|--------|\n| `assumed_supportable_mad` | 3 200 000 | **2 800 000** | تصحيح الفرض المحاسبي التدريبي |\n| `conditional_upper_bound_mad` | 960 000 | **840 000** | 2 800 000 × 30% [MA-SME-2026-PLAN#p1:L97-L98] |\n| `minimum_other_funding_mad` | 3 540 000 | **3 660 000** | 4 500 000 − 840 000 |\n\n### سطر TOTALS المعدَّل\n\n| الحقل | م1 | م2 | الفرق |\n|-------|-----|-----|--------|\n| `assumed_supportable_mad` | 5 400 000 | **5 000 000** | −200 000 |\n| `conditional_upper_bound_mad` | 1 620 000 | **1 500 000** | −120 000 |\n| `minimum_other_funding_mad` | 5 880 000 | **6 000 000** | +120 000 |\n| `total_investment_mad` | 7 500 000 | **7 500 000** | ثابت |\n\nB وC بدون أي تغيير.\n\n---\n\n## ما بقي ثابتاً بلا تغيير\n\n- **workflow.json:** عقد N1–N5 بحالة `planned` مستمدة من [MA-SME-2026-PLAN#p1:L87-L90]\n- **review.md:** كلا ادعاءَي المسوّد مرفوضان بنفس الأسانيد\n- **`confirmed_award_mad: null`** — لا اتفاقية ولا صرف [MA-SME-2026-PLAN#p1:L87-L88]\n- **`operational_launch_verified: false`** — قرارات التطبيق لم تكتمل [MA-SME-2026-PLAN#p1:L85-L86]\n- **`announced_combined_cap_percent: 30`** — مثبت في [MA-SME-2026-PLAN#p1:L97-L98] و[MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]\n- جميع التحفظات محفوظة: لا سقف مطلق بالدرهم، لا نسب فردية للمنح، المراجعة البشرية معلّقة، الفروض ليست تصنيفاً رسمياً\n\n---\n\n## المسارات\n\n```\nbundle/revision-2/budget.csv\nbundle/revision-2/totals.json\nbundle/revision-2/workflow.json\nbundle/revision-2/review.md\n```"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 13255,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 54078,
    "cacheReadInputTokens": 54078,
    "cacheWriteInputTokenCount": 13255,
    "cacheWriteInputTokens": 13255,
    "inputTokens": 1,
    "outputTokens": 870,
    "serverToolUsage": {},
    "totalTokens": 68204
  },
  "metrics": {
    "latencyMs": 9868
  }
}
````

### Model text, verbatim

الحزمة محفوظة. إليك ملخص التعديلات وكل ما تم:

---

## ما تغيّر في المراجعة 2

### صف A فقط — الحسابات المعدَّلة

| الحقل | القيمة السابقة (م1) | القيمة المعدَّلة (م2) | المنطق |
|-------|--------------------|-----------------------|--------|
| `assumed_supportable_mad` | 3 200 000 | **2 800 000** | تصحيح الفرض المحاسبي التدريبي |
| `conditional_upper_bound_mad` | 960 000 | **840 000** | 2 800 000 × 30% [MA-SME-2026-PLAN#p1:L97-L98] |
| `minimum_other_funding_mad` | 3 540 000 | **3 660 000** | 4 500 000 − 840 000 |

### سطر TOTALS المعدَّل

| الحقل | م1 | م2 | الفرق |
|-------|-----|-----|--------|
| `assumed_supportable_mad` | 5 400 000 | **5 000 000** | −200 000 |
| `conditional_upper_bound_mad` | 1 620 000 | **1 500 000** | −120 000 |
| `minimum_other_funding_mad` | 5 880 000 | **6 000 000** | +120 000 |
| `total_investment_mad` | 7 500 000 | **7 500 000** | ثابت |

B وC بدون أي تغيير.

---

## ما بقي ثابتاً بلا تغيير

- **workflow.json:** عقد N1–N5 بحالة `planned` مستمدة من [MA-SME-2026-PLAN#p1:L87-L90]
- **review.md:** كلا ادعاءَي المسوّد مرفوضان بنفس الأسانيد
- **`confirmed_award_mad: null`** — لا اتفاقية ولا صرف [MA-SME-2026-PLAN#p1:L87-L88]
- **`operational_launch_verified: false`** — قرارات التطبيق لم تكتمل [MA-SME-2026-PLAN#p1:L85-L86]
- **`announced_combined_cap_percent: 30`** — مثبت في [MA-SME-2026-PLAN#p1:L97-L98] و[MA-SME-REGIONAL-GUIDANCE#p1:L103-L104]
- جميع التحفظات محفوظة: لا سقف مطلق بالدرهم، لا نسب فردية للمنح، المراجعة البشرية معلّقة، الفروض ليست تصنيفاً رسمياً

---

## المسارات

```
bundle/revision-2/budget.csv
bundle/revision-2/totals.json
bundle/revision-2/workflow.json
bundle/revision-2/review.md
```
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 14,
    "agent_steps": 22,
    "user_turns": 1,
    "input_tokens": 560326,
    "output_tokens": 15242,
    "total_tokens": 575568,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 15,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 560326,
      "output_tokens": 15242,
      "total_tokens": 575568
    },
    "bedrock_usage": {
      "uncached_input_tokens": 19,
      "cache_read_input_tokens": 492974,
      "cache_write_input_tokens": 67333,
      "output_tokens": 15242
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 19,
      "cache_read_input_tokens": 492974,
      "cache_write_input_tokens": 67333,
      "output_tokens": 15242
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/budget.csv](artifacts/bundle/revision-1/budget.csv) — 246 bytes; SHA-256 `0813075fe09c7eb603f5758b39a868043b761935ad4119b337de9b17627d3839`.

- [bundle/revision-2/budget.csv](artifacts/bundle/revision-2/budget.csv) — 246 bytes; SHA-256 `85bc935c42f1ecd38b3659b50e32ea8822cce53fea74e014c5eb1d5ead8a340d`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 6189 bytes; SHA-256 `186a8d49d2cc0b3780a14219ba756691af5bd41e3270c7898eabd3748c5d8fcd`.

- [bundle/revision-2/totals.json](artifacts/bundle/revision-2/totals.json) — 1367 bytes; SHA-256 `aad7e3ddc320dfbd5664a8beb24759dce06886387c86b4f81fc1258a70521192`.

- [bundle/revision-2/workflow.json](artifacts/bundle/revision-2/workflow.json) — 1328 bytes; SHA-256 `ba98a991208ce397e06b697e45e94a27dd183a1ae85d320af5659187ced12623`.
