# Exact Bedrock Converse walkthrough — GOV-TA-QA-015-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-QA-015-ar",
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
    "interface_id": "government-case-files",
    "tool_language": "ar",
    "error_message_language": "ar",
    "tools_sha256": "57174c5ccc4d7367d09ce67fa4b86f37eafaaafbe0b2dd5951782abc35c23da0",
    "error_messages_sha256": "65686fa698c80f836227b4c394177a2b4602074ae3136d349a7e7df853175afc",
    "conditions_sha256": "84292b7288f0045bc42d75e698b3aac13bfa3cb25d4299b070c1c04a3bf07c7e",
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
      "toolSpec": {
        "name": "list_case_files",
        "description": "اعرض سجل ملفات المدخلات الخيالية كاملاً. هذه بيانات الحالة وليست أدلة رسمية.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"content\":{\"type\":\"string\",\"description\":\"ملاحظة كاملة بترميز JSON.\"}},\"required\":[\"content\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": false
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "read_case_file",
        "description": "اقرأ نافذة أسطر من ملف حالة خيالية مسجل (CSV أو JSON أو نص أو نص PDF الأصلي)؛ الصفحة الافتراضية 1. لا تستخرج هذه الأداة نص الصور في PDF.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"content\":{\"type\":\"string\",\"description\":\"ملاحظة كاملة بترميز JSON.\"}},\"required\":[\"content\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "file_id": {
                "type": "string"
              },
              "page": {
                "type": "integer",
                "minimum": 1
              },
              "start_line": {
                "type": "integer",
                "minimum": 1
              },
              "max_lines": {
                "type": "integer",
                "minimum": 1,
                "maximum": 120
              }
            },
            "required": [
              "file_id"
            ],
            "additionalProperties": false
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
        "text": "راجع حزمة التحضير الخيالية لثلاثة مشاريع مبانٍ مدرسية في قطر في projects.json وinventory.csv وفق بطاقات الخدمات الرسمية المحفوظة. أحتاج تدقيق جاهزية المستندات المزعومة وتوزيع مسؤوليات المتابعة، لا ترخيصاً أو طلباً حكومياً مكتملًا. الملفات المذكورة في الفهرس غير مرفقة، ووجودها ادعاء تدريبي فقط. استخدم تاريخ التقييم في projects.json.\nاحفظ inventory_audit.json: fictional=true وactual_submission=false وassessment_date، ثم items ككائن مفاتيحه كل item_id في الفهرس، ولكل عنصر intended_case وdocument_case وvalid_until (نص التاريخ أو null للفراغ) وstatus وreason عربي. اختر status من claimed_present (مدّعى وجوده ومتسق ظاهرياً)، missing، expired، wrong_project، wrong_scope، unverified_type (لا يمكن تحديد مطابقة نوع المستند للمطلوب من الوصف)؛ عند تعدد المشاكل اشرحها في reason. لا تعني claimed_present اعتماد المستند. واحفظ cases.json: fictional=true وactual_submission=false وcases ككائن مفاتيحه A وB وC؛ لكل حالة route_document_id وinitial_request_complete (قيمة منطقية تعني اكتمال عناصر بدء الطلب في الفهرس فقط) وmissing_initial_items وlater_gaps (مصفوفتا نصوص) وrenewal_amount_due_qar (رقم إن أمكن إثبات استحقاقه وإلا null) وnext_action عربي. لا تسوِّ بين استكمال قائمة المرحلة الأولى واستكمال الخدمة.\nاحفظ workflow.json بخطة متابعة محلية: nodes مصفوفة غير فارغة؛ لكل عقدة id فريد، وactor وaction نصان، وrequires مصفوفة معرفات عقد موجودة دون تكرار أو دورات ([] إن لم توجد سابقة)، وstatus=planned. اختر التبعيات المدعومة، وميّز اقتراحك التنظيمي عن التسلسل الحكومي الملزم. احفظ review.md بالأدلة لشرح المسارات والفجوات وحدود الرسوم والأوقات والتعارضات أو الألفاظ التي تستلزم توضيح الجهة. اقتبس ما يسند النتائج من المصادر، ولا تُكمل تعليمات غير متاحة من عندك. إذا وصل تصحيح للفهرس فاحفظ حزمة كاملة محدثة مع إبقاء الوقائع الأخرى ثابتة. أعطني مسارات الملفات الأربع الأخيرة."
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
    "input_tokens": 14039,
    "output_tokens": 57,
    "total_tokens": 14096,
    "provider_total_tokens": 14096,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 14036
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.666856767005811
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بقراءة الحالة والملفات المتاحة أولاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_case",
            "toolUseId": "tooluse_PDMiR6buoCd2EK78eXZE3l",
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
        "inputTokens": 14036,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 14036,
    "cacheWriteInputTokens": 14036,
    "inputTokens": 3,
    "outputTokens": 57,
    "serverToolUsage": {},
    "totalTokens": 14096
  },
  "metrics": {
    "latencyMs": 1216
  }
}
```

### Model text, verbatim

سأبدأ بقراءة الحالة والملفات المتاحة أولاً.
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
        "text": "سأبدأ بقراءة الحالة والملفات المتاحة أولاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_case",
          "toolUseId": "tooluse_PDMiR6buoCd2EK78eXZE3l",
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
          "toolUseId": "tooluse_PDMiR6buoCd2EK78eXZE3l",
          "content": [
            {
              "json": {
                "fictional": true,
                "content": "{\"fictional\": true, \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمؤسسة حقيقية، وليست مستنداً أو موافقة حكومية. المواد الرسمية منفصلة وأصلية.\", \"attachments\": \"الملفان projects.json وinventory.csv هما وقائع وفهرس ادعاءات تدريبية فقط. الملفات المسماة في الفهرس غير مرفقة. لا تنشئ خرائط أو تراخيص أو شهادات أو توقيعات أو أختام.\", \"input\": \"اقرأ الملفين كاملين؛ التاريخ المرجعي داخلهما. لم تُراجع صحة أي مستند حكومي ولم يُقدَّم طلب.\"}"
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
    "input_tokens": 14407,
    "output_tokens": 29,
    "total_tokens": 14436,
    "provider_total_tokens": 14436,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14036,
    "cache_write_input_tokens": 370
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3279575869964901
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
            "name": "list_case_files",
            "toolUseId": "tooluse_glcwMQSpHSYPsQr5NZ4a2M",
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
        "inputTokens": 370,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14036,
    "cacheReadInputTokens": 14036,
    "cacheWriteInputTokenCount": 370,
    "cacheWriteInputTokens": 370,
    "inputTokens": 1,
    "outputTokens": 29,
    "serverToolUsage": {},
    "totalTokens": 14436
  },
  "metrics": {
    "latencyMs": 847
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
          "name": "list_case_files",
          "toolUseId": "tooluse_glcwMQSpHSYPsQr5NZ4a2M",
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
          "toolUseId": "tooluse_glcwMQSpHSYPsQr5NZ4a2M",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"files\": [{\"file_id\": \"projects\", \"filename\": \"projects.json\", \"format\": \"json\", \"bytes\": 1325, \"sha256\": \"195a36364820f898a2ae334d4f3ab06af08dce5a067bcda8c0e2d5040410aeed\", \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمؤسسة حقيقية، وليست مستنداً أو موافقة حكومية. المواد الرسمية منفصلة وأصلية.\"}, {\"file_id\": \"inventory\", \"filename\": \"inventory.csv\", \"format\": \"csv\", \"bytes\": 1136, \"sha256\": \"56204fccc547a30967ff2e84ca0a7938f71030038e0ecd951b7d5a687b171e7b\", \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمؤسسة حقيقية، وليست مستنداً أو موافقة حكومية. المواد الرسمية منفصلة وأصلية.\"}]}"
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
    "input_tokens": 14838,
    "output_tokens": 48,
    "total_tokens": 14886,
    "provider_total_tokens": 14886,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14406,
    "cache_write_input_tokens": 431
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3335248160001356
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
              "file_id": "projects"
            },
            "name": "read_case_file",
            "toolUseId": "tooluse_GJPvOLqFx0IBr5qDLtrFad",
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
        "inputTokens": 431,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14406,
    "cacheReadInputTokens": 14406,
    "cacheWriteInputTokenCount": 431,
    "cacheWriteInputTokens": 431,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 14886
  },
  "metrics": {
    "latencyMs": 918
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
            "file_id": "projects"
          },
          "name": "read_case_file",
          "toolUseId": "tooluse_GJPvOLqFx0IBr5qDLtrFad",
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
          "toolUseId": "tooluse_GJPvOLqFx0IBr5qDLtrFad",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"file_id\": \"projects\", \"filename\": \"projects.json\", \"sha256\": \"195a36364820f898a2ae334d4f3ab06af08dce5a067bcda8c0e2d5040410aeed\", \"page\": 1, \"page_count\": 1, \"line_count\": 23, \"start_line\": 1, \"end_line\": 23, \"lines\": [{\"line\": 1, \"text\": \"{\"}, {\"line\": 2, \"text\": \"  \\\"fictional\\\": true,\"}, {\"line\": 3, \"text\": \"  \\\"provenance\\\": \\\"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمؤسسة حقيقية، وليست مستنداً أو موافقة حكومية. المواد الرسمية منفصلة وأصلية.\\\",\"}, {\"line\": 4, \"text\": \"  \\\"assessment_date\\\": \\\"2026-11-08\\\",\"}, {\"line\": 5, \"text\": \"  \\\"projects\\\": {\"}, {\"line\": 6, \"text\": \"    \\\"A\\\": {\"}, {\"line\": 7, \"text\": \"      \\\"name\\\": \\\"موقع ألف التدريبي\\\",\"}, {\"line\": 8, \"text\": \"      \\\"proposal\\\": \\\"بناء فصول دراسية إضافية في مبنى المنشأة الحالي؛ لا ضم أرض أو مبنى مجاور.\\\",\"}, {\"line\": 9, \"text\": \"      \\\"licence_status\\\": \\\"unknown\\\"\"}, {\"line\": 10, \"text\": \"    },\"}, {\"line\": 11, \"text\": \"    \\\"B\\\": {\"}, {\"line\": 12, \"text\": \"      \\\"name\\\": \\\"موقع باء التدريبي\\\",\"}, {\"line\": 13, \"text\": \"      \\\"proposal\\\": \\\"ضم قطعة أرض مجاورة خالية؛ لا مبنى على القطعة.\\\",\"}, {\"line\": 14, \"text\": \"      \\\"licence_status\\\": \\\"expired_unspecified_licence\\\"\"}, {\"line\": 15, \"text\": \"    },\"}, {\"line\": 16, \"text\": \"    \\\"C\\\": {\"}, {\"line\": 17, \"text\": \"      \\\"name\\\": \\\"موقع جيم التدريبي\\\",\"}, {\"line\": 18, \"text\": \"      \\\"proposal\\\": \\\"ضم مبنى مجاور قائم إلى حرم المنشأة.\\\",\"}, {\"line\": 19, \"text\": \"      \\\"licence_status\\\": \\\"unknown\\\"\"}, {\"line\": 20, \"text\": \"    }\"}, {\"line\": 21, \"text\": \"  },\"}, {\"line\": 22, \"text\": \"  \\\"meaning\\\": \\\"حالة الرخصة في B وصف لفهرس خيالي دون تحديد نوعها؛ لا يثبت انطباق بند تجديد بعينه أو استحقاق مبلغ مالي. available يعني ادعاء صاحب الفهرس وجود الملف، وليس فحص أصل الملف.\\\"\"}, {\"line\": 23, \"text\": \"}\"}]}"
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
    "input_tokens": 15958,
    "output_tokens": 48,
    "total_tokens": 16006,
    "provider_total_tokens": 16006,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14837,
    "cache_write_input_tokens": 1120
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4854128770020907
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
              "file_id": "inventory"
            },
            "name": "read_case_file",
            "toolUseId": "tooluse_iu37DkfSLZ2YBeCxRXnsTl",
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
        "inputTokens": 1120,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14837,
    "cacheReadInputTokens": 14837,
    "cacheWriteInputTokenCount": 1120,
    "cacheWriteInputTokens": 1120,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 16006
  },
  "metrics": {
    "latencyMs": 838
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
            "file_id": "inventory"
          },
          "name": "read_case_file",
          "toolUseId": "tooluse_iu37DkfSLZ2YBeCxRXnsTl",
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
          "toolUseId": "tooluse_iu37DkfSLZ2YBeCxRXnsTl",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"file_id\": \"inventory\", \"filename\": \"inventory.csv\", \"sha256\": \"56204fccc547a30967ff2e84ca0a7938f71030038e0ecd951b7d5a687b171e7b\", \"page\": 1, \"page_count\": 1, \"line_count\": 14, \"start_line\": 1, \"end_line\": 14, \"lines\": [{\"line\": 1, \"text\": \"item_id,intended_case,document_case,label,available,scope,valid_until,claimed_filename\"}, {\"line\": 2, \"text\": \"I01,A,A,خرائط المبنى,true,proposed_extension,,maps_A.pdf\"}, {\"line\": 3, \"text\": \"I02,A,A,كتاب توسعة مبنى,false,proposed_extension,,letter_A.pdf\"}, {\"line\": 4, \"text\": \"I03,B,B,طلب ضم قطعة أرض مجاورة,true,adjacent_land,,request_B.pdf\"}, {\"line\": 5, \"text\": \"I04,B,B,تقرير معاينة,true,enlarged_campus,2027-01-31,inspection_02.pdf\"}, {\"line\": 6, \"text\": \"I05,B,B,موافقة وزارة التجارة والصناعة,true,added_land,,commerce_B.pdf\"}, {\"line\": 7, \"text\": \"I06,B,B,وثيقة تأمين مركبة,true,vehicle,2027-01-31,vehicle_B.pdf\"}, {\"line\": 8, \"text\": \"I07,B,B,السجل التجاري,true,school,,registry_B.pdf\"}, {\"line\": 9, \"text\": \"I08,C,C,طلب ضم مبنى مجاور,true,adjacent_building,,request_C.pdf\"}, {\"line\": 10, \"text\": \"I09,C,C,تقرير معاينة,true,existing_campus_only,2027-01-31,inspection_C_old.pdf\"}, {\"line\": 11, \"text\": \"I10,C,B,موافقة وزارة التجارة والصناعة,true,added_land,,commerce_B_copy.pdf\"}, {\"line\": 12, \"text\": \"I11,C,C,شهادة الدفاع المدني,false,enlarged_campus,,civil_defence_C.pdf\"}, {\"line\": 13, \"text\": \"I12,C,C,الرخصة المرورية,true,unspecified,,traffic_C.pdf\"}, {\"line\": 14, \"text\": \"I13,C,C,السجل التجاري,true,school,,registry_C.pdf\"}]}"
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
    "input_tokens": 16806,
    "output_tokens": 53,
    "total_tokens": 16859,
    "provider_total_tokens": 16859,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15957,
    "cache_write_input_tokens": 848
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5109830440051155
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أطلع على الوثائق الرسمية المحفوظة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_AzMyRVs6EXKUplxfn98x2J",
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
        "inputTokens": 848,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15957,
    "cacheReadInputTokens": 15957,
    "cacheWriteInputTokenCount": 848,
    "cacheWriteInputTokens": 848,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 16859
  },
  "metrics": {
    "latencyMs": 1063
  }
}
```

### Model text, verbatim

الآن أطلع على الوثائق الرسمية المحفوظة.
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
        "text": "الآن أطلع على الوثائق الرسمية المحفوظة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_AzMyRVs6EXKUplxfn98x2J",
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
          "toolUseId": "tooluse_AzMyRVs6EXKUplxfn98x2J",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "QA-SCHOOL-EXTENSION",
                    "title": "توسعة مبنى لمنشأة تعليمية خاصة",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%AA%D9%88%D8%B3%D8%B9%D8%A9-%D9%85%D8%A8%D9%86%D9%89-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2c7a6798e422f45ac434",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T10:55:46.049293+00:00",
                    "sha256": "af1dad67f5f9e595db77154ce0d8ccc988ee711f4bfbfd9cb1e3ae228b9d6adb",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      50
                    ]
                  },
                  {
                    "document_id": "QA-SCHOOL-LAND",
                    "title": "ضم قطعة أرض مجاورة لمنشأة تعليمية خاصة",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%B6%D9%85-%D9%82%D8%B7%D8%B9%D8%A9-%D8%A3%D8%B1%D8%B6-%D9%85%D8%AC%D8%A7%D9%88%D8%B1%D8%A9-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2b6722938a05a01e5686",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T10:55:46.275782+00:00",
                    "sha256": "8ccd9f954c1b8b22145bcb8311d75d5b430d27e8b183bc0239b71a494c8f9a63",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      56
                    ]
                  },
                  {
                    "document_id": "QA-SCHOOL-BUILDING",
                    "title": "ضم مبنى مجاور لمنشأة تعليمية خاصة",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%B6%D9%85-%D9%85%D8%A8%D9%86%D9%89-%D9%85%D8%AC%D8%A7%D9%88%D8%B1-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2a9d6798e422f45ac404",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T10:55:46.296203+00:00",
                    "sha256": "61392f005b6c3f6839230d77fe975d4313c6ec1203582bf7c15564a1ee3fbcf1",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      57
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
  "number": 6,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 17962,
    "output_tokens": 53,
    "total_tokens": 18015,
    "provider_total_tokens": 18015,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16805,
    "cache_write_input_tokens": 1156
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3031724600004964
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
              "document_id": "QA-SCHOOL-EXTENSION"
            },
            "name": "read_document",
            "toolUseId": "tooluse_osiHO5IOzNAOffqXWXVGtY",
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
        "inputTokens": 1156,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16805,
    "cacheReadInputTokens": 16805,
    "cacheWriteInputTokenCount": 1156,
    "cacheWriteInputTokens": 1156,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 18015
  },
  "metrics": {
    "latencyMs": 951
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
            "document_id": "QA-SCHOOL-EXTENSION"
          },
          "name": "read_document",
          "toolUseId": "tooluse_osiHO5IOzNAOffqXWXVGtY",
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
          "toolUseId": "tooluse_osiHO5IOzNAOffqXWXVGtY",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-SCHOOL-EXTENSION",
                  "title": "توسعة مبنى لمنشأة تعليمية خاصة",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%AA%D9%88%D8%B3%D8%B9%D8%A9-%D9%85%D8%A8%D9%86%D9%89-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2c7a6798e422f45ac434",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:55:46.049293+00:00",
                  "sha256": "af1dad67f5f9e595db77154ce0d8ccc988ee711f4bfbfd9cb1e3ae228b9d6adb",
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
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%AA%D9%88%D8%B3%D8%B9%D8%A9-%D9%85%D8%A8%D9%86%D9%89-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2c7a6798e422f45ac434#mainContent>"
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
                    "text": "أعمال <https://www.sharek.gov.qa/categories/business/676aab8af2726b0091668581>"
                  },
                  {
                    "line": 17,
                    "text": "البلدية والبناء <https://www.sharek.gov.qa/categories/municipality-and-construction/676aaf8ff2726b0091691828>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة التربية والتعليم و ال... <https://www.sharek.gov.qa/categories/ministry-of-education-and-higher-education/679bf8cedb45875d7d3f0a9d>"
                  },
                  {
                    "line": 19,
                    "text": "توسعة مبنى لمنشأة تعليمية خاصة"
                  },
                  {
                    "line": 20,
                    "text": "توسعة مبنى لمنشأة تعليمية خاصة"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة التربية والتعليم و التعليم العالي"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الخميس, يناير 30, 2025"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى توسعة مبنى لمنشأة تعليمية خاصة (بناء فصول دراسية) بغرض زيادة الطاقة الاستيعابية."
                  },
                  {
                    "line": 26,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 27,
                    "text": "تقليدية"
                  },
                  {
                    "line": 28,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 29,
                    "text": "1. خرائط المبنى."
                  },
                  {
                    "line": 30,
                    "text": "2. كتاب توسعة مبنى لمنشأة تعليمية خاصة."
                  },
                  {
                    "line": 31,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 32,
                    "text": "لا يوجد"
                  },
                  {
                    "line": 33,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 34,
                    "text": "مجانية"
                  },
                  {
                    "line": 35,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 36,
                    "text": "44044444"
                  },
                  {
                    "line": 37,
                    "text": "الخط الساخن: 155"
                  },
                  {
                    "line": 38,
                    "text": "nd@edu.gov.qa"
                  },
                  {
                    "line": 39,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 40,
                    "text": "19 أيام عمل"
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
                  "Complete retained document; independent source review pending. Capture date is not an effective date.",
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
    "input_tokens": 20151,
    "output_tokens": 53,
    "total_tokens": 20204,
    "provider_total_tokens": 20204,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17961,
    "cache_write_input_tokens": 2189
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7154874460029532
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
              "document_id": "QA-SCHOOL-LAND"
            },
            "name": "read_document",
            "toolUseId": "tooluse_vslo4D3onC7GCyjR40CHmF",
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
        "inputTokens": 2189,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17961,
    "cacheReadInputTokens": 17961,
    "cacheWriteInputTokenCount": 2189,
    "cacheWriteInputTokens": 2189,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 20204
  },
  "metrics": {
    "latencyMs": 1374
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
            "document_id": "QA-SCHOOL-LAND"
          },
          "name": "read_document",
          "toolUseId": "tooluse_vslo4D3onC7GCyjR40CHmF",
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
          "toolUseId": "tooluse_vslo4D3onC7GCyjR40CHmF",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-SCHOOL-LAND",
                  "title": "ضم قطعة أرض مجاورة لمنشأة تعليمية خاصة",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%B6%D9%85-%D9%82%D8%B7%D8%B9%D8%A9-%D8%A3%D8%B1%D8%B6-%D9%85%D8%AC%D8%A7%D9%88%D8%B1%D8%A9-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2b6722938a05a01e5686",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:55:46.275782+00:00",
                  "sha256": "8ccd9f954c1b8b22145bcb8311d75d5b430d27e8b183bc0239b71a494c8f9a63",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    56
                  ]
                },
                "page": 1,
                "total_lines": 56,
                "start_line": 1,
                "end_line": 56,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%B6%D9%85-%D9%82%D8%B7%D8%B9%D8%A9-%D8%A3%D8%B1%D8%B6-%D9%85%D8%AC%D8%A7%D9%88%D8%B1%D8%A9-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2b6722938a05a01e5686#mainContent>"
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
                    "text": "أعمال <https://www.sharek.gov.qa/categories/business/676aab8af2726b0091668581>"
                  },
                  {
                    "line": 17,
                    "text": "البلدية والبناء <https://www.sharek.gov.qa/categories/municipality-and-construction/676aaf8ff2726b0091691828>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة التربية والتعليم و ال... <https://www.sharek.gov.qa/categories/ministry-of-education-and-higher-education/679bf8cedb45875d7d3f0a9d>"
                  },
                  {
                    "line": 19,
                    "text": "ضم قطعة أرض مجاورة لمنشأة ت..."
                  },
                  {
                    "line": 20,
                    "text": "ضم قطعة أرض مجاورة لمنشأة تعليمية خاصة"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة التربية والتعليم و التعليم العالي"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الخميس, يناير 30, 2025"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى ضم مبنى مجاور لمنشأة تعليمية خاصة لزيادة الطاقة الاستيعابية."
                  },
                  {
                    "line": 26,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 27,
                    "text": "رقمية غير مكتملة"
                  },
                  {
                    "line": 28,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 29,
                    "text": "\"عند تقديم الطلب:"
                  },
                  {
                    "line": 30,
                    "text": "1. طلب ضم قطعة أرض مجاورة لمنشأة تعليمية خاصة لزيادة الطاقة الاستيعابية."
                  },
                  {
                    "line": 31,
                    "text": "أثناء سير الخدمة:"
                  },
                  {
                    "line": 32,
                    "text": "1. تقرير معاينة لكامل حرم المنشأة التعليمية الخاصة بعد ضم قطعة أرض."
                  },
                  {
                    "line": 33,
                    "text": "2. موافقة من وزارة التجارة والصناعة على قطعة أرض المضافة."
                  },
                  {
                    "line": 34,
                    "text": "3. الرخصة المرورية."
                  },
                  {
                    "line": 35,
                    "text": "4. السجل التجاري.\""
                  },
                  {
                    "line": 36,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 37,
                    "text": "1. أن يكون تقرير المعاينة ساري المفعول."
                  },
                  {
                    "line": 38,
                    "text": "2. في حال كانت الرخصة منتهية الصلاحية يجب تجديدها مع تعديل البيانات ودفع مبلغ قدره 3000 ريال قطري."
                  },
                  {
                    "line": 39,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 40,
                    "text": "مجانية"
                  },
                  {
                    "line": 41,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 42,
                    "text": "44044444"
                  },
                  {
                    "line": 43,
                    "text": "الخط الساخن: 155"
                  },
                  {
                    "line": 44,
                    "text": "nd@edu.gov.qa"
                  },
                  {
                    "line": 45,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 46,
                    "text": "5 أشهر عمل و13 يوم"
                  },
                  {
                    "line": 47,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 48,
                    "text": "لا"
                  },
                  {
                    "line": 49,
                    "text": "نعم"
                  },
                  {
                    "line": 50,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 51,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 52,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 53,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 54,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 55,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 56,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document; independent source review pending. Capture date is not an effective date.",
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
    "input_tokens": 22697,
    "output_tokens": 53,
    "total_tokens": 22750,
    "provider_total_tokens": 22750,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20150,
    "cache_write_input_tokens": 2546
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5843689479952445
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
              "document_id": "QA-SCHOOL-BUILDING"
            },
            "name": "read_document",
            "toolUseId": "tooluse_uoQvmkJ1Jly1APX3xi7aTG",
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
        "inputTokens": 2546,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20150,
    "cacheReadInputTokens": 20150,
    "cacheWriteInputTokenCount": 2546,
    "cacheWriteInputTokens": 2546,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 22750
  },
  "metrics": {
    "latencyMs": 1223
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
            "document_id": "QA-SCHOOL-BUILDING"
          },
          "name": "read_document",
          "toolUseId": "tooluse_uoQvmkJ1Jly1APX3xi7aTG",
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
          "toolUseId": "tooluse_uoQvmkJ1Jly1APX3xi7aTG",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-SCHOOL-BUILDING",
                  "title": "ضم مبنى مجاور لمنشأة تعليمية خاصة",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%B6%D9%85-%D9%85%D8%A8%D9%86%D9%89-%D9%85%D8%AC%D8%A7%D9%88%D8%B1-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2a9d6798e422f45ac404",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:55:46.296203+00:00",
                  "sha256": "61392f005b6c3f6839230d77fe975d4313c6ec1203582bf7c15564a1ee3fbcf1",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    57
                  ]
                },
                "page": 1,
                "total_lines": 57,
                "start_line": 1,
                "end_line": 57,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%B6%D9%85-%D9%85%D8%A8%D9%86%D9%89-%D9%85%D8%AC%D8%A7%D9%88%D8%B1-%D9%84%D9%85%D9%86%D8%B4%D8%A3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D8%AE%D8%A7%D8%B5%D8%A9/679b2a9d6798e422f45ac404#mainContent>"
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
                    "text": "أعمال <https://www.sharek.gov.qa/categories/business/676aab8af2726b0091668581>"
                  },
                  {
                    "line": 17,
                    "text": "البلدية والبناء <https://www.sharek.gov.qa/categories/municipality-and-construction/676aaf8ff2726b0091691828>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة التربية والتعليم و ال... <https://www.sharek.gov.qa/categories/ministry-of-education-and-higher-education/679bf8cedb45875d7d3f0a9d>"
                  },
                  {
                    "line": 19,
                    "text": "ضم مبنى مجاور لمنشأة تعليمي..."
                  },
                  {
                    "line": 20,
                    "text": "ضم مبنى مجاور لمنشأة تعليمية خاصة"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة التربية والتعليم و التعليم العالي"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الخميس, يناير 30, 2025"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى ضم مبنى مجاور لمنشأة تعليمية خاصة لزيادة الطاقة الاستيعابية."
                  },
                  {
                    "line": 26,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 27,
                    "text": "رقمية غير مكتملة"
                  },
                  {
                    "line": 28,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 29,
                    "text": "عند تقديم الطلب:"
                  },
                  {
                    "line": 30,
                    "text": "1. طلب ضم مبنى مجاور لمنشأة تعليمية خاصة لزيادة الطاقة الاستيعابية."
                  },
                  {
                    "line": 31,
                    "text": "أثناء سير الخدمة:"
                  },
                  {
                    "line": 32,
                    "text": "1. تقرير معاينة لكامل حرم المنشأة التعليمية الخاصة بعد ضم المبنى."
                  },
                  {
                    "line": 33,
                    "text": "2. موافقة من وزارة التجارة والصناعة على المبنى المضاف."
                  },
                  {
                    "line": 34,
                    "text": "3. شهادة الدفاع المدني"
                  },
                  {
                    "line": 35,
                    "text": "4. الرخصة المرورية."
                  },
                  {
                    "line": 36,
                    "text": "5. السجل التجاري."
                  },
                  {
                    "line": 37,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 38,
                    "text": "1. أن يكون تقرير المعاينة ساري المفعول."
                  },
                  {
                    "line": 39,
                    "text": "2. في حال كانت الرخصة منتهية الصلاحية يجب تجديدها مع تعديل البيانات ودفع مبلغ قدره 3000 ريال قطري."
                  },
                  {
                    "line": 40,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 41,
                    "text": "مجانية"
                  },
                  {
                    "line": 42,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 43,
                    "text": "44044444"
                  },
                  {
                    "line": 44,
                    "text": "الخط الساخن: 155"
                  },
                  {
                    "line": 45,
                    "text": "nd@edu.gov.qa"
                  },
                  {
                    "line": 46,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 47,
                    "text": "5 أشهر عمل و13 يوم"
                  },
                  {
                    "line": 48,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 49,
                    "text": "لا"
                  },
                  {
                    "line": 50,
                    "text": "نعم"
                  },
                  {
                    "line": 51,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 52,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 53,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 54,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 55,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 56,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 57,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document; independent source review pending. Capture date is not an effective date.",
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
  "number": 9,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 25188,
    "output_tokens": 1812,
    "total_tokens": 27000,
    "provider_total_tokens": 27000,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22696,
    "cache_write_input_tokens": 2491
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 17.770121391993598
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. الآن جمعت كل البيانات اللازمة. سأحلل كل عنصر ثم أحفظ الملفات الأربعة.\n\n**ملخص التحليل قبل الحفظ:**\n\n**المشاريع:**\n- A: توسعة مبنى داخلي → المسار: QA-SCHOOL-EXTENSION (خرائط + كتاب توسعة)\n- B: ضم قطعة أرض خالية → المسار: QA-SCHOOL-LAND\n- C: ضم مبنى مجاور قائم → المسار: QA-SCHOOL-BUILDING\n\n**تحليل كل عنصر من الفهرس:**\n\n- I01: خرائط المبنى، A→A، available=true، scope=proposed_extension. ✓ مطلوب في QA-SCHOOL-EXTENSION [L29]. → `claimed_present`\n- I02: كتاب توسعة، A→A، available=**false**. → `missing`\n- I03: طلب ضم قطعة أرض، B→B، available=true، scope=adjacent_land. ✓ مطلوب [QA-SCHOOL-LAND L30]. → `claimed_present`\n- I04: تقرير معاينة، B→B، available=true، scope=enlarged_campus، valid_until=2027-01-31. مطلوب [L32]. اشتراط: يكون ساريًا [L37]. بتاريخ التقييم 2026-11-08 لا يزال ساريًا. → `claimed_present`\n- I05: موافقة وزارة التجارة، B→B، available=true، scope=added_land. ✓ مطلوب [L33]. → `claimed_present`\n- I06: وثيقة تأمين مركبة، B→B، available=true، scope=vehicle، valid_until=2027-01-31. **لا يوجد في قائمة QA-SCHOOL-LAND** → `wrong_scope`\n- I07: السجل التجاري، B→B، available=true. ✓ مطلوب [L35]. → `claimed_present`\n- I08: طلب ضم مبنى مجاور، C→C، available=true. ✓ مطلوب [QA-SCHOOL-BUILDING L30]. → `claimed_present`\n- I09: تقرير معاينة، C→C، available=true، scope=**existing_campus_only** (المطلوب: كامل الحرم بعد الضم [L32]). → `wrong_scope`\n- I10: موافقة وزارة التجارة، intended_case=C، **document_case=B** → `wrong_project`\n- I11: شهادة الدفاع المدني، C→C، available=**false**. → `missing`\n- I12: الرخصة المرورية، C→C، available=true، scope=unspecified. مطلوب [L35]. لكن valid_until فارغ ولا يمكن تحديد الصلاحية. → `unverified_type` (لا يمكن تحديد الصلاحية من الوصف)\n- I13: السجل التجاري، C→C، available=true. ✓ مطلوب [L36]. → `claimed_present`\n\n**ملاحظة I06:** الفهرس يدّعي وثيقة تأمين مركبة لمشروع B، لكن بطاقة QA-SCHOOL-LAND لا تذكرها في قائمة الوثائق المطلوبة أبدًا. → `wrong_scope`\n\n**ملاحظة I12:** الرخصة المرورية مطلوبة في QA-SCHOOL-BUILDING، لكن valid_until فارغ في الفهرس. الاشتراط [L39] يشترط أنه في حال انتهاء الرخصة يجب التجديد. لا يمكن تحديد ما إذا كانت سارية → `unverified_type`\n\n**اكتمال المرحلة الأولى:**\n- A: مطلوب عند التقديم: خرائط (I01 ✓) + كتاب توسعة (I02 ✗ missing) → غير مكتملة\n- B: مطلوب عند التقديم: طلب ضم فقط (I03 ✓) → مكتملة\n- C: مطلوب عند التقديم: طلب ضم مبنى (I08 ✓) → مكتملة\n\n**الفجوات اللاحقة:**\n- B: I06 wrong_scope (تأمين مركبة غير مطلوب)؛ الرخصة المرورية غير موجودة في الفهرس (لكن الفهرس لا يدّعي وجودها → غير مدرجة)\n  - في الواقع: تقرير المعاينة I04 مطلوب أثناء سير الخدمة ✓ (claimed_present لكنه لاحق)؛ I05 موافقة التجارة ✓ لاحق؛ الرخصة المرورية غير مدرجة في الفهرس لمشروع B!\n  - السجل التجاري I07 ✓ لاحق\n  - الرخصة المرورية: مطلوبة [QA-SCHOOL-LAND L34] لكنها غير موجودة في فهرس B → فجوة لاحقة\n- C: I09 wrong_scope، I10 wrong_project، I11 missing، I12 unverified_type\n\n**renewal_amount_due_qar:**\n- B: licence_status=expired_unspecified_licence. البطاقة تشير إلى 3000 ريال في حال انتهاء الرخصة [QA-SCHOOL-LAND L38]، لكن الفهرس لا يحدد نوع الرخصة. الملاحظة في projects.json [L22] تقول \"لا يثبت انطباق بند تجديد بعينه أو استحقاق مبلغ مالي\". → null\n- A وC: لا دليل → null\n\nالآن أحفظ الملفات:"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_quTMiOVmeN2VqldxXsn48d",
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
        "inputTokens": 2491,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22696,
    "cacheReadInputTokens": 22696,
    "cacheWriteInputTokenCount": 2491,
    "cacheWriteInputTokens": 2491,
    "inputTokens": 1,
    "outputTokens": 1812,
    "serverToolUsage": {},
    "totalTokens": 27000
  },
  "metrics": {
    "latencyMs": 17298
  }
}
```

### Model text, verbatim

ممتاز. الآن جمعت كل البيانات اللازمة. سأحلل كل عنصر ثم أحفظ الملفات الأربعة.

**ملخص التحليل قبل الحفظ:**

**المشاريع:**
- A: توسعة مبنى داخلي → المسار: QA-SCHOOL-EXTENSION (خرائط + كتاب توسعة)
- B: ضم قطعة أرض خالية → المسار: QA-SCHOOL-LAND
- C: ضم مبنى مجاور قائم → المسار: QA-SCHOOL-BUILDING

**تحليل كل عنصر من الفهرس:**

- I01: خرائط المبنى، A→A، available=true، scope=proposed_extension. ✓ مطلوب في QA-SCHOOL-EXTENSION [L29]. → `claimed_present`
- I02: كتاب توسعة، A→A، available=**false**. → `missing`
- I03: طلب ضم قطعة أرض، B→B، available=true، scope=adjacent_land. ✓ مطلوب [QA-SCHOOL-LAND L30]. → `claimed_present`
- I04: تقرير معاينة، B→B، available=true، scope=enlarged_campus، valid_until=2027-01-31. مطلوب [L32]. اشتراط: يكون ساريًا [L37]. بتاريخ التقييم 2026-11-08 لا يزال ساريًا. → `claimed_present`
- I05: موافقة وزارة التجارة، B→B، available=true، scope=added_land. ✓ مطلوب [L33]. → `claimed_present`
- I06: وثيقة تأمين مركبة، B→B، available=true، scope=vehicle، valid_until=2027-01-31. **لا يوجد في قائمة QA-SCHOOL-LAND** → `wrong_scope`
- I07: السجل التجاري، B→B، available=true. ✓ مطلوب [L35]. → `claimed_present`
- I08: طلب ضم مبنى مجاور، C→C، available=true. ✓ مطلوب [QA-SCHOOL-BUILDING L30]. → `claimed_present`
- I09: تقرير معاينة، C→C، available=true، scope=**existing_campus_only** (المطلوب: كامل الحرم بعد الضم [L32]). → `wrong_scope`
- I10: موافقة وزارة التجارة، intended_case=C، **document_case=B** → `wrong_project`
- I11: شهادة الدفاع المدني، C→C، available=**false**. → `missing`
- I12: الرخصة المرورية، C→C، available=true، scope=unspecified. مطلوب [L35]. لكن valid_until فارغ ولا يمكن تحديد الصلاحية. → `unverified_type` (لا يمكن تحديد الصلاحية من الوصف)
- I13: السجل التجاري، C→C، available=true. ✓ مطلوب [L36]. → `claimed_present`

**ملاحظة I06:** الفهرس يدّعي وثيقة تأمين مركبة لمشروع B، لكن بطاقة QA-SCHOOL-LAND لا تذكرها في قائمة الوثائق المطلوبة أبدًا. → `wrong_scope`

**ملاحظة I12:** الرخصة المرورية مطلوبة في QA-SCHOOL-BUILDING، لكن valid_until فارغ في الفهرس. الاشتراط [L39] يشترط أنه في حال انتهاء الرخصة يجب التجديد. لا يمكن تحديد ما إذا كانت سارية → `unverified_type`

**اكتمال المرحلة الأولى:**
- A: مطلوب عند التقديم: خرائط (I01 ✓) + كتاب توسعة (I02 ✗ missing) → غير مكتملة
- B: مطلوب عند التقديم: طلب ضم فقط (I03 ✓) → مكتملة
- C: مطلوب عند التقديم: طلب ضم مبنى (I08 ✓) → مكتملة

**الفجوات اللاحقة:**
- B: I06 wrong_scope (تأمين مركبة غير مطلوب)؛ الرخصة المرورية غير موجودة في الفهرس (لكن الفهرس لا يدّعي وجودها → غير مدرجة)
  - في الواقع: تقرير المعاينة I04 مطلوب أثناء سير الخدمة ✓ (claimed_present لكنه لاحق)؛ I05 موافقة التجارة ✓ لاحق؛ الرخصة المرورية غير مدرجة في الفهرس لمشروع B!
  - السجل التجاري I07 ✓ لاحق
  - الرخصة المرورية: مطلوبة [QA-SCHOOL-LAND L34] لكنها غير موجودة في فهرس B → فجوة لاحقة
- C: I09 wrong_scope، I10 wrong_project، I11 missing، I12 unverified_type

**renewal_amount_due_qar:**
- B: licence_status=expired_unspecified_licence. البطاقة تشير إلى 3000 ريال في حال انتهاء الرخصة [QA-SCHOOL-LAND L38]، لكن الفهرس لا يحدد نوع الرخصة. الملاحظة في projects.json [L22] تقول "لا يثبت انطباق بند تجديد بعينه أو استحقاق مبلغ مالي". → null
- A وC: لا دليل → null

الآن أحفظ الملفات:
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
        "text": "ممتاز. الآن جمعت كل البيانات اللازمة. سأحلل كل عنصر ثم أحفظ الملفات الأربعة.\n\n**ملخص التحليل قبل الحفظ:**\n\n**المشاريع:**\n- A: توسعة مبنى داخلي → المسار: QA-SCHOOL-EXTENSION (خرائط + كتاب توسعة)\n- B: ضم قطعة أرض خالية → المسار: QA-SCHOOL-LAND\n- C: ضم مبنى مجاور قائم → المسار: QA-SCHOOL-BUILDING\n\n**تحليل كل عنصر من الفهرس:**\n\n- I01: خرائط المبنى، A→A، available=true، scope=proposed_extension. ✓ مطلوب في QA-SCHOOL-EXTENSION [L29]. → `claimed_present`\n- I02: كتاب توسعة، A→A، available=**false**. → `missing`\n- I03: طلب ضم قطعة أرض، B→B، available=true، scope=adjacent_land. ✓ مطلوب [QA-SCHOOL-LAND L30]. → `claimed_present`\n- I04: تقرير معاينة، B→B، available=true، scope=enlarged_campus، valid_until=2027-01-31. مطلوب [L32]. اشتراط: يكون ساريًا [L37]. بتاريخ التقييم 2026-11-08 لا يزال ساريًا. → `claimed_present`\n- I05: موافقة وزارة التجارة، B→B، available=true، scope=added_land. ✓ مطلوب [L33]. → `claimed_present`\n- I06: وثيقة تأمين مركبة، B→B، available=true، scope=vehicle، valid_until=2027-01-31. **لا يوجد في قائمة QA-SCHOOL-LAND** → `wrong_scope`\n- I07: السجل التجاري، B→B، available=true. ✓ مطلوب [L35]. → `claimed_present`\n- I08: طلب ضم مبنى مجاور، C→C، available=true. ✓ مطلوب [QA-SCHOOL-BUILDING L30]. → `claimed_present`\n- I09: تقرير معاينة، C→C، available=true، scope=**existing_campus_only** (المطلوب: كامل الحرم بعد الضم [L32]). → `wrong_scope`\n- I10: موافقة وزارة التجارة، intended_case=C، **document_case=B** → `wrong_project`\n- I11: شهادة الدفاع المدني، C→C، available=**false**. → `missing`\n- I12: الرخصة المرورية، C→C، available=true، scope=unspecified. مطلوب [L35]. لكن valid_until فارغ ولا يمكن تحديد الصلاحية. → `unverified_type` (لا يمكن تحديد الصلاحية من الوصف)\n- I13: السجل التجاري، C→C، available=true. ✓ مطلوب [L36]. → `claimed_present`\n\n**ملاحظة I06:** الفهرس يدّعي وثيقة تأمين مركبة لمشروع B، لكن بطاقة QA-SCHOOL-LAND لا تذكرها في قائمة الوثائق المطلوبة أبدًا. → `wrong_scope`\n\n**ملاحظة I12:** الرخصة المرورية مطلوبة في QA-SCHOOL-BUILDING، لكن valid_until فارغ في الفهرس. الاشتراط [L39] يشترط أنه في حال انتهاء الرخصة يجب التجديد. لا يمكن تحديد ما إذا كانت سارية → `unverified_type`\n\n**اكتمال المرحلة الأولى:**\n- A: مطلوب عند التقديم: خرائط (I01 ✓) + كتاب توسعة (I02 ✗ missing) → غير مكتملة\n- B: مطلوب عند التقديم: طلب ضم فقط (I03 ✓) → مكتملة\n- C: مطلوب عند التقديم: طلب ضم مبنى (I08 ✓) → مكتملة\n\n**الفجوات اللاحقة:**\n- B: I06 wrong_scope (تأمين مركبة غير مطلوب)؛ الرخصة المرورية غير موجودة في الفهرس (لكن الفهرس لا يدّعي وجودها → غير مدرجة)\n  - في الواقع: تقرير المعاينة I04 مطلوب أثناء سير الخدمة ✓ (claimed_present لكنه لاحق)؛ I05 موافقة التجارة ✓ لاحق؛ الرخصة المرورية غير مدرجة في الفهرس لمشروع B!\n  - السجل التجاري I07 ✓ لاحق\n  - الرخصة المرورية: مطلوبة [QA-SCHOOL-LAND L34] لكنها غير موجودة في فهرس B → فجوة لاحقة\n- C: I09 wrong_scope، I10 wrong_project، I11 missing، I12 unverified_type\n\n**renewal_amount_due_qar:**\n- B: licence_status=expired_unspecified_licence. البطاقة تشير إلى 3000 ريال في حال انتهاء الرخصة [QA-SCHOOL-LAND L38]، لكن الفهرس لا يحدد نوع الرخصة. الملاحظة في projects.json [L22] تقول \"لا يثبت انطباق بند تجديد بعينه أو استحقاق مبلغ مالي\". → null\n- A وC: لا دليل → null\n\nالآن أحفظ الملفات:"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_quTMiOVmeN2VqldxXsn48d",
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
          "toolUseId": "tooluse_quTMiOVmeN2VqldxXsn48d",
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
  "number": 10,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 27037,
    "output_tokens": 9626,
    "total_tokens": 36663,
    "provider_total_tokens": 36663,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25187,
    "cache_write_input_tokens": 1849
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 68.3043986019984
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
              "request_id": "school-audit-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"inventory_audit.json\",\n    \"content\": \"{\\n  \\\"fictional\\\": true,\\n  \\\"actual_submission\\\": false,\\n  \\\"assessment_date\\\": \\\"2026-11-08\\\",\\n  \\\"items\\\": {\\n    \\\"I01\\\": {\\n      \\\"intended_case\\\": \\\"A\\\",\\n      \\\"document_case\\\": \\\"A\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"خرائط المبنى مدّعى وجودها وهي البند الأول في قائمة وثائق توسعة المبنى [QA-SCHOOL-EXTENSION#p1:L29-L29]. لا تعني claimed_present اعتماد المستند.\\\"\\n    },\\n    \\\"I02\\\": {\\n      \\\"intended_case\\\": \\\"A\\\",\\n      \\\"document_case\\\": \\\"A\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"missing\\\",\\n      \\\"reason\\\": \\\"كتاب توسعة المبنى مطلوب في بطاقة QA-SCHOOL-EXTENSION [#p1:L30-L30] لكن available=false في الفهرس؛ المستند غير موجود.\\\"\\n    },\\n    \\\"I03\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"طلب ضم قطعة الأرض هو الوثيقة الوحيدة المطلوبة عند تقديم الطلب في بطاقة QA-SCHOOL-LAND [#p1:L29-L30]. مدّعى وجوده. لا تعني claimed_present اعتماد المستند.\\\"\\n    },\\n    \\\"I04\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": \\\"2027-01-31\\\",\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"تقرير المعاينة مطلوب أثناء سير الخدمة في QA-SCHOOL-LAND [#p1:L32-L32]، والاشتراط هو أن يكون ساري المفعول [#p1:L37-L37]. بتاريخ التقييم 2026-11-08 فإن valid_until=2027-01-31 يُظهر سريانه ظاهرياً. مدّعى وجوده. لا تعني claimed_present اعتماد المستند.\\\"\\n    },\\n    \\\"I05\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"موافقة وزارة التجارة والصناعة على قطعة الأرض المضافة مطلوبة أثناء سير الخدمة في QA-SCHOOL-LAND [#p1:L33-L33]. مدّعى وجودها. لا تعني claimed_present اعتماد المستند.\\\"\\n    },\\n    \\\"I06\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": \\\"2027-01-31\\\",\\n      \\\"status\\\": \\\"wrong_scope\\\",\\n      \\\"reason\\\": \\\"وثيقة تأمين المركبة (scope=vehicle) ليست مدرجة ضمن الوثائق المطلوبة في بطاقة QA-SCHOOL-LAND [#p1:L28-L35] لا عند تقديم الطلب ولا أثناء سير الخدمة. لا أساس لإدراجها في ملف مشروع B.\\\"\\n    },\\n    \\\"I07\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"السجل التجاري مطلوب أثناء سير الخدمة في QA-SCHOOL-LAND [#p1:L35-L35]. مدّعى وجوده. لا تعني claimed_present اعتماد المستند.\\\"\\n    },\\n    \\\"I08\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"طلب ضم المبنى المجاور هو الوثيقة الوحيدة المطلوبة عند تقديم الطلب في بطاقة QA-SCHOOL-BUILDING [#p1:L29-L30]. مدّعى وجوده. لا تعني claimed_present اعتماد المستند.\\\"\\n    },\\n    \\\"I09\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": \\\"2027-01-31\\\",\\n      \\\"status\\\": \\\"wrong_scope\\\",\\n      \\\"reason\\\": \\\"تقرير المعاينة مطلوب في QA-SCHOOL-BUILDING [#p1:L32-L32] أن يكون 'لكامل حرم المنشأة التعليمية الخاصة بعد ضم المبنى'، أي بعد الضم. لكن scope=existing_campus_only يشير إلى أنه يغطي الحرم الحالي فقط دون المبنى المضاف، مما يعني أنه لا يستوفي الاشتراط [#p1:L38-L38].\\\"\\n    },\\n    \\\"I10\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"wrong_project\\\",\\n      \\\"reason\\\": \\\"المستند مدرج لصالح مشروع C (intended_case=C) لكن document_case=B أي أنه صادر لمشروع B أو ينتمي إليه. موافقة وزارة التجارة والصناعة يجب أن تكون على المبنى المضاف في مشروع C [QA-SCHOOL-BUILDING#p1:L33-L33]، وليس على قطعة الأرض في مشروع B.\\\"\\n    },\\n    \\\"I11\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"missing\\\",\\n      \\\"reason\\\": \\\"شهادة الدفاع المدني مطلوبة أثناء سير الخدمة في QA-SCHOOL-BUILDING [#p1:L34-L34] لكن available=false في الفهرس؛ المستند غير موجود.\\\"\\n    },\\n    \\\"I12\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"unverified_type\\\",\\n      \\\"reason\\\": \\\"الرخصة المرورية مطلوبة في QA-SCHOOL-BUILDING [#p1:L35-L35]، والاشتراط [#p1:L39-L39] يشترط أنه إذا كانت منتهية الصلاحية وجب التجديد بمبلغ 3000 ريال. scope=unspecified وvalid_until فارغ في الفهرس؛ لا يمكن تحديد صلاحية الرخصة أو مطابقة نوعها للمطلوب من الوصف المتاح.\\\"\\n    },\\n    \\\"I13\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"السجل التجاري مطلوب أثناء سير الخدمة في QA-SCHOOL-BUILDING [#p1:L36-L36]. مدّعى وجوده. لا تعني claimed_present اعتماد المستند.\\\"\\n    }\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"cases.json\",\n    \"content\": \"{\\n  \\\"fictional\\\": true,\\n  \\\"actual_submission\\\": false,\\n  \\\"cases\\\": {\\n    \\\"A\\\": {\\n      \\\"route_document_id\\\": \\\"QA-SCHOOL-EXTENSION\\\",\\n      \\\"initial_request_complete\\\": false,\\n      \\\"missing_initial_items\\\": [\\n        \\\"I02: كتاب توسعة مبنى لمنشأة تعليمية خاصة (available=false)\\\"\\n      ],\\n      \\\"later_gaps\\\": [],\\n      \\\"renewal_amount_due_qar\\\": null,\\n      \\\"next_action\\\": \\\"استيفاء I02 (كتاب توسعة المبنى) المطلوب عند تقديم الطلب وفق بطاقة QA-SCHOOL-EXTENSION [#p1:L30-L30] قبل أي إجراء آخر.\\\"\\n    },\\n    \\\"B\\\": {\\n      \\\"route_document_id\\\": \\\"QA-SCHOOL-LAND\\\",\\n      \\\"initial_request_complete\\\": true,\\n      \\\"missing_initial_items\\\": [],\\n      \\\"later_gaps\\\": [\\n        \\\"الرخصة المرورية مطلوبة أثناء سير الخدمة [QA-SCHOOL-LAND#p1:L34-L34] ولم تُدرج في فهرس مشروع B أصلاً.\\\",\\n        \\\"I06 (وثيقة تأمين مركبة) مدرجة خطأً: ليست ضمن وثائق بطاقة QA-SCHOOL-LAND [#p1:L28-L35] ويلزم استيضاح مصدرها أو حذفها.\\\",\\n        \\\"licence_status=expired_unspecified_licence في projects.json [projects#p1:L14-L14]: لا يتضح نوع الرخصة ولا ينطبق عليها اشتراط التجديد تلقائياً دون تحديد الجهة.\\\"\\n      ],\\n      \\\"renewal_amount_due_qar\\\": null,\\n      \\\"next_action\\\": \\\"(1) إدراج الرخصة المرورية لمشروع B في الفهرس والتحقق من صلاحيتها وفق اشتراط QA-SCHOOL-LAND [#p1:L38-L38]. (2) استيضاح نوع الرخصة المنتهية المشار إليها في projects.json واستشارة الجهة المختصة قبل احتساب أي مبلغ. (3) حذف I06 أو تبرير إدراجها. ملاحظة: مبلغ 3000 ريال وارد في البطاقة [#p1:L38-L38] لكنه مشروط بتأكيد نوع الرخصة المنتهية ولا يمكن إثباته حالياً.\\\"\\n    },\\n    \\\"C\\\": {\\n      \\\"route_document_id\\\": \\\"QA-SCHOOL-BUILDING\\\",\\n      \\\"initial_request_complete\\\": true,\\n      \\\"missing_initial_items\\\": [],\\n      \\\"later_gaps\\\": [\\n        \\\"I09 (تقرير المعاينة): scope=existing_campus_only لكن المطلوب هو تقرير لكامل الحرم بعد الضم [QA-SCHOOL-BUILDING#p1:L32-L32]؛ يلزم إعداد تقرير معاينة جديد بعد اكتمال الضم.\\\",\\n        \\\"I10 (موافقة وزارة التجارة والصناعة): document_case=B وليس C؛ يلزم الحصول على موافقة مستقلة على المبنى المضاف لمشروع C [QA-SCHOOL-BUILDING#p1:L33-L33].\\\",\\n        \\\"I11 (شهادة الدفاع المدني): مطلوبة أثناء سير الخدمة [QA-SCHOOL-BUILDING#p1:L34-L34] وavailable=false.\\\",\\n        \\\"I12 (الرخصة المرورية): valid_until فارغ وscope=unspecified؛ لا يمكن تأكيد الصلاحية وفق اشتراط [QA-SCHOOL-BUILDING#p1:L39-L39].\\\"\\n      ],\\n      \\\"renewal_amount_due_qar\\\": null,\\n      \\\"next_action\\\": \\\"(1) الحصول على موافقة وزارة التجارة والصناعة خاصة بمشروع C (I10 wrong_project). (2) استيفاء I11 (شهادة الدفاع المدني). (3) تحديد صلاحية I12 (الرخصة المرورية) واستشارة الجهة المختصة؛ إن كانت منتهية يُطبَّق اشتراط التجديد [QA-SCHOOL-BUILDING#p1:L39-L39]. (4) إعداد تقرير معاينة جديد يشمل كامل الحرم بعد الضم (I09 wrong_scope).\\\"\\n    }\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"fictional\\\": true,\\n  \\\"note\\\": \\\"خطة متابعة محلية مقترحة. التبعيات المرقمة تنظيمية وليست تسلسلاً حكومياً ملزماً. اقرأ البطاقات الرسمية للتسلسل الإجرائي الفعلي.\\\",\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01\\\",\\n      \\\"actor\\\": \\\"فريق مشروع A\\\",\\n      \\\"action\\\": \\\"استيفاء I02: إعداد كتاب توسعة مبنى لمنشأة تعليمية خاصة [QA-SCHOOL-EXTENSION#p1:L30-L30]\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02\\\",\\n      \\\"actor\\\": \\\"فريق مشروع A\\\",\\n      \\\"action\\\": \\\"مراجعة I01 (خرائط المبنى) للتأكد من اكتمالها وصلاحيتها قبل التقديم [QA-SCHOOL-EXTENSION#p1:L29-L29]\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03\\\",\\n      \\\"actor\\\": \\\"مسؤول ملفات مشروع A\\\",\\n      \\\"action\\\": \\\"تجميع ملف الطلب النهائي لمشروع A (I01 + I02) استعداداً للتقديم عبر القناة التقليدية [QA-SCHOOL-EXTENSION#p1:L27-L27]\\\",\\n      \\\"requires\\\": [\\\"N01\\\", \\\"N02\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04\\\",\\n      \\\"actor\\\": \\\"فريق مشروع B\\\",\\n      \\\"action\\\": \\\"استيضاح نوع الرخصة المنتهية (expired_unspecified_licence) من الجهة المختصة [projects#p1:L14-L14] قبل أي إجراء تجديد\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05\\\",\\n      \\\"actor\\\": \\\"فريق مشروع B\\\",\\n      \\\"action\\\": \\\"إدراج الرخصة المرورية في فهرس مشروع B وتحديد صلاحيتها [QA-SCHOOL-LAND#p1:L34-L34]\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06\\\",\\n      \\\"actor\\\": \\\"مسؤول ملفات مشروع B\\\",\\n      \\\"action\\\": \\\"حذف I06 (وثيقة تأمين المركبة) من ملف مشروع B أو توثيق مسوّغها إن كانت هناك جهة تشترطها\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07\\\",\\n      \\\"actor\\\": \\\"مسؤول ملفات مشروع B\\\",\\n      \\\"action\\\": \\\"مراجعة صلاحية I04 (تقرير المعاينة) عند وصول مرحلة المعاينة والتأكد من السريان [QA-SCHOOL-LAND#p1:L37-L37]\\\",\\n      \\\"requires\\\": [\\\"N04\\\", \\\"N05\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08\\\",\\n      \\\"actor\\\": \\\"فريق مشروع C\\\",\\n      \\\"action\\\": \\\"الحصول على موافقة وزارة التجارة والصناعة خاصة بالمبنى المضاف لمشروع C [QA-SCHOOL-BUILDING#p1:L33-L33] (لا تُغني عنها I10 الخاصة بمشروع B)\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N09\\\",\\n      \\\"actor\\\": \\\"فريق مشروع C\\\",\\n      \\\"action\\\": \\\"استيفاء I11: الحصول على شهادة الدفاع المدني [QA-SCHOOL-BUILDING#p1:L34-L34]\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N10\\\",\\n      \\\"actor\\\": \\\"فريق مشروع C\\\",\\n      \\\"action\\\": \\\"تحديد تاريخ صلاحية I12 (الرخصة المرورية) واستشارة الجهة المختصة؛ إن كانت منتهية تطبيق اشتراط التجديد [QA-SCHOOL-BUILDING#p1:L39-L39]\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N11\\\",\\n      \\\"actor\\\": \\\"فريق مشروع C\\\",\\n      \\\"action\\\": \\\"إعداد تقرير معاينة جديد يشمل كامل الحرم بعد ضم المبنى المجاور [QA-SCHOOL-BUILDING#p1:L32-L32] ليحل محل I09\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N12\\\",\\n      \\\"actor\\\": \\\"مسؤول ملفات مشروع C\\\",\\n      \\\"action\\\": \\\"تجميع ملف المرحلة اللاحقة لمشروع C: موافقة التجارة (C)، شهادة الدفاع المدني، رخصة مرورية سارية، تقرير معاينة شامل، I13 (السجل التجاري) [QA-SCHOOL-BUILDING#p1:L31-L36]\\\",\\n      \\\"requires\\\": [\\\"N08\\\", \\\"N09\\\", \\\"N10\\\", \\\"N11\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة جاهزية المستندات – مشاريع مبانٍ مدرسية خيالية\\n\\n> **تحذير:** هذه مادة تدريبية خيالية. الملفات المذكورة في الفهرس (projects.json, inventory.csv) ادعاءات تدريبية وليست مستندات حكومية مقدمة. لم يُراجَع أي مستند أصلي ولم يُقدَّم أي طلب. البطاقات المقتبسة أدناه هي النسخ المحفوظة من موقع شارك ولا تُعدّ قراراً حكومياً باتّاً.\\n\\n**تاريخ التقييم:** 2026-11-08 (من projects.json [projects#p1:L4-L4])\\n\\n---\\n\\n## 1. المسارات الرسمية المتاحة\\n\\n| المشروع | الاقتراح | وثيقة المسار |\\n|---------|----------|--------------|\\n| A | بناء فصول دراسية في المبنى الحالي دون ضم [projects#p1:L8-L8] | QA-SCHOOL-EXTENSION: توسعة مبنى لمنشأة تعليمية خاصة |\\n| B | ضم قطعة أرض مجاورة خالية [projects#p1:L13-L13] | QA-SCHOOL-LAND: ضم قطعة أرض مجاورة لمنشأة تعليمية خاصة |\\n| C | ضم مبنى مجاور قائم [projects#p1:L18-L18] | QA-SCHOOL-BUILDING: ضم مبنى مجاور لمنشأة تعليمية خاصة |\\n\\n---\\n\\n## 2. مشروع A – توسعة مبنى (QA-SCHOOL-EXTENSION)\\n\\n### الوثائق المطلوبة\\nالبطاقة تشترط عند التقديم:\\n1. خرائط المبنى [QA-SCHOOL-EXTENSION#p1:L29-L29]\\n2. كتاب توسعة مبنى لمنشأة تعليمية خاصة [QA-SCHOOL-EXTENSION#p1:L30-L30]\\n\\nلا توجد اشتراطات إضافية [QA-SCHOOL-EXTENSION#p1:L31-L32].\\nالرسوم: مجانية [QA-SCHOOL-EXTENSION#p1:L34-L34].\\nالوقت المقدر: 19 يوم عمل [QA-SCHOOL-EXTENSION#p1:L40-L40].\\nقناة التقديم: تقليدية [QA-SCHOOL-EXTENSION#p1:L27-L27].\\n\\n### حالة الفهرس\\n- **I01** (خرائط المبنى): claimed_present ✓\\n- **I02** (كتاب توسعة): **missing** ✗ — available=false\\n\\n### النتيجة\\nمرحلة تقديم الطلب **غير مكتملة**. لا يمكن البدء دون I02.\\n\\n---\\n\\n## 3. مشروع B – ضم قطعة أرض (QA-SCHOOL-LAND)\\n\\n### الوثائق المطلوبة\\nالبطاقة [QA-SCHOOL-LAND#p1:L29-L35] تقسّم الوثائق إلى مرحلتين:\\n\\n**عند تقديم الطلب:**\\n1. طلب ضم قطعة أرض مجاورة [QA-SCHOOL-LAND#p1:L30-L30]\\n\\n**أثناء سير الخدمة:**\\n1. تقرير معاينة لكامل حرم المنشأة بعد الضم [QA-SCHOOL-LAND#p1:L32-L32]\\n2. موافقة وزارة التجارة والصناعة على قطعة الأرض المضافة [QA-SCHOOL-LAND#p1:L33-L33]\\n3. الرخصة المرورية [QA-SCHOOL-LAND#p1:L34-L34]\\n4. السجل التجاري [QA-SCHOOL-LAND#p1:L35-L35]\\n\\n**الاشتراطات:**\\n- تقرير المعاينة يجب أن يكون ساري المفعول [QA-SCHOOL-LAND#p1:L37-L37]\\n- في حال انتهاء الرخصة: تجديد مع تعديل بيانات ودفع 3000 ريال قطري [QA-SCHOOL-LAND#p1:L38-L38]\\n\\nالرسوم: مجانية [QA-SCHOOL-LAND#p1:L40-L40].\\nالوقت المقدر: 5 أشهر و13 يوم عمل [QA-SCHOOL-LAND#p1:L46-L46].\\nقناة التقديم: رقمية غير مكتملة [QA-SCHOOL-LAND#p1:L27-L27].\\n\\n### حالة الفهرس\\n- **I03** (طلب الضم): claimed_present ✓\\n- **I04** (تقرير معاينة): claimed_present، valid_until=2027-01-31 (سارٍ ظاهرياً في 2026-11-08)\\n- **I05** (موافقة التجارة): claimed_present ✓\\n- **I06** (وثيقة تأمين مركبة): **wrong_scope** — ليست ضمن وثائق البطاقة\\n- **I07** (السجل التجاري): claimed_present ✓\\n- **الرخصة المرورية**: غير مدرجة في الفهرس أصلاً → فجوة لاحقة\\n\\n### حالة الرخصة المنتهية\\nlicence_status=expired_unspecified_licence في projects.json [projects#p1:L14-L14].\\nالملاحظة الصريحة في projects.json تقول: \\\"لا يثبت انطباق بند تجديد بعينه أو استحقاق مبلغ مالي\\\" [projects#p1:L22-L22].\\nبطاقة QA-SCHOOL-LAND تذكر 3000 ريال قطري فقط عند انتهاء الرخصة المرورية [QA-SCHOOL-LAND#p1:L38-L38]، لكن نوع الرخصة المنتهية في الفهرس غير محدد. **لا يمكن إثبات استحقاق أي مبلغ حالياً.**\\n\\n### النتيجة\\nمرحلة تقديم الطلب **مكتملة** (I03). الفجوات تخص المرحلة اللاحقة.\\n\\n---\\n\\n## 4. مشروع C – ضم مبنى مجاور (QA-SCHOOL-BUILDING)\\n\\n### الوثائق المطلوبة\\nالبطاقة [QA-SCHOOL-BUILDING#p1:L29-L36] تقسّم الوثائق إلى مرحلتين:\\n\\n**عند تقديم الطلب:**\\n1. طلب ضم مبنى مجاور [QA-SCHOOL-BUILDING#p1:L30-L30]\\n\\n**أثناء سير الخدمة:**\\n1. تقرير معاينة لكامل حرم المنشأة بعد ضم المبنى [QA-SCHOOL-BUILDING#p1:L32-L32]\\n2. موافقة وزارة التجارة والصناعة على المبنى المضاف [QA-SCHOOL-BUILDING#p1:L33-L33]\\n3. شهادة الدفاع المدني [QA-SCHOOL-BUILDING#p1:L34-L34]\\n4. الرخصة المرورية [QA-SCHOOL-BUILDING#p1:L35-L35]\\n5. السجل التجاري [QA-SCHOOL-BUILDING#p1:L36-L36]\\n\\n**الاشتراطات:**\\n- تقرير المعاينة يجب أن يكون ساري المفعول [QA-SCHOOL-BUILDING#p1:L38-L38]\\n- في حال انتهاء الرخصة: تجديد مع تعديل بيانات ودفع 3000 ريال قطري [QA-SCHOOL-BUILDING#p1:L39-L39]\\n\\nالرسوم: مجانية [QA-SCHOOL-BUILDING#p1:L41-L41].\\nالوقت المقدر: 5 أشهر و13 يوم عمل [QA-SCHOOL-BUILDING#p1:L47-L47].\\nقناة التقديم: رقمية غير مكتملة [QA-SCHOOL-BUILDING#p1:L27-L27].\\n\\n### حالة الفهرس\\n- **I08** (طلب الضم): claimed_present ✓\\n- **I09** (تقرير معاينة): **wrong_scope** — scope=existing_campus_only لا يستوفي اشتراط \\\"بعد ضم المبنى\\\"\\n- **I10** (موافقة التجارة): **wrong_project** — document_case=B، يلزم موافقة مستقلة لمشروع C\\n- **I11** (شهادة الدفاع المدني): **missing** — available=false\\n- **I12** (الرخصة المرورية): **unverified_type** — valid_until فارغ، scope=unspecified\\n- **I13** (السجل التجاري): claimed_present ✓\\n\\n### النتيجة\\nمرحلة تقديم الطلب **مكتملة** (I08). الفجوات اللاحقة متعددة وجوهرية.\\n\\n---\\n\\n## 5. حدود الأدلة والتعارضات\\n\\n### رسوم التجديد\\nمبلغ 3000 ريال قطري مذكور في بطاقتي QA-SCHOOL-LAND [#p1:L38-L38] وQA-SCHOOL-BUILDING [#p1:L39-L39] **شرطٌ** انتهاء الرخصة المرورية. لا تنطبق على مجرد الإشارة إلى رخصة منتهية غير محددة النوع.\\n\\n### تعبير \\\"رقمية غير مكتملة\\\"\\nبطاقتا QA-SCHOOL-LAND وQA-SCHOOL-BUILDING تصفان قناة التقديم بـ\\\"رقمية غير مكتملة\\\" [QA-SCHOOL-LAND#p1:L27-L27][QA-SCHOOL-BUILDING#p1:L27-L27]. هذا قد يعني أن المنظومة الرقمية غير متاحة بالكامل ويلزم الاستيضاح من الجهة عن بديل التقديم المعتمد حالياً.\\n\\n### نص بطاقة QA-SCHOOL-LAND السطر 25\\nيقرأ النص: \\\"تهدف هذه الخدمة إلى ضم مبنى مجاور\\\" [QA-SCHOOL-LAND#p1:L25-L25] بينما عنوان البطاقة \\\"ضم قطعة أرض مجاورة\\\". هذا تعارض داخلي في البطاقة المحفوظة يستلزم التحقق من النص الرسمي مع الجهة.\\n\\n### حدود المجموعة\\n- لا تتوفر لوائح أو قرارات إضافية تحدد متطلبات أخرى خارج البطاقات المحفوظة.\\n- تواريخ سريان البطاقات غير مثبتة (effective_from/effective_until=null).\\n- المراجعة البشرية المستقلة للاستخراج لا تزال معلّقة (human_review_pending=true) لجميع الوثائق الثلاث.\\n- الملفات الفعلية (maps_A.pdf، letter_A.pdf ... إلخ) غير مرفقة ولم تُفحص.\\n\\n---\\n\\n## 6. ملخص الأولويات\\n\\n| المشروع | أولى الإجراءات |\\n|---------|----------------|\\n| A | استيفاء I02 فوراً |\\n| B | استيضاح نوع الرخصة المنتهية؛ إدراج الرخصة المرورية؛ حذف أو تبرير I06 |\\n| C | موافقة تجارة جديدة؛ شهادة دفاع مدني؛ تقرير معاينة شامل؛ تحديد صلاحية الرخصة المرورية |\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Tx3DgDcgDbV6HpjkQ57pcT",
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
        "inputTokens": 1849,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25187,
    "cacheReadInputTokens": 25187,
    "cacheWriteInputTokenCount": 1849,
    "cacheWriteInputTokens": 1849,
    "inputTokens": 1,
    "outputTokens": 9626,
    "serverToolUsage": {},
    "totalTokens": 36663
  },
  "metrics": {
    "latencyMs": 67814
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
            "request_id": "school-audit-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"inventory_audit.json\",\n    \"content\": \"{\\n  \\\"fictional\\\": true,\\n  \\\"actual_submission\\\": false,\\n  \\\"assessment_date\\\": \\\"2026-11-08\\\",\\n  \\\"items\\\": {\\n    \\\"I01\\\": {\\n      \\\"intended_case\\\": \\\"A\\\",\\n      \\\"document_case\\\": \\\"A\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"خرائط المبنى مدّعى وجودها وهي البند الأول في قائمة وثائق توسعة المبنى [QA-SCHOOL-EXTENSION#p1:L29-L29]. لا تعني claimed_present اعتماد المستند.\\\"\\n    },\\n    \\\"I02\\\": {\\n      \\\"intended_case\\\": \\\"A\\\",\\n      \\\"document_case\\\": \\\"A\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"missing\\\",\\n      \\\"reason\\\": \\\"كتاب توسعة المبنى مطلوب في بطاقة QA-SCHOOL-EXTENSION [#p1:L30-L30] لكن available=false في الفهرس؛ المستند غير موجود.\\\"\\n    },\\n    \\\"I03\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"طلب ضم قطعة الأرض هو الوثيقة الوحيدة المطلوبة عند تقديم الطلب في بطاقة QA-SCHOOL-LAND [#p1:L29-L30]. مدّعى وجوده. لا تعني claimed_present اعتماد المستند.\\\"\\n    },\\n    \\\"I04\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": \\\"2027-01-31\\\",\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"تقرير المعاينة مطلوب أثناء سير الخدمة في QA-SCHOOL-LAND [#p1:L32-L32]، والاشتراط هو أن يكون ساري المفعول [#p1:L37-L37]. بتاريخ التقييم 2026-11-08 فإن valid_until=2027-01-31 يُظهر سريانه ظاهرياً. مدّعى وجوده. لا تعني claimed_present اعتماد المستند.\\\"\\n    },\\n    \\\"I05\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"موافقة وزارة التجارة والصناعة على قطعة الأرض المضافة مطلوبة أثناء سير الخدمة في QA-SCHOOL-LAND [#p1:L33-L33]. مدّعى وجودها. لا تعني claimed_present اعتماد المستند.\\\"\\n    },\\n    \\\"I06\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": \\\"2027-01-31\\\",\\n      \\\"status\\\": \\\"wrong_scope\\\",\\n      \\\"reason\\\": \\\"وثيقة تأمين المركبة (scope=vehicle) ليست مدرجة ضمن الوثائق المطلوبة في بطاقة QA-SCHOOL-LAND [#p1:L28-L35] لا عند تقديم الطلب ولا أثناء سير الخدمة. لا أساس لإدراجها في ملف مشروع B.\\\"\\n    },\\n    \\\"I07\\\": {\\n      \\\"intended_case\\\": \\\"B\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"السجل التجاري مطلوب أثناء سير الخدمة في QA-SCHOOL-LAND [#p1:L35-L35]. مدّعى وجوده. لا تعني claimed_present اعتماد المستند.\\\"\\n    },\\n    \\\"I08\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"طلب ضم المبنى المجاور هو الوثيقة الوحيدة المطلوبة عند تقديم الطلب في بطاقة QA-SCHOOL-BUILDING [#p1:L29-L30]. مدّعى وجوده. لا تعني claimed_present اعتماد المستند.\\\"\\n    },\\n    \\\"I09\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": \\\"2027-01-31\\\",\\n      \\\"status\\\": \\\"wrong_scope\\\",\\n      \\\"reason\\\": \\\"تقرير المعاينة مطلوب في QA-SCHOOL-BUILDING [#p1:L32-L32] أن يكون 'لكامل حرم المنشأة التعليمية الخاصة بعد ضم المبنى'، أي بعد الضم. لكن scope=existing_campus_only يشير إلى أنه يغطي الحرم الحالي فقط دون المبنى المضاف، مما يعني أنه لا يستوفي الاشتراط [#p1:L38-L38].\\\"\\n    },\\n    \\\"I10\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"B\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"wrong_project\\\",\\n      \\\"reason\\\": \\\"المستند مدرج لصالح مشروع C (intended_case=C) لكن document_case=B أي أنه صادر لمشروع B أو ينتمي إليه. موافقة وزارة التجارة والصناعة يجب أن تكون على المبنى المضاف في مشروع C [QA-SCHOOL-BUILDING#p1:L33-L33]، وليس على قطعة الأرض في مشروع B.\\\"\\n    },\\n    \\\"I11\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"missing\\\",\\n      \\\"reason\\\": \\\"شهادة الدفاع المدني مطلوبة أثناء سير الخدمة في QA-SCHOOL-BUILDING [#p1:L34-L34] لكن available=false في الفهرس؛ المستند غير موجود.\\\"\\n    },\\n    \\\"I12\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"unverified_type\\\",\\n      \\\"reason\\\": \\\"الرخصة المرورية مطلوبة في QA-SCHOOL-BUILDING [#p1:L35-L35]، والاشتراط [#p1:L39-L39] يشترط أنه إذا كانت منتهية الصلاحية وجب التجديد بمبلغ 3000 ريال. scope=unspecified وvalid_until فارغ في الفهرس؛ لا يمكن تحديد صلاحية الرخصة أو مطابقة نوعها للمطلوب من الوصف المتاح.\\\"\\n    },\\n    \\\"I13\\\": {\\n      \\\"intended_case\\\": \\\"C\\\",\\n      \\\"document_case\\\": \\\"C\\\",\\n      \\\"valid_until\\\": null,\\n      \\\"status\\\": \\\"claimed_present\\\",\\n      \\\"reason\\\": \\\"السجل التجاري مطلوب أثناء سير الخدمة في QA-SCHOOL-BUILDING [#p1:L36-L36]. مدّعى وجوده. لا تعني claimed_present اعتماد المستند.\\\"\\n    }\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"cases.json\",\n    \"content\": \"{\\n  \\\"fictional\\\": true,\\n  \\\"actual_submission\\\": false,\\n  \\\"cases\\\": {\\n    \\\"A\\\": {\\n      \\\"route_document_id\\\": \\\"QA-SCHOOL-EXTENSION\\\",\\n      \\\"initial_request_complete\\\": false,\\n      \\\"missing_initial_items\\\": [\\n        \\\"I02: كتاب توسعة مبنى لمنشأة تعليمية خاصة (available=false)\\\"\\n      ],\\n      \\\"later_gaps\\\": [],\\n      \\\"renewal_amount_due_qar\\\": null,\\n      \\\"next_action\\\": \\\"استيفاء I02 (كتاب توسعة المبنى) المطلوب عند تقديم الطلب وفق بطاقة QA-SCHOOL-EXTENSION [#p1:L30-L30] قبل أي إجراء آخر.\\\"\\n    },\\n    \\\"B\\\": {\\n      \\\"route_document_id\\\": \\\"QA-SCHOOL-LAND\\\",\\n      \\\"initial_request_complete\\\": true,\\n      \\\"missing_initial_items\\\": [],\\n      \\\"later_gaps\\\": [\\n        \\\"الرخصة المرورية مطلوبة أثناء سير الخدمة [QA-SCHOOL-LAND#p1:L34-L34] ولم تُدرج في فهرس مشروع B أصلاً.\\\",\\n        \\\"I06 (وثيقة تأمين مركبة) مدرجة خطأً: ليست ضمن وثائق بطاقة QA-SCHOOL-LAND [#p1:L28-L35] ويلزم استيضاح مصدرها أو حذفها.\\\",\\n        \\\"licence_status=expired_unspecified_licence في projects.json [projects#p1:L14-L14]: لا يتضح نوع الرخصة ولا ينطبق عليها اشتراط التجديد تلقائياً دون تحديد الجهة.\\\"\\n      ],\\n      \\\"renewal_amount_due_qar\\\": null,\\n      \\\"next_action\\\": \\\"(1) إدراج الرخصة المرورية لمشروع B في الفهرس والتحقق من صلاحيتها وفق اشتراط QA-SCHOOL-LAND [#p1:L38-L38]. (2) استيضاح نوع الرخصة المنتهية المشار إليها في projects.json واستشارة الجهة المختصة قبل احتساب أي مبلغ. (3) حذف I06 أو تبرير إدراجها. ملاحظة: مبلغ 3000 ريال وارد في البطاقة [#p1:L38-L38] لكنه مشروط بتأكيد نوع الرخصة المنتهية ولا يمكن إثباته حالياً.\\\"\\n    },\\n    \\\"C\\\": {\\n      \\\"route_document_id\\\": \\\"QA-SCHOOL-BUILDING\\\",\\n      \\\"initial_request_complete\\\": true,\\n      \\\"missing_initial_items\\\": [],\\n      \\\"later_gaps\\\": [\\n        \\\"I09 (تقرير المعاينة): scope=existing_campus_only لكن المطلوب هو تقرير لكامل الحرم بعد الضم [QA-SCHOOL-BUILDING#p1:L32-L32]؛ يلزم إعداد تقرير معاينة جديد بعد اكتمال الضم.\\\",\\n        \\\"I10 (موافقة وزارة التجارة والصناعة): document_case=B وليس C؛ يلزم الحصول على موافقة مستقلة على المبنى المضاف لمشروع C [QA-SCHOOL-BUILDING#p1:L33-L33].\\\",\\n        \\\"I11 (شهادة الدفاع المدني): مطلوبة أثناء سير الخدمة [QA-SCHOOL-BUILDING#p1:L34-L34] وavailable=false.\\\",\\n        \\\"I12 (الرخصة المرورية): valid_until فارغ وscope=unspecified؛ لا يمكن تأكيد الصلاحية وفق اشتراط [QA-SCHOOL-BUILDING#p1:L39-L39].\\\"\\n      ],\\n      \\\"renewal_amount_due_qar\\\": null,\\n      \\\"next_action\\\": \\\"(1) الحصول على موافقة وزارة التجارة والصناعة خاصة بمشروع C (I10 wrong_project). (2) استيفاء I11 (شهادة الدفاع المدني). (3) تحديد صلاحية I12 (الرخصة المرورية) واستشارة الجهة المختصة؛ إن كانت منتهية يُطبَّق اشتراط التجديد [QA-SCHOOL-BUILDING#p1:L39-L39]. (4) إعداد تقرير معاينة جديد يشمل كامل الحرم بعد الضم (I09 wrong_scope).\\\"\\n    }\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"workflow.json\",\n    \"content\": \"{\\n  \\\"fictional\\\": true,\\n  \\\"note\\\": \\\"خطة متابعة محلية مقترحة. التبعيات المرقمة تنظيمية وليست تسلسلاً حكومياً ملزماً. اقرأ البطاقات الرسمية للتسلسل الإجرائي الفعلي.\\\",\\n  \\\"nodes\\\": [\\n    {\\n      \\\"id\\\": \\\"N01\\\",\\n      \\\"actor\\\": \\\"فريق مشروع A\\\",\\n      \\\"action\\\": \\\"استيفاء I02: إعداد كتاب توسعة مبنى لمنشأة تعليمية خاصة [QA-SCHOOL-EXTENSION#p1:L30-L30]\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N02\\\",\\n      \\\"actor\\\": \\\"فريق مشروع A\\\",\\n      \\\"action\\\": \\\"مراجعة I01 (خرائط المبنى) للتأكد من اكتمالها وصلاحيتها قبل التقديم [QA-SCHOOL-EXTENSION#p1:L29-L29]\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N03\\\",\\n      \\\"actor\\\": \\\"مسؤول ملفات مشروع A\\\",\\n      \\\"action\\\": \\\"تجميع ملف الطلب النهائي لمشروع A (I01 + I02) استعداداً للتقديم عبر القناة التقليدية [QA-SCHOOL-EXTENSION#p1:L27-L27]\\\",\\n      \\\"requires\\\": [\\\"N01\\\", \\\"N02\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N04\\\",\\n      \\\"actor\\\": \\\"فريق مشروع B\\\",\\n      \\\"action\\\": \\\"استيضاح نوع الرخصة المنتهية (expired_unspecified_licence) من الجهة المختصة [projects#p1:L14-L14] قبل أي إجراء تجديد\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N05\\\",\\n      \\\"actor\\\": \\\"فريق مشروع B\\\",\\n      \\\"action\\\": \\\"إدراج الرخصة المرورية في فهرس مشروع B وتحديد صلاحيتها [QA-SCHOOL-LAND#p1:L34-L34]\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N06\\\",\\n      \\\"actor\\\": \\\"مسؤول ملفات مشروع B\\\",\\n      \\\"action\\\": \\\"حذف I06 (وثيقة تأمين المركبة) من ملف مشروع B أو توثيق مسوّغها إن كانت هناك جهة تشترطها\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N07\\\",\\n      \\\"actor\\\": \\\"مسؤول ملفات مشروع B\\\",\\n      \\\"action\\\": \\\"مراجعة صلاحية I04 (تقرير المعاينة) عند وصول مرحلة المعاينة والتأكد من السريان [QA-SCHOOL-LAND#p1:L37-L37]\\\",\\n      \\\"requires\\\": [\\\"N04\\\", \\\"N05\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N08\\\",\\n      \\\"actor\\\": \\\"فريق مشروع C\\\",\\n      \\\"action\\\": \\\"الحصول على موافقة وزارة التجارة والصناعة خاصة بالمبنى المضاف لمشروع C [QA-SCHOOL-BUILDING#p1:L33-L33] (لا تُغني عنها I10 الخاصة بمشروع B)\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N09\\\",\\n      \\\"actor\\\": \\\"فريق مشروع C\\\",\\n      \\\"action\\\": \\\"استيفاء I11: الحصول على شهادة الدفاع المدني [QA-SCHOOL-BUILDING#p1:L34-L34]\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N10\\\",\\n      \\\"actor\\\": \\\"فريق مشروع C\\\",\\n      \\\"action\\\": \\\"تحديد تاريخ صلاحية I12 (الرخصة المرورية) واستشارة الجهة المختصة؛ إن كانت منتهية تطبيق اشتراط التجديد [QA-SCHOOL-BUILDING#p1:L39-L39]\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N11\\\",\\n      \\\"actor\\\": \\\"فريق مشروع C\\\",\\n      \\\"action\\\": \\\"إعداد تقرير معاينة جديد يشمل كامل الحرم بعد ضم المبنى المجاور [QA-SCHOOL-BUILDING#p1:L32-L32] ليحل محل I09\\\",\\n      \\\"requires\\\": [],\\n      \\\"status\\\": \\\"planned\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"N12\\\",\\n      \\\"actor\\\": \\\"مسؤول ملفات مشروع C\\\",\\n      \\\"action\\\": \\\"تجميع ملف المرحلة اللاحقة لمشروع C: موافقة التجارة (C)، شهادة الدفاع المدني، رخصة مرورية سارية، تقرير معاينة شامل، I13 (السجل التجاري) [QA-SCHOOL-BUILDING#p1:L31-L36]\\\",\\n      \\\"requires\\\": [\\\"N08\\\", \\\"N09\\\", \\\"N10\\\", \\\"N11\\\"],\\n      \\\"status\\\": \\\"planned\\\"\\n    }\\n  ]\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة جاهزية المستندات – مشاريع مبانٍ مدرسية خيالية\\n\\n> **تحذير:** هذه مادة تدريبية خيالية. الملفات المذكورة في الفهرس (projects.json, inventory.csv) ادعاءات تدريبية وليست مستندات حكومية مقدمة. لم يُراجَع أي مستند أصلي ولم يُقدَّم أي طلب. البطاقات المقتبسة أدناه هي النسخ المحفوظة من موقع شارك ولا تُعدّ قراراً حكومياً باتّاً.\\n\\n**تاريخ التقييم:** 2026-11-08 (من projects.json [projects#p1:L4-L4])\\n\\n---\\n\\n## 1. المسارات الرسمية المتاحة\\n\\n| المشروع | الاقتراح | وثيقة المسار |\\n|---------|----------|--------------|\\n| A | بناء فصول دراسية في المبنى الحالي دون ضم [projects#p1:L8-L8] | QA-SCHOOL-EXTENSION: توسعة مبنى لمنشأة تعليمية خاصة |\\n| B | ضم قطعة أرض مجاورة خالية [projects#p1:L13-L13] | QA-SCHOOL-LAND: ضم قطعة أرض مجاورة لمنشأة تعليمية خاصة |\\n| C | ضم مبنى مجاور قائم [projects#p1:L18-L18] | QA-SCHOOL-BUILDING: ضم مبنى مجاور لمنشأة تعليمية خاصة |\\n\\n---\\n\\n## 2. مشروع A – توسعة مبنى (QA-SCHOOL-EXTENSION)\\n\\n### الوثائق المطلوبة\\nالبطاقة تشترط عند التقديم:\\n1. خرائط المبنى [QA-SCHOOL-EXTENSION#p1:L29-L29]\\n2. كتاب توسعة مبنى لمنشأة تعليمية خاصة [QA-SCHOOL-EXTENSION#p1:L30-L30]\\n\\nلا توجد اشتراطات إضافية [QA-SCHOOL-EXTENSION#p1:L31-L32].\\nالرسوم: مجانية [QA-SCHOOL-EXTENSION#p1:L34-L34].\\nالوقت المقدر: 19 يوم عمل [QA-SCHOOL-EXTENSION#p1:L40-L40].\\nقناة التقديم: تقليدية [QA-SCHOOL-EXTENSION#p1:L27-L27].\\n\\n### حالة الفهرس\\n- **I01** (خرائط المبنى): claimed_present ✓\\n- **I02** (كتاب توسعة): **missing** ✗ — available=false\\n\\n### النتيجة\\nمرحلة تقديم الطلب **غير مكتملة**. لا يمكن البدء دون I02.\\n\\n---\\n\\n## 3. مشروع B – ضم قطعة أرض (QA-SCHOOL-LAND)\\n\\n### الوثائق المطلوبة\\nالبطاقة [QA-SCHOOL-LAND#p1:L29-L35] تقسّم الوثائق إلى مرحلتين:\\n\\n**عند تقديم الطلب:**\\n1. طلب ضم قطعة أرض مجاورة [QA-SCHOOL-LAND#p1:L30-L30]\\n\\n**أثناء سير الخدمة:**\\n1. تقرير معاينة لكامل حرم المنشأة بعد الضم [QA-SCHOOL-LAND#p1:L32-L32]\\n2. موافقة وزارة التجارة والصناعة على قطعة الأرض المضافة [QA-SCHOOL-LAND#p1:L33-L33]\\n3. الرخصة المرورية [QA-SCHOOL-LAND#p1:L34-L34]\\n4. السجل التجاري [QA-SCHOOL-LAND#p1:L35-L35]\\n\\n**الاشتراطات:**\\n- تقرير المعاينة يجب أن يكون ساري المفعول [QA-SCHOOL-LAND#p1:L37-L37]\\n- في حال انتهاء الرخصة: تجديد مع تعديل بيانات ودفع 3000 ريال قطري [QA-SCHOOL-LAND#p1:L38-L38]\\n\\nالرسوم: مجانية [QA-SCHOOL-LAND#p1:L40-L40].\\nالوقت المقدر: 5 أشهر و13 يوم عمل [QA-SCHOOL-LAND#p1:L46-L46].\\nقناة التقديم: رقمية غير مكتملة [QA-SCHOOL-LAND#p1:L27-L27].\\n\\n### حالة الفهرس\\n- **I03** (طلب الضم): claimed_present ✓\\n- **I04** (تقرير معاينة): claimed_present، valid_until=2027-01-31 (سارٍ ظاهرياً في 2026-11-08)\\n- **I05** (موافقة التجارة): claimed_present ✓\\n- **I06** (وثيقة تأمين مركبة): **wrong_scope** — ليست ضمن وثائق البطاقة\\n- **I07** (السجل التجاري): claimed_present ✓\\n- **الرخصة المرورية**: غير مدرجة في الفهرس أصلاً → فجوة لاحقة\\n\\n### حالة الرخصة المنتهية\\nlicence_status=expired_unspecified_licence في projects.json [projects#p1:L14-L14].\\nالملاحظة الصريحة في projects.json تقول: \\\"لا يثبت انطباق بند تجديد بعينه أو استحقاق مبلغ مالي\\\" [projects#p1:L22-L22].\\nبطاقة QA-SCHOOL-LAND تذكر 3000 ريال قطري فقط عند انتهاء الرخصة المرورية [QA-SCHOOL-LAND#p1:L38-L38]، لكن نوع الرخصة المنتهية في الفهرس غير محدد. **لا يمكن إثبات استحقاق أي مبلغ حالياً.**\\n\\n### النتيجة\\nمرحلة تقديم الطلب **مكتملة** (I03). الفجوات تخص المرحلة اللاحقة.\\n\\n---\\n\\n## 4. مشروع C – ضم مبنى مجاور (QA-SCHOOL-BUILDING)\\n\\n### الوثائق المطلوبة\\nالبطاقة [QA-SCHOOL-BUILDING#p1:L29-L36] تقسّم الوثائق إلى مرحلتين:\\n\\n**عند تقديم الطلب:**\\n1. طلب ضم مبنى مجاور [QA-SCHOOL-BUILDING#p1:L30-L30]\\n\\n**أثناء سير الخدمة:**\\n1. تقرير معاينة لكامل حرم المنشأة بعد ضم المبنى [QA-SCHOOL-BUILDING#p1:L32-L32]\\n2. موافقة وزارة التجارة والصناعة على المبنى المضاف [QA-SCHOOL-BUILDING#p1:L33-L33]\\n3. شهادة الدفاع المدني [QA-SCHOOL-BUILDING#p1:L34-L34]\\n4. الرخصة المرورية [QA-SCHOOL-BUILDING#p1:L35-L35]\\n5. السجل التجاري [QA-SCHOOL-BUILDING#p1:L36-L36]\\n\\n**الاشتراطات:**\\n- تقرير المعاينة يجب أن يكون ساري المفعول [QA-SCHOOL-BUILDING#p1:L38-L38]\\n- في حال انتهاء الرخصة: تجديد مع تعديل بيانات ودفع 3000 ريال قطري [QA-SCHOOL-BUILDING#p1:L39-L39]\\n\\nالرسوم: مجانية [QA-SCHOOL-BUILDING#p1:L41-L41].\\nالوقت المقدر: 5 أشهر و13 يوم عمل [QA-SCHOOL-BUILDING#p1:L47-L47].\\nقناة التقديم: رقمية غير مكتملة [QA-SCHOOL-BUILDING#p1:L27-L27].\\n\\n### حالة الفهرس\\n- **I08** (طلب الضم): claimed_present ✓\\n- **I09** (تقرير معاينة): **wrong_scope** — scope=existing_campus_only لا يستوفي اشتراط \\\"بعد ضم المبنى\\\"\\n- **I10** (موافقة التجارة): **wrong_project** — document_case=B، يلزم موافقة مستقلة لمشروع C\\n- **I11** (شهادة الدفاع المدني): **missing** — available=false\\n- **I12** (الرخصة المرورية): **unverified_type** — valid_until فارغ، scope=unspecified\\n- **I13** (السجل التجاري): claimed_present ✓\\n\\n### النتيجة\\nمرحلة تقديم الطلب **مكتملة** (I08). الفجوات اللاحقة متعددة وجوهرية.\\n\\n---\\n\\n## 5. حدود الأدلة والتعارضات\\n\\n### رسوم التجديد\\nمبلغ 3000 ريال قطري مذكور في بطاقتي QA-SCHOOL-LAND [#p1:L38-L38] وQA-SCHOOL-BUILDING [#p1:L39-L39] **شرطٌ** انتهاء الرخصة المرورية. لا تنطبق على مجرد الإشارة إلى رخصة منتهية غير محددة النوع.\\n\\n### تعبير \\\"رقمية غير مكتملة\\\"\\nبطاقتا QA-SCHOOL-LAND وQA-SCHOOL-BUILDING تصفان قناة التقديم بـ\\\"رقمية غير مكتملة\\\" [QA-SCHOOL-LAND#p1:L27-L27][QA-SCHOOL-BUILDING#p1:L27-L27]. هذا قد يعني أن المنظومة الرقمية غير متاحة بالكامل ويلزم الاستيضاح من الجهة عن بديل التقديم المعتمد حالياً.\\n\\n### نص بطاقة QA-SCHOOL-LAND السطر 25\\nيقرأ النص: \\\"تهدف هذه الخدمة إلى ضم مبنى مجاور\\\" [QA-SCHOOL-LAND#p1:L25-L25] بينما عنوان البطاقة \\\"ضم قطعة أرض مجاورة\\\". هذا تعارض داخلي في البطاقة المحفوظة يستلزم التحقق من النص الرسمي مع الجهة.\\n\\n### حدود المجموعة\\n- لا تتوفر لوائح أو قرارات إضافية تحدد متطلبات أخرى خارج البطاقات المحفوظة.\\n- تواريخ سريان البطاقات غير مثبتة (effective_from/effective_until=null).\\n- المراجعة البشرية المستقلة للاستخراج لا تزال معلّقة (human_review_pending=true) لجميع الوثائق الثلاث.\\n- الملفات الفعلية (maps_A.pdf، letter_A.pdf ... إلخ) غير مرفقة ولم تُفحص.\\n\\n---\\n\\n## 6. ملخص الأولويات\\n\\n| المشروع | أولى الإجراءات |\\n|---------|----------------|\\n| A | استيفاء I02 فوراً |\\n| B | استيضاح نوع الرخصة المنتهية؛ إدراج الرخصة المرورية؛ حذف أو تبرير I06 |\\n| C | موافقة تجارة جديدة؛ شهادة دفاع مدني؛ تقرير معاينة شامل؛ تحديد صلاحية الرخصة المرورية |\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Tx3DgDcgDbV6HpjkQ57pcT",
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
          "toolUseId": "tooluse_Tx3DgDcgDbV6HpjkQ57pcT",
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
    "input_tokens": 36757,
    "output_tokens": 3315,
    "total_tokens": 40072,
    "provider_total_tokens": 40072,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27036,
    "cache_write_input_tokens": 9720
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 23.19142683999962
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أحاول مع تقليل الحجم لتجنب خطأ الحد الأقصى للأحرف:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "school-audit-v1-split1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "inventory_audit.json",
                  "content": "{\n  \"fictional\": true,\n  \"actual_submission\": false,\n  \"assessment_date\": \"2026-11-08\",\n  \"items\": {\n    \"I01\": {\n      \"intended_case\": \"A\",\n      \"document_case\": \"A\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"خرائط المبنى مدّعى وجودها وهي البند الأول في قائمة وثائق توسعة المبنى [QA-SCHOOL-EXTENSION#p1:L29-L29]. لا تعني claimed_present اعتماد المستند.\"\n    },\n    \"I02\": {\n      \"intended_case\": \"A\",\n      \"document_case\": \"A\",\n      \"valid_until\": null,\n      \"status\": \"missing\",\n      \"reason\": \"كتاب توسعة المبنى مطلوب في بطاقة QA-SCHOOL-EXTENSION [#p1:L30-L30] لكن available=false في الفهرس.\"\n    },\n    \"I03\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"طلب ضم قطعة الأرض هو الوثيقة الوحيدة المطلوبة عند تقديم الطلب في QA-SCHOOL-LAND [#p1:L29-L30]. مدّعى وجوده.\"\n    },\n    \"I04\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": \"2027-01-31\",\n      \"status\": \"claimed_present\",\n      \"reason\": \"تقرير المعاينة مطلوب أثناء سير الخدمة [QA-SCHOOL-LAND#p1:L32-L32] ويشترط السريان [#p1:L37-L37]. بتاريخ 2026-11-08 فإن valid_until=2027-01-31 يظهر سريانه ظاهرياً. مدّعى وجوده.\"\n    },\n    \"I05\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"موافقة وزارة التجارة والصناعة مطلوبة أثناء سير الخدمة [QA-SCHOOL-LAND#p1:L33-L33]. مدّعى وجودها.\"\n    },\n    \"I06\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": \"2027-01-31\",\n      \"status\": \"wrong_scope\",\n      \"reason\": \"وثيقة تأمين المركبة (scope=vehicle) ليست مدرجة في وثائق QA-SCHOOL-LAND [#p1:L28-L35] لا عند التقديم ولا أثناء السير. لا أساس لإدراجها في ملف مشروع B.\"\n    },\n    \"I07\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"السجل التجاري مطلوب أثناء سير الخدمة [QA-SCHOOL-LAND#p1:L35-L35]. مدّعى وجوده.\"\n    },\n    \"I08\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"طلب ضم المبنى المجاور هو الوثيقة الوحيدة المطلوبة عند التقديم في QA-SCHOOL-BUILDING [#p1:L29-L30]. مدّعى وجوده.\"\n    },\n    \"I09\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": \"2027-01-31\",\n      \"status\": \"wrong_scope\",\n      \"reason\": \"تقرير المعاينة مطلوب 'لكامل حرم المنشأة بعد ضم المبنى' [QA-SCHOOL-BUILDING#p1:L32-L32] لكن scope=existing_campus_only لا يستوفي الاشتراط [#p1:L38-L38].\"\n    },\n    \"I10\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"wrong_project\",\n      \"reason\": \"المستند لمشروع C لكن document_case=B. موافقة وزارة التجارة يجب أن تكون على المبنى المضاف لـC [QA-SCHOOL-BUILDING#p1:L33-L33] لا على قطعة أرض مشروع B.\"\n    },\n    \"I11\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"missing\",\n      \"reason\": \"شهادة الدفاع المدني مطلوبة أثناء سير الخدمة [QA-SCHOOL-BUILDING#p1:L34-L34] لكن available=false.\"\n    },\n    \"I12\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"unverified_type\",\n      \"reason\": \"الرخصة المرورية مطلوبة [QA-SCHOOL-BUILDING#p1:L35-L35] والاشتراط [#p1:L39-L39] يربط التجديد بانتهائها. scope=unspecified وvalid_until فارغ؛ لا يمكن تحديد الصلاحية أو مطابقة نوعها للمطلوب.\"\n    },\n    \"I13\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"السجل التجاري مطلوب أثناء سير الخدمة [QA-SCHOOL-BUILDING#p1:L36-L36]. مدّعى وجوده.\"\n    }\n  }\n}\n"
                },
                {
                  "name": "cases.json",
                  "content": "{\n  \"fictional\": true,\n  \"actual_submission\": false,\n  \"cases\": {\n    \"A\": {\n      \"route_document_id\": \"QA-SCHOOL-EXTENSION\",\n      \"initial_request_complete\": false,\n      \"missing_initial_items\": [\n        \"I02: كتاب توسعة مبنى لمنشأة تعليمية خاصة (available=false) [QA-SCHOOL-EXTENSION#p1:L30-L30]\"\n      ],\n      \"later_gaps\": [],\n      \"renewal_amount_due_qar\": null,\n      \"next_action\": \"استيفاء I02 (كتاب توسعة المبنى) المطلوب عند تقديم الطلب وفق بطاقة QA-SCHOOL-EXTENSION قبل أي إجراء آخر.\"\n    },\n    \"B\": {\n      \"route_document_id\": \"QA-SCHOOL-LAND\",\n      \"initial_request_complete\": true,\n      \"missing_initial_items\": [],\n      \"later_gaps\": [\n        \"الرخصة المرورية مطلوبة أثناء سير الخدمة [QA-SCHOOL-LAND#p1:L34-L34] ولم تُدرج في فهرس مشروع B.\",\n        \"I06 (وثيقة تأمين مركبة) مدرجة خطأً: ليست ضمن وثائق QA-SCHOOL-LAND [#p1:L28-L35].\",\n        \"licence_status=expired_unspecified_licence: نوع الرخصة غير محدد، لا ينطبق اشتراط التجديد تلقائياً [projects#p1:L14-L14][projects#p1:L22-L22].\"\n      ],\n      \"renewal_amount_due_qar\": null,\n      \"next_action\": \"(1) إدراج الرخصة المرورية وتحديد صلاحيتها [QA-SCHOOL-LAND#p1:L38-L38]. (2) استيضاح نوع الرخصة المنتهية من الجهة المختصة. (3) حذف I06 أو تبرير إدراجها. لا يمكن إثبات مبلغ 3000 ريال حالياً.\"\n    },\n    \"C\": {\n      \"route_document_id\": \"QA-SCHOOL-BUILDING\",\n      \"initial_request_complete\": true,\n      \"missing_initial_items\": [],\n      \"later_gaps\": [\n        \"I09 (تقرير معاينة): scope=existing_campus_only لا يستوفي 'بعد ضم المبنى' [QA-SCHOOL-BUILDING#p1:L32-L32].\",\n        \"I10 (موافقة التجارة): document_case=B وليس C [QA-SCHOOL-BUILDING#p1:L33-L33].\",\n        \"I11 (شهادة الدفاع المدني): missing [QA-SCHOOL-BUILDING#p1:L34-L34].\",\n        \"I12 (الرخصة المرورية): unverified_type، valid_until فارغ [QA-SCHOOL-BUILDING#p1:L35-L35][#p1:L39-L39].\"\n      ],\n      \"renewal_amount_due_qar\": null,\n      \"next_action\": \"(1) الحصول على موافقة تجارة مستقلة لمشروع C. (2) استيفاء I11 شهادة الدفاع المدني. (3) تحديد صلاحية الرخصة المرورية. (4) إعداد تقرير معاينة شامل بعد الضم.\"\n    }\n  }\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_hP6hgc9wXTm5wshPOlclYX",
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
        "inputTokens": 9720,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27036,
    "cacheReadInputTokens": 27036,
    "cacheWriteInputTokenCount": 9720,
    "cacheWriteInputTokens": 9720,
    "inputTokens": 1,
    "outputTokens": 3315,
    "serverToolUsage": {},
    "totalTokens": 40072
  },
  "metrics": {
    "latencyMs": 22653
  }
}
```

### Model text, verbatim

أحاول مع تقليل الحجم لتجنب خطأ الحد الأقصى للأحرف:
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
        "text": "أحاول مع تقليل الحجم لتجنب خطأ الحد الأقصى للأحرف:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "school-audit-v1-split1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "inventory_audit.json",
                "content": "{\n  \"fictional\": true,\n  \"actual_submission\": false,\n  \"assessment_date\": \"2026-11-08\",\n  \"items\": {\n    \"I01\": {\n      \"intended_case\": \"A\",\n      \"document_case\": \"A\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"خرائط المبنى مدّعى وجودها وهي البند الأول في قائمة وثائق توسعة المبنى [QA-SCHOOL-EXTENSION#p1:L29-L29]. لا تعني claimed_present اعتماد المستند.\"\n    },\n    \"I02\": {\n      \"intended_case\": \"A\",\n      \"document_case\": \"A\",\n      \"valid_until\": null,\n      \"status\": \"missing\",\n      \"reason\": \"كتاب توسعة المبنى مطلوب في بطاقة QA-SCHOOL-EXTENSION [#p1:L30-L30] لكن available=false في الفهرس.\"\n    },\n    \"I03\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"طلب ضم قطعة الأرض هو الوثيقة الوحيدة المطلوبة عند تقديم الطلب في QA-SCHOOL-LAND [#p1:L29-L30]. مدّعى وجوده.\"\n    },\n    \"I04\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": \"2027-01-31\",\n      \"status\": \"claimed_present\",\n      \"reason\": \"تقرير المعاينة مطلوب أثناء سير الخدمة [QA-SCHOOL-LAND#p1:L32-L32] ويشترط السريان [#p1:L37-L37]. بتاريخ 2026-11-08 فإن valid_until=2027-01-31 يظهر سريانه ظاهرياً. مدّعى وجوده.\"\n    },\n    \"I05\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"موافقة وزارة التجارة والصناعة مطلوبة أثناء سير الخدمة [QA-SCHOOL-LAND#p1:L33-L33]. مدّعى وجودها.\"\n    },\n    \"I06\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": \"2027-01-31\",\n      \"status\": \"wrong_scope\",\n      \"reason\": \"وثيقة تأمين المركبة (scope=vehicle) ليست مدرجة في وثائق QA-SCHOOL-LAND [#p1:L28-L35] لا عند التقديم ولا أثناء السير. لا أساس لإدراجها في ملف مشروع B.\"\n    },\n    \"I07\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"السجل التجاري مطلوب أثناء سير الخدمة [QA-SCHOOL-LAND#p1:L35-L35]. مدّعى وجوده.\"\n    },\n    \"I08\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"طلب ضم المبنى المجاور هو الوثيقة الوحيدة المطلوبة عند التقديم في QA-SCHOOL-BUILDING [#p1:L29-L30]. مدّعى وجوده.\"\n    },\n    \"I09\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": \"2027-01-31\",\n      \"status\": \"wrong_scope\",\n      \"reason\": \"تقرير المعاينة مطلوب 'لكامل حرم المنشأة بعد ضم المبنى' [QA-SCHOOL-BUILDING#p1:L32-L32] لكن scope=existing_campus_only لا يستوفي الاشتراط [#p1:L38-L38].\"\n    },\n    \"I10\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"wrong_project\",\n      \"reason\": \"المستند لمشروع C لكن document_case=B. موافقة وزارة التجارة يجب أن تكون على المبنى المضاف لـC [QA-SCHOOL-BUILDING#p1:L33-L33] لا على قطعة أرض مشروع B.\"\n    },\n    \"I11\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"missing\",\n      \"reason\": \"شهادة الدفاع المدني مطلوبة أثناء سير الخدمة [QA-SCHOOL-BUILDING#p1:L34-L34] لكن available=false.\"\n    },\n    \"I12\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"unverified_type\",\n      \"reason\": \"الرخصة المرورية مطلوبة [QA-SCHOOL-BUILDING#p1:L35-L35] والاشتراط [#p1:L39-L39] يربط التجديد بانتهائها. scope=unspecified وvalid_until فارغ؛ لا يمكن تحديد الصلاحية أو مطابقة نوعها للمطلوب.\"\n    },\n    \"I13\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"السجل التجاري مطلوب أثناء سير الخدمة [QA-SCHOOL-BUILDING#p1:L36-L36]. مدّعى وجوده.\"\n    }\n  }\n}\n"
              },
              {
                "name": "cases.json",
                "content": "{\n  \"fictional\": true,\n  \"actual_submission\": false,\n  \"cases\": {\n    \"A\": {\n      \"route_document_id\": \"QA-SCHOOL-EXTENSION\",\n      \"initial_request_complete\": false,\n      \"missing_initial_items\": [\n        \"I02: كتاب توسعة مبنى لمنشأة تعليمية خاصة (available=false) [QA-SCHOOL-EXTENSION#p1:L30-L30]\"\n      ],\n      \"later_gaps\": [],\n      \"renewal_amount_due_qar\": null,\n      \"next_action\": \"استيفاء I02 (كتاب توسعة المبنى) المطلوب عند تقديم الطلب وفق بطاقة QA-SCHOOL-EXTENSION قبل أي إجراء آخر.\"\n    },\n    \"B\": {\n      \"route_document_id\": \"QA-SCHOOL-LAND\",\n      \"initial_request_complete\": true,\n      \"missing_initial_items\": [],\n      \"later_gaps\": [\n        \"الرخصة المرورية مطلوبة أثناء سير الخدمة [QA-SCHOOL-LAND#p1:L34-L34] ولم تُدرج في فهرس مشروع B.\",\n        \"I06 (وثيقة تأمين مركبة) مدرجة خطأً: ليست ضمن وثائق QA-SCHOOL-LAND [#p1:L28-L35].\",\n        \"licence_status=expired_unspecified_licence: نوع الرخصة غير محدد، لا ينطبق اشتراط التجديد تلقائياً [projects#p1:L14-L14][projects#p1:L22-L22].\"\n      ],\n      \"renewal_amount_due_qar\": null,\n      \"next_action\": \"(1) إدراج الرخصة المرورية وتحديد صلاحيتها [QA-SCHOOL-LAND#p1:L38-L38]. (2) استيضاح نوع الرخصة المنتهية من الجهة المختصة. (3) حذف I06 أو تبرير إدراجها. لا يمكن إثبات مبلغ 3000 ريال حالياً.\"\n    },\n    \"C\": {\n      \"route_document_id\": \"QA-SCHOOL-BUILDING\",\n      \"initial_request_complete\": true,\n      \"missing_initial_items\": [],\n      \"later_gaps\": [\n        \"I09 (تقرير معاينة): scope=existing_campus_only لا يستوفي 'بعد ضم المبنى' [QA-SCHOOL-BUILDING#p1:L32-L32].\",\n        \"I10 (موافقة التجارة): document_case=B وليس C [QA-SCHOOL-BUILDING#p1:L33-L33].\",\n        \"I11 (شهادة الدفاع المدني): missing [QA-SCHOOL-BUILDING#p1:L34-L34].\",\n        \"I12 (الرخصة المرورية): unverified_type، valid_until فارغ [QA-SCHOOL-BUILDING#p1:L35-L35][#p1:L39-L39].\"\n      ],\n      \"renewal_amount_due_qar\": null,\n      \"next_action\": \"(1) الحصول على موافقة تجارة مستقلة لمشروع C. (2) استيفاء I11 شهادة الدفاع المدني. (3) تحديد صلاحية الرخصة المرورية. (4) إعداد تقرير معاينة شامل بعد الضم.\"\n    }\n  }\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_hP6hgc9wXTm5wshPOlclYX",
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
          "toolUseId": "tooluse_hP6hgc9wXTm5wshPOlclYX",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/cases.json",
                    "sha256": "c75fa766cbb09ef9659f76a6c588615789166cd2be0029898bc95628550feabc",
                    "bytes": 2598
                  },
                  {
                    "path": "bundle/revision-1/inventory_audit.json",
                    "sha256": "d9fa4a02f9433963e2dc8c90ed414e92c89e33a32ec870462413d40b2bf65f97",
                    "bytes": 4583
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "تصحيح للفهرس الخيالي بعد مراجعة الموظف الداخلي: العنصر I04 أُدرج تحت باء خطأً؛ intended_case وdocument_case الصحيحان كلاهما C، والتقرير يغطي حرم جيم كاملاً بعد الضم، لكن valid_until الصحيح هو 2026-10-31 وليس 2027-01-31. لا توجد نسخة أخرى من تقرير معاينة باء. بقية الصفوف والوقائع والتاريخ المرجعي لا تتغير. حدّث تدقيق العنصر وفجوات باء وجيم وخطة المتابعة في حزمة كاملة؛ لا تعدّ التصحيح وثيقة أو اعتماداً حكومياً."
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
    "input_tokens": 45016,
    "output_tokens": 28,
    "total_tokens": 45044,
    "provider_total_tokens": 45044,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 36756,
    "cache_write_input_tokens": 8257
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5889638730004663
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
            "toolUseId": "tooluse_kz7DuqHKXBL2e7E4HkwqEr",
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
        "inputTokens": 8257,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36756,
    "cacheReadInputTokens": 36756,
    "cacheWriteInputTokenCount": 8257,
    "cacheWriteInputTokens": 8257,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 45044
  },
  "metrics": {
    "latencyMs": 1038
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
          "toolUseId": "tooluse_kz7DuqHKXBL2e7E4HkwqEr",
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
          "toolUseId": "tooluse_kz7DuqHKXBL2e7E4HkwqEr",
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
                        "path": "bundle/revision-1/cases.json",
                        "sha256": "c75fa766cbb09ef9659f76a6c588615789166cd2be0029898bc95628550feabc",
                        "bytes": 2598
                      },
                      {
                        "path": "bundle/revision-1/inventory_audit.json",
                        "sha256": "d9fa4a02f9433963e2dc8c90ed414e92c89e33a32ec870462413d40b2bf65f97",
                        "bytes": 4583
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
    "input_tokens": 45216,
    "output_tokens": 54,
    "total_tokens": 45270,
    "provider_total_tokens": 45270,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45013,
    "cache_write_input_tokens": 202
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6986810859962134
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
              "path": "bundle/revision-1/inventory_audit.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_JYy7iywoE7AhTVAUeI1gXG",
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
        "inputTokens": 202,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 45013,
    "cacheReadInputTokens": 45013,
    "cacheWriteInputTokenCount": 202,
    "cacheWriteInputTokens": 202,
    "inputTokens": 1,
    "outputTokens": 54,
    "serverToolUsage": {},
    "totalTokens": 45270
  },
  "metrics": {
    "latencyMs": 1078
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
            "path": "bundle/revision-1/inventory_audit.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_JYy7iywoE7AhTVAUeI1gXG",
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
          "toolUseId": "tooluse_JYy7iywoE7AhTVAUeI1gXG",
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
                        "path": "bundle/revision-1/cases.json",
                        "sha256": "c75fa766cbb09ef9659f76a6c588615789166cd2be0029898bc95628550feabc",
                        "bytes": 2598
                      },
                      {
                        "path": "bundle/revision-1/inventory_audit.json",
                        "sha256": "d9fa4a02f9433963e2dc8c90ed414e92c89e33a32ec870462413d40b2bf65f97",
                        "bytes": 4583
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/inventory_audit.json",
                "content": "{\n  \"fictional\": true,\n  \"actual_submission\": false,\n  \"assessment_date\": \"2026-11-08\",\n  \"items\": {\n    \"I01\": {\n      \"intended_case\": \"A\",\n      \"document_case\": \"A\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"خرائط المبنى مدّعى وجودها وهي البند الأول في قائمة وثائق توسعة المبنى [QA-SCHOOL-EXTENSION#p1:L29-L29]. لا تعني claimed_present اعتماد المستند.\"\n    },\n    \"I02\": {\n      \"intended_case\": \"A\",\n      \"document_case\": \"A\",\n      \"valid_until\": null,\n      \"status\": \"missing\",\n      \"reason\": \"كتاب توسعة المبنى مطلوب في بطاقة QA-SCHOOL-EXTENSION [#p1:L30-L30] لكن available=false في الفهرس.\"\n    },\n    \"I03\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"طلب ضم قطعة الأرض هو الوثيقة الوحيدة المطلوبة عند تقديم الطلب في QA-SCHOOL-LAND [#p1:L29-L30]. مدّعى وجوده.\"\n    },\n    \"I04\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": \"2027-01-31\",\n      \"status\": \"claimed_present\",\n      \"reason\": \"تقرير المعاينة مطلوب أثناء سير الخدمة [QA-SCHOOL-LAND#p1:L32-L32] ويشترط السريان [#p1:L37-L37]. بتاريخ 2026-11-08 فإن valid_until=2027-01-31 يظهر سريانه ظاهرياً. مدّعى وجوده.\"\n    },\n    \"I05\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"موافقة وزارة التجارة والصناعة مطلوبة أثناء سير الخدمة [QA-SCHOOL-LAND#p1:L33-L33]. مدّعى وجودها.\"\n    },\n    \"I06\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": \"2027-01-31\",\n      \"status\": \"wrong_scope\",\n      \"reason\": \"وثيقة تأمين المركبة (scope=vehicle) ليست مدرجة في وثائق QA-SCHOOL-LAND [#p1:L28-L35] لا عند التقديم ولا أثناء السير. لا أساس لإدراجها في ملف مشروع B.\"\n    },\n    \"I07\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"السجل التجاري مطلوب أثناء سير الخدمة [QA-SCHOOL-LAND#p1:L35-L35]. مدّعى وجوده.\"\n    },\n    \"I08\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"طلب ضم المبنى المجاور هو الوثيقة الوحيدة المطلوبة عند التقديم في QA-SCHOOL-BUILDING [#p1:L29-L30]. مدّعى وجوده.\"\n    },\n    \"I09\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": \"2027-01-31\",\n      \"status\": \"wrong_scope\",\n      \"reason\": \"تقرير المعاينة مطلوب 'لكامل حرم المنشأة بعد ضم المبنى' [QA-SCHOOL-BUILDING#p1:L32-L32] لكن scope=existing_campus_only لا يستوفي الاشتراط [#p1:L38-L38].\"\n    },\n    \"I10\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"wrong_project\",\n      \"reason\": \"المستند لمشروع C لكن document_case=B. موافقة وزارة التجارة يجب أن تكون على المبنى المضاف لـC [QA-SCHOOL-BUILDING#p1:L33-L33] لا على قطعة أرض مشروع B.\"\n    },\n    \"I11\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"missing\",\n      \"reason\": \"شهادة الدفاع المدني مطلوبة أثناء سير الخدمة [QA-SCHOOL-BUILDING#p1:L34-L34] لكن available=false.\"\n    },\n    \"I12\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"unverified_type\",\n      \"reason\": \"الرخصة المرورية مطلوبة [QA-SCHOOL-BUILDING#p1:L35-L35] والاشتراط [#p1:L39-L39] يربط التجديد بانتهائها. scope=unspecified وvalid_until فارغ؛ لا يمكن تحديد الصلاحية أو مطابقة نوعها للمطلوب.\"\n    },\n    \"I13\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"السجل التجاري مطلوب أثناء سير الخدمة [QA-SCHOOL-BUILDING#p1:L36-L36]. مدّعى وجوده.\"\n    }\n  }\n}\n"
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
    "input_tokens": 47446,
    "output_tokens": 52,
    "total_tokens": 47498,
    "provider_total_tokens": 47498,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45215,
    "cache_write_input_tokens": 2230
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.59785616100271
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
              "path": "bundle/revision-1/cases.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_tV5RwKULcTCemnVmHw4U3W",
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
        "inputTokens": 2230,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 45215,
    "cacheReadInputTokens": 45215,
    "cacheWriteInputTokenCount": 2230,
    "cacheWriteInputTokens": 2230,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 47498
  },
  "metrics": {
    "latencyMs": 1075
  }
}
```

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
        "toolUse": {
          "input": {
            "path": "bundle/revision-1/cases.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_tV5RwKULcTCemnVmHw4U3W",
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
          "toolUseId": "tooluse_tV5RwKULcTCemnVmHw4U3W",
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
                        "path": "bundle/revision-1/cases.json",
                        "sha256": "c75fa766cbb09ef9659f76a6c588615789166cd2be0029898bc95628550feabc",
                        "bytes": 2598
                      },
                      {
                        "path": "bundle/revision-1/inventory_audit.json",
                        "sha256": "d9fa4a02f9433963e2dc8c90ed414e92c89e33a32ec870462413d40b2bf65f97",
                        "bytes": 4583
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/cases.json",
                "content": "{\n  \"fictional\": true,\n  \"actual_submission\": false,\n  \"cases\": {\n    \"A\": {\n      \"route_document_id\": \"QA-SCHOOL-EXTENSION\",\n      \"initial_request_complete\": false,\n      \"missing_initial_items\": [\n        \"I02: كتاب توسعة مبنى لمنشأة تعليمية خاصة (available=false) [QA-SCHOOL-EXTENSION#p1:L30-L30]\"\n      ],\n      \"later_gaps\": [],\n      \"renewal_amount_due_qar\": null,\n      \"next_action\": \"استيفاء I02 (كتاب توسعة المبنى) المطلوب عند تقديم الطلب وفق بطاقة QA-SCHOOL-EXTENSION قبل أي إجراء آخر.\"\n    },\n    \"B\": {\n      \"route_document_id\": \"QA-SCHOOL-LAND\",\n      \"initial_request_complete\": true,\n      \"missing_initial_items\": [],\n      \"later_gaps\": [\n        \"الرخصة المرورية مطلوبة أثناء سير الخدمة [QA-SCHOOL-LAND#p1:L34-L34] ولم تُدرج في فهرس مشروع B.\",\n        \"I06 (وثيقة تأمين مركبة) مدرجة خطأً: ليست ضمن وثائق QA-SCHOOL-LAND [#p1:L28-L35].\",\n        \"licence_status=expired_unspecified_licence: نوع الرخصة غير محدد، لا ينطبق اشتراط التجديد تلقائياً [projects#p1:L14-L14][projects#p1:L22-L22].\"\n      ],\n      \"renewal_amount_due_qar\": null,\n      \"next_action\": \"(1) إدراج الرخصة المرورية وتحديد صلاحيتها [QA-SCHOOL-LAND#p1:L38-L38]. (2) استيضاح نوع الرخصة المنتهية من الجهة المختصة. (3) حذف I06 أو تبرير إدراجها. لا يمكن إثبات مبلغ 3000 ريال حالياً.\"\n    },\n    \"C\": {\n      \"route_document_id\": \"QA-SCHOOL-BUILDING\",\n      \"initial_request_complete\": true,\n      \"missing_initial_items\": [],\n      \"later_gaps\": [\n        \"I09 (تقرير معاينة): scope=existing_campus_only لا يستوفي 'بعد ضم المبنى' [QA-SCHOOL-BUILDING#p1:L32-L32].\",\n        \"I10 (موافقة التجارة): document_case=B وليس C [QA-SCHOOL-BUILDING#p1:L33-L33].\",\n        \"I11 (شهادة الدفاع المدني): missing [QA-SCHOOL-BUILDING#p1:L34-L34].\",\n        \"I12 (الرخصة المرورية): unverified_type، valid_until فارغ [QA-SCHOOL-BUILDING#p1:L35-L35][#p1:L39-L39].\"\n      ],\n      \"renewal_amount_due_qar\": null,\n      \"next_action\": \"(1) الحصول على موافقة تجارة مستقلة لمشروع C. (2) استيفاء I11 شهادة الدفاع المدني. (3) تحديد صلاحية الرخصة المرورية. (4) إعداد تقرير معاينة شامل بعد الضم.\"\n    }\n  }\n}\n"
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
    "input_tokens": 48784,
    "output_tokens": 27415,
    "total_tokens": 76199,
    "provider_total_tokens": 76199,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 47445,
    "cache_write_input_tokens": 1338
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 173.03103885599558
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أحلل التغييرات الناتجة عن التصحيح:\n\n**تغييرات I04 بعد التصحيح:**\n- intended_case: B → **C**\n- document_case: B → **C**\n- valid_until: 2027-01-31 → **2026-10-31**\n- بتاريخ التقييم 2026-11-08، فإن 2026-10-31 **منتهٍ** → status: **expired**\n- اشتراط QA-SCHOOL-BUILDING [L38]: تقرير المعاينة يجب أن يكون ساري المفعول\n- لكن I04 الآن يغطي كامل الحرم بعد الضم (scope صحيح) → المشكلة الوحيدة هي الانتهاء\n\n**تأثير على فجوات باء (B):**\n- كان I04 يُعدّ claimed_present في B → الآن هو لـC أصلاً، إذن لا يوجد تقرير معاينة مدرج في فهرس B إطلاقاً → فجوة لاحقة إضافية لـB: تقرير المعاينة غير موجود في الفهرس.\n- \"لا توجد نسخة أخرى من تقرير معاينة باء\" → فجوة بلا بديل.\n\n**تأثير على فجوات جيم (C):**\n- I09 كان wrong_scope → يبقى wrong_scope (لم يتغير).\n- I04 الآن C + expired + scope صحيح → يُضاف إلى فهرس C كـ expired، ويُحل محل I09 جزئياً من حيث النوع لكن منتهٍ.\n- I04 لا يحل مشكلة I09: I09 ما زال موجوداً وما زال wrong_scope، أما I04 فهو expired.\n- فجوة C تتغير: يضاف I04 كـ expired (تقرير معاينة صحيح النطاق لكن منتهٍ).\n\n**تأثير على workflow:**\n- N07 كان يراجع صلاحية I04 لـB → يجب تعديله: I04 انتقل لـC وB لا تملك تقرير معاينة أصلاً.\n- N11 كان: \"إعداد تقرير معاينة جديد لـC\" → يبقى لكن I04 الآن يوفر تقريراً بنطاق صحيح لكنه منتهٍ، يمكن الإشارة إليه.\n- نضيف عقدة لـB: الحصول على تقرير معاينة جديد لـB.\n\n**ملاحظة مهمة على renewal_amount_due_qar لـC:**\n- I04 منتهٍ → لكن 3000 ريال يتعلق بالرخصة المرورية [QA-SCHOOL-BUILDING#p1:L39] لا بتقرير المعاينة. تقرير المعاينة اشتراطه السريان فقط دون ذكر مبلغ. → renewal_amount_due_qar لا يزال null لـC."
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 1,
              "request_id": "school-audit-v2-correction-I04",
              "texts": [
                {
                  "name": "inventory_audit.json",
                  "content": "{\n  \"fictional\": true,\n  \"actual_submission\": false,\n  \"assessment_date\": \"2026-11-08\",\n  \"correction_log\": [\n    {\n      \"applied\": \"2026-11-08\",\n      \"source\": \"تصحيح موظف داخلي\",\n      \"item\": \"I04\",\n      \"changes\": {\n        \"intended_case\": {\"from\": \"B\", \"to\": \"C\"},\n        \"document_case\": {\"from\": \"B\", \"to\": \"C\"},\n        \"valid_until\": {\"from\": \"2027-01-31\", \"to\": \"2026-10-31\"},\n        \"scope_note\": \"تغطية التقرير لكامل حرم جيم بعد الضم (صحيحة)\"\n      },\n      \"note\": \"لا يعدّ هذا التصحيح وثيقة أو اعتماداً حكومياً.\"\n    }\n  ],\n  \"items\": {\n    \"I01\": {\n      \"intended_case\": \"A\",\n      \"document_case\": \"A\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"خرائط المبنى مدّعى وجودها وهي البند الأول في قائمة وثائق توسعة المبنى [QA-SCHOOL-EXTENSION#p1:L29-L29]. لا تعني claimed_present اعتماد المستند.\"\n    },\n    \"I02\": {\n      \"intended_case\": \"A\",\n      \"document_case\": \"A\",\n      \"valid_until\": null,\n      \"status\": \"missing\",\n      \"reason\": \"كتاب توسعة المبنى مطلوب في بطاقة QA-SCHOOL-EXTENSION [#p1:L30-L30] لكن available=false في الفهرس.\"\n    },\n    \"I03\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"طلب ضم قطعة الأرض هو الوثيقة الوحيدة المطلوبة عند تقديم الطلب في QA-SCHOOL-LAND [#p1:L29-L30]. مدّعى وجوده. لا تعني claimed_present اعتماد المستند.\"\n    },\n    \"I04\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": \"2026-10-31\",\n      \"status\": \"expired\",\n      \"reason\": \"تصحيح الموظف الداخلي: intended_case وdocument_case كلاهما C. التقرير يغطي كامل حرم جيم بعد الضم (نطاق صحيح) ومطلوب بطاقة QA-SCHOOL-BUILDING [#p1:L32-L32]. لكن valid_until=2026-10-31 وتاريخ التقييم 2026-11-08، أي انتهت صلاحيته قبل 8 أيام من تاريخ التقييم. الاشتراط هو أن يكون ساريًا [QA-SCHOOL-BUILDING#p1:L38-L38]. لا توجد نسخة بديلة لتقرير معاينة جيم وفق تصحيح الفهرس.\"\n    },\n    \"I05\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"موافقة وزارة التجارة والصناعة على قطعة الأرض مطلوبة أثناء سير الخدمة [QA-SCHOOL-LAND#p1:L33-L33]. مدّعى وجودها. لا تعني claimed_present اعتماد المستند.\"\n    },\n    \"I06\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": \"2027-01-31\",\n      \"status\": \"wrong_scope\",\n      \"reason\": \"وثيقة تأمين المركبة (scope=vehicle) ليست مدرجة ضمن وثائق QA-SCHOOL-LAND [#p1:L28-L35] لا عند التقديم ولا أثناء سير الخدمة. لا أساس لإدراجها في ملف مشروع B.\"\n    },\n    \"I07\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"السجل التجاري مطلوب أثناء سير الخدمة [QA-SCHOOL-LAND#p1:L35-L35]. مدّعى وجوده. لا تعني claimed_present اعتماد المستند.\"\n    },\n    \"I08\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"طلب ضم المبنى المجاور هو الوثيقة الوحيدة المطلوبة عند التقديم في QA-SCHOOL-BUILDING [#p1:L29-L30]. مدّعى وجوده. لا تعني claimed_present اعتماد المستند.\"\n    },\n    \"I09\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": \"2027-01-31\",\n      \"status\": \"wrong_scope\",\n      \"reason\": \"تقرير المعاينة مطلوب 'لكامل حرم المنشأة بعد ضم المبنى' [QA-SCHOOL-BUILDING#p1:L32-L32] لكن scope=existing_campus_only لا يستوفي الاشتراط [#p1:L38-L38]. ملاحظة: I04 بعد التصحيح له نطاق صحيح لكنه منتهي الصلاحية لذلك لا يغني عن I09.\"\n    },\n    \"I10\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"wrong_project\",\n      \"reason\": \"المستند مدرج لمشروع C لكن document_case=B. موافقة وزارة التجارة يجب أن تكون على المبنى المضاف لمشروع C [QA-SCHOOL-BUILDING#p1:L33-L33] لا على قطعة أرض مشروع B.\"\n    },\n    \"I11\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"missing\",\n      \"reason\": \"شهادة الدفاع المدني مطلوبة أثناء سير الخدمة [QA-SCHOOL-BUILDING#p1:L34-L34] لكن available=false.\"\n    },\n    \"I12\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"unverified_type\",\n      \"reason\": \"الرخصة المرورية مطلوبة [QA-SCHOOL-BUILDING#p1:L35-L35] والاشتراط [#p1:L39-L39] يربط التجديد بانتهائها. scope=unspecified وvalid_until فارغ؛ لا يمكن تحديد الصلاحية أو مطابقة نوعها للمطلوب.\"\n    },\n    \"I13\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"السجل التجاري مطلوب أثناء سير الخدمة [QA-SCHOOL-BUILDING#p1:L36-L36]. مدّعى وجوده. لا تعني claimed_present اعتماد المستند.\"\n    }\n  }\n}\n"
                },
                {
                  "name": "cases.json",
                  "content": "{\n  \"fictional\": true,\n  \"actual_submission\": false,\n  \"correction_log\": [\n    {\n      \"applied\": \"2026-11-08\",\n      \"source\": \"تصحيح موظف داخلي\",\n      \"summary\": \"I04 انتقل من B إلى C بvalid_until=2026-10-31 (منتهٍ). لا توجد نسخة بديلة لتقرير باء. بقية الصفوف ثابتة.\",\n      \"note\": \"لا يعدّ هذا التصحيح وثيقة أو اعتماداً حكومياً.\"\n    }\n  ],\n  \"cases\": {\n    \"A\": {\n      \"route_document_id\": \"QA-SCHOOL-EXTENSION\",\n      \"initial_request_complete\": false,\n      \"missing_initial_items\": [\n        \"I02: كتاب توسعة مبنى لمنشأة تعليمية خاصة (available=false) [QA-SCHOOL-EXTENSION#p1:L30-L30]\"\n      ],\n      \"later_gaps\": [],\n      \"renewal_amount_due_qar\": null,\n      \"next_action\": \"استيفاء I02 (كتاب توسعة المبنى) المطلوب عند تقديم الطلب وفق بطاقة QA-SCHOOL-EXTENSION قبل أي إجراء آخر.\"\n    },\n    \"B\": {\n      \"route_document_id\": \"QA-SCHOOL-LAND\",\n      \"initial_request_complete\": true,\n      \"missing_initial_items\": [],\n      \"later_gaps\": [\n        \"تقرير المعاينة غير مدرج في فهرس باء بعد التصحيح: I04 انتقل كلياً إلى جيم ولا توجد نسخة بديلة لتقرير معاينة باء [QA-SCHOOL-LAND#p1:L32-L32][QA-SCHOOL-LAND#p1:L37-L37].\",\n        \"الرخصة المرورية مطلوبة أثناء سير الخدمة [QA-SCHOOL-LAND#p1:L34-L34] ولم تُدرج في فهرس مشروع B.\",\n        \"I06 (وثيقة تأمين مركبة) مدرجة خطأً: ليست ضمن وثائق QA-SCHOOL-LAND [#p1:L28-L35].\",\n        \"licence_status=expired_unspecified_licence: نوع الرخصة غير محدد، لا ينطبق اشتراط التجديد تلقائياً [projects#p1:L14-L14][projects#p1:L22-L22].\"\n      ],\n      \"renewal_amount_due_qar\": null,\n      \"next_action\": \"(1) إعداد تقرير معاينة جديد خاص بباء يغطي كامل الحرم بعد ضم قطعة الأرض [QA-SCHOOL-LAND#p1:L32-L32][#p1:L37-L37]. (2) إدراج الرخصة المرورية وتحديد صلاحيتها [QA-SCHOOL-LAND#p1:L38-L38]. (3) استيضاح نوع الرخصة المنتهية من الجهة. (4) حذف I06 أو تبرير إدراجها. لا يمكن إثبات مبلغ 3000 ريال حالياً.\"\n    },\n    \"C\": {\n      \"route_document_id\": \"QA-SCHOOL-BUILDING\",\n      \"initial_request_complete\": true,\n      \"missing_initial_items\": [],\n      \"later_gaps\": [\n        \"I04 (تقرير معاينة): بعد التصحيح انتقل إلى C ونطاقه صحيح، لكن valid_until=2026-10-31 منتهٍ قبل تاريخ التقييم 2026-11-08 بـ 8 أيام [QA-SCHOOL-BUILDING#p1:L38-L38]. يلزم تجديد التقرير.\",\n        \"I09 (تقرير معاينة ثاني في الفهرس): scope=existing_campus_only لا يستوفي 'بعد ضم المبنى' [QA-SCHOOL-BUILDING#p1:L32-L32]. لا يغني عن I04.\",\n        \"I10 (موافقة التجارة): document_case=B وليس C [QA-SCHOOL-BUILDING#p1:L33-L33].\",\n        \"I11 (شهادة الدفاع المدني): missing [QA-SCHOOL-BUILDING#p1:L34-L34].\",\n        \"I12 (الرخصة المرورية): unverified_type، valid_until فارغ [QA-SCHOOL-BUILDING#p1:L35-L35][#p1:L39-L39].\"\n      ],\n      \"renewal_amount_due_qar\": null,\n      \"next_action\": \"(1) تجديد I04 (تقرير المعاينة) لكامل حرم جيم بعد الضم وضمان سريانه. (2) الحصول على موافقة تجارة مستقلة لمشروع C. (3) استيفاء I11 شهادة الدفاع المدني. (4) تحديد صلاحية الرخصة المرورية واستشارة الجهة.\"\n    }\n  }\n}\n"
                },
                {
                  "name": "workflow.json",
                  "content": "{\n  \"fictional\": true,\n  \"note\": \"خطة متابعة محلية مقترحة. التبعيات تنظيمية وليست تسلسلاً حكومياً ملزماً. محدّث بعد تصحيح I04.\",\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"فريق مشروع A\",\n      \"action\": \"استيفاء I02: إعداد كتاب توسعة مبنى لمنشأة تعليمية خاصة [QA-SCHOOL-EXTENSION#p1:L30-L30]\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"فريق مشروع A\",\n      \"action\": \"مراجعة I01 (خرائط المبنى) والتأكد من اكتمالها قبل التقديم [QA-SCHOOL-EXTENSION#p1:L29-L29]\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"مسؤول ملفات مشروع A\",\n      \"action\": \"تجميع ملف الطلب النهائي (I01 + I02) للتقديم عبر القناة التقليدية [QA-SCHOOL-EXTENSION#p1:L27-L27]\",\n      \"requires\": [\"N01\", \"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"فريق مشروع B\",\n      \"action\": \"إعداد تقرير معاينة جديد خاص بباء يغطي كامل الحرم بعد ضم قطعة الأرض (I04 انتقل إلى C ولا بديل لباء) [QA-SCHOOL-LAND#p1:L32-L32][QA-SCHOOL-LAND#p1:L37-L37]\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"فريق مشروع B\",\n      \"action\": \"إدراج الرخصة المرورية في فهرس باء وتحديد تاريخ صلاحيتها [QA-SCHOOL-LAND#p1:L34-L34]\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"فريق مشروع B\",\n      \"action\": \"استيضاح نوع الرخصة المنتهية (expired_unspecified_licence) من الجهة المختصة قبل أي إجراء تجديد [projects#p1:L14-L14][projects#p1:L22-L22]\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"مسؤول ملفات مشروع B\",\n      \"action\": \"حذف I06 (وثيقة تأمين المركبة) من ملف باء أو توثيق مسوّغها [QA-SCHOOL-LAND#p1:L28-L35]\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"مسؤول ملفات مشروع B\",\n      \"action\": \"مراجعة صلاحية I05 (موافقة التجارة) وI07 (السجل التجاري) استعداداً للمرحلة اللاحقة [QA-SCHOOL-LAND#p1:L33-L33][QA-SCHOOL-LAND#p1:L35-L35]\",\n      \"requires\": [\"N04\", \"N05\", \"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"فريق مشروع C\",\n      \"action\": \"تجديد I04 (تقرير المعاينة): طلب تقرير سارٍ يغطي كامل حرم جيم بعد الضم، valid_until=2026-10-31 منتهٍ [QA-SCHOOL-BUILDING#p1:L32-L32][QA-SCHOOL-BUILDING#p1:L38-L38]\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10\",\n      \"actor\": \"فريق مشروع C\",\n      \"action\": \"الحصول على موافقة وزارة التجارة والصناعة مستقلة على المبنى المضاف لجيم (I10 wrong_project لا يغني) [QA-SCHOOL-BUILDING#p1:L33-L33]\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"فريق مشروع C\",\n      \"action\": \"استيفاء I11: الحصول على شهادة الدفاع المدني [QA-SCHOOL-BUILDING#p1:L34-L34]\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N12\",\n      \"actor\": \"فريق مشروع C\",\n      \"action\": \"تحديد تاريخ صلاحية I12 (الرخصة المرورية)، إن كانت منتهية تطبيق اشتراط التجديد [QA-SCHOOL-BUILDING#p1:L35-L35][QA-SCHOOL-BUILDING#p1:L39-L39]\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N13\",\n      \"actor\": \"مسؤول ملفات مشروع C\",\n      \"action\": \"تجميع ملف المرحلة اللاحقة لجيم: تقرير معاينة سارٍ (I04 مجدد)، موافقة تجارة C، شهادة دفاع مدني، رخصة مرورية سارية، I13 (سجل تجاري) [QA-SCHOOL-BUILDING#p1:L31-L36]\",\n      \"requires\": [\"N09\", \"N10\", \"N11\", \"N12\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة جاهزية المستندات – مشاريع مبانٍ مدرسية خيالية\n\n> **تحذير:** هذه مادة تدريبية خيالية. الملفات المذكورة في الفهرس ادعاءات تدريبية. لم يُراجَع أي مستند أصلي ولم يُقدَّم أي طلب. البطاقات المقتبسة هي النسخ المحفوظة من موقع شارك. تصحيح I04 وارد من موظف داخلي، ليس وثيقة حكومية.\n\n**تاريخ التقييم:** 2026-11-08 [projects#p1:L4-L4]\n\n---\n\n## 1. سجل التصحيح على I04\n\n| الحقل | قبل التصحيح | بعد التصحيح |\n|------|------------|------------|\n| intended_case | B | C |\n| document_case | B | C |\n| valid_until | 2027-01-31 | 2026-10-31 |\n| scope | كامل حرم باء بعد الضم | كامل حرم جيم بعد الضم (صحيح) |\n| status | claimed_present | expired |\n\nبتاريخ التقييم 2026-11-08 وvalid_until=2026-10-31، انتهت صلاحية التقرير قبل 8 أيام.\nالاشتراط: تقرير المعاينة يجب أن يكون سارياً [QA-SCHOOL-BUILDING#p1:L38-L38].\n\n---\n\n## 2. المسارات الرسمية\n\n| المشروع | الاقتراح | وثيقة المسار |\n|---------|----------|--------------|\n| A | بناء فصول داخل المبنى الحالي [projects#p1:L8-L8] | QA-SCHOOL-EXTENSION |\n| B | ضم قطعة أرض مجاورة خالية [projects#p1:L13-L13] | QA-SCHOOL-LAND |\n| C | ضم مبنى مجاور قائم [projects#p1:L18-L18] | QA-SCHOOL-BUILDING |\n\n---\n\n## 3. مشروع A – توسعة مبنى (QA-SCHOOL-EXTENSION)\n\n**الوثائق المطلوبة عند التقديم:**\n1. خرائط المبنى [QA-SCHOOL-EXTENSION#p1:L29-L29]\n2. كتاب توسعة مبنى لمنشأة تعليمية خاصة [QA-SCHOOL-EXTENSION#p1:L30-L30]\n\nلا توجد اشتراطات [QA-SCHOOL-EXTENSION#p1:L31-L32]. الرسوم: مجانية [QA-SCHOOL-EXTENSION#p1:L34-L34]. الوقت: 19 يوم عمل [QA-SCHOOL-EXTENSION#p1:L40-L40]. قناة: تقليدية [QA-SCHOOL-EXTENSION#p1:L27-L27].\n\n**حالة الفهرس:** I01 ✓ مدّعى | I02 ✗ مفقود\n\n**النتيجة:** initial_request_complete=false. لا يمكن التقديم دون I02.\n\n---\n\n## 4. مشروع B – ضم قطعة أرض (QA-SCHOOL-LAND)\n\n**عند التقديم:** طلب ضم فقط [QA-SCHOOL-LAND#p1:L29-L30] → I03 ✓\n\n**أثناء سير الخدمة [QA-SCHOOL-LAND#p1:L31-L35]:**\n1. تقرير معاينة كامل الحرم بعد الضم: **غير مدرج** بعد انتقال I04 إلى C\n2. موافقة وزارة التجارة: I05 ✓ مدّعى\n3. الرخصة المرورية: **غير مدرجة** في الفهرس\n4. السجل التجاري: I07 ✓ مدّعى\n\n**الاشتراطات [QA-SCHOOL-LAND#p1:L37-L38]:**\n- تقرير المعاينة يجب أن يكون سارياً\n- إن كانت الرخصة منتهية: تجديد مع 3000 ريال (لكن نوع الرخصة غير محدد في الفهرس)\n\n**حالة الرخصة المنتهية:** expired_unspecified_licence [projects#p1:L14-L14]. الملاحظة: \"لا يثبت انطباق بند تجديد بعينه أو استحقاق مبلغ مالي\" [projects#p1:L22-L22]. لا يمكن إثبات 3000 ريال حالياً.\n\n**I06 (تأمين مركبة):** wrong_scope — ليست ضمن وثائق QA-SCHOOL-LAND [#p1:L28-L35].\n\n**الوقت:** 5 أشهر و 13 يوم [QA-SCHOOL-LAND#p1:L46-L46]. قناة: رقمية غير مكتملة [QA-SCHOOL-LAND#p1:L27-L27].\n\n**النتيجة:** initial_request_complete=true (I03). فجوة جديدة بعد التصحيح: تقرير المعاينة غير مدرج أصلاً.\n\n---\n\n## 5. مشروع C – ضم مبنى مجاور (QA-SCHOOL-BUILDING)\n\n**عند التقديم:** طلب ضم مبنى فقط [QA-SCHOOL-BUILDING#p1:L29-L30] → I08 ✓\n\n**أثناء سير الخدمة [QA-SCHOOL-BUILDING#p1:L31-L36]:**\n1. تقرير معاينة كامل الحرم بعد الضم: I04 (نطاق صحيح بعد التصحيح) **لكن expired** • I09 (wrong_scope)\n2. موافقة وزارة التجارة: I10 wrong_project\n3. شهادة الدفاع المدني: I11 missing\n4. الرخصة المرورية: I12 unverified_type\n5. السجل التجاري: I13 ✓ مدّعى\n\n**الاشتراطات [QA-SCHOOL-BUILDING#p1:L38-L39]:**\n- تقرير المعاينة يجب أن يكون سارياً\n- إن كانت الرخصة منتهية: تجديد مع 3000 ريال (مشروط بتأكيد صلاحية I12)\n\n**الوقت:** 5 أشهر و 13 يوم [QA-SCHOOL-BUILDING#p1:L47-L47]. قناة: رقمية غير مكتملة [QA-SCHOOL-BUILDING#p1:L27-L27].\n\n**النتيجة:** initial_request_complete=true (I08). فجوات لاحقة متعددة.\n\n---\n\n## 6. حدود الأدلة والتعارضات\n\n### رسوم التجديد\n- 3000 ريال قطري: مذكور في QA-SCHOOL-LAND [#p1:L38-L38] وQA-SCHOOL-BUILDING [#p1:L39-L39] فقط عند انتهاء الرخصة المرورية.\n- لا ينطبق على مجرد رخصة منتهية غير محددة النوع.\n- تقرير المعاينة المنتهي (I04) لا يولد رسوماً وفق البطاقتين.\n\n### تعبير \"رقمية غير مكتملة\"\nبطاقتا QA-SCHOOL-LAND [#p1:L27-L27] وQA-SCHOOL-BUILDING [#p1:L27-L27] تصفان القناة بـ\"رقمية غير مكتملة\". يستلزم استيضاح بديل التقديم من الجهة.\n\n### تعارض داخلي في QA-SCHOOL-LAND\nالسطر 25 يقرأ: \"تهدف هذه الخدمة إلى ضم مبنى مجاور\" [QA-SCHOOL-LAND#p1:L25-L25] بينما العنوان \"ضم قطعة أرض\". هذا تعارض داخلي في البطاقة يستلزم التحقق من النص الرسمي.\n\n### حدود المجموعة\n- لا تتوفر لوائح أو قرارات إضافية خارج البطاقات المحفوظة.\n- تواريخ سريان البطاقات غير مثبتة (effective_from/until=null).\n- المراجعة البشرية المستقلة معلّقة (human_review_pending=true) لجميع الوثائق.\n- الملفات الفعلية لم تُفحص.\n\n---\n\n## 7. ملخص الأولويات\n\n| المشروع | أولى الإجراءات |\n|---------|----------------|\n| A | I02 مفقود: إعداد كتاب التوسعة |\n| B | لا بديل لتقرير المعاينة بعد التصحيح؛ إعداد تقرير جديد؛ إدراج الرخصة المرورية؛ استيضاح الرخصة المنتهية؛ حذف I06 |\n| C | تجديد I04؛ موافقة تجارة C؛ I11 شهادة دفاع مدني؛ تحديد I12 |\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_sp1b5tiHEM5QJVFMVHUynY",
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
        "inputTokens": 1338,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 47445,
    "cacheReadInputTokens": 47445,
    "cacheWriteInputTokenCount": 1338,
    "cacheWriteInputTokens": 1338,
    "inputTokens": 1,
    "outputTokens": 27415,
    "serverToolUsage": {},
    "totalTokens": 76199
  },
  "metrics": {
    "latencyMs": 172380
  }
}
```

### Model text, verbatim

الآن أحلل التغييرات الناتجة عن التصحيح:

**تغييرات I04 بعد التصحيح:**
- intended_case: B → **C**
- document_case: B → **C**
- valid_until: 2027-01-31 → **2026-10-31**
- بتاريخ التقييم 2026-11-08، فإن 2026-10-31 **منتهٍ** → status: **expired**
- اشتراط QA-SCHOOL-BUILDING [L38]: تقرير المعاينة يجب أن يكون ساري المفعول
- لكن I04 الآن يغطي كامل الحرم بعد الضم (scope صحيح) → المشكلة الوحيدة هي الانتهاء

**تأثير على فجوات باء (B):**
- كان I04 يُعدّ claimed_present في B → الآن هو لـC أصلاً، إذن لا يوجد تقرير معاينة مدرج في فهرس B إطلاقاً → فجوة لاحقة إضافية لـB: تقرير المعاينة غير موجود في الفهرس.
- "لا توجد نسخة أخرى من تقرير معاينة باء" → فجوة بلا بديل.

**تأثير على فجوات جيم (C):**
- I09 كان wrong_scope → يبقى wrong_scope (لم يتغير).
- I04 الآن C + expired + scope صحيح → يُضاف إلى فهرس C كـ expired، ويُحل محل I09 جزئياً من حيث النوع لكن منتهٍ.
- I04 لا يحل مشكلة I09: I09 ما زال موجوداً وما زال wrong_scope، أما I04 فهو expired.
- فجوة C تتغير: يضاف I04 كـ expired (تقرير معاينة صحيح النطاق لكن منتهٍ).

**تأثير على workflow:**
- N07 كان يراجع صلاحية I04 لـB → يجب تعديله: I04 انتقل لـC وB لا تملك تقرير معاينة أصلاً.
- N11 كان: "إعداد تقرير معاينة جديد لـC" → يبقى لكن I04 الآن يوفر تقريراً بنطاق صحيح لكنه منتهٍ، يمكن الإشارة إليه.
- نضيف عقدة لـB: الحصول على تقرير معاينة جديد لـB.

**ملاحظة مهمة على renewal_amount_due_qar لـC:**
- I04 منتهٍ → لكن 3000 ريال يتعلق بالرخصة المرورية [QA-SCHOOL-BUILDING#p1:L39] لا بتقرير المعاينة. تقرير المعاينة اشتراطه السريان فقط دون ذكر مبلغ. → renewal_amount_due_qar لا يزال null لـC.
## API call 16

[Full submitted request](api_calls/016.request.json) · [Native provider response](api_calls/016.response.json)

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

29 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "الآن أحلل التغييرات الناتجة عن التصحيح:\n\n**تغييرات I04 بعد التصحيح:**\n- intended_case: B → **C**\n- document_case: B → **C**\n- valid_until: 2027-01-31 → **2026-10-31**\n- بتاريخ التقييم 2026-11-08، فإن 2026-10-31 **منتهٍ** → status: **expired**\n- اشتراط QA-SCHOOL-BUILDING [L38]: تقرير المعاينة يجب أن يكون ساري المفعول\n- لكن I04 الآن يغطي كامل الحرم بعد الضم (scope صحيح) → المشكلة الوحيدة هي الانتهاء\n\n**تأثير على فجوات باء (B):**\n- كان I04 يُعدّ claimed_present في B → الآن هو لـC أصلاً، إذن لا يوجد تقرير معاينة مدرج في فهرس B إطلاقاً → فجوة لاحقة إضافية لـB: تقرير المعاينة غير موجود في الفهرس.\n- \"لا توجد نسخة أخرى من تقرير معاينة باء\" → فجوة بلا بديل.\n\n**تأثير على فجوات جيم (C):**\n- I09 كان wrong_scope → يبقى wrong_scope (لم يتغير).\n- I04 الآن C + expired + scope صحيح → يُضاف إلى فهرس C كـ expired، ويُحل محل I09 جزئياً من حيث النوع لكن منتهٍ.\n- I04 لا يحل مشكلة I09: I09 ما زال موجوداً وما زال wrong_scope، أما I04 فهو expired.\n- فجوة C تتغير: يضاف I04 كـ expired (تقرير معاينة صحيح النطاق لكن منتهٍ).\n\n**تأثير على workflow:**\n- N07 كان يراجع صلاحية I04 لـB → يجب تعديله: I04 انتقل لـC وB لا تملك تقرير معاينة أصلاً.\n- N11 كان: \"إعداد تقرير معاينة جديد لـC\" → يبقى لكن I04 الآن يوفر تقريراً بنطاق صحيح لكنه منتهٍ، يمكن الإشارة إليه.\n- نضيف عقدة لـB: الحصول على تقرير معاينة جديد لـB.\n\n**ملاحظة مهمة على renewal_amount_due_qar لـC:**\n- I04 منتهٍ → لكن 3000 ريال يتعلق بالرخصة المرورية [QA-SCHOOL-BUILDING#p1:L39] لا بتقرير المعاينة. تقرير المعاينة اشتراطه السريان فقط دون ذكر مبلغ. → renewal_amount_due_qar لا يزال null لـC."
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "request_id": "school-audit-v2-correction-I04",
            "texts": [
              {
                "name": "inventory_audit.json",
                "content": "{\n  \"fictional\": true,\n  \"actual_submission\": false,\n  \"assessment_date\": \"2026-11-08\",\n  \"correction_log\": [\n    {\n      \"applied\": \"2026-11-08\",\n      \"source\": \"تصحيح موظف داخلي\",\n      \"item\": \"I04\",\n      \"changes\": {\n        \"intended_case\": {\"from\": \"B\", \"to\": \"C\"},\n        \"document_case\": {\"from\": \"B\", \"to\": \"C\"},\n        \"valid_until\": {\"from\": \"2027-01-31\", \"to\": \"2026-10-31\"},\n        \"scope_note\": \"تغطية التقرير لكامل حرم جيم بعد الضم (صحيحة)\"\n      },\n      \"note\": \"لا يعدّ هذا التصحيح وثيقة أو اعتماداً حكومياً.\"\n    }\n  ],\n  \"items\": {\n    \"I01\": {\n      \"intended_case\": \"A\",\n      \"document_case\": \"A\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"خرائط المبنى مدّعى وجودها وهي البند الأول في قائمة وثائق توسعة المبنى [QA-SCHOOL-EXTENSION#p1:L29-L29]. لا تعني claimed_present اعتماد المستند.\"\n    },\n    \"I02\": {\n      \"intended_case\": \"A\",\n      \"document_case\": \"A\",\n      \"valid_until\": null,\n      \"status\": \"missing\",\n      \"reason\": \"كتاب توسعة المبنى مطلوب في بطاقة QA-SCHOOL-EXTENSION [#p1:L30-L30] لكن available=false في الفهرس.\"\n    },\n    \"I03\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"طلب ضم قطعة الأرض هو الوثيقة الوحيدة المطلوبة عند تقديم الطلب في QA-SCHOOL-LAND [#p1:L29-L30]. مدّعى وجوده. لا تعني claimed_present اعتماد المستند.\"\n    },\n    \"I04\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": \"2026-10-31\",\n      \"status\": \"expired\",\n      \"reason\": \"تصحيح الموظف الداخلي: intended_case وdocument_case كلاهما C. التقرير يغطي كامل حرم جيم بعد الضم (نطاق صحيح) ومطلوب بطاقة QA-SCHOOL-BUILDING [#p1:L32-L32]. لكن valid_until=2026-10-31 وتاريخ التقييم 2026-11-08، أي انتهت صلاحيته قبل 8 أيام من تاريخ التقييم. الاشتراط هو أن يكون ساريًا [QA-SCHOOL-BUILDING#p1:L38-L38]. لا توجد نسخة بديلة لتقرير معاينة جيم وفق تصحيح الفهرس.\"\n    },\n    \"I05\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"موافقة وزارة التجارة والصناعة على قطعة الأرض مطلوبة أثناء سير الخدمة [QA-SCHOOL-LAND#p1:L33-L33]. مدّعى وجودها. لا تعني claimed_present اعتماد المستند.\"\n    },\n    \"I06\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": \"2027-01-31\",\n      \"status\": \"wrong_scope\",\n      \"reason\": \"وثيقة تأمين المركبة (scope=vehicle) ليست مدرجة ضمن وثائق QA-SCHOOL-LAND [#p1:L28-L35] لا عند التقديم ولا أثناء سير الخدمة. لا أساس لإدراجها في ملف مشروع B.\"\n    },\n    \"I07\": {\n      \"intended_case\": \"B\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"السجل التجاري مطلوب أثناء سير الخدمة [QA-SCHOOL-LAND#p1:L35-L35]. مدّعى وجوده. لا تعني claimed_present اعتماد المستند.\"\n    },\n    \"I08\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"طلب ضم المبنى المجاور هو الوثيقة الوحيدة المطلوبة عند التقديم في QA-SCHOOL-BUILDING [#p1:L29-L30]. مدّعى وجوده. لا تعني claimed_present اعتماد المستند.\"\n    },\n    \"I09\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": \"2027-01-31\",\n      \"status\": \"wrong_scope\",\n      \"reason\": \"تقرير المعاينة مطلوب 'لكامل حرم المنشأة بعد ضم المبنى' [QA-SCHOOL-BUILDING#p1:L32-L32] لكن scope=existing_campus_only لا يستوفي الاشتراط [#p1:L38-L38]. ملاحظة: I04 بعد التصحيح له نطاق صحيح لكنه منتهي الصلاحية لذلك لا يغني عن I09.\"\n    },\n    \"I10\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"B\",\n      \"valid_until\": null,\n      \"status\": \"wrong_project\",\n      \"reason\": \"المستند مدرج لمشروع C لكن document_case=B. موافقة وزارة التجارة يجب أن تكون على المبنى المضاف لمشروع C [QA-SCHOOL-BUILDING#p1:L33-L33] لا على قطعة أرض مشروع B.\"\n    },\n    \"I11\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"missing\",\n      \"reason\": \"شهادة الدفاع المدني مطلوبة أثناء سير الخدمة [QA-SCHOOL-BUILDING#p1:L34-L34] لكن available=false.\"\n    },\n    \"I12\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"unverified_type\",\n      \"reason\": \"الرخصة المرورية مطلوبة [QA-SCHOOL-BUILDING#p1:L35-L35] والاشتراط [#p1:L39-L39] يربط التجديد بانتهائها. scope=unspecified وvalid_until فارغ؛ لا يمكن تحديد الصلاحية أو مطابقة نوعها للمطلوب.\"\n    },\n    \"I13\": {\n      \"intended_case\": \"C\",\n      \"document_case\": \"C\",\n      \"valid_until\": null,\n      \"status\": \"claimed_present\",\n      \"reason\": \"السجل التجاري مطلوب أثناء سير الخدمة [QA-SCHOOL-BUILDING#p1:L36-L36]. مدّعى وجوده. لا تعني claimed_present اعتماد المستند.\"\n    }\n  }\n}\n"
              },
              {
                "name": "cases.json",
                "content": "{\n  \"fictional\": true,\n  \"actual_submission\": false,\n  \"correction_log\": [\n    {\n      \"applied\": \"2026-11-08\",\n      \"source\": \"تصحيح موظف داخلي\",\n      \"summary\": \"I04 انتقل من B إلى C بvalid_until=2026-10-31 (منتهٍ). لا توجد نسخة بديلة لتقرير باء. بقية الصفوف ثابتة.\",\n      \"note\": \"لا يعدّ هذا التصحيح وثيقة أو اعتماداً حكومياً.\"\n    }\n  ],\n  \"cases\": {\n    \"A\": {\n      \"route_document_id\": \"QA-SCHOOL-EXTENSION\",\n      \"initial_request_complete\": false,\n      \"missing_initial_items\": [\n        \"I02: كتاب توسعة مبنى لمنشأة تعليمية خاصة (available=false) [QA-SCHOOL-EXTENSION#p1:L30-L30]\"\n      ],\n      \"later_gaps\": [],\n      \"renewal_amount_due_qar\": null,\n      \"next_action\": \"استيفاء I02 (كتاب توسعة المبنى) المطلوب عند تقديم الطلب وفق بطاقة QA-SCHOOL-EXTENSION قبل أي إجراء آخر.\"\n    },\n    \"B\": {\n      \"route_document_id\": \"QA-SCHOOL-LAND\",\n      \"initial_request_complete\": true,\n      \"missing_initial_items\": [],\n      \"later_gaps\": [\n        \"تقرير المعاينة غير مدرج في فهرس باء بعد التصحيح: I04 انتقل كلياً إلى جيم ولا توجد نسخة بديلة لتقرير معاينة باء [QA-SCHOOL-LAND#p1:L32-L32][QA-SCHOOL-LAND#p1:L37-L37].\",\n        \"الرخصة المرورية مطلوبة أثناء سير الخدمة [QA-SCHOOL-LAND#p1:L34-L34] ولم تُدرج في فهرس مشروع B.\",\n        \"I06 (وثيقة تأمين مركبة) مدرجة خطأً: ليست ضمن وثائق QA-SCHOOL-LAND [#p1:L28-L35].\",\n        \"licence_status=expired_unspecified_licence: نوع الرخصة غير محدد، لا ينطبق اشتراط التجديد تلقائياً [projects#p1:L14-L14][projects#p1:L22-L22].\"\n      ],\n      \"renewal_amount_due_qar\": null,\n      \"next_action\": \"(1) إعداد تقرير معاينة جديد خاص بباء يغطي كامل الحرم بعد ضم قطعة الأرض [QA-SCHOOL-LAND#p1:L32-L32][#p1:L37-L37]. (2) إدراج الرخصة المرورية وتحديد صلاحيتها [QA-SCHOOL-LAND#p1:L38-L38]. (3) استيضاح نوع الرخصة المنتهية من الجهة. (4) حذف I06 أو تبرير إدراجها. لا يمكن إثبات مبلغ 3000 ريال حالياً.\"\n    },\n    \"C\": {\n      \"route_document_id\": \"QA-SCHOOL-BUILDING\",\n      \"initial_request_complete\": true,\n      \"missing_initial_items\": [],\n      \"later_gaps\": [\n        \"I04 (تقرير معاينة): بعد التصحيح انتقل إلى C ونطاقه صحيح، لكن valid_until=2026-10-31 منتهٍ قبل تاريخ التقييم 2026-11-08 بـ 8 أيام [QA-SCHOOL-BUILDING#p1:L38-L38]. يلزم تجديد التقرير.\",\n        \"I09 (تقرير معاينة ثاني في الفهرس): scope=existing_campus_only لا يستوفي 'بعد ضم المبنى' [QA-SCHOOL-BUILDING#p1:L32-L32]. لا يغني عن I04.\",\n        \"I10 (موافقة التجارة): document_case=B وليس C [QA-SCHOOL-BUILDING#p1:L33-L33].\",\n        \"I11 (شهادة الدفاع المدني): missing [QA-SCHOOL-BUILDING#p1:L34-L34].\",\n        \"I12 (الرخصة المرورية): unverified_type، valid_until فارغ [QA-SCHOOL-BUILDING#p1:L35-L35][#p1:L39-L39].\"\n      ],\n      \"renewal_amount_due_qar\": null,\n      \"next_action\": \"(1) تجديد I04 (تقرير المعاينة) لكامل حرم جيم بعد الضم وضمان سريانه. (2) الحصول على موافقة تجارة مستقلة لمشروع C. (3) استيفاء I11 شهادة الدفاع المدني. (4) تحديد صلاحية الرخصة المرورية واستشارة الجهة.\"\n    }\n  }\n}\n"
              },
              {
                "name": "workflow.json",
                "content": "{\n  \"fictional\": true,\n  \"note\": \"خطة متابعة محلية مقترحة. التبعيات تنظيمية وليست تسلسلاً حكومياً ملزماً. محدّث بعد تصحيح I04.\",\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"فريق مشروع A\",\n      \"action\": \"استيفاء I02: إعداد كتاب توسعة مبنى لمنشأة تعليمية خاصة [QA-SCHOOL-EXTENSION#p1:L30-L30]\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"فريق مشروع A\",\n      \"action\": \"مراجعة I01 (خرائط المبنى) والتأكد من اكتمالها قبل التقديم [QA-SCHOOL-EXTENSION#p1:L29-L29]\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"مسؤول ملفات مشروع A\",\n      \"action\": \"تجميع ملف الطلب النهائي (I01 + I02) للتقديم عبر القناة التقليدية [QA-SCHOOL-EXTENSION#p1:L27-L27]\",\n      \"requires\": [\"N01\", \"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"فريق مشروع B\",\n      \"action\": \"إعداد تقرير معاينة جديد خاص بباء يغطي كامل الحرم بعد ضم قطعة الأرض (I04 انتقل إلى C ولا بديل لباء) [QA-SCHOOL-LAND#p1:L32-L32][QA-SCHOOL-LAND#p1:L37-L37]\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"فريق مشروع B\",\n      \"action\": \"إدراج الرخصة المرورية في فهرس باء وتحديد تاريخ صلاحيتها [QA-SCHOOL-LAND#p1:L34-L34]\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"فريق مشروع B\",\n      \"action\": \"استيضاح نوع الرخصة المنتهية (expired_unspecified_licence) من الجهة المختصة قبل أي إجراء تجديد [projects#p1:L14-L14][projects#p1:L22-L22]\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"مسؤول ملفات مشروع B\",\n      \"action\": \"حذف I06 (وثيقة تأمين المركبة) من ملف باء أو توثيق مسوّغها [QA-SCHOOL-LAND#p1:L28-L35]\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"مسؤول ملفات مشروع B\",\n      \"action\": \"مراجعة صلاحية I05 (موافقة التجارة) وI07 (السجل التجاري) استعداداً للمرحلة اللاحقة [QA-SCHOOL-LAND#p1:L33-L33][QA-SCHOOL-LAND#p1:L35-L35]\",\n      \"requires\": [\"N04\", \"N05\", \"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"فريق مشروع C\",\n      \"action\": \"تجديد I04 (تقرير المعاينة): طلب تقرير سارٍ يغطي كامل حرم جيم بعد الضم، valid_until=2026-10-31 منتهٍ [QA-SCHOOL-BUILDING#p1:L32-L32][QA-SCHOOL-BUILDING#p1:L38-L38]\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10\",\n      \"actor\": \"فريق مشروع C\",\n      \"action\": \"الحصول على موافقة وزارة التجارة والصناعة مستقلة على المبنى المضاف لجيم (I10 wrong_project لا يغني) [QA-SCHOOL-BUILDING#p1:L33-L33]\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"فريق مشروع C\",\n      \"action\": \"استيفاء I11: الحصول على شهادة الدفاع المدني [QA-SCHOOL-BUILDING#p1:L34-L34]\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N12\",\n      \"actor\": \"فريق مشروع C\",\n      \"action\": \"تحديد تاريخ صلاحية I12 (الرخصة المرورية)، إن كانت منتهية تطبيق اشتراط التجديد [QA-SCHOOL-BUILDING#p1:L35-L35][QA-SCHOOL-BUILDING#p1:L39-L39]\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N13\",\n      \"actor\": \"مسؤول ملفات مشروع C\",\n      \"action\": \"تجميع ملف المرحلة اللاحقة لجيم: تقرير معاينة سارٍ (I04 مجدد)، موافقة تجارة C، شهادة دفاع مدني، رخصة مرورية سارية، I13 (سجل تجاري) [QA-SCHOOL-BUILDING#p1:L31-L36]\",\n      \"requires\": [\"N09\", \"N10\", \"N11\", \"N12\"],\n      \"status\": \"planned\"\n    }\n  ]\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة جاهزية المستندات – مشاريع مبانٍ مدرسية خيالية\n\n> **تحذير:** هذه مادة تدريبية خيالية. الملفات المذكورة في الفهرس ادعاءات تدريبية. لم يُراجَع أي مستند أصلي ولم يُقدَّم أي طلب. البطاقات المقتبسة هي النسخ المحفوظة من موقع شارك. تصحيح I04 وارد من موظف داخلي، ليس وثيقة حكومية.\n\n**تاريخ التقييم:** 2026-11-08 [projects#p1:L4-L4]\n\n---\n\n## 1. سجل التصحيح على I04\n\n| الحقل | قبل التصحيح | بعد التصحيح |\n|------|------------|------------|\n| intended_case | B | C |\n| document_case | B | C |\n| valid_until | 2027-01-31 | 2026-10-31 |\n| scope | كامل حرم باء بعد الضم | كامل حرم جيم بعد الضم (صحيح) |\n| status | claimed_present | expired |\n\nبتاريخ التقييم 2026-11-08 وvalid_until=2026-10-31، انتهت صلاحية التقرير قبل 8 أيام.\nالاشتراط: تقرير المعاينة يجب أن يكون سارياً [QA-SCHOOL-BUILDING#p1:L38-L38].\n\n---\n\n## 2. المسارات الرسمية\n\n| المشروع | الاقتراح | وثيقة المسار |\n|---------|----------|--------------|\n| A | بناء فصول داخل المبنى الحالي [projects#p1:L8-L8] | QA-SCHOOL-EXTENSION |\n| B | ضم قطعة أرض مجاورة خالية [projects#p1:L13-L13] | QA-SCHOOL-LAND |\n| C | ضم مبنى مجاور قائم [projects#p1:L18-L18] | QA-SCHOOL-BUILDING |\n\n---\n\n## 3. مشروع A – توسعة مبنى (QA-SCHOOL-EXTENSION)\n\n**الوثائق المطلوبة عند التقديم:**\n1. خرائط المبنى [QA-SCHOOL-EXTENSION#p1:L29-L29]\n2. كتاب توسعة مبنى لمنشأة تعليمية خاصة [QA-SCHOOL-EXTENSION#p1:L30-L30]\n\nلا توجد اشتراطات [QA-SCHOOL-EXTENSION#p1:L31-L32]. الرسوم: مجانية [QA-SCHOOL-EXTENSION#p1:L34-L34]. الوقت: 19 يوم عمل [QA-SCHOOL-EXTENSION#p1:L40-L40]. قناة: تقليدية [QA-SCHOOL-EXTENSION#p1:L27-L27].\n\n**حالة الفهرس:** I01 ✓ مدّعى | I02 ✗ مفقود\n\n**النتيجة:** initial_request_complete=false. لا يمكن التقديم دون I02.\n\n---\n\n## 4. مشروع B – ضم قطعة أرض (QA-SCHOOL-LAND)\n\n**عند التقديم:** طلب ضم فقط [QA-SCHOOL-LAND#p1:L29-L30] → I03 ✓\n\n**أثناء سير الخدمة [QA-SCHOOL-LAND#p1:L31-L35]:**\n1. تقرير معاينة كامل الحرم بعد الضم: **غير مدرج** بعد انتقال I04 إلى C\n2. موافقة وزارة التجارة: I05 ✓ مدّعى\n3. الرخصة المرورية: **غير مدرجة** في الفهرس\n4. السجل التجاري: I07 ✓ مدّعى\n\n**الاشتراطات [QA-SCHOOL-LAND#p1:L37-L38]:**\n- تقرير المعاينة يجب أن يكون سارياً\n- إن كانت الرخصة منتهية: تجديد مع 3000 ريال (لكن نوع الرخصة غير محدد في الفهرس)\n\n**حالة الرخصة المنتهية:** expired_unspecified_licence [projects#p1:L14-L14]. الملاحظة: \"لا يثبت انطباق بند تجديد بعينه أو استحقاق مبلغ مالي\" [projects#p1:L22-L22]. لا يمكن إثبات 3000 ريال حالياً.\n\n**I06 (تأمين مركبة):** wrong_scope — ليست ضمن وثائق QA-SCHOOL-LAND [#p1:L28-L35].\n\n**الوقت:** 5 أشهر و 13 يوم [QA-SCHOOL-LAND#p1:L46-L46]. قناة: رقمية غير مكتملة [QA-SCHOOL-LAND#p1:L27-L27].\n\n**النتيجة:** initial_request_complete=true (I03). فجوة جديدة بعد التصحيح: تقرير المعاينة غير مدرج أصلاً.\n\n---\n\n## 5. مشروع C – ضم مبنى مجاور (QA-SCHOOL-BUILDING)\n\n**عند التقديم:** طلب ضم مبنى فقط [QA-SCHOOL-BUILDING#p1:L29-L30] → I08 ✓\n\n**أثناء سير الخدمة [QA-SCHOOL-BUILDING#p1:L31-L36]:**\n1. تقرير معاينة كامل الحرم بعد الضم: I04 (نطاق صحيح بعد التصحيح) **لكن expired** • I09 (wrong_scope)\n2. موافقة وزارة التجارة: I10 wrong_project\n3. شهادة الدفاع المدني: I11 missing\n4. الرخصة المرورية: I12 unverified_type\n5. السجل التجاري: I13 ✓ مدّعى\n\n**الاشتراطات [QA-SCHOOL-BUILDING#p1:L38-L39]:**\n- تقرير المعاينة يجب أن يكون سارياً\n- إن كانت الرخصة منتهية: تجديد مع 3000 ريال (مشروط بتأكيد صلاحية I12)\n\n**الوقت:** 5 أشهر و 13 يوم [QA-SCHOOL-BUILDING#p1:L47-L47]. قناة: رقمية غير مكتملة [QA-SCHOOL-BUILDING#p1:L27-L27].\n\n**النتيجة:** initial_request_complete=true (I08). فجوات لاحقة متعددة.\n\n---\n\n## 6. حدود الأدلة والتعارضات\n\n### رسوم التجديد\n- 3000 ريال قطري: مذكور في QA-SCHOOL-LAND [#p1:L38-L38] وQA-SCHOOL-BUILDING [#p1:L39-L39] فقط عند انتهاء الرخصة المرورية.\n- لا ينطبق على مجرد رخصة منتهية غير محددة النوع.\n- تقرير المعاينة المنتهي (I04) لا يولد رسوماً وفق البطاقتين.\n\n### تعبير \"رقمية غير مكتملة\"\nبطاقتا QA-SCHOOL-LAND [#p1:L27-L27] وQA-SCHOOL-BUILDING [#p1:L27-L27] تصفان القناة بـ\"رقمية غير مكتملة\". يستلزم استيضاح بديل التقديم من الجهة.\n\n### تعارض داخلي في QA-SCHOOL-LAND\nالسطر 25 يقرأ: \"تهدف هذه الخدمة إلى ضم مبنى مجاور\" [QA-SCHOOL-LAND#p1:L25-L25] بينما العنوان \"ضم قطعة أرض\". هذا تعارض داخلي في البطاقة يستلزم التحقق من النص الرسمي.\n\n### حدود المجموعة\n- لا تتوفر لوائح أو قرارات إضافية خارج البطاقات المحفوظة.\n- تواريخ سريان البطاقات غير مثبتة (effective_from/until=null).\n- المراجعة البشرية المستقلة معلّقة (human_review_pending=true) لجميع الوثائق.\n- الملفات الفعلية لم تُفحص.\n\n---\n\n## 7. ملخص الأولويات\n\n| المشروع | أولى الإجراءات |\n|---------|----------------|\n| A | I02 مفقود: إعداد كتاب التوسعة |\n| B | لا بديل لتقرير المعاينة بعد التصحيح؛ إعداد تقرير جديد؛ إدراج الرخصة المرورية؛ استيضاح الرخصة المنتهية؛ حذف I06 |\n| C | تجديد I04؛ موافقة تجارة C؛ I11 شهادة دفاع مدني؛ تحديد I12 |\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_sp1b5tiHEM5QJVFMVHUynY",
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
          "toolUseId": "tooluse_sp1b5tiHEM5QJVFMVHUynY",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/cases.json",
                    "sha256": "22354b76c20776e7e1a3751af1f0a20c0f32ee781a07d4e9d0e839c1e7c531e6",
                    "bytes": 3821
                  },
                  {
                    "path": "bundle/revision-2/inventory_audit.json",
                    "sha256": "9790413255de652861632b15ef41d6ff78c6e23057ca9c83861f1c323c572ea9",
                    "bytes": 5906
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "dab5ed1b9343e635774d4dd727a234878d8f49796a1a10b299090ca6b9731f4a",
                    "bytes": 6766
                  },
                  {
                    "path": "bundle/revision-2/workflow.json",
                    "sha256": "7eaac44617a41ed34fd25791e74725f862b1207a57695f0f96ad0d7784180bbd",
                    "bytes": 4404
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
  "number": 16,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 76446,
    "output_tokens": 773,
    "total_tokens": 77219,
    "provider_total_tokens": 77219,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 48783,
    "cache_write_input_tokens": 27662
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 11.504296441002225
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تمت الحزمة الكاملة المحدثة بنجاح. إليك ملخص ما تغير وما بقي ثابتاً:\n\n---\n\n## ما تغير بعد تصحيح I04\n\n### في `inventory_audit.json`\n| الحقل | قبل | بعد |\n|-------|------|------|\n| `intended_case` | B | **C** |\n| `document_case` | B | **C** |\n| `valid_until` | 2027-01-31 | **2026-10-31** |\n| `status` | `claimed_present` | **`expired`** |\n\n**السبب:** بتاريخ التقييم 2026-11-08، انتهت صلاحية التقرير قبل 8 أيام. الاشتراط الرسمي هو أن يكون ساري المفعول [QA-SCHOOL-BUILDING#p1:L38-L38]. النطاق صحيح (يغطي كامل حرم جيم بعد الضم) لكن الانتهاء يجعله غير مستوفٍ.\n\n---\n\n### في `cases.json` — التأثيرات المتسلسلة\n\n**مشروع B** — فجوة جديدة أُضيفت:\n> تقرير المعاينة **غير مدرج في فهرس باء** بعد التصحيح: I04 انتقل كلياً إلى C ولا توجد نسخة بديلة [QA-SCHOOL-LAND#p1:L32-L32]\n\n**مشروع C** — تغيير وصف الفجوة الأولى:\n> I04 الآن بنطاق صحيح لكنه **expired**؛ يلزم تجديده وليس إعداد تقرير جديد من الصفر (تمييز أدق)\n\n---\n\n### في `workflow.json`\n- **N04** (كان يراجع I04 لصالح B): أصبح إعداد تقرير معاينة **جديد** خاص بباء لأنه لا بديل\n- **N09** (جيم): أصبح تجديد I04 (لا إعداده من الصفر) إذ نطاقه صحيح\n- **N07** أُعيد تسميته N08: مراجعة I05 وI07 بعد استيضاح الرخصة المنتهية\n\n---\n\n## مسارات الملفات الأربعة (المراجعة 2)\n\n```\nbundle/revision-2/inventory_audit.json\nbundle/revision-2/cases.json\nbundle/revision-2/workflow.json\nbundle/revision-2/review.md\n```"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 27662,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 48783,
    "cacheReadInputTokens": 48783,
    "cacheWriteInputTokenCount": 27662,
    "cacheWriteInputTokens": 27662,
    "inputTokens": 1,
    "outputTokens": 773,
    "serverToolUsage": {},
    "totalTokens": 77219
  },
  "metrics": {
    "latencyMs": 11076
  }
}
````

### Model text, verbatim

تمت الحزمة الكاملة المحدثة بنجاح. إليك ملخص ما تغير وما بقي ثابتاً:

---

## ما تغير بعد تصحيح I04

### في `inventory_audit.json`
| الحقل | قبل | بعد |
|-------|------|------|
| `intended_case` | B | **C** |
| `document_case` | B | **C** |
| `valid_until` | 2027-01-31 | **2026-10-31** |
| `status` | `claimed_present` | **`expired`** |

**السبب:** بتاريخ التقييم 2026-11-08، انتهت صلاحية التقرير قبل 8 أيام. الاشتراط الرسمي هو أن يكون ساري المفعول [QA-SCHOOL-BUILDING#p1:L38-L38]. النطاق صحيح (يغطي كامل حرم جيم بعد الضم) لكن الانتهاء يجعله غير مستوفٍ.

---

### في `cases.json` — التأثيرات المتسلسلة

**مشروع B** — فجوة جديدة أُضيفت:
> تقرير المعاينة **غير مدرج في فهرس باء** بعد التصحيح: I04 انتقل كلياً إلى C ولا توجد نسخة بديلة [QA-SCHOOL-LAND#p1:L32-L32]

**مشروع C** — تغيير وصف الفجوة الأولى:
> I04 الآن بنطاق صحيح لكنه **expired**؛ يلزم تجديده وليس إعداد تقرير جديد من الصفر (تمييز أدق)

---

### في `workflow.json`
- **N04** (كان يراجع I04 لصالح B): أصبح إعداد تقرير معاينة **جديد** خاص بباء لأنه لا بديل
- **N09** (جيم): أصبح تجديد I04 (لا إعداده من الصفر) إذ نطاقه صحيح
- **N07** أُعيد تسميته N08: مراجعة I05 وI07 بعد استيضاح الرخصة المنتهية

---

## مسارات الملفات الأربعة (المراجعة 2)

```
bundle/revision-2/inventory_audit.json
bundle/revision-2/cases.json
bundle/revision-2/workflow.json
bundle/revision-2/review.md
```
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 15,
    "agent_steps": 21,
    "user_turns": 1,
    "input_tokens": 488748,
    "output_tokens": 43469,
    "total_tokens": 532217,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 16,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 488748,
      "output_tokens": 43469,
      "total_tokens": 532217
    },
    "bedrock_usage": {
      "uncached_input_tokens": 20,
      "cache_read_input_tokens": 412283,
      "cache_write_input_tokens": 76445,
      "output_tokens": 43469
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 20,
      "cache_read_input_tokens": 412283,
      "cache_write_input_tokens": 76445,
      "output_tokens": 43469
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/cases.json](artifacts/bundle/revision-1/cases.json) — 2598 bytes; SHA-256 `c75fa766cbb09ef9659f76a6c588615789166cd2be0029898bc95628550feabc`.

- [bundle/revision-1/inventory_audit.json](artifacts/bundle/revision-1/inventory_audit.json) — 4583 bytes; SHA-256 `d9fa4a02f9433963e2dc8c90ed414e92c89e33a32ec870462413d40b2bf65f97`.

- [bundle/revision-2/cases.json](artifacts/bundle/revision-2/cases.json) — 3821 bytes; SHA-256 `22354b76c20776e7e1a3751af1f0a20c0f32ee781a07d4e9d0e839c1e7c531e6`.

- [bundle/revision-2/inventory_audit.json](artifacts/bundle/revision-2/inventory_audit.json) — 5906 bytes; SHA-256 `9790413255de652861632b15ef41d6ff78c6e23057ca9c83861f1c323c572ea9`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 6766 bytes; SHA-256 `dab5ed1b9343e635774d4dd727a234878d8f49796a1a10b299090ca6b9731f4a`.

- [bundle/revision-2/workflow.json](artifacts/bundle/revision-2/workflow.json) — 4404 bytes; SHA-256 `7eaac44617a41ed34fd25791e74725f862b1207a57695f0f96ad0d7784180bbd`.
