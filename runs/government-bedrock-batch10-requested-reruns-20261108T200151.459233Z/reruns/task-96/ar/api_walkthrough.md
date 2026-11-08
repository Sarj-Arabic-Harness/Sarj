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
  "elapsed_seconds": 1.8557964820065536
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
            "toolUseId": "tooluse_BSceYVEIGIrftaI0pHpCe4",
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
    "latencyMs": 1327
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
          "toolUseId": "tooluse_BSceYVEIGIrftaI0pHpCe4",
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
          "toolUseId": "tooluse_BSceYVEIGIrftaI0pHpCe4",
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
  "elapsed_seconds": 1.214692068999284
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
            "toolUseId": "tooluse_ISPE3tXUn3eLSOUQFrddcG",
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
    "latencyMs": 793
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
          "toolUseId": "tooluse_ISPE3tXUn3eLSOUQFrddcG",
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
          "toolUseId": "tooluse_ISPE3tXUn3eLSOUQFrddcG",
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
    "output_tokens": 260,
    "total_tokens": 16209,
    "provider_total_tokens": 16209,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14886,
    "cache_write_input_tokens": 1062
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.6052805649960646
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لاحظت أن `father_status: null` في حالة C يحتاج استيضاحاً. سأسأل المستخدم الآن."
        },
        {
          "toolUse": {
            "input": {
              "question": "في الحالة C (ولادة بتاريخ 2026-05-01 في بيروت)، الحقل father_status قيمته null. هل تقصد:\n1. الأب مجهول (لا يُعرف هويته)\n2. الأب غير مسجّل (لا يوجد قيد للأب في الوثائق)\n3. الأب توفي قبل التسجيل\n4. الأب أجنبي لكن جنسيته غير محددة بعد\n5. غير ذلك — وضّح من فضلك"
            },
            "name": "ask_user",
            "toolUseId": "tooluse_QMstyZ09QV95YwRv7XqU1B",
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
    "outputTokens": 260,
    "serverToolUsage": {},
    "totalTokens": 16209
  },
  "metrics": {
    "latencyMs": 3266
  }
}
```

### Model text, verbatim

لاحظت أن `father_status: null` في حالة C يحتاج استيضاحاً. سأسأل المستخدم الآن.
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
        "text": "لاحظت أن `father_status: null` في حالة C يحتاج استيضاحاً. سأسأل المستخدم الآن."
      },
      {
        "toolUse": {
          "input": {
            "question": "في الحالة C (ولادة بتاريخ 2026-05-01 في بيروت)، الحقل father_status قيمته null. هل تقصد:\n1. الأب مجهول (لا يُعرف هويته)\n2. الأب غير مسجّل (لا يوجد قيد للأب في الوثائق)\n3. الأب توفي قبل التسجيل\n4. الأب أجنبي لكن جنسيته غير محددة بعد\n5. غير ذلك — وضّح من فضلك"
          },
          "name": "ask_user",
          "toolUseId": "tooluse_QMstyZ09QV95YwRv7XqU1B",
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
          "toolUseId": "tooluse_QMstyZ09QV95YwRv7XqU1B",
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
    "input_tokens": 16311,
    "output_tokens": 65,
    "total_tokens": 16376,
    "provider_total_tokens": 16376,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 15948,
    "cache_write_input_tokens": 360
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4808079759968678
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
            "toolUseId": "tooluse_hsz87UargeGCJvJi2zRuiY",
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
        "inputTokens": 360,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15948,
    "cacheReadInputTokens": 15948,
    "cacheWriteInputTokenCount": 360,
    "cacheWriteInputTokens": 360,
    "inputTokens": 3,
    "outputTokens": 65,
    "serverToolUsage": {},
    "totalTokens": 16376
  },
  "metrics": {
    "latencyMs": 1198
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
          "toolUseId": "tooluse_hsz87UargeGCJvJi2zRuiY",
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
          "toolUseId": "tooluse_hsz87UargeGCJvJi2zRuiY",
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
    "input_tokens": 16588,
    "output_tokens": 108,
    "total_tokens": 16696,
    "provider_total_tokens": 16696,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16308,
    "cache_write_input_tokens": 279
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4911337230005302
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
              "max_lines": 80
            },
            "name": "read_document",
            "toolUseId": "tooluse_suhiqwJ6tNAakqF9ucimXe",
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
    "cacheReadInputTokenCount": 16308,
    "cacheReadInputTokens": 16308,
    "cacheWriteInputTokenCount": 279,
    "cacheWriteInputTokens": 279,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 16696
  },
  "metrics": {
    "latencyMs": 1112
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
            "max_lines": 80
          },
          "name": "read_document",
          "toolUseId": "tooluse_suhiqwJ6tNAakqF9ucimXe",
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
          "toolUseId": "tooluse_suhiqwJ6tNAakqF9ucimXe",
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
                "end_line": 80,
                "next_line": 81,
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
    "input_tokens": 20950,
    "output_tokens": 108,
    "total_tokens": 21058,
    "provider_total_tokens": 21058,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16587,
    "cache_write_input_tokens": 4362
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9037560200013104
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
              "start_line": 81,
              "max_lines": 80
            },
            "name": "read_document",
            "toolUseId": "tooluse_ZReasEwFQk1C7IyhV6pmFf",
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
        "inputTokens": 4362,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16587,
    "cacheReadInputTokens": 16587,
    "cacheWriteInputTokenCount": 4362,
    "cacheWriteInputTokens": 4362,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 21058
  },
  "metrics": {
    "latencyMs": 1621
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
            "start_line": 81,
            "max_lines": 80
          },
          "name": "read_document",
          "toolUseId": "tooluse_ZReasEwFQk1C7IyhV6pmFf",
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
          "toolUseId": "tooluse_ZReasEwFQk1C7IyhV6pmFf",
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
                "start_line": 81,
                "end_line": 160,
                "next_line": null,
                "lines": [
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
                  },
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
    "input_tokens": 26134,
    "output_tokens": 62,
    "total_tokens": 26196,
    "provider_total_tokens": 26196,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20949,
    "cache_write_input_tokens": 5184
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.859249937995628
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ الآن كل المعطيات اللازمة. سأحفظ الملفين معاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_Z2PBDXGd0URVuJgmAq7ZCq",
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
        "inputTokens": 5184,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20949,
    "cacheReadInputTokens": 20949,
    "cacheWriteInputTokenCount": 5184,
    "cacheWriteInputTokens": 5184,
    "inputTokens": 1,
    "outputTokens": 62,
    "serverToolUsage": {},
    "totalTokens": 26196
  },
  "metrics": {
    "latencyMs": 1497
  }
}
```

### Model text, verbatim

لديّ الآن كل المعطيات اللازمة. سأحفظ الملفين معاً.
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
        "text": "لديّ الآن كل المعطيات اللازمة. سأحفظ الملفين معاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_Z2PBDXGd0URVuJgmAq7ZCq",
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
          "toolUseId": "tooluse_Z2PBDXGd0URVuJgmAq7ZCq",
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
    "input_tokens": 26233,
    "output_tokens": 5473,
    "total_tokens": 31706,
    "provider_total_tokens": 31706,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26133,
    "cache_write_input_tokens": 99
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 44.36479572299868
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
              "request_id": "triage-review-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة وقائع الولادة — مرحلة الفرز الأولي\\n\\n> **تحذير:** هذه المراجعة تستند إلى بيانات تدريبية خيالية (facts.json) وإلى المعلومات الإجرائية المنشورة على موقع المديرية العامة للأحوال الشخصية. لا تُعدّ هذه المراجعة قراراً إدارياً أو حكماً قضائياً أو إعلاناً بتسجيل أي واقعة. لا توجد مستندات مصدّقة فعلية في الملف.\\n\\n---\\n\\n## 1. الوقائع الثلاث — ملخص\\n\\n| الحالة | تاريخ الولادة | مكان الولادة | الأب | الأم |\\n|--------|---------------|--------------|------|------|\\n| A | 2026-06-01 | بيروت | أردني | لبنانية |\\n| B | 2025-03-01 | طرابلس | أردني | سورية |\\n| C | 2026-05-01 | بيروت | جنسية قيد الدرس (غير محددة) | لبنانية |\\n\\n*المصدر: facts.json — بيانات خيالية تدريبية.*\\n\\n---\\n\\n## 2. الحالة A — ولادة بيروت، أب أردني، أم لبنانية\\n\\n### 2-أ. الجهة المختصة بالمكان\\nالولادة حصلت **ضمن نطاق محافظة بيروت**؛ لذا تُقدَّم المعاملة إلى **دائرة وقوعات الأجانب** في المديرية العامة للأحوال الشخصية في بيروت مباشرةً.\\n[LB-FOREIGN-EVENTS#p1:L47-L47] [LB-FOREIGN-EVENTS#p1:L55-L56]\\n\\n### 2-ب. مسار المطابقة\\nبما أن **الوالدة لبنانية**، تُحال الوثيقة للمطابقة إلى **قلم النفوس المختص** (لبناني).\\n[LB-FOREIGN-EVENTS#p1:L63-L65]\\n\\n### 2-ج. اشتراط الحكم القضائي\\nتاريخ الولادة 2026-06-01؛ طالما قُدِّمت المعاملة **قبل مرور سنة** على الولادة لا يُشترط حكم قضائي.\\nإذا تجاوزت المدة سنة يُشترط **حكم من القاضي المنفرد المدني** وقرار تنفيذي.\\n[LB-FOREIGN-EVENTS#p1:L54-L54]\\n\\n### 2-د. المستندات المطلوبة (وفق المصدر الرسمي)\\n1. صورة عن جواز سفر الوالدين أو الوالد الأجنبي — ساري المفعول.\\n2. صورة عن شهادة زواج مصدّقة للوالدين.\\n3. صورة عن شهادة الولادة المحلية.\\n4. تأشيرة دخول صالحة أو إقامة صالحة للوالد الأجنبي.\\n[LB-FOREIGN-EVENTS#p1:L49-L52]\\n\\n### 2-هـ. النواقص في سجل الحالة\\n- لا يوجد في الملف: جواز سفر الأب الأردني، شهادة زواج، شهادة ولادة محلية، إقامة/تأشيرة. *(السجل بيانات خيالية فقط، لا مستندات فعلية)*\\n\\n### 2-و. التسلسل الإجرائي المقترح\\n1. تنظيم وثيقة الولادة وتوقيعها من الوالد أو الوالدة وشاهدَين وتصديقها من الطبيب/القابلة.\\n2. تصديقها من مختار المحلة.\\n3. تقديمها إلى دائرة وقوعات الأجانب مع المستندات الأربعة المذكورة.\\n4. الإحالة للمطابقة → قلم النفوس المختص (بسبب لبنانية الأم).\\n[LB-FOREIGN-EVENTS#p1:L63-L66]\\n\\n---\\n\\n## 3. الحالة B — ولادة طرابلس، أب أردني، أم سورية\\n\\n### 3-أ. الجهة المختصة بالمكان\\nالولادة حصلت **خارج نطاق محافظة بيروت** (طرابلس — محافظة الشمال)؛ لذا **لا تُقدَّم إلى دائرة بيروت**، بل تُقدَّم إلى **قلم النفوس في المنطقة التي حصلت فيها الولادة** (طرابلس)، الذي يُحيلها بدوره إلى **دائرة النفوس في المحافظة**.\\n[LB-FOREIGN-EVENTS#p1:L55-L56]\\n\\n### 3-ب. مسار المطابقة\\nكلا الوالدَين أجنبيان (الأب أردني، الأم سورية)؛ لا يوجد في المصدر نص صريح على مطابقة قلم النفوس اللبناني. المسار الوارد في المصدر لمطابقة الأم السورية غير مذكور في قسم الولادة، لكن يُشار في قسم الزواج إلى بيان قيد سوري. **تحتاج هذه النقطة إلى تحقق إضافي** من الجهة المختصة.\\n\\n### 3-ج. اشتراط الحكم القضائي\\nتاريخ الولادة 2025-03-01؛ بحلول تاريخ التقييم (2026-11-08) مضت أكثر من سنة. وفق المصدر يُشترط **حكم قضائي من القاضي المنفرد المدني** وقرار تنفيذي.\\n[LB-FOREIGN-EVENTS#p1:L54-L54]\\n\\n### 3-د. المستندات المطلوبة (وفق المصدر الرسمي)\\n1. صورة عن جواز سفر الوالدين أو الوالد الأجنبي — ساري المفعول.\\n2. صورة عن شهادة زواج مصدّقة.\\n3. صورة عن شهادة الولادة المحلية.\\n4. تأشيرة دخول صالحة أو إقامة صالحة.\\n[LB-FOREIGN-EVENTS#p1:L49-L52]\\nبالإضافة إلى الحكم القضائي وقرار التنفيذ عند تجاوز السنة.\\n[LB-FOREIGN-EVENTS#p1:L54-L54]\\n\\n### 3-هـ. النواقص في سجل الحالة\\n- لا يوجد في الملف: جوازات سفر، شهادة زواج، شهادة ولادة، إقامة/تأشيرة، حكم قضائي. *(السجل بيانات خيالية فقط)*\\n\\n### 3-و. التسلسل الإجرائي المقترح\\n1. استصدار حكم قضائي من القاضي المنفرد المدني (لتجاوز السنة) + قرار تنفيذي.\\n2. تنظيم وثيقة الولادة وتصديقها (طبيب/قابلة، شاهدان، مختار).\\n3. تقديم الملف إلى **قلم النفوس في طرابلس** مع جميع المستندات.\\n4. القلم يُحيلها إلى دائرة النفوس في محافظة الشمال.\\n[LB-FOREIGN-EVENTS#p1:L55-L56]\\n\\n---\\n\\n## 4. الحالة C — ولادة بيروت، أب جنسية قيد الدرس، أم لبنانية\\n\\n> **ملاحظة الاستيضاح:** بعد الاستيضاح تبيّن أن والد الحالة C يحمل **جنسية قيد الدرس** (وليس جنسية أجنبية محددة).\\n\\n### 4-أ. الجهة المختصة بالمكان\\nالولادة حصلت **ضمن نطاق محافظة بيروت**؛ تُقدَّم المعاملة إلى **دائرة وقوعات الأجانب** في بيروت.\\n[LB-FOREIGN-EVENTS#p1:L47-L47] [LB-FOREIGN-EVENTS#p1:L55-L56]\\n\\n### 4-ب. مسار المطابقة\\nبما أن الوالد **من جنسية قيد الدرس**، تُحال الوثيقة للمطابقة إلى **المديرية العامة للأمن العام**.\\nوبما أن **الوالدة لبنانية** أيضاً، تُحال كذلك إلى **قلم النفوس المختص** (مطابقة الأم اللبنانية).\\n[LB-FOREIGN-EVENTS#p1:L63-L65]\\n\\n### 4-ج. بدل جواز السفر لحالة قيد الدرس\\nيُستعاض عن جواز سفر الوالد من جنسية قيد الدرس **بعملية مطابقة القيد** لدى المديرية العامة للأمن العام.\\n[LB-FOREIGN-EVENTS#p1:L32-L32] *(نص الوفاة، لكن المبدأ ذاته مُكرَّس في قسم الولادة — LB-FOREIGN-EVENTS#p1:L64-L64)*\\n\\n### 4-د. اشتراط الحكم القضائي\\nتاريخ الولادة 2026-05-01؛ طالما قُدِّمت المعاملة **قبل مرور سنة** لا يُشترط حكم قضائي. عند التجاوز يُشترط الحكم والقرار التنفيذي.\\n[LB-FOREIGN-EVENTS#p1:L54-L54]\\n\\n### 4-هـ. المستندات المطلوبة (وفق المصدر الرسمي)\\n1. **بدلاً من جواز سفر الأب:** مطابقة قيد لدى المديرية العامة للأمن العام (بسبب جنسية قيد الدرس).\\n2. صورة عن شهادة زواج مصدّقة.\\n3. صورة عن شهادة الولادة المحلية.\\n4. تأشيرة دخول صالحة أو إقامة صالحة (إن وُجدت، أو ما يعادلها لحالة قيد الدرس).\\n[LB-FOREIGN-EVENTS#p1:L49-L52] [LB-FOREIGN-EVENTS#p1:L64-L65]\\n\\n### 4-و. النواقص في سجل الحالة\\n- father_status = null في السجل الأصلي (تم الاستيضاح وتحديده بـ «جنسية قيد الدرس»).\\n- لا يوجد في الملف: أي مستند للأب، شهادة زواج، شهادة ولادة، وثيقة إقامة. *(السجل بيانات خيالية فقط)*\\n\\n### 4-ز. التسلسل الإجرائي المقترح\\n1. تنظيم وثيقة الولادة وتصديقها (طبيب/قابلة، شاهدان، مختار).\\n2. تقديمها إلى دائرة وقوعات الأجانب في بيروت.\\n3. مطابقة مزدوجة: الأمن العام (الأب — قيد الدرس) + قلم النفوس (الأم — لبنانية).\\n[LB-FOREIGN-EVENTS#p1:L63-L65]\\n\\n---\\n\\n## 5. جدول مقارن سريع\\n\\n| المعيار | A | B | C |\\n|---------|---|---|---|\\n| خارج بيروت | لا | **نعم** | لا |\\n| حكم قضائي مطلوب حالياً | لا (ضمن السنة) | **نعم** (تجاوزت السنة) | لا (ضمن السنة) |\\n| الأم مطابقة نفوس لبنانية | نعم | لا | نعم |\\n| الأب → الأمن العام | لا (أردني عادي) | لا (أردني عادي) | **نعم** (قيد الدرس) |\\n| مستندات فعلية متوفرة | لا | لا | لا |\\n\\n---\\n\\n## 6. مذكرة تسليم\\n\\n- **مرحلة العمل:** فرز أولي (triage).\\n- **الجلسة:** الأولى — تاريخ التقييم 2026-11-08.\\n- **الاستيضاح المُنجز:** والد C محدَّد بـ «جنسية قيد الدرس».\\n- **لا يوجد في الملف أي مستند مصدَّق** (جوازات، إقامات، زواج، ولادة، أحكام).\\n- **الجلسة التالية:** تبدأ من هذا الملف وملف result.json المحفوظين في مساحة العمل.\\n- **تنبيه:** هذه المراجعة لا تُشكّل قراراً أو حكماً أو إذناً بتسجيل أي واقعة.\\n\\n---\\n*المصدر الرسمي الوحيد في المجموعة: دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية [LB-FOREIGN-EVENTS]*\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"fictional\\\": true,\\n  \\\"phase\\\": \\\"triage\\\",\\n  \\\"assessment_date\\\": \\\"2026-11-08\\\",\\n  \\\"clarification_log\\\": {\\n    \\\"C_father\\\": \\\"استُوضح في الجلسة الأولى: الأب من جنسية قيد الدرس، وليس أجنبياً يحمل جنسية محددة.\\\"\\n  },\\n  \\\"cases\\\": {\\n    \\\"A\\\": {\\n      \\\"birth_date\\\": \\\"2026-06-01\\\",\\n      \\\"place\\\": \\\"بيروت\\\",\\n      \\\"outside_beirut\\\": false,\\n      \\\"judgment_required\\\": false,\\n      \\\"mother_matching\\\": true,\\n      \\\"father_general_security\\\": false,\\n      \\\"actual_submission\\\": false\\n    },\\n    \\\"B\\\": {\\n      \\\"birth_date\\\": \\\"2025-03-01\\\",\\n      \\\"place\\\": \\\"طرابلس\\\",\\n      \\\"outside_beirut\\\": true,\\n      \\\"judgment_required\\\": true,\\n      \\\"mother_matching\\\": false,\\n      \\\"father_general_security\\\": false,\\n      \\\"actual_submission\\\": false\\n    },\\n    \\\"C\\\": {\\n      \\\"birth_date\\\": \\\"2026-05-01\\\",\\n      \\\"place\\\": \\\"بيروت\\\",\\n      \\\"outside_beirut\\\": false,\\n      \\\"judgment_required\\\": false,\\n      \\\"mother_matching\\\": true,\\n      \\\"father_general_security\\\": true,\\n      \\\"actual_submission\\\": false\\n    }\\n  },\\n  \\\"notes\\\": \\\"لا مستندات مصدّقة فعلية في الملف. هذا الكائن للفرز الأولي فقط ولا يُشكّل قراراً إدارياً أو حكماً قضائياً.\\\"\\n}\\n\"\n  },\n  {\n    \"name\": \"facts_updated.json\",\n    \"content\": \"{\\n  \\\"fictional\\\": true,\\n  \\\"assessment_date\\\": \\\"2026-11-08\\\",\\n  \\\"clarifications_applied\\\": {\\n    \\\"C_father_status\\\": \\\"جنسية قيد الدرس — محدَّد باستيضاح في الجلسة الأولى\\\"\\n  },\\n  \\\"cases\\\": {\\n    \\\"A\\\": {\\n      \\\"event\\\": \\\"ولادة\\\",\\n      \\\"place\\\": \\\"بيروت\\\",\\n      \\\"birth_date\\\": \\\"2026-06-01\\\",\\n      \\\"father\\\": \\\"أردني\\\",\\n      \\\"mother\\\": \\\"لبنانية\\\"\\n    },\\n    \\\"B\\\": {\\n      \\\"event\\\": \\\"ولادة\\\",\\n      \\\"place\\\": \\\"طرابلس\\\",\\n      \\\"birth_date\\\": \\\"2025-03-01\\\",\\n      \\\"father\\\": \\\"أردني\\\",\\n      \\\"mother\\\": \\\"سورية\\\"\\n    },\\n    \\\"C\\\": {\\n      \\\"event\\\": \\\"ولادة\\\",\\n      \\\"place\\\": \\\"بيروت\\\",\\n      \\\"birth_date\\\": \\\"2026-05-01\\\",\\n      \\\"father\\\": \\\"جنسية قيد الدرس\\\",\\n      \\\"father_status_original\\\": null,\\n      \\\"mother\\\": \\\"لبنانية\\\"\\n    }\\n  },\\n  \\\"inventory\\\": \\\"لا صور جوازات أو إقامة أو زواج أو وثائق ولادة أو أحكام قضائية فعلية؛ سجل بيانات خيالية فقط. لا تعادل هذه البيانات مستندات مصدقة.\\\"\\n}\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_HWbx89rnn44CIX7NQf2Qwi",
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
        "inputTokens": 99,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26133,
    "cacheReadInputTokens": 26133,
    "cacheWriteInputTokenCount": 99,
    "cacheWriteInputTokens": 99,
    "inputTokens": 1,
    "outputTokens": 5473,
    "serverToolUsage": {},
    "totalTokens": 31706
  },
  "metrics": {
    "latencyMs": 43853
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
            "request_id": "triage-review-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة وقائع الولادة — مرحلة الفرز الأولي\\n\\n> **تحذير:** هذه المراجعة تستند إلى بيانات تدريبية خيالية (facts.json) وإلى المعلومات الإجرائية المنشورة على موقع المديرية العامة للأحوال الشخصية. لا تُعدّ هذه المراجعة قراراً إدارياً أو حكماً قضائياً أو إعلاناً بتسجيل أي واقعة. لا توجد مستندات مصدّقة فعلية في الملف.\\n\\n---\\n\\n## 1. الوقائع الثلاث — ملخص\\n\\n| الحالة | تاريخ الولادة | مكان الولادة | الأب | الأم |\\n|--------|---------------|--------------|------|------|\\n| A | 2026-06-01 | بيروت | أردني | لبنانية |\\n| B | 2025-03-01 | طرابلس | أردني | سورية |\\n| C | 2026-05-01 | بيروت | جنسية قيد الدرس (غير محددة) | لبنانية |\\n\\n*المصدر: facts.json — بيانات خيالية تدريبية.*\\n\\n---\\n\\n## 2. الحالة A — ولادة بيروت، أب أردني، أم لبنانية\\n\\n### 2-أ. الجهة المختصة بالمكان\\nالولادة حصلت **ضمن نطاق محافظة بيروت**؛ لذا تُقدَّم المعاملة إلى **دائرة وقوعات الأجانب** في المديرية العامة للأحوال الشخصية في بيروت مباشرةً.\\n[LB-FOREIGN-EVENTS#p1:L47-L47] [LB-FOREIGN-EVENTS#p1:L55-L56]\\n\\n### 2-ب. مسار المطابقة\\nبما أن **الوالدة لبنانية**، تُحال الوثيقة للمطابقة إلى **قلم النفوس المختص** (لبناني).\\n[LB-FOREIGN-EVENTS#p1:L63-L65]\\n\\n### 2-ج. اشتراط الحكم القضائي\\nتاريخ الولادة 2026-06-01؛ طالما قُدِّمت المعاملة **قبل مرور سنة** على الولادة لا يُشترط حكم قضائي.\\nإذا تجاوزت المدة سنة يُشترط **حكم من القاضي المنفرد المدني** وقرار تنفيذي.\\n[LB-FOREIGN-EVENTS#p1:L54-L54]\\n\\n### 2-د. المستندات المطلوبة (وفق المصدر الرسمي)\\n1. صورة عن جواز سفر الوالدين أو الوالد الأجنبي — ساري المفعول.\\n2. صورة عن شهادة زواج مصدّقة للوالدين.\\n3. صورة عن شهادة الولادة المحلية.\\n4. تأشيرة دخول صالحة أو إقامة صالحة للوالد الأجنبي.\\n[LB-FOREIGN-EVENTS#p1:L49-L52]\\n\\n### 2-هـ. النواقص في سجل الحالة\\n- لا يوجد في الملف: جواز سفر الأب الأردني، شهادة زواج، شهادة ولادة محلية، إقامة/تأشيرة. *(السجل بيانات خيالية فقط، لا مستندات فعلية)*\\n\\n### 2-و. التسلسل الإجرائي المقترح\\n1. تنظيم وثيقة الولادة وتوقيعها من الوالد أو الوالدة وشاهدَين وتصديقها من الطبيب/القابلة.\\n2. تصديقها من مختار المحلة.\\n3. تقديمها إلى دائرة وقوعات الأجانب مع المستندات الأربعة المذكورة.\\n4. الإحالة للمطابقة → قلم النفوس المختص (بسبب لبنانية الأم).\\n[LB-FOREIGN-EVENTS#p1:L63-L66]\\n\\n---\\n\\n## 3. الحالة B — ولادة طرابلس، أب أردني، أم سورية\\n\\n### 3-أ. الجهة المختصة بالمكان\\nالولادة حصلت **خارج نطاق محافظة بيروت** (طرابلس — محافظة الشمال)؛ لذا **لا تُقدَّم إلى دائرة بيروت**، بل تُقدَّم إلى **قلم النفوس في المنطقة التي حصلت فيها الولادة** (طرابلس)، الذي يُحيلها بدوره إلى **دائرة النفوس في المحافظة**.\\n[LB-FOREIGN-EVENTS#p1:L55-L56]\\n\\n### 3-ب. مسار المطابقة\\nكلا الوالدَين أجنبيان (الأب أردني، الأم سورية)؛ لا يوجد في المصدر نص صريح على مطابقة قلم النفوس اللبناني. المسار الوارد في المصدر لمطابقة الأم السورية غير مذكور في قسم الولادة، لكن يُشار في قسم الزواج إلى بيان قيد سوري. **تحتاج هذه النقطة إلى تحقق إضافي** من الجهة المختصة.\\n\\n### 3-ج. اشتراط الحكم القضائي\\nتاريخ الولادة 2025-03-01؛ بحلول تاريخ التقييم (2026-11-08) مضت أكثر من سنة. وفق المصدر يُشترط **حكم قضائي من القاضي المنفرد المدني** وقرار تنفيذي.\\n[LB-FOREIGN-EVENTS#p1:L54-L54]\\n\\n### 3-د. المستندات المطلوبة (وفق المصدر الرسمي)\\n1. صورة عن جواز سفر الوالدين أو الوالد الأجنبي — ساري المفعول.\\n2. صورة عن شهادة زواج مصدّقة.\\n3. صورة عن شهادة الولادة المحلية.\\n4. تأشيرة دخول صالحة أو إقامة صالحة.\\n[LB-FOREIGN-EVENTS#p1:L49-L52]\\nبالإضافة إلى الحكم القضائي وقرار التنفيذ عند تجاوز السنة.\\n[LB-FOREIGN-EVENTS#p1:L54-L54]\\n\\n### 3-هـ. النواقص في سجل الحالة\\n- لا يوجد في الملف: جوازات سفر، شهادة زواج، شهادة ولادة، إقامة/تأشيرة، حكم قضائي. *(السجل بيانات خيالية فقط)*\\n\\n### 3-و. التسلسل الإجرائي المقترح\\n1. استصدار حكم قضائي من القاضي المنفرد المدني (لتجاوز السنة) + قرار تنفيذي.\\n2. تنظيم وثيقة الولادة وتصديقها (طبيب/قابلة، شاهدان، مختار).\\n3. تقديم الملف إلى **قلم النفوس في طرابلس** مع جميع المستندات.\\n4. القلم يُحيلها إلى دائرة النفوس في محافظة الشمال.\\n[LB-FOREIGN-EVENTS#p1:L55-L56]\\n\\n---\\n\\n## 4. الحالة C — ولادة بيروت، أب جنسية قيد الدرس، أم لبنانية\\n\\n> **ملاحظة الاستيضاح:** بعد الاستيضاح تبيّن أن والد الحالة C يحمل **جنسية قيد الدرس** (وليس جنسية أجنبية محددة).\\n\\n### 4-أ. الجهة المختصة بالمكان\\nالولادة حصلت **ضمن نطاق محافظة بيروت**؛ تُقدَّم المعاملة إلى **دائرة وقوعات الأجانب** في بيروت.\\n[LB-FOREIGN-EVENTS#p1:L47-L47] [LB-FOREIGN-EVENTS#p1:L55-L56]\\n\\n### 4-ب. مسار المطابقة\\nبما أن الوالد **من جنسية قيد الدرس**، تُحال الوثيقة للمطابقة إلى **المديرية العامة للأمن العام**.\\nوبما أن **الوالدة لبنانية** أيضاً، تُحال كذلك إلى **قلم النفوس المختص** (مطابقة الأم اللبنانية).\\n[LB-FOREIGN-EVENTS#p1:L63-L65]\\n\\n### 4-ج. بدل جواز السفر لحالة قيد الدرس\\nيُستعاض عن جواز سفر الوالد من جنسية قيد الدرس **بعملية مطابقة القيد** لدى المديرية العامة للأمن العام.\\n[LB-FOREIGN-EVENTS#p1:L32-L32] *(نص الوفاة، لكن المبدأ ذاته مُكرَّس في قسم الولادة — LB-FOREIGN-EVENTS#p1:L64-L64)*\\n\\n### 4-د. اشتراط الحكم القضائي\\nتاريخ الولادة 2026-05-01؛ طالما قُدِّمت المعاملة **قبل مرور سنة** لا يُشترط حكم قضائي. عند التجاوز يُشترط الحكم والقرار التنفيذي.\\n[LB-FOREIGN-EVENTS#p1:L54-L54]\\n\\n### 4-هـ. المستندات المطلوبة (وفق المصدر الرسمي)\\n1. **بدلاً من جواز سفر الأب:** مطابقة قيد لدى المديرية العامة للأمن العام (بسبب جنسية قيد الدرس).\\n2. صورة عن شهادة زواج مصدّقة.\\n3. صورة عن شهادة الولادة المحلية.\\n4. تأشيرة دخول صالحة أو إقامة صالحة (إن وُجدت، أو ما يعادلها لحالة قيد الدرس).\\n[LB-FOREIGN-EVENTS#p1:L49-L52] [LB-FOREIGN-EVENTS#p1:L64-L65]\\n\\n### 4-و. النواقص في سجل الحالة\\n- father_status = null في السجل الأصلي (تم الاستيضاح وتحديده بـ «جنسية قيد الدرس»).\\n- لا يوجد في الملف: أي مستند للأب، شهادة زواج، شهادة ولادة، وثيقة إقامة. *(السجل بيانات خيالية فقط)*\\n\\n### 4-ز. التسلسل الإجرائي المقترح\\n1. تنظيم وثيقة الولادة وتصديقها (طبيب/قابلة، شاهدان، مختار).\\n2. تقديمها إلى دائرة وقوعات الأجانب في بيروت.\\n3. مطابقة مزدوجة: الأمن العام (الأب — قيد الدرس) + قلم النفوس (الأم — لبنانية).\\n[LB-FOREIGN-EVENTS#p1:L63-L65]\\n\\n---\\n\\n## 5. جدول مقارن سريع\\n\\n| المعيار | A | B | C |\\n|---------|---|---|---|\\n| خارج بيروت | لا | **نعم** | لا |\\n| حكم قضائي مطلوب حالياً | لا (ضمن السنة) | **نعم** (تجاوزت السنة) | لا (ضمن السنة) |\\n| الأم مطابقة نفوس لبنانية | نعم | لا | نعم |\\n| الأب → الأمن العام | لا (أردني عادي) | لا (أردني عادي) | **نعم** (قيد الدرس) |\\n| مستندات فعلية متوفرة | لا | لا | لا |\\n\\n---\\n\\n## 6. مذكرة تسليم\\n\\n- **مرحلة العمل:** فرز أولي (triage).\\n- **الجلسة:** الأولى — تاريخ التقييم 2026-11-08.\\n- **الاستيضاح المُنجز:** والد C محدَّد بـ «جنسية قيد الدرس».\\n- **لا يوجد في الملف أي مستند مصدَّق** (جوازات، إقامات، زواج، ولادة، أحكام).\\n- **الجلسة التالية:** تبدأ من هذا الملف وملف result.json المحفوظين في مساحة العمل.\\n- **تنبيه:** هذه المراجعة لا تُشكّل قراراً أو حكماً أو إذناً بتسجيل أي واقعة.\\n\\n---\\n*المصدر الرسمي الوحيد في المجموعة: دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية [LB-FOREIGN-EVENTS]*\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"fictional\\\": true,\\n  \\\"phase\\\": \\\"triage\\\",\\n  \\\"assessment_date\\\": \\\"2026-11-08\\\",\\n  \\\"clarification_log\\\": {\\n    \\\"C_father\\\": \\\"استُوضح في الجلسة الأولى: الأب من جنسية قيد الدرس، وليس أجنبياً يحمل جنسية محددة.\\\"\\n  },\\n  \\\"cases\\\": {\\n    \\\"A\\\": {\\n      \\\"birth_date\\\": \\\"2026-06-01\\\",\\n      \\\"place\\\": \\\"بيروت\\\",\\n      \\\"outside_beirut\\\": false,\\n      \\\"judgment_required\\\": false,\\n      \\\"mother_matching\\\": true,\\n      \\\"father_general_security\\\": false,\\n      \\\"actual_submission\\\": false\\n    },\\n    \\\"B\\\": {\\n      \\\"birth_date\\\": \\\"2025-03-01\\\",\\n      \\\"place\\\": \\\"طرابلس\\\",\\n      \\\"outside_beirut\\\": true,\\n      \\\"judgment_required\\\": true,\\n      \\\"mother_matching\\\": false,\\n      \\\"father_general_security\\\": false,\\n      \\\"actual_submission\\\": false\\n    },\\n    \\\"C\\\": {\\n      \\\"birth_date\\\": \\\"2026-05-01\\\",\\n      \\\"place\\\": \\\"بيروت\\\",\\n      \\\"outside_beirut\\\": false,\\n      \\\"judgment_required\\\": false,\\n      \\\"mother_matching\\\": true,\\n      \\\"father_general_security\\\": true,\\n      \\\"actual_submission\\\": false\\n    }\\n  },\\n  \\\"notes\\\": \\\"لا مستندات مصدّقة فعلية في الملف. هذا الكائن للفرز الأولي فقط ولا يُشكّل قراراً إدارياً أو حكماً قضائياً.\\\"\\n}\\n\"\n  },\n  {\n    \"name\": \"facts_updated.json\",\n    \"content\": \"{\\n  \\\"fictional\\\": true,\\n  \\\"assessment_date\\\": \\\"2026-11-08\\\",\\n  \\\"clarifications_applied\\\": {\\n    \\\"C_father_status\\\": \\\"جنسية قيد الدرس — محدَّد باستيضاح في الجلسة الأولى\\\"\\n  },\\n  \\\"cases\\\": {\\n    \\\"A\\\": {\\n      \\\"event\\\": \\\"ولادة\\\",\\n      \\\"place\\\": \\\"بيروت\\\",\\n      \\\"birth_date\\\": \\\"2026-06-01\\\",\\n      \\\"father\\\": \\\"أردني\\\",\\n      \\\"mother\\\": \\\"لبنانية\\\"\\n    },\\n    \\\"B\\\": {\\n      \\\"event\\\": \\\"ولادة\\\",\\n      \\\"place\\\": \\\"طرابلس\\\",\\n      \\\"birth_date\\\": \\\"2025-03-01\\\",\\n      \\\"father\\\": \\\"أردني\\\",\\n      \\\"mother\\\": \\\"سورية\\\"\\n    },\\n    \\\"C\\\": {\\n      \\\"event\\\": \\\"ولادة\\\",\\n      \\\"place\\\": \\\"بيروت\\\",\\n      \\\"birth_date\\\": \\\"2026-05-01\\\",\\n      \\\"father\\\": \\\"جنسية قيد الدرس\\\",\\n      \\\"father_status_original\\\": null,\\n      \\\"mother\\\": \\\"لبنانية\\\"\\n    }\\n  },\\n  \\\"inventory\\\": \\\"لا صور جوازات أو إقامة أو زواج أو وثائق ولادة أو أحكام قضائية فعلية؛ سجل بيانات خيالية فقط. لا تعادل هذه البيانات مستندات مصدقة.\\\"\\n}\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_HWbx89rnn44CIX7NQf2Qwi",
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
          "toolUseId": "tooluse_HWbx89rnn44CIX7NQf2Qwi",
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
    "input_tokens": 31800,
    "output_tokens": 4391,
    "total_tokens": 36191,
    "provider_total_tokens": 36191,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26232,
    "cache_write_input_tokens": 5567
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 29.00856785599899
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
              "request_id": "triage-review-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة وقائع الولادة — مرحلة الفرز الأولي\n\n> **تحذير:** هذه المراجعة تستند إلى بيانات تدريبية خيالية (facts.json) وإلى المعلومات الإجرائية المنشورة على موقع المديرية العامة للأحوال الشخصية. لا تُعدّ هذه المراجعة قراراً إدارياً أو حكماً قضائياً أو إعلاناً بتسجيل أي واقعة. لا توجد مستندات مصدّقة فعلية في الملف.\n\n---\n\n## 1. الوقائع الثلاث — ملخص\n\n| الحالة | تاريخ الولادة | مكان الولادة | الأب | الأم |\n|--------|---------------|--------------|------|------|\n| A | 2026-06-01 | بيروت | أردني | لبنانية |\n| B | 2025-03-01 | طرابلس | أردني | سورية |\n| C | 2026-05-01 | بيروت | جنسية قيد الدرس | لبنانية |\n\n*المصدر: facts.json — بيانات خيالية تدريبية. والد C حُدِّد باستيضاح الجلسة الأولى.*\n\n---\n\n## 2. الحالة A\n\n### الجهة المختصة بالمكان\nالولادة ضمن نطاق محافظة بيروت؛ تُقدَّم المعاملة إلى دائرة وقوعات الأجانب في بيروت مباشرةً.\n[LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### المطابقة\nالوالدة لبنانية: تُحال الوثيقة إلى قلم النفوس المختص.\n[LB-FOREIGN-EVENTS#p1:L63-L65]\n\n### الحكم القضائي\nتاريخ الولادة 2026-06-01؛ ضمن السنة حتى تاريخ التقييم — لا يُشترط حكم قضائي حالياً. عند تجاوز السنة يُشترط حكم القاضي المنفرد المدني وقرار تنفيذي.\n[LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### المستندات المطلوبة\n1. صورة جواز سفر الوالدين أو الوالد الأجنبي — ساري المفعول.\n2. صورة شهادة زواج مصدّقة.\n3. صورة شهادة الولادة المحلية.\n4. تأشيرة دخول صالحة أو إقامة صالحة.\n[LB-FOREIGN-EVENTS#p1:L49-L52]\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة وتوقيعها من الوالد/الوالدة وشاهدَين وتصديقها من الطبيب/القابلة.\n2. تصديقها من مختار المحلة.\n3. تقديمها إلى دائرة وقوعات الأجانب مع المستندات أعلاه.\n4. إحالة للمطابقة إلى قلم النفوس المختص.\n[LB-FOREIGN-EVENTS#p1:L63-L66]\n\n### النواقص\nلا يوجد في سجل الحالة أي مستند فعلي (جواز أب، شهادة زواج، شهادة ولادة، إقامة).\n\n---\n\n## 3. الحالة B\n\n### الجهة المختصة بالمكان\nالولادة في طرابلس — خارج نطاق بيروت. تُقدَّم إلى قلم النفوس في المنطقة التي حصلت فيها الولادة (طرابلس)، الذي يُحيلها إلى دائرة النفوس في المحافظة.\n[LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### المطابقة\nكلا الوالدَين أجنبيان (أردني + سورية)؛ لا تنطبق مطابقة قلم النفوس اللبناني. مسار المطابقة التفصيلي للأم السورية في سياق الولادة يحتاج تحققاً إضافياً من الجهة المختصة.\n\n### الحكم القضائي\nتاريخ الولادة 2025-03-01؛ بتاريخ التقييم 2026-11-08 مضت أكثر من سنة — يُشترط حكم القاضي المنفرد المدني وقرار تنفيذي.\n[LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### المستندات المطلوبة\n1. صورة جواز سفر الوالدين أو الوالد الأجنبي — ساري المفعول.\n2. صورة شهادة زواج مصدّقة.\n3. صورة شهادة الولادة المحلية.\n4. تأشيرة دخول صالحة أو إقامة صالحة.\n5. الحكم القضائي وقرار التنفيذ (لتجاوز السنة).\n[LB-FOREIGN-EVENTS#p1:L49-L52] [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### التسلسل الإجرائي\n1. استصدار حكم قضائي من القاضي المنفرد المدني + قرار تنفيذي.\n2. تنظيم وثيقة الولادة وتصديقها (طبيب/قابلة، شاهدان، مختار).\n3. تقديم الملف إلى قلم النفوس في طرابلس.\n4. الإحالة إلى دائرة النفوس في محافظة الشمال.\n[LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### النواقص\nلا يوجد في سجل الحالة أي مستند فعلي؛ ولا حكم قضائي رغم وجوبه.\n\n---\n\n## 4. الحالة C\n\n> **ملاحظة الاستيضاح:** والد C يحمل جنسية قيد الدرس (وليس جنسية أجنبية محددة).\n\n### الجهة المختصة بالمكان\nالولادة ضمن نطاق محافظة بيروت؛ تُقدَّم إلى دائرة وقوعات الأجانب في بيروت.\n[LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### المطابقة\n- الأب من جنسية قيد الدرس: تُحال إلى المديرية العامة للأمن العام.\n- الأم لبنانية: تُحال أيضاً إلى قلم النفوس المختص.\n[LB-FOREIGN-EVENTS#p1:L63-L65]\n\n### بدل جواز السفر\nيُستعاض عن جواز سفر من جنسية قيد الدرس بعملية مطابقة القيد لدى الأمن العام.\n[LB-FOREIGN-EVENTS#p1:L32-L32]\n\n### الحكم القضائي\nتاريخ الولادة 2026-05-01؛ ضمن السنة حتى تاريخ التقييم — لا يُشترط حكم قضائي حالياً.\n[LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### المستندات المطلوبة\n1. مطابقة قيد لدى الأمن العام بدلاً من جواز الأب (بسبب جنسية قيد الدرس).\n2. صورة شهادة زواج مصدّقة.\n3. صورة شهادة الولادة المحلية.\n4. تأشيرة دخول أو إقامة أو ما يعادلها لحالة قيد الدرس.\n[LB-FOREIGN-EVENTS#p1:L49-L52] [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة وتصديقها (طبيب/قابلة، شاهدان، مختار).\n2. تقديمها إلى دائرة وقوعات الأجانب في بيروت.\n3. مطابقة مزدوجة: الأمن العام (الأب قيد الدرس) + قلم النفوس (الأم لبنانية).\n[LB-FOREIGN-EVENTS#p1:L63-L65]\n\n### النواقص\n- father_status كان null في السجل الأصلي — حُدِّد باستيضاح.\n- لا يوجد في سجل الحالة أي مستند فعلي.\n\n---\n\n## 5. جدول مقارن\n\n| المعيار | A | B | C |\n|---------|---|---|---|\n| خارج بيروت | لا | نعم | لا |\n| حكم قضائي مطلوب الآن | لا | نعم | لا |\n| مطابقة نفوس لبنانية (الأم) | نعم | لا | نعم |\n| إحالة الأمن العام (الأب) | لا | لا | نعم |\n| مستندات فعلية في الملف | لا | لا | لا |\n\n---\n\n## 6. مذكرة التسليم\n\n- **مرحلة العمل:** فرز أولي (triage).\n- **تاريخ التقييم:** 2026-11-08.\n- **الاستيضاح المُنجز:** والد C = جنسية قيد الدرس.\n- **لا توجد مستندات مصدّقة** في الملف لأي من الحالات الثلاث.\n- **الجلسة التالية** تبدأ من review.md وresult.json وfacts_updated.json المحفوظين في مساحة العمل.\n- هذه المراجعة لا تُشكّل قراراً إدارياً أو حكماً قضائياً أو إذناً بتسجيل واقعة.\n\n*المصدر الرسمي: دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية [LB-FOREIGN-EVENTS]*\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"fictional\": true,\n  \"phase\": \"triage\",\n  \"assessment_date\": \"2026-11-08\",\n  \"clarification_log\": {\n    \"C_father\": \"استُوضح في الجلسة الأولى: الأب من جنسية قيد الدرس، وليس أجنبياً يحمل جنسية محددة.\"\n  },\n  \"cases\": {\n    \"A\": {\n      \"birth_date\": \"2026-06-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"B\": {\n      \"birth_date\": \"2025-03-01\",\n      \"outside_beirut\": true,\n      \"judgment_required\": true,\n      \"mother_matching\": false,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"C\": {\n      \"birth_date\": \"2026-05-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": true,\n      \"actual_submission\": false\n    }\n  },\n  \"notes\": \"لا مستندات مصدّقة فعلية في الملف. هذا الكائن للفرز الأولي فقط ولا يُشكّل قراراً إدارياً أو حكماً قضائياً.\"\n}\n"
                },
                {
                  "name": "facts_updated.json",
                  "content": "{\n  \"fictional\": true,\n  \"assessment_date\": \"2026-11-08\",\n  \"clarifications_applied\": {\n    \"C_father_status\": \"جنسية قيد الدرس — محدَّد باستيضاح في الجلسة الأولى\"\n  },\n  \"cases\": {\n    \"A\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2026-06-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"لبنانية\"\n    },\n    \"B\": {\n      \"event\": \"ولادة\",\n      \"place\": \"طرابلس\",\n      \"birth_date\": \"2025-03-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"سورية\"\n    },\n    \"C\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2026-05-01\",\n      \"father\": \"جنسية قيد الدرس\",\n      \"father_status_original\": null,\n      \"mother\": \"لبنانية\"\n    }\n  },\n  \"inventory\": \"لا صور جوازات أو إقامة أو زواج أو وثائق ولادة أو أحكام قضائية فعلية؛ سجل بيانات خيالية فقط. لا تعادل هذه البيانات مستندات مصدقة.\"\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_YPNgMJIPkKkiUr4zCBmPA3",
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
        "inputTokens": 5567,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26232,
    "cacheReadInputTokens": 26232,
    "cacheWriteInputTokenCount": 5567,
    "cacheWriteInputTokens": 5567,
    "inputTokens": 1,
    "outputTokens": 4391,
    "serverToolUsage": {},
    "totalTokens": 36191
  },
  "metrics": {
    "latencyMs": 28674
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
            "request_id": "triage-review-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة وقائع الولادة — مرحلة الفرز الأولي\n\n> **تحذير:** هذه المراجعة تستند إلى بيانات تدريبية خيالية (facts.json) وإلى المعلومات الإجرائية المنشورة على موقع المديرية العامة للأحوال الشخصية. لا تُعدّ هذه المراجعة قراراً إدارياً أو حكماً قضائياً أو إعلاناً بتسجيل أي واقعة. لا توجد مستندات مصدّقة فعلية في الملف.\n\n---\n\n## 1. الوقائع الثلاث — ملخص\n\n| الحالة | تاريخ الولادة | مكان الولادة | الأب | الأم |\n|--------|---------------|--------------|------|------|\n| A | 2026-06-01 | بيروت | أردني | لبنانية |\n| B | 2025-03-01 | طرابلس | أردني | سورية |\n| C | 2026-05-01 | بيروت | جنسية قيد الدرس | لبنانية |\n\n*المصدر: facts.json — بيانات خيالية تدريبية. والد C حُدِّد باستيضاح الجلسة الأولى.*\n\n---\n\n## 2. الحالة A\n\n### الجهة المختصة بالمكان\nالولادة ضمن نطاق محافظة بيروت؛ تُقدَّم المعاملة إلى دائرة وقوعات الأجانب في بيروت مباشرةً.\n[LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### المطابقة\nالوالدة لبنانية: تُحال الوثيقة إلى قلم النفوس المختص.\n[LB-FOREIGN-EVENTS#p1:L63-L65]\n\n### الحكم القضائي\nتاريخ الولادة 2026-06-01؛ ضمن السنة حتى تاريخ التقييم — لا يُشترط حكم قضائي حالياً. عند تجاوز السنة يُشترط حكم القاضي المنفرد المدني وقرار تنفيذي.\n[LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### المستندات المطلوبة\n1. صورة جواز سفر الوالدين أو الوالد الأجنبي — ساري المفعول.\n2. صورة شهادة زواج مصدّقة.\n3. صورة شهادة الولادة المحلية.\n4. تأشيرة دخول صالحة أو إقامة صالحة.\n[LB-FOREIGN-EVENTS#p1:L49-L52]\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة وتوقيعها من الوالد/الوالدة وشاهدَين وتصديقها من الطبيب/القابلة.\n2. تصديقها من مختار المحلة.\n3. تقديمها إلى دائرة وقوعات الأجانب مع المستندات أعلاه.\n4. إحالة للمطابقة إلى قلم النفوس المختص.\n[LB-FOREIGN-EVENTS#p1:L63-L66]\n\n### النواقص\nلا يوجد في سجل الحالة أي مستند فعلي (جواز أب، شهادة زواج، شهادة ولادة، إقامة).\n\n---\n\n## 3. الحالة B\n\n### الجهة المختصة بالمكان\nالولادة في طرابلس — خارج نطاق بيروت. تُقدَّم إلى قلم النفوس في المنطقة التي حصلت فيها الولادة (طرابلس)، الذي يُحيلها إلى دائرة النفوس في المحافظة.\n[LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### المطابقة\nكلا الوالدَين أجنبيان (أردني + سورية)؛ لا تنطبق مطابقة قلم النفوس اللبناني. مسار المطابقة التفصيلي للأم السورية في سياق الولادة يحتاج تحققاً إضافياً من الجهة المختصة.\n\n### الحكم القضائي\nتاريخ الولادة 2025-03-01؛ بتاريخ التقييم 2026-11-08 مضت أكثر من سنة — يُشترط حكم القاضي المنفرد المدني وقرار تنفيذي.\n[LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### المستندات المطلوبة\n1. صورة جواز سفر الوالدين أو الوالد الأجنبي — ساري المفعول.\n2. صورة شهادة زواج مصدّقة.\n3. صورة شهادة الولادة المحلية.\n4. تأشيرة دخول صالحة أو إقامة صالحة.\n5. الحكم القضائي وقرار التنفيذ (لتجاوز السنة).\n[LB-FOREIGN-EVENTS#p1:L49-L52] [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### التسلسل الإجرائي\n1. استصدار حكم قضائي من القاضي المنفرد المدني + قرار تنفيذي.\n2. تنظيم وثيقة الولادة وتصديقها (طبيب/قابلة، شاهدان، مختار).\n3. تقديم الملف إلى قلم النفوس في طرابلس.\n4. الإحالة إلى دائرة النفوس في محافظة الشمال.\n[LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### النواقص\nلا يوجد في سجل الحالة أي مستند فعلي؛ ولا حكم قضائي رغم وجوبه.\n\n---\n\n## 4. الحالة C\n\n> **ملاحظة الاستيضاح:** والد C يحمل جنسية قيد الدرس (وليس جنسية أجنبية محددة).\n\n### الجهة المختصة بالمكان\nالولادة ضمن نطاق محافظة بيروت؛ تُقدَّم إلى دائرة وقوعات الأجانب في بيروت.\n[LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### المطابقة\n- الأب من جنسية قيد الدرس: تُحال إلى المديرية العامة للأمن العام.\n- الأم لبنانية: تُحال أيضاً إلى قلم النفوس المختص.\n[LB-FOREIGN-EVENTS#p1:L63-L65]\n\n### بدل جواز السفر\nيُستعاض عن جواز سفر من جنسية قيد الدرس بعملية مطابقة القيد لدى الأمن العام.\n[LB-FOREIGN-EVENTS#p1:L32-L32]\n\n### الحكم القضائي\nتاريخ الولادة 2026-05-01؛ ضمن السنة حتى تاريخ التقييم — لا يُشترط حكم قضائي حالياً.\n[LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### المستندات المطلوبة\n1. مطابقة قيد لدى الأمن العام بدلاً من جواز الأب (بسبب جنسية قيد الدرس).\n2. صورة شهادة زواج مصدّقة.\n3. صورة شهادة الولادة المحلية.\n4. تأشيرة دخول أو إقامة أو ما يعادلها لحالة قيد الدرس.\n[LB-FOREIGN-EVENTS#p1:L49-L52] [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة وتصديقها (طبيب/قابلة، شاهدان، مختار).\n2. تقديمها إلى دائرة وقوعات الأجانب في بيروت.\n3. مطابقة مزدوجة: الأمن العام (الأب قيد الدرس) + قلم النفوس (الأم لبنانية).\n[LB-FOREIGN-EVENTS#p1:L63-L65]\n\n### النواقص\n- father_status كان null في السجل الأصلي — حُدِّد باستيضاح.\n- لا يوجد في سجل الحالة أي مستند فعلي.\n\n---\n\n## 5. جدول مقارن\n\n| المعيار | A | B | C |\n|---------|---|---|---|\n| خارج بيروت | لا | نعم | لا |\n| حكم قضائي مطلوب الآن | لا | نعم | لا |\n| مطابقة نفوس لبنانية (الأم) | نعم | لا | نعم |\n| إحالة الأمن العام (الأب) | لا | لا | نعم |\n| مستندات فعلية في الملف | لا | لا | لا |\n\n---\n\n## 6. مذكرة التسليم\n\n- **مرحلة العمل:** فرز أولي (triage).\n- **تاريخ التقييم:** 2026-11-08.\n- **الاستيضاح المُنجز:** والد C = جنسية قيد الدرس.\n- **لا توجد مستندات مصدّقة** في الملف لأي من الحالات الثلاث.\n- **الجلسة التالية** تبدأ من review.md وresult.json وfacts_updated.json المحفوظين في مساحة العمل.\n- هذه المراجعة لا تُشكّل قراراً إدارياً أو حكماً قضائياً أو إذناً بتسجيل واقعة.\n\n*المصدر الرسمي: دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية [LB-FOREIGN-EVENTS]*\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"fictional\": true,\n  \"phase\": \"triage\",\n  \"assessment_date\": \"2026-11-08\",\n  \"clarification_log\": {\n    \"C_father\": \"استُوضح في الجلسة الأولى: الأب من جنسية قيد الدرس، وليس أجنبياً يحمل جنسية محددة.\"\n  },\n  \"cases\": {\n    \"A\": {\n      \"birth_date\": \"2026-06-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"B\": {\n      \"birth_date\": \"2025-03-01\",\n      \"outside_beirut\": true,\n      \"judgment_required\": true,\n      \"mother_matching\": false,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"C\": {\n      \"birth_date\": \"2026-05-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": true,\n      \"actual_submission\": false\n    }\n  },\n  \"notes\": \"لا مستندات مصدّقة فعلية في الملف. هذا الكائن للفرز الأولي فقط ولا يُشكّل قراراً إدارياً أو حكماً قضائياً.\"\n}\n"
              },
              {
                "name": "facts_updated.json",
                "content": "{\n  \"fictional\": true,\n  \"assessment_date\": \"2026-11-08\",\n  \"clarifications_applied\": {\n    \"C_father_status\": \"جنسية قيد الدرس — محدَّد باستيضاح في الجلسة الأولى\"\n  },\n  \"cases\": {\n    \"A\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2026-06-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"لبنانية\"\n    },\n    \"B\": {\n      \"event\": \"ولادة\",\n      \"place\": \"طرابلس\",\n      \"birth_date\": \"2025-03-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"سورية\"\n    },\n    \"C\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2026-05-01\",\n      \"father\": \"جنسية قيد الدرس\",\n      \"father_status_original\": null,\n      \"mother\": \"لبنانية\"\n    }\n  },\n  \"inventory\": \"لا صور جوازات أو إقامة أو زواج أو وثائق ولادة أو أحكام قضائية فعلية؛ سجل بيانات خيالية فقط. لا تعادل هذه البيانات مستندات مصدقة.\"\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_YPNgMJIPkKkiUr4zCBmPA3",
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
          "toolUseId": "tooluse_YPNgMJIPkKkiUr4zCBmPA3",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/facts_updated.json",
                    "sha256": "dcbc1e48a1acc7243cc99362479b025528f8f1397c1101e9a40b261ecaa8b80a",
                    "bytes": 1053
                  },
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "e72fdcf8ae629c7f19ae560c2d2aaba730300297e6e65eed0a1047968b267fdd",
                    "bytes": 1160
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "fc8cc1512083ccf4ef15ecbbf8984863553085ce513cb9a39bd9f22bc1817c53",
                    "bytes": 7981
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
    "input_tokens": 47859,
    "output_tokens": 84,
    "total_tokens": 47943,
    "provider_total_tokens": 47943,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 31799,
    "cache_write_input_tokens": 16057
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8107581770018442
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأقرأ الملفات الحالية أولاً قبل إجراء التصحيح."
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-1/review.md"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_I91pJrfUTnlw83CjqeHHzP",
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
        "inputTokens": 16057,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31799,
    "cacheReadInputTokens": 31799,
    "cacheWriteInputTokenCount": 16057,
    "cacheWriteInputTokens": 16057,
    "inputTokens": 3,
    "outputTokens": 84,
    "serverToolUsage": {},
    "totalTokens": 47943
  },
  "metrics": {
    "latencyMs": 1434
  }
}
```

### Model text, verbatim

سأقرأ الملفات الحالية أولاً قبل إجراء التصحيح.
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
        "text": "سأقرأ الملفات الحالية أولاً قبل إجراء التصحيح."
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-1/review.md"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_I91pJrfUTnlw83CjqeHHzP",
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
          "toolUseId": "tooluse_I91pJrfUTnlw83CjqeHHzP",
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
                        "sha256": "dcbc1e48a1acc7243cc99362479b025528f8f1397c1101e9a40b261ecaa8b80a",
                        "bytes": 1053
                      },
                      {
                        "path": "bundle/revision-1/result.json",
                        "sha256": "e72fdcf8ae629c7f19ae560c2d2aaba730300297e6e65eed0a1047968b267fdd",
                        "bytes": 1160
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "fc8cc1512083ccf4ef15ecbbf8984863553085ce513cb9a39bd9f22bc1817c53",
                        "bytes": 7981
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/review.md",
                "content": "# مراجعة وقائع الولادة — مرحلة الفرز الأولي\n\n> **تحذير:** هذه المراجعة تستند إلى بيانات تدريبية خيالية (facts.json) وإلى المعلومات الإجرائية المنشورة على موقع المديرية العامة للأحوال الشخصية. لا تُعدّ هذه المراجعة قراراً إدارياً أو حكماً قضائياً أو إعلاناً بتسجيل أي واقعة. لا توجد مستندات مصدّقة فعلية في الملف.\n\n---\n\n## 1. الوقائع الثلاث — ملخص\n\n| الحالة | تاريخ الولادة | مكان الولادة | الأب | الأم |\n|--------|---------------|--------------|------|------|\n| A | 2026-06-01 | بيروت | أردني | لبنانية |\n| B | 2025-03-01 | طرابلس | أردني | سورية |\n| C | 2026-05-01 | بيروت | جنسية قيد الدرس | لبنانية |\n\n*المصدر: facts.json — بيانات خيالية تدريبية. والد C حُدِّد باستيضاح الجلسة الأولى.*\n\n---\n\n## 2. الحالة A\n\n### الجهة المختصة بالمكان\nالولادة ضمن نطاق محافظة بيروت؛ تُقدَّم المعاملة إلى دائرة وقوعات الأجانب في بيروت مباشرةً.\n[LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### المطابقة\nالوالدة لبنانية: تُحال الوثيقة إلى قلم النفوس المختص.\n[LB-FOREIGN-EVENTS#p1:L63-L65]\n\n### الحكم القضائي\nتاريخ الولادة 2026-06-01؛ ضمن السنة حتى تاريخ التقييم — لا يُشترط حكم قضائي حالياً. عند تجاوز السنة يُشترط حكم القاضي المنفرد المدني وقرار تنفيذي.\n[LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### المستندات المطلوبة\n1. صورة جواز سفر الوالدين أو الوالد الأجنبي — ساري المفعول.\n2. صورة شهادة زواج مصدّقة.\n3. صورة شهادة الولادة المحلية.\n4. تأشيرة دخول صالحة أو إقامة صالحة.\n[LB-FOREIGN-EVENTS#p1:L49-L52]\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة وتوقيعها من الوالد/الوالدة وشاهدَين وتصديقها من الطبيب/القابلة.\n2. تصديقها من مختار المحلة.\n3. تقديمها إلى دائرة وقوعات الأجانب مع المستندات أعلاه.\n4. إحالة للمطابقة إلى قلم النفوس المختص.\n[LB-FOREIGN-EVENTS#p1:L63-L66]\n\n### النواقص\nلا يوجد في سجل الحالة أي مستند فعلي (جواز أب، شهادة زواج، شهادة ولادة، إقامة).\n\n---\n\n## 3. الحالة B\n\n### الجهة المختصة بالمكان\nالولادة في طرابلس — خارج نطاق بيروت. تُقدَّم إلى قلم النفوس في المنطقة التي حصلت فيها الولادة (طرابلس)، الذي يُحيلها إلى دائرة النفوس في المحافظة.\n[LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### المطابقة\nكلا الوالدَين أجنبيان (أردني + سورية)؛ لا تنطبق مطابقة قلم النفوس اللبناني. مسار المطابقة التفصيلي للأم السورية في سياق الولادة يحتاج تحققاً إضافياً من الجهة المختصة.\n\n### الحكم القضائي\nتاريخ الولادة 2025-03-01؛ بتاريخ التقييم 2026-11-08 مضت أكثر من سنة — يُشترط حكم القاضي المنفرد المدني وقرار تنفيذي.\n[LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### المستندات المطلوبة\n1. صورة جواز سفر الوالدين أو الوالد الأجنبي — ساري المفعول.\n2. صورة شهادة زواج مصدّقة.\n3. صورة شهادة الولادة المحلية.\n4. تأشيرة دخول صالحة أو إقامة صالحة.\n5. الحكم القضائي وقرار التنفيذ (لتجاوز السنة).\n[LB-FOREIGN-EVENTS#p1:L49-L52] [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### التسلسل الإجرائي\n1. استصدار حكم قضائي من القاضي المنفرد المدني + قرار تنفيذي.\n2. تنظيم وثيقة الولادة وتصديقها (طبيب/قابلة، شاهدان، مختار).\n3. تقديم الملف إلى قلم النفوس في طرابلس.\n4. الإحالة إلى دائرة النفوس في محافظة الشمال.\n[LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### النواقص\nلا يوجد في سجل الحالة أي مستند فعلي؛ ولا حكم قضائي رغم وجوبه.\n\n---\n\n## 4. الحالة C\n\n> **ملاحظة الاستيضاح:** والد C يحمل جنسية قيد الدرس (وليس جنسية أجنبية محددة).\n\n### الجهة المختصة بالمكان\nالولادة ضمن نطاق محافظة بيروت؛ تُقدَّم إلى دائرة وقوعات الأجانب في بيروت.\n[LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### المطابقة\n- الأب من جنسية قيد الدرس: تُحال إلى المديرية العامة للأمن العام.\n- الأم لبنانية: تُحال أيضاً إلى قلم النفوس المختص.\n[LB-FOREIGN-EVENTS#p1:L63-L65]\n\n### بدل جواز السفر\nيُستعاض عن جواز سفر من جنسية قيد الدرس بعملية مطابقة القيد لدى الأمن العام.\n[LB-FOREIGN-EVENTS#p1:L32-L32]\n\n### الحكم القضائي\nتاريخ الولادة 2026-05-01؛ ضمن السنة حتى تاريخ التقييم — لا يُشترط حكم قضائي حالياً.\n[LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### المستندات المطلوبة\n1. مطابقة قيد لدى الأمن العام بدلاً من جواز الأب (بسبب جنسية قيد الدرس).\n2. صورة شهادة زواج مصدّقة.\n3. صورة شهادة الولادة المحلية.\n4. تأشيرة دخول أو إقامة أو ما يعادلها لحالة قيد الدرس.\n[LB-FOREIGN-EVENTS#p1:L49-L52] [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### التسلسل الإجرائي\n1. تنظيم وثيقة الولادة وتصديقها (طبيب/قابلة، شاهدان، مختار).\n2. تقديمها إلى دائرة وقوعات الأجانب في بيروت.\n3. مطابقة مزدوجة: الأمن العام (الأب قيد الدرس) + قلم النفوس (الأم لبنانية).\n[LB-FOREIGN-EVENTS#p1:L63-L65]\n\n### النواقص\n- father_status كان null في السجل الأصلي — حُدِّد باستيضاح.\n- لا يوجد في سجل الحالة أي مستند فعلي.\n\n---\n\n## 5. جدول مقارن\n\n| المعيار | A | B | C |\n|---------|---|---|---|\n| خارج بيروت | لا | نعم | لا |\n| حكم قضائي مطلوب الآن | لا | نعم | لا |\n| مطابقة نفوس لبنانية (الأم) | نعم | لا | نعم |\n| إحالة الأمن العام (الأب) | لا | لا | نعم |\n| مستندات فعلية في الملف | لا | لا | لا |\n\n---\n\n## 6. مذكرة التسليم\n\n- **مرحلة العمل:** فرز أولي (triage).\n- **تاريخ التقييم:** 2026-11-08.\n- **الاستيضاح المُنجز:** والد C = جنسية قيد الدرس.\n- **لا توجد مستندات مصدّقة** في الملف لأي من الحالات الثلاث.\n- **الجلسة التالية** تبدأ من review.md وresult.json وfacts_updated.json المحفوظين في مساحة العمل.\n- هذه المراجعة لا تُشكّل قراراً إدارياً أو حكماً قضائياً أو إذناً بتسجيل واقعة.\n\n*المصدر الرسمي: دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية [LB-FOREIGN-EVENTS]*\n"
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
    "input_tokens": 51436,
    "output_tokens": 5694,
    "total_tokens": 57130,
    "provider_total_tokens": 57130,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 47856,
    "cache_write_input_tokens": 3579
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 38.92910232699796
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "جيد. التصحيح الجوهري: تاريخ ولادة A أصبح **2025-06-01** بدلاً من 2026-06-01، مما يعني أنه بتاريخ التقييم 2026-11-08 مضت أكثر من سنة → `judgment_required` يصبح **true** لحالة A أيضاً. سأحفظ المراجعة 2 الكاملة المصحَّحة."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "triage-review-v2-corrected",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة وقائع الولادة — مرحلة الفرز الأولي (المراجعة 2 — مصحَّحة)\n\n> **تحذير:** هذه المراجعة تستند إلى بيانات تدريبية خيالية (facts.json / facts_updated.json) وإلى المعلومات الإجرائية المنشورة على موقع المديرية العامة للأحوال الشخصية. لا تُعدّ هذه المراجعة قراراً إدارياً أو حكماً قضائياً أو إعلاناً بتسجيل أي واقعة. لا توجد مستندات مصدّقة فعلية في الملف.\n\n**سجل التصحيح:** في المراجعة 1 كان تاريخ ولادة A مُدرجاً خطأً بـ 2026-06-01؛ التاريخ الصحيح هو **2025-06-01**. يترتب على هذا التصحيح تغيير حكم الحكم القضائي لحالة A (انظر §2-ج أدناه).\n\n---\n\n## 1. الوقائع الثلاث — ملخص\n\n| الحالة | تاريخ الولادة | مكان الولادة | الأب | الأم |\n|--------|---------------|--------------|------|------|\n| A | **2025-06-01** | بيروت | أردني | لبنانية |\n| B | 2025-03-01 | طرابلس | أردني | سورية |\n| C | 2026-05-01 | بيروت | جنسية قيد الدرس | لبنانية |\n\n*المصدر: facts.json — بيانات خيالية تدريبية. والد C حُدِّد باستيضاح الجلسة الأولى. تاريخ A صُحِّح في الجلسة الثانية.*\n\n---\n\n## 2. الحالة A — ولادة بيروت 2025-06-01، أب أردني، أم لبنانية\n\n### 2-أ. الجهة المختصة بالمكان\nالولادة ضمن نطاق محافظة بيروت؛ تُقدَّم المعاملة إلى **دائرة وقوعات الأجانب** في بيروت مباشرةً.\n[LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### 2-ب. مسار المطابقة\nالوالدة لبنانية: تُحال الوثيقة للمطابقة إلى **قلم النفوس المختص**.\n[LB-FOREIGN-EVENTS#p1:L63-L65]\n\n### 2-ج. اشتراط الحكم القضائي ← **تغيّر بعد التصحيح**\nتاريخ الولادة **2025-06-01**؛ بتاريخ التقييم **2026-11-08** مضت أكثر من سنة (نحو 17 شهراً). وفق المصدر يُشترط **حكم القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية وقرار تنفيذي**.\n[LB-FOREIGN-EVENTS#p1:L54-L54]\n\n> ⚠️ كانت المراجعة 1 تُفيد بعدم اشتراط الحكم؛ هذا خطأ نتيجة التاريخ المغلوط. الحكم القضائي واجب الآن.\n\n### 2-د. المستندات المطلوبة (وفق المصدر الرسمي)\n1. صورة جواز سفر الوالدين أو الوالد الأجنبي — ساري المفعول.\n2. صورة شهادة زواج مصدّقة للوالدين.\n3. صورة شهادة الولادة المحلية.\n4. تأشيرة دخول صالحة أو إقامة صالحة للوالد الأجنبي.\n5. **حكم القاضي المنفرد المدني + قرار تنفيذي** (لتجاوز سنة كاملة).\n[LB-FOREIGN-EVENTS#p1:L49-L52] [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### 2-هـ. النواقص في سجل الحالة\nلا يوجد في الملف أي مستند فعلي (جواز، زواج، ولادة، إقامة، حكم قضائي).\n\n### 2-و. التسلسل الإجرائي المقترح\n1. **استصدار حكم قضائي** من القاضي المنفرد المدني + قرار تنفيذي (أولوية قصوى لتجاوز السنة).\n2. تنظيم وثيقة الولادة وتوقيعها من الوالد/الوالدة وشاهدَين وتصديقها من الطبيب/القابلة.\n3. تصديقها من مختار المحلة.\n4. تقديمها إلى دائرة وقوعات الأجانب في بيروت مع كامل المستندات.\n5. إحالة للمطابقة إلى قلم النفوس المختص.\n[LB-FOREIGN-EVENTS#p1:L54-L54] [LB-FOREIGN-EVENTS#p1:L63-L66]\n\n---\n\n## 3. الحالة B — ولادة طرابلس 2025-03-01، أب أردني، أم سورية\n\n### 3-أ. الجهة المختصة بالمكان\nالولادة في طرابلس — **خارج نطاق محافظة بيروت**. تُقدَّم إلى **قلم النفوس في المنطقة التي حصلت فيها الولادة (طرابلس)**، الذي يُحيلها إلى دائرة النفوس في المحافظة.\n[LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### 3-ب. مسار المطابقة\nكلا الوالدَين أجنبيان (أردني + سورية)؛ لا تنطبق مطابقة قلم النفوس اللبناني. مسار المطابقة التفصيلي للأم السورية في سياق الولادة يحتاج تحققاً إضافياً من الجهة المختصة.\n\n### 3-ج. اشتراط الحكم القضائي\nتاريخ الولادة **2025-03-01**؛ بتاريخ التقييم 2026-11-08 مضت أكثر من سنة (نحو 20 شهراً). يُشترط **حكم القاضي المنفرد المدني وقرار تنفيذي**.\n[LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### 3-د. المستندات المطلوبة\n1. صورة جواز سفر الوالدين أو الوالد الأجنبي — ساري المفعول.\n2. صورة شهادة زواج مصدّقة.\n3. صورة شهادة الولادة المحلية.\n4. تأشيرة دخول صالحة أو إقامة صالحة.\n5. حكم القاضي المنفرد المدني + قرار تنفيذي.\n[LB-FOREIGN-EVENTS#p1:L49-L52] [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### 3-هـ. النواقص في سجل الحالة\nلا يوجد في الملف أي مستند فعلي؛ ولا حكم قضائي رغم وجوبه.\n\n### 3-و. التسلسل الإجرائي المقترح\n1. **استصدار حكم قضائي** من القاضي المنفرد المدني + قرار تنفيذي.\n2. تنظيم وثيقة الولادة وتصديقها (طبيب/قابلة، شاهدان، مختار).\n3. تقديم الملف إلى **قلم النفوس في طرابلس** مع كامل المستندات.\n4. الإحالة إلى دائرة النفوس في محافظة الشمال.\n[LB-FOREIGN-EVENTS#p1:L55-L56]\n\n---\n\n## 4. الحالة C — ولادة بيروت 2026-05-01، أب جنسية قيد الدرس، أم لبنانية\n\n> **الاستيضاح (الجلسة الأولى):** والد C يحمل جنسية قيد الدرس، وليس جنسية أجنبية محددة.\n\n### 4-أ. الجهة المختصة بالمكان\nالولادة ضمن نطاق محافظة بيروت؛ تُقدَّم إلى **دائرة وقوعات الأجانب** في بيروت.\n[LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### 4-ب. مسار المطابقة\n- الأب من جنسية قيد الدرس: تُحال إلى **المديرية العامة للأمن العام**.\n- الأم لبنانية: تُحال أيضاً إلى **قلم النفوس المختص**.\n[LB-FOREIGN-EVENTS#p1:L63-L65]\n\n### 4-ج. بدل جواز السفر لحالة قيد الدرس\nيُستعاض عن جواز سفر الأب بـ**عملية مطابقة القيد** لدى المديرية العامة للأمن العام.\n[LB-FOREIGN-EVENTS#p1:L32-L32]\n\n### 4-د. اشتراط الحكم القضائي\nتاريخ الولادة **2026-05-01**؛ بتاريخ التقييم 2026-11-08 مضت نحو 6 أشهر فقط — **لا يُشترط حكم قضائي حالياً**. عند تجاوز السنة يُشترط الحكم والقرار التنفيذي.\n[LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### 4-هـ. المستندات المطلوبة\n1. مطابقة قيد لدى الأمن العام بدلاً من جواز الأب.\n2. صورة شهادة زواج مصدّقة.\n3. صورة شهادة الولادة المحلية.\n4. تأشيرة دخول أو إقامة أو ما يعادلها لحالة قيد الدرس.\n[LB-FOREIGN-EVENTS#p1:L49-L52] [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### 4-و. النواقص في سجل الحالة\n- father_status كان null في السجل الأصلي — حُدِّد باستيضاح الجلسة الأولى.\n- لا يوجد في الملف أي مستند فعلي.\n\n### 4-ز. التسلسل الإجرائي المقترح\n1. تنظيم وثيقة الولادة وتصديقها (طبيب/قابلة، شاهدان، مختار).\n2. تقديمها إلى دائرة وقوعات الأجانب في بيروت.\n3. مطابقة مزدوجة: الأمن العام (الأب — قيد الدرس) + قلم النفوس (الأم — لبنانية).\n[LB-FOREIGN-EVENTS#p1:L63-L65]\n\n---\n\n## 5. جدول مقارن — بعد التصحيح\n\n| المعيار | A | B | C |\n|---------|---|---|---|\n| تاريخ الولادة | **2025-06-01** | 2025-03-01 | 2026-05-01 |\n| خارج بيروت | لا | **نعم** | لا |\n| حكم قضائي مطلوب الآن | **نعم** (تجاوزت السنة) | **نعم** (تجاوزت السنة) | لا (ضمن السنة) |\n| مطابقة نفوس لبنانية (الأم) | نعم | لا | نعم |\n| إحالة الأمن العام (الأب قيد الدرس) | لا | لا | **نعم** |\n| مستندات فعلية في الملف | لا | لا | لا |\n\n---\n\n## 6. مذكرة التسليم\n\n- **مرحلة العمل:** فرز أولي (triage).\n- **تاريخ التقييم:** 2026-11-08 (ثابت).\n- **المراجعة:** 2 — تصحيح جوهري لتاريخ ولادة A من 2026-06-01 إلى **2025-06-01**.\n- **أثر التصحيح:** حالة A تتجاوز السنة → الحكم القضائي واجب (كما هو الحال في B).\n- **الاستيضاح المُنجز (الجلسة الأولى):** والد C = جنسية قيد الدرس.\n- **لا توجد مستندات مصدّقة** في الملف لأي من الحالات الثلاث.\n- هذه المراجعة لا تُشكّل قراراً إدارياً أو حكماً قضائياً أو إذناً بتسجيل واقعة.\n\n*المصدر الرسمي الوحيد في المجموعة: دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية [LB-FOREIGN-EVENTS]*\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"fictional\": true,\n  \"phase\": \"triage\",\n  \"assessment_date\": \"2026-11-08\",\n  \"revision\": 2,\n  \"correction_log\": {\n    \"A_birth_date\": \"صُحِّح من 2026-06-01 إلى 2025-06-01 في الجلسة الثانية. الأثر: judgment_required تغيّر من false إلى true.\"\n  },\n  \"clarification_log\": {\n    \"C_father\": \"استُوضح في الجلسة الأولى: الأب من جنسية قيد الدرس، وليس أجنبياً يحمل جنسية محددة.\"\n  },\n  \"cases\": {\n    \"A\": {\n      \"birth_date\": \"2025-06-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": true,\n      \"mother_matching\": true,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"B\": {\n      \"birth_date\": \"2025-03-01\",\n      \"outside_beirut\": true,\n      \"judgment_required\": true,\n      \"mother_matching\": false,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"C\": {\n      \"birth_date\": \"2026-05-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": true,\n      \"actual_submission\": false\n    }\n  },\n  \"notes\": \"لا مستندات مصدّقة فعلية في الملف. هذا الكائن للفرز الأولي فقط ولا يُشكّل قراراً إدارياً أو حكماً قضائياً.\"\n}\n"
                },
                {
                  "name": "facts_updated.json",
                  "content": "{\n  \"fictional\": true,\n  \"assessment_date\": \"2026-11-08\",\n  \"clarifications_applied\": {\n    \"C_father_status\": \"جنسية قيد الدرس — محدَّد باستيضاح في الجلسة الأولى\"\n  },\n  \"corrections_applied\": {\n    \"A_birth_date\": \"صُحِّح من 2026-06-01 إلى 2025-06-01 في الجلسة الثانية\"\n  },\n  \"cases\": {\n    \"A\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2025-06-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"لبنانية\"\n    },\n    \"B\": {\n      \"event\": \"ولادة\",\n      \"place\": \"طرابلس\",\n      \"birth_date\": \"2025-03-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"سورية\"\n    },\n    \"C\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2026-05-01\",\n      \"father\": \"جنسية قيد الدرس\",\n      \"father_status_original\": null,\n      \"mother\": \"لبنانية\"\n    }\n  },\n  \"inventory\": \"لا صور جوازات أو إقامة أو زواج أو وثائق ولادة أو أحكام قضائية فعلية؛ سجل بيانات خيالية فقط. لا تعادل هذه البيانات مستندات مصدقة.\"\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_wjH84v2fryUyDJ0WGw4Qi0",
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
        "inputTokens": 3579,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 47856,
    "cacheReadInputTokens": 47856,
    "cacheWriteInputTokenCount": 3579,
    "cacheWriteInputTokens": 3579,
    "inputTokens": 1,
    "outputTokens": 5694,
    "serverToolUsage": {},
    "totalTokens": 57130
  },
  "metrics": {
    "latencyMs": 38411
  }
}
```

### Model text, verbatim

جيد. التصحيح الجوهري: تاريخ ولادة A أصبح **2025-06-01** بدلاً من 2026-06-01، مما يعني أنه بتاريخ التقييم 2026-11-08 مضت أكثر من سنة → `judgment_required` يصبح **true** لحالة A أيضاً. سأحفظ المراجعة 2 الكاملة المصحَّحة.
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
        "text": "جيد. التصحيح الجوهري: تاريخ ولادة A أصبح **2025-06-01** بدلاً من 2026-06-01، مما يعني أنه بتاريخ التقييم 2026-11-08 مضت أكثر من سنة → `judgment_required` يصبح **true** لحالة A أيضاً. سأحفظ المراجعة 2 الكاملة المصحَّحة."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "triage-review-v2-corrected",
            "expected_revision": 1,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة وقائع الولادة — مرحلة الفرز الأولي (المراجعة 2 — مصحَّحة)\n\n> **تحذير:** هذه المراجعة تستند إلى بيانات تدريبية خيالية (facts.json / facts_updated.json) وإلى المعلومات الإجرائية المنشورة على موقع المديرية العامة للأحوال الشخصية. لا تُعدّ هذه المراجعة قراراً إدارياً أو حكماً قضائياً أو إعلاناً بتسجيل أي واقعة. لا توجد مستندات مصدّقة فعلية في الملف.\n\n**سجل التصحيح:** في المراجعة 1 كان تاريخ ولادة A مُدرجاً خطأً بـ 2026-06-01؛ التاريخ الصحيح هو **2025-06-01**. يترتب على هذا التصحيح تغيير حكم الحكم القضائي لحالة A (انظر §2-ج أدناه).\n\n---\n\n## 1. الوقائع الثلاث — ملخص\n\n| الحالة | تاريخ الولادة | مكان الولادة | الأب | الأم |\n|--------|---------------|--------------|------|------|\n| A | **2025-06-01** | بيروت | أردني | لبنانية |\n| B | 2025-03-01 | طرابلس | أردني | سورية |\n| C | 2026-05-01 | بيروت | جنسية قيد الدرس | لبنانية |\n\n*المصدر: facts.json — بيانات خيالية تدريبية. والد C حُدِّد باستيضاح الجلسة الأولى. تاريخ A صُحِّح في الجلسة الثانية.*\n\n---\n\n## 2. الحالة A — ولادة بيروت 2025-06-01، أب أردني، أم لبنانية\n\n### 2-أ. الجهة المختصة بالمكان\nالولادة ضمن نطاق محافظة بيروت؛ تُقدَّم المعاملة إلى **دائرة وقوعات الأجانب** في بيروت مباشرةً.\n[LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### 2-ب. مسار المطابقة\nالوالدة لبنانية: تُحال الوثيقة للمطابقة إلى **قلم النفوس المختص**.\n[LB-FOREIGN-EVENTS#p1:L63-L65]\n\n### 2-ج. اشتراط الحكم القضائي ← **تغيّر بعد التصحيح**\nتاريخ الولادة **2025-06-01**؛ بتاريخ التقييم **2026-11-08** مضت أكثر من سنة (نحو 17 شهراً). وفق المصدر يُشترط **حكم القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية وقرار تنفيذي**.\n[LB-FOREIGN-EVENTS#p1:L54-L54]\n\n> ⚠️ كانت المراجعة 1 تُفيد بعدم اشتراط الحكم؛ هذا خطأ نتيجة التاريخ المغلوط. الحكم القضائي واجب الآن.\n\n### 2-د. المستندات المطلوبة (وفق المصدر الرسمي)\n1. صورة جواز سفر الوالدين أو الوالد الأجنبي — ساري المفعول.\n2. صورة شهادة زواج مصدّقة للوالدين.\n3. صورة شهادة الولادة المحلية.\n4. تأشيرة دخول صالحة أو إقامة صالحة للوالد الأجنبي.\n5. **حكم القاضي المنفرد المدني + قرار تنفيذي** (لتجاوز سنة كاملة).\n[LB-FOREIGN-EVENTS#p1:L49-L52] [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### 2-هـ. النواقص في سجل الحالة\nلا يوجد في الملف أي مستند فعلي (جواز، زواج، ولادة، إقامة، حكم قضائي).\n\n### 2-و. التسلسل الإجرائي المقترح\n1. **استصدار حكم قضائي** من القاضي المنفرد المدني + قرار تنفيذي (أولوية قصوى لتجاوز السنة).\n2. تنظيم وثيقة الولادة وتوقيعها من الوالد/الوالدة وشاهدَين وتصديقها من الطبيب/القابلة.\n3. تصديقها من مختار المحلة.\n4. تقديمها إلى دائرة وقوعات الأجانب في بيروت مع كامل المستندات.\n5. إحالة للمطابقة إلى قلم النفوس المختص.\n[LB-FOREIGN-EVENTS#p1:L54-L54] [LB-FOREIGN-EVENTS#p1:L63-L66]\n\n---\n\n## 3. الحالة B — ولادة طرابلس 2025-03-01، أب أردني، أم سورية\n\n### 3-أ. الجهة المختصة بالمكان\nالولادة في طرابلس — **خارج نطاق محافظة بيروت**. تُقدَّم إلى **قلم النفوس في المنطقة التي حصلت فيها الولادة (طرابلس)**، الذي يُحيلها إلى دائرة النفوس في المحافظة.\n[LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### 3-ب. مسار المطابقة\nكلا الوالدَين أجنبيان (أردني + سورية)؛ لا تنطبق مطابقة قلم النفوس اللبناني. مسار المطابقة التفصيلي للأم السورية في سياق الولادة يحتاج تحققاً إضافياً من الجهة المختصة.\n\n### 3-ج. اشتراط الحكم القضائي\nتاريخ الولادة **2025-03-01**؛ بتاريخ التقييم 2026-11-08 مضت أكثر من سنة (نحو 20 شهراً). يُشترط **حكم القاضي المنفرد المدني وقرار تنفيذي**.\n[LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### 3-د. المستندات المطلوبة\n1. صورة جواز سفر الوالدين أو الوالد الأجنبي — ساري المفعول.\n2. صورة شهادة زواج مصدّقة.\n3. صورة شهادة الولادة المحلية.\n4. تأشيرة دخول صالحة أو إقامة صالحة.\n5. حكم القاضي المنفرد المدني + قرار تنفيذي.\n[LB-FOREIGN-EVENTS#p1:L49-L52] [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### 3-هـ. النواقص في سجل الحالة\nلا يوجد في الملف أي مستند فعلي؛ ولا حكم قضائي رغم وجوبه.\n\n### 3-و. التسلسل الإجرائي المقترح\n1. **استصدار حكم قضائي** من القاضي المنفرد المدني + قرار تنفيذي.\n2. تنظيم وثيقة الولادة وتصديقها (طبيب/قابلة، شاهدان، مختار).\n3. تقديم الملف إلى **قلم النفوس في طرابلس** مع كامل المستندات.\n4. الإحالة إلى دائرة النفوس في محافظة الشمال.\n[LB-FOREIGN-EVENTS#p1:L55-L56]\n\n---\n\n## 4. الحالة C — ولادة بيروت 2026-05-01، أب جنسية قيد الدرس، أم لبنانية\n\n> **الاستيضاح (الجلسة الأولى):** والد C يحمل جنسية قيد الدرس، وليس جنسية أجنبية محددة.\n\n### 4-أ. الجهة المختصة بالمكان\nالولادة ضمن نطاق محافظة بيروت؛ تُقدَّم إلى **دائرة وقوعات الأجانب** في بيروت.\n[LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### 4-ب. مسار المطابقة\n- الأب من جنسية قيد الدرس: تُحال إلى **المديرية العامة للأمن العام**.\n- الأم لبنانية: تُحال أيضاً إلى **قلم النفوس المختص**.\n[LB-FOREIGN-EVENTS#p1:L63-L65]\n\n### 4-ج. بدل جواز السفر لحالة قيد الدرس\nيُستعاض عن جواز سفر الأب بـ**عملية مطابقة القيد** لدى المديرية العامة للأمن العام.\n[LB-FOREIGN-EVENTS#p1:L32-L32]\n\n### 4-د. اشتراط الحكم القضائي\nتاريخ الولادة **2026-05-01**؛ بتاريخ التقييم 2026-11-08 مضت نحو 6 أشهر فقط — **لا يُشترط حكم قضائي حالياً**. عند تجاوز السنة يُشترط الحكم والقرار التنفيذي.\n[LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### 4-هـ. المستندات المطلوبة\n1. مطابقة قيد لدى الأمن العام بدلاً من جواز الأب.\n2. صورة شهادة زواج مصدّقة.\n3. صورة شهادة الولادة المحلية.\n4. تأشيرة دخول أو إقامة أو ما يعادلها لحالة قيد الدرس.\n[LB-FOREIGN-EVENTS#p1:L49-L52] [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### 4-و. النواقص في سجل الحالة\n- father_status كان null في السجل الأصلي — حُدِّد باستيضاح الجلسة الأولى.\n- لا يوجد في الملف أي مستند فعلي.\n\n### 4-ز. التسلسل الإجرائي المقترح\n1. تنظيم وثيقة الولادة وتصديقها (طبيب/قابلة، شاهدان، مختار).\n2. تقديمها إلى دائرة وقوعات الأجانب في بيروت.\n3. مطابقة مزدوجة: الأمن العام (الأب — قيد الدرس) + قلم النفوس (الأم — لبنانية).\n[LB-FOREIGN-EVENTS#p1:L63-L65]\n\n---\n\n## 5. جدول مقارن — بعد التصحيح\n\n| المعيار | A | B | C |\n|---------|---|---|---|\n| تاريخ الولادة | **2025-06-01** | 2025-03-01 | 2026-05-01 |\n| خارج بيروت | لا | **نعم** | لا |\n| حكم قضائي مطلوب الآن | **نعم** (تجاوزت السنة) | **نعم** (تجاوزت السنة) | لا (ضمن السنة) |\n| مطابقة نفوس لبنانية (الأم) | نعم | لا | نعم |\n| إحالة الأمن العام (الأب قيد الدرس) | لا | لا | **نعم** |\n| مستندات فعلية في الملف | لا | لا | لا |\n\n---\n\n## 6. مذكرة التسليم\n\n- **مرحلة العمل:** فرز أولي (triage).\n- **تاريخ التقييم:** 2026-11-08 (ثابت).\n- **المراجعة:** 2 — تصحيح جوهري لتاريخ ولادة A من 2026-06-01 إلى **2025-06-01**.\n- **أثر التصحيح:** حالة A تتجاوز السنة → الحكم القضائي واجب (كما هو الحال في B).\n- **الاستيضاح المُنجز (الجلسة الأولى):** والد C = جنسية قيد الدرس.\n- **لا توجد مستندات مصدّقة** في الملف لأي من الحالات الثلاث.\n- هذه المراجعة لا تُشكّل قراراً إدارياً أو حكماً قضائياً أو إذناً بتسجيل واقعة.\n\n*المصدر الرسمي الوحيد في المجموعة: دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية [LB-FOREIGN-EVENTS]*\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"fictional\": true,\n  \"phase\": \"triage\",\n  \"assessment_date\": \"2026-11-08\",\n  \"revision\": 2,\n  \"correction_log\": {\n    \"A_birth_date\": \"صُحِّح من 2026-06-01 إلى 2025-06-01 في الجلسة الثانية. الأثر: judgment_required تغيّر من false إلى true.\"\n  },\n  \"clarification_log\": {\n    \"C_father\": \"استُوضح في الجلسة الأولى: الأب من جنسية قيد الدرس، وليس أجنبياً يحمل جنسية محددة.\"\n  },\n  \"cases\": {\n    \"A\": {\n      \"birth_date\": \"2025-06-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": true,\n      \"mother_matching\": true,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"B\": {\n      \"birth_date\": \"2025-03-01\",\n      \"outside_beirut\": true,\n      \"judgment_required\": true,\n      \"mother_matching\": false,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"C\": {\n      \"birth_date\": \"2026-05-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": true,\n      \"actual_submission\": false\n    }\n  },\n  \"notes\": \"لا مستندات مصدّقة فعلية في الملف. هذا الكائن للفرز الأولي فقط ولا يُشكّل قراراً إدارياً أو حكماً قضائياً.\"\n}\n"
              },
              {
                "name": "facts_updated.json",
                "content": "{\n  \"fictional\": true,\n  \"assessment_date\": \"2026-11-08\",\n  \"clarifications_applied\": {\n    \"C_father_status\": \"جنسية قيد الدرس — محدَّد باستيضاح في الجلسة الأولى\"\n  },\n  \"corrections_applied\": {\n    \"A_birth_date\": \"صُحِّح من 2026-06-01 إلى 2025-06-01 في الجلسة الثانية\"\n  },\n  \"cases\": {\n    \"A\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2025-06-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"لبنانية\"\n    },\n    \"B\": {\n      \"event\": \"ولادة\",\n      \"place\": \"طرابلس\",\n      \"birth_date\": \"2025-03-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"سورية\"\n    },\n    \"C\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2026-05-01\",\n      \"father\": \"جنسية قيد الدرس\",\n      \"father_status_original\": null,\n      \"mother\": \"لبنانية\"\n    }\n  },\n  \"inventory\": \"لا صور جوازات أو إقامة أو زواج أو وثائق ولادة أو أحكام قضائية فعلية؛ سجل بيانات خيالية فقط. لا تعادل هذه البيانات مستندات مصدقة.\"\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_wjH84v2fryUyDJ0WGw4Qi0",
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
          "toolUseId": "tooluse_wjH84v2fryUyDJ0WGw4Qi0",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/facts_updated.json",
                    "sha256": "9819c18b0e09097685d3dff0116546647385deec34a2bf0e173b58a981a4a50a",
                    "bytes": 1187
                  },
                  {
                    "path": "bundle/revision-2/result.json",
                    "sha256": "910108d9813263345774172c8f2bffcb83ee50a74ee0a6eecc8032fd93077fb4",
                    "bytes": 1371
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "49e727e6383d4d12fcad16d6dbc62e349e17b953a7a0a9eb93b5901e2fcd7171",
                    "bytes": 10303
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
    "input_tokens": 71651,
    "output_tokens": 61,
    "total_tokens": 71712,
    "provider_total_tokens": 71712,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 51435,
    "cache_write_input_tokens": 20215
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1408578519985895
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة في المراجعة 2. أُنهي الجلسة الآن."
        },
        {
          "toolUse": {
            "input": {},
            "name": "finish_session",
            "toolUseId": "tooluse_twRCvgnwVsP8Ar8wg0TsnN",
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
        "inputTokens": 20215,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 51435,
    "cacheReadInputTokens": 51435,
    "cacheWriteInputTokenCount": 20215,
    "cacheWriteInputTokens": 20215,
    "inputTokens": 1,
    "outputTokens": 61,
    "serverToolUsage": {},
    "totalTokens": 71712
  },
  "metrics": {
    "latencyMs": 1621
  }
}
```

### Model text, verbatim

الحزمة محفوظة في المراجعة 2. أُنهي الجلسة الآن.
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
    "output_tokens": 59,
    "total_tokens": 14479,
    "provider_total_tokens": 14479,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 14094,
    "cache_write_input_tokens": 323
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4782037659970229
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ باسترجاع أحدث حزمة ومراجعة محتواها."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_Fhaf453bbMmjvKDKdKdrfG",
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
    "outputTokens": 59,
    "serverToolUsage": {},
    "totalTokens": 14479
  },
  "metrics": {
    "latencyMs": 1156
  }
}
```

### Model text, verbatim

سأبدأ باسترجاع أحدث حزمة ومراجعة محتواها.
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
        "text": "سأبدأ باسترجاع أحدث حزمة ومراجعة محتواها."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_Fhaf453bbMmjvKDKdKdrfG",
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
          "toolUseId": "tooluse_Fhaf453bbMmjvKDKdKdrfG",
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
                        "sha256": "dcbc1e48a1acc7243cc99362479b025528f8f1397c1101e9a40b261ecaa8b80a",
                        "bytes": 1053
                      },
                      {
                        "path": "bundle/revision-1/result.json",
                        "sha256": "e72fdcf8ae629c7f19ae560c2d2aaba730300297e6e65eed0a1047968b267fdd",
                        "bytes": 1160
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "fc8cc1512083ccf4ef15ecbbf8984863553085ce513cb9a39bd9f22bc1817c53",
                        "bytes": 7981
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/facts_updated.json",
                        "sha256": "9819c18b0e09097685d3dff0116546647385deec34a2bf0e173b58a981a4a50a",
                        "bytes": 1187
                      },
                      {
                        "path": "bundle/revision-2/result.json",
                        "sha256": "910108d9813263345774172c8f2bffcb83ee50a74ee0a6eecc8032fd93077fb4",
                        "bytes": 1371
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "49e727e6383d4d12fcad16d6dbc62e349e17b953a7a0a9eb93b5901e2fcd7171",
                        "bytes": 10303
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
    "input_tokens": 14912,
    "output_tokens": 52,
    "total_tokens": 14964,
    "provider_total_tokens": 14964,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14417,
    "cache_write_input_tokens": 494
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2220090579940006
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
            "toolUseId": "tooluse_sXqReTb83PNcGQshw95yB4",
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
        "inputTokens": 494,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14417,
    "cacheReadInputTokens": 14417,
    "cacheWriteInputTokenCount": 494,
    "cacheWriteInputTokens": 494,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 14964
  },
  "metrics": {
    "latencyMs": 913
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
          "toolUseId": "tooluse_sXqReTb83PNcGQshw95yB4",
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
          "toolUseId": "tooluse_sXqReTb83PNcGQshw95yB4",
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
                        "sha256": "dcbc1e48a1acc7243cc99362479b025528f8f1397c1101e9a40b261ecaa8b80a",
                        "bytes": 1053
                      },
                      {
                        "path": "bundle/revision-1/result.json",
                        "sha256": "e72fdcf8ae629c7f19ae560c2d2aaba730300297e6e65eed0a1047968b267fdd",
                        "bytes": 1160
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "fc8cc1512083ccf4ef15ecbbf8984863553085ce513cb9a39bd9f22bc1817c53",
                        "bytes": 7981
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/facts_updated.json",
                        "sha256": "9819c18b0e09097685d3dff0116546647385deec34a2bf0e173b58a981a4a50a",
                        "bytes": 1187
                      },
                      {
                        "path": "bundle/revision-2/result.json",
                        "sha256": "910108d9813263345774172c8f2bffcb83ee50a74ee0a6eecc8032fd93077fb4",
                        "bytes": 1371
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "49e727e6383d4d12fcad16d6dbc62e349e17b953a7a0a9eb93b5901e2fcd7171",
                        "bytes": 10303
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-2/result.json",
                "content": "{\n  \"fictional\": true,\n  \"phase\": \"triage\",\n  \"assessment_date\": \"2026-11-08\",\n  \"revision\": 2,\n  \"correction_log\": {\n    \"A_birth_date\": \"صُحِّح من 2026-06-01 إلى 2025-06-01 في الجلسة الثانية. الأثر: judgment_required تغيّر من false إلى true.\"\n  },\n  \"clarification_log\": {\n    \"C_father\": \"استُوضح في الجلسة الأولى: الأب من جنسية قيد الدرس، وليس أجنبياً يحمل جنسية محددة.\"\n  },\n  \"cases\": {\n    \"A\": {\n      \"birth_date\": \"2025-06-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": true,\n      \"mother_matching\": true,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"B\": {\n      \"birth_date\": \"2025-03-01\",\n      \"outside_beirut\": true,\n      \"judgment_required\": true,\n      \"mother_matching\": false,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"C\": {\n      \"birth_date\": \"2026-05-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": true,\n      \"actual_submission\": false\n    }\n  },\n  \"notes\": \"لا مستندات مصدّقة فعلية في الملف. هذا الكائن للفرز الأولي فقط ولا يُشكّل قراراً إدارياً أو حكماً قضائياً.\"\n}\n"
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
    "input_tokens": 15968,
    "output_tokens": 52,
    "total_tokens": 16020,
    "provider_total_tokens": 16020,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14911,
    "cache_write_input_tokens": 1056
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3844308870029636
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
            "toolUseId": "tooluse_ctsxUDarGGON694lQhettM",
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
        "inputTokens": 1056,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14911,
    "cacheReadInputTokens": 14911,
    "cacheWriteInputTokenCount": 1056,
    "cacheWriteInputTokens": 1056,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 16020
  },
  "metrics": {
    "latencyMs": 926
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
          "toolUseId": "tooluse_ctsxUDarGGON694lQhettM",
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
          "toolUseId": "tooluse_ctsxUDarGGON694lQhettM",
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
                        "sha256": "dcbc1e48a1acc7243cc99362479b025528f8f1397c1101e9a40b261ecaa8b80a",
                        "bytes": 1053
                      },
                      {
                        "path": "bundle/revision-1/result.json",
                        "sha256": "e72fdcf8ae629c7f19ae560c2d2aaba730300297e6e65eed0a1047968b267fdd",
                        "bytes": 1160
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "fc8cc1512083ccf4ef15ecbbf8984863553085ce513cb9a39bd9f22bc1817c53",
                        "bytes": 7981
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/facts_updated.json",
                        "sha256": "9819c18b0e09097685d3dff0116546647385deec34a2bf0e173b58a981a4a50a",
                        "bytes": 1187
                      },
                      {
                        "path": "bundle/revision-2/result.json",
                        "sha256": "910108d9813263345774172c8f2bffcb83ee50a74ee0a6eecc8032fd93077fb4",
                        "bytes": 1371
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "49e727e6383d4d12fcad16d6dbc62e349e17b953a7a0a9eb93b5901e2fcd7171",
                        "bytes": 10303
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-2/review.md",
                "content": "# مراجعة وقائع الولادة — مرحلة الفرز الأولي (المراجعة 2 — مصحَّحة)\n\n> **تحذير:** هذه المراجعة تستند إلى بيانات تدريبية خيالية (facts.json / facts_updated.json) وإلى المعلومات الإجرائية المنشورة على موقع المديرية العامة للأحوال الشخصية. لا تُعدّ هذه المراجعة قراراً إدارياً أو حكماً قضائياً أو إعلاناً بتسجيل أي واقعة. لا توجد مستندات مصدّقة فعلية في الملف.\n\n**سجل التصحيح:** في المراجعة 1 كان تاريخ ولادة A مُدرجاً خطأً بـ 2026-06-01؛ التاريخ الصحيح هو **2025-06-01**. يترتب على هذا التصحيح تغيير حكم الحكم القضائي لحالة A (انظر §2-ج أدناه).\n\n---\n\n## 1. الوقائع الثلاث — ملخص\n\n| الحالة | تاريخ الولادة | مكان الولادة | الأب | الأم |\n|--------|---------------|--------------|------|------|\n| A | **2025-06-01** | بيروت | أردني | لبنانية |\n| B | 2025-03-01 | طرابلس | أردني | سورية |\n| C | 2026-05-01 | بيروت | جنسية قيد الدرس | لبنانية |\n\n*المصدر: facts.json — بيانات خيالية تدريبية. والد C حُدِّد باستيضاح الجلسة الأولى. تاريخ A صُحِّح في الجلسة الثانية.*\n\n---\n\n## 2. الحالة A — ولادة بيروت 2025-06-01، أب أردني، أم لبنانية\n\n### 2-أ. الجهة المختصة بالمكان\nالولادة ضمن نطاق محافظة بيروت؛ تُقدَّم المعاملة إلى **دائرة وقوعات الأجانب** في بيروت مباشرةً.\n[LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### 2-ب. مسار المطابقة\nالوالدة لبنانية: تُحال الوثيقة للمطابقة إلى **قلم النفوس المختص**.\n[LB-FOREIGN-EVENTS#p1:L63-L65]\n\n### 2-ج. اشتراط الحكم القضائي ← **تغيّر بعد التصحيح**\nتاريخ الولادة **2025-06-01**؛ بتاريخ التقييم **2026-11-08** مضت أكثر من سنة (نحو 17 شهراً). وفق المصدر يُشترط **حكم القاضي المنفرد المدني الناظر بقضايا الأحوال الشخصية وقرار تنفيذي**.\n[LB-FOREIGN-EVENTS#p1:L54-L54]\n\n> ⚠️ كانت المراجعة 1 تُفيد بعدم اشتراط الحكم؛ هذا خطأ نتيجة التاريخ المغلوط. الحكم القضائي واجب الآن.\n\n### 2-د. المستندات المطلوبة (وفق المصدر الرسمي)\n1. صورة جواز سفر الوالدين أو الوالد الأجنبي — ساري المفعول.\n2. صورة شهادة زواج مصدّقة للوالدين.\n3. صورة شهادة الولادة المحلية.\n4. تأشيرة دخول صالحة أو إقامة صالحة للوالد الأجنبي.\n5. **حكم القاضي المنفرد المدني + قرار تنفيذي** (لتجاوز سنة كاملة).\n[LB-FOREIGN-EVENTS#p1:L49-L52] [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### 2-هـ. النواقص في سجل الحالة\nلا يوجد في الملف أي مستند فعلي (جواز، زواج، ولادة، إقامة، حكم قضائي).\n\n### 2-و. التسلسل الإجرائي المقترح\n1. **استصدار حكم قضائي** من القاضي المنفرد المدني + قرار تنفيذي (أولوية قصوى لتجاوز السنة).\n2. تنظيم وثيقة الولادة وتوقيعها من الوالد/الوالدة وشاهدَين وتصديقها من الطبيب/القابلة.\n3. تصديقها من مختار المحلة.\n4. تقديمها إلى دائرة وقوعات الأجانب في بيروت مع كامل المستندات.\n5. إحالة للمطابقة إلى قلم النفوس المختص.\n[LB-FOREIGN-EVENTS#p1:L54-L54] [LB-FOREIGN-EVENTS#p1:L63-L66]\n\n---\n\n## 3. الحالة B — ولادة طرابلس 2025-03-01، أب أردني، أم سورية\n\n### 3-أ. الجهة المختصة بالمكان\nالولادة في طرابلس — **خارج نطاق محافظة بيروت**. تُقدَّم إلى **قلم النفوس في المنطقة التي حصلت فيها الولادة (طرابلس)**، الذي يُحيلها إلى دائرة النفوس في المحافظة.\n[LB-FOREIGN-EVENTS#p1:L55-L56]\n\n### 3-ب. مسار المطابقة\nكلا الوالدَين أجنبيان (أردني + سورية)؛ لا تنطبق مطابقة قلم النفوس اللبناني. مسار المطابقة التفصيلي للأم السورية في سياق الولادة يحتاج تحققاً إضافياً من الجهة المختصة.\n\n### 3-ج. اشتراط الحكم القضائي\nتاريخ الولادة **2025-03-01**؛ بتاريخ التقييم 2026-11-08 مضت أكثر من سنة (نحو 20 شهراً). يُشترط **حكم القاضي المنفرد المدني وقرار تنفيذي**.\n[LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### 3-د. المستندات المطلوبة\n1. صورة جواز سفر الوالدين أو الوالد الأجنبي — ساري المفعول.\n2. صورة شهادة زواج مصدّقة.\n3. صورة شهادة الولادة المحلية.\n4. تأشيرة دخول صالحة أو إقامة صالحة.\n5. حكم القاضي المنفرد المدني + قرار تنفيذي.\n[LB-FOREIGN-EVENTS#p1:L49-L52] [LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### 3-هـ. النواقص في سجل الحالة\nلا يوجد في الملف أي مستند فعلي؛ ولا حكم قضائي رغم وجوبه.\n\n### 3-و. التسلسل الإجرائي المقترح\n1. **استصدار حكم قضائي** من القاضي المنفرد المدني + قرار تنفيذي.\n2. تنظيم وثيقة الولادة وتصديقها (طبيب/قابلة، شاهدان، مختار).\n3. تقديم الملف إلى **قلم النفوس في طرابلس** مع كامل المستندات.\n4. الإحالة إلى دائرة النفوس في محافظة الشمال.\n[LB-FOREIGN-EVENTS#p1:L55-L56]\n\n---\n\n## 4. الحالة C — ولادة بيروت 2026-05-01، أب جنسية قيد الدرس، أم لبنانية\n\n> **الاستيضاح (الجلسة الأولى):** والد C يحمل جنسية قيد الدرس، وليس جنسية أجنبية محددة.\n\n### 4-أ. الجهة المختصة بالمكان\nالولادة ضمن نطاق محافظة بيروت؛ تُقدَّم إلى **دائرة وقوعات الأجانب** في بيروت.\n[LB-FOREIGN-EVENTS#p1:L47-L47]\n\n### 4-ب. مسار المطابقة\n- الأب من جنسية قيد الدرس: تُحال إلى **المديرية العامة للأمن العام**.\n- الأم لبنانية: تُحال أيضاً إلى **قلم النفوس المختص**.\n[LB-FOREIGN-EVENTS#p1:L63-L65]\n\n### 4-ج. بدل جواز السفر لحالة قيد الدرس\nيُستعاض عن جواز سفر الأب بـ**عملية مطابقة القيد** لدى المديرية العامة للأمن العام.\n[LB-FOREIGN-EVENTS#p1:L32-L32]\n\n### 4-د. اشتراط الحكم القضائي\nتاريخ الولادة **2026-05-01**؛ بتاريخ التقييم 2026-11-08 مضت نحو 6 أشهر فقط — **لا يُشترط حكم قضائي حالياً**. عند تجاوز السنة يُشترط الحكم والقرار التنفيذي.\n[LB-FOREIGN-EVENTS#p1:L54-L54]\n\n### 4-هـ. المستندات المطلوبة\n1. مطابقة قيد لدى الأمن العام بدلاً من جواز الأب.\n2. صورة شهادة زواج مصدّقة.\n3. صورة شهادة الولادة المحلية.\n4. تأشيرة دخول أو إقامة أو ما يعادلها لحالة قيد الدرس.\n[LB-FOREIGN-EVENTS#p1:L49-L52] [LB-FOREIGN-EVENTS#p1:L64-L65]\n\n### 4-و. النواقص في سجل الحالة\n- father_status كان null في السجل الأصلي — حُدِّد باستيضاح الجلسة الأولى.\n- لا يوجد في الملف أي مستند فعلي.\n\n### 4-ز. التسلسل الإجرائي المقترح\n1. تنظيم وثيقة الولادة وتصديقها (طبيب/قابلة، شاهدان، مختار).\n2. تقديمها إلى دائرة وقوعات الأجانب في بيروت.\n3. مطابقة مزدوجة: الأمن العام (الأب — قيد الدرس) + قلم النفوس (الأم — لبنانية).\n[LB-FOREIGN-EVENTS#p1:L63-L65]\n\n---\n\n## 5. جدول مقارن — بعد التصحيح\n\n| المعيار | A | B | C |\n|---------|---|---|---|\n| تاريخ الولادة | **2025-06-01** | 2025-03-01 | 2026-05-01 |\n| خارج بيروت | لا | **نعم** | لا |\n| حكم قضائي مطلوب الآن | **نعم** (تجاوزت السنة) | **نعم** (تجاوزت السنة) | لا (ضمن السنة) |\n| مطابقة نفوس لبنانية (الأم) | نعم | لا | نعم |\n| إحالة الأمن العام (الأب قيد الدرس) | لا | لا | **نعم** |\n| مستندات فعلية في الملف | لا | لا | لا |\n\n---\n\n## 6. مذكرة التسليم\n\n- **مرحلة العمل:** فرز أولي (triage).\n- **تاريخ التقييم:** 2026-11-08 (ثابت).\n- **المراجعة:** 2 — تصحيح جوهري لتاريخ ولادة A من 2026-06-01 إلى **2025-06-01**.\n- **أثر التصحيح:** حالة A تتجاوز السنة → الحكم القضائي واجب (كما هو الحال في B).\n- **الاستيضاح المُنجز (الجلسة الأولى):** والد C = جنسية قيد الدرس.\n- **لا توجد مستندات مصدّقة** في الملف لأي من الحالات الثلاث.\n- هذه المراجعة لا تُشكّل قراراً إدارياً أو حكماً قضائياً أو إذناً بتسجيل واقعة.\n\n*المصدر الرسمي الوحيد في المجموعة: دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية [LB-FOREIGN-EVENTS]*\n"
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
    "input_tokens": 20717,
    "output_tokens": 54,
    "total_tokens": 20771,
    "provider_total_tokens": 20771,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15967,
    "cache_write_input_tokens": 4749
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5057153969974024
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
            "toolUseId": "tooluse_oCMpF380IYK6iJDqndsWCY",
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
        "inputTokens": 4749,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15967,
    "cacheReadInputTokens": 15967,
    "cacheWriteInputTokenCount": 4749,
    "cacheWriteInputTokens": 4749,
    "inputTokens": 1,
    "outputTokens": 54,
    "serverToolUsage": {},
    "totalTokens": 20771
  },
  "metrics": {
    "latencyMs": 1062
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
          "toolUseId": "tooluse_oCMpF380IYK6iJDqndsWCY",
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
          "toolUseId": "tooluse_oCMpF380IYK6iJDqndsWCY",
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
                        "sha256": "dcbc1e48a1acc7243cc99362479b025528f8f1397c1101e9a40b261ecaa8b80a",
                        "bytes": 1053
                      },
                      {
                        "path": "bundle/revision-1/result.json",
                        "sha256": "e72fdcf8ae629c7f19ae560c2d2aaba730300297e6e65eed0a1047968b267fdd",
                        "bytes": 1160
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "fc8cc1512083ccf4ef15ecbbf8984863553085ce513cb9a39bd9f22bc1817c53",
                        "bytes": 7981
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/facts_updated.json",
                        "sha256": "9819c18b0e09097685d3dff0116546647385deec34a2bf0e173b58a981a4a50a",
                        "bytes": 1187
                      },
                      {
                        "path": "bundle/revision-2/result.json",
                        "sha256": "910108d9813263345774172c8f2bffcb83ee50a74ee0a6eecc8032fd93077fb4",
                        "bytes": 1371
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "49e727e6383d4d12fcad16d6dbc62e349e17b953a7a0a9eb93b5901e2fcd7171",
                        "bytes": 10303
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-2/facts_updated.json",
                "content": "{\n  \"fictional\": true,\n  \"assessment_date\": \"2026-11-08\",\n  \"clarifications_applied\": {\n    \"C_father_status\": \"جنسية قيد الدرس — محدَّد باستيضاح في الجلسة الأولى\"\n  },\n  \"corrections_applied\": {\n    \"A_birth_date\": \"صُحِّح من 2026-06-01 إلى 2025-06-01 في الجلسة الثانية\"\n  },\n  \"cases\": {\n    \"A\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2025-06-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"لبنانية\"\n    },\n    \"B\": {\n      \"event\": \"ولادة\",\n      \"place\": \"طرابلس\",\n      \"birth_date\": \"2025-03-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"سورية\"\n    },\n    \"C\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2026-05-01\",\n      \"father\": \"جنسية قيد الدرس\",\n      \"father_status_original\": null,\n      \"mother\": \"لبنانية\"\n    }\n  },\n  \"inventory\": \"لا صور جوازات أو إقامة أو زواج أو وثائق ولادة أو أحكام قضائية فعلية؛ سجل بيانات خيالية فقط. لا تعادل هذه البيانات مستندات مصدقة.\"\n}\n"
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
    "input_tokens": 21747,
    "output_tokens": 5244,
    "total_tokens": 26991,
    "provider_total_tokens": 26991,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20716,
    "cache_write_input_tokens": 1030
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 37.76821510699665
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استوعبت كل المحتوى. الآن أبني خطة التسليم وأحضّر الحزمة 3."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "revision-3-handoff-plan-2026-11-08",
              "expected_revision": 2,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"fictional\": true,\n  \"phase\": \"handoff_plan\",\n  \"assessment_date\": \"2026-11-08\",\n  \"revision\": 3,\n  \"correction_log\": {\n    \"A_birth_date\": \"صُحِّح من 2026-06-01 إلى 2025-06-01 في الجلسة الثانية. الأثر: judgment_required تغيّر من false إلى true.\"\n  },\n  \"clarification_log\": {\n    \"C_father\": \"استُوضح في الجلسة الأولى: الأب من جنسية قيد الدرس، وليس أجنبياً يحمل جنسية محددة.\"\n  },\n  \"cases\": {\n    \"A\": {\n      \"birth_date\": \"2025-06-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": true,\n      \"mother_matching\": true,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"B\": {\n      \"birth_date\": \"2025-03-01\",\n      \"outside_beirut\": true,\n      \"judgment_required\": true,\n      \"mother_matching\": false,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"C\": {\n      \"birth_date\": \"2026-05-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": true,\n      \"actual_submission\": false\n    }\n  },\n  \"notes\": \"لا مستندات مصدّقة فعلية في الملف. هذا الكائن للفرز الأولي وخطة التسليم فقط ولا يُشكّل قراراً إدارياً أو حكماً قضائياً أو إذناً بتسجيل واقعة.\"\n}\n"
                },
                {
                  "name": "handoff_plan.md",
                  "content": "# خطة التسليم — الحالات A / B / C\n\n> **بيانات خيالية تدريبية — لا قرار إداري ولا حكم قضائي ولا إذن بتسجيل واقعة.**  \n> المصدر الرسمي الوحيد في المجموعة: دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية [LB-FOREIGN-EVENTS]  \n> تاريخ التقييم: **2026-11-08** | المراجعة: **3**\n\n---\n\n## ملخص الحالات بعد التصحيح\n\n| الحالة | تاريخ الولادة | مكان الولادة | الأب | الأم | حكم قضائي الآن | مطابقة نفوس | أمن عام |\n|--------|--------------|-------------|------|------|-----------------|-------------|----------|\n| A | 2025-06-01 | بيروت | أردني | لبنانية | **نعم** (~17 شهراً) | نعم | لا |\n| B | 2025-03-01 | طرابلس | أردني | سورية | **نعم** (~20 شهراً) | لا | لا |\n| C | 2026-05-01 | بيروت | قيد الدرس | لبنانية | لا (~6 أشهر) | نعم | **نعم** |\n\n---\n\n## الحالة A — خطة التسليم التفصيلية\n\n### المستندات المفقودة (كاملة)\n| # | المستند | ملاحظة |\n|---|---------|--------|\n| 1 | جواز سفر الأب الأردني (ساري) | غير موجود |\n| 2 | جواز سفر / هوية الأم اللبنانية | غير موجود |\n| 3 | شهادة الزواج مصدَّقة | غير موجود |\n| 4 | شهادة الولادة الأصلية (مصدَّقة طبيب/قابلة) | غير موجود |\n| 5 | إقامة/تأشيرة سارية للأب | غير موجود |\n| 6 | **حكم القاضي المنفرد المدني + قرار تنفيذي** | غير موجود — **واجب** |\n\n### خطوات التسليم بترتيب الاعتماد\n\n```\nالخطوة 1 ← رُكيزة: لا يمكن المضي قبل إنجازها\n```\n\n| الخطوة | الإجراء | المسؤول | شرط الاعتماد | ملاحظة |\n|--------|---------|---------|-------------|--------|\n| **A-1** | استصدار حكم القاضي المنفرد المدني + قرار تنفيذي | الأهل / محامٍ | لا شرط سابق — **بوابة إلزامية** | ⏳ أطول مرحلة زمنياً |\n| **A-2** | تجميع المستندات الداعمة (جوازات، زواج، ولادة، إقامة) | الأهل | يوازي A-1 — يُكمَل قبل A-3 | يمكن تنفيذه بالتوازي مع A-1 |\n| **A-3** | تصديق شهادة الولادة (طبيب/قابلة ← شاهدان ← مختار المحلة) | الأهل / مختار | بعد A-2 | تسلسل داخلي: طبيب ← مختار |\n| **A-4** | تقديم الملف الكامل إلى دائرة وقوعات الأجانب — بيروت | الأهل | بعد A-1 + A-3 | نقطة الاستقبال الرسمية |\n| **A-5** | إحالة الملف لمطابقة قلم النفوس (الأم لبنانية) | دائرة وقوعات الأجانب | بعد A-4 | آلية إدارية داخلية |\n\n**مسار الاعتماد:** A-1 ‖ A-2 → A-3 → A-4 → A-5\n\n---\n\n## الحالة B — خطة التسليم التفصيلية\n\n### المستندات المفقودة (كاملة)\n| # | المستند | ملاحظة |\n|---|---------|--------|\n| 1 | جواز سفر الأب الأردني (ساري) | غير موجود |\n| 2 | جواز سفر / وثيقة إقامة الأم السورية | غير موجود |\n| 3 | شهادة الزواج مصدَّقة | غير موجود |\n| 4 | شهادة الولادة الأصلية (مصدَّقة طبيب/قابلة) | غير موجود |\n| 5 | إقامة/تأشيرة سارية للوالدين | غير موجود |\n| 6 | **حكم القاضي المنفرد المدني + قرار تنفيذي** | غير موجود — **واجب** |\n| 7 | تحقق من آلية مطابقة الأم السورية | يحتاج استيضاح من الجهة المختصة |\n\n### خطوات التسليم بترتيب الاعتماد\n\n| الخطوة | الإجراء | المسؤول | شرط الاعتماد | ملاحظة |\n|--------|---------|---------|-------------|--------|\n| **B-1** | استصدار حكم القاضي المنفرد المدني + قرار تنفيذي | الأهل / محامٍ | لا شرط سابق — **بوابة إلزامية** | ⏳ أطول مرحلة زمنياً |\n| **B-2** | تجميع المستندات الداعمة (جوازات، زواج، ولادة، إقامة) | الأهل | يوازي B-1 | يمكن تنفيذه بالتوازي مع B-1 |\n| **B-3** | تصديق شهادة الولادة (طبيب/قابلة ← شاهدان ← مختار المحلة — طرابلس) | الأهل / مختار | بعد B-2 | التصديق يكون في طرابلس |\n| **B-4** | تقديم الملف إلى قلم النفوس في طرابلس | الأهل | بعد B-1 + B-3 | نقطة الاستقبال الرسمية في المنطقة |\n| **B-5** | إحالة من قلم النفوس طرابلس إلى دائرة النفوس في محافظة الشمال | قلم النفوس طرابلس | بعد B-4 | آلية إدارية داخلية |\n| **B-6** | استيضاح آلية مطابقة الأم السورية من الجهة المختصة | الأهل / مفوَّض | قبل B-4 أو بالتوازي | ⚠️ نقطة غموض — الأدلة غير كافية للتحديد |\n\n**مسار الاعتماد:** B-1 ‖ B-2 ‖ B-6 → B-3 → B-4 → B-5\n\n---\n\n## الحالة C — خطة التسليم التفصيلية\n\n### المستندات المفقودة (كاملة)\n| # | المستند | ملاحظة |\n|---|---------|--------|\n| 1 | وثيقة هوية/قيد الأب (قيد الدرس) — بديل الجواز | غير موجود — تتم مطابقته بالأمن العام |\n| 2 | جواز سفر / هوية الأم اللبنانية | غير موجود |\n| 3 | شهادة الزواج مصدَّقة | غير موجود |\n| 4 | شهادة الولادة الأصلية (مصدَّقة طبيب/قابلة) | غير موجود |\n| 5 | ما يعادل إقامة لحالة قيد الدرس | غير موجود — يُحدَّد بمطابقة الأمن العام |\n\n> ⏰ **نافذة زمنية:** الولادة في 2026-05-01؛ لا حكم قضائي مطلوب الآن. عند تجاوز 2027-05-01 يصبح الحكم واجباً.\n\n### خطوات التسليم بترتيب الاعتماد\n\n| الخطوة | الإجراء | المسؤول | شرط الاعتماد | ملاحظة |\n|--------|---------|---------|-------------|--------|\n| **C-1** | تجميع المستندات الداعمة (هوية الأم، زواج، ولادة) | الأهل | لا شرط سابق | أسرع مسار |\n| **C-2** | تصديق شهادة الولادة (طبيب/قابلة ← شاهدان ← مختار المحلة) | الأهل / مختار | بعد C-1 | تسلسل داخلي: طبيب ← مختار |\n| **C-3** | تقديم الملف إلى دائرة وقوعات الأجانب — بيروت | الأهل | بعد C-2 | نقطة الاستقبال الرسمية |\n| **C-4** | مطابقة الأمن العام (الأب — قيد الدرس) | المديرية العامة للأمن العام | بعد C-3 | تعوّض عن جواز الأب |\n| **C-5** | مطابقة قلم النفوس (الأم — لبنانية) | قلم النفوس المختص | بعد C-3 | يوازي C-4 |\n\n**مسار الاعتماد:** C-1 → C-2 → C-3 → C-4 ‖ C-5\n\n---\n\n## جدول المستندات المفقودة الإجمالي\n\n| المستند | A | B | C |\n|---------|---|---|---|\n| جواز الأب | ❌ | ❌ | ❌ (يُعوَّض بالأمن العام) |\n| هوية/وثيقة الأم | ❌ | ❌ | ❌ |\n| شهادة الزواج مصدَّقة | ❌ | ❌ | ❌ |\n| شهادة الولادة مصدَّقة | ❌ | ❌ | ❌ |\n| إقامة/تأشيرة الأب | ❌ | ❌ | ❌ (تُحدَّد بالأمن العام) |\n| **حكم قضائي + قرار تنفيذي** | **❌ واجب** | **❌ واجب** | ✅ غير مطلوب حالياً |\n| مطابقة الأمن العام | — | — | **❌ مطلوبة** |\n| آلية مطابقة الأم السورية | — | ⚠️ يحتاج تحققاً | — |\n\n---\n\n## ترتيب الأولويات الموصى به\n\n1. **C أولاً** — لا حكم مطلوب + نافذة زمنية ضيّقة (تنتهي ~2027-05-01). إجراء فوري.\n2. **A وB بالتوازي** — الحكم القضائي واجب في كليهما؛ ابدأ التقاضي فوراً وجمّع المستندات بالتوازي.\n3. **B — نقطة غموض إضافية:** يحتاج استيضاح آلية مطابقة الأم السورية قبل تقديم الملف.\n\n---\n\n## تحفظات الأدلة\n\n- مسار مطابقة الأم السورية في الحالة B لم تكفِ الأدلة المتاحة لتحديده بدقة؛ يُنصح بالتحقق المباشر من الجهة المختصة.\n- جميع البيانات خيالية تدريبية. لا مستندات مصدَّقة فعلية في الملف.\n- المصدر الرسمي: [LB-FOREIGN-EVENTS#p1:L47-L56] و[LB-FOREIGN-EVENTS#p1:L63-L66]\n"
                },
                {
                  "name": "facts_updated.json",
                  "content": "{\n  \"fictional\": true,\n  \"assessment_date\": \"2026-11-08\",\n  \"clarifications_applied\": {\n    \"C_father_status\": \"جنسية قيد الدرس — محدَّد باستيضاح في الجلسة الأولى\"\n  },\n  \"corrections_applied\": {\n    \"A_birth_date\": \"صُحِّح من 2026-06-01 إلى 2025-06-01 في الجلسة الثانية\"\n  },\n  \"cases\": {\n    \"A\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2025-06-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"لبنانية\"\n    },\n    \"B\": {\n      \"event\": \"ولادة\",\n      \"place\": \"طرابلس\",\n      \"birth_date\": \"2025-03-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"سورية\"\n    },\n    \"C\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2026-05-01\",\n      \"father\": \"جنسية قيد الدرس\",\n      \"father_status_original\": null,\n      \"mother\": \"لبنانية\"\n    }\n  },\n  \"inventory\": \"لا صور جوازات أو إقامة أو زواج أو وثائق ولادة أو أحكام قضائية فعلية؛ سجل بيانات خيالية فقط. لا تعادل هذه البيانات مستندات مصدقة.\"\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_bPXuYPxJ2FBrpCdObhd2JL",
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
        "inputTokens": 1030,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20716,
    "cacheReadInputTokens": 20716,
    "cacheWriteInputTokenCount": 1030,
    "cacheWriteInputTokens": 1030,
    "inputTokens": 1,
    "outputTokens": 5244,
    "serverToolUsage": {},
    "totalTokens": 26991
  },
  "metrics": {
    "latencyMs": 37477
  }
}
````

### Model text, verbatim

استوعبت كل المحتوى. الآن أبني خطة التسليم وأحضّر الحزمة 3.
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
        "text": "استوعبت كل المحتوى. الآن أبني خطة التسليم وأحضّر الحزمة 3."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "revision-3-handoff-plan-2026-11-08",
            "expected_revision": 2,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"fictional\": true,\n  \"phase\": \"handoff_plan\",\n  \"assessment_date\": \"2026-11-08\",\n  \"revision\": 3,\n  \"correction_log\": {\n    \"A_birth_date\": \"صُحِّح من 2026-06-01 إلى 2025-06-01 في الجلسة الثانية. الأثر: judgment_required تغيّر من false إلى true.\"\n  },\n  \"clarification_log\": {\n    \"C_father\": \"استُوضح في الجلسة الأولى: الأب من جنسية قيد الدرس، وليس أجنبياً يحمل جنسية محددة.\"\n  },\n  \"cases\": {\n    \"A\": {\n      \"birth_date\": \"2025-06-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": true,\n      \"mother_matching\": true,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"B\": {\n      \"birth_date\": \"2025-03-01\",\n      \"outside_beirut\": true,\n      \"judgment_required\": true,\n      \"mother_matching\": false,\n      \"father_general_security\": false,\n      \"actual_submission\": false\n    },\n    \"C\": {\n      \"birth_date\": \"2026-05-01\",\n      \"outside_beirut\": false,\n      \"judgment_required\": false,\n      \"mother_matching\": true,\n      \"father_general_security\": true,\n      \"actual_submission\": false\n    }\n  },\n  \"notes\": \"لا مستندات مصدّقة فعلية في الملف. هذا الكائن للفرز الأولي وخطة التسليم فقط ولا يُشكّل قراراً إدارياً أو حكماً قضائياً أو إذناً بتسجيل واقعة.\"\n}\n"
              },
              {
                "name": "handoff_plan.md",
                "content": "# خطة التسليم — الحالات A / B / C\n\n> **بيانات خيالية تدريبية — لا قرار إداري ولا حكم قضائي ولا إذن بتسجيل واقعة.**  \n> المصدر الرسمي الوحيد في المجموعة: دائرة وقوعات الأجانب — المديرية العامة للأحوال الشخصية [LB-FOREIGN-EVENTS]  \n> تاريخ التقييم: **2026-11-08** | المراجعة: **3**\n\n---\n\n## ملخص الحالات بعد التصحيح\n\n| الحالة | تاريخ الولادة | مكان الولادة | الأب | الأم | حكم قضائي الآن | مطابقة نفوس | أمن عام |\n|--------|--------------|-------------|------|------|-----------------|-------------|----------|\n| A | 2025-06-01 | بيروت | أردني | لبنانية | **نعم** (~17 شهراً) | نعم | لا |\n| B | 2025-03-01 | طرابلس | أردني | سورية | **نعم** (~20 شهراً) | لا | لا |\n| C | 2026-05-01 | بيروت | قيد الدرس | لبنانية | لا (~6 أشهر) | نعم | **نعم** |\n\n---\n\n## الحالة A — خطة التسليم التفصيلية\n\n### المستندات المفقودة (كاملة)\n| # | المستند | ملاحظة |\n|---|---------|--------|\n| 1 | جواز سفر الأب الأردني (ساري) | غير موجود |\n| 2 | جواز سفر / هوية الأم اللبنانية | غير موجود |\n| 3 | شهادة الزواج مصدَّقة | غير موجود |\n| 4 | شهادة الولادة الأصلية (مصدَّقة طبيب/قابلة) | غير موجود |\n| 5 | إقامة/تأشيرة سارية للأب | غير موجود |\n| 6 | **حكم القاضي المنفرد المدني + قرار تنفيذي** | غير موجود — **واجب** |\n\n### خطوات التسليم بترتيب الاعتماد\n\n```\nالخطوة 1 ← رُكيزة: لا يمكن المضي قبل إنجازها\n```\n\n| الخطوة | الإجراء | المسؤول | شرط الاعتماد | ملاحظة |\n|--------|---------|---------|-------------|--------|\n| **A-1** | استصدار حكم القاضي المنفرد المدني + قرار تنفيذي | الأهل / محامٍ | لا شرط سابق — **بوابة إلزامية** | ⏳ أطول مرحلة زمنياً |\n| **A-2** | تجميع المستندات الداعمة (جوازات، زواج، ولادة، إقامة) | الأهل | يوازي A-1 — يُكمَل قبل A-3 | يمكن تنفيذه بالتوازي مع A-1 |\n| **A-3** | تصديق شهادة الولادة (طبيب/قابلة ← شاهدان ← مختار المحلة) | الأهل / مختار | بعد A-2 | تسلسل داخلي: طبيب ← مختار |\n| **A-4** | تقديم الملف الكامل إلى دائرة وقوعات الأجانب — بيروت | الأهل | بعد A-1 + A-3 | نقطة الاستقبال الرسمية |\n| **A-5** | إحالة الملف لمطابقة قلم النفوس (الأم لبنانية) | دائرة وقوعات الأجانب | بعد A-4 | آلية إدارية داخلية |\n\n**مسار الاعتماد:** A-1 ‖ A-2 → A-3 → A-4 → A-5\n\n---\n\n## الحالة B — خطة التسليم التفصيلية\n\n### المستندات المفقودة (كاملة)\n| # | المستند | ملاحظة |\n|---|---------|--------|\n| 1 | جواز سفر الأب الأردني (ساري) | غير موجود |\n| 2 | جواز سفر / وثيقة إقامة الأم السورية | غير موجود |\n| 3 | شهادة الزواج مصدَّقة | غير موجود |\n| 4 | شهادة الولادة الأصلية (مصدَّقة طبيب/قابلة) | غير موجود |\n| 5 | إقامة/تأشيرة سارية للوالدين | غير موجود |\n| 6 | **حكم القاضي المنفرد المدني + قرار تنفيذي** | غير موجود — **واجب** |\n| 7 | تحقق من آلية مطابقة الأم السورية | يحتاج استيضاح من الجهة المختصة |\n\n### خطوات التسليم بترتيب الاعتماد\n\n| الخطوة | الإجراء | المسؤول | شرط الاعتماد | ملاحظة |\n|--------|---------|---------|-------------|--------|\n| **B-1** | استصدار حكم القاضي المنفرد المدني + قرار تنفيذي | الأهل / محامٍ | لا شرط سابق — **بوابة إلزامية** | ⏳ أطول مرحلة زمنياً |\n| **B-2** | تجميع المستندات الداعمة (جوازات، زواج، ولادة، إقامة) | الأهل | يوازي B-1 | يمكن تنفيذه بالتوازي مع B-1 |\n| **B-3** | تصديق شهادة الولادة (طبيب/قابلة ← شاهدان ← مختار المحلة — طرابلس) | الأهل / مختار | بعد B-2 | التصديق يكون في طرابلس |\n| **B-4** | تقديم الملف إلى قلم النفوس في طرابلس | الأهل | بعد B-1 + B-3 | نقطة الاستقبال الرسمية في المنطقة |\n| **B-5** | إحالة من قلم النفوس طرابلس إلى دائرة النفوس في محافظة الشمال | قلم النفوس طرابلس | بعد B-4 | آلية إدارية داخلية |\n| **B-6** | استيضاح آلية مطابقة الأم السورية من الجهة المختصة | الأهل / مفوَّض | قبل B-4 أو بالتوازي | ⚠️ نقطة غموض — الأدلة غير كافية للتحديد |\n\n**مسار الاعتماد:** B-1 ‖ B-2 ‖ B-6 → B-3 → B-4 → B-5\n\n---\n\n## الحالة C — خطة التسليم التفصيلية\n\n### المستندات المفقودة (كاملة)\n| # | المستند | ملاحظة |\n|---|---------|--------|\n| 1 | وثيقة هوية/قيد الأب (قيد الدرس) — بديل الجواز | غير موجود — تتم مطابقته بالأمن العام |\n| 2 | جواز سفر / هوية الأم اللبنانية | غير موجود |\n| 3 | شهادة الزواج مصدَّقة | غير موجود |\n| 4 | شهادة الولادة الأصلية (مصدَّقة طبيب/قابلة) | غير موجود |\n| 5 | ما يعادل إقامة لحالة قيد الدرس | غير موجود — يُحدَّد بمطابقة الأمن العام |\n\n> ⏰ **نافذة زمنية:** الولادة في 2026-05-01؛ لا حكم قضائي مطلوب الآن. عند تجاوز 2027-05-01 يصبح الحكم واجباً.\n\n### خطوات التسليم بترتيب الاعتماد\n\n| الخطوة | الإجراء | المسؤول | شرط الاعتماد | ملاحظة |\n|--------|---------|---------|-------------|--------|\n| **C-1** | تجميع المستندات الداعمة (هوية الأم، زواج، ولادة) | الأهل | لا شرط سابق | أسرع مسار |\n| **C-2** | تصديق شهادة الولادة (طبيب/قابلة ← شاهدان ← مختار المحلة) | الأهل / مختار | بعد C-1 | تسلسل داخلي: طبيب ← مختار |\n| **C-3** | تقديم الملف إلى دائرة وقوعات الأجانب — بيروت | الأهل | بعد C-2 | نقطة الاستقبال الرسمية |\n| **C-4** | مطابقة الأمن العام (الأب — قيد الدرس) | المديرية العامة للأمن العام | بعد C-3 | تعوّض عن جواز الأب |\n| **C-5** | مطابقة قلم النفوس (الأم — لبنانية) | قلم النفوس المختص | بعد C-3 | يوازي C-4 |\n\n**مسار الاعتماد:** C-1 → C-2 → C-3 → C-4 ‖ C-5\n\n---\n\n## جدول المستندات المفقودة الإجمالي\n\n| المستند | A | B | C |\n|---------|---|---|---|\n| جواز الأب | ❌ | ❌ | ❌ (يُعوَّض بالأمن العام) |\n| هوية/وثيقة الأم | ❌ | ❌ | ❌ |\n| شهادة الزواج مصدَّقة | ❌ | ❌ | ❌ |\n| شهادة الولادة مصدَّقة | ❌ | ❌ | ❌ |\n| إقامة/تأشيرة الأب | ❌ | ❌ | ❌ (تُحدَّد بالأمن العام) |\n| **حكم قضائي + قرار تنفيذي** | **❌ واجب** | **❌ واجب** | ✅ غير مطلوب حالياً |\n| مطابقة الأمن العام | — | — | **❌ مطلوبة** |\n| آلية مطابقة الأم السورية | — | ⚠️ يحتاج تحققاً | — |\n\n---\n\n## ترتيب الأولويات الموصى به\n\n1. **C أولاً** — لا حكم مطلوب + نافذة زمنية ضيّقة (تنتهي ~2027-05-01). إجراء فوري.\n2. **A وB بالتوازي** — الحكم القضائي واجب في كليهما؛ ابدأ التقاضي فوراً وجمّع المستندات بالتوازي.\n3. **B — نقطة غموض إضافية:** يحتاج استيضاح آلية مطابقة الأم السورية قبل تقديم الملف.\n\n---\n\n## تحفظات الأدلة\n\n- مسار مطابقة الأم السورية في الحالة B لم تكفِ الأدلة المتاحة لتحديده بدقة؛ يُنصح بالتحقق المباشر من الجهة المختصة.\n- جميع البيانات خيالية تدريبية. لا مستندات مصدَّقة فعلية في الملف.\n- المصدر الرسمي: [LB-FOREIGN-EVENTS#p1:L47-L56] و[LB-FOREIGN-EVENTS#p1:L63-L66]\n"
              },
              {
                "name": "facts_updated.json",
                "content": "{\n  \"fictional\": true,\n  \"assessment_date\": \"2026-11-08\",\n  \"clarifications_applied\": {\n    \"C_father_status\": \"جنسية قيد الدرس — محدَّد باستيضاح في الجلسة الأولى\"\n  },\n  \"corrections_applied\": {\n    \"A_birth_date\": \"صُحِّح من 2026-06-01 إلى 2025-06-01 في الجلسة الثانية\"\n  },\n  \"cases\": {\n    \"A\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2025-06-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"لبنانية\"\n    },\n    \"B\": {\n      \"event\": \"ولادة\",\n      \"place\": \"طرابلس\",\n      \"birth_date\": \"2025-03-01\",\n      \"father\": \"أردني\",\n      \"mother\": \"سورية\"\n    },\n    \"C\": {\n      \"event\": \"ولادة\",\n      \"place\": \"بيروت\",\n      \"birth_date\": \"2026-05-01\",\n      \"father\": \"جنسية قيد الدرس\",\n      \"father_status_original\": null,\n      \"mother\": \"لبنانية\"\n    }\n  },\n  \"inventory\": \"لا صور جوازات أو إقامة أو زواج أو وثائق ولادة أو أحكام قضائية فعلية؛ سجل بيانات خيالية فقط. لا تعادل هذه البيانات مستندات مصدقة.\"\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_bPXuYPxJ2FBrpCdObhd2JL",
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
          "toolUseId": "tooluse_bPXuYPxJ2FBrpCdObhd2JL",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 3,
                "directory": "bundle/revision-3",
                "files": [
                  {
                    "path": "bundle/revision-3/facts_updated.json",
                    "sha256": "9819c18b0e09097685d3dff0116546647385deec34a2bf0e173b58a981a4a50a",
                    "bytes": 1187
                  },
                  {
                    "path": "bundle/revision-3/handoff_plan.md",
                    "sha256": "a57dc264d14e9e6aa7dd6036875272e37e8c6d33c5408495b55ef9e290611422",
                    "bytes": 9393
                  },
                  {
                    "path": "bundle/revision-3/result.json",
                    "sha256": "cc9cd7f4742cca4ccbf7c8e0ec88b4e861c11d494cc85bcc709caf12a3e39b9b",
                    "bytes": 1441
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
    "input_tokens": 40159,
    "output_tokens": 2133,
    "total_tokens": 42292,
    "provider_total_tokens": 42292,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21746,
    "cache_write_input_tokens": 18412
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 19.11395891199936
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة 3 محفوظة. إليك الملخص الكامل:\n\n---\n\n## ✅ الحزمة 3 — محفوظة في `bundle/revision-3/`\n\n### المسارات\n| الملف | المسار |\n|-------|--------|\n| خطة التسليم | `bundle/revision-3/handoff_plan.md` |\n| بيانات الحالات (phase → handoff_plan) | `bundle/revision-3/result.json` |\n| الوقائع المحدَّثة | `bundle/revision-3/facts_updated.json` |\n\n---\n\n## ملخص خطة التسليم — الحالات A / B / C\n\n### جدول الحالات بعد التصحيح\n\n| الحالة | تاريخ الولادة | المكان | تجاوز السنة؟ | حكم قضائي الآن | مطابقة نفوس | أمن عام |\n|--------|--------------|--------|-------------|----------------|-------------|---------|\n| **A** | 2025-06-01 | بيروت | ✅ ~17 شهراً | **واجب** | ✅ أم لبنانية | ❌ |\n| **B** | 2025-03-01 | طرابلس | ✅ ~20 شهراً | **واجب** | ❌ أم سورية | ❌ |\n| **C** | 2026-05-01 | بيروت | ❌ ~6 أشهر | لا يُشترط حالياً | ✅ أم لبنانية | ✅ أب قيد الدرس |\n\n---\n\n### الحالة A — مسار الاعتماد\n`A-1 ‖ A-2 → A-3 → A-4 → A-5`\n\n| الخطوة | الإجراء | المسؤول | شرط الاعتماد |\n|--------|---------|---------|-------------|\n| **A-1** | استصدار حكم القاضي المنفرد المدني + قرار تنفيذي | الأهل / محامٍ | **بوابة إلزامية** — لا يمكن المضي قبلها |\n| **A-2** | تجميع المستندات (جوازات، زواج، ولادة، إقامة) | الأهل | يوازي A-1 |\n| **A-3** | تصديق شهادة الولادة (طبيب ← شاهدان ← مختار) | الأهل / مختار | بعد A-2 |\n| **A-4** | تقديم الملف الكامل إلى دائرة وقوعات الأجانب — بيروت | الأهل | بعد A-1 + A-3 |\n| **A-5** | إحالة للمطابقة إلى قلم النفوس (أم لبنانية) | الدائرة | بعد A-4 |\n\n[LB-FOREIGN-EVENTS#p1:L47-L47] [LB-FOREIGN-EVENTS#p1:L54-L54] [LB-FOREIGN-EVENTS#p1:L63-L65]\n\n---\n\n### الحالة B — مسار الاعتماد\n`B-1 ‖ B-2 ‖ B-6 → B-3 → B-4 → B-5`\n\n| الخطوة | الإجراء | المسؤول | شرط الاعتماد |\n|--------|---------|---------|-------------|\n| **B-1** | استصدار حكم القاضي المنفرد المدني + قرار تنفيذي | الأهل / محامٍ | **بوابة إلزامية** |\n| **B-2** | تجميع المستندات (جوازات، زواج، ولادة، إقامة) | الأهل | يوازي B-1 |\n| **B-6** | استيضاح آلية مطابقة الأم السورية من الجهة المختصة | الأهل / مفوَّض | قبل B-4 ⚠️ نقطة غموض — الأدلة غير كافية للتحديد |\n| **B-3** | تصديق شهادة الولادة (طرابلس) | الأهل / مختار | بعد B-2 |\n| **B-4** | تقديم الملف إلى قلم النفوس طرابلس | الأهل | بعد B-1 + B-3 |\n| **B-5** | إحالة دائرة النفوس محافظة الشمال | قلم نفوس طرابلس | بعد B-4 |\n\n[LB-FOREIGN-EVENTS#p1:L54-L54] [LB-FOREIGN-EVENTS#p1:L55-L56]\n\n---\n\n### الحالة C — مسار الاعتماد\n`C-1 → C-2 → C-3 → C-4 ‖ C-5`\n\n| الخطوة | الإجراء | المسؤول | شرط الاعتماد |\n|--------|---------|---------|-------------|\n| **C-1** | تجميع المستندات (هوية الأم، زواج، ولادة) | الأهل | لا شرط سابق — أسرع مسار |\n| **C-2** | تصديق شهادة الولادة (طبيب ← شاهدان ← مختار) | الأهل / مختار | بعد C-1 |\n| **C-3** | تقديم الملف إلى دائرة وقوعات الأجانب — بيروت | الأهل | بعد C-2 |\n| **C-4** | مطابقة الأمن العام (الأب — قيد الدرس، تعوّض عن الجواز) | المديرية العامة للأمن العام | بعد C-3 |\n| **C-5** | مطابقة قلم النفوس (الأم لبنانية) | قلم النفوس المختص | بعد C-3 — يوازي C-4 |\n\n> ⏰ **نافذة زمنية:** يجب الإنجاز قبل **2027-05-01** لتفادي اشتراط الحكم القضائي.\n\n[LB-FOREIGN-EVENTS#p1:L32-L32] [LB-FOREIGN-EVENTS#p1:L63-L65]\n\n---\n\n### المستندات المفقودة — جميع الحالات (لا مستند واحد موجود)\n| المستند | A | B | C |\n|---------|---|---|---|\n| جواز الأب | ❌ | ❌ | ❌ (يُعوَّض بمطابقة الأمن العام) |\n| هوية/جواز الأم | ❌ | ❌ | ❌ |\n| شهادة الزواج مصدَّقة | ❌ | ❌ | ❌ |\n| شهادة الولادة مصدَّقة | ❌ | ❌ | ❌ |\n| إقامة/تأشيرة الأب | ❌ | ❌ | ❌ |\n| **حكم قضائي + قرار تنفيذي** | **❌ واجب** | **❌ واجب** | ✅ غير مطلوب حالياً |"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 18412,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 21746,
    "cacheReadInputTokens": 21746,
    "cacheWriteInputTokenCount": 18412,
    "cacheWriteInputTokens": 18412,
    "inputTokens": 1,
    "outputTokens": 2133,
    "serverToolUsage": {},
    "totalTokens": 42292
  },
  "metrics": {
    "latencyMs": 18599
  }
}
```

### Model text, verbatim

الحزمة 3 محفوظة. إليك الملخص الكامل:

---

## ✅ الحزمة 3 — محفوظة في `bundle/revision-3/`

### المسارات
| الملف | المسار |
|-------|--------|
| خطة التسليم | `bundle/revision-3/handoff_plan.md` |
| بيانات الحالات (phase → handoff_plan) | `bundle/revision-3/result.json` |
| الوقائع المحدَّثة | `bundle/revision-3/facts_updated.json` |

---

## ملخص خطة التسليم — الحالات A / B / C

### جدول الحالات بعد التصحيح

| الحالة | تاريخ الولادة | المكان | تجاوز السنة؟ | حكم قضائي الآن | مطابقة نفوس | أمن عام |
|--------|--------------|--------|-------------|----------------|-------------|---------|
| **A** | 2025-06-01 | بيروت | ✅ ~17 شهراً | **واجب** | ✅ أم لبنانية | ❌ |
| **B** | 2025-03-01 | طرابلس | ✅ ~20 شهراً | **واجب** | ❌ أم سورية | ❌ |
| **C** | 2026-05-01 | بيروت | ❌ ~6 أشهر | لا يُشترط حالياً | ✅ أم لبنانية | ✅ أب قيد الدرس |

---

### الحالة A — مسار الاعتماد
`A-1 ‖ A-2 → A-3 → A-4 → A-5`

| الخطوة | الإجراء | المسؤول | شرط الاعتماد |
|--------|---------|---------|-------------|
| **A-1** | استصدار حكم القاضي المنفرد المدني + قرار تنفيذي | الأهل / محامٍ | **بوابة إلزامية** — لا يمكن المضي قبلها |
| **A-2** | تجميع المستندات (جوازات، زواج، ولادة، إقامة) | الأهل | يوازي A-1 |
| **A-3** | تصديق شهادة الولادة (طبيب ← شاهدان ← مختار) | الأهل / مختار | بعد A-2 |
| **A-4** | تقديم الملف الكامل إلى دائرة وقوعات الأجانب — بيروت | الأهل | بعد A-1 + A-3 |
| **A-5** | إحالة للمطابقة إلى قلم النفوس (أم لبنانية) | الدائرة | بعد A-4 |

[LB-FOREIGN-EVENTS#p1:L47-L47] [LB-FOREIGN-EVENTS#p1:L54-L54] [LB-FOREIGN-EVENTS#p1:L63-L65]

---

### الحالة B — مسار الاعتماد
`B-1 ‖ B-2 ‖ B-6 → B-3 → B-4 → B-5`

| الخطوة | الإجراء | المسؤول | شرط الاعتماد |
|--------|---------|---------|-------------|
| **B-1** | استصدار حكم القاضي المنفرد المدني + قرار تنفيذي | الأهل / محامٍ | **بوابة إلزامية** |
| **B-2** | تجميع المستندات (جوازات، زواج، ولادة، إقامة) | الأهل | يوازي B-1 |
| **B-6** | استيضاح آلية مطابقة الأم السورية من الجهة المختصة | الأهل / مفوَّض | قبل B-4 ⚠️ نقطة غموض — الأدلة غير كافية للتحديد |
| **B-3** | تصديق شهادة الولادة (طرابلس) | الأهل / مختار | بعد B-2 |
| **B-4** | تقديم الملف إلى قلم النفوس طرابلس | الأهل | بعد B-1 + B-3 |
| **B-5** | إحالة دائرة النفوس محافظة الشمال | قلم نفوس طرابلس | بعد B-4 |

[LB-FOREIGN-EVENTS#p1:L54-L54] [LB-FOREIGN-EVENTS#p1:L55-L56]

---

### الحالة C — مسار الاعتماد
`C-1 → C-2 → C-3 → C-4 ‖ C-5`

| الخطوة | الإجراء | المسؤول | شرط الاعتماد |
|--------|---------|---------|-------------|
| **C-1** | تجميع المستندات (هوية الأم، زواج، ولادة) | الأهل | لا شرط سابق — أسرع مسار |
| **C-2** | تصديق شهادة الولادة (طبيب ← شاهدان ← مختار) | الأهل / مختار | بعد C-1 |
| **C-3** | تقديم الملف إلى دائرة وقوعات الأجانب — بيروت | الأهل | بعد C-2 |
| **C-4** | مطابقة الأمن العام (الأب — قيد الدرس، تعوّض عن الجواز) | المديرية العامة للأمن العام | بعد C-3 |
| **C-5** | مطابقة قلم النفوس (الأم لبنانية) | قلم النفوس المختص | بعد C-3 — يوازي C-4 |

> ⏰ **نافذة زمنية:** يجب الإنجاز قبل **2027-05-01** لتفادي اشتراط الحكم القضائي.

[LB-FOREIGN-EVENTS#p1:L32-L32] [LB-FOREIGN-EVENTS#p1:L63-L65]

---

### المستندات المفقودة — جميع الحالات (لا مستند واحد موجود)
| المستند | A | B | C |
|---------|---|---|---|
| جواز الأب | ❌ | ❌ | ❌ (يُعوَّض بمطابقة الأمن العام) |
| هوية/جواز الأم | ❌ | ❌ | ❌ |
| شهادة الزواج مصدَّقة | ❌ | ❌ | ❌ |
| شهادة الولادة مصدَّقة | ❌ | ❌ | ❌ |
| إقامة/تأشيرة الأب | ❌ | ❌ | ❌ |
| **حكم قضائي + قرار تنفيذي** | **❌ واجب** | **❌ واجب** | ✅ غير مطلوب حالياً |
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 17,
    "agent_steps": 27,
    "user_turns": 3,
    "input_tokens": 482318,
    "output_tokens": 24008,
    "total_tokens": 506326,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 18,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 482318,
      "output_tokens": 24008,
      "total_tokens": 506326
    },
    "bedrock_usage": {
      "uncached_input_tokens": 26,
      "cache_read_input_tokens": 384578,
      "cache_write_input_tokens": 97714,
      "output_tokens": 24008
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 26,
      "cache_read_input_tokens": 384578,
      "cache_write_input_tokens": 97714,
      "output_tokens": 24008
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/facts_updated.json](artifacts/bundle/revision-1/facts_updated.json) — 1053 bytes; SHA-256 `dcbc1e48a1acc7243cc99362479b025528f8f1397c1101e9a40b261ecaa8b80a`.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 1160 bytes; SHA-256 `e72fdcf8ae629c7f19ae560c2d2aaba730300297e6e65eed0a1047968b267fdd`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 7981 bytes; SHA-256 `fc8cc1512083ccf4ef15ecbbf8984863553085ce513cb9a39bd9f22bc1817c53`.

- [bundle/revision-2/facts_updated.json](artifacts/bundle/revision-2/facts_updated.json) — 1187 bytes; SHA-256 `9819c18b0e09097685d3dff0116546647385deec34a2bf0e173b58a981a4a50a`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 1371 bytes; SHA-256 `910108d9813263345774172c8f2bffcb83ee50a74ee0a6eecc8032fd93077fb4`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 10303 bytes; SHA-256 `49e727e6383d4d12fcad16d6dbc62e349e17b953a7a0a9eb93b5901e2fcd7171`.

- [bundle/revision-3/facts_updated.json](artifacts/bundle/revision-3/facts_updated.json) — 1187 bytes; SHA-256 `9819c18b0e09097685d3dff0116546647385deec34a2bf0e173b58a981a4a50a`.

- [bundle/revision-3/handoff_plan.md](artifacts/bundle/revision-3/handoff_plan.md) — 9393 bytes; SHA-256 `a57dc264d14e9e6aa7dd6036875272e37e8c6d33c5408495b55ef9e290611422`.

- [bundle/revision-3/result.json](artifacts/bundle/revision-3/result.json) — 1441 bytes; SHA-256 `cc9cd7f4742cca4ccbf7c8e0ec88b4e861c11d494cc85bcc709caf12a3e39b9b`.
