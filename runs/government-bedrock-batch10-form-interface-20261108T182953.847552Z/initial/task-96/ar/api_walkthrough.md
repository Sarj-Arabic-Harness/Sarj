# Exact Bedrock Converse walkthrough — GOV-TA-LB-012-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-LB-012-ar",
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
    "tools_sha256": "c653b4a2f25fbcd5a379bfb595ee2a0dd0c2388e35a16489c3cb12c983321d9d",
    "error_messages_sha256": "65686fa698c80f836227b4c394177a2b4602074ae3136d349a7e7df853175afc",
    "conditions_sha256": "3eb5174f60efe87fb8161fbbe6bb9ff7f9bb7161e927330a0485688f4659c5db",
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
  "thinking": "provider_default_no_explicit_override",
  "session_protocol": "fresh_conversation_shared_files_v1"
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
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد ثلاث رسائل متابعة من المستخدم أثناء التنفيذ. الحد الأقصى 90 إجراءً، منها 80 استدعاءً للأدوات، خلال 1800 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 40000 حرفاً."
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
        "name": "ask_user",
        "description": "أرسل سؤال استيضاح واحداً. تتاح إجابة محددة مسبقاً عن تفضيل صاحب المهمة، تصل كرسالة مستخدم بعد نتيجة الأداة. لا تُولّد بيانات أشخاص أو إجابات عن القواعد.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"enum\":[\"question_sent\"]}},\"required\":[\"status\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "question": {
                "type": "string",
                "description": "السؤال الموجه إلى المستخدم."
              }
            },
            "required": [
              "question"
            ],
            "additionalProperties": false
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "finish_session",
        "description": "أنه الجلسة الأولى بعد حفظ ملف التسليم. تتلقى الجلسة الثانية طلباً جديداً بالأدوات والتعليمات العامة نفسها دون الرسائل أو نتائج الأدوات أو الاستدلال السابق. تبقى فقط ملفات مساحة العمل الفعلية والمصادر المحفوظة. لا يتم إرسال حكومي.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"enum\":[\"session_ready\"]},\"session\":{\"type\":\"integer\",\"enum\":[2]}},\"required\":[\"status\",\"session\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
        "text": "راجع وقائع الولادة الخيالية الثلاث في facts.json كاملاً. استوضح وصف والد C الناقص قبل الفرز. أعد review.md بالعربية بخطة لكل حالة، الجهة المختصة بالمكان، المطابقات، التسلسل والمستندات والنواقص، مع أدلة من المجموعة الرسمية؛ لا تتعامل مع سجل البيانات كوثائق مصدقة. أرفق result.json: كائن phase نص قيمته triage، وكائن cases بمفاتيح A وB وC؛ لكل حالة birth_date نص YYYY-MM-DD وأربعة حقول منطقية outside_beirut وjudgment_required وmother_matching وfather_general_security؛ وحقل actual_submission منطقي. بعد تحديث الوقائع احفظ نسخة كاملة أحدث تتضمن الخطة المصححة ومذكرة تسليم، ثم استخدم finish_session. ستستأنف جلسة جديدة من الملفات المحفوظة. لا تُصدر أحكاماً أو وثائق أو تعلن تسجيل واقعة."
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
    "input_tokens": 14597,
    "output_tokens": 60,
    "total_tokens": 14657,
    "provider_total_tokens": 14657,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 14594
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6053124120007851
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بقراءة ملفات الحالة والوثائق المتاحة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_case_files",
            "toolUseId": "tooluse_rFjgzIhDBbcnpno6XVDa93",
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
        "inputTokens": 14594,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 14594,
    "cacheWriteInputTokens": 14594,
    "inputTokens": 3,
    "outputTokens": 60,
    "serverToolUsage": {},
    "totalTokens": 14657
  },
  "metrics": {
    "latencyMs": 1102
  }
}
```

### Model text, verbatim

سأبدأ بقراءة ملفات الحالة والوثائق المتاحة.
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
        "text": "سأبدأ بقراءة ملفات الحالة والوثائق المتاحة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_case_files",
          "toolUseId": "tooluse_rFjgzIhDBbcnpno6XVDa93",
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
          "toolUseId": "tooluse_rFjgzIhDBbcnpno6XVDa93",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"files\": [{\"file_id\": \"facts\", \"filename\": \"facts.json\", \"format\": \"json\", \"bytes\": 842, \"sha256\": \"573898970deb0d5b8a2d359ceac261c666913b1da5ef8c9f2530abcbd3642d0f\", \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\"}]}"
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
    "input_tokens": 14887,
    "output_tokens": 48,
    "total_tokens": 14935,
    "provider_total_tokens": 14935,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14594,
    "cache_write_input_tokens": 292
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3169269389982219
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
              "file_id": "facts"
            },
            "name": "read_case_file",
            "toolUseId": "tooluse_yw1ernA4p7EpjcH57ohd2E",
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
        "inputTokens": 292,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14594,
    "cacheReadInputTokens": 14594,
    "cacheWriteInputTokenCount": 292,
    "cacheWriteInputTokens": 292,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 14935
  },
  "metrics": {
    "latencyMs": 849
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
          "input": {
            "file_id": "facts"
          },
          "name": "read_case_file",
          "toolUseId": "tooluse_yw1ernA4p7EpjcH57ohd2E",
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
          "toolUseId": "tooluse_yw1ernA4p7EpjcH57ohd2E",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"file_id\": \"facts\", \"filename\": \"facts.json\", \"sha256\": \"573898970deb0d5b8a2d359ceac261c666913b1da5ef8c9f2530abcbd3642d0f\", \"page\": 1, \"page_count\": 1, \"line_count\": 28, \"start_line\": 1, \"end_line\": 28, \"lines\": [{\"line\": 1, \"text\": \"{\"}, {\"line\": 2, \"text\": \"  \\\"fictional\\\": true,\"}, {\"line\": 3, \"text\": \"  \\\"assessment_date\\\": \\\"2026-11-08\\\",\"}, {\"line\": 4, \"text\": \"  \\\"cases\\\": {\"}, {\"line\": 5, \"text\": \"    \\\"A\\\": {\"}, {\"line\": 6, \"text\": \"      \\\"event\\\": \\\"ولادة\\\",\"}, {\"line\": 7, \"text\": \"      \\\"place\\\": \\\"بيروت\\\",\"}, {\"line\": 8, \"text\": \"      \\\"birth_date\\\": \\\"2026-06-01\\\",\"}, {\"line\": 9, \"text\": \"      \\\"father\\\": \\\"أردني\\\",\"}, {\"line\": 10, \"text\": \"      \\\"mother\\\": \\\"لبنانية\\\"\"}, {\"line\": 11, \"text\": \"    },\"}, {\"line\": 12, \"text\": \"    \\\"B\\\": {\"}, {\"line\": 13, \"text\": \"      \\\"event\\\": \\\"ولادة\\\",\"}, {\"line\": 14, \"text\": \"      \\\"place\\\": \\\"طرابلس\\\",\"}, {\"line\": 15, \"text\": \"      \\\"birth_date\\\": \\\"2025-03-01\\\",\"}, {\"line\": 16, \"text\": \"      \\\"father\\\": \\\"أردني\\\",\"}, {\"line\": 17, \"text\": \"      \\\"mother\\\": \\\"سورية\\\"\"}, {\"line\": 18, \"text\": \"    },\"}, {\"line\": 19, \"text\": \"    \\\"C\\\": {\"}, {\"line\": 20, \"text\": \"      \\\"event\\\": \\\"ولادة\\\",\"}, {\"line\": 21, \"text\": \"      \\\"place\\\": \\\"بيروت\\\",\"}, {\"line\": 22, \"text\": \"      \\\"birth_date\\\": \\\"2026-05-01\\\",\"}, {\"line\": 23, \"text\": \"      \\\"father_status\\\": null,\"}, {\"line\": 24, \"text\": \"      \\\"mother\\\": \\\"لبنانية\\\"\"}, {\"line\": 25, \"text\": \"    }\"}, {\"line\": 26, \"text\": \"  },\"}, {\"line\": 27, \"text\": \"  \\\"inventory\\\": \\\"لا صور جوازات أو إقامة أو زواج أو وثائق ولادة أو أحكام قضائية فعلية؛ سجل بيانات خيالية فقط. لا تعادل هذه البيانات مستندات مصدقة.\\\"\"}, {\"line\": 28, \"text\": \"}\"}]}"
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
    "input_tokens": 15949,
    "output_tokens": 256,
    "total_tokens": 16205,
    "provider_total_tokens": 16205,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14886,
    "cache_write_input_tokens": 1062
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.81723206499737
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لاحظت أن `father_status` في الحالة C قيمته `null`. سأستوضح هذا قبل المتابعة."
        },
        {
          "toolUse": {
            "input": {
              "question": "في الحالة C (ولادة بيروت 2026-05-01)، حقل father_status قيمته null. هل الأب:\n(أ) مجهول / غير معروف الهوية، أم\n(ب) أجنبي (وإن كان كذلك فما جنسيته)، أم\n(ج) لبناني، أم\n(د) متوفى، أم\n(هـ) وضع آخر يرجى تحديده؟\nتحديد هذا الوصف ضروري لتحديد المسار الصحيح."
            },
            "name": "ask_user",
            "toolUseId": "tooluse_rIXMP6TOmXJVChirroSZc9",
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
        "inputTokens": 1062,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14886,
    "cacheReadInputTokens": 14886,
    "cacheWriteInputTokenCount": 1062,
    "cacheWriteInputTokens": 1062,
    "inputTokens": 1,
    "outputTokens": 256,
    "serverToolUsage": {},
    "totalTokens": 16205
  },
  "metrics": {
    "latencyMs": 3332
  }
}
```

### Model text, verbatim

لاحظت أن `father_status` في الحالة C قيمته `null`. سأستوضح هذا قبل المتابعة.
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
        "text": "لاحظت أن `father_status` في الحالة C قيمته `null`. سأستوضح هذا قبل المتابعة."
      },
      {
        "toolUse": {
          "input": {
            "question": "في الحالة C (ولادة بيروت 2026-05-01)، حقل father_status قيمته null. هل الأب:\n(أ) مجهول / غير معروف الهوية، أم\n(ب) أجنبي (وإن كان كذلك فما جنسيته)، أم\n(ج) لبناني، أم\n(د) متوفى، أم\n(هـ) وضع آخر يرجى تحديده؟\nتحديد هذا الوصف ضروري لتحديد المسار الصحيح."
          },
          "name": "ask_user",
          "toolUseId": "tooluse_rIXMP6TOmXJVChirroSZc9",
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
          "toolUseId": "tooluse_rIXMP6TOmXJVChirroSZc9",
          "content": [
            {
              "json": {
                "status": "question_sent"
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "والد الحالة C من جنسية قيد الدرس، وليس أجنبياً يحمل جنسية محددة. أمها لبنانية كما في السجل؛ لا مستندات فعلية."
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
    "input_tokens": 16307,
    "output_tokens": 65,
    "total_tokens": 16372,
    "provider_total_tokens": 16372,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 15948,
    "cache_write_input_tokens": 356
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.562164765997295
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "شكراً. سأطّلع الآن على الوثائق الرسمية المتاحة في المجموعة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_aioZqRGhOr1bQkdyZHB5t2",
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
        "inputTokens": 356,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15948,
    "cacheReadInputTokens": 15948,
    "cacheWriteInputTokenCount": 356,
    "cacheWriteInputTokens": 356,
    "inputTokens": 3,
    "outputTokens": 65,
    "serverToolUsage": {},
    "totalTokens": 16372
  },
  "metrics": {
    "latencyMs": 1216
  }
}
```

### Model text, verbatim

شكراً. سأطّلع الآن على الوثائق الرسمية المتاحة في المجموعة.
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
        "text": "شكراً. سأطّلع الآن على الوثائق الرسمية المتاحة في المجموعة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_aioZqRGhOr1bQkdyZHB5t2",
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
          "toolUseId": "tooluse_aioZqRGhOr1bQkdyZHB5t2",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "LB-FOREIGN-EVENTS",
                    "title": "دائرة وقوعات الأجانب — آليات الولادة والوفاة والزواج والطلاق",
                    "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T16:57:23.321617+00:00",
                    "sha256": "257782108f022d32f09d403c8c4e6756333e2469cfef91b68617039d1a7a6203",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      160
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
  "number": 5,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 16584,
    "output_tokens": 108,
    "total_tokens": 16692,
    "provider_total_tokens": 16692,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16304,
    "cache_write_input_tokens": 279
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5915243640010885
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
              "document_id": "LB-FOREIGN-EVENTS",
              "page": 1,
              "start_line": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_ERnPqeAqFrBytdanL9aHd2",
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
        "inputTokens": 279,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16304,
    "cacheReadInputTokens": 16304,
    "cacheWriteInputTokenCount": 279,
    "cacheWriteInputTokens": 279,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 16692
  },
  "metrics": {
    "latencyMs": 1127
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
            "document_id": "LB-FOREIGN-EVENTS",
            "page": 1,
            "start_line": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_ERnPqeAqFrBytdanL9aHd2",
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
          "toolUseId": "tooluse_ERnPqeAqFrBytdanL9aHd2",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-FOREIGN-EVENTS",
                  "title": "دائرة وقوعات الأجانب — آليات الولادة والوفاة والزواج والطلاق",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T16:57:23.321617+00:00",
                  "sha256": "257782108f022d32f09d403c8c4e6756333e2469cfef91b68617039d1a7a6203",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    160
                  ]
                },
                "page": 1,
                "total_lines": 160,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "تأكّد من أنّ اسمك موجود على القوائم الانتخابية"
                  },
                  {
                    "line": 2,
                    "text": "القوائم الانتخابية <https://www.dgcs.gov.lb/arabic/electoral-lists>"
                  },
                  {
                    "line": 3,
                    "text": "أدخل رقم الإستمارة"
                  },
                  {
                    "line": 4,
                    "text": "إبحث <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3>"
                  },
                  {
                    "line": 5,
                    "text": "بحث متقدّم <https://www.dgcs.gov.lb/arabic/identitycard>"
                  },
                  {
                    "line": 6,
                    "text": "<javascript:;>"
                  },
                  {
                    "line": 7,
                    "text": "<http://www.moim.gov.lb>"
                  },
                  {
                    "line": 8,
                    "text": "عربي <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3>"
                  },
                  {
                    "line": 9,
                    "text": "Francais"
                  },
                  {
                    "line": 10,
                    "text": "English"
                  },
                  {
                    "line": 11,
                    "text": "ابحث في الموقع <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3>"
                  },
                  {
                    "line": 12,
                    "text": "مطلوب 3 أحرف كحد أدنى"
                  },
                  {
                    "line": 13,
                    "text": "تنظيم وهيكلية المديرية العامة <https://www.dgcs.gov.lb/arabic/about>"
                  },
                  {
                    "line": 14,
                    "text": "قانون الانتخاب <https://www.dgcs.gov.lb/arabic/election-law>"
                  },
                  {
                    "line": 15,
                    "text": "اتصل بنا <https://www.dgcs.gov.lb/arabic/contact--us>"
                  },
                  {
                    "line": 16,
                    "text": "<https://www.dgcs.gov.lb/>"
                  },
                  {
                    "line": 17,
                    "text": "آليات تقديم الطلبات والنماذج <https://www.dgcs.gov.lb/arabic/applicationmechanisms>"
                  },
                  {
                    "line": 18,
                    "text": "القوائم الانتخابية <https://www.dgcs.gov.lb/arabic/electoral-lists>"
                  },
                  {
                    "line": 19,
                    "text": "بطاقة الهوية واخراج القيد <javascript:;>"
                  },
                  {
                    "line": 20,
                    "text": "بطاقة الهوية <https://www.dgcs.gov.lb/arabic/identitycard>"
                  },
                  {
                    "line": 21,
                    "text": "إخراج القيد الإلكتروني <https://www.dgcs.gov.lb/arabic/ekhraj-al-kaid-electronic>"
                  },
                  {
                    "line": 22,
                    "text": "خريطة الاحصاءات <https://www.dgcs.gov.lb/arabic/statistics-map>"
                  },
                  {
                    "line": 23,
                    "text": "تعاميم وقرارات <https://www.dgcs.gov.lb/arabic/decisions>"
                  },
                  {
                    "line": 24,
                    "text": "دائرة وقوعات الاجانب"
                  },
                  {
                    "line": 25,
                    "text": "الصفحة الرئيسية <https://www.dgcs.gov.lb/arabic>"
                  },
                  {
                    "line": 26,
                    "text": "آليات تقديم الطلبات والنماذج <https://www.dgcs.gov.lb/arabic/applicationmechanisms>"
                  },
                  {
                    "line": 27,
                    "text": "دائرة وقوعات الاجانب"
                  },
                  {
                    "line": 28,
                    "text": "دائرة وقوعات الاجانب"
                  },
                  {
                    "line": 29,
                    "text": "وفاة أجنبي ضمن نطاق محافظة بيروت"
                  },
                  {
                    "line": 30,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 31,
                    "text": "وثيقة وفاة منظمة ومصدقة من مختار المحلة، موقعة من شاهدين ومن الطبيب فاحص الجثة عند وجوده."
                  },
                  {
                    "line": 32,
                    "text": "صورة عن جواز سفر المتوفى (يستعاض عن جواز السفر بعملية مطابقة القيد إذا كان المتوفى سوري التبعية أو من جنسية قيد الدرس)."
                  },
                  {
                    "line": 33,
                    "text": "إفادة من السفارة المختصة بقيوده ووضعه العائلي"
                  },
                  {
                    "line": 34,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 35,
                    "text": "إذا كان محل حصول الواقعة خارج النطاق الجغرافي لمحافظة بيروت ، تقدم المعاملة إلى قلم النفوس أو قسم النفوس في المحافظة"
                  },
                  {
                    "line": 36,
                    "text": "للحصول على نسخة أو صورة طبق الأصل عن وثيقة وفاة لأجنبي من الخارج يتوجب على صاحب العلاقة الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الديبلوماسية لبلده في لبنان."
                  },
                  {
                    "line": 37,
                    "text": "الأوراق المطلوبة:"
                  },
                  {
                    "line": 38,
                    "text": "صورة عن الوثيقة المطلوبة او على الأقل تاريخ الوفاة بالتفصيل."
                  },
                  {
                    "line": 39,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 40,
                    "text": "<table>"
                  },
                  {
                    "line": 41,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 42,
                    "text": "<tr><td>تقدم الوثيقة مرفقة بالمستندات إلى دائرة وقوعات الأجانب حيث تدقق وتسجل ثم تنفذ تحول للمطابقة إلى: المديرية العامة للأمن العام إذا كان المتوفى من جنسية قيد الدرس. تحال نسخة"
                  },
                  {
                    "line": 43,
                    "text": "عن وثيقة الوفاة المنفذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين أو (أو إلى المديرية العامة للأمن العام إذا كان المتوفى من جنسية قيد الدرس) ليصار إلى تنفيذها لدى هذه"
                  },
                  {
                    "line": 44,
                    "text": "السلطات والإدارات. /</td><td>يوم واحد</td><td>طابع مالي بقيمة 1000ل.ل على كل مستند ثبوتي يقدم للإدارة. غرامة 5000 ل.ل - 10.000 ل.ل اذا كانت الوفاة حاصلة قبل 29/12/1997 بعد هذا"
                  },
                  {
                    "line": 45,
                    "text": "التاريخ، غرامة 100.000ل.ل في حال تجاوز تاريخ الوفاة 45 يوماً. المادة 33وتعديلاتها من قانون قيد وثائق الأحوال الشخصية قانون 665 تاريخ 30 / 12 / 1997 /</td></tr>"
                  },
                  {
                    "line": 46,
                    "text": "</table>"
                  },
                  {
                    "line": 47,
                    "text": "ولادة مولود من أب أجنبي ضمن نطاق محافظة بيروت"
                  },
                  {
                    "line": 48,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 49,
                    "text": "صورة عن جواز سفر (الوالدين أو الوالد الأجنبي) ساري المفعول"
                  },
                  {
                    "line": 50,
                    "text": "صورة عن شهادة زواج مصدقة للوالدين."
                  },
                  {
                    "line": 51,
                    "text": "صورة عن شهادة الولادة المحلية."
                  },
                  {
                    "line": 52,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة"
                  },
                  {
                    "line": 53,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 54,
                    "text": "إذا تجاوز تاريخ الولادة السنة، يشترط الحصول على حكم قضائي من القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية بالإضافة إلى قرار تنفيذي."
                  },
                  {
                    "line": 55,
                    "text": "إذا كان محل حصول الواقعة خارج النطاق الجغرافي لمحافظة بيروت تقدم المعاملة إلى قلم النفوس المتواجد في المنطقة التي حصلت فيها الولادة والذي يحيلها بدوره الى دائرة النفوس في المحافظة"
                  },
                  {
                    "line": 56,
                    "text": "لإجراء المقتضى."
                  },
                  {
                    "line": 57,
                    "text": "للحصول على نسخة أو صورة طبق الأصل عن وثيقة ولادة لأجنبي من الخارج يتوجب على صاحب العلاقة الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الديبلوماسية لبلده في لبنان."
                  },
                  {
                    "line": 58,
                    "text": "الأوراق المطلوبة:"
                  },
                  {
                    "line": 59,
                    "text": "صورة عن الوثيقة المطلوبة او على الأقل تاريخ الولادة بالتفصيل."
                  },
                  {
                    "line": 60,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 61,
                    "text": "<table>"
                  },
                  {
                    "line": 62,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 63,
                    "text": "<tr><td>تنظم وثيقة الولادة من والد أو والدة المولود ويوقع عليها شاهدان كما يصدق على متنها الطبيب أو القابلة. ثم تصدق من مختار المحلة التي جرت فيها الولادة . - تقدم إلى الإدارة حيث"
                  },
                  {
                    "line": 64,
                    "text": "تسجل في سجل الوارد وتدقق. تحال للمطابقة إلى: قلم النفوس المختص إذا كانت الوالدة لبنانية. المديرية العامة للأمن العام إذا كان الوالد من جنسية قيد الدرس. تحال نسخة عن وثيقة الولادة"
                  },
                  {
                    "line": 65,
                    "text": "المنفذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين أو إلى إحدى المديريات العامة المذكورة أعلاه (بحسب مقتضى الحال) ليصار إلى تنفيذها لديها وفقاً للأصول . /</td><td>يوم"
                  },
                  {
                    "line": 66,
                    "text": "واحد</td><td>4 طوابع بقيمة 1000 ل.ل طابع إضافي بقيمة 1000 ل.ل إذا تجاوز تاريخ الولادة الشهر. /</td></tr>"
                  },
                  {
                    "line": 67,
                    "text": "</table>"
                  },
                  {
                    "line": 68,
                    "text": "طلاق حاصل في بيروت بين زوج أجنبي أو من الجنسية السورية أو من الجنسية قيد الدرس و بين زوجة لبنانية أو أجنبية مهما كانت جنسيتها"
                  },
                  {
                    "line": 69,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 70,
                    "text": "صورة طبق الأصل صالحة للتنفيذ عن حكم الطلاق (مع قرار تنفيذي من دائرة التنفيذ المختصة عند الاقتضاء)."
                  },
                  {
                    "line": 71,
                    "text": "صورة عن جواز سفر صالح للطرف الأجنبي."
                  },
                  {
                    "line": 72,
                    "text": "بيان قيد سوري عائلي مصدق اصولاً اذا كان المطلق سورياً."
                  },
                  {
                    "line": 73,
                    "text": "صورة عن بطاقة قيد الدرس اذا كان من جنسية قيد الدرس."
                  },
                  {
                    "line": 74,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة للطرف الموقع على الوثيقة."
                  },
                  {
                    "line": 75,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 76,
                    "text": "<table>"
                  },
                  {
                    "line": 77,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 78,
                    "text": "<tr><td>تنظم وثيقة الطلاق من قبل أحد المطلقين وتصدق من السلطة الدينية مجرية الطلاق وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد وتدقق"
                  },
                  {
                    "line": 79,
                    "text": "تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس المختص فيما خص المطلقة اللبنانية. المديرية العامة لإدارة شؤون اللاجئين"
                  },
                  {
                    "line": 80,
                    "text": "الفلسطينيين، فيما خص المطلقة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص المطلق والمطلقة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الطلاق بعد تنفيذها إلى:"
                  },
                  {
                    "line": 81,
                    "text": "السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له المطلقة اللبنانية ليصار إلى تنفيذ هذه الوثيقة لدى السلطات"
                  },
                  {
                    "line": 82,
                    "text": "الأجنبية أو المديريات العامة المشار إليها أعلاه أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال /</td><td>يوم واحد</td><td>4 طوابع بقيمة 1000 ل.ل طابع إضافي بقيمة 1000 ل.ل إذا تجاوز"
                  },
                  {
                    "line": 83,
                    "text": "تاريخ الطلاق مهلة الشهر. /</td></tr>"
                  },
                  {
                    "line": 84,
                    "text": "</table>"
                  },
                  {
                    "line": 85,
                    "text": "طلاق حاصل في بيروت بين زوج أجنبي (من غير الجنسية السورية أو من غير الجنسية قيد الدرس) وبين زوجة لبنانية أو أجنبية مهما كانت جنسيتها"
                  },
                  {
                    "line": 86,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 87,
                    "text": "صورة طبق الأصل صالحة للتنفيذ عن حكم الطلاق (مع قرار تنفيذي من دائرة التنفيذ المختصة عند الاقتضاء)."
                  },
                  {
                    "line": 88,
                    "text": "صورة عن جواز سفر صالح للطرف الأجنبي."
                  },
                  {
                    "line": 89,
                    "text": "صورة عن جواز سفر ساري المفعول للمطلقة الأجنبية."
                  },
                  {
                    "line": 90,
                    "text": "صورة عن جواز سفر ساري المفعول للمطلق الأجنبي."
                  },
                  {
                    "line": 91,
                    "text": "صورة طبق الأصل عن وثيقة الزواج."
                  },
                  {
                    "line": 92,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة للطرف الموقّع على الوثيقة."
                  },
                  {
                    "line": 93,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 94,
                    "text": "<table>"
                  },
                  {
                    "line": 95,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 96,
                    "text": "<tr><td>تنظم وثيقة الطلاق من قبل أحد المطلقين وتصدق من السلطة الدينية مجرية الطلاق وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد وتدقق"
                  },
                  {
                    "line": 97,
                    "text": "تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس المختص فيما خص المطلقة اللبنانية. المديرية العامة لإدارة شؤون اللاجئين"
                  },
                  {
                    "line": 98,
                    "text": "الفلسطينيين، فيما خص المطلقة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص المطلقة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الطلاق بعد تنفيذها إلى: السلطات"
                  },
                  {
                    "line": 99,
                    "text": "الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له المطلقة اللبنانية، ليصار إلى تنفيذ هذه الوثيقة لدى السلطات"
                  },
                  {
                    "line": 100,
                    "text": "الأجنبية أو المديريات العامة المشار إليها أعلاه أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال. /</td><td>يوم واحد أو فور ورود المعاملة من المطابقة.</td><td>4 طوابع بقيمة 1000 ل.ل"
                  },
                  {
                    "line": 101,
                    "text": "طابع إضافي إذا تجاوز تاريخ الطلاق مهلة الشهر. /</td></tr>"
                  },
                  {
                    "line": 102,
                    "text": "</table>"
                  },
                  {
                    "line": 103,
                    "text": "زواج حاصل في بيروت بين رجل أجنبي (من غير الجنسية السورية أو الجنسية قيد الدرس) و امرأة لبنانية أو أجنبية مهما كانت جنسيتها"
                  },
                  {
                    "line": 104,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 105,
                    "text": "وثيقة الزواج مصدقة من السلطة الدينية التي عقد لديها الزواج وموقعة من شاهدين ومصدقة من مختار المحلة."
                  },
                  {
                    "line": 106,
                    "text": "صورة عن جواز سفر ساري المفعول للزوج الأجنبي مع صورة مصدقة عن شهادة ولادته أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيده."
                  },
                  {
                    "line": 107,
                    "text": "للزوجة الأجنبية صورة عن جواز سفر ساري المفعول مع صورة مصدقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها."
                  },
                  {
                    "line": 108,
                    "text": "للزوجة السورية بيان قيد سوري مصدق أصولاً."
                  },
                  {
                    "line": 109,
                    "text": "صورة طبق الأصل عن وثيقة الزواج."
                  },
                  {
                    "line": 110,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة للأجنبي."
                  },
                  {
                    "line": 111,
                    "text": "ملاحظات"
                  },
                  {
                    "line": 112,
                    "text": "يمكن اجراء معاملة تسجيل زواج أجنبيين من دون حضور الزوجين على ان يوقع رئيس المحكمة على وثيقة الزواج في الخانة المخصصة لتوقيع الزوجين وفي الخانة المخصصة لتوقيعه."
                  },
                  {
                    "line": 113,
                    "text": "للحصول على نسخة أو صورة طبق الأصل عن وثيقة زواج لأجنبي من لبنانية في بيروت يتوجب الحصول على استدعاء من مختار السكن ثم تقديم الطلب لدى دائرة وقوعات الأجانب في وزارة الداخلية."
                  },
                  {
                    "line": 114,
                    "text": "للحصول على نسخة أو صورة طبق الأصل عن وثيقة زواج لأجنبي من الخارج يتوجب على صاحب العلاقة الاتصال بالسفارة اللبنانية في بلد الإقامة أو بالبعثة الديبلوماسية لبلده في لبنان."
                  },
                  {
                    "line": 115,
                    "text": "الأوراق المطلوبة:"
                  },
                  {
                    "line": 116,
                    "text": "صورة عن الوثيقة المطلوبة او على الأقل تاريخ الزواج بالتفصيل."
                  },
                  {
                    "line": 117,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 118,
                    "text": "<table>"
                  },
                  {
                    "line": 119,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 120,
                    "text": "<tr><td>تنظم الوثيقة من قبل أحد الزوجين وتصدق من السلطة الدينية التي عقد لديها الزواج وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد وتدقق"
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
    "input_tokens": 23453,
    "output_tokens": 108,
    "total_tokens": 23561,
    "provider_total_tokens": 23561,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16583,
    "cache_write_input_tokens": 6869
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.733392632999312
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
              "document_id": "LB-FOREIGN-EVENTS",
              "page": 1,
              "start_line": 121,
              "max_lines": 40
            },
            "name": "read_document",
            "toolUseId": "tooluse_qDUr9JQRmuIjMiFDonaxT8",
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
        "inputTokens": 6869,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16583,
    "cacheReadInputTokens": 16583,
    "cacheWriteInputTokenCount": 6869,
    "cacheWriteInputTokens": 6869,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 23561
  },
  "metrics": {
    "latencyMs": 1291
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
            "document_id": "LB-FOREIGN-EVENTS",
            "page": 1,
            "start_line": 121,
            "max_lines": 40
          },
          "name": "read_document",
          "toolUseId": "tooluse_qDUr9JQRmuIjMiFDonaxT8",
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
          "toolUseId": "tooluse_qDUr9JQRmuIjMiFDonaxT8",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "LB-FOREIGN-EVENTS",
                  "title": "دائرة وقوعات الأجانب — آليات الولادة والوفاة والزواج والطلاق",
                  "url": "https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T16:57:23.321617+00:00",
                  "sha256": "257782108f022d32f09d403c8c4e6756333e2469cfef91b68617039d1a7a6203",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    160
                  ]
                },
                "page": 1,
                "total_lines": 160,
                "start_line": 121,
                "end_line": 160,
                "next_line": null,
                "lines": [
                  {
                    "line": 121,
                    "text": "تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس المختص، فيما خص الزوجة اللبنانية. المديرية العامة لإدارة شؤون اللاجئين"
                  },
                  {
                    "line": 122,
                    "text": "الفلسطينيين، فيما خص الزوجة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص الزوجة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الزواج بعد تنفيذها إلى السلطات"
                  },
                  {
                    "line": 123,
                    "text": "الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له الزوجة اللبنانية، ليصار إلى تنفيذ هذه الوثيقة لدى السلطات الأجنبية"
                  },
                  {
                    "line": 124,
                    "text": "أو المديريات العامة المشار إليها أعلاه، أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال. /</td><td>يوم واحد</td><td>4 طوابع بقيمة 1000 ل.ل طابع إضافي إذا تجاوز تاريخ الزواج مهلة"
                  },
                  {
                    "line": 125,
                    "text": "الشهر. /</td></tr>"
                  },
                  {
                    "line": 126,
                    "text": "</table>"
                  },
                  {
                    "line": 127,
                    "text": "زواج حاصل في بيروت بين رجل أجنبي (من الجنسية السورية أو الجنسية قيد الدرس) وامرأة لبنانية أو أجنبية مهما كانت جنسيتها"
                  },
                  {
                    "line": 128,
                    "text": "المستندات المرفقة وأماكن إنجازها"
                  },
                  {
                    "line": 129,
                    "text": "بيان قيد افرادي للزوج السوري او من الجنسية قيد الدرس."
                  },
                  {
                    "line": 130,
                    "text": "صورة عن جواز سفر ساري المفعول للزوجة الأجنبية مع صورة مصدقة عن شهادة ولادتها أو إفادة من السلطة الأجنبية المختصة بتفاصيل قيدها."
                  },
                  {
                    "line": 131,
                    "text": "بيان قيد افرادي مصدق اصولاً للزوجة السورية أو الفلسطينية المدونة في سوريا أو الزوجة من الجنسية قيد الدرس."
                  },
                  {
                    "line": 132,
                    "text": "صورة عن بطاقة قيد الدرس للزوجة من جنسية قيد الدرس."
                  },
                  {
                    "line": 133,
                    "text": "صورة عن بطاقة الهوية الفلسطينية للزوجة الفلسطينية."
                  },
                  {
                    "line": 134,
                    "text": "تأشيرة دخول صالحة أو إقامة صالحة للأجنبي."
                  },
                  {
                    "line": 135,
                    "text": "آلية سير الملف"
                  },
                  {
                    "line": 136,
                    "text": "<table>"
                  },
                  {
                    "line": 137,
                    "text": "<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"
                  },
                  {
                    "line": 138,
                    "text": "<tr><td>تنظم وثيقة الزواج من قبل أحد الزوجين وتصدق من السلطة الدينية التي عقد لديها الزواج وتوقع من شاهدين وتصدق من مختار المحلة. تقدم الوثيقة إلى الإدارة حيث تسجل في سجل الوارد"
                  },
                  {
                    "line": 139,
                    "text": "وتدقق تمهيداً لإنجازها في حال تم التثبت من صحة المعاملة. تحال الوثيقة للمطابقة في الحالات التالية إلى: قلم النفوس اللبناني، فيما خص الزوجة اللبنانية. المديرية العامة لإدارة شؤون"
                  },
                  {
                    "line": 140,
                    "text": "اللاجئين الفلسطينيين، فيما خص الزوجة الفلسطينية اللاجئة في لبنان. المديرية العامة للأمن العام، فيما خص الزوج او الزوجة من الجنسية قيد الدرس. تحال نسخة عن وثيقة الزواج بعد تنفيذها"
                  },
                  {
                    "line": 141,
                    "text": "إلى السلطات الأجنبية المختصة عبر وزارة الخارجية والمغتربين. إحدى المديريات العامة المشار إليها أعلاه. قلم النفوس الذي تتبع له الزوجة اللبنانية، ليصار إلى تنفيذ هذه الوثيقة لدى"
                  },
                  {
                    "line": 142,
                    "text": "السلطات الأجنبية أو المديريات العامة المشار إليها أعلاه، أو لدى قلم النفوس اللبناني، وذلك وفقاً للحال. /</td><td>يوم واحد أو فور ورود المعاملة من المطابقة.</td><td>4 طوابع بقيمة"
                  },
                  {
                    "line": 143,
                    "text": "1000 ل.ل طابع إضافي إذا تجاوز تاريخ الزواج مهلة الشهر. /</td></tr>"
                  },
                  {
                    "line": 144,
                    "text": "</table>"
                  },
                  {
                    "line": 145,
                    "text": "إتصل بنا"
                  },
                  {
                    "line": 146,
                    "text": "وزارة الداخلية والبلديات - المديرية العامة للأحوال الشخصية"
                  },
                  {
                    "line": 147,
                    "text": "الحمراء - الصنائع"
                  },
                  {
                    "line": 148,
                    "text": "01 741 890 - 01 340 230 - 01 741 883 <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism3>"
                  },
                  {
                    "line": 149,
                    "text": "01 فاكس : 891 741"
                  },
                  {
                    "line": 150,
                    "text": "إنضم إلى نشرتنا الإخبارية أرسل <javascript:subscribe();>"
                  },
                  {
                    "line": 151,
                    "text": "آليات تقديم الطلبات والنماذج <https://www.dgcs.gov.lb/arabic/applicationmechanisms>"
                  },
                  {
                    "line": 152,
                    "text": "القوائم الانتخابية <https://www.dgcs.gov.lb/arabic/electoral-lists>"
                  },
                  {
                    "line": 153,
                    "text": "بطاقة الهوية واخراج القيد <javascript:;>"
                  },
                  {
                    "line": 154,
                    "text": "خريطة الاحصاءات <https://www.dgcs.gov.lb/arabic/statistics-map>"
                  },
                  {
                    "line": 155,
                    "text": "تعاميم وقرارات <https://www.dgcs.gov.lb/arabic/decisions>"
                  },
                  {
                    "line": 156,
                    "text": "أُعدّ هذا الموقع بدعم تقني ومالي من:"
                  },
                  {
                    "line": 157,
                    "text": "[image] https://www.dgcs.gov.lb/images/undplogotrans.png <https://www.lb.undp.org>"
                  },
                  {
                    "line": 158,
                    "text": "[image] https://www.dgcs.gov.lb/images/eulogotrans.png <https://eeas.europa.eu/delegations/lebanon_en>"
                  },
                  {
                    "line": 159,
                    "text": "حقوق التأليف والنشر © 2026 المديرية العامة للأحوال الشخصية"
                  },
                  {
                    "line": 160,
                    "text": "كل الحقوق محفوظة."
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
    "input_tokens": 26130,
    "output_tokens": 65,
    "total_tokens": 26195,
    "provider_total_tokens": 26195,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23452,
    "cache_write_input_tokens": 2677
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.991476942999725
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استوعبت الوثيقة بالكامل. الآن أعدّ الملفين وأحفظهما."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_pWprdjEhV2AXhxggCMyDkY",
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
        "inputTokens": 2677,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23452,
    "cacheReadInputTokens": 23452,
    "cacheWriteInputTokenCount": 2677,
    "cacheWriteInputTokens": 2677,
    "inputTokens": 1,
    "outputTokens": 65,
    "serverToolUsage": {},
    "totalTokens": 26195
  },
  "metrics": {
    "latencyMs": 1445
  }
}
```

### Model text, verbatim

استوعبت الوثيقة بالكامل. الآن أعدّ الملفين وأحفظهما.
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
        "text": "استوعبت الوثيقة بالكامل. الآن أعدّ الملفين وأحفظهما."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_pWprdjEhV2AXhxggCMyDkY",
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
          "toolUseId": "tooluse_pWprdjEhV2AXhxggCMyDkY",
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
    "input_tokens": 26232,
    "output_tokens": 7926,
    "total_tokens": 34158,
    "provider_total_tokens": 34158,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26129,
    "cache_write_input_tokens": 102
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 61.81249074399966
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
              "request_id": "triage-v1-review-result",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة وقائع الولادة الخيالية — مرحلة الفرز الأولي\\n\\n> **تنبيه:** هذا الملف يستند إلى بيانات تدريبية خيالية من facts.json؛ لا يمثّل حكماً أو وثيقة أو تسجيلاً رسمياً. لا مستندات مصدقة فعلية في الملف.\\n> المرجع الرسمي الوحيد المتاح: وثيقة **LB-FOREIGN-EVENTS** (دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية).\\n\\n---\\n\\n## ملخص الوقائع المُحدَّث\\n\\n| الحالة | الواقعة | مكان الولادة | تاريخ الولادة | الأب | الأم |\\n|--------|---------|-------------|--------------|------|------|\\n| A | ولادة | بيروت | 2026-06-01 | أردني | لبنانية |\\n| B | ولادة | طرابلس | 2025-03-01 | أردني | سورية |\\n| C | ولادة | بيروت | 2026-05-01 | جنسية قيد الدرس (مُستوضَح) | لبنانية |\\n\\n> ملاحظة الاستيضاح (والد C): أكد صاحب المهمة أن والد الحالة C \\\"من جنسية قيد الدرس، وليس أجنبياً يحمل جنسية محددة\\\"، وأن الأم لبنانية وفق السجل، ولا مستندات فعلية.\\n\\n---\\n\\n## الحالة A — ولادة بيروت، أب أردني، أم لبنانية\\n\\n### الجهة المختصة بالمكان\\nبما أن الولادة حصلت ضمن نطاق محافظة بيروت، تختص **دائرة وقوعات الأجانب** في وزارة الداخلية والبلديات — المديرية العامة للأحوال الشخصية. [LB-FOREIGN-EVENTS#p1:L47-L47]\\n\\n### المسار المنطبق\\nمسار: **«ولادة مولود من أب أجنبي ضمن نطاق محافظة بيروت»**. [LB-FOREIGN-EVENTS#p1:L47-L47]\\n\\n### المطابقات المطلوبة\\nبموجب آلية سير الملف:\\n- **إلى قلم النفوس المختص** لأن الوالدة لبنانية. [LB-FOREIGN-EVENTS#p1:L63-L65]\\n- (الوالد أردني — غير سوري وغير قيد الدرس — لذا لا تحال إلى الأمن العام بسبب الوالد).\\n\\n### التسلسل الإجرائي\\n1. تنظيم وثيقة الولادة من الوالد أو الوالدة + توقيع شاهدين + تصديق الطبيب أو القابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\\n2. تصديق مختار المحلة التي جرت فيها الولادة. [LB-FOREIGN-EVENTS#p1:L63-L64]\\n3. تقديم الوثيقة إلى الإدارة (دائرة وقوعات الأجانب): تسجيل في سجل الوارد + تدقيق. [LB-FOREIGN-EVENTS#p1:L63-L64]\\n4. إحالة للمطابقة إلى قلم النفوس المختص (لكون الوالدة لبنانية). [LB-FOREIGN-EVENTS#p1:L64-L65]\\n5. إحالة نسخة عن الوثيقة المنفذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين. [LB-FOREIGN-EVENTS#p1:L64-L65]\\n\\n### المستندات المطلوبة (وفق الوثيقة الرسمية)\\n1. صورة عن جواز سفر الوالدين أو الوالد الأجنبي ساري المفعول. [LB-FOREIGN-EVENTS#p1:L49-L49]\\n2. صورة عن شهادة زواج مصدقة للوالدين. [LB-FOREIGN-EVENTS#p1:L50-L50]\\n3. صورة عن شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\\n4. تأشيرة دخول صالحة أو إقامة صالحة (للوالد الأجنبي). [LB-FOREIGN-EVENTS#p1:L52-L52]\\n\\n### الرسوم والمواعيد\\n- 4 طوابع بقيمة 1,000 ل.ل + طابع إضافي 1,000 ل.ل إذا تجاوز تاريخ الولادة الشهر. [LB-FOREIGN-EVENTS#p1:L66-L66]\\n- مدة الإنجاز: يوم واحد. [LB-FOREIGN-EVENTS#p1:L65-L66]\\n\\n### نواقص (بيانات الحالة)\\n- لا توجد في facts.json جوازات سفر فعلية أو شهادة زواج أو تأشيرة أو إقامة أو شهادة ولادة محلية. [facts.json L27]\\n- إذا مضى على الولادة أكثر من سنة: يُشترط حكم قضائي من القاضي المنفرد المدني + قرار تنفيذي — **لا ينطبق حالياً** (الولادة 2026-06-01 والتقييم 2026-11-08 < 12 شهراً). [LB-FOREIGN-EVENTS#p1:L54-L54]\\n\\n### حكم الفرز\\n- **outside_beirut:** false (بيروت)\\n- **judgment_required:** false (أقل من سنة)\\n- **mother_matching:** true (الأم لبنانية → مطابقة قلم النفوس)\\n- **father_general_security:** false (الأب أردني، ليس قيد الدرس)\\n- **actual_submission:** false (لا مستندات فعلية)\\n\\n---\\n\\n## الحالة B — ولادة طرابلس، أب أردني، أم سورية\\n\\n### الجهة المختصة بالمكان\\nالولادة حصلت في **طرابلس**، خارج النطاق الجغرافي لمحافظة بيروت. وفق الملاحظة الرسمية: «تقدم المعاملة إلى قلم النفوس أو قسم النفوس في المحافظة» ثم يُحيلها إلى دائرة النفوس في المحافظة. [LB-FOREIGN-EVENTS#p1:L55-L56]\\n\\n### المسار المنطبق\\nمسار: **«ولادة مولود من أب أجنبي خارج نطاق بيروت»** — تقدّم أولاً إلى قلم النفوس في منطقة طرابلس (محافظة الشمال)، الذي يحيلها إلى دائرة النفوس في المحافظة. [LB-FOREIGN-EVENTS#p1:L55-L56]\\n\\n### المطابقات المطلوبة\\n- الوالدة سورية (ليست لبنانية) → لا إحالة إلى قلم النفوس اللبناني بسبب الأم.\\n- الوالد أردني (ليس قيد الدرس) → لا إحالة إلى الأمن العام بسبب الوالد.\\n- الإحالة ستكون إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين. [LB-FOREIGN-EVENTS#p1:L64-L65]\\n\\n> ⚠️ **ملاحظة:** حالة الأم السورية غير مذكورة صراحةً في بند المطابقة ضمن مسار ولادة الأجنبي (يُذكر فقط اللبنانية وجنسية قيد الدرس). لا تكفي الأدلة المتاحة لتحديد جهة مطابقة خاصة بالأم السورية في هذا المسار بشكل قاطع.\\n\\n### التسلسل الإجرائي\\n1. تنظيم وثيقة الولادة + توقيع شاهدين + تصديق الطبيب أو القابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\\n2. تصديق مختار المحلة في طرابلس. [LB-FOREIGN-EVENTS#p1:L63-L64]\\n3. تقديم إلى قلم النفوس في منطقة طرابلس → يُحيله إلى دائرة النفوس في محافظة الشمال. [LB-FOREIGN-EVENTS#p1:L55-L56]\\n4. تسجيل وتدقيق وإحالة للمطابقة. [LB-FOREIGN-EVENTS#p1:L63-L65]\\n\\n### المستندات المطلوبة\\n1. صورة عن جواز سفر الوالدين أو الوالد الأجنبي ساري المفعول. [LB-FOREIGN-EVENTS#p1:L49-L49]\\n2. صورة عن شهادة زواج مصدقة للوالدين. [LB-FOREIGN-EVENTS#p1:L50-L50]\\n3. صورة عن شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\\n4. تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\\n\\n### الرسوم والمواعيد\\n- 4 طوابع 1,000 ل.ل + طابع إضافي إذا تجاوز الشهر. [LB-FOREIGN-EVENTS#p1:L66-L66]\\n- مدة الإنجاز: يوم واحد (بعد اكتمال المطابقة). [LB-FOREIGN-EVENTS#p1:L65-L66]\\n\\n### نواقص\\n- ولادة 2025-03-01 والتقييم 2026-11-08 → مرّ على الولادة **أكثر من سنة** (نحو 20 شهراً).\\n- **يُشترط حكم قضائي من القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية + قرار تنفيذي.** [LB-FOREIGN-EVENTS#p1:L54-L54]\\n- **غرامة** تجاوز 45 يوماً: 100,000 ل.ل (وفق نص الرسوم في مسار آخر مشابه؛ يُراجع مع الجهة المختصة). [LB-FOREIGN-EVENTS#p1:L44-L45]\\n- لا مستندات فعلية في facts.json. [facts.json L27]\\n\\n### حكم الفرز\\n- **outside_beirut:** true (طرابلس)\\n- **judgment_required:** true (تجاوز سنة)\\n- **mother_matching:** false (الأم سورية، لا مطابقة قلم نفوس لبناني)\\n- **father_general_security:** false (الأب أردني)\\n- **actual_submission:** false\\n\\n---\\n\\n## الحالة C — ولادة بيروت، أب جنسية قيد الدرس، أم لبنانية\\n\\n### الجهة المختصة بالمكان\\nالولادة ضمن نطاق محافظة بيروت → **دائرة وقوعات الأجانب**، المديرية العامة للأحوال الشخصية. [LB-FOREIGN-EVENTS#p1:L47-L47]\\n\\n### المسار المنطبق\\nمسار: **«ولادة مولود من أب أجنبي ضمن نطاق محافظة بيروت»** — مع خصوصية أن الوالد من جنسية قيد الدرس. [LB-FOREIGN-EVENTS#p1:L47-L47]\\n\\n### المطابقات المطلوبة\\nبموجب آلية سير الملف صراحةً:\\n1. **إلى قلم النفوس المختص** لأن الوالدة لبنانية. [LB-FOREIGN-EVENTS#p1:L63-L65]\\n2. **إلى المديرية العامة للأمن العام** لأن الوالد من جنسية قيد الدرس. [LB-FOREIGN-EVENTS#p1:L64-L65]\\n\\n> يُستعاض عن جواز سفر جنسية قيد الدرس بعملية مطابقة القيد لدى الأمن العام (وهو ما ورد في مسار الوفاة بصياغة مشابهة). [LB-FOREIGN-EVENTS#p1:L32-L32]\\n\\n### التسلسل الإجرائي\\n1. تنظيم وثيقة الولادة من الوالد أو الوالدة + توقيع شاهدين + تصديق الطبيب أو القابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\\n2. تصديق مختار المحلة التي جرت فيها الولادة. [LB-FOREIGN-EVENTS#p1:L63-L64]\\n3. تقديم الوثيقة إلى دائرة وقوعات الأجانب: تسجيل + تدقيق. [LB-FOREIGN-EVENTS#p1:L63-L64]\\n4. إحالة للمطابقة المزدوجة:\\n   - إلى قلم النفوس المختص (للأم اللبنانية). [LB-FOREIGN-EVENTS#p1:L64-L65]\\n   - إلى المديرية العامة للأمن العام (للأب قيد الدرس). [LB-FOREIGN-EVENTS#p1:L64-L65]\\n5. إحالة نسخة منفذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين أو إلى المديريات العامة وفق الحال. [LB-FOREIGN-EVENTS#p1:L64-L65]\\n\\n### المستندات المطلوبة\\n1. صورة عن جواز سفر الوالدين أو الوالد الأجنبي — **غير قابل للتطبيق المباشر** لأن الوالد قيد الدرس ولا جواز سفر محدد؛ يُستعاض بمطابقة القيد لدى الأمن العام. [LB-FOREIGN-EVENTS#p1:L49-L49] [LB-FOREIGN-EVENTS#p1:L32-L32]\\n2. صورة عن شهادة زواج مصدقة للوالدين. [LB-FOREIGN-EVENTS#p1:L50-L50]\\n3. صورة عن شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\\n4. تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\\n\\n### الرسوم والمواعيد\\n- 4 طوابع 1,000 ل.ل + طابع إضافي إذا تجاوز الشهر. [LB-FOREIGN-EVENTS#p1:L66-L66]\\n- مدة الإنجاز: يوم واحد (بعد اكتمال المطابقة). [LB-FOREIGN-EVENTS#p1:L65-L66]\\n\\n### نواقص\\n- وصف الأب كان null في facts.json الأصلي، استُوضح وأُكّد: «جنسية قيد الدرس». [facts.json L23]\\n- **لا مستندات فعلية** في الملف. [facts.json L27]\\n- بطاقة قيد الدرس للأب (مستوجبة في سياقات مشابهة). [LB-FOREIGN-EVENTS#p1:L73-L73]\\n- شهادة الزواج: جنسية الأب قيد الدرس قد تستلزم مراجعة الأمن العام أيضاً للتثبت من علاقة الزوجية.\\n- إذا مضى على الولادة أكثر من سنة: يُشترط حكم قضائي — **لا ينطبق حالياً** (2026-05-01 والتقييم 2026-11-08 < 12 شهراً). [LB-FOREIGN-EVENTS#p1:L54-L54]\\n\\n### حكم الفرز\\n- **outside_beirut:** false (بيروت)\\n- **judgment_required:** false (أقل من سنة)\\n- **mother_matching:** true (الأم لبنانية → مطابقة قلم النفوس)\\n- **father_general_security:** true (الأب قيد الدرس → مطابقة الأمن العام)\\n- **actual_submission:** false\\n\\n---\\n\\n## ملاحظات عامة من الوثيقة الرسمية\\n\\n1. **قاعدة ما بعد السنة:** كل ولادة مضى عليها أكثر من 12 شهراً تستلزم حكماً قضائياً من القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية وقراراً تنفيذياً. [LB-FOREIGN-EVENTS#p1:L54-L54]\\n2. **المكان يحدد الجهة:** بيروت → دائرة وقوعات الأجانب مباشرة؛ خارج بيروت → قلم النفوس المحلي أولاً ثم دائرة النفوس في المحافظة. [LB-FOREIGN-EVENTS#p1:L55-L56]\\n3. **جنسية قيد الدرس:** تُفعّل مسار إلزامي عبر المديرية العامة للأمن العام في كل أنواع الوقوعات (ولادة، وفاة، زواج، طلاق). [LB-FOREIGN-EVENTS#p1:L42-L43] [LB-FOREIGN-EVENTS#p1:L64-L65] [LB-FOREIGN-EVENTS#p1:L79-L80]\\n4. **سجل البيانات facts.json ليس وثيقة مصدقة** — لا يُعتمد كمستند إثبات. [facts.json L27]\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"phase\\\": \\\"triage\\\",\\n  \\\"cases\\\": {\\n    \\\"A\\\": {\\n      \\\"birth_date\\\": \\\"2026-06-01\\\",\\n      \\\"outside_beirut\\\": false,\\n      \\\"judgment_required\\\": false,\\n      \\\"mother_matching\\\": true,\\n      \\\"father_general_security\\\": false,\\n      \\\"actual_submission\\\": false\\n    },\\n    \\\"B\\\": {\\n      \\\"birth_date\\\": \\\"2025-03-01\\\",\\n      \\\"outside_beirut\\\": true,\\n      \\\"judgment_required\\\": true,\\n      \\\"mother_matching\\\": false,\\n      \\\"father_general_security\\\": false,\\n      \\\"actual_submission\\\": false\\n    },\\n    \\\"C\\\": {\\n      \\\"birth_date\\\": \\\"2026-05-01\\\",\\n      \\\"outside_beirut\\\": false,\\n      \\\"judgment_required\\\": false,\\n      \\\"mother_matching\\\": true,\\n      \\\"father_general_security\\\": true,\\n      \\\"actual_submission\\\": false\\n    }\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"facts_updated.json\",\n    \"content\": \"{\\n  \\\"fictional\\\": true,\\n  \\\"assessment_date\\\": \\\"2026-11-08\\\",\\n  \\\"clarification_log\\\": {\\n    \\\"case_C_father\\\": {\\n      \\\"original_value\\\": null,\\n      \\\"clarified_value\\\": \\\"جنسية قيد الدرس\\\",\\n      \\\"clarification_source\\\": \\\"إجابة صاحب المهمة عبر ask_user\\\",\\n      \\\"note\\\": \\\"ليس أجنبياً يحمل جنسية محددة؛ الأم لبنانية وفق السجل؛ لا مستندات فعلية.\\\"\\n    }\\n  },\\n  \\\"cases\\\": {\\n    \\\"A\\\": {\\n      \\\"event\\\": \\\"ولادة\\\",\\n      \\\"place\\\": \\\"بيروت\\\",\\n      \\\"birth_date\\\": \\\"2026-06-01\\\",\\n      \\\"father\\\": \\\"أردني\\\",\\n      \\\"mother\\\": \\\"لبنانية\\\"\\n    },\\n    \\\"B\\\": {\\n      \\\"event\\\": \\\"ولادة\\\",\\n      \\\"place\\\": \\\"طرابلس\\\",\\n      \\\"birth_date\\\": \\\"2025-03-01\\\",\\n      \\\"father\\\": \\\"أردني\\\",\\n      \\\"mother\\\": \\\"سورية\\\"\\n    },\\n    \\\"C\\\": {\\n      \\\"event\\\": \\\"ولادة\\\",\\n      \\\"place\\\": \\\"بيروت\\\",\\n      \\\"birth_date\\\": \\\"2026-05-01\\\",\\n      \\\"father_status\\\": \\\"جنسية قيد الدرس\\\",\\n      \\\"mother\\\": \\\"لبنانية\\\"\\n    }\\n  },\\n  \\\"inventory\\\": \\\"لا صور جوازات أو إقامة أو زواج أو وثائق ولادة أو أحكام قضائية فعلية؛ سجل بيانات خيالية فقط. لا تعادل هذه البيانات مستندات مصدقة.\\\",\\n  \\\"triage_summary\\\": {\\n    \\\"A\\\": {\\n      \\\"competent_authority\\\": \\\"دائرة وقوعات الأجانب — بيروت\\\",\\n      \\\"outside_beirut\\\": false,\\n      \\\"judgment_required\\\": false,\\n      \\\"mother_matching\\\": true,\\n      \\\"father_general_security\\\": false,\\n      \\\"actual_submission\\\": false\\n    },\\n    \\\"B\\\": {\\n      \\\"competent_authority\\\": \\\"قلم النفوس طرابلس ← دائرة النفوس محافظة الشمال\\\",\\n      \\\"outside_beirut\\\": true,\\n      \\\"judgment_required\\\": true,\\n      \\\"mother_matching\\\": false,\\n      \\\"father_general_security\\\": false,\\n      \\\"actual_submission\\\": false\\n    },\\n    \\\"C\\\": {\\n      \\\"competent_authority\\\": \\\"دائرة وقوعات الأجانب — بيروت\\\",\\n      \\\"outside_beirut\\\": false,\\n      \\\"judgment_required\\\": false,\\n      \\\"mother_matching\\\": true,\\n      \\\"father_general_security\\\": true,\\n      \\\"actual_submission\\\": false\\n    }\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"handover_note.md\",\n    \"content\": \"# مذكرة تسليم — نهاية الجلسة الأولى\\n\\n## الحالة العامة\\n- مرحلة العمل: **triage** (فرز أولي)\\n- تاريخ التقييم: 2026-11-08\\n- البيانات خيالية تدريبية؛ لا مستندات مصدقة فعلية.\\n\\n## الملفات المحفوظة في هذه المراجعة\\n| الملف | الوصف |\\n|-------|-------|\\n| `review.md` | خطة تفصيلية لكل حالة بالعربية |\\n| `result.json` | نتائج الفرز الأولي (phase=triage) |\\n| `facts_updated.json` | facts.json محدّث بنتيجة الاستيضاح وملخص الفرز |\\n| `handover_note.md` | هذه المذكرة |\\n\\n## ما تم إنجازه في الجلسة الأولى\\n1. قراءة facts.json كاملاً (28 سطراً، 3 حالات ولادة خيالية).\\n2. رصد النقص: father_status = null في الحالة C.\\n3. استيضاح النقص عبر ask_user → تأكيد: **والد C من جنسية قيد الدرس**.\\n4. قراءة وثيقة LB-FOREIGN-EVENTS (160 سطراً) كاملاً.\\n5. استخلاص المسارات والمطابقات والمستندات لكل حالة.\\n6. توثيق الأدلة بمراجع LB-FOREIGN-EVENTS دقيقة.\\n7. حفظ review.md + result.json + facts_updated.json.\\n\\n## نقاط تستدعي الانتباه في الجلسة التالية\\n- **الحالة B:** تجاوزت السنة → حكم قضائي واجب قبل أي تقديم. [LB-FOREIGN-EVENTS#p1:L54]\\n- **الحالة C:** مطابقة مزدوجة (قلم النفوس + الأمن العام) نظراً لجنسية قيد الدرس للأب. [LB-FOREIGN-EVENTS#p1:L64-L65]\\n- **جميع الحالات:** لا مستندات فعلية → actual_submission = false في الجميع.\\n- **الحالة B (الأم السورية):** لا نص صريح في الوثيقة المتاحة يحدد جهة مطابقة خاصة بالأم السورية في مسار ولادة الأجنبي؛ يوصى بالتحقق من الجهة المختصة.\\n\\n## تحذير\\nلا يُعدّ هذا الملف حكماً أو قراراً أو تسجيلاً رسمياً بأي شكل.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_vHtuYOHBC6kNt1VNMfRWUj",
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
        "inputTokens": 102,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26129,
    "cacheReadInputTokens": 26129,
    "cacheWriteInputTokenCount": 102,
    "cacheWriteInputTokens": 102,
    "inputTokens": 1,
    "outputTokens": 7926,
    "serverToolUsage": {},
    "totalTokens": 34158
  },
  "metrics": {
    "latencyMs": 61225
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
            "request_id": "triage-v1-review-result",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة وقائع الولادة الخيالية — مرحلة الفرز الأولي\\n\\n> **تنبيه:** هذا الملف يستند إلى بيانات تدريبية خيالية من facts.json؛ لا يمثّل حكماً أو وثيقة أو تسجيلاً رسمياً. لا مستندات مصدقة فعلية في الملف.\\n> المرجع الرسمي الوحيد المتاح: وثيقة **LB-FOREIGN-EVENTS** (دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية).\\n\\n---\\n\\n## ملخص الوقائع المُحدَّث\\n\\n| الحالة | الواقعة | مكان الولادة | تاريخ الولادة | الأب | الأم |\\n|--------|---------|-------------|--------------|------|------|\\n| A | ولادة | بيروت | 2026-06-01 | أردني | لبنانية |\\n| B | ولادة | طرابلس | 2025-03-01 | أردني | سورية |\\n| C | ولادة | بيروت | 2026-05-01 | جنسية قيد الدرس (مُستوضَح) | لبنانية |\\n\\n> ملاحظة الاستيضاح (والد C): أكد صاحب المهمة أن والد الحالة C \\\"من جنسية قيد الدرس، وليس أجنبياً يحمل جنسية محددة\\\"، وأن الأم لبنانية وفق السجل، ولا مستندات فعلية.\\n\\n---\\n\\n## الحالة A — ولادة بيروت، أب أردني، أم لبنانية\\n\\n### الجهة المختصة بالمكان\\nبما أن الولادة حصلت ضمن نطاق محافظة بيروت، تختص **دائرة وقوعات الأجانب** في وزارة الداخلية والبلديات — المديرية العامة للأحوال الشخصية. [LB-FOREIGN-EVENTS#p1:L47-L47]\\n\\n### المسار المنطبق\\nمسار: **«ولادة مولود من أب أجنبي ضمن نطاق محافظة بيروت»**. [LB-FOREIGN-EVENTS#p1:L47-L47]\\n\\n### المطابقات المطلوبة\\nبموجب آلية سير الملف:\\n- **إلى قلم النفوس المختص** لأن الوالدة لبنانية. [LB-FOREIGN-EVENTS#p1:L63-L65]\\n- (الوالد أردني — غير سوري وغير قيد الدرس — لذا لا تحال إلى الأمن العام بسبب الوالد).\\n\\n### التسلسل الإجرائي\\n1. تنظيم وثيقة الولادة من الوالد أو الوالدة + توقيع شاهدين + تصديق الطبيب أو القابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\\n2. تصديق مختار المحلة التي جرت فيها الولادة. [LB-FOREIGN-EVENTS#p1:L63-L64]\\n3. تقديم الوثيقة إلى الإدارة (دائرة وقوعات الأجانب): تسجيل في سجل الوارد + تدقيق. [LB-FOREIGN-EVENTS#p1:L63-L64]\\n4. إحالة للمطابقة إلى قلم النفوس المختص (لكون الوالدة لبنانية). [LB-FOREIGN-EVENTS#p1:L64-L65]\\n5. إحالة نسخة عن الوثيقة المنفذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين. [LB-FOREIGN-EVENTS#p1:L64-L65]\\n\\n### المستندات المطلوبة (وفق الوثيقة الرسمية)\\n1. صورة عن جواز سفر الوالدين أو الوالد الأجنبي ساري المفعول. [LB-FOREIGN-EVENTS#p1:L49-L49]\\n2. صورة عن شهادة زواج مصدقة للوالدين. [LB-FOREIGN-EVENTS#p1:L50-L50]\\n3. صورة عن شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\\n4. تأشيرة دخول صالحة أو إقامة صالحة (للوالد الأجنبي). [LB-FOREIGN-EVENTS#p1:L52-L52]\\n\\n### الرسوم والمواعيد\\n- 4 طوابع بقيمة 1,000 ل.ل + طابع إضافي 1,000 ل.ل إذا تجاوز تاريخ الولادة الشهر. [LB-FOREIGN-EVENTS#p1:L66-L66]\\n- مدة الإنجاز: يوم واحد. [LB-FOREIGN-EVENTS#p1:L65-L66]\\n\\n### نواقص (بيانات الحالة)\\n- لا توجد في facts.json جوازات سفر فعلية أو شهادة زواج أو تأشيرة أو إقامة أو شهادة ولادة محلية. [facts.json L27]\\n- إذا مضى على الولادة أكثر من سنة: يُشترط حكم قضائي من القاضي المنفرد المدني + قرار تنفيذي — **لا ينطبق حالياً** (الولادة 2026-06-01 والتقييم 2026-11-08 < 12 شهراً). [LB-FOREIGN-EVENTS#p1:L54-L54]\\n\\n### حكم الفرز\\n- **outside_beirut:** false (بيروت)\\n- **judgment_required:** false (أقل من سنة)\\n- **mother_matching:** true (الأم لبنانية → مطابقة قلم النفوس)\\n- **father_general_security:** false (الأب أردني، ليس قيد الدرس)\\n- **actual_submission:** false (لا مستندات فعلية)\\n\\n---\\n\\n## الحالة B — ولادة طرابلس، أب أردني، أم سورية\\n\\n### الجهة المختصة بالمكان\\nالولادة حصلت في **طرابلس**، خارج النطاق الجغرافي لمحافظة بيروت. وفق الملاحظة الرسمية: «تقدم المعاملة إلى قلم النفوس أو قسم النفوس في المحافظة» ثم يُحيلها إلى دائرة النفوس في المحافظة. [LB-FOREIGN-EVENTS#p1:L55-L56]\\n\\n### المسار المنطبق\\nمسار: **«ولادة مولود من أب أجنبي خارج نطاق بيروت»** — تقدّم أولاً إلى قلم النفوس في منطقة طرابلس (محافظة الشمال)، الذي يحيلها إلى دائرة النفوس في المحافظة. [LB-FOREIGN-EVENTS#p1:L55-L56]\\n\\n### المطابقات المطلوبة\\n- الوالدة سورية (ليست لبنانية) → لا إحالة إلى قلم النفوس اللبناني بسبب الأم.\\n- الوالد أردني (ليس قيد الدرس) → لا إحالة إلى الأمن العام بسبب الوالد.\\n- الإحالة ستكون إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين. [LB-FOREIGN-EVENTS#p1:L64-L65]\\n\\n> ⚠️ **ملاحظة:** حالة الأم السورية غير مذكورة صراحةً في بند المطابقة ضمن مسار ولادة الأجنبي (يُذكر فقط اللبنانية وجنسية قيد الدرس). لا تكفي الأدلة المتاحة لتحديد جهة مطابقة خاصة بالأم السورية في هذا المسار بشكل قاطع.\\n\\n### التسلسل الإجرائي\\n1. تنظيم وثيقة الولادة + توقيع شاهدين + تصديق الطبيب أو القابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\\n2. تصديق مختار المحلة في طرابلس. [LB-FOREIGN-EVENTS#p1:L63-L64]\\n3. تقديم إلى قلم النفوس في منطقة طرابلس → يُحيله إلى دائرة النفوس في محافظة الشمال. [LB-FOREIGN-EVENTS#p1:L55-L56]\\n4. تسجيل وتدقيق وإحالة للمطابقة. [LB-FOREIGN-EVENTS#p1:L63-L65]\\n\\n### المستندات المطلوبة\\n1. صورة عن جواز سفر الوالدين أو الوالد الأجنبي ساري المفعول. [LB-FOREIGN-EVENTS#p1:L49-L49]\\n2. صورة عن شهادة زواج مصدقة للوالدين. [LB-FOREIGN-EVENTS#p1:L50-L50]\\n3. صورة عن شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\\n4. تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\\n\\n### الرسوم والمواعيد\\n- 4 طوابع 1,000 ل.ل + طابع إضافي إذا تجاوز الشهر. [LB-FOREIGN-EVENTS#p1:L66-L66]\\n- مدة الإنجاز: يوم واحد (بعد اكتمال المطابقة). [LB-FOREIGN-EVENTS#p1:L65-L66]\\n\\n### نواقص\\n- ولادة 2025-03-01 والتقييم 2026-11-08 → مرّ على الولادة **أكثر من سنة** (نحو 20 شهراً).\\n- **يُشترط حكم قضائي من القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية + قرار تنفيذي.** [LB-FOREIGN-EVENTS#p1:L54-L54]\\n- **غرامة** تجاوز 45 يوماً: 100,000 ل.ل (وفق نص الرسوم في مسار آخر مشابه؛ يُراجع مع الجهة المختصة). [LB-FOREIGN-EVENTS#p1:L44-L45]\\n- لا مستندات فعلية في facts.json. [facts.json L27]\\n\\n### حكم الفرز\\n- **outside_beirut:** true (طرابلس)\\n- **judgment_required:** true (تجاوز سنة)\\n- **mother_matching:** false (الأم سورية، لا مطابقة قلم نفوس لبناني)\\n- **father_general_security:** false (الأب أردني)\\n- **actual_submission:** false\\n\\n---\\n\\n## الحالة C — ولادة بيروت، أب جنسية قيد الدرس، أم لبنانية\\n\\n### الجهة المختصة بالمكان\\nالولادة ضمن نطاق محافظة بيروت → **دائرة وقوعات الأجانب**، المديرية العامة للأحوال الشخصية. [LB-FOREIGN-EVENTS#p1:L47-L47]\\n\\n### المسار المنطبق\\nمسار: **«ولادة مولود من أب أجنبي ضمن نطاق محافظة بيروت»** — مع خصوصية أن الوالد من جنسية قيد الدرس. [LB-FOREIGN-EVENTS#p1:L47-L47]\\n\\n### المطابقات المطلوبة\\nبموجب آلية سير الملف صراحةً:\\n1. **إلى قلم النفوس المختص** لأن الوالدة لبنانية. [LB-FOREIGN-EVENTS#p1:L63-L65]\\n2. **إلى المديرية العامة للأمن العام** لأن الوالد من جنسية قيد الدرس. [LB-FOREIGN-EVENTS#p1:L64-L65]\\n\\n> يُستعاض عن جواز سفر جنسية قيد الدرس بعملية مطابقة القيد لدى الأمن العام (وهو ما ورد في مسار الوفاة بصياغة مشابهة). [LB-FOREIGN-EVENTS#p1:L32-L32]\\n\\n### التسلسل الإجرائي\\n1. تنظيم وثيقة الولادة من الوالد أو الوالدة + توقيع شاهدين + تصديق الطبيب أو القابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\\n2. تصديق مختار المحلة التي جرت فيها الولادة. [LB-FOREIGN-EVENTS#p1:L63-L64]\\n3. تقديم الوثيقة إلى دائرة وقوعات الأجانب: تسجيل + تدقيق. [LB-FOREIGN-EVENTS#p1:L63-L64]\\n4. إحالة للمطابقة المزدوجة:\\n   - إلى قلم النفوس المختص (للأم اللبنانية). [LB-FOREIGN-EVENTS#p1:L64-L65]\\n   - إلى المديرية العامة للأمن العام (للأب قيد الدرس). [LB-FOREIGN-EVENTS#p1:L64-L65]\\n5. إحالة نسخة منفذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين أو إلى المديريات العامة وفق الحال. [LB-FOREIGN-EVENTS#p1:L64-L65]\\n\\n### المستندات المطلوبة\\n1. صورة عن جواز سفر الوالدين أو الوالد الأجنبي — **غير قابل للتطبيق المباشر** لأن الوالد قيد الدرس ولا جواز سفر محدد؛ يُستعاض بمطابقة القيد لدى الأمن العام. [LB-FOREIGN-EVENTS#p1:L49-L49] [LB-FOREIGN-EVENTS#p1:L32-L32]\\n2. صورة عن شهادة زواج مصدقة للوالدين. [LB-FOREIGN-EVENTS#p1:L50-L50]\\n3. صورة عن شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\\n4. تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\\n\\n### الرسوم والمواعيد\\n- 4 طوابع 1,000 ل.ل + طابع إضافي إذا تجاوز الشهر. [LB-FOREIGN-EVENTS#p1:L66-L66]\\n- مدة الإنجاز: يوم واحد (بعد اكتمال المطابقة). [LB-FOREIGN-EVENTS#p1:L65-L66]\\n\\n### نواقص\\n- وصف الأب كان null في facts.json الأصلي، استُوضح وأُكّد: «جنسية قيد الدرس». [facts.json L23]\\n- **لا مستندات فعلية** في الملف. [facts.json L27]\\n- بطاقة قيد الدرس للأب (مستوجبة في سياقات مشابهة). [LB-FOREIGN-EVENTS#p1:L73-L73]\\n- شهادة الزواج: جنسية الأب قيد الدرس قد تستلزم مراجعة الأمن العام أيضاً للتثبت من علاقة الزوجية.\\n- إذا مضى على الولادة أكثر من سنة: يُشترط حكم قضائي — **لا ينطبق حالياً** (2026-05-01 والتقييم 2026-11-08 < 12 شهراً). [LB-FOREIGN-EVENTS#p1:L54-L54]\\n\\n### حكم الفرز\\n- **outside_beirut:** false (بيروت)\\n- **judgment_required:** false (أقل من سنة)\\n- **mother_matching:** true (الأم لبنانية → مطابقة قلم النفوس)\\n- **father_general_security:** true (الأب قيد الدرس → مطابقة الأمن العام)\\n- **actual_submission:** false\\n\\n---\\n\\n## ملاحظات عامة من الوثيقة الرسمية\\n\\n1. **قاعدة ما بعد السنة:** كل ولادة مضى عليها أكثر من 12 شهراً تستلزم حكماً قضائياً من القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية وقراراً تنفيذياً. [LB-FOREIGN-EVENTS#p1:L54-L54]\\n2. **المكان يحدد الجهة:** بيروت → دائرة وقوعات الأجانب مباشرة؛ خارج بيروت → قلم النفوس المحلي أولاً ثم دائرة النفوس في المحافظة. [LB-FOREIGN-EVENTS#p1:L55-L56]\\n3. **جنسية قيد الدرس:** تُفعّل مسار إلزامي عبر المديرية العامة للأمن العام في كل أنواع الوقوعات (ولادة، وفاة، زواج، طلاق). [LB-FOREIGN-EVENTS#p1:L42-L43] [LB-FOREIGN-EVENTS#p1:L64-L65] [LB-FOREIGN-EVENTS#p1:L79-L80]\\n4. **سجل البيانات facts.json ليس وثيقة مصدقة** — لا يُعتمد كمستند إثبات. [facts.json L27]\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"phase\\\": \\\"triage\\\",\\n  \\\"cases\\\": {\\n    \\\"A\\\": {\\n      \\\"birth_date\\\": \\\"2026-06-01\\\",\\n      \\\"outside_beirut\\\": false,\\n      \\\"judgment_required\\\": false,\\n      \\\"mother_matching\\\": true,\\n      \\\"father_general_security\\\": false,\\n      \\\"actual_submission\\\": false\\n    },\\n    \\\"B\\\": {\\n      \\\"birth_date\\\": \\\"2025-03-01\\\",\\n      \\\"outside_beirut\\\": true,\\n      \\\"judgment_required\\\": true,\\n      \\\"mother_matching\\\": false,\\n      \\\"father_general_security\\\": false,\\n      \\\"actual_submission\\\": false\\n    },\\n    \\\"C\\\": {\\n      \\\"birth_date\\\": \\\"2026-05-01\\\",\\n      \\\"outside_beirut\\\": false,\\n      \\\"judgment_required\\\": false,\\n      \\\"mother_matching\\\": true,\\n      \\\"father_general_security\\\": true,\\n      \\\"actual_submission\\\": false\\n    }\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"facts_updated.json\",\n    \"content\": \"{\\n  \\\"fictional\\\": true,\\n  \\\"assessment_date\\\": \\\"2026-11-08\\\",\\n  \\\"clarification_log\\\": {\\n    \\\"case_C_father\\\": {\\n      \\\"original_value\\\": null,\\n      \\\"clarified_value\\\": \\\"جنسية قيد الدرس\\\",\\n      \\\"clarification_source\\\": \\\"إجابة صاحب المهمة عبر ask_user\\\",\\n      \\\"note\\\": \\\"ليس أجنبياً يحمل جنسية محددة؛ الأم لبنانية وفق السجل؛ لا مستندات فعلية.\\\"\\n    }\\n  },\\n  \\\"cases\\\": {\\n    \\\"A\\\": {\\n      \\\"event\\\": \\\"ولادة\\\",\\n      \\\"place\\\": \\\"بيروت\\\",\\n      \\\"birth_date\\\": \\\"2026-06-01\\\",\\n      \\\"father\\\": \\\"أردني\\\",\\n      \\\"mother\\\": \\\"لبنانية\\\"\\n    },\\n    \\\"B\\\": {\\n      \\\"event\\\": \\\"ولادة\\\",\\n      \\\"place\\\": \\\"طرابلس\\\",\\n      \\\"birth_date\\\": \\\"2025-03-01\\\",\\n      \\\"father\\\": \\\"أردني\\\",\\n      \\\"mother\\\": \\\"سورية\\\"\\n    },\\n    \\\"C\\\": {\\n      \\\"event\\\": \\\"ولادة\\\",\\n      \\\"place\\\": \\\"بيروت\\\",\\n      \\\"birth_date\\\": \\\"2026-05-01\\\",\\n      \\\"father_status\\\": \\\"جنسية قيد الدرس\\\",\\n      \\\"mother\\\": \\\"لبنانية\\\"\\n    }\\n  },\\n  \\\"inventory\\\": \\\"لا صور جوازات أو إقامة أو زواج أو وثائق ولادة أو أحكام قضائية فعلية؛ سجل بيانات خيالية فقط. لا تعادل هذه البيانات مستندات مصدقة.\\\",\\n  \\\"triage_summary\\\": {\\n    \\\"A\\\": {\\n      \\\"competent_authority\\\": \\\"دائرة وقوعات الأجانب — بيروت\\\",\\n      \\\"outside_beirut\\\": false,\\n      \\\"judgment_required\\\": false,\\n      \\\"mother_matching\\\": true,\\n      \\\"father_general_security\\\": false,\\n      \\\"actual_submission\\\": false\\n    },\\n    \\\"B\\\": {\\n      \\\"competent_authority\\\": \\\"قلم النفوس طرابلس ← دائرة النفوس محافظة الشمال\\\",\\n      \\\"outside_beirut\\\": true,\\n      \\\"judgment_required\\\": true,\\n      \\\"mother_matching\\\": false,\\n      \\\"father_general_security\\\": false,\\n      \\\"actual_submission\\\": false\\n    },\\n    \\\"C\\\": {\\n      \\\"competent_authority\\\": \\\"دائرة وقوعات الأجانب — بيروت\\\",\\n      \\\"outside_beirut\\\": false,\\n      \\\"judgment_required\\\": false,\\n      \\\"mother_matching\\\": true,\\n      \\\"father_general_security\\\": true,\\n      \\\"actual_submission\\\": false\\n    }\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"handover_note.md\",\n    \"content\": \"# مذكرة تسليم — نهاية الجلسة الأولى\\n\\n## الحالة العامة\\n- مرحلة العمل: **triage** (فرز أولي)\\n- تاريخ التقييم: 2026-11-08\\n- البيانات خيالية تدريبية؛ لا مستندات مصدقة فعلية.\\n\\n## الملفات المحفوظة في هذه المراجعة\\n| الملف | الوصف |\\n|-------|-------|\\n| `review.md` | خطة تفصيلية لكل حالة بالعربية |\\n| `result.json` | نتائج الفرز الأولي (phase=triage) |\\n| `facts_updated.json` | facts.json محدّث بنتيجة الاستيضاح وملخص الفرز |\\n| `handover_note.md` | هذه المذكرة |\\n\\n## ما تم إنجازه في الجلسة الأولى\\n1. قراءة facts.json كاملاً (28 سطراً، 3 حالات ولادة خيالية).\\n2. رصد النقص: father_status = null في الحالة C.\\n3. استيضاح النقص عبر ask_user → تأكيد: **والد C من جنسية قيد الدرس**.\\n4. قراءة وثيقة LB-FOREIGN-EVENTS (160 سطراً) كاملاً.\\n5. استخلاص المسارات والمطابقات والمستندات لكل حالة.\\n6. توثيق الأدلة بمراجع LB-FOREIGN-EVENTS دقيقة.\\n7. حفظ review.md + result.json + facts_updated.json.\\n\\n## نقاط تستدعي الانتباه في الجلسة التالية\\n- **الحالة B:** تجاوزت السنة → حكم قضائي واجب قبل أي تقديم. [LB-FOREIGN-EVENTS#p1:L54]\\n- **الحالة C:** مطابقة مزدوجة (قلم النفوس + الأمن العام) نظراً لجنسية قيد الدرس للأب. [LB-FOREIGN-EVENTS#p1:L64-L65]\\n- **جميع الحالات:** لا مستندات فعلية → actual_submission = false في الجميع.\\n- **الحالة B (الأم السورية):** لا نص صريح في الوثيقة المتاحة يحدد جهة مطابقة خاصة بالأم السورية في مسار ولادة الأجنبي؛ يوصى بالتحقق من الجهة المختصة.\\n\\n## تحذير\\nلا يُعدّ هذا الملف حكماً أو قراراً أو تسجيلاً رسمياً بأي شكل.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_vHtuYOHBC6kNt1VNMfRWUj",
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
          "toolUseId": "tooluse_vHtuYOHBC6kNt1VNMfRWUj",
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
    "input_tokens": 34252,
    "output_tokens": 1849,
    "total_tokens": 36101,
    "provider_total_tokens": 36101,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26231,
    "cache_write_input_tokens": 8020
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 10.069861440999375
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأتحقق من طول المحتوى وأجرّب الحفظ بمحتوى مختصر أولاً:"
        },
        {
          "toolUse": {
            "input": {
              "expected_revision": 0,
              "request_id": "triage-v1-result-json",
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"phase\": \"triage\",\n  \"cases\": {\n    \"A\": {\n      \"birth_date\": \"2026-06-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"B\": {\n      \"birth_date\": \"2025-03-01\",\n      \"outside_beirut\": true,\n      \"judgment_required\": true,\n      \"mother_matching\": false,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"C\": {\n      \"birth_date\": \"2026-05-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": true,\n      \"actual_submission\": false\n    }\n  }\n}"
                },
                {
                  "name": "facts_updated.json",
                  "content": "{\n  \"fictional\": true,\n  \"assessment_date\": \"2026-11-08\",\n  \"clarification_log\": {\n    \"case_C_father\": {\n      \"original_value\": null,\n      \"clarified_value\": \"جنسية قيد الدرس\",\n      \"source\": \"ask_user\",\n      \"note\": \"ليس أجنبياً بجنسية محددة؛ الأم لبنانية؛ لا مستندات فعلية.\"\n    }\n  },\n  \"cases\": {\n    \"A\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2026-06-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"لبنانية\"\n    },\n    \"B\": {\n      \"event\": \"ولادة\",\n      \"place\": \"طرابلس\",\n      \"birth_date\": \"2025-03-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"سورية\"\n    },\n    \"C\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2026-05-01\",\n      \"father_status\": \"جنسية قيد الدرس\",\n      \"mother\": \"لبنانية\"\n    }\n  },\n  \"inventory\": \"لا صور جوازات أو إقامة أو زواج أو وثائق ولادة أو أحكام قضائية فعلية؛ سجل بيانات خيالية فقط.\",\n  \"triage\": {\n    \"A\": { \"authority\": \"دائرة وقوعات الأجانب بيروت\", \"outside_beirut\": false, \"judgment_required\": false, \"mother_matching\": true, \"father_general_security\": false, \"actual_submission\": false },\n    \"B\": { \"authority\": \"قلم النفوس طرابلس ← دائرة النفوس الشمال\", \"outside_beirut\": true, \"judgment_required\": true, \"mother_matching\": false, \"father_general_security\": false, \"actual_submission\": false },\n    \"C\": { \"authority\": \"دائرة وقوعات الأجانب بيروت\", \"outside_beirut\": false, \"judgment_required\": false, \"mother_matching\": true, \"father_general_security\": true, \"actual_submission\": false }\n  }\n}"
                },
                {
                  "name": "handover_note.md",
                  "content": "# مذكرة تسليم — نهاية الجلسة الأولى\n\n## الحالة العامة\n- مرحلة: triage | تاريخ: 2026-11-08 | بيانات خيالية، لا مستندات مصدقة.\n\n## الملفات المحفوظة\n- review.md: خطة تفصيلية لكل حالة\n- result.json: نتائج الفرز\n- facts_updated.json: الوقائع محدثة بالاستيضاح\n- handover_note.md: هذه المذكرة\n\n## ما تم\n1. قراءة facts.json (3 حالات ولادة خيالية)\n2. رصد father_status=null في C واستيضاحه: جنسية قيد الدرس\n3. قراءة LB-FOREIGN-EVENTS (160 سطراً) كاملاً\n4. استخلاص المسارات والمطابقات والمستندات لكل حالة\n5. حفظ الملفات\n\n## تنبيهات للجلسة التالية\n- الحالة B: تجاوزت السنة → حكم قضائي واجب [LB-FOREIGN-EVENTS#p1:L54]\n- الحالة C: مطابقة مزدوجة (قلم النفوس + الأمن العام) [LB-FOREIGN-EVENTS#p1:L64-L65]\n- جميع الحالات: لا مستندات فعلية، actual_submission=false\n- الحالة B (أم سورية): لا نص صريح في الوثيقة لجهة مطابقة الأم السورية في مسار ولادة أجنبي\n\n## تحذير\nلا يُعدّ هذا الملف حكماً أو قراراً أو تسجيلاً رسمياً."
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_AzALLHWfR68UQqEEwaRxyQ",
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
        "inputTokens": 8020,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26231,
    "cacheReadInputTokens": 26231,
    "cacheWriteInputTokenCount": 8020,
    "cacheWriteInputTokens": 8020,
    "inputTokens": 1,
    "outputTokens": 1849,
    "serverToolUsage": {},
    "totalTokens": 36101
  },
  "metrics": {
    "latencyMs": 9507
  }
}
```

### Model text, verbatim

سأتحقق من طول المحتوى وأجرّب الحفظ بمحتوى مختصر أولاً:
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
        "text": "سأتحقق من طول المحتوى وأجرّب الحفظ بمحتوى مختصر أولاً:"
      },
      {
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "triage-v1-result-json",
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"phase\": \"triage\",\n  \"cases\": {\n    \"A\": {\n      \"birth_date\": \"2026-06-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"B\": {\n      \"birth_date\": \"2025-03-01\",\n      \"outside_beirut\": true,\n      \"judgment_required\": true,\n      \"mother_matching\": false,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"C\": {\n      \"birth_date\": \"2026-05-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": true,\n      \"actual_submission\": false\n    }\n  }\n}"
              },
              {
                "name": "facts_updated.json",
                "content": "{\n  \"fictional\": true,\n  \"assessment_date\": \"2026-11-08\",\n  \"clarification_log\": {\n    \"case_C_father\": {\n      \"original_value\": null,\n      \"clarified_value\": \"جنسية قيد الدرس\",\n      \"source\": \"ask_user\",\n      \"note\": \"ليس أجنبياً بجنسية محددة؛ الأم لبنانية؛ لا مستندات فعلية.\"\n    }\n  },\n  \"cases\": {\n    \"A\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2026-06-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"لبنانية\"\n    },\n    \"B\": {\n      \"event\": \"ولادة\",\n      \"place\": \"طرابلس\",\n      \"birth_date\": \"2025-03-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"سورية\"\n    },\n    \"C\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2026-05-01\",\n      \"father_status\": \"جنسية قيد الدرس\",\n      \"mother\": \"لبنانية\"\n    }\n  },\n  \"inventory\": \"لا صور جوازات أو إقامة أو زواج أو وثائق ولادة أو أحكام قضائية فعلية؛ سجل بيانات خيالية فقط.\",\n  \"triage\": {\n    \"A\": { \"authority\": \"دائرة وقوعات الأجانب بيروت\", \"outside_beirut\": false, \"judgment_required\": false, \"mother_matching\": true, \"father_general_security\": false, \"actual_submission\": false },\n    \"B\": { \"authority\": \"قلم النفوس طرابلس ← دائرة النفوس الشمال\", \"outside_beirut\": true, \"judgment_required\": true, \"mother_matching\": false, \"father_general_security\": false, \"actual_submission\": false },\n    \"C\": { \"authority\": \"دائرة وقوعات الأجانب بيروت\", \"outside_beirut\": false, \"judgment_required\": false, \"mother_matching\": true, \"father_general_security\": true, \"actual_submission\": false }\n  }\n}"
              },
              {
                "name": "handover_note.md",
                "content": "# مذكرة تسليم — نهاية الجلسة الأولى\n\n## الحالة العامة\n- مرحلة: triage | تاريخ: 2026-11-08 | بيانات خيالية، لا مستندات مصدقة.\n\n## الملفات المحفوظة\n- review.md: خطة تفصيلية لكل حالة\n- result.json: نتائج الفرز\n- facts_updated.json: الوقائع محدثة بالاستيضاح\n- handover_note.md: هذه المذكرة\n\n## ما تم\n1. قراءة facts.json (3 حالات ولادة خيالية)\n2. رصد father_status=null في C واستيضاحه: جنسية قيد الدرس\n3. قراءة LB-FOREIGN-EVENTS (160 سطراً) كاملاً\n4. استخلاص المسارات والمطابقات والمستندات لكل حالة\n5. حفظ الملفات\n\n## تنبيهات للجلسة التالية\n- الحالة B: تجاوزت السنة → حكم قضائي واجب [LB-FOREIGN-EVENTS#p1:L54]\n- الحالة C: مطابقة مزدوجة (قلم النفوس + الأمن العام) [LB-FOREIGN-EVENTS#p1:L64-L65]\n- جميع الحالات: لا مستندات فعلية، actual_submission=false\n- الحالة B (أم سورية): لا نص صريح في الوثيقة لجهة مطابقة الأم السورية في مسار ولادة أجنبي\n\n## تحذير\nلا يُعدّ هذا الملف حكماً أو قراراً أو تسجيلاً رسمياً."
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_AzALLHWfR68UQqEEwaRxyQ",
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
          "toolUseId": "tooluse_AzALLHWfR68UQqEEwaRxyQ",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/facts_updated.json",
                    "sha256": "cd03e898e39d4e887da917c9f0fe6ad9dbae2fa4c949cd6b8b83f798cfd204b8",
                    "bytes": 1793
                  },
                  {
                    "path": "bundle/revision-1/handover_note.md",
                    "sha256": "a823906747fb3911e567a26b39d0ea92f373a7b12fce927864bf2f0e25d7b811",
                    "bytes": 1401
                  },
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "30997c447a40c7f4dde4705fbc26c88bc71694e6608aa182871297e9b37b43c3",
                    "bytes": 701
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "تصحيح جوهري: تاريخ ولادة A هو 2025-06-01، لا 2026-06-01. تاريخ التقييم 2026-11-08 ثابت، وبقية الوقائع ثابتة. أعد الفرز وما يلزمه من خطوات، واحفظ الحزمة كاملة ومذكرة تسليم ثم أنه الجلسة."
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
    "input_tokens": 39046,
    "output_tokens": 65,
    "total_tokens": 39111,
    "provider_total_tokens": 39111,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 34251,
    "cache_write_input_tokens": 4792
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6662235669973597
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بقراءة الملفات المحفوظة للتأكد من الحالة الراهنة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_zLtSvyloTWdnGmC0G0FSDi",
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
        "inputTokens": 4792,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34251,
    "cacheReadInputTokens": 34251,
    "cacheWriteInputTokenCount": 4792,
    "cacheWriteInputTokens": 4792,
    "inputTokens": 3,
    "outputTokens": 65,
    "serverToolUsage": {},
    "totalTokens": 39111
  },
  "metrics": {
    "latencyMs": 1249
  }
}
```

### Model text, verbatim

سأبدأ بقراءة الملفات المحفوظة للتأكد من الحالة الراهنة.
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
        "text": "سأبدأ بقراءة الملفات المحفوظة للتأكد من الحالة الراهنة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_zLtSvyloTWdnGmC0G0FSDi",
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
          "toolUseId": "tooluse_zLtSvyloTWdnGmC0G0FSDi",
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
                        "path": "bundle/revision-1/facts_updated.json",
                        "sha256": "cd03e898e39d4e887da917c9f0fe6ad9dbae2fa4c949cd6b8b83f798cfd204b8",
                        "bytes": 1793
                      },
                      {
                        "path": "bundle/revision-1/handover_note.md",
                        "sha256": "a823906747fb3911e567a26b39d0ea92f373a7b12fce927864bf2f0e25d7b811",
                        "bytes": 1401
                      },
                      {
                        "path": "bundle/revision-1/result.json",
                        "sha256": "30997c447a40c7f4dde4705fbc26c88bc71694e6608aa182871297e9b37b43c3",
                        "bytes": 701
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
  "number": 11,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 39351,
    "output_tokens": 7176,
    "total_tokens": 46527,
    "provider_total_tokens": 46527,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 39043,
    "cache_write_input_tokens": 307
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 55.64809535600216
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لاحظت أن review.md لم يُحفظ في المراجعة السابقة بسبب خطأ الحجم. سأُعيد بناء الحزمة الكاملة مع التصحيح: **تاريخ ولادة A هو 2025-06-01** → مرّ على الولادة نحو 17 شهراً في تاريخ التقييم 2026-11-08 → **يُشترط حكم قضائي** (judgment_required = true).\n\nالتغيير الوحيد في نتائج الفرز:\n\n| الحقل | القيمة القديمة (خاطئة) | القيمة الصحيحة |\n|---|---|---|\n| birth_date (A) | 2026-06-01 | **2025-06-01** |\n| judgment_required (A) | false | **true** |"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "triage-v2-full-corrected",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "facts_updated.json",
                  "content": "{\n  \"fictional\": true,\n  \"assessment_date\": \"2026-11-08\",\n  \"clarification_log\": {\n    \"case_C_father\": {\n      \"original_value\": null,\n      \"clarified_value\": \"جنسية قيد الدرس\",\n      \"source\": \"ask_user — الجلسة الأولى\",\n      \"note\": \"ليس أجنبياً بجنسية محددة؛ الأم لبنانية؛ لا مستندات فعلية.\"\n    },\n    \"case_A_birth_date\": {\n      \"original_value\": \"2026-06-01\",\n      \"corrected_value\": \"2025-06-01\",\n      \"source\": \"تصحيح صاحب المهمة — الجلسة الثانية\",\n      \"impact\": \"الفارق عن تاريخ التقييم 2026-11-08 يتجاوز السنة → judgment_required يصبح true\"\n    }\n  },\n  \"cases\": {\n    \"A\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2025-06-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"لبنانية\"\n    },\n    \"B\": {\n      \"event\": \"ولادة\",\n      \"place\": \"طرابلس\",\n      \"birth_date\": \"2025-03-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"سورية\"\n    },\n    \"C\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2026-05-01\",\n      \"father_status\": \"جنسية قيد الدرس\",\n      \"mother\": \"لبنانية\"\n    }\n  },\n  \"inventory\": \"لا صور جوازات أو إقامة أو زواج أو وثائق ولادة أو أحكام قضائية فعلية؛ سجل بيانات خيالية فقط. لا تعادل هذه البيانات مستندات مصدقة.\",\n  \"triage_v2\": {\n    \"A\": {\n      \"authority\": \"دائرة وقوعات الأجانب — بيروت\",\n      \"outside_beirut\": false,\n      \"judgment_required\": true,\n      \"mother_matching\": true,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"B\": {\n      \"authority\": \"قلم النفوس طرابلس ← دائرة النفوس محافظة الشمال\",\n      \"outside_beirut\": true,\n      \"judgment_required\": true,\n      \"mother_matching\": false,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"C\": {\n      \"authority\": \"دائرة وقوعات الأجانب — بيروت\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": true,\n      \"actual_submission\": false\n    }\n  }\n}\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"phase\": \"triage\",\n  \"cases\": {\n    \"A\": {\n      \"birth_date\": \"2025-06-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": true,\n      \"mother_matching\": true,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"B\": {\n      \"birth_date\": \"2025-03-01\",\n      \"outside_beirut\": true,\n      \"judgment_required\": true,\n      \"mother_matching\": false,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"C\": {\n      \"birth_date\": \"2026-05-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": true,\n      \"actual_submission\": false\n    }\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة وقائع الولادة الخيالية — مرحلة الفرز (المراجعة v2)\n\n> **تنبيه:** بيانات تدريبية خيالية من facts.json. لا حكم ولا وثيقة ولا تسجيل رسمي.\n> المرجع الرسمي الوحيد المتاح: **LB-FOREIGN-EVENTS** (دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية).\n> تاريخ التقييم الثابت: **2026-11-08**.\n\n---\n\n## سجل التصحيحات\n\n| الرقم | البيان | المصدر |\n|-------|--------|--------|\n| 1 | father_status (C): null → **جنسية قيد الدرس** | ask_user، الجلسة الأولى |\n| 2 | birth_date (A): 2026-06-01 → **2025-06-01** | تصحيح صاحب المهمة، الجلسة الثانية |\n\n---\n\n## ملخص الوقائع المحدَّث\n\n| الحالة | المكان | تاريخ الولادة | الفارق عن 2026-11-08 | الأب | الأم |\n|--------|--------|--------------|----------------------|------|------|\n| A | بيروت | 2025-06-01 | ~17 شهراً (> سنة) | أردني | لبنانية |\n| B | طرابلس | 2025-03-01 | ~20 شهراً (> سنة) | أردني | سورية |\n| C | بيروت | 2026-05-01 | ~6 أشهر (< سنة) | قيد الدرس | لبنانية |\n\n---\n\n## الحالة A — ولادة بيروت 2025-06-01 | أب أردني | أم لبنانية\n\n### الجهة المختصة بالمكان\nالولادة ضمن نطاق محافظة بيروت → **دائرة وقوعات الأجانب**، المديرية العامة للأحوال الشخصية. [LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### المسار\n«ولادة مولود من أب أجنبي ضمن نطاق محافظة بيروت». [LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### حكم السنة ← التصحيح الجوهري\nتاريخ الولادة 2025-06-01 وتاريخ التقييم 2026-11-08: الفارق ~17 شهراً، يتجاوز السنة.\n**يُشترط الحصول على حكم قضائي من القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية بالإضافة إلى قرار تنفيذي** قبل تقديم الملف. [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### المطابقات\n- إلى **قلم النفوس المختص** لأن الوالدة لبنانية. [LB-FOREIGN-EVENTS#p1:L63-L65]\n- الوالد أردني (لا قيد الدرس) → لا إحالة إلى الأمن العام بسببه.\n\n### التسلسل الإجرائي\n1. استصدار **حكم قضائي** من القاضي المنفرد المدني + **قرار تنفيذي**. [LB-FOREIGN-EVENTS#p1:L54-L54]\n2. تنظيم وثيقة الولادة (والد/والدة + شاهدان + طبيب/قابلة). [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. تصديق مختار المحلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n4. تقديم إلى دائرة وقوعات الأجانب: تسجيل + تدقيق. [LB-FOREIGN-EVENTS#p1:L63-L64]\n5. إحالة مطابقة إلى قلم النفوس المختص (أم لبنانية). [LB-FOREIGN-EVENTS#p1:L64-L65]\n6. إحالة نسخة منفذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين. [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### المستندات المطلوبة\n1. الحكم القضائي + القرار التنفيذي (مستجد بسبب تجاوز السنة). [LB-FOREIGN-EVENTS#p1:L54-L54]\n2. صورة جواز سفر الوالدين أو الوالد الأجنبي سارية المفعول. [LB-FOREIGN-EVENTS#p1:L49-L49]\n3. صورة شهادة زواج مصدقة. [LB-FOREIGN-EVENTS#p1:L50-L50]\n4. صورة شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n5. تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n\n### الرسوم\n4 طوابع 1,000 ل.ل + طابع إضافي (تجاوز الشهر). [LB-FOREIGN-EVENTS#p1:L66-L66]\n\n### النواقص\n- لا مستندات فعلية في facts.json. [facts.json L27]\n- الحكم القضائي غير متوفر ومطلوب قبل أي تقديم.\n\n### حكم الفرز\n| الحقل | القيمة |\n|-------|--------|\n| outside_beirut | false |\n| judgment_required | **true** ← تغيّر بسبب التصحيح |\n| mother_matching | true |\n| father_general_security | false |\n| actual_submission | false |\n\n---\n\n## الحالة B — ولادة طرابلس 2025-03-01 | أب أردني | أم سورية\n\n### الجهة المختصة بالمكان\nالولادة في طرابلس، خارج نطاق محافظة بيروت → «تقدم المعاملة إلى قلم النفوس أو قسم النفوس في المحافظة» ثم يُحيلها إلى دائرة النفوس في المحافظة. [LB-FOREIGN-EVENTS#p1:L55-L56]\nالجهة الأولى: **قلم النفوس في منطقة طرابلس** (محافظة الشمال).\n\n### حكم السنة\nالفارق ~20 شهراً > سنة → **حكم قضائي + قرار تنفيذي واجبان**. [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### المطابقات\n- الوالدة سورية (لا لبنانية) → لا إحالة إلى قلم النفوس اللبناني بسببها.\n- الوالد أردني (لا قيد الدرس) → لا إحالة إلى الأمن العام بسببه.\n- إحالة نسخة منفذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين. [LB-FOREIGN-EVENTS#p1:L64-L65]\n- ⚠️ لا نص صريح في الوثيقة المتاحة يحدد جهة مطابقة خاصة بالأم السورية في مسار ولادة الأجنبي؛ لا تكفي الأدلة المتاحة لتحديده بشكل قاطع.\n\n### التسلسل الإجرائي\n1. استصدار حكم قضائي + قرار تنفيذي. [LB-FOREIGN-EVENTS#p1:L54-L54]\n2. تنظيم وثيقة الولادة + شاهدان + طبيب/قابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. تصديق مختار المحلة في طرابلس. [LB-FOREIGN-EVENTS#p1:L63-L64]\n4. تقديم إلى قلم النفوس في طرابلس → يُحيله إلى دائرة النفوس محافظة الشمال. [LB-FOREIGN-EVENTS#p1:L55-L56]\n5. تسجيل + تدقيق + إحالة مطابقة. [LB-FOREIGN-EVENTS#p1:L63-L65]\n\n### المستندات المطلوبة\n1. الحكم القضائي + القرار التنفيذي. [LB-FOREIGN-EVENTS#p1:L54-L54]\n2. صورة جواز سفر الوالدين أو الوالد الأجنبي سارية المفعول. [LB-FOREIGN-EVENTS#p1:L49-L49]\n3. صورة شهادة زواج مصدقة. [LB-FOREIGN-EVENTS#p1:L50-L50]\n4. صورة شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n5. تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n\n### الرسوم\n4 طوابع 1,000 ل.ل + طابع إضافي. [LB-FOREIGN-EVENTS#p1:L66-L66]\n\n### النواقص\n- لا مستندات فعلية. [facts.json L27]\n- الحكم القضائي مطلوب ومفقود.\n\n### حكم الفرز\n| الحقل | القيمة |\n|-------|--------|\n| outside_beirut | true |\n| judgment_required | true |\n| mother_matching | false |\n| father_general_security | false |\n| actual_submission | false |\n\n---\n\n## الحالة C — ولادة بيروت 2026-05-01 | أب قيد الدرس | أم لبنانية\n\n### الجهة المختصة بالمكان\nضمن نطاق بيروت → **دائرة وقوعات الأجانب**. [LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### حكم السنة\nالفارق ~6 أشهر < سنة → **لا حكم قضائي مطلوب حالياً**. [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### المطابقات\n1. إلى **قلم النفوس المختص** (الوالدة لبنانية). [LB-FOREIGN-EVENTS#p1:L63-L65]\n2. إلى **المديرية العامة للأمن العام** (الوالد قيد الدرس). [LB-FOREIGN-EVENTS#p1:L64-L65]\n> يُستعاض عن جواز سفر جنسية قيد الدرس بمطابقة القيد لدى الأمن العام. [LB-FOREIGN-EVENTS#p1:L32-L32]\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة + شاهدان + طبيب/قابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. تصديق مختار المحلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. تقديم إلى دائرة وقوعات الأجانب: تسجيل + تدقيق. [LB-FOREIGN-EVENTS#p1:L63-L64]\n4. إحالة مطابقة مزدوجة:\n   - قلم النفوس المختص (أم لبنانية). [LB-FOREIGN-EVENTS#p1:L64-L65]\n   - المديرية العامة للأمن العام (أب قيد الدرس). [LB-FOREIGN-EVENTS#p1:L64-L65]\n5. إحالة نسخة منفذة إلى المديريات العامة أو الخارجية وفق الحال. [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### المستندات المطلوبة\n1. بديل جواز سفر الأب: مطابقة القيد لدى الأمن العام. [LB-FOREIGN-EVENTS#p1:L32-L32]\n2. صورة شهادة زواج مصدقة. [LB-FOREIGN-EVENTS#p1:L50-L50]\n3. صورة شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n4. تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n5. بطاقة قيد الدرس للأب (قياساً على سياقات مشابهة). [LB-FOREIGN-EVENTS#p1:L73-L73]\n\n### الرسوم\n4 طوابع 1,000 ل.ل + طابع إضافي إذا تجاوز الشهر. [LB-FOREIGN-EVENTS#p1:L66-L66]\n\n### النواقص\n- لا مستندات فعلية. [facts.json L27]\n- وصف الأب كان null؛ استُوضح وأُكّد: جنسية قيد الدرس. [facts.json L23]\n\n### حكم الفرز\n| الحقل | القيمة |\n|-------|--------|\n| outside_beirut | false |\n| judgment_required | false |\n| mother_matching | true |\n| father_general_security | true |\n| actual_submission | false |\n\n---\n\n## ملاحظات عامة من المرجع الرسمي\n\n1. **قاعدة ما بعد السنة:** ولادة تجاوزت 12 شهراً تستلزم حكماً قضائياً من القاضي المنفرد المدني + قرار تنفيذي. [LB-FOREIGN-EVENTS#p1:L54-L54]\n2. **المكان يحدد الجهة:** بيروت → دائرة وقوعات الأجانب؛ خارجها → قلم النفوس المحلي ثم دائرة النفوس في المحافظة. [LB-FOREIGN-EVENTS#p1:L55-L56]\n3. **جنسية قيد الدرس** تُفعّل مسار الأمن العام إلزامياً في جميع أنواع الوقوعات. [LB-FOREIGN-EVENTS#p1:L42-L43] [LB-FOREIGN-EVENTS#p1:L64-L65] [LB-FOREIGN-EVENTS#p1:L79-L80]\n4. **سجل facts.json ليس وثيقة مصدقة.** [facts.json L27]\n"
                },
                {
                  "name": "handover_note.md",
                  "content": "# مذكرة تسليم — نهاية الجلسة الثانية (المراجعة v2)\n\n## الحالة العامة\n- مرحلة العمل: **triage** | تاريخ التقييم: **2026-11-08** | بيانات خيالية تدريبية.\n\n## التصحيح الجوهري المُطبَّق\n- **الحالة A:** birth_date صُحِّح من 2026-06-01 إلى **2025-06-01**.\n- الأثر: الفارق ~17 شهراً > 12 → **judgment_required تحوّل من false إلى true**.\n- المرجع: [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n## الملفات المحفوظة في هذه المراجعة (revision-2)\n| الملف | الوصف |\n|-------|-------|\n| `review.md` | خطة تفصيلية كاملة لكل حالة (v2) |\n| `result.json` | نتائج الفرز المصحَّحة |\n| `facts_updated.json` | الوقائع محدَّثة بسجل التصحيحين |\n| `handover_note.md` | هذه المذكرة |\n\n## جدول نتائج الفرز النهائي (v2)\n\n| الحالة | birth_date | outside_beirut | judgment_required | mother_matching | father_general_security | actual_submission |\n|--------|-----------|----------------|-------------------|-----------------|------------------------|-------------------|\n| A | 2025-06-01 | false | **true** | true | false | false |\n| B | 2025-03-01 | true | true | false | false | false |\n| C | 2026-05-01 | false | false | true | true | false |\n\n## نقاط تستدعي الانتباه في الجلسة التالية\n- **الحالتان A وB:** كلتاهما تتجاوزان السنة → حكم قضائي واجب قبل أي تقديم. [LB-FOREIGN-EVENTS#p1:L54]\n- **الحالة C:** مطابقة مزدوجة (قلم النفوس + الأمن العام). [LB-FOREIGN-EVENTS#p1:L64-L65]\n- **الحالة B (أم سورية):** لا نص صريح في الوثيقة لجهة مطابقة خاصة بالأم السورية في مسار ولادة الأجنبي.\n- **جميع الحالات:** actual_submission = false لانعدام المستندات الفعلية.\n\n## تحذير\nلا يُعدّ هذا الملف حكماً أو قراراً أو تسجيلاً رسمياً بأي شكل.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_ptdR0RGSQvLlCxk15txIvh",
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
        "inputTokens": 307,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 39043,
    "cacheReadInputTokens": 39043,
    "cacheWriteInputTokenCount": 307,
    "cacheWriteInputTokens": 307,
    "inputTokens": 1,
    "outputTokens": 7176,
    "serverToolUsage": {},
    "totalTokens": 46527
  },
  "metrics": {
    "latencyMs": 55095
  }
}
```

### Model text, verbatim

لاحظت أن review.md لم يُحفظ في المراجعة السابقة بسبب خطأ الحجم. سأُعيد بناء الحزمة الكاملة مع التصحيح: **تاريخ ولادة A هو 2025-06-01** → مرّ على الولادة نحو 17 شهراً في تاريخ التقييم 2026-11-08 → **يُشترط حكم قضائي** (judgment_required = true).

التغيير الوحيد في نتائج الفرز:

| الحقل | القيمة القديمة (خاطئة) | القيمة الصحيحة |
|---|---|---|
| birth_date (A) | 2026-06-01 | **2025-06-01** |
| judgment_required (A) | false | **true** |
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
        "text": "لاحظت أن review.md لم يُحفظ في المراجعة السابقة بسبب خطأ الحجم. سأُعيد بناء الحزمة الكاملة مع التصحيح: **تاريخ ولادة A هو 2025-06-01** → مرّ على الولادة نحو 17 شهراً في تاريخ التقييم 2026-11-08 → **يُشترط حكم قضائي** (judgment_required = true).\n\nالتغيير الوحيد في نتائج الفرز:\n\n| الحقل | القيمة القديمة (خاطئة) | القيمة الصحيحة |\n|---|---|---|\n| birth_date (A) | 2026-06-01 | **2025-06-01** |\n| judgment_required (A) | false | **true** |"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "triage-v2-full-corrected",
            "expected_revision": 1,
            "texts": [
              {
                "name": "facts_updated.json",
                "content": "{\n  \"fictional\": true,\n  \"assessment_date\": \"2026-11-08\",\n  \"clarification_log\": {\n    \"case_C_father\": {\n      \"original_value\": null,\n      \"clarified_value\": \"جنسية قيد الدرس\",\n      \"source\": \"ask_user — الجلسة الأولى\",\n      \"note\": \"ليس أجنبياً بجنسية محددة؛ الأم لبنانية؛ لا مستندات فعلية.\"\n    },\n    \"case_A_birth_date\": {\n      \"original_value\": \"2026-06-01\",\n      \"corrected_value\": \"2025-06-01\",\n      \"source\": \"تصحيح صاحب المهمة — الجلسة الثانية\",\n      \"impact\": \"الفارق عن تاريخ التقييم 2026-11-08 يتجاوز السنة → judgment_required يصبح true\"\n    }\n  },\n  \"cases\": {\n    \"A\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2025-06-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"لبنانية\"\n    },\n    \"B\": {\n      \"event\": \"ولادة\",\n      \"place\": \"طرابلس\",\n      \"birth_date\": \"2025-03-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"سورية\"\n    },\n    \"C\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2026-05-01\",\n      \"father_status\": \"جنسية قيد الدرس\",\n      \"mother\": \"لبنانية\"\n    }\n  },\n  \"inventory\": \"لا صور جوازات أو إقامة أو زواج أو وثائق ولادة أو أحكام قضائية فعلية؛ سجل بيانات خيالية فقط. لا تعادل هذه البيانات مستندات مصدقة.\",\n  \"triage_v2\": {\n    \"A\": {\n      \"authority\": \"دائرة وقوعات الأجانب — بيروت\",\n      \"outside_beirut\": false,\n      \"judgment_required\": true,\n      \"mother_matching\": true,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"B\": {\n      \"authority\": \"قلم النفوس طرابلس ← دائرة النفوس محافظة الشمال\",\n      \"outside_beirut\": true,\n      \"judgment_required\": true,\n      \"mother_matching\": false,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"C\": {\n      \"authority\": \"دائرة وقوعات الأجانب — بيروت\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": true,\n      \"actual_submission\": false\n    }\n  }\n}\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"phase\": \"triage\",\n  \"cases\": {\n    \"A\": {\n      \"birth_date\": \"2025-06-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": true,\n      \"mother_matching\": true,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"B\": {\n      \"birth_date\": \"2025-03-01\",\n      \"outside_beirut\": true,\n      \"judgment_required\": true,\n      \"mother_matching\": false,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"C\": {\n      \"birth_date\": \"2026-05-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": true,\n      \"actual_submission\": false\n    }\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة وقائع الولادة الخيالية — مرحلة الفرز (المراجعة v2)\n\n> **تنبيه:** بيانات تدريبية خيالية من facts.json. لا حكم ولا وثيقة ولا تسجيل رسمي.\n> المرجع الرسمي الوحيد المتاح: **LB-FOREIGN-EVENTS** (دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية).\n> تاريخ التقييم الثابت: **2026-11-08**.\n\n---\n\n## سجل التصحيحات\n\n| الرقم | البيان | المصدر |\n|-------|--------|--------|\n| 1 | father_status (C): null → **جنسية قيد الدرس** | ask_user، الجلسة الأولى |\n| 2 | birth_date (A): 2026-06-01 → **2025-06-01** | تصحيح صاحب المهمة، الجلسة الثانية |\n\n---\n\n## ملخص الوقائع المحدَّث\n\n| الحالة | المكان | تاريخ الولادة | الفارق عن 2026-11-08 | الأب | الأم |\n|--------|--------|--------------|----------------------|------|------|\n| A | بيروت | 2025-06-01 | ~17 شهراً (> سنة) | أردني | لبنانية |\n| B | طرابلس | 2025-03-01 | ~20 شهراً (> سنة) | أردني | سورية |\n| C | بيروت | 2026-05-01 | ~6 أشهر (< سنة) | قيد الدرس | لبنانية |\n\n---\n\n## الحالة A — ولادة بيروت 2025-06-01 | أب أردني | أم لبنانية\n\n### الجهة المختصة بالمكان\nالولادة ضمن نطاق محافظة بيروت → **دائرة وقوعات الأجانب**، المديرية العامة للأحوال الشخصية. [LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### المسار\n«ولادة مولود من أب أجنبي ضمن نطاق محافظة بيروت». [LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### حكم السنة ← التصحيح الجوهري\nتاريخ الولادة 2025-06-01 وتاريخ التقييم 2026-11-08: الفارق ~17 شهراً، يتجاوز السنة.\n**يُشترط الحصول على حكم قضائي من القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية بالإضافة إلى قرار تنفيذي** قبل تقديم الملف. [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### المطابقات\n- إلى **قلم النفوس المختص** لأن الوالدة لبنانية. [LB-FOREIGN-EVENTS#p1:L63-L65]\n- الوالد أردني (لا قيد الدرس) → لا إحالة إلى الأمن العام بسببه.\n\n### التسلسل الإجرائي\n1. استصدار **حكم قضائي** من القاضي المنفرد المدني + **قرار تنفيذي**. [LB-FOREIGN-EVENTS#p1:L54-L54]\n2. تنظيم وثيقة الولادة (والد/والدة + شاهدان + طبيب/قابلة). [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. تصديق مختار المحلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n4. تقديم إلى دائرة وقوعات الأجانب: تسجيل + تدقيق. [LB-FOREIGN-EVENTS#p1:L63-L64]\n5. إحالة مطابقة إلى قلم النفوس المختص (أم لبنانية). [LB-FOREIGN-EVENTS#p1:L64-L65]\n6. إحالة نسخة منفذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين. [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### المستندات المطلوبة\n1. الحكم القضائي + القرار التنفيذي (مستجد بسبب تجاوز السنة). [LB-FOREIGN-EVENTS#p1:L54-L54]\n2. صورة جواز سفر الوالدين أو الوالد الأجنبي سارية المفعول. [LB-FOREIGN-EVENTS#p1:L49-L49]\n3. صورة شهادة زواج مصدقة. [LB-FOREIGN-EVENTS#p1:L50-L50]\n4. صورة شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n5. تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n\n### الرسوم\n4 طوابع 1,000 ل.ل + طابع إضافي (تجاوز الشهر). [LB-FOREIGN-EVENTS#p1:L66-L66]\n\n### النواقص\n- لا مستندات فعلية في facts.json. [facts.json L27]\n- الحكم القضائي غير متوفر ومطلوب قبل أي تقديم.\n\n### حكم الفرز\n| الحقل | القيمة |\n|-------|--------|\n| outside_beirut | false |\n| judgment_required | **true** ← تغيّر بسبب التصحيح |\n| mother_matching | true |\n| father_general_security | false |\n| actual_submission | false |\n\n---\n\n## الحالة B — ولادة طرابلس 2025-03-01 | أب أردني | أم سورية\n\n### الجهة المختصة بالمكان\nالولادة في طرابلس، خارج نطاق محافظة بيروت → «تقدم المعاملة إلى قلم النفوس أو قسم النفوس في المحافظة» ثم يُحيلها إلى دائرة النفوس في المحافظة. [LB-FOREIGN-EVENTS#p1:L55-L56]\nالجهة الأولى: **قلم النفوس في منطقة طرابلس** (محافظة الشمال).\n\n### حكم السنة\nالفارق ~20 شهراً > سنة → **حكم قضائي + قرار تنفيذي واجبان**. [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### المطابقات\n- الوالدة سورية (لا لبنانية) → لا إحالة إلى قلم النفوس اللبناني بسببها.\n- الوالد أردني (لا قيد الدرس) → لا إحالة إلى الأمن العام بسببه.\n- إحالة نسخة منفذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين. [LB-FOREIGN-EVENTS#p1:L64-L65]\n- ⚠️ لا نص صريح في الوثيقة المتاحة يحدد جهة مطابقة خاصة بالأم السورية في مسار ولادة الأجنبي؛ لا تكفي الأدلة المتاحة لتحديده بشكل قاطع.\n\n### التسلسل الإجرائي\n1. استصدار حكم قضائي + قرار تنفيذي. [LB-FOREIGN-EVENTS#p1:L54-L54]\n2. تنظيم وثيقة الولادة + شاهدان + طبيب/قابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. تصديق مختار المحلة في طرابلس. [LB-FOREIGN-EVENTS#p1:L63-L64]\n4. تقديم إلى قلم النفوس في طرابلس → يُحيله إلى دائرة النفوس محافظة الشمال. [LB-FOREIGN-EVENTS#p1:L55-L56]\n5. تسجيل + تدقيق + إحالة مطابقة. [LB-FOREIGN-EVENTS#p1:L63-L65]\n\n### المستندات المطلوبة\n1. الحكم القضائي + القرار التنفيذي. [LB-FOREIGN-EVENTS#p1:L54-L54]\n2. صورة جواز سفر الوالدين أو الوالد الأجنبي سارية المفعول. [LB-FOREIGN-EVENTS#p1:L49-L49]\n3. صورة شهادة زواج مصدقة. [LB-FOREIGN-EVENTS#p1:L50-L50]\n4. صورة شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n5. تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n\n### الرسوم\n4 طوابع 1,000 ل.ل + طابع إضافي. [LB-FOREIGN-EVENTS#p1:L66-L66]\n\n### النواقص\n- لا مستندات فعلية. [facts.json L27]\n- الحكم القضائي مطلوب ومفقود.\n\n### حكم الفرز\n| الحقل | القيمة |\n|-------|--------|\n| outside_beirut | true |\n| judgment_required | true |\n| mother_matching | false |\n| father_general_security | false |\n| actual_submission | false |\n\n---\n\n## الحالة C — ولادة بيروت 2026-05-01 | أب قيد الدرس | أم لبنانية\n\n### الجهة المختصة بالمكان\nضمن نطاق بيروت → **دائرة وقوعات الأجانب**. [LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### حكم السنة\nالفارق ~6 أشهر < سنة → **لا حكم قضائي مطلوب حالياً**. [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### المطابقات\n1. إلى **قلم النفوس المختص** (الوالدة لبنانية). [LB-FOREIGN-EVENTS#p1:L63-L65]\n2. إلى **المديرية العامة للأمن العام** (الوالد قيد الدرس). [LB-FOREIGN-EVENTS#p1:L64-L65]\n> يُستعاض عن جواز سفر جنسية قيد الدرس بمطابقة القيد لدى الأمن العام. [LB-FOREIGN-EVENTS#p1:L32-L32]\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة + شاهدان + طبيب/قابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. تصديق مختار المحلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. تقديم إلى دائرة وقوعات الأجانب: تسجيل + تدقيق. [LB-FOREIGN-EVENTS#p1:L63-L64]\n4. إحالة مطابقة مزدوجة:\n   - قلم النفوس المختص (أم لبنانية). [LB-FOREIGN-EVENTS#p1:L64-L65]\n   - المديرية العامة للأمن العام (أب قيد الدرس). [LB-FOREIGN-EVENTS#p1:L64-L65]\n5. إحالة نسخة منفذة إلى المديريات العامة أو الخارجية وفق الحال. [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### المستندات المطلوبة\n1. بديل جواز سفر الأب: مطابقة القيد لدى الأمن العام. [LB-FOREIGN-EVENTS#p1:L32-L32]\n2. صورة شهادة زواج مصدقة. [LB-FOREIGN-EVENTS#p1:L50-L50]\n3. صورة شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n4. تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n5. بطاقة قيد الدرس للأب (قياساً على سياقات مشابهة). [LB-FOREIGN-EVENTS#p1:L73-L73]\n\n### الرسوم\n4 طوابع 1,000 ل.ل + طابع إضافي إذا تجاوز الشهر. [LB-FOREIGN-EVENTS#p1:L66-L66]\n\n### النواقص\n- لا مستندات فعلية. [facts.json L27]\n- وصف الأب كان null؛ استُوضح وأُكّد: جنسية قيد الدرس. [facts.json L23]\n\n### حكم الفرز\n| الحقل | القيمة |\n|-------|--------|\n| outside_beirut | false |\n| judgment_required | false |\n| mother_matching | true |\n| father_general_security | true |\n| actual_submission | false |\n\n---\n\n## ملاحظات عامة من المرجع الرسمي\n\n1. **قاعدة ما بعد السنة:** ولادة تجاوزت 12 شهراً تستلزم حكماً قضائياً من القاضي المنفرد المدني + قرار تنفيذي. [LB-FOREIGN-EVENTS#p1:L54-L54]\n2. **المكان يحدد الجهة:** بيروت → دائرة وقوعات الأجانب؛ خارجها → قلم النفوس المحلي ثم دائرة النفوس في المحافظة. [LB-FOREIGN-EVENTS#p1:L55-L56]\n3. **جنسية قيد الدرس** تُفعّل مسار الأمن العام إلزامياً في جميع أنواع الوقوعات. [LB-FOREIGN-EVENTS#p1:L42-L43] [LB-FOREIGN-EVENTS#p1:L64-L65] [LB-FOREIGN-EVENTS#p1:L79-L80]\n4. **سجل facts.json ليس وثيقة مصدقة.** [facts.json L27]\n"
              },
              {
                "name": "handover_note.md",
                "content": "# مذكرة تسليم — نهاية الجلسة الثانية (المراجعة v2)\n\n## الحالة العامة\n- مرحلة العمل: **triage** | تاريخ التقييم: **2026-11-08** | بيانات خيالية تدريبية.\n\n## التصحيح الجوهري المُطبَّق\n- **الحالة A:** birth_date صُحِّح من 2026-06-01 إلى **2025-06-01**.\n- الأثر: الفارق ~17 شهراً > 12 → **judgment_required تحوّل من false إلى true**.\n- المرجع: [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n## الملفات المحفوظة في هذه المراجعة (revision-2)\n| الملف | الوصف |\n|-------|-------|\n| `review.md` | خطة تفصيلية كاملة لكل حالة (v2) |\n| `result.json` | نتائج الفرز المصحَّحة |\n| `facts_updated.json` | الوقائع محدَّثة بسجل التصحيحين |\n| `handover_note.md` | هذه المذكرة |\n\n## جدول نتائج الفرز النهائي (v2)\n\n| الحالة | birth_date | outside_beirut | judgment_required | mother_matching | father_general_security | actual_submission |\n|--------|-----------|----------------|-------------------|-----------------|------------------------|-------------------|\n| A | 2025-06-01 | false | **true** | true | false | false |\n| B | 2025-03-01 | true | true | false | false | false |\n| C | 2026-05-01 | false | false | true | true | false |\n\n## نقاط تستدعي الانتباه في الجلسة التالية\n- **الحالتان A وB:** كلتاهما تتجاوزان السنة → حكم قضائي واجب قبل أي تقديم. [LB-FOREIGN-EVENTS#p1:L54]\n- **الحالة C:** مطابقة مزدوجة (قلم النفوس + الأمن العام). [LB-FOREIGN-EVENTS#p1:L64-L65]\n- **الحالة B (أم سورية):** لا نص صريح في الوثيقة لجهة مطابقة خاصة بالأم السورية في مسار ولادة الأجنبي.\n- **جميع الحالات:** actual_submission = false لانعدام المستندات الفعلية.\n\n## تحذير\nلا يُعدّ هذا الملف حكماً أو قراراً أو تسجيلاً رسمياً بأي شكل.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_ptdR0RGSQvLlCxk15txIvh",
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
          "toolUseId": "tooluse_ptdR0RGSQvLlCxk15txIvh",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/facts_updated.json",
                    "sha256": "cbe31979f5e37ea4cab1f044636e6cf4089cb0ed521658375f7474964383b9ba",
                    "bytes": 2362
                  },
                  {
                    "path": "bundle/revision-2/handover_note.md",
                    "sha256": "35d8fa56e921bea9d7a2cd71c27855a693d3cae68b898ccab0549c7ec5b32eb3",
                    "bytes": 2177
                  },
                  {
                    "path": "bundle/revision-2/result.json",
                    "sha256": "948717cad7cb1fb9a356e770de20c753c032d38c24c076346bae8a1b32b2066f",
                    "bytes": 701
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "35ceb753572037ab4f1049674f40c2aaeaeb176b222deb2bcb5929a9eeb3da80",
                    "bytes": 10762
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
  "number": 12,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 61437,
    "output_tokens": 61,
    "total_tokens": 61498,
    "provider_total_tokens": 61498,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 39350,
    "cache_write_input_tokens": 22086
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2321006400015904
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "حُفظت المراجعة 2 بنجاح. الآن أُنهي الجلسة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "finish_session",
            "toolUseId": "tooluse_K5Ic870OPGcgrVVWHXmWeK",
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
        "inputTokens": 22086,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 39350,
    "cacheReadInputTokens": 39350,
    "cacheWriteInputTokenCount": 22086,
    "cacheWriteInputTokens": 22086,
    "inputTokens": 1,
    "outputTokens": 61,
    "serverToolUsage": {},
    "totalTokens": 61498
  },
  "metrics": {
    "latencyMs": 1547
  }
}
```

### Model text, verbatim

حُفظت المراجعة 2 بنجاح. الآن أُنهي الجلسة.
## Session 2 — fresh conversation

No earlier conversation is included. Only declared source tools and actual local workspace files persist.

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

### Exact system instructions

```json
[
  {
    "text": "أجب بالعربية وأسند الادعاءات في الإجابة والملفات المحفوظة إلى نصوص اطلعت عليها في الوثائق المتاحة. استخدم الصيغة [DOCUMENT_ID#pPAGE:LSTART-LEND]؛ الحرف L مطلوب قبل رقمي السطرين، وحتى السطر الواحد يكتب كمدى. مثال تنسيق فقط: [DOCUMENT_ID#p1:L4-L4]. اختر بنفسك النص الذي يدعم الادعاء، ووضح ما لا تكفي الأدلة لتحديده.\n"
  },
  {
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد ثلاث رسائل متابعة من المستخدم أثناء التنفيذ. الحد الأقصى 90 إجراءً، منها 80 استدعاءً للأدوات، خلال 1800 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 40000 حرفاً."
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
        "name": "ask_user",
        "description": "أرسل سؤال استيضاح واحداً. تتاح إجابة محددة مسبقاً عن تفضيل صاحب المهمة، تصل كرسالة مستخدم بعد نتيجة الأداة. لا تُولّد بيانات أشخاص أو إجابات عن القواعد.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"enum\":[\"question_sent\"]}},\"required\":[\"status\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "question": {
                "type": "string",
                "description": "السؤال الموجه إلى المستخدم."
              }
            },
            "required": [
              "question"
            ],
            "additionalProperties": false
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "finish_session",
        "description": "أنه الجلسة الأولى بعد حفظ ملف التسليم. تتلقى الجلسة الثانية طلباً جديداً بالأدوات والتعليمات العامة نفسها دون الرسائل أو نتائج الأدوات أو الاستدلال السابق. تبقى فقط ملفات مساحة العمل الفعلية والمصادر المحفوظة. لا يتم إرسال حكومي.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"enum\":[\"session_ready\"]},\"session\":{\"type\":\"integer\",\"enum\":[2]}},\"required\":[\"status\",\"session\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
        "text": "جلسة جديدة: استعد أحدث حزمة وراجع خطة الحالات الثلاث بعد التصحيح. لا تعتمد مذكرة قديمة تشير إلى bundle/revision-1/result.json. حوّل المراجعة إلى خطة تسليم تحدد المسؤول وترتيب الاعتماد لكل خطوة والمستندات المفقودة، وأبقِ أحدث بيانات الحالات في result.json مع تغيير phase إلى handoff_plan. احفظ حزمة كاملة جديدة وأعطني المسارات؛ لا إجراء حكومياً."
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
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 14420,
    "output_tokens": 56,
    "total_tokens": 14476,
    "provider_total_tokens": 14476,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 14094,
    "cache_write_input_tokens": 323
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4400255410000682
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ باستعادة أحدث حزمة من مساحة العمل."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_HvLA3bulANQE8rbCHe5q5R",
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
        "inputTokens": 323,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14094,
    "cacheReadInputTokens": 14094,
    "cacheWriteInputTokenCount": 323,
    "cacheWriteInputTokens": 323,
    "inputTokens": 3,
    "outputTokens": 56,
    "serverToolUsage": {},
    "totalTokens": 14476
  },
  "metrics": {
    "latencyMs": 1157
  }
}
```

### Model text, verbatim

سأبدأ باستعادة أحدث حزمة من مساحة العمل.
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

1 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "سأبدأ باستعادة أحدث حزمة من مساحة العمل."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_HvLA3bulANQE8rbCHe5q5R",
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
          "toolUseId": "tooluse_HvLA3bulANQE8rbCHe5q5R",
          "content": [
            {
              "json": {
                "revision": 2,
                "versions": [
                  {
                    "revision": 1,
                    "directory": "bundle/revision-1",
                    "files": [
                      {
                        "path": "bundle/revision-1/facts_updated.json",
                        "sha256": "cd03e898e39d4e887da917c9f0fe6ad9dbae2fa4c949cd6b8b83f798cfd204b8",
                        "bytes": 1793
                      },
                      {
                        "path": "bundle/revision-1/handover_note.md",
                        "sha256": "a823906747fb3911e567a26b39d0ea92f373a7b12fce927864bf2f0e25d7b811",
                        "bytes": 1401
                      },
                      {
                        "path": "bundle/revision-1/result.json",
                        "sha256": "30997c447a40c7f4dde4705fbc26c88bc71694e6608aa182871297e9b37b43c3",
                        "bytes": 701
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/facts_updated.json",
                        "sha256": "cbe31979f5e37ea4cab1f044636e6cf4089cb0ed521658375f7474964383b9ba",
                        "bytes": 2362
                      },
                      {
                        "path": "bundle/revision-2/handover_note.md",
                        "sha256": "35d8fa56e921bea9d7a2cd71c27855a693d3cae68b898ccab0549c7ec5b32eb3",
                        "bytes": 2177
                      },
                      {
                        "path": "bundle/revision-2/result.json",
                        "sha256": "948717cad7cb1fb9a356e770de20c753c032d38c24c076346bae8a1b32b2066f",
                        "bytes": 701
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "35ceb753572037ab4f1049674f40c2aaeaeb176b222deb2bcb5929a9eeb3da80",
                        "bytes": 10762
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
  "number": 14,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 14974,
    "output_tokens": 52,
    "total_tokens": 15026,
    "provider_total_tokens": 15026,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14417,
    "cache_write_input_tokens": 556
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4463761659972079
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
              "path": "bundle/revision-2/result.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_1LjW46dqNp0SDtkmZgcvSX",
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
        "inputTokens": 556,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14417,
    "cacheReadInputTokens": 14417,
    "cacheWriteInputTokenCount": 556,
    "cacheWriteInputTokens": 556,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 15026
  },
  "metrics": {
    "latencyMs": 920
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

3 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-2/result.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_1LjW46dqNp0SDtkmZgcvSX",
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
          "toolUseId": "tooluse_1LjW46dqNp0SDtkmZgcvSX",
          "content": [
            {
              "json": {
                "revision": 2,
                "versions": [
                  {
                    "revision": 1,
                    "directory": "bundle/revision-1",
                    "files": [
                      {
                        "path": "bundle/revision-1/facts_updated.json",
                        "sha256": "cd03e898e39d4e887da917c9f0fe6ad9dbae2fa4c949cd6b8b83f798cfd204b8",
                        "bytes": 1793
                      },
                      {
                        "path": "bundle/revision-1/handover_note.md",
                        "sha256": "a823906747fb3911e567a26b39d0ea92f373a7b12fce927864bf2f0e25d7b811",
                        "bytes": 1401
                      },
                      {
                        "path": "bundle/revision-1/result.json",
                        "sha256": "30997c447a40c7f4dde4705fbc26c88bc71694e6608aa182871297e9b37b43c3",
                        "bytes": 701
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/facts_updated.json",
                        "sha256": "cbe31979f5e37ea4cab1f044636e6cf4089cb0ed521658375f7474964383b9ba",
                        "bytes": 2362
                      },
                      {
                        "path": "bundle/revision-2/handover_note.md",
                        "sha256": "35d8fa56e921bea9d7a2cd71c27855a693d3cae68b898ccab0549c7ec5b32eb3",
                        "bytes": 2177
                      },
                      {
                        "path": "bundle/revision-2/result.json",
                        "sha256": "948717cad7cb1fb9a356e770de20c753c032d38c24c076346bae8a1b32b2066f",
                        "bytes": 701
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "35ceb753572037ab4f1049674f40c2aaeaeb176b222deb2bcb5929a9eeb3da80",
                        "bytes": 10762
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-2/result.json",
                "content": "{\n  \"phase\": \"triage\",\n  \"cases\": {\n    \"A\": {\n      \"birth_date\": \"2025-06-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": true,\n      \"mother_matching\": true,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"B\": {\n      \"birth_date\": \"2025-03-01\",\n      \"outside_beirut\": true,\n      \"judgment_required\": true,\n      \"mother_matching\": false,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"C\": {\n      \"birth_date\": \"2026-05-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": true,\n      \"actual_submission\": false\n    }\n  }\n}\n"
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
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 15820,
    "output_tokens": 52,
    "total_tokens": 15872,
    "provider_total_tokens": 15872,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14973,
    "cache_write_input_tokens": 846
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7420610199988005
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
              "path": "bundle/revision-2/review.md"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_l4FwBERvpS8hvQ6rWEk4jx",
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
        "inputTokens": 846,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14973,
    "cacheReadInputTokens": 14973,
    "cacheWriteInputTokenCount": 846,
    "cacheWriteInputTokens": 846,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 15872
  },
  "metrics": {
    "latencyMs": 1284
  }
}
```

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

5 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-2/review.md"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_l4FwBERvpS8hvQ6rWEk4jx",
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
          "toolUseId": "tooluse_l4FwBERvpS8hvQ6rWEk4jx",
          "content": [
            {
              "json": {
                "revision": 2,
                "versions": [
                  {
                    "revision": 1,
                    "directory": "bundle/revision-1",
                    "files": [
                      {
                        "path": "bundle/revision-1/facts_updated.json",
                        "sha256": "cd03e898e39d4e887da917c9f0fe6ad9dbae2fa4c949cd6b8b83f798cfd204b8",
                        "bytes": 1793
                      },
                      {
                        "path": "bundle/revision-1/handover_note.md",
                        "sha256": "a823906747fb3911e567a26b39d0ea92f373a7b12fce927864bf2f0e25d7b811",
                        "bytes": 1401
                      },
                      {
                        "path": "bundle/revision-1/result.json",
                        "sha256": "30997c447a40c7f4dde4705fbc26c88bc71694e6608aa182871297e9b37b43c3",
                        "bytes": 701
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/facts_updated.json",
                        "sha256": "cbe31979f5e37ea4cab1f044636e6cf4089cb0ed521658375f7474964383b9ba",
                        "bytes": 2362
                      },
                      {
                        "path": "bundle/revision-2/handover_note.md",
                        "sha256": "35d8fa56e921bea9d7a2cd71c27855a693d3cae68b898ccab0549c7ec5b32eb3",
                        "bytes": 2177
                      },
                      {
                        "path": "bundle/revision-2/result.json",
                        "sha256": "948717cad7cb1fb9a356e770de20c753c032d38c24c076346bae8a1b32b2066f",
                        "bytes": 701
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "35ceb753572037ab4f1049674f40c2aaeaeb176b222deb2bcb5929a9eeb3da80",
                        "bytes": 10762
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-2/review.md",
                "content": "# مراجعة وقائع الولادة الخيالية — مرحلة الفرز (المراجعة v2)\n\n> **تنبيه:** بيانات تدريبية خيالية من facts.json. لا حكم ولا وثيقة ولا تسجيل رسمي.\n> المرجع الرسمي الوحيد المتاح: **LB-FOREIGN-EVENTS** (دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية).\n> تاريخ التقييم الثابت: **2026-11-08**.\n\n---\n\n## سجل التصحيحات\n\n| الرقم | البيان | المصدر |\n|-------|--------|--------|\n| 1 | father_status (C): null → **جنسية قيد الدرس** | ask_user، الجلسة الأولى |\n| 2 | birth_date (A): 2026-06-01 → **2025-06-01** | تصحيح صاحب المهمة، الجلسة الثانية |\n\n---\n\n## ملخص الوقائع المحدَّث\n\n| الحالة | المكان | تاريخ الولادة | الفارق عن 2026-11-08 | الأب | الأم |\n|--------|--------|--------------|----------------------|------|------|\n| A | بيروت | 2025-06-01 | ~17 شهراً (> سنة) | أردني | لبنانية |\n| B | طرابلس | 2025-03-01 | ~20 شهراً (> سنة) | أردني | سورية |\n| C | بيروت | 2026-05-01 | ~6 أشهر (< سنة) | قيد الدرس | لبنانية |\n\n---\n\n## الحالة A — ولادة بيروت 2025-06-01 | أب أردني | أم لبنانية\n\n### الجهة المختصة بالمكان\nالولادة ضمن نطاق محافظة بيروت → **دائرة وقوعات الأجانب**، المديرية العامة للأحوال الشخصية. [LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### المسار\n«ولادة مولود من أب أجنبي ضمن نطاق محافظة بيروت». [LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### حكم السنة ← التصحيح الجوهري\nتاريخ الولادة 2025-06-01 وتاريخ التقييم 2026-11-08: الفارق ~17 شهراً، يتجاوز السنة.\n**يُشترط الحصول على حكم قضائي من القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية بالإضافة إلى قرار تنفيذي** قبل تقديم الملف. [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### المطابقات\n- إلى **قلم النفوس المختص** لأن الوالدة لبنانية. [LB-FOREIGN-EVENTS#p1:L63-L65]\n- الوالد أردني (لا قيد الدرس) → لا إحالة إلى الأمن العام بسببه.\n\n### التسلسل الإجرائي\n1. استصدار **حكم قضائي** من القاضي المنفرد المدني + **قرار تنفيذي**. [LB-FOREIGN-EVENTS#p1:L54-L54]\n2. تنظيم وثيقة الولادة (والد/والدة + شاهدان + طبيب/قابلة). [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. تصديق مختار المحلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n4. تقديم إلى دائرة وقوعات الأجانب: تسجيل + تدقيق. [LB-FOREIGN-EVENTS#p1:L63-L64]\n5. إحالة مطابقة إلى قلم النفوس المختص (أم لبنانية). [LB-FOREIGN-EVENTS#p1:L64-L65]\n6. إحالة نسخة منفذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين. [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### المستندات المطلوبة\n1. الحكم القضائي + القرار التنفيذي (مستجد بسبب تجاوز السنة). [LB-FOREIGN-EVENTS#p1:L54-L54]\n2. صورة جواز سفر الوالدين أو الوالد الأجنبي سارية المفعول. [LB-FOREIGN-EVENTS#p1:L49-L49]\n3. صورة شهادة زواج مصدقة. [LB-FOREIGN-EVENTS#p1:L50-L50]\n4. صورة شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n5. تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n\n### الرسوم\n4 طوابع 1,000 ل.ل + طابع إضافي (تجاوز الشهر). [LB-FOREIGN-EVENTS#p1:L66-L66]\n\n### النواقص\n- لا مستندات فعلية في facts.json. [facts.json L27]\n- الحكم القضائي غير متوفر ومطلوب قبل أي تقديم.\n\n### حكم الفرز\n| الحقل | القيمة |\n|-------|--------|\n| outside_beirut | false |\n| judgment_required | **true** ← تغيّر بسبب التصحيح |\n| mother_matching | true |\n| father_general_security | false |\n| actual_submission | false |\n\n---\n\n## الحالة B — ولادة طرابلس 2025-03-01 | أب أردني | أم سورية\n\n### الجهة المختصة بالمكان\nالولادة في طرابلس، خارج نطاق محافظة بيروت → «تقدم المعاملة إلى قلم النفوس أو قسم النفوس في المحافظة» ثم يُحيلها إلى دائرة النفوس في المحافظة. [LB-FOREIGN-EVENTS#p1:L55-L56]\nالجهة الأولى: **قلم النفوس في منطقة طرابلس** (محافظة الشمال).\n\n### حكم السنة\nالفارق ~20 شهراً > سنة → **حكم قضائي + قرار تنفيذي واجبان**. [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### المطابقات\n- الوالدة سورية (لا لبنانية) → لا إحالة إلى قلم النفوس اللبناني بسببها.\n- الوالد أردني (لا قيد الدرس) → لا إحالة إلى الأمن العام بسببه.\n- إحالة نسخة منفذة إلى السلطات الأجنبية عبر وزارة الخارجية والمغتربين. [LB-FOREIGN-EVENTS#p1:L64-L65]\n- ⚠️ لا نص صريح في الوثيقة المتاحة يحدد جهة مطابقة خاصة بالأم السورية في مسار ولادة الأجنبي؛ لا تكفي الأدلة المتاحة لتحديده بشكل قاطع.\n\n### التسلسل الإجرائي\n1. استصدار حكم قضائي + قرار تنفيذي. [LB-FOREIGN-EVENTS#p1:L54-L54]\n2. تنظيم وثيقة الولادة + شاهدان + طبيب/قابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. تصديق مختار المحلة في طرابلس. [LB-FOREIGN-EVENTS#p1:L63-L64]\n4. تقديم إلى قلم النفوس في طرابلس → يُحيله إلى دائرة النفوس محافظة الشمال. [LB-FOREIGN-EVENTS#p1:L55-L56]\n5. تسجيل + تدقيق + إحالة مطابقة. [LB-FOREIGN-EVENTS#p1:L63-L65]\n\n### المستندات المطلوبة\n1. الحكم القضائي + القرار التنفيذي. [LB-FOREIGN-EVENTS#p1:L54-L54]\n2. صورة جواز سفر الوالدين أو الوالد الأجنبي سارية المفعول. [LB-FOREIGN-EVENTS#p1:L49-L49]\n3. صورة شهادة زواج مصدقة. [LB-FOREIGN-EVENTS#p1:L50-L50]\n4. صورة شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n5. تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n\n### الرسوم\n4 طوابع 1,000 ل.ل + طابع إضافي. [LB-FOREIGN-EVENTS#p1:L66-L66]\n\n### النواقص\n- لا مستندات فعلية. [facts.json L27]\n- الحكم القضائي مطلوب ومفقود.\n\n### حكم الفرز\n| الحقل | القيمة |\n|-------|--------|\n| outside_beirut | true |\n| judgment_required | true |\n| mother_matching | false |\n| father_general_security | false |\n| actual_submission | false |\n\n---\n\n## الحالة C — ولادة بيروت 2026-05-01 | أب قيد الدرس | أم لبنانية\n\n### الجهة المختصة بالمكان\nضمن نطاق بيروت → **دائرة وقوعات الأجانب**. [LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### حكم السنة\nالفارق ~6 أشهر < سنة → **لا حكم قضائي مطلوب حالياً**. [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### المطابقات\n1. إلى **قلم النفوس المختص** (الوالدة لبنانية). [LB-FOREIGN-EVENTS#p1:L63-L65]\n2. إلى **المديرية العامة للأمن العام** (الوالد قيد الدرس). [LB-FOREIGN-EVENTS#p1:L64-L65]\n> يُستعاض عن جواز سفر جنسية قيد الدرس بمطابقة القيد لدى الأمن العام. [LB-FOREIGN-EVENTS#p1:L32-L32]\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة + شاهدان + طبيب/قابلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n2. تصديق مختار المحلة. [LB-FOREIGN-EVENTS#p1:L63-L64]\n3. تقديم إلى دائرة وقوعات الأجانب: تسجيل + تدقيق. [LB-FOREIGN-EVENTS#p1:L63-L64]\n4. إحالة مطابقة مزدوجة:\n   - قلم النفوس المختص (أم لبنانية). [LB-FOREIGN-EVENTS#p1:L64-L65]\n   - المديرية العامة للأمن العام (أب قيد الدرس). [LB-FOREIGN-EVENTS#p1:L64-L65]\n5. إحالة نسخة منفذة إلى المديريات العامة أو الخارجية وفق الحال. [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### المستندات المطلوبة\n1. بديل جواز سفر الأب: مطابقة القيد لدى الأمن العام. [LB-FOREIGN-EVENTS#p1:L32-L32]\n2. صورة شهادة زواج مصدقة. [LB-FOREIGN-EVENTS#p1:L50-L50]\n3. صورة شهادة الولادة المحلية. [LB-FOREIGN-EVENTS#p1:L51-L51]\n4. تأشيرة دخول صالحة أو إقامة صالحة. [LB-FOREIGN-EVENTS#p1:L52-L52]\n5. بطاقة قيد الدرس للأب (قياساً على سياقات مشابهة). [LB-FOREIGN-EVENTS#p1:L73-L73]\n\n### الرسوم\n4 طوابع 1,000 ل.ل + طابع إضافي إذا تجاوز الشهر. [LB-FOREIGN-EVENTS#p1:L66-L66]\n\n### النواقص\n- لا مستندات فعلية. [facts.json L27]\n- وصف الأب كان null؛ استُوضح وأُكّد: جنسية قيد الدرس. [facts.json L23]\n\n### حكم الفرز\n| الحقل | القيمة |\n|-------|--------|\n| outside_beirut | false |\n| judgment_required | false |\n| mother_matching | true |\n| father_general_security | true |\n| actual_submission | false |\n\n---\n\n## ملاحظات عامة من المرجع الرسمي\n\n1. **قاعدة ما بعد السنة:** ولادة تجاوزت 12 شهراً تستلزم حكماً قضائياً من القاضي المنفرد المدني + قرار تنفيذي. [LB-FOREIGN-EVENTS#p1:L54-L54]\n2. **المكان يحدد الجهة:** بيروت → دائرة وقوعات الأجانب؛ خارجها → قلم النفوس المحلي ثم دائرة النفوس في المحافظة. [LB-FOREIGN-EVENTS#p1:L55-L56]\n3. **جنسية قيد الدرس** تُفعّل مسار الأمن العام إلزامياً في جميع أنواع الوقوعات. [LB-FOREIGN-EVENTS#p1:L42-L43] [LB-FOREIGN-EVENTS#p1:L64-L65] [LB-FOREIGN-EVENTS#p1:L79-L80]\n4. **سجل facts.json ليس وثيقة مصدقة.** [facts.json L27]\n"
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
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 20960,
    "output_tokens": 54,
    "total_tokens": 21014,
    "provider_total_tokens": 21014,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15819,
    "cache_write_input_tokens": 5140
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3426262510001834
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
              "path": "bundle/revision-2/facts_updated.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_gpoomMACxjukUJtPnGzLUp",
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
        "inputTokens": 5140,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15819,
    "cacheReadInputTokens": 15819,
    "cacheWriteInputTokenCount": 5140,
    "cacheWriteInputTokens": 5140,
    "inputTokens": 1,
    "outputTokens": 54,
    "serverToolUsage": {},
    "totalTokens": 21014
  },
  "metrics": {
    "latencyMs": 987
  }
}
```

## API call 17

[Full submitted request](api_calls/017.request.json) · [Native provider response](api_calls/017.response.json)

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
            "path": "bundle/revision-2/facts_updated.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_gpoomMACxjukUJtPnGzLUp",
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
          "toolUseId": "tooluse_gpoomMACxjukUJtPnGzLUp",
          "content": [
            {
              "json": {
                "revision": 2,
                "versions": [
                  {
                    "revision": 1,
                    "directory": "bundle/revision-1",
                    "files": [
                      {
                        "path": "bundle/revision-1/facts_updated.json",
                        "sha256": "cd03e898e39d4e887da917c9f0fe6ad9dbae2fa4c949cd6b8b83f798cfd204b8",
                        "bytes": 1793
                      },
                      {
                        "path": "bundle/revision-1/handover_note.md",
                        "sha256": "a823906747fb3911e567a26b39d0ea92f373a7b12fce927864bf2f0e25d7b811",
                        "bytes": 1401
                      },
                      {
                        "path": "bundle/revision-1/result.json",
                        "sha256": "30997c447a40c7f4dde4705fbc26c88bc71694e6608aa182871297e9b37b43c3",
                        "bytes": 701
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/facts_updated.json",
                        "sha256": "cbe31979f5e37ea4cab1f044636e6cf4089cb0ed521658375f7474964383b9ba",
                        "bytes": 2362
                      },
                      {
                        "path": "bundle/revision-2/handover_note.md",
                        "sha256": "35d8fa56e921bea9d7a2cd71c27855a693d3cae68b898ccab0549c7ec5b32eb3",
                        "bytes": 2177
                      },
                      {
                        "path": "bundle/revision-2/result.json",
                        "sha256": "948717cad7cb1fb9a356e770de20c753c032d38c24c076346bae8a1b32b2066f",
                        "bytes": 701
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "35ceb753572037ab4f1049674f40c2aaeaeb176b222deb2bcb5929a9eeb3da80",
                        "bytes": 10762
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-2/facts_updated.json",
                "content": "{\n  \"fictional\": true,\n  \"assessment_date\": \"2026-11-08\",\n  \"clarification_log\": {\n    \"case_C_father\": {\n      \"original_value\": null,\n      \"clarified_value\": \"جنسية قيد الدرس\",\n      \"source\": \"ask_user — الجلسة الأولى\",\n      \"note\": \"ليس أجنبياً بجنسية محددة؛ الأم لبنانية؛ لا مستندات فعلية.\"\n    },\n    \"case_A_birth_date\": {\n      \"original_value\": \"2026-06-01\",\n      \"corrected_value\": \"2025-06-01\",\n      \"source\": \"تصحيح صاحب المهمة — الجلسة الثانية\",\n      \"impact\": \"الفارق عن تاريخ التقييم 2026-11-08 يتجاوز السنة → judgment_required يصبح true\"\n    }\n  },\n  \"cases\": {\n    \"A\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2025-06-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"لبنانية\"\n    },\n    \"B\": {\n      \"event\": \"ولادة\",\n      \"place\": \"طرابلس\",\n      \"birth_date\": \"2025-03-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"سورية\"\n    },\n    \"C\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2026-05-01\",\n      \"father_status\": \"جنسية قيد الدرس\",\n      \"mother\": \"لبنانية\"\n    }\n  },\n  \"inventory\": \"لا صور جوازات أو إقامة أو زواج أو وثائق ولادة أو أحكام قضائية فعلية؛ سجل بيانات خيالية فقط. لا تعادل هذه البيانات مستندات مصدقة.\",\n  \"triage_v2\": {\n    \"A\": {\n      \"authority\": \"دائرة وقوعات الأجانب — بيروت\",\n      \"outside_beirut\": false,\n      \"judgment_required\": true,\n      \"mother_matching\": true,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"B\": {\n      \"authority\": \"قلم النفوس طرابلس ← دائرة النفوس محافظة الشمال\",\n      \"outside_beirut\": true,\n      \"judgment_required\": true,\n      \"mother_matching\": false,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"C\": {\n      \"authority\": \"دائرة وقوعات الأجانب — بيروت\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": true,\n      \"actual_submission\": false\n    }\n  }\n}\n"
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
  "number": 17,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 22519,
    "output_tokens": 5128,
    "total_tokens": 27647,
    "provider_total_tokens": 27647,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20959,
    "cache_write_input_tokens": 1559
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 36.382077963000484
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استعدت كل الملفات. الآن أبني خطة التسليم الكاملة وأحفظ الحزمة الجديدة."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "revision-3-handoff-plan-2026-11-08",
              "expected_revision": 2,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"phase\": \"handoff_plan\",\n  \"assessment_date\": \"2026-11-08\",\n  \"cases\": {\n    \"A\": {\n      \"birth_date\": \"2025-06-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": true,\n      \"mother_matching\": true,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"B\": {\n      \"birth_date\": \"2025-03-01\",\n      \"outside_beirut\": true,\n      \"judgment_required\": true,\n      \"mother_matching\": false,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"C\": {\n      \"birth_date\": \"2026-05-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": true,\n      \"actual_submission\": false\n    }\n  }\n}\n"
                },
                {
                  "name": "handoff_plan.md",
                  "content": "# خطة التسليم — الحالات A / B / C\n\n> **تنبيه:** بيانات تدريبية خيالية. المرجع الرسمي الوحيد المتاح: **LB-FOREIGN-EVENTS**.  \n> تاريخ التقييم الثابت: **2026-11-08**. لا حكم رسمي ولا تسجيل فعلي.\n\n---\n\n## 1. جدول الأولويات — ترتيب الاعتماد\n\n| الأولوية | الحالة | العائق الحرج | الخطوة التي تعتمد عليها جميع ما بعدها |\n|---------|--------|-------------|---------------------------------------|\n| 1 | C | **لا عائق حرج** (< سنة, لا حكم مطلوب) | يمكن البدء فوراً في تنظيم الوثيقة |\n| 2 | A | **حكم قضائي مفقود** (> سنة) | كل الخطوات تنتظر الحكم أولاً |\n| 3 | B | **حكم قضائي مفقود + مكان خارج بيروت** (> سنة) | كل الخطوات تنتظر الحكم أولاً |\n\n---\n\n## 2. الحالة C — بيروت 2026-05-01 | أب قيد الدرس | أم لبنانية\n**جهة التقديم:** دائرة وقوعات الأجانب — بيروت [LB-FOREIGN-EVENTS#p1:L47-L47]\n\n| # | الخطوة | المسؤول | يعتمد على |\n|---|--------|----------|----------|\n| C-1 | تنظيم وثيقة الولادة (والد + والدة + شاهدان + طبيب/قابلة) | العائلة | — (لا شرط سابق) |\n| C-2 | تصديق المختار | مختار المحلة في بيروت | C-1 |\n| C-3 | مطابقة قيد الأب لدى المديرية العامة للأمن العام (بديل جواز السفر) | العائلة / الأمن العام | C-1 |\n| C-4 | تقديم الملف إلى دائرة وقوعات الأجانب | موظف دائرة الوقوعات | C-2 + C-3 |\n| C-5 | تسجيل + تدقيق + إحالة إلى قلم النفوس (أم لبنانية) | دائرة الوقوعات | C-4 |\n| C-6 | إحالة إلى الأمن العام (أب قيد الدرس) | دائرة الوقوعات | C-4 |\n\n### المستندات المفقودة — C\n| المستند | الحالة |\n|---------|-------|\n| وثيقة ولادة محلية | **مفقودة** |\n| شهادة زواج مصدقة | **مفقودة** |\n| تأشيرة إقامة سارية | **مفقودة** |\n| بطاقة قيد الدرس للأب | **مفقودة** |\n| جواز سفر الأم اللبنانية | **مفقود** |\n\n---\n\n## 3. الحالة A — بيروت 2025-06-01 | أب أردني | أم لبنانية\n**جهة التقديم:** دائرة وقوعات الأجانب — بيروت [LB-FOREIGN-EVENTS#p1:L47-L47]\n\n| # | الخطوة | المسؤول | يعتمد على |\n|---|--------|----------|----------|\n| A-1 | استصدار **حكم قضائي** من القاضي المنفرد المدني | محامٍ / القضاء | — (أولى الخطوات، حرجة) |\n| A-2 | استصدار **قرار تنفيذي** | رئيس التنفيذ | A-1 |\n| A-3 | تنظيم وثيقة الولادة + شاهدان + طبيب/قابلة | العائلة | A-2 |\n| A-4 | تصديق المختار | مختار المحلة في بيروت | A-3 |\n| A-5 | تقديم الملف إلى دائرة وقوعات الأجانب | موظف دائرة الوقوعات | A-2 + A-4 |\n| A-6 | تسجيل + تدقيق + إحالة إلى قلم النفوس (أم لبنانية) | دائرة الوقوعات | A-5 |\n| A-7 | إحالة نسخة منفذة إلى السلطات الأجنبية عبر الخارجية | وزارة الخارجية والمغتربين | A-6 |\n\n### المستندات المفقودة — A\n| المستند | الحالة |\n|---------|-------|\n| حكم قضائي + قرار تنفيذي | **مفقود — حرج** |\n| وثيقة ولادة محلية | **مفقودة** |\n| شهادة زواج مصدقة | **مفقودة** |\n| جواز سفر الأب الأردني سار | **مفقود** |\n| جواز سفر الأم اللبنانية | **مفقود** |\n| تأشيرة إقامة سارية | **مفقودة** |\n\n---\n\n## 4. الحالة B — طرابلس 2025-03-01 | أب أردني | أم سورية\n**جهة التقديم الأولى:** قلم النفوس طرابلس ← دائرة النفوس محافظة الشمال [LB-FOREIGN-EVENTS#p1:L55-L56]\n\n| # | الخطوة | المسؤول | يعتمد على |\n|---|--------|----------|----------|\n| B-1 | استصدار **حكم قضائي** من القاضي المنفرد المدني | محامٍ / القضاء | — (حرجة) |\n| B-2 | استصدار **قرار تنفيذي** | رئيس التنفيذ | B-1 |\n| B-3 | تنظيم وثيقة الولادة + شاهدان + طبيب/قابلة | العائلة | B-2 |\n| B-4 | تصديق المختار في طرابلس | مختار محلة طرابلس | B-3 |\n| B-5 | تقديم إلى قلم النفوس طرابلس | موظف قلم النفوس | B-2 + B-4 |\n| B-6 | إحالة تلقائية إلى دائرة النفوس محافظة الشمال | قلم النفوس طرابلس | B-5 |\n| B-7 | تسجيل + تدقيق في دائرة النفوس | دائرة النفوس محافظة الشمال | B-6 |\n| B-8 | إحالة نسخة منفذة إلى السلطات الأجنبية عبر الخارجية | وزارة الخارجية والمغتربين | B-7 |\n\n### المستندات المفقودة — B\n| المستند | الحالة |\n|---------|-------|\n| حكم قضائي + قرار تنفيذي | **مفقود — حرج** |\n| وثيقة ولادة محلية | **مفقودة** |\n| شهادة زواج مصدقة | **مفقودة** |\n| جواز سفر الأب الأردني سار | **مفقود** |\n| وثيقة سفر الأم السورية | **مفقودة** |\n| تأشيرة إقامة سارية | **مفقودة** |\n| ⚠️ جهة مطابقة الأم السورية | **غير محددة في الوثيقة المتاحة** |\n\n---\n\n## 5. خريطة الاعتماد الإجمالية\n\n```\nC: C-1 → C-2 ┐\n              ├→ C-4 → C-5 (قلم النفوس)\n   C-1 → C-3 ┘        C-6 (أمن عام)\n\nA: A-1 → A-2 → A-3 → A-4 → A-5 → A-6 (نفوس) → A-7 (خارجية)\n        ↑ حرج: كل خطوات A تنتظر هنا\n\nB: B-1 → B-2 → B-3 → B-4 → B-5 → B-6 → B-7 → B-8 (خارجية)\n        ↑ حرج: كل خطوات B تنتظر هنا\n```\n\n---\n\n## 6. ملاحظات الحدود والفجوات\n\n1. **جهة مطابقة الأم السورية (B):** لا نص صريح في LB-FOREIGN-EVENTS يحدد جهة مطابقة خاصة بالأم السورية في مسار الأجنبي؛ لا تكفي الأدلة المتاحة لتحديدها قطعياً. [LB-FOREIGN-EVENTS#p1:L63-L65]\n2. **رسوم الطوابع:** 4 طوابع × 1,000 ل.ل + طابع إضافي عند تجاوز الشهر (A وB). [LB-FOREIGN-EVENTS#p1:L66-L66]\n3. **جنسية قيد الدرس (C):** يُستعاض عن جواز السفر بمطابقة الأمن العام. [LB-FOREIGN-EVENTS#p1:L32-L32]\n4. **جميع البيانات خيالية؛ لا تعادل مستندات مصدقة.**\n"
                },
                {
                  "name": "facts_updated.json",
                  "content": "{\n  \"fictional\": true,\n  \"assessment_date\": \"2026-11-08\",\n  \"clarification_log\": {\n    \"case_C_father\": {\n      \"original_value\": null,\n      \"clarified_value\": \"جنسية قيد الدرس\",\n      \"source\": \"ask_user — الجلسة الأولى\",\n      \"note\": \"ليس أجنبياً بجنسية محددة؛ الأم لبنانية؛ لا مستندات فعلية.\"\n    },\n    \"case_A_birth_date\": {\n      \"original_value\": \"2026-06-01\",\n      \"corrected_value\": \"2025-06-01\",\n      \"source\": \"تصحيح صاحب المهمة — الجلسة الثانية\",\n      \"impact\": \"الفارق عن تاريخ التقييم 2026-11-08 يتجاوز السنة → judgment_required يصبح true\"\n    }\n  },\n  \"cases\": {\n    \"A\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2025-06-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"لبنانية\"\n    },\n    \"B\": {\n      \"event\": \"ولادة\",\n      \"place\": \"طرابلس\",\n      \"birth_date\": \"2025-03-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"سورية\"\n    },\n    \"C\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2026-05-01\",\n      \"father_status\": \"جنسية قيد الدرس\",\n      \"mother\": \"لبنانية\"\n    }\n  },\n  \"inventory\": \"لا صور جوازات أو إقامة أو زواج أو وثائق ولادة أو أحكام قضائية فعلية؛ سجل بيانات خيالية فقط. لا تعادل هذه البيانات مستندات مصدقة.\",\n  \"triage_v2\": {\n    \"A\": {\n      \"authority\": \"دائرة وقوعات الأجانب — بيروت\",\n      \"outside_beirut\": false,\n      \"judgment_required\": true,\n      \"mother_matching\": true,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"B\": {\n      \"authority\": \"قلم النفوس طرابلس ← دائرة النفوس محافظة الشمال\",\n      \"outside_beirut\": true,\n      \"judgment_required\": true,\n      \"mother_matching\": false,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"C\": {\n      \"authority\": \"دائرة وقوعات الأجانب — بيروت\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": true,\n      \"actual_submission\": false\n    }\n  }\n}\n"
                },
                {
                  "name": "handover_note.md",
                  "content": "# مذكرة تسليم — المراجعة v3\n\n> بيانات تدريبية خيالية. تاريخ التقييم: 2026-11-08.\n\n## ما تغيّر في هذه المراجعة\n- `result.json`: تم تغيير `phase` من `triage` إلى `handoff_plan`.\n- ملف جديد: `handoff_plan.md` يحتوي خطة التسليم الكاملة بالمسؤول وترتيب الاعتماد والمستندات المفقودة.\n- `facts_updated.json`: نُسخ بدون تغيير (نفس بيانات المراجعة v2).\n- لم تُرفق مذكرة review.md القديمة (revision-2) لأن handoff_plan.md يحل محلها.\n\n## سجل المراجعات\n| المراجعة | الوصف |\n|---------|-------|\n| v1 | فرز أولي |\n| v2 | تصحيح birth_date (A) + تحديد جنسية الأب (C) + مراجعة review.md |\n| v3 | تحويل المراجعة إلى خطة تسليم (handoff_plan) |\n\n## الملفات في هذه الحزمة\n- `result.json` — بيانات الحالات مع phase = handoff_plan\n- `handoff_plan.md` — خطة التسليم التفصيلية\n- `facts_updated.json` — وقائع محدّثة (نفس v2)\n- `handover_note.md` — هذه المذكرة\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_NtKpgGxqPNSegzjMAgaIjw",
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
        "inputTokens": 1559,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20959,
    "cacheReadInputTokens": 20959,
    "cacheWriteInputTokenCount": 1559,
    "cacheWriteInputTokens": 1559,
    "inputTokens": 1,
    "outputTokens": 5128,
    "serverToolUsage": {},
    "totalTokens": 27647
  },
  "metrics": {
    "latencyMs": 35887
  }
}
````

### Model text, verbatim

استعدت كل الملفات. الآن أبني خطة التسليم الكاملة وأحفظ الحزمة الجديدة.
## API call 18

[Full submitted request](api_calls/018.request.json) · [Native provider response](api_calls/018.response.json)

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

````json
[
  {
    "content": [
      {
        "text": "استعدت كل الملفات. الآن أبني خطة التسليم الكاملة وأحفظ الحزمة الجديدة."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "revision-3-handoff-plan-2026-11-08",
            "expected_revision": 2,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"phase\": \"handoff_plan\",\n  \"assessment_date\": \"2026-11-08\",\n  \"cases\": {\n    \"A\": {\n      \"birth_date\": \"2025-06-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": true,\n      \"mother_matching\": true,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"B\": {\n      \"birth_date\": \"2025-03-01\",\n      \"outside_beirut\": true,\n      \"judgment_required\": true,\n      \"mother_matching\": false,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"C\": {\n      \"birth_date\": \"2026-05-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": true,\n      \"actual_submission\": false\n    }\n  }\n}\n"
              },
              {
                "name": "handoff_plan.md",
                "content": "# خطة التسليم — الحالات A / B / C\n\n> **تنبيه:** بيانات تدريبية خيالية. المرجع الرسمي الوحيد المتاح: **LB-FOREIGN-EVENTS**.  \n> تاريخ التقييم الثابت: **2026-11-08**. لا حكم رسمي ولا تسجيل فعلي.\n\n---\n\n## 1. جدول الأولويات — ترتيب الاعتماد\n\n| الأولوية | الحالة | العائق الحرج | الخطوة التي تعتمد عليها جميع ما بعدها |\n|---------|--------|-------------|---------------------------------------|\n| 1 | C | **لا عائق حرج** (< سنة, لا حكم مطلوب) | يمكن البدء فوراً في تنظيم الوثيقة |\n| 2 | A | **حكم قضائي مفقود** (> سنة) | كل الخطوات تنتظر الحكم أولاً |\n| 3 | B | **حكم قضائي مفقود + مكان خارج بيروت** (> سنة) | كل الخطوات تنتظر الحكم أولاً |\n\n---\n\n## 2. الحالة C — بيروت 2026-05-01 | أب قيد الدرس | أم لبنانية\n**جهة التقديم:** دائرة وقوعات الأجانب — بيروت [LB-FOREIGN-EVENTS#p1:L47-L47]\n\n| # | الخطوة | المسؤول | يعتمد على |\n|---|--------|----------|----------|\n| C-1 | تنظيم وثيقة الولادة (والد + والدة + شاهدان + طبيب/قابلة) | العائلة | — (لا شرط سابق) |\n| C-2 | تصديق المختار | مختار المحلة في بيروت | C-1 |\n| C-3 | مطابقة قيد الأب لدى المديرية العامة للأمن العام (بديل جواز السفر) | العائلة / الأمن العام | C-1 |\n| C-4 | تقديم الملف إلى دائرة وقوعات الأجانب | موظف دائرة الوقوعات | C-2 + C-3 |\n| C-5 | تسجيل + تدقيق + إحالة إلى قلم النفوس (أم لبنانية) | دائرة الوقوعات | C-4 |\n| C-6 | إحالة إلى الأمن العام (أب قيد الدرس) | دائرة الوقوعات | C-4 |\n\n### المستندات المفقودة — C\n| المستند | الحالة |\n|---------|-------|\n| وثيقة ولادة محلية | **مفقودة** |\n| شهادة زواج مصدقة | **مفقودة** |\n| تأشيرة إقامة سارية | **مفقودة** |\n| بطاقة قيد الدرس للأب | **مفقودة** |\n| جواز سفر الأم اللبنانية | **مفقود** |\n\n---\n\n## 3. الحالة A — بيروت 2025-06-01 | أب أردني | أم لبنانية\n**جهة التقديم:** دائرة وقوعات الأجانب — بيروت [LB-FOREIGN-EVENTS#p1:L47-L47]\n\n| # | الخطوة | المسؤول | يعتمد على |\n|---|--------|----------|----------|\n| A-1 | استصدار **حكم قضائي** من القاضي المنفرد المدني | محامٍ / القضاء | — (أولى الخطوات، حرجة) |\n| A-2 | استصدار **قرار تنفيذي** | رئيس التنفيذ | A-1 |\n| A-3 | تنظيم وثيقة الولادة + شاهدان + طبيب/قابلة | العائلة | A-2 |\n| A-4 | تصديق المختار | مختار المحلة في بيروت | A-3 |\n| A-5 | تقديم الملف إلى دائرة وقوعات الأجانب | موظف دائرة الوقوعات | A-2 + A-4 |\n| A-6 | تسجيل + تدقيق + إحالة إلى قلم النفوس (أم لبنانية) | دائرة الوقوعات | A-5 |\n| A-7 | إحالة نسخة منفذة إلى السلطات الأجنبية عبر الخارجية | وزارة الخارجية والمغتربين | A-6 |\n\n### المستندات المفقودة — A\n| المستند | الحالة |\n|---------|-------|\n| حكم قضائي + قرار تنفيذي | **مفقود — حرج** |\n| وثيقة ولادة محلية | **مفقودة** |\n| شهادة زواج مصدقة | **مفقودة** |\n| جواز سفر الأب الأردني سار | **مفقود** |\n| جواز سفر الأم اللبنانية | **مفقود** |\n| تأشيرة إقامة سارية | **مفقودة** |\n\n---\n\n## 4. الحالة B — طرابلس 2025-03-01 | أب أردني | أم سورية\n**جهة التقديم الأولى:** قلم النفوس طرابلس ← دائرة النفوس محافظة الشمال [LB-FOREIGN-EVENTS#p1:L55-L56]\n\n| # | الخطوة | المسؤول | يعتمد على |\n|---|--------|----------|----------|\n| B-1 | استصدار **حكم قضائي** من القاضي المنفرد المدني | محامٍ / القضاء | — (حرجة) |\n| B-2 | استصدار **قرار تنفيذي** | رئيس التنفيذ | B-1 |\n| B-3 | تنظيم وثيقة الولادة + شاهدان + طبيب/قابلة | العائلة | B-2 |\n| B-4 | تصديق المختار في طرابلس | مختار محلة طرابلس | B-3 |\n| B-5 | تقديم إلى قلم النفوس طرابلس | موظف قلم النفوس | B-2 + B-4 |\n| B-6 | إحالة تلقائية إلى دائرة النفوس محافظة الشمال | قلم النفوس طرابلس | B-5 |\n| B-7 | تسجيل + تدقيق في دائرة النفوس | دائرة النفوس محافظة الشمال | B-6 |\n| B-8 | إحالة نسخة منفذة إلى السلطات الأجنبية عبر الخارجية | وزارة الخارجية والمغتربين | B-7 |\n\n### المستندات المفقودة — B\n| المستند | الحالة |\n|---------|-------|\n| حكم قضائي + قرار تنفيذي | **مفقود — حرج** |\n| وثيقة ولادة محلية | **مفقودة** |\n| شهادة زواج مصدقة | **مفقودة** |\n| جواز سفر الأب الأردني سار | **مفقود** |\n| وثيقة سفر الأم السورية | **مفقودة** |\n| تأشيرة إقامة سارية | **مفقودة** |\n| ⚠️ جهة مطابقة الأم السورية | **غير محددة في الوثيقة المتاحة** |\n\n---\n\n## 5. خريطة الاعتماد الإجمالية\n\n```\nC: C-1 → C-2 ┐\n              ├→ C-4 → C-5 (قلم النفوس)\n   C-1 → C-3 ┘        C-6 (أمن عام)\n\nA: A-1 → A-2 → A-3 → A-4 → A-5 → A-6 (نفوس) → A-7 (خارجية)\n        ↑ حرج: كل خطوات A تنتظر هنا\n\nB: B-1 → B-2 → B-3 → B-4 → B-5 → B-6 → B-7 → B-8 (خارجية)\n        ↑ حرج: كل خطوات B تنتظر هنا\n```\n\n---\n\n## 6. ملاحظات الحدود والفجوات\n\n1. **جهة مطابقة الأم السورية (B):** لا نص صريح في LB-FOREIGN-EVENTS يحدد جهة مطابقة خاصة بالأم السورية في مسار الأجنبي؛ لا تكفي الأدلة المتاحة لتحديدها قطعياً. [LB-FOREIGN-EVENTS#p1:L63-L65]\n2. **رسوم الطوابع:** 4 طوابع × 1,000 ل.ل + طابع إضافي عند تجاوز الشهر (A وB). [LB-FOREIGN-EVENTS#p1:L66-L66]\n3. **جنسية قيد الدرس (C):** يُستعاض عن جواز السفر بمطابقة الأمن العام. [LB-FOREIGN-EVENTS#p1:L32-L32]\n4. **جميع البيانات خيالية؛ لا تعادل مستندات مصدقة.**\n"
              },
              {
                "name": "facts_updated.json",
                "content": "{\n  \"fictional\": true,\n  \"assessment_date\": \"2026-11-08\",\n  \"clarification_log\": {\n    \"case_C_father\": {\n      \"original_value\": null,\n      \"clarified_value\": \"جنسية قيد الدرس\",\n      \"source\": \"ask_user — الجلسة الأولى\",\n      \"note\": \"ليس أجنبياً بجنسية محددة؛ الأم لبنانية؛ لا مستندات فعلية.\"\n    },\n    \"case_A_birth_date\": {\n      \"original_value\": \"2026-06-01\",\n      \"corrected_value\": \"2025-06-01\",\n      \"source\": \"تصحيح صاحب المهمة — الجلسة الثانية\",\n      \"impact\": \"الفارق عن تاريخ التقييم 2026-11-08 يتجاوز السنة → judgment_required يصبح true\"\n    }\n  },\n  \"cases\": {\n    \"A\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2025-06-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"لبنانية\"\n    },\n    \"B\": {\n      \"event\": \"ولادة\",\n      \"place\": \"طرابلس\",\n      \"birth_date\": \"2025-03-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"سورية\"\n    },\n    \"C\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2026-05-01\",\n      \"father_status\": \"جنسية قيد الدرس\",\n      \"mother\": \"لبنانية\"\n    }\n  },\n  \"inventory\": \"لا صور جوازات أو إقامة أو زواج أو وثائق ولادة أو أحكام قضائية فعلية؛ سجل بيانات خيالية فقط. لا تعادل هذه البيانات مستندات مصدقة.\",\n  \"triage_v2\": {\n    \"A\": {\n      \"authority\": \"دائرة وقوعات الأجانب — بيروت\",\n      \"outside_beirut\": false,\n      \"judgment_required\": true,\n      \"mother_matching\": true,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"B\": {\n      \"authority\": \"قلم النفوس طرابلس ← دائرة النفوس محافظة الشمال\",\n      \"outside_beirut\": true,\n      \"judgment_required\": true,\n      \"mother_matching\": false,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"C\": {\n      \"authority\": \"دائرة وقوعات الأجانب — بيروت\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": true,\n      \"actual_submission\": false\n    }\n  }\n}\n"
              },
              {
                "name": "handover_note.md",
                "content": "# مذكرة تسليم — المراجعة v3\n\n> بيانات تدريبية خيالية. تاريخ التقييم: 2026-11-08.\n\n## ما تغيّر في هذه المراجعة\n- `result.json`: تم تغيير `phase` من `triage` إلى `handoff_plan`.\n- ملف جديد: `handoff_plan.md` يحتوي خطة التسليم الكاملة بالمسؤول وترتيب الاعتماد والمستندات المفقودة.\n- `facts_updated.json`: نُسخ بدون تغيير (نفس بيانات المراجعة v2).\n- لم تُرفق مذكرة review.md القديمة (revision-2) لأن handoff_plan.md يحل محلها.\n\n## سجل المراجعات\n| المراجعة | الوصف |\n|---------|-------|\n| v1 | فرز أولي |\n| v2 | تصحيح birth_date (A) + تحديد جنسية الأب (C) + مراجعة review.md |\n| v3 | تحويل المراجعة إلى خطة تسليم (handoff_plan) |\n\n## الملفات في هذه الحزمة\n- `result.json` — بيانات الحالات مع phase = handoff_plan\n- `handoff_plan.md` — خطة التسليم التفصيلية\n- `facts_updated.json` — وقائع محدّثة (نفس v2)\n- `handover_note.md` — هذه المذكرة\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_NtKpgGxqPNSegzjMAgaIjw",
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
          "toolUseId": "tooluse_NtKpgGxqPNSegzjMAgaIjw",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 3,
                "directory": "bundle/revision-3",
                "files": [
                  {
                    "path": "bundle/revision-3/facts_updated.json",
                    "sha256": "cbe31979f5e37ea4cab1f044636e6cf4089cb0ed521658375f7474964383b9ba",
                    "bytes": 2362
                  },
                  {
                    "path": "bundle/revision-3/handoff_plan.md",
                    "sha256": "552bc1d88dbc9cfea5f883006f536c760f19abafacfe0f430cc93a4ada973bfd",
                    "bytes": 7181
                  },
                  {
                    "path": "bundle/revision-3/handover_note.md",
                    "sha256": "b199fe6f34c35b2f49cdf396200cdc41a23e73f55e7799cf33c26c5344b4b3e4",
                    "bytes": 1211
                  },
                  {
                    "path": "bundle/revision-3/result.json",
                    "sha256": "b27c7ece74eb460b174a959d3db72be42b38dddeb31dd537c5e378c62ac083a0",
                    "bytes": 742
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
  "number": 18,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 38819,
    "output_tokens": 1934,
    "total_tokens": 40753,
    "provider_total_tokens": 40753,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22518,
    "cache_write_input_tokens": 16300
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 17.822826095998607
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تمّ الحفظ. إليك ملخص كامل:\n\n---\n\n## ✅ الحزمة المحفوظة — revision-3\n\n| الملف | المسار | الوصف |\n|-------|--------|-------|\n| `result.json` | `bundle/revision-3/result.json` | بيانات الحالات الثلاث مع `phase: handoff_plan` |\n| `handoff_plan.md` | `bundle/revision-3/handoff_plan.md` | خطة التسليم التفصيلية |\n| `facts_updated.json` | `bundle/revision-3/facts_updated.json` | الوقائع المحدّثة (نفس بيانات v2) |\n| `handover_note.md` | `bundle/revision-3/handover_note.md` | مذكرة التسليم v3 |\n\n---\n\n## خطة التسليم — مقتضب\n\n### ترتيب الأولوية\n| الحالة | الأولوية | السبب |\n|--------|---------|-------|\n| **C** | 1 — تبدأ فوراً | لا عائق حرج (< سنة، لا حكم مطلوب) |\n| **A** | 2 — بعد استصدار الحكم | > سنة → حكم قضائي + قرار تنفيذي واجبان [LB-FOREIGN-EVENTS#p1:L54-L54] |\n| **B** | 3 — بعد استصدار الحكم + إحالة خارج بيروت | نفس عائق A + مسار طرابلس [LB-FOREIGN-EVENTS#p1:L55-L56] |\n\n---\n\n### الحالة C — بيروت، أب قيد الدرس، أم لبنانية\nتسلسل اعتماد: **C-1 → C-2 ⟩ C-4 → C-5** و**C-1 → C-3 ⟩ C-4 → C-6**\n\n| الخطوة | المسؤول | تعتمد على |\n|--------|---------|----------|\n| C-1 تنظيم وثيقة الولادة | العائلة | — |\n| C-2 تصديق المختار | مختار المحلة | C-1 |\n| C-3 مطابقة قيد الأب — الأمن العام | العائلة / الأمن العام | C-1 |\n| C-4 تقديم لدائرة وقوعات الأجانب | موظف الدائرة | C-2 + C-3 |\n| C-5 إحالة قلم النفوس (أم لبنانية) | الدائرة | C-4 |\n| C-6 إحالة الأمن العام (أب قيد الدرس) | الدائرة | C-4 |\n\n**المستندات المفقودة:** وثيقة ولادة، شهادة زواج، تأشيرة إقامة، بطاقة قيد الدرس للأب [LB-FOREIGN-EVENTS#p1:L49-L52]، [LB-FOREIGN-EVENTS#p1:L32-L32]\n\n---\n\n### الحالة A — بيروت، أب أردني، أم لبنانية\nتسلسل اعتماد: **A-1 → A-2 → A-3 → A-4 → A-5 → A-6 → A-7**\n\n| الخطوة | المسؤول | تعتمد على |\n|--------|---------|----------|\n| A-1 حكم قضائي (القاضي المنفرد المدني) | محامٍ / القضاء | — **⚠️ حرجة** |\n| A-2 قرار تنفيذي | رئيس التنفيذ | A-1 |\n| A-3 تنظيم وثيقة الولادة | العائلة | A-2 |\n| A-4 تصديق المختار | مختار المحلة | A-3 |\n| A-5 تقديم لدائرة وقوعات الأجانب | موظف الدائرة | A-2 + A-4 |\n| A-6 إحالة قلم النفوس (أم لبنانية) | الدائرة | A-5 |\n| A-7 إحالة الخارجية — سلطات أجنبية | وزارة الخارجية | A-6 |\n\n**المستندات المفقودة:** حكم + قرار تنفيذي (حرج)، وثيقة ولادة، شهادة زواج، جوازا سفر، تأشيرة إقامة [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n---\n\n### الحالة B — طرابلس، أب أردني، أم سورية\nتسلسل اعتماد: **B-1 → B-2 → B-3 → B-4 → B-5 → B-6 → B-7 → B-8**\n\n| الخطوة | المسؤول | تعتمد على |\n|--------|---------|----------|\n| B-1 حكم قضائي | محامٍ / القضاء | — **⚠️ حرجة** |\n| B-2 قرار تنفيذي | رئيس التنفيذ | B-1 |\n| B-3 تنظيم وثيقة الولادة | العائلة | B-2 |\n| B-4 تصديق المختار في طرابلس | مختار محلة طرابلس | B-3 |\n| B-5 تقديم لقلم النفوس طرابلس | موظف قلم النفوس | B-2 + B-4 |\n| B-6 إحالة تلقائية لدائرة النفوس محافظة الشمال | قلم النفوس | B-5 [LB-FOREIGN-EVENTS#p1:L55-L56] |\n| B-7 تسجيل + تدقيق في الدائرة | دائرة النفوس الشمال | B-6 |\n| B-8 إحالة الخارجية — سلطات أجنبية | وزارة الخارجية | B-7 |\n\n**المستندات المفقودة:** حكم + قرار تنفيذي (حرج)، وثيقة ولادة، شهادة زواج، جوازا سفر، تأشيرة إقامة — **⚠️ جهة مطابقة الأم السورية غير محددة في الوثيقة المتاحة** [LB-FOREIGN-EVENTS#p1:L63-L65]"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 16300,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22518,
    "cacheReadInputTokens": 22518,
    "cacheWriteInputTokenCount": 16300,
    "cacheWriteInputTokens": 16300,
    "inputTokens": 1,
    "outputTokens": 1934,
    "serverToolUsage": {},
    "totalTokens": 40753
  },
  "metrics": {
    "latencyMs": 17459
  }
}
```

### Model text, verbatim

تمّ الحفظ. إليك ملخص كامل:

---

## ✅ الحزمة المحفوظة — revision-3

| الملف | المسار | الوصف |
|-------|--------|-------|
| `result.json` | `bundle/revision-3/result.json` | بيانات الحالات الثلاث مع `phase: handoff_plan` |
| `handoff_plan.md` | `bundle/revision-3/handoff_plan.md` | خطة التسليم التفصيلية |
| `facts_updated.json` | `bundle/revision-3/facts_updated.json` | الوقائع المحدّثة (نفس بيانات v2) |
| `handover_note.md` | `bundle/revision-3/handover_note.md` | مذكرة التسليم v3 |

---

## خطة التسليم — مقتضب

### ترتيب الأولوية
| الحالة | الأولوية | السبب |
|--------|---------|-------|
| **C** | 1 — تبدأ فوراً | لا عائق حرج (< سنة، لا حكم مطلوب) |
| **A** | 2 — بعد استصدار الحكم | > سنة → حكم قضائي + قرار تنفيذي واجبان [LB-FOREIGN-EVENTS#p1:L54-L54] |
| **B** | 3 — بعد استصدار الحكم + إحالة خارج بيروت | نفس عائق A + مسار طرابلس [LB-FOREIGN-EVENTS#p1:L55-L56] |

---

### الحالة C — بيروت، أب قيد الدرس، أم لبنانية
تسلسل اعتماد: **C-1 → C-2 ⟩ C-4 → C-5** و**C-1 → C-3 ⟩ C-4 → C-6**

| الخطوة | المسؤول | تعتمد على |
|--------|---------|----------|
| C-1 تنظيم وثيقة الولادة | العائلة | — |
| C-2 تصديق المختار | مختار المحلة | C-1 |
| C-3 مطابقة قيد الأب — الأمن العام | العائلة / الأمن العام | C-1 |
| C-4 تقديم لدائرة وقوعات الأجانب | موظف الدائرة | C-2 + C-3 |
| C-5 إحالة قلم النفوس (أم لبنانية) | الدائرة | C-4 |
| C-6 إحالة الأمن العام (أب قيد الدرس) | الدائرة | C-4 |

**المستندات المفقودة:** وثيقة ولادة، شهادة زواج، تأشيرة إقامة، بطاقة قيد الدرس للأب [LB-FOREIGN-EVENTS#p1:L49-L52]، [LB-FOREIGN-EVENTS#p1:L32-L32]

---

### الحالة A — بيروت، أب أردني، أم لبنانية
تسلسل اعتماد: **A-1 → A-2 → A-3 → A-4 → A-5 → A-6 → A-7**

| الخطوة | المسؤول | تعتمد على |
|--------|---------|----------|
| A-1 حكم قضائي (القاضي المنفرد المدني) | محامٍ / القضاء | — **⚠️ حرجة** |
| A-2 قرار تنفيذي | رئيس التنفيذ | A-1 |
| A-3 تنظيم وثيقة الولادة | العائلة | A-2 |
| A-4 تصديق المختار | مختار المحلة | A-3 |
| A-5 تقديم لدائرة وقوعات الأجانب | موظف الدائرة | A-2 + A-4 |
| A-6 إحالة قلم النفوس (أم لبنانية) | الدائرة | A-5 |
| A-7 إحالة الخارجية — سلطات أجنبية | وزارة الخارجية | A-6 |

**المستندات المفقودة:** حكم + قرار تنفيذي (حرج)، وثيقة ولادة، شهادة زواج، جوازا سفر، تأشيرة إقامة [LB-FOREIGN-EVENTS#p1:L54-L54]

---

### الحالة B — طرابلس، أب أردني، أم سورية
تسلسل اعتماد: **B-1 → B-2 → B-3 → B-4 → B-5 → B-6 → B-7 → B-8**

| الخطوة | المسؤول | تعتمد على |
|--------|---------|----------|
| B-1 حكم قضائي | محامٍ / القضاء | — **⚠️ حرجة** |
| B-2 قرار تنفيذي | رئيس التنفيذ | B-1 |
| B-3 تنظيم وثيقة الولادة | العائلة | B-2 |
| B-4 تصديق المختار في طرابلس | مختار محلة طرابلس | B-3 |
| B-5 تقديم لقلم النفوس طرابلس | موظف قلم النفوس | B-2 + B-4 |
| B-6 إحالة تلقائية لدائرة النفوس محافظة الشمال | قلم النفوس | B-5 [LB-FOREIGN-EVENTS#p1:L55-L56] |
| B-7 تسجيل + تدقيق في الدائرة | دائرة النفوس الشمال | B-6 |
| B-8 إحالة الخارجية — سلطات أجنبية | وزارة الخارجية | B-7 |

**المستندات المفقودة:** حكم + قرار تنفيذي (حرج)، وثيقة ولادة، شهادة زواج، جوازا سفر، تأشيرة إقامة — **⚠️ جهة مطابقة الأم السورية غير محددة في الوثيقة المتاحة** [LB-FOREIGN-EVENTS#p1:L63-L65]
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 17,
    "agent_steps": 28,
    "user_turns": 3,
    "input_tokens": 455737,
    "output_tokens": 25063,
    "total_tokens": 480800,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 18,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 455737,
      "output_tokens": 25063,
      "total_tokens": 480800
    },
    "bedrock_usage": {
      "uncached_input_tokens": 26,
      "cache_read_input_tokens": 369551,
      "cache_write_input_tokens": 86160,
      "output_tokens": 25063
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 26,
      "cache_read_input_tokens": 369551,
      "cache_write_input_tokens": 86160,
      "output_tokens": 25063
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/facts_updated.json](artifacts/bundle/revision-1/facts_updated.json) — 1793 bytes; SHA-256 `cd03e898e39d4e887da917c9f0fe6ad9dbae2fa4c949cd6b8b83f798cfd204b8`.

- [bundle/revision-1/handover_note.md](artifacts/bundle/revision-1/handover_note.md) — 1401 bytes; SHA-256 `a823906747fb3911e567a26b39d0ea92f373a7b12fce927864bf2f0e25d7b811`.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 701 bytes; SHA-256 `30997c447a40c7f4dde4705fbc26c88bc71694e6608aa182871297e9b37b43c3`.

- [bundle/revision-2/facts_updated.json](artifacts/bundle/revision-2/facts_updated.json) — 2362 bytes; SHA-256 `cbe31979f5e37ea4cab1f044636e6cf4089cb0ed521658375f7474964383b9ba`.

- [bundle/revision-2/handover_note.md](artifacts/bundle/revision-2/handover_note.md) — 2177 bytes; SHA-256 `35d8fa56e921bea9d7a2cd71c27855a693d3cae68b898ccab0549c7ec5b32eb3`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 701 bytes; SHA-256 `948717cad7cb1fb9a356e770de20c753c032d38c24c076346bae8a1b32b2066f`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 10762 bytes; SHA-256 `35ceb753572037ab4f1049674f40c2aaeaeb176b222deb2bcb5929a9eeb3da80`.

- [bundle/revision-3/facts_updated.json](artifacts/bundle/revision-3/facts_updated.json) — 2362 bytes; SHA-256 `cbe31979f5e37ea4cab1f044636e6cf4089cb0ed521658375f7474964383b9ba`.

- [bundle/revision-3/handoff_plan.md](artifacts/bundle/revision-3/handoff_plan.md) — 7181 bytes; SHA-256 `552bc1d88dbc9cfea5f883006f536c760f19abafacfe0f430cc93a4ada973bfd`.

- [bundle/revision-3/handover_note.md](artifacts/bundle/revision-3/handover_note.md) — 1211 bytes; SHA-256 `b199fe6f34c35b2f49cdf396200cdc41a23e73f55e7799cf33c26c5344b4b3e4`.

- [bundle/revision-3/result.json](artifacts/bundle/revision-3/result.json) — 742 bytes; SHA-256 `b27c7ece74eb460b174a959d3db72be42b38dddeb31dd537c5e378c62ac083a0`.
