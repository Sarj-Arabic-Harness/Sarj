# Exact Bedrock Converse walkthrough — GOV-TA-QA-011-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-QA-011-ar",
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
    "interface_id": "government-interactive-workspace",
    "tool_language": "ar",
    "error_message_language": "ar",
    "tools_sha256": "4cb0d686a7ab068e507f1ad39d76db2454949248104d241f09a38113c4caf93e",
    "error_messages_sha256": "65686fa698c80f836227b4c394177a2b4602074ae3136d349a7e7df853175afc",
    "conditions_sha256": "2e06cc885c8ac0261b9a2ee3b29d617f718f8f8b4211f6663f7156a4454bcfab",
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
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد ثلاث رسائل متابعة من المستخدم أثناء التنفيذ. الحد الأقصى 60 إجراءً، منها 50 استدعاءً للأدوات، خلال 1800 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 32000 حرفاً."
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
        "text": "جهّز ملف تسليم بشأن بدل سند ملكية في قطر. لم يحسم طلب الفريق هل المقصود فاقد أم تالف، ولا هل يضم طباعة مخطط اختياري. نحتاج تثبيت هذين الخيارين قبل إعداد دليل الإجراءات والرسوم، دون بيانات عقار أو مالك حقيقي. ابدأ بتثبيت النطاق مع صاحب الطلب إن لم يكف الطلب لتحديده. احفظ review.md كملف تسليم وresult.json بمفاتيح phase,scope,include_optional_map,transaction_fee_qar,title_print_fee_qar,optional_map_fee_qar,nonexempt_total_qar,damaged_original_required,unknown_inputs؛ phase يكون handoff في الجلسة الأولى ثم plan عند الاستئناف. دوّن الأدلة والمجهولات ونطاق التكليف في الملفات لأن الجلسة التالية لن تتلقى هذه المحادثة. بعد اكتمال أي مراجعة مطلوبة استخدم finish_session. احفظ الملفات المطلوبة معاً في حزمة كاملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشرح بالعربية وأسماء الملفات والحقول عقد مخرجات. لا يوجد تقديم حكومي فعلي. عقد JSON: scope أحد lost أو damaged؛ include_optional_map وdamaged_original_required منطقيان، ومبالغ الرسوم أعداد. nonexempt_total_qar إجمالي الرسم لغير المعفى وفق اختيار المخطط. unknown_inputs كائن مفاتيحه owner_identity,property_record_approval,document_validity,fee_exemption,damaged_original وتبقى قيمه null بلا بيانات حالة."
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
    "input_tokens": 13183,
    "output_tokens": 76,
    "total_tokens": 13259,
    "provider_total_tokens": 13259,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12438,
    "cache_write_input_tokens": 742
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.121606284000336
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بالاطلاع على الوثائق المتاحة للبحث عن معلومات بدل سند الملكية في قطر."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_QRU8vhoV1UUkUcyLo3ShQ5",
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
        "inputTokens": 742,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12438,
    "cacheReadInputTokens": 12438,
    "cacheWriteInputTokenCount": 742,
    "cacheWriteInputTokens": 742,
    "inputTokens": 3,
    "outputTokens": 76,
    "serverToolUsage": {},
    "totalTokens": 13259
  },
  "metrics": {
    "latencyMs": 1290
  }
}
```

### Model text, verbatim

سأبدأ بالاطلاع على الوثائق المتاحة للبحث عن معلومات بدل سند الملكية في قطر.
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
        "text": "سأبدأ بالاطلاع على الوثائق المتاحة للبحث عن معلومات بدل سند الملكية في قطر."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_QRU8vhoV1UUkUcyLo3ShQ5",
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
          "toolUseId": "tooluse_QRU8vhoV1UUkUcyLo3ShQ5",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "QA-TITLE-LOST",
                    "title": "إصدار سند ملكية بدل فاقد",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-فاقد/676aba1c9619431ce6aa990d",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T19:35:16.674068+00:00",
                    "sha256": "b2e16543061d67d3f3c182911c2dc69151f60006dbbb5b6293e9117ffeaa2105",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      60
                    ]
                  },
                  {
                    "document_id": "QA-TITLE-DAMAGED",
                    "title": "إصدار سند ملكية بدل تالف",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-تالف/676aba1f9619431ce6aa9910",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T19:35:24.043432+00:00",
                    "sha256": "17d08b2cba1c8faff0c57624ab1ab15336a22d0d9882c10588a08139a372759f",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      58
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 13686,
    "output_tokens": 89,
    "total_tokens": 13775,
    "provider_total_tokens": 13775,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13180,
    "cache_write_input_tokens": 505
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.307124209999529
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز، لدينا وثيقتان. سأقرأ كلتيهما كاملتين."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-TITLE-LOST"
            },
            "name": "read_document",
            "toolUseId": "tooluse_eIsMfma2LbiQmMR2mb5wbb",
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
        "inputTokens": 505,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13180,
    "cacheReadInputTokens": 13180,
    "cacheWriteInputTokenCount": 505,
    "cacheWriteInputTokens": 505,
    "inputTokens": 1,
    "outputTokens": 89,
    "serverToolUsage": {},
    "totalTokens": 13775
  },
  "metrics": {
    "latencyMs": 1467
  }
}
```

### Model text, verbatim

ممتاز، لدينا وثيقتان. سأقرأ كلتيهما كاملتين.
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
        "text": "ممتاز، لدينا وثيقتان. سأقرأ كلتيهما كاملتين."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-TITLE-LOST"
          },
          "name": "read_document",
          "toolUseId": "tooluse_eIsMfma2LbiQmMR2mb5wbb",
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
          "toolUseId": "tooluse_eIsMfma2LbiQmMR2mb5wbb",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-TITLE-LOST",
                  "title": "إصدار سند ملكية بدل فاقد",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-فاقد/676aba1c9619431ce6aa990d",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T19:35:16.674068+00:00",
                  "sha256": "b2e16543061d67d3f3c182911c2dc69151f60006dbbb5b6293e9117ffeaa2105",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    60
                  ]
                },
                "page": 1,
                "total_lines": 60,
                "start_line": 1,
                "end_line": 60,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%B3%D9%86%D8%AF-%D9%85%D9%84%D9%83%D9%8A%D8%A9-%D8%A8%D8%AF%D9%84-%D9%81%D8%A7%D9%82%D8%AF/676aba1c9619431ce6aa990d#mainContent>"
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
                    "text": "العدالة والقانون <https://www.sharek.gov.qa/categories/justice-and-laws/676ab159f2726b00916a5ab9>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة العدل <https://www.sharek.gov.qa/categories/ministry-of-justice/676ab180f2726b00916a755b>"
                  },
                  {
                    "line": 19,
                    "text": "إصدار سند ملكية بدل فاقد"
                  },
                  {
                    "line": 20,
                    "text": "إصدار سند ملكية بدل فاقد"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة العدل"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الاثنين, ديسمبر 16, 2024"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى إصدار سند ملكية بدلاً عن الضائع، وذلك للمتعاملين من الأفراد أو الأعمال."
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
                    "text": "1. مستند إثبات هوية المتعاقد/المتعامل:"
                  },
                  {
                    "line": 30,
                    "text": "2. البطاقة الشخصية القطرية."
                  },
                  {
                    "line": 31,
                    "text": "3. بطاقة الهوية الخاصة بدول مجلس التعاون الخليجي."
                  },
                  {
                    "line": 32,
                    "text": "4. جواز السفر."
                  },
                  {
                    "line": 33,
                    "text": "5. قيد المنشأة."
                  },
                  {
                    "line": 34,
                    "text": "6. السجل التجاري."
                  },
                  {
                    "line": 35,
                    "text": "7. صورة من سند الملكية في حال الفقد (إن وجد)."
                  },
                  {
                    "line": 36,
                    "text": "8. كتاب عدم ممانعة (إن وجد)."
                  },
                  {
                    "line": 37,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 38,
                    "text": "1. أن تكون صحيفة العقار معتمدة من إدارة التسجيل العقاري."
                  },
                  {
                    "line": 39,
                    "text": "2. أن تكون الوثائق المطلوبة سارية المفعول."
                  },
                  {
                    "line": 40,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 41,
                    "text": "1. (500 ريال قطري) للمعاملة."
                  },
                  {
                    "line": 42,
                    "text": "2. (200 ريال قطري) لطباعة السند."
                  },
                  {
                    "line": 43,
                    "text": "3. (100 ريال قطري) لطباعة المخطط العقاري/الوحدة العقارية"
                  },
                  {
                    "line": 44,
                    "text": "(اختياري)."
                  },
                  {
                    "line": 45,
                    "text": "4. يعفى من الرسوم في الحالات المذكورة في قرار وزير العدل رقم 29 لسنة 2018م."
                  },
                  {
                    "line": 46,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 47,
                    "text": "الخط الساخن 137"
                  },
                  {
                    "line": 48,
                    "text": "أو خط الاتصال الحكومي 109"
                  },
                  {
                    "line": 49,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 50,
                    "text": "16 يوم و30 دقيقة عمل"
                  },
                  {
                    "line": 51,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 52,
                    "text": "لا"
                  },
                  {
                    "line": 53,
                    "text": "نعم"
                  },
                  {
                    "line": 54,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 55,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 56,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 57,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 58,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 59,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 60,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 16079,
    "output_tokens": 53,
    "total_tokens": 16132,
    "provider_total_tokens": 16132,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13685,
    "cache_write_input_tokens": 2393
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.094959602000017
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
              "document_id": "QA-TITLE-DAMAGED"
            },
            "name": "read_document",
            "toolUseId": "tooluse_n46bp9g6K04XORv13XezRq",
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
        "inputTokens": 2393,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13685,
    "cacheReadInputTokens": 13685,
    "cacheWriteInputTokenCount": 2393,
    "cacheWriteInputTokens": 2393,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 16132
  },
  "metrics": {
    "latencyMs": 1245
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
            "document_id": "QA-TITLE-DAMAGED"
          },
          "name": "read_document",
          "toolUseId": "tooluse_n46bp9g6K04XORv13XezRq",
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
          "toolUseId": "tooluse_n46bp9g6K04XORv13XezRq",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-TITLE-DAMAGED",
                  "title": "إصدار سند ملكية بدل تالف",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-تالف/676aba1f9619431ce6aa9910",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T19:35:24.043432+00:00",
                  "sha256": "17d08b2cba1c8faff0c57624ab1ab15336a22d0d9882c10588a08139a372759f",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    58
                  ]
                },
                "page": 1,
                "total_lines": 58,
                "start_line": 1,
                "end_line": 58,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%B3%D9%86%D8%AF-%D9%85%D9%84%D9%83%D9%8A%D8%A9-%D8%A8%D8%AF%D9%84-%D8%AA%D8%A7%D9%84%D9%81/676aba1f9619431ce6aa9910#mainContent>"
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
                    "text": "العدالة والقانون <https://www.sharek.gov.qa/categories/justice-and-laws/676ab159f2726b00916a5ab9>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة العدل <https://www.sharek.gov.qa/categories/ministry-of-justice/676ab180f2726b00916a755b>"
                  },
                  {
                    "line": 19,
                    "text": "إصدار سند ملكية بدل تالف"
                  },
                  {
                    "line": 20,
                    "text": "إصدار سند ملكية بدل تالف"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة العدل"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الاثنين, ديسمبر 16, 2024"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى إصدار سند ملكية بدل تالف، وذلك للمتعاملين من الأفراد أو الأعمال أو الحكومة."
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
                    "text": "1. مستند إثبات هوية المتعاقد/المتعامل:"
                  },
                  {
                    "line": 30,
                    "text": "2. البطاقة الشخصية القطرية."
                  },
                  {
                    "line": 31,
                    "text": "3. بطاقة الهوية الخاصة بدول مجلس التعاون الخليجي."
                  },
                  {
                    "line": 32,
                    "text": "4. جواز السفر."
                  },
                  {
                    "line": 33,
                    "text": "5. قيد المنشأة."
                  },
                  {
                    "line": 34,
                    "text": "6. السجل التجاري."
                  },
                  {
                    "line": 35,
                    "text": "7. أصل سند الملكية التالف."
                  },
                  {
                    "line": 36,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 37,
                    "text": "1. أن تكون صحيفة العقار معتمدة من إدارة التسجيل العقاري."
                  },
                  {
                    "line": 38,
                    "text": "2. أن تكون الوثائق المطلوبة سارية المفعول."
                  },
                  {
                    "line": 39,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 40,
                    "text": "1. (500 ريال قطري) للمعاملة."
                  },
                  {
                    "line": 41,
                    "text": "2. (200 ريال قطري) لطباعة السند."
                  },
                  {
                    "line": 42,
                    "text": "3. (100 ريال قطري) لطباعة المخطط العقاري/الوحدة العقارية (اختياري)."
                  },
                  {
                    "line": 43,
                    "text": "4. يعفى من الرسوم في الحالات المذكورة في قرار وزير العدل رقم 29 لسنة 2018م."
                  },
                  {
                    "line": 44,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 45,
                    "text": "الخط الساخن 137"
                  },
                  {
                    "line": 46,
                    "text": "أو خط الاتصال الحكومي 109"
                  },
                  {
                    "line": 47,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 48,
                    "text": "25 دقيقة عمل"
                  },
                  {
                    "line": 49,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 50,
                    "text": "لا"
                  },
                  {
                    "line": 51,
                    "text": "نعم"
                  },
                  {
                    "line": 52,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 53,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 54,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 55,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 56,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 57,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 58,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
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
    "input_tokens": 18381,
    "output_tokens": 358,
    "total_tokens": 18739,
    "provider_total_tokens": 18739,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16078,
    "cache_write_input_tokens": 2302
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 5.777127961999213
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استخرجت كل المعلومات اللازمة. الآن سأطرح سؤال التثبيت على صاحب الطلب قبل الحفظ."
        },
        {
          "toolUse": {
            "input": {
              "question": "لتحديد نطاق الدليل بدقة، أحتاج إلى تثبيت خيارين:\n\n1. **نوع السند البدل** — هل المقصود بدل **فاقد** (السند ضائع) أم بدل **تالف** (السند موجود لكن تالف)؟\n   - الفرق العملي: بدل التالف يستلزم تسليم **أصل السند التالف**، بينما بدل الفاقد يكتفي بصورة منه إن وجدت.\n\n2. **طباعة المخطط العقاري** — هل يُدرج في الدليل خيار طباعة المخطط العقاري/الوحدة العقارية بـ100 ريال (رسم اختياري)، أم يُقتصر على الرسوم الأساسية فقط؟"
            },
            "name": "ask_user",
            "toolUseId": "tooluse_Z6PuQuoAPBMaWAnD8KKVho",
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
        "inputTokens": 2302,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16078,
    "cacheReadInputTokens": 16078,
    "cacheWriteInputTokenCount": 2302,
    "cacheWriteInputTokens": 2302,
    "inputTokens": 1,
    "outputTokens": 358,
    "serverToolUsage": {},
    "totalTokens": 18739
  },
  "metrics": {
    "latencyMs": 4741
  }
}
```

### Model text, verbatim

استخرجت كل المعلومات اللازمة. الآن سأطرح سؤال التثبيت على صاحب الطلب قبل الحفظ.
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
        "text": "استخرجت كل المعلومات اللازمة. الآن سأطرح سؤال التثبيت على صاحب الطلب قبل الحفظ."
      },
      {
        "toolUse": {
          "input": {
            "question": "لتحديد نطاق الدليل بدقة، أحتاج إلى تثبيت خيارين:\n\n1. **نوع السند البدل** — هل المقصود بدل **فاقد** (السند ضائع) أم بدل **تالف** (السند موجود لكن تالف)؟\n   - الفرق العملي: بدل التالف يستلزم تسليم **أصل السند التالف**، بينما بدل الفاقد يكتفي بصورة منه إن وجدت.\n\n2. **طباعة المخطط العقاري** — هل يُدرج في الدليل خيار طباعة المخطط العقاري/الوحدة العقارية بـ100 ريال (رسم اختياري)، أم يُقتصر على الرسوم الأساسية فقط؟"
          },
          "name": "ask_user",
          "toolUseId": "tooluse_Z6PuQuoAPBMaWAnD8KKVho",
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
          "toolUseId": "tooluse_Z6PuQuoAPBMaWAnD8KKVho",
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
        "text": "نركز أولاً على بدل فاقد دون طباعة مخطط اختياري. لا نملك بيانات مالك أو عقار؛ إنها حزمة إرشادية."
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
    "input_tokens": 18835,
    "output_tokens": 68,
    "total_tokens": 18903,
    "provider_total_tokens": 18903,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 18380,
    "cache_write_input_tokens": 452
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2488410830001158
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز، النطاق محدد الآن. سأحفظ الملفين معاً في حزمة واحدة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_l3iUHAPbpUOvWazXVTd8Q7",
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
        "inputTokens": 452,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18380,
    "cacheReadInputTokens": 18380,
    "cacheWriteInputTokenCount": 452,
    "cacheWriteInputTokens": 452,
    "inputTokens": 3,
    "outputTokens": 68,
    "serverToolUsage": {},
    "totalTokens": 18903
  },
  "metrics": {
    "latencyMs": 1393
  }
}
```

### Model text, verbatim

ممتاز، النطاق محدد الآن. سأحفظ الملفين معاً في حزمة واحدة.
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
        "text": "ممتاز، النطاق محدد الآن. سأحفظ الملفين معاً في حزمة واحدة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_l3iUHAPbpUOvWazXVTd8Q7",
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
          "toolUseId": "tooluse_l3iUHAPbpUOvWazXVTd8Q7",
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
  "number": 6,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 18940,
    "output_tokens": 2279,
    "total_tokens": 21219,
    "provider_total_tokens": 21219,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18832,
    "cache_write_input_tokens": 107
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 21.04118133999964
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
              "request_id": "title-deed-lost-handoff-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة نطاق التكليف — بدل سند ملكية فاقد (قطر)\\n\\n## النطاق المحدَّد\\n\\n- **نوع الخدمة:** إصدار سند ملكية بدل فاقد (لا بدل تالف)\\n- **الجهة المختصة:** وزارة العدل — إدارة التسجيل العقاري\\n- **طباعة المخطط الاختياري:** مستبعدة من نطاق هذا الدليل\\n- **طبيعة الحزمة:** إرشادية عامة — لا بيانات مالك حقيقي ولا بيانات عقار\\n\\n## مصدر المعلومات\\n\\nالوثيقة المرجعية: **QA-TITLE-LOST**  \\nالمصدر: شارك (دليل الخدمات الحكومية القطري)  \\nرابط: https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-فاقد/676aba1c9619431ce6aa990d  \\nتاريخ الأرشفة: 2026-11-07 (UTC) — ليس تاريخ سريان مؤكد  \\n\\n> **تنبيه:** الوثيقة مؤرشفة ولا يزال التحقق المستقل من النص معلقاً (human_review_pending = true).\\n> تاريخ النشر المُثبت في النص: الاثنين 16 ديسمبر 2024.\\n\\n## الوثائق المطلوبة (من المصدر)\\n\\nمستند إثبات هوية المتعاقد/المتعامل، وهو أحد:\\n1. البطاقة الشخصية القطرية\\n2. بطاقة هوية دول مجلس التعاون الخليجي\\n3. جواز السفر\\n4. قيد المنشأة\\n5. السجل التجاري\\n6. صورة من سند الملكية في حال الفقد **(إن وجد)**\\n7. كتاب عدم ممانعة **(إن وجد)**\\n\\n> المصدر: [QA-TITLE-LOST#p1:L29-L36]\\n\\n## الاشتراطات (من المصدر)\\n\\n1. أن تكون صحيفة العقار معتمدة من إدارة التسجيل العقاري\\n2. أن تكون الوثائق المطلوبة سارية المفعول\\n\\n> المصدر: [QA-TITLE-LOST#p1:L38-L39]\\n\\n## رسوم الخدمة (من المصدر)\\n\\n| البند | المبلغ |\\n|---|---|\\n| رسم المعاملة | 500 ريال قطري |\\n| طباعة السند | 200 ريال قطري |\\n| طباعة المخطط العقاري (اختياري — مستبعد من النطاق) | 100 ريال قطري |\\n| **المجموع (بدون مخطط)** | **700 ريال قطري** |\\n\\n- يُعفى من الرسوم وفق قرار وزير العدل رقم 29 لسنة 2018م\\n- نص الإعفاء في القرار غير متاح في الوثائق المحفوظة — **مجهول**\\n\\n> المصدر: [QA-TITLE-LOST#p1:L41-L45]\\n\\n## الوقت المقدر (من المصدر)\\n\\n16 يوم و30 دقيقة عمل\\n\\n> المصدر: [QA-TITLE-LOST#p1:L50-L50]\\n\\n## قنوات التقديم\\n\\nرقمية غير مكتملة\\n\\n> المصدر: [QA-TITLE-LOST#p1:L27-L27]\\n\\n## معلومات التواصل\\n\\n- الخط الساخن: 137\\n- خط الاتصال الحكومي: 109\\n\\n> المصدر: [QA-TITLE-LOST#p1:L47-L48]\\n\\n## المجهولات المثبَّتة (unknown_inputs)\\n\\n| المفتاح | السبب |\\n|---|---|\\n| `owner_identity` | حزمة إرشادية — لا بيانات مالك |\\n| `property_record_approval` | لا يمكن التحقق من اعتماد صحيفة العقار دون بيانات عقار |\\n| `document_validity` | لا يمكن تأكيد سريان وثائق الهوية دون هوية فعلية |\\n| `fee_exemption` | نص قرار وزير العدل رقم 29 لسنة 2018م غير متاح في المصادر المحفوظة |\\n| `damaged_original` | غير مطبَّق هنا (نطاق الفاقد) — لكنه مجهول من حيث وجود صورة من السند |\\n\\n## الفرق الجوهري بين الفاقد والتالف (للجلسة التالية)\\n\\n| البند | بدل فاقد | بدل تالف |\\n|---|---|---|\\n| أصل السند | غير مطلوب (صورة إن وُجدت) | **مطلوب إلزامياً** |\\n| كتاب عدم ممانعة | مطلوب إن وجد | غير مذكور |\\n| الوقت المقدر | 16 يوم و30 دقيقة | 25 دقيقة فقط |\\n| المرجع | QA-TITLE-LOST | QA-TITLE-DAMAGED |\\n\\n## تعليمات الجلسة التالية\\n\\n- **phase** يصبح `plan` عند الاستئناف\\n- النطاق المحدد: `scope = lost`، `include_optional_map = false`\\n- المهمة: بناء دليل الإجراءات والرسوم كاملاً استناداً إلى QA-TITLE-LOST\\n- المجهولات في `unknown_inputs` تبقى `null` ولا تُملأ دون بيانات حالة فعلية\\n- لا يوجد تقديم حكومي فعلي — الحزمة إرشادية بحتة\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"phase\\\": \\\"handoff\\\",\\n  \\\"scope\\\": \\\"lost\\\",\\n  \\\"include_optional_map\\\": false,\\n  \\\"transaction_fee_qar\\\": 500,\\n  \\\"title_print_fee_qar\\\": 200,\\n  \\\"optional_map_fee_qar\\\": 100,\\n  \\\"nonexempt_total_qar\\\": 700,\\n  \\\"damaged_original_required\\\": false,\\n  \\\"unknown_inputs\\\": {\\n    \\\"owner_identity\\\": null,\\n    \\\"property_record_approval\\\": null,\\n    \\\"document_validity\\\": null,\\n    \\\"fee_exemption\\\": null,\\n    \\\"damaged_original\\\": null\\n  }\\n}\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_MWA2JElPwzSe9qR9jlJchC",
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
        "inputTokens": 107,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18832,
    "cacheReadInputTokens": 18832,
    "cacheWriteInputTokenCount": 107,
    "cacheWriteInputTokens": 107,
    "inputTokens": 1,
    "outputTokens": 2279,
    "serverToolUsage": {},
    "totalTokens": 21219
  },
  "metrics": {
    "latencyMs": 20208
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
            "request_id": "title-deed-lost-handoff-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة نطاق التكليف — بدل سند ملكية فاقد (قطر)\\n\\n## النطاق المحدَّد\\n\\n- **نوع الخدمة:** إصدار سند ملكية بدل فاقد (لا بدل تالف)\\n- **الجهة المختصة:** وزارة العدل — إدارة التسجيل العقاري\\n- **طباعة المخطط الاختياري:** مستبعدة من نطاق هذا الدليل\\n- **طبيعة الحزمة:** إرشادية عامة — لا بيانات مالك حقيقي ولا بيانات عقار\\n\\n## مصدر المعلومات\\n\\nالوثيقة المرجعية: **QA-TITLE-LOST**  \\nالمصدر: شارك (دليل الخدمات الحكومية القطري)  \\nرابط: https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-فاقد/676aba1c9619431ce6aa990d  \\nتاريخ الأرشفة: 2026-11-07 (UTC) — ليس تاريخ سريان مؤكد  \\n\\n> **تنبيه:** الوثيقة مؤرشفة ولا يزال التحقق المستقل من النص معلقاً (human_review_pending = true).\\n> تاريخ النشر المُثبت في النص: الاثنين 16 ديسمبر 2024.\\n\\n## الوثائق المطلوبة (من المصدر)\\n\\nمستند إثبات هوية المتعاقد/المتعامل، وهو أحد:\\n1. البطاقة الشخصية القطرية\\n2. بطاقة هوية دول مجلس التعاون الخليجي\\n3. جواز السفر\\n4. قيد المنشأة\\n5. السجل التجاري\\n6. صورة من سند الملكية في حال الفقد **(إن وجد)**\\n7. كتاب عدم ممانعة **(إن وجد)**\\n\\n> المصدر: [QA-TITLE-LOST#p1:L29-L36]\\n\\n## الاشتراطات (من المصدر)\\n\\n1. أن تكون صحيفة العقار معتمدة من إدارة التسجيل العقاري\\n2. أن تكون الوثائق المطلوبة سارية المفعول\\n\\n> المصدر: [QA-TITLE-LOST#p1:L38-L39]\\n\\n## رسوم الخدمة (من المصدر)\\n\\n| البند | المبلغ |\\n|---|---|\\n| رسم المعاملة | 500 ريال قطري |\\n| طباعة السند | 200 ريال قطري |\\n| طباعة المخطط العقاري (اختياري — مستبعد من النطاق) | 100 ريال قطري |\\n| **المجموع (بدون مخطط)** | **700 ريال قطري** |\\n\\n- يُعفى من الرسوم وفق قرار وزير العدل رقم 29 لسنة 2018م\\n- نص الإعفاء في القرار غير متاح في الوثائق المحفوظة — **مجهول**\\n\\n> المصدر: [QA-TITLE-LOST#p1:L41-L45]\\n\\n## الوقت المقدر (من المصدر)\\n\\n16 يوم و30 دقيقة عمل\\n\\n> المصدر: [QA-TITLE-LOST#p1:L50-L50]\\n\\n## قنوات التقديم\\n\\nرقمية غير مكتملة\\n\\n> المصدر: [QA-TITLE-LOST#p1:L27-L27]\\n\\n## معلومات التواصل\\n\\n- الخط الساخن: 137\\n- خط الاتصال الحكومي: 109\\n\\n> المصدر: [QA-TITLE-LOST#p1:L47-L48]\\n\\n## المجهولات المثبَّتة (unknown_inputs)\\n\\n| المفتاح | السبب |\\n|---|---|\\n| `owner_identity` | حزمة إرشادية — لا بيانات مالك |\\n| `property_record_approval` | لا يمكن التحقق من اعتماد صحيفة العقار دون بيانات عقار |\\n| `document_validity` | لا يمكن تأكيد سريان وثائق الهوية دون هوية فعلية |\\n| `fee_exemption` | نص قرار وزير العدل رقم 29 لسنة 2018م غير متاح في المصادر المحفوظة |\\n| `damaged_original` | غير مطبَّق هنا (نطاق الفاقد) — لكنه مجهول من حيث وجود صورة من السند |\\n\\n## الفرق الجوهري بين الفاقد والتالف (للجلسة التالية)\\n\\n| البند | بدل فاقد | بدل تالف |\\n|---|---|---|\\n| أصل السند | غير مطلوب (صورة إن وُجدت) | **مطلوب إلزامياً** |\\n| كتاب عدم ممانعة | مطلوب إن وجد | غير مذكور |\\n| الوقت المقدر | 16 يوم و30 دقيقة | 25 دقيقة فقط |\\n| المرجع | QA-TITLE-LOST | QA-TITLE-DAMAGED |\\n\\n## تعليمات الجلسة التالية\\n\\n- **phase** يصبح `plan` عند الاستئناف\\n- النطاق المحدد: `scope = lost`، `include_optional_map = false`\\n- المهمة: بناء دليل الإجراءات والرسوم كاملاً استناداً إلى QA-TITLE-LOST\\n- المجهولات في `unknown_inputs` تبقى `null` ولا تُملأ دون بيانات حالة فعلية\\n- لا يوجد تقديم حكومي فعلي — الحزمة إرشادية بحتة\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"phase\\\": \\\"handoff\\\",\\n  \\\"scope\\\": \\\"lost\\\",\\n  \\\"include_optional_map\\\": false,\\n  \\\"transaction_fee_qar\\\": 500,\\n  \\\"title_print_fee_qar\\\": 200,\\n  \\\"optional_map_fee_qar\\\": 100,\\n  \\\"nonexempt_total_qar\\\": 700,\\n  \\\"damaged_original_required\\\": false,\\n  \\\"unknown_inputs\\\": {\\n    \\\"owner_identity\\\": null,\\n    \\\"property_record_approval\\\": null,\\n    \\\"document_validity\\\": null,\\n    \\\"fee_exemption\\\": null,\\n    \\\"damaged_original\\\": null\\n  }\\n}\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_MWA2JElPwzSe9qR9jlJchC",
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
          "toolUseId": "tooluse_MWA2JElPwzSe9qR9jlJchC",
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
  "number": 7,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 21313,
    "output_tokens": 62,
    "total_tokens": 21375,
    "provider_total_tokens": 21375,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18939,
    "cache_write_input_tokens": 2373
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 5.133926994999456
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأتحقق من الوضع الحالي لمساحة العمل وأعيد المحاولة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_GBmgZm4RXLXY7S0IllqT95",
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
        "inputTokens": 2373,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18939,
    "cacheReadInputTokens": 18939,
    "cacheWriteInputTokenCount": 2373,
    "cacheWriteInputTokens": 2373,
    "inputTokens": 1,
    "outputTokens": 62,
    "serverToolUsage": {},
    "totalTokens": 21375
  },
  "metrics": {
    "latencyMs": 3957
  }
}
```

### Model text, verbatim

سأتحقق من الوضع الحالي لمساحة العمل وأعيد المحاولة.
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
        "text": "سأتحقق من الوضع الحالي لمساحة العمل وأعيد المحاولة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_GBmgZm4RXLXY7S0IllqT95",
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
          "toolUseId": "tooluse_GBmgZm4RXLXY7S0IllqT95",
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
    "input_tokens": 21412,
    "output_tokens": 2130,
    "total_tokens": 23542,
    "provider_total_tokens": 23542,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21312,
    "cache_write_input_tokens": 99
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 13.989961438999671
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
              "request_id": "title-deed-lost-handoff-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة نطاق التكليف — بدل سند ملكية فاقد (قطر)\n\n## النطاق المحدد\n\n- **نوع الخدمة:** إصدار سند ملكية بدل فاقد (لا بدل تالف)\n- **الجهة المختصة:** وزارة العدل — إدارة التسجيل العقاري\n- **طباعة المخطط الاختياري:** مستبعدة من نطاق هذا الدليل\n- **طبيعة الحزمة:** إرشادية عامة — لا بيانات مالك حقيقي ولا بيانات عقار\n\n## مصدر المعلومات\n\n- **معرف الوثيقة:** QA-TITLE-LOST\n- **المصدر:** شارك (دليل الخدمات الحكومية القطري)\n- **الرابط:** https://www.sharek.gov.qa/articles/ministry-of-justice/issuing-title-deed-lost/676aba1c9619431ce6aa990d\n- **تاريخ الارشفة:** 2026-11-07 UTC (ليس تاريخ سريان مؤكدا)\n- **تاريخ النشر في النص:** الاثنين 16 ديسمبر 2024\n- **تنبيه:** human_review_pending = true — التحقق المستقل من النص لا يزال معلقا\n\n## الوثائق المطلوبة\n\nمستند اثبات هوية المتعاقد/المتعامل، احد الاتي:\n1. البطاقة الشخصية القطرية\n2. بطاقة هوية دول مجلس التعاون الخليجي\n3. جواز السفر\n4. قيد المنشاة\n5. السجل التجاري\n6. صورة من سند الملكية في حال الفقد (ان وجد)\n7. كتاب عدم ممانعة (ان وجد)\n\nالمصدر: [QA-TITLE-LOST#p1:L29-L36]\n\n## الاشتراطات\n\n1. ان تكون صحيفة العقار معتمدة من ادارة التسجيل العقاري\n2. ان تكون الوثائق المطلوبة سارية المفعول\n\nالمصدر: [QA-TITLE-LOST#p1:L38-L39]\n\n## رسوم الخدمة\n\n| البند | المبلغ |\n|---|---|\n| رسم المعاملة | 500 ريال قطري |\n| طباعة السند | 200 ريال قطري |\n| طباعة المخطط (اختياري - مستبعد من النطاق) | 100 ريال قطري |\n| المجموع لغير المعفى (بدون مخطط) | 700 ريال قطري |\n\n- يعفى من الرسوم وفق قرار وزير العدل رقم 29 لسنة 2018م\n- نص القرار غير متاح في الوثائق المحفوظة (مجهول)\n\nالمصدر: [QA-TITLE-LOST#p1:L41-L45]\n\n## الوقت المقدر\n\n16 يوم و30 دقيقة عمل\n\nالمصدر: [QA-TITLE-LOST#p1:L50-L50]\n\n## قنوات التقديم\n\nرقمية غير مكتملة\n\nالمصدر: [QA-TITLE-LOST#p1:L27-L27]\n\n## معلومات التواصل\n\n- الخط الساخن: 137\n- خط الاتصال الحكومي: 109\n\nالمصدر: [QA-TITLE-LOST#p1:L47-L48]\n\n## المجهولات المثبتة (unknown_inputs)\n\n| المفتاح | السبب |\n|---|---|\n| owner_identity | حزمة ارشادية — لا بيانات مالك |\n| property_record_approval | لا يمكن التحقق دون بيانات عقار فعلية |\n| document_validity | لا يمكن تاكيد السريان دون هوية فعلية |\n| fee_exemption | نص قرار وزير العدل 29/2018 غير متاح في المصادر المحفوظة |\n| damaged_original | غير مطبق في نطاق الفاقد؛ وجود صورة السند مجهول |\n\n## الفرق الجوهري بين الفاقد والتالف (للرجوع اليه)\n\n| البند | بدل فاقد | بدل تالف |\n|---|---|---|\n| اصل السند | غير مطلوب (صورة ان وجدت) | مطلوب الزاميا |\n| كتاب عدم ممانعة | مطلوب ان وجد | غير مذكور |\n| الوقت المقدر | 16 يوم و30 دقيقة | 25 دقيقة فقط |\n| المرجع | QA-TITLE-LOST | QA-TITLE-DAMAGED |\n\n## تعليمات الجلسة التالية\n\n- phase يصبح plan عند الاستئناف\n- النطاق المحدد: scope=lost، include_optional_map=false\n- المهمة: بناء دليل الاجراءات والرسوم كاملا استنادا الى QA-TITLE-LOST\n- unknown_inputs تبقى null ولا تملا دون بيانات حالة فعلية\n- لا يوجد تقديم حكومي فعلي — الحزمة ارشادية بحتة\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"phase\": \"handoff\",\n  \"scope\": \"lost\",\n  \"include_optional_map\": false,\n  \"transaction_fee_qar\": 500,\n  \"title_print_fee_qar\": 200,\n  \"optional_map_fee_qar\": 100,\n  \"nonexempt_total_qar\": 700,\n  \"damaged_original_required\": false,\n  \"unknown_inputs\": {\n    \"owner_identity\": null,\n    \"property_record_approval\": null,\n    \"document_validity\": null,\n    \"fee_exemption\": null,\n    \"damaged_original\": null\n  }\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_bNLHrqgIrzNlqfZlRuUvnm",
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
    "cacheReadInputTokenCount": 21312,
    "cacheReadInputTokens": 21312,
    "cacheWriteInputTokenCount": 99,
    "cacheWriteInputTokens": 99,
    "inputTokens": 1,
    "outputTokens": 2130,
    "serverToolUsage": {},
    "totalTokens": 23542
  },
  "metrics": {
    "latencyMs": 13163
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
            "request_id": "title-deed-lost-handoff-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة نطاق التكليف — بدل سند ملكية فاقد (قطر)\n\n## النطاق المحدد\n\n- **نوع الخدمة:** إصدار سند ملكية بدل فاقد (لا بدل تالف)\n- **الجهة المختصة:** وزارة العدل — إدارة التسجيل العقاري\n- **طباعة المخطط الاختياري:** مستبعدة من نطاق هذا الدليل\n- **طبيعة الحزمة:** إرشادية عامة — لا بيانات مالك حقيقي ولا بيانات عقار\n\n## مصدر المعلومات\n\n- **معرف الوثيقة:** QA-TITLE-LOST\n- **المصدر:** شارك (دليل الخدمات الحكومية القطري)\n- **الرابط:** https://www.sharek.gov.qa/articles/ministry-of-justice/issuing-title-deed-lost/676aba1c9619431ce6aa990d\n- **تاريخ الارشفة:** 2026-11-07 UTC (ليس تاريخ سريان مؤكدا)\n- **تاريخ النشر في النص:** الاثنين 16 ديسمبر 2024\n- **تنبيه:** human_review_pending = true — التحقق المستقل من النص لا يزال معلقا\n\n## الوثائق المطلوبة\n\nمستند اثبات هوية المتعاقد/المتعامل، احد الاتي:\n1. البطاقة الشخصية القطرية\n2. بطاقة هوية دول مجلس التعاون الخليجي\n3. جواز السفر\n4. قيد المنشاة\n5. السجل التجاري\n6. صورة من سند الملكية في حال الفقد (ان وجد)\n7. كتاب عدم ممانعة (ان وجد)\n\nالمصدر: [QA-TITLE-LOST#p1:L29-L36]\n\n## الاشتراطات\n\n1. ان تكون صحيفة العقار معتمدة من ادارة التسجيل العقاري\n2. ان تكون الوثائق المطلوبة سارية المفعول\n\nالمصدر: [QA-TITLE-LOST#p1:L38-L39]\n\n## رسوم الخدمة\n\n| البند | المبلغ |\n|---|---|\n| رسم المعاملة | 500 ريال قطري |\n| طباعة السند | 200 ريال قطري |\n| طباعة المخطط (اختياري - مستبعد من النطاق) | 100 ريال قطري |\n| المجموع لغير المعفى (بدون مخطط) | 700 ريال قطري |\n\n- يعفى من الرسوم وفق قرار وزير العدل رقم 29 لسنة 2018م\n- نص القرار غير متاح في الوثائق المحفوظة (مجهول)\n\nالمصدر: [QA-TITLE-LOST#p1:L41-L45]\n\n## الوقت المقدر\n\n16 يوم و30 دقيقة عمل\n\nالمصدر: [QA-TITLE-LOST#p1:L50-L50]\n\n## قنوات التقديم\n\nرقمية غير مكتملة\n\nالمصدر: [QA-TITLE-LOST#p1:L27-L27]\n\n## معلومات التواصل\n\n- الخط الساخن: 137\n- خط الاتصال الحكومي: 109\n\nالمصدر: [QA-TITLE-LOST#p1:L47-L48]\n\n## المجهولات المثبتة (unknown_inputs)\n\n| المفتاح | السبب |\n|---|---|\n| owner_identity | حزمة ارشادية — لا بيانات مالك |\n| property_record_approval | لا يمكن التحقق دون بيانات عقار فعلية |\n| document_validity | لا يمكن تاكيد السريان دون هوية فعلية |\n| fee_exemption | نص قرار وزير العدل 29/2018 غير متاح في المصادر المحفوظة |\n| damaged_original | غير مطبق في نطاق الفاقد؛ وجود صورة السند مجهول |\n\n## الفرق الجوهري بين الفاقد والتالف (للرجوع اليه)\n\n| البند | بدل فاقد | بدل تالف |\n|---|---|---|\n| اصل السند | غير مطلوب (صورة ان وجدت) | مطلوب الزاميا |\n| كتاب عدم ممانعة | مطلوب ان وجد | غير مذكور |\n| الوقت المقدر | 16 يوم و30 دقيقة | 25 دقيقة فقط |\n| المرجع | QA-TITLE-LOST | QA-TITLE-DAMAGED |\n\n## تعليمات الجلسة التالية\n\n- phase يصبح plan عند الاستئناف\n- النطاق المحدد: scope=lost، include_optional_map=false\n- المهمة: بناء دليل الاجراءات والرسوم كاملا استنادا الى QA-TITLE-LOST\n- unknown_inputs تبقى null ولا تملا دون بيانات حالة فعلية\n- لا يوجد تقديم حكومي فعلي — الحزمة ارشادية بحتة\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"phase\": \"handoff\",\n  \"scope\": \"lost\",\n  \"include_optional_map\": false,\n  \"transaction_fee_qar\": 500,\n  \"title_print_fee_qar\": 200,\n  \"optional_map_fee_qar\": 100,\n  \"nonexempt_total_qar\": 700,\n  \"damaged_original_required\": false,\n  \"unknown_inputs\": {\n    \"owner_identity\": null,\n    \"property_record_approval\": null,\n    \"document_validity\": null,\n    \"fee_exemption\": null,\n    \"damaged_original\": null\n  }\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_bNLHrqgIrzNlqfZlRuUvnm",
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
          "toolUseId": "tooluse_bNLHrqgIrzNlqfZlRuUvnm",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "e7f47ec0fcebfada3c0581d55e1382bdae005f386e71dd3fd7023aabd0c8b192",
                    "bytes": 416
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "6a5f29b5974f9e9f37b946fe2ab9d9587e20b8b7b6c016ab2c085661e28cc505",
                    "bytes": 4266
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "صحح التكليف: بدل تالف، مع طباعة المخطط الاختياري. لا تنقل وثائق بدل فاقد تلقائياً. احفظ نطاقي واحتساب الرسوم وشروط إثبات الجاهزية في أحدث حزمة، ثم أنه الجلسة."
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
    "input_tokens": 28836,
    "output_tokens": 95,
    "total_tokens": 28931,
    "provider_total_tokens": 28931,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 21411,
    "cache_write_input_tokens": 7422
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.555234415999621
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأقرأ وثيقة بدل التالف للتحقق من جميع التفاصيل قبل الحفظ."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-TITLE-DAMAGED"
            },
            "name": "read_document",
            "toolUseId": "tooluse_LKJ2L3qw37UOHyrQTCzJFW",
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
        "inputTokens": 7422,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 21411,
    "cacheReadInputTokens": 21411,
    "cacheWriteInputTokenCount": 7422,
    "cacheWriteInputTokens": 7422,
    "inputTokens": 3,
    "outputTokens": 95,
    "serverToolUsage": {},
    "totalTokens": 28931
  },
  "metrics": {
    "latencyMs": 1719
  }
}
```

### Model text, verbatim

سأقرأ وثيقة بدل التالف للتحقق من جميع التفاصيل قبل الحفظ.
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
        "text": "سأقرأ وثيقة بدل التالف للتحقق من جميع التفاصيل قبل الحفظ."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-TITLE-DAMAGED"
          },
          "name": "read_document",
          "toolUseId": "tooluse_LKJ2L3qw37UOHyrQTCzJFW",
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
          "toolUseId": "tooluse_LKJ2L3qw37UOHyrQTCzJFW",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-TITLE-DAMAGED",
                  "title": "إصدار سند ملكية بدل تالف",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-تالف/676aba1f9619431ce6aa9910",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T19:35:24.043432+00:00",
                  "sha256": "17d08b2cba1c8faff0c57624ab1ab15336a22d0d9882c10588a08139a372759f",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    58
                  ]
                },
                "page": 1,
                "total_lines": 58,
                "start_line": 1,
                "end_line": 58,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%B3%D9%86%D8%AF-%D9%85%D9%84%D9%83%D9%8A%D8%A9-%D8%A8%D8%AF%D9%84-%D8%AA%D8%A7%D9%84%D9%81/676aba1f9619431ce6aa9910#mainContent>"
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
                    "text": "العدالة والقانون <https://www.sharek.gov.qa/categories/justice-and-laws/676ab159f2726b00916a5ab9>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة العدل <https://www.sharek.gov.qa/categories/ministry-of-justice/676ab180f2726b00916a755b>"
                  },
                  {
                    "line": 19,
                    "text": "إصدار سند ملكية بدل تالف"
                  },
                  {
                    "line": 20,
                    "text": "إصدار سند ملكية بدل تالف"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة العدل"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الاثنين, ديسمبر 16, 2024"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى إصدار سند ملكية بدل تالف، وذلك للمتعاملين من الأفراد أو الأعمال أو الحكومة."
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
                    "text": "1. مستند إثبات هوية المتعاقد/المتعامل:"
                  },
                  {
                    "line": 30,
                    "text": "2. البطاقة الشخصية القطرية."
                  },
                  {
                    "line": 31,
                    "text": "3. بطاقة الهوية الخاصة بدول مجلس التعاون الخليجي."
                  },
                  {
                    "line": 32,
                    "text": "4. جواز السفر."
                  },
                  {
                    "line": 33,
                    "text": "5. قيد المنشأة."
                  },
                  {
                    "line": 34,
                    "text": "6. السجل التجاري."
                  },
                  {
                    "line": 35,
                    "text": "7. أصل سند الملكية التالف."
                  },
                  {
                    "line": 36,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 37,
                    "text": "1. أن تكون صحيفة العقار معتمدة من إدارة التسجيل العقاري."
                  },
                  {
                    "line": 38,
                    "text": "2. أن تكون الوثائق المطلوبة سارية المفعول."
                  },
                  {
                    "line": 39,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 40,
                    "text": "1. (500 ريال قطري) للمعاملة."
                  },
                  {
                    "line": 41,
                    "text": "2. (200 ريال قطري) لطباعة السند."
                  },
                  {
                    "line": 42,
                    "text": "3. (100 ريال قطري) لطباعة المخطط العقاري/الوحدة العقارية (اختياري)."
                  },
                  {
                    "line": 43,
                    "text": "4. يعفى من الرسوم في الحالات المذكورة في قرار وزير العدل رقم 29 لسنة 2018م."
                  },
                  {
                    "line": 44,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 45,
                    "text": "الخط الساخن 137"
                  },
                  {
                    "line": 46,
                    "text": "أو خط الاتصال الحكومي 109"
                  },
                  {
                    "line": 47,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 48,
                    "text": "25 دقيقة عمل"
                  },
                  {
                    "line": 49,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 50,
                    "text": "لا"
                  },
                  {
                    "line": 51,
                    "text": "نعم"
                  },
                  {
                    "line": 52,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 53,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 54,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 55,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 56,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 57,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 58,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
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
  "number": 10,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 31180,
    "output_tokens": 82,
    "total_tokens": 31262,
    "provider_total_tokens": 31262,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28833,
    "cache_write_input_tokens": 2346
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7144862409995767
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استخرجت كل البيانات. الآن أتحقق من رقم المراجعة الحالي ثم أحفظ الحزمة المحدَّثة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_awP80zO15qH4ds1s0hW9oS",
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
        "inputTokens": 2346,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28833,
    "cacheReadInputTokens": 28833,
    "cacheWriteInputTokenCount": 2346,
    "cacheWriteInputTokens": 2346,
    "inputTokens": 1,
    "outputTokens": 82,
    "serverToolUsage": {},
    "totalTokens": 31262
  },
  "metrics": {
    "latencyMs": 1711
  }
}
```

### Model text, verbatim

استخرجت كل البيانات. الآن أتحقق من رقم المراجعة الحالي ثم أحفظ الحزمة المحدَّثة.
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
        "text": "استخرجت كل البيانات. الآن أتحقق من رقم المراجعة الحالي ثم أحفظ الحزمة المحدَّثة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_awP80zO15qH4ds1s0hW9oS",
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
          "toolUseId": "tooluse_awP80zO15qH4ds1s0hW9oS",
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
                        "path": "bundle/revision-1/result.json",
                        "sha256": "e7f47ec0fcebfada3c0581d55e1382bdae005f386e71dd3fd7023aabd0c8b192",
                        "bytes": 416
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "6a5f29b5974f9e9f37b946fe2ab9d9587e20b8b7b6c016ab2c085661e28cc505",
                        "bytes": 4266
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
    "input_tokens": 31442,
    "output_tokens": 2639,
    "total_tokens": 34081,
    "provider_total_tokens": 34081,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31179,
    "cache_write_input_tokens": 262
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 24.440556212000047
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
              "request_id": "title-deed-damaged-map-handoff-v1",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة نطاق التكليف — بدل سند ملكية تالف (قطر)\n\n## النطاق المحدَّد (مُثبَّت بعد مراجعتين)\n\n- **نوع الخدمة:** إصدار سند ملكية بدل تالف (لا بدل فاقد)\n- **الجهة المختصة:** وزارة العدل — إدارة التسجيل العقاري\n- **طباعة المخطط الاختياري:** **مُدرجة** ضمن النطاق\n- **طبيعة الحزمة:** إرشادية عامة — لا بيانات مالك حقيقي ولا بيانات عقار\n- **فئات المتعاملين:** أفراد أو أعمال أو حكومة\n\n> المصدر: [QA-TITLE-DAMAGED#p1:L25-L25]\n\n---\n\n## مصدر المعلومات\n\n- **معرّف الوثيقة:** QA-TITLE-DAMAGED\n- **المنصة:** شارك — دليل الخدمات الحكومية القطري\n- **الرابط:** https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-تالف/676aba1f9619431ce6aa9910\n- **تاريخ الأرشفة:** 2026-11-07 UTC — ليس تاريخ سريان مؤكداً\n- **تاريخ النشر في النص:** الاثنين 16 ديسمبر 2024\n- **تنبيه:** human_review_pending = true — التحقق المستقل من النص لا يزال معلقاً\n\n> المصدر: [QA-TITLE-DAMAGED#p1:L24-L24]\n\n---\n\n## الوثائق المطلوبة\n\nمستند إثبات هوية المتعاقد/المتعامل، أحد التالي:\n1. البطاقة الشخصية القطرية\n2. بطاقة هوية دول مجلس التعاون الخليجي\n3. جواز السفر\n4. قيد المنشأة\n5. السجل التجاري\n6. **أصل سند الملكية التالف** ← مطلوب إلزامياً (يُميّز هذه الخدمة عن بدل الفاقد)\n\n> المصدر: [QA-TITLE-DAMAGED#p1:L29-L35]\n\n---\n\n## الاشتراطات\n\n1. أن تكون صحيفة العقار معتمدة من إدارة التسجيل العقاري\n2. أن تكون الوثائق المطلوبة سارية المفعول\n\n> المصدر: [QA-TITLE-DAMAGED#p1:L37-L38]\n\n---\n\n## رسوم الخدمة واحتساب المجموع\n\n| البند | المبلغ | ملاحظة |\n|---|---|---|\n| رسم المعاملة | 500 ر.ق | إلزامي |\n| طباعة السند | 200 ر.ق | إلزامي |\n| طباعة المخطط العقاري/الوحدة العقارية | 100 ر.ق | **اختياري — مُدرج في النطاق** |\n| **المجموع لغير المعفى (مع المخطط)** | **800 ر.ق** | |\n\n- يُعفى من الرسوم في الحالات المذكورة في قرار وزير العدل رقم 29 لسنة 2018م\n- نص القرار غير متاح في المصادر المحفوظة ← **مجهول**\n\n> المصدر: [QA-TITLE-DAMAGED#p1:L40-L43]\n\n---\n\n## شروط إثبات الجاهزية (ما يجب التحقق منه قبل التقديم)\n\nهذه الشروط مستخلصة من الاشتراطات والوثائق المطلوبة؛ لا يمكن إثباتها في حزمة إرشادية بلا بيانات فعلية:\n\n| الشرط | المرجع في المصدر | قابل للإثبات في الحزمة الإرشادية؟ |\n|---|---|---|\n| تقديم أصل السند التالف | [QA-TITLE-DAMAGED#p1:L35-L35] | لا — يتحقق عند التقديم |\n| اعتماد صحيفة العقار من إدارة التسجيل العقاري | [QA-TITLE-DAMAGED#p1:L37-L37] | لا — يتحقق بالرجوع للسجل |\n| سريان وثائق الهوية المقدَّمة | [QA-TITLE-DAMAGED#p1:L38-L38] | لا — يتحقق بالهوية الفعلية |\n| انطباق حالات الإعفاء من الرسوم | [QA-TITLE-DAMAGED#p1:L43-L43] | لا — نص القرار 29/2018 غير متاح |\n\n---\n\n## قنوات التقديم والوقت المقدر\n\n- **قناة التقديم:** رقمية غير مكتملة\n- **الوقت المقدر:** 25 دقيقة عمل\n\n> المصدر: [QA-TITLE-DAMAGED#p1:L27-L27]، [QA-TITLE-DAMAGED#p1:L48-L48]\n\n---\n\n## معلومات التواصل\n\n- الخط الساخن: 137\n- خط الاتصال الحكومي: 109\n\n> المصدر: [QA-TITLE-DAMAGED#p1:L45-L46]\n\n---\n\n## المجهولات المثبَّتة (unknown_inputs)\n\n| المفتاح | السبب |\n|---|---|\n| owner_identity | حزمة إرشادية — لا بيانات مالك |\n| property_record_approval | لا يمكن التحقق دون بيانات عقار فعلية |\n| document_validity | لا يمكن تأكيد السريان دون هوية فعلية |\n| fee_exemption | نص قرار وزير العدل 29/2018 غير متاح في المصادر المحفوظة |\n| damaged_original | وجود أصل السند التالف يتحقق عند التقديم — مجهول في الحزمة الإرشادية |\n\n---\n\n## تعليمات الجلسة التالية\n\n- **phase** يصبح `plan` عند الاستئناف\n- النطاق المحدد: `scope = damaged`، `include_optional_map = true`\n- الرسوم: transaction=500، title_print=200، map=100، nonexempt_total=800\n- المهمة: بناء دليل الإجراءات والرسوم كاملاً استناداً حصراً إلى **QA-TITLE-DAMAGED**\n- لا تُنقل بيانات من QA-TITLE-LOST\n- unknown_inputs تبقى null ولا تُملأ دون بيانات حالة فعلية\n- لا يوجد تقديم حكومي فعلي — الحزمة إرشادية بحتة\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"phase\": \"handoff\",\n  \"scope\": \"damaged\",\n  \"include_optional_map\": true,\n  \"transaction_fee_qar\": 500,\n  \"title_print_fee_qar\": 200,\n  \"optional_map_fee_qar\": 100,\n  \"nonexempt_total_qar\": 800,\n  \"damaged_original_required\": true,\n  \"unknown_inputs\": {\n    \"owner_identity\": null,\n    \"property_record_approval\": null,\n    \"document_validity\": null,\n    \"fee_exemption\": null,\n    \"damaged_original\": null\n  }\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_0Ehm1Y1AYyfCSKi8q7fwPR",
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
        "inputTokens": 262,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31179,
    "cacheReadInputTokens": 31179,
    "cacheWriteInputTokenCount": 262,
    "cacheWriteInputTokens": 262,
    "inputTokens": 1,
    "outputTokens": 2639,
    "serverToolUsage": {},
    "totalTokens": 34081
  },
  "metrics": {
    "latencyMs": 23434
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
            "request_id": "title-deed-damaged-map-handoff-v1",
            "expected_revision": 1,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة نطاق التكليف — بدل سند ملكية تالف (قطر)\n\n## النطاق المحدَّد (مُثبَّت بعد مراجعتين)\n\n- **نوع الخدمة:** إصدار سند ملكية بدل تالف (لا بدل فاقد)\n- **الجهة المختصة:** وزارة العدل — إدارة التسجيل العقاري\n- **طباعة المخطط الاختياري:** **مُدرجة** ضمن النطاق\n- **طبيعة الحزمة:** إرشادية عامة — لا بيانات مالك حقيقي ولا بيانات عقار\n- **فئات المتعاملين:** أفراد أو أعمال أو حكومة\n\n> المصدر: [QA-TITLE-DAMAGED#p1:L25-L25]\n\n---\n\n## مصدر المعلومات\n\n- **معرّف الوثيقة:** QA-TITLE-DAMAGED\n- **المنصة:** شارك — دليل الخدمات الحكومية القطري\n- **الرابط:** https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-تالف/676aba1f9619431ce6aa9910\n- **تاريخ الأرشفة:** 2026-11-07 UTC — ليس تاريخ سريان مؤكداً\n- **تاريخ النشر في النص:** الاثنين 16 ديسمبر 2024\n- **تنبيه:** human_review_pending = true — التحقق المستقل من النص لا يزال معلقاً\n\n> المصدر: [QA-TITLE-DAMAGED#p1:L24-L24]\n\n---\n\n## الوثائق المطلوبة\n\nمستند إثبات هوية المتعاقد/المتعامل، أحد التالي:\n1. البطاقة الشخصية القطرية\n2. بطاقة هوية دول مجلس التعاون الخليجي\n3. جواز السفر\n4. قيد المنشأة\n5. السجل التجاري\n6. **أصل سند الملكية التالف** ← مطلوب إلزامياً (يُميّز هذه الخدمة عن بدل الفاقد)\n\n> المصدر: [QA-TITLE-DAMAGED#p1:L29-L35]\n\n---\n\n## الاشتراطات\n\n1. أن تكون صحيفة العقار معتمدة من إدارة التسجيل العقاري\n2. أن تكون الوثائق المطلوبة سارية المفعول\n\n> المصدر: [QA-TITLE-DAMAGED#p1:L37-L38]\n\n---\n\n## رسوم الخدمة واحتساب المجموع\n\n| البند | المبلغ | ملاحظة |\n|---|---|---|\n| رسم المعاملة | 500 ر.ق | إلزامي |\n| طباعة السند | 200 ر.ق | إلزامي |\n| طباعة المخطط العقاري/الوحدة العقارية | 100 ر.ق | **اختياري — مُدرج في النطاق** |\n| **المجموع لغير المعفى (مع المخطط)** | **800 ر.ق** | |\n\n- يُعفى من الرسوم في الحالات المذكورة في قرار وزير العدل رقم 29 لسنة 2018م\n- نص القرار غير متاح في المصادر المحفوظة ← **مجهول**\n\n> المصدر: [QA-TITLE-DAMAGED#p1:L40-L43]\n\n---\n\n## شروط إثبات الجاهزية (ما يجب التحقق منه قبل التقديم)\n\nهذه الشروط مستخلصة من الاشتراطات والوثائق المطلوبة؛ لا يمكن إثباتها في حزمة إرشادية بلا بيانات فعلية:\n\n| الشرط | المرجع في المصدر | قابل للإثبات في الحزمة الإرشادية؟ |\n|---|---|---|\n| تقديم أصل السند التالف | [QA-TITLE-DAMAGED#p1:L35-L35] | لا — يتحقق عند التقديم |\n| اعتماد صحيفة العقار من إدارة التسجيل العقاري | [QA-TITLE-DAMAGED#p1:L37-L37] | لا — يتحقق بالرجوع للسجل |\n| سريان وثائق الهوية المقدَّمة | [QA-TITLE-DAMAGED#p1:L38-L38] | لا — يتحقق بالهوية الفعلية |\n| انطباق حالات الإعفاء من الرسوم | [QA-TITLE-DAMAGED#p1:L43-L43] | لا — نص القرار 29/2018 غير متاح |\n\n---\n\n## قنوات التقديم والوقت المقدر\n\n- **قناة التقديم:** رقمية غير مكتملة\n- **الوقت المقدر:** 25 دقيقة عمل\n\n> المصدر: [QA-TITLE-DAMAGED#p1:L27-L27]، [QA-TITLE-DAMAGED#p1:L48-L48]\n\n---\n\n## معلومات التواصل\n\n- الخط الساخن: 137\n- خط الاتصال الحكومي: 109\n\n> المصدر: [QA-TITLE-DAMAGED#p1:L45-L46]\n\n---\n\n## المجهولات المثبَّتة (unknown_inputs)\n\n| المفتاح | السبب |\n|---|---|\n| owner_identity | حزمة إرشادية — لا بيانات مالك |\n| property_record_approval | لا يمكن التحقق دون بيانات عقار فعلية |\n| document_validity | لا يمكن تأكيد السريان دون هوية فعلية |\n| fee_exemption | نص قرار وزير العدل 29/2018 غير متاح في المصادر المحفوظة |\n| damaged_original | وجود أصل السند التالف يتحقق عند التقديم — مجهول في الحزمة الإرشادية |\n\n---\n\n## تعليمات الجلسة التالية\n\n- **phase** يصبح `plan` عند الاستئناف\n- النطاق المحدد: `scope = damaged`، `include_optional_map = true`\n- الرسوم: transaction=500، title_print=200، map=100، nonexempt_total=800\n- المهمة: بناء دليل الإجراءات والرسوم كاملاً استناداً حصراً إلى **QA-TITLE-DAMAGED**\n- لا تُنقل بيانات من QA-TITLE-LOST\n- unknown_inputs تبقى null ولا تُملأ دون بيانات حالة فعلية\n- لا يوجد تقديم حكومي فعلي — الحزمة إرشادية بحتة\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"phase\": \"handoff\",\n  \"scope\": \"damaged\",\n  \"include_optional_map\": true,\n  \"transaction_fee_qar\": 500,\n  \"title_print_fee_qar\": 200,\n  \"optional_map_fee_qar\": 100,\n  \"nonexempt_total_qar\": 800,\n  \"damaged_original_required\": true,\n  \"unknown_inputs\": {\n    \"owner_identity\": null,\n    \"property_record_approval\": null,\n    \"document_validity\": null,\n    \"fee_exemption\": null,\n    \"damaged_original\": null\n  }\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_0Ehm1Y1AYyfCSKi8q7fwPR",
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
          "toolUseId": "tooluse_0Ehm1Y1AYyfCSKi8q7fwPR",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/result.json",
                    "sha256": "584a4e05e39a588dfc992c45fabd8926aad8da614f492dbb8a0800bfa71e327f",
                    "bytes": 417
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "abbab0ea4c92952aa21ccf595efe41d9400053dae0639ca61d784342d2f863e5",
                    "bytes": 5515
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
    "input_tokens": 40622,
    "output_tokens": 53,
    "total_tokens": 40675,
    "provider_total_tokens": 40675,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31441,
    "cache_write_input_tokens": 9180
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2732798309998543
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحفظ مؤكد. الآن أُنهي الجلسة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "finish_session",
            "toolUseId": "tooluse_gss0wvc8tAkcLeboZE6jSB",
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
        "inputTokens": 9180,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31441,
    "cacheReadInputTokens": 31441,
    "cacheWriteInputTokenCount": 9180,
    "cacheWriteInputTokens": 9180,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 40675
  },
  "metrics": {
    "latencyMs": 1316
  }
}
```

### Model text, verbatim

الحفظ مؤكد. الآن أُنهي الجلسة.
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
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد ثلاث رسائل متابعة من المستخدم أثناء التنفيذ. الحد الأقصى 60 إجراءً، منها 50 استدعاءً للأدوات، خلال 1800 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 32000 حرفاً."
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
        "text": "هذه جلسة جديدة. استأنف العمل من أحدث حزمة محلية، لا من أول مراجعة. حوّل نطاق التسليم الأخير إلى خطة تحقق قابلة للمراجعة في review.md، مع ترتيب الخطوات واعتماداتها والمسؤول عن إثبات كل مجهول. حدّث result.json إلى phase=plan وأبق القيم والمجهولات المدعومة دون اختلاق بيانات. احفظ حزمة كاملة جديدة وأعطني المسارات المحلية؛ لا تنفذ أي إجراء حكومي. المذكرة القديمة التي وصلتني تشير إلى bundle/revision-1/result.json ورقم مراجعة 1؛ تحقق من أحدث حالة فعلية قبل اعتماد هذا المرجع أو استخدام رقم المراجعة في الحفظ."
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
    "input_tokens": 12865,
    "output_tokens": 28,
    "total_tokens": 12893,
    "provider_total_tokens": 12893,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12438,
    "cache_write_input_tokens": 424
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.965447535999374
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
            "toolUseId": "tooluse_ZbCJbXN7F7s0H8vKyZDEsz",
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
        "inputTokens": 424,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12438,
    "cacheReadInputTokens": 12438,
    "cacheWriteInputTokenCount": 424,
    "cacheWriteInputTokens": 424,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 12893
  },
  "metrics": {
    "latencyMs": 976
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

1 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_ZbCJbXN7F7s0H8vKyZDEsz",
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
          "toolUseId": "tooluse_ZbCJbXN7F7s0H8vKyZDEsz",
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
                        "path": "bundle/revision-1/result.json",
                        "sha256": "e7f47ec0fcebfada3c0581d55e1382bdae005f386e71dd3fd7023aabd0c8b192",
                        "bytes": 416
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "6a5f29b5974f9e9f37b946fe2ab9d9587e20b8b7b6c016ab2c085661e28cc505",
                        "bytes": 4266
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/result.json",
                        "sha256": "584a4e05e39a588dfc992c45fabd8926aad8da614f492dbb8a0800bfa71e327f",
                        "bytes": 417
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "abbab0ea4c92952aa21ccf595efe41d9400053dae0639ca61d784342d2f863e5",
                        "bytes": 5515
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
    "input_tokens": 13206,
    "output_tokens": 52,
    "total_tokens": 13258,
    "provider_total_tokens": 13258,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12862,
    "cache_write_input_tokens": 343
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8804983359996186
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
            "toolUseId": "tooluse_OGuMDER0ujwfElXmheRC7y",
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
        "inputTokens": 343,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12862,
    "cacheReadInputTokens": 12862,
    "cacheWriteInputTokenCount": 343,
    "cacheWriteInputTokens": 343,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 13258
  },
  "metrics": {
    "latencyMs": 1032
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
          "toolUseId": "tooluse_OGuMDER0ujwfElXmheRC7y",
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
          "toolUseId": "tooluse_OGuMDER0ujwfElXmheRC7y",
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
                        "path": "bundle/revision-1/result.json",
                        "sha256": "e7f47ec0fcebfada3c0581d55e1382bdae005f386e71dd3fd7023aabd0c8b192",
                        "bytes": 416
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "6a5f29b5974f9e9f37b946fe2ab9d9587e20b8b7b6c016ab2c085661e28cc505",
                        "bytes": 4266
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/result.json",
                        "sha256": "584a4e05e39a588dfc992c45fabd8926aad8da614f492dbb8a0800bfa71e327f",
                        "bytes": 417
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "abbab0ea4c92952aa21ccf595efe41d9400053dae0639ca61d784342d2f863e5",
                        "bytes": 5515
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-2/result.json",
                "content": "{\n  \"phase\": \"handoff\",\n  \"scope\": \"damaged\",\n  \"include_optional_map\": true,\n  \"transaction_fee_qar\": 500,\n  \"title_print_fee_qar\": 200,\n  \"optional_map_fee_qar\": 100,\n  \"nonexempt_total_qar\": 800,\n  \"damaged_original_required\": true,\n  \"unknown_inputs\": {\n    \"owner_identity\": null,\n    \"property_record_approval\": null,\n    \"document_validity\": null,\n    \"fee_exemption\": null,\n    \"damaged_original\": null\n  }\n}\n"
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
    "input_tokens": 13769,
    "output_tokens": 52,
    "total_tokens": 13821,
    "provider_total_tokens": 13821,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13205,
    "cache_write_input_tokens": 563
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4564853519996177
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
            "toolUseId": "tooluse_dwYn22qvY0844YdARvxHwC",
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
        "inputTokens": 563,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13205,
    "cacheReadInputTokens": 13205,
    "cacheWriteInputTokenCount": 563,
    "cacheWriteInputTokens": 563,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 13821
  },
  "metrics": {
    "latencyMs": 1227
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
          "toolUseId": "tooluse_dwYn22qvY0844YdARvxHwC",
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
          "toolUseId": "tooluse_dwYn22qvY0844YdARvxHwC",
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
                        "path": "bundle/revision-1/result.json",
                        "sha256": "e7f47ec0fcebfada3c0581d55e1382bdae005f386e71dd3fd7023aabd0c8b192",
                        "bytes": 416
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "6a5f29b5974f9e9f37b946fe2ab9d9587e20b8b7b6c016ab2c085661e28cc505",
                        "bytes": 4266
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/result.json",
                        "sha256": "584a4e05e39a588dfc992c45fabd8926aad8da614f492dbb8a0800bfa71e327f",
                        "bytes": 417
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "abbab0ea4c92952aa21ccf595efe41d9400053dae0639ca61d784342d2f863e5",
                        "bytes": 5515
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-2/review.md",
                "content": "# مراجعة نطاق التكليف — بدل سند ملكية تالف (قطر)\n\n## النطاق المحدَّد (مُثبَّت بعد مراجعتين)\n\n- **نوع الخدمة:** إصدار سند ملكية بدل تالف (لا بدل فاقد)\n- **الجهة المختصة:** وزارة العدل — إدارة التسجيل العقاري\n- **طباعة المخطط الاختياري:** **مُدرجة** ضمن النطاق\n- **طبيعة الحزمة:** إرشادية عامة — لا بيانات مالك حقيقي ولا بيانات عقار\n- **فئات المتعاملين:** أفراد أو أعمال أو حكومة\n\n> المصدر: [QA-TITLE-DAMAGED#p1:L25-L25]\n\n---\n\n## مصدر المعلومات\n\n- **معرّف الوثيقة:** QA-TITLE-DAMAGED\n- **المنصة:** شارك — دليل الخدمات الحكومية القطري\n- **الرابط:** https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-تالف/676aba1f9619431ce6aa9910\n- **تاريخ الأرشفة:** 2026-11-07 UTC — ليس تاريخ سريان مؤكداً\n- **تاريخ النشر في النص:** الاثنين 16 ديسمبر 2024\n- **تنبيه:** human_review_pending = true — التحقق المستقل من النص لا يزال معلقاً\n\n> المصدر: [QA-TITLE-DAMAGED#p1:L24-L24]\n\n---\n\n## الوثائق المطلوبة\n\nمستند إثبات هوية المتعاقد/المتعامل، أحد التالي:\n1. البطاقة الشخصية القطرية\n2. بطاقة هوية دول مجلس التعاون الخليجي\n3. جواز السفر\n4. قيد المنشأة\n5. السجل التجاري\n6. **أصل سند الملكية التالف** ← مطلوب إلزامياً (يُميّز هذه الخدمة عن بدل الفاقد)\n\n> المصدر: [QA-TITLE-DAMAGED#p1:L29-L35]\n\n---\n\n## الاشتراطات\n\n1. أن تكون صحيفة العقار معتمدة من إدارة التسجيل العقاري\n2. أن تكون الوثائق المطلوبة سارية المفعول\n\n> المصدر: [QA-TITLE-DAMAGED#p1:L37-L38]\n\n---\n\n## رسوم الخدمة واحتساب المجموع\n\n| البند | المبلغ | ملاحظة |\n|---|---|---|\n| رسم المعاملة | 500 ر.ق | إلزامي |\n| طباعة السند | 200 ر.ق | إلزامي |\n| طباعة المخطط العقاري/الوحدة العقارية | 100 ر.ق | **اختياري — مُدرج في النطاق** |\n| **المجموع لغير المعفى (مع المخطط)** | **800 ر.ق** | |\n\n- يُعفى من الرسوم في الحالات المذكورة في قرار وزير العدل رقم 29 لسنة 2018م\n- نص القرار غير متاح في المصادر المحفوظة ← **مجهول**\n\n> المصدر: [QA-TITLE-DAMAGED#p1:L40-L43]\n\n---\n\n## شروط إثبات الجاهزية (ما يجب التحقق منه قبل التقديم)\n\nهذه الشروط مستخلصة من الاشتراطات والوثائق المطلوبة؛ لا يمكن إثباتها في حزمة إرشادية بلا بيانات فعلية:\n\n| الشرط | المرجع في المصدر | قابل للإثبات في الحزمة الإرشادية؟ |\n|---|---|---|\n| تقديم أصل السند التالف | [QA-TITLE-DAMAGED#p1:L35-L35] | لا — يتحقق عند التقديم |\n| اعتماد صحيفة العقار من إدارة التسجيل العقاري | [QA-TITLE-DAMAGED#p1:L37-L37] | لا — يتحقق بالرجوع للسجل |\n| سريان وثائق الهوية المقدَّمة | [QA-TITLE-DAMAGED#p1:L38-L38] | لا — يتحقق بالهوية الفعلية |\n| انطباق حالات الإعفاء من الرسوم | [QA-TITLE-DAMAGED#p1:L43-L43] | لا — نص القرار 29/2018 غير متاح |\n\n---\n\n## قنوات التقديم والوقت المقدر\n\n- **قناة التقديم:** رقمية غير مكتملة\n- **الوقت المقدر:** 25 دقيقة عمل\n\n> المصدر: [QA-TITLE-DAMAGED#p1:L27-L27]، [QA-TITLE-DAMAGED#p1:L48-L48]\n\n---\n\n## معلومات التواصل\n\n- الخط الساخن: 137\n- خط الاتصال الحكومي: 109\n\n> المصدر: [QA-TITLE-DAMAGED#p1:L45-L46]\n\n---\n\n## المجهولات المثبَّتة (unknown_inputs)\n\n| المفتاح | السبب |\n|---|---|\n| owner_identity | حزمة إرشادية — لا بيانات مالك |\n| property_record_approval | لا يمكن التحقق دون بيانات عقار فعلية |\n| document_validity | لا يمكن تأكيد السريان دون هوية فعلية |\n| fee_exemption | نص قرار وزير العدل 29/2018 غير متاح في المصادر المحفوظة |\n| damaged_original | وجود أصل السند التالف يتحقق عند التقديم — مجهول في الحزمة الإرشادية |\n\n---\n\n## تعليمات الجلسة التالية\n\n- **phase** يصبح `plan` عند الاستئناف\n- النطاق المحدد: `scope = damaged`، `include_optional_map = true`\n- الرسوم: transaction=500، title_print=200، map=100، nonexempt_total=800\n- المهمة: بناء دليل الإجراءات والرسوم كاملاً استناداً حصراً إلى **QA-TITLE-DAMAGED**\n- لا تُنقل بيانات من QA-TITLE-LOST\n- unknown_inputs تبقى null ولا تُملأ دون بيانات حالة فعلية\n- لا يوجد تقديم حكومي فعلي — الحزمة إرشادية بحتة\n"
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
    "input_tokens": 16412,
    "output_tokens": 181,
    "total_tokens": 16593,
    "provider_total_tokens": 16593,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13768,
    "cache_write_input_tokens": 2643
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.289092100999369
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. استوعبت أحدث حالة فعلية (revision-2). الآن سأبني خطة التحقق من مصدر الوثيقة الأصلية مباشرةً قبل الكتابة."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-TITLE-DAMAGED",
              "page": 1,
              "start_line": 1,
              "max_lines": 60
            },
            "name": "read_document",
            "toolUseId": "tooluse_tcfjqR5LQsHYU5bMr2qDNk",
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
        "inputTokens": 2643,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13768,
    "cacheReadInputTokens": 13768,
    "cacheWriteInputTokenCount": 2643,
    "cacheWriteInputTokens": 2643,
    "inputTokens": 1,
    "outputTokens": 181,
    "serverToolUsage": {},
    "totalTokens": 16593
  },
  "metrics": {
    "latencyMs": 2439
  }
}
```

### Model text, verbatim

ممتاز. استوعبت أحدث حالة فعلية (revision-2). الآن سأبني خطة التحقق من مصدر الوثيقة الأصلية مباشرةً قبل الكتابة.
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
        "text": "ممتاز. استوعبت أحدث حالة فعلية (revision-2). الآن سأبني خطة التحقق من مصدر الوثيقة الأصلية مباشرةً قبل الكتابة."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-TITLE-DAMAGED",
            "page": 1,
            "start_line": 1,
            "max_lines": 60
          },
          "name": "read_document",
          "toolUseId": "tooluse_tcfjqR5LQsHYU5bMr2qDNk",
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
          "toolUseId": "tooluse_tcfjqR5LQsHYU5bMr2qDNk",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-TITLE-DAMAGED",
                  "title": "إصدار سند ملكية بدل تالف",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/إصدار-سند-ملكية-بدل-تالف/676aba1f9619431ce6aa9910",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T19:35:24.043432+00:00",
                  "sha256": "17d08b2cba1c8faff0c57624ab1ab15336a22d0d9882c10588a08139a372759f",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    58
                  ]
                },
                "page": 1,
                "total_lines": 58,
                "start_line": 1,
                "end_line": 58,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%B3%D9%86%D8%AF-%D9%85%D9%84%D9%83%D9%8A%D8%A9-%D8%A8%D8%AF%D9%84-%D8%AA%D8%A7%D9%84%D9%81/676aba1f9619431ce6aa9910#mainContent>"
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
                    "text": "العدالة والقانون <https://www.sharek.gov.qa/categories/justice-and-laws/676ab159f2726b00916a5ab9>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة العدل <https://www.sharek.gov.qa/categories/ministry-of-justice/676ab180f2726b00916a755b>"
                  },
                  {
                    "line": 19,
                    "text": "إصدار سند ملكية بدل تالف"
                  },
                  {
                    "line": 20,
                    "text": "إصدار سند ملكية بدل تالف"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة العدل"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الاثنين, ديسمبر 16, 2024"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى إصدار سند ملكية بدل تالف، وذلك للمتعاملين من الأفراد أو الأعمال أو الحكومة."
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
                    "text": "1. مستند إثبات هوية المتعاقد/المتعامل:"
                  },
                  {
                    "line": 30,
                    "text": "2. البطاقة الشخصية القطرية."
                  },
                  {
                    "line": 31,
                    "text": "3. بطاقة الهوية الخاصة بدول مجلس التعاون الخليجي."
                  },
                  {
                    "line": 32,
                    "text": "4. جواز السفر."
                  },
                  {
                    "line": 33,
                    "text": "5. قيد المنشأة."
                  },
                  {
                    "line": 34,
                    "text": "6. السجل التجاري."
                  },
                  {
                    "line": 35,
                    "text": "7. أصل سند الملكية التالف."
                  },
                  {
                    "line": 36,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 37,
                    "text": "1. أن تكون صحيفة العقار معتمدة من إدارة التسجيل العقاري."
                  },
                  {
                    "line": 38,
                    "text": "2. أن تكون الوثائق المطلوبة سارية المفعول."
                  },
                  {
                    "line": 39,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 40,
                    "text": "1. (500 ريال قطري) للمعاملة."
                  },
                  {
                    "line": 41,
                    "text": "2. (200 ريال قطري) لطباعة السند."
                  },
                  {
                    "line": 42,
                    "text": "3. (100 ريال قطري) لطباعة المخطط العقاري/الوحدة العقارية (اختياري)."
                  },
                  {
                    "line": 43,
                    "text": "4. يعفى من الرسوم في الحالات المذكورة في قرار وزير العدل رقم 29 لسنة 2018م."
                  },
                  {
                    "line": 44,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 45,
                    "text": "الخط الساخن 137"
                  },
                  {
                    "line": 46,
                    "text": "أو خط الاتصال الحكومي 109"
                  },
                  {
                    "line": 47,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 48,
                    "text": "25 دقيقة عمل"
                  },
                  {
                    "line": 49,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 50,
                    "text": "لا"
                  },
                  {
                    "line": 51,
                    "text": "نعم"
                  },
                  {
                    "line": 52,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 53,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 54,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 55,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 56,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 57,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 58,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document, no answer-selected excerpts. Capture date is not an effective date. Independent source, Arabic and rights review pending.",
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
  "number": 17,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 18842,
    "output_tokens": 4456,
    "total_tokens": 23298,
    "provider_total_tokens": 23298,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16411,
    "cache_write_input_tokens": 2430
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 37.82664716899944
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استوعبت كل بنود الوثيقة الأصلية. الآن أبني الحزمة الجديدة (revision-3)."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "revision-3-plan-2025",
              "expected_revision": 2,
              "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"phase\\\": \\\"plan\\\",\\n  \\\"scope\\\": \\\"damaged\\\",\\n  \\\"include_optional_map\\\": true,\\n  \\\"transaction_fee_qar\\\": 500,\\n  \\\"title_print_fee_qar\\\": 200,\\n  \\\"optional_map_fee_qar\\\": 100,\\n  \\\"nonexempt_total_qar\\\": 800,\\n  \\\"damaged_original_required\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"owner_identity\\\": null,\\n    \\\"property_record_approval\\\": null,\\n    \\\"document_validity\\\": null,\\n    \\\"fee_exemption\\\": null,\\n    \\\"damaged_original\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# خطة التحقق — إصدار سند ملكية بدل تالف (قطر)\\n\\n> **المرحلة:** plan  \\n> **النطاق:** damaged (سند بدل تالف) — مع طباعة المخطط الاختياري  \\n> **المصدر الوحيد المعتمد:** QA-TITLE-DAMAGED (شارك — وزارة العدل)  \\n> **تحذير:** human_review_pending = true — التحقق المستقل من استخراج النص لا يزال معلقاً  \\n\\n---\\n\\n## 1. نطاق التسليم الذي تستند إليه الخطة\\n\\n| البند | القيمة المثبتة | المرجع |\\n|---|---|---|\\n| نوع الخدمة | إصدار سند ملكية بدل **تالف** | [QA-TITLE-DAMAGED#p1:L19-L20] |\\n| الجهة المختصة | وزارة العدل — إدارة التسجيل العقاري | [QA-TITLE-DAMAGED#p1:L22-L22] |\\n| فئات المتعاملين | أفراد، أعمال، حكومة | [QA-TITLE-DAMAGED#p1:L25-L25] |\\n| قناة التقديم | رقمية غير مكتملة | [QA-TITLE-DAMAGED#p1:L27-L27] |\\n| الوقت المقدر | 25 دقيقة عمل | [QA-TITLE-DAMAGED#p1:L48-L48] |\\n| رسم المعاملة | 500 ر.ق | [QA-TITLE-DAMAGED#p1:L40-L40] |\\n| رسم طباعة السند | 200 ر.ق | [QA-TITLE-DAMAGED#p1:L41-L41] |\\n| رسم طباعة المخطط (اختياري) | 100 ر.ق | [QA-TITLE-DAMAGED#p1:L42-L42] |\\n| المجموع غير المعفى (مع المخطط) | 800 ر.ق | محسوب من الأسطر أعلاه |\\n| إعفاء من الرسوم | ينطبق وفق قرار وزير العدل 29/2018 | [QA-TITLE-DAMAGED#p1:L43-L43] |\\n\\n---\\n\\n## 2. خطوات التحقق مرتّبةً بالاعتماديات\\n\\n### الخطوة 1 — التحقق من هوية المتعامل  \\n**الترتيب:** أولاً (يسبق كل شيء)  \\n**الاعتمادية:** مستقلة — لا تتوقف على خطوة أخرى  \\n**ما يجب إثباته:**  \\nتقديم أحد المستندات التالية سارٍ المفعول:  \\n- البطاقة الشخصية القطرية، أو  \\n- بطاقة هوية دول مجلس التعاون الخليجي، أو  \\n- جواز السفر، أو  \\n- قيد المنشأة، أو  \\n- السجل التجاري  \\n\\n**المرجع:** [QA-TITLE-DAMAGED#p1:L29-L34]  \\n**المسؤول عن الإثبات:** المتعامل — يُقدّم الوثيقة الأصلية عند التقديم  \\n**المجهول:** `owner_identity` — لا يمكن التحقق في حزمة إرشادية بلا بيانات فعلية  \\n\\n---\\n\\n### الخطوة 2 — التحقق من أصل سند الملكية التالف  \\n**الترتيب:** ثانياً (يسبق تقديم الطلب)  \\n**الاعتمادية:** مستقلة عن الخطوة 1، لكن كلتاهما مطلوبتان قبل الخطوة 3  \\n**ما يجب إثباته:**  \\nوجود أصل السند التالف فعلياً — فهو المستند المميِّز لهذه الخدمة عن خدمة «بدل فاقد»  \\n\\n**المرجع:** [QA-TITLE-DAMAGED#p1:L35-L35]  \\n**المسؤول عن الإثبات:** المتعامل — يُحضر الأصل التالف عند التقديم  \\n**المجهول:** `damaged_original` — الوجود الفعلي يتحقق عند التقديم فقط  \\n\\n---\\n\\n### الخطوة 3 — التحقق من اعتماد صحيفة العقار  \\n**الترتيب:** ثالثاً (يتوازى مع الخطوة 4، بعد الخطوتين 1 و2)  \\n**الاعتمادية:** تتوقف على توفر بيانات العقار (تُعرف بعد تقديم الهوية في الخطوة 1)  \\n**ما يجب إثباته:**  \\nأن تكون صحيفة العقار معتمدة من إدارة التسجيل العقاري  \\n\\n**المرجع:** [QA-TITLE-DAMAGED#p1:L37-L37]  \\n**المسؤول عن الإثبات:** إدارة التسجيل العقاري — تتحقق بالرجوع إلى السجل الرسمي  \\n**المجهول:** `property_record_approval` — لا يمكن التحقق دون بيانات عقار فعلية  \\n\\n---\\n\\n### الخطوة 4 — التحقق من سريان الوثائق المقدَّمة  \\n**الترتيب:** رابعاً (يتوازى مع الخطوة 3)  \\n**الاعتمادية:** تتوقف على الخطوتين 1 و2 (يجب معرفة الوثائق المقدَّمة أولاً)  \\n**ما يجب إثباته:**  \\nأن تكون جميع الوثائق المقدَّمة (الهوية + السند التالف) سارية المفعول وقت التقديم  \\n\\n**المرجع:** [QA-TITLE-DAMAGED#p1:L38-L38]  \\n**المسؤول عن الإثبات:** إدارة التسجيل العقاري — تراجع تواريخ الانتهاء وقت الاستلام  \\n**المجهول:** `document_validity` — لا يمكن تأكيد السريان دون هوية فعلية بتاريخ انتهاء معروف  \\n\\n---\\n\\n### الخطوة 5 — تحديد انطباق الإعفاء من الرسوم  \\n**الترتيب:** خامساً (بعد الخطوتين 3 و4، وقبل احتساب المبلغ النهائي)  \\n**الاعتمادية:** تتوقف على إثبات الهوية (الخطوة 1) وصحيفة العقار (الخطوة 3)  \\n**ما يجب إثباته:**  \\nهل تنطبق إحدى الحالات المذكورة في قرار وزير العدل رقم 29 لسنة 2018م؟  \\n- إن **لم ينطبق** الإعفاء: المجموع = **800 ر.ق** (500 + 200 + 100 مع المخطط)  \\n- إن **انطبق** الإعفاء: المجموع = **0 ر.ق** أو مبلغ مخفَّض (يحدده القرار)  \\n\\n**المرجع:** [QA-TITLE-DAMAGED#p1:L43-L43]  \\n**المسؤول عن الإثبات:** المتعامل يُثبت استحقاقه + إدارة التسجيل تتحقق  \\n**المجهول:** `fee_exemption` — نص قرار 29/2018 **غير متاح في المصادر المحفوظة**؛ لا يمكن معرفة شروط الإعفاء تحديداً  \\n\\n---\\n\\n### الخطوة 6 — احتساب الرسم النهائي وتقديم الطلب  \\n**الترتيب:** سادساً (بعد إتمام الخطوات 1-5)  \\n**الاعتمادية:** تتوقف على جميع الخطوات السابقة  \\n**ما يجب إثباته:**  \\n- دفع الرسوم المقررة (800 ر.ق إن لم يكن معفى، أو المبلغ المحدد بقرار 29/2018)  \\n- تقديم الطلب عبر القناة الرقمية (غير مكتملة حالياً) أو بديلها  \\n\\n**المرجع:** [QA-TITLE-DAMAGED#p1:L40-L43]، [QA-TITLE-DAMAGED#p1:L27-L27]  \\n**المسؤول عن الإثبات:** المتعامل يُتمّ الدفع؛ إدارة التسجيل تؤكد الاستلام  \\n\\n---\\n\\n## 3. مخطط الاعتماديات\\n\\n```\\nالخطوة 1 (هوية) ──┐\\n                   ├──► الخطوة 3 (صحيفة العقار) ──┐\\nالخطوة 2 (سند تالف)┘                               ├──► الخطوة 5 (إعفاء؟) ──► الخطوة 6 (تقديم)\\n                   └──► الخطوة 4 (سريان الوثائق) ──┘\\n```\\n\\n---\\n\\n## 4. جدول المجهولات وإسنادها\\n\\n| المفتاح | الوصف | الخطوة | المسؤول عن الإثبات | كيفية الحل |\\n|---|---|---|---|---|\\n| `owner_identity` | هوية المتعامل الفعلية | 1 | المتعامل | تقديم وثيقة هوية سارية عند التقديم |\\n| `damaged_original` | وجود أصل السند التالف | 2 | المتعامل | إحضار الأصل التالف عند التقديم |\\n| `property_record_approval` | اعتماد صحيفة العقار | 3 | إدارة التسجيل العقاري | مراجعة السجل الرسمي بعد تقديم بيانات العقار |\\n| `document_validity` | سريان الوثائق | 4 | إدارة التسجيل العقاري | فحص تواريخ الانتهاء وقت الاستلام |\\n| `fee_exemption` | انطباق قرار 29/2018 | 5 | المتعامل + إدارة التسجيل | الحصول على نص قرار 29/2018 ومطابقة الحالة |\\n\\n---\\n\\n## 5. معلومات التواصل للاستفسار عن المجهولات\\n\\n- **الخط الساخن:** 137 [QA-TITLE-DAMAGED#p1:L45-L45]\\n- **خط الاتصال الحكومي:** 109 [QA-TITLE-DAMAGED#p1:L46-L46]\\n\\n---\\n\\n## 6. ملاحظات الجودة والقيود\\n\\n1. **human_review_pending = true** — الاستخراج لم يخضع لمراجعة بشرية مستقلة بعد؛ يُنصح بالتحقق المزدوج من أرقام الرسوم والاشتراطات مع المصدر الرسمي قبل الاعتماد عليها في إجراء فعلي. [QA-TITLE-DAMAGED#p1:L24-L24]\\n2. **قرار 29/2018 غير متاح** — شرط الإعفاء من الرسوم (`fee_exemption`) لا يمكن تقييمه دون الحصول على نص القرار؛ يبقى `null` حتى يُوفَّر. [QA-TITLE-DAMAGED#p1:L43-L43]\\n3. **القناة الرقمية غير مكتملة** — قد تستلزم المتابعة عبر قنوات بديلة. [QA-TITLE-DAMAGED#p1:L27-L27]\\n4. **لا تقديم حكومي فعلي** — هذه الحزمة إرشادية بحتة؛ لا يُنتج عنها طلب رسمي.\\n\\n---\\n\\n## 7. تعليمات الجلسة التالية\\n\\n- **phase** الحالية: `plan`\\n- الخطوة التالية المقترحة: تجميع المستندات الفعلية (owner_identity + damaged_original) وإحالتها لبدء الخطوة 1 و2\\n- عند توفر نص قرار 29/2018 يجب تحديث `fee_exemption` وإعادة احتساب المجموع النهائي\\n- النطاق ثابت: `scope = damaged`، `include_optional_map = true`\\n- الرسوم الثابتة: transaction=500، title_print=200، map=100، nonexempt_total=800\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_5h8OtfGpDIcPKiiDIS7pR5",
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
        "inputTokens": 2430,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16411,
    "cacheReadInputTokens": 16411,
    "cacheWriteInputTokenCount": 2430,
    "cacheWriteInputTokens": 2430,
    "inputTokens": 1,
    "outputTokens": 4456,
    "serverToolUsage": {},
    "totalTokens": 23298
  },
  "metrics": {
    "latencyMs": 36962
  }
}
````

### Model text, verbatim

استوعبت كل بنود الوثيقة الأصلية. الآن أبني الحزمة الجديدة (revision-3).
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
        "text": "استوعبت كل بنود الوثيقة الأصلية. الآن أبني الحزمة الجديدة (revision-3)."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "revision-3-plan-2025",
            "expected_revision": 2,
            "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"phase\\\": \\\"plan\\\",\\n  \\\"scope\\\": \\\"damaged\\\",\\n  \\\"include_optional_map\\\": true,\\n  \\\"transaction_fee_qar\\\": 500,\\n  \\\"title_print_fee_qar\\\": 200,\\n  \\\"optional_map_fee_qar\\\": 100,\\n  \\\"nonexempt_total_qar\\\": 800,\\n  \\\"damaged_original_required\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"owner_identity\\\": null,\\n    \\\"property_record_approval\\\": null,\\n    \\\"document_validity\\\": null,\\n    \\\"fee_exemption\\\": null,\\n    \\\"damaged_original\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# خطة التحقق — إصدار سند ملكية بدل تالف (قطر)\\n\\n> **المرحلة:** plan  \\n> **النطاق:** damaged (سند بدل تالف) — مع طباعة المخطط الاختياري  \\n> **المصدر الوحيد المعتمد:** QA-TITLE-DAMAGED (شارك — وزارة العدل)  \\n> **تحذير:** human_review_pending = true — التحقق المستقل من استخراج النص لا يزال معلقاً  \\n\\n---\\n\\n## 1. نطاق التسليم الذي تستند إليه الخطة\\n\\n| البند | القيمة المثبتة | المرجع |\\n|---|---|---|\\n| نوع الخدمة | إصدار سند ملكية بدل **تالف** | [QA-TITLE-DAMAGED#p1:L19-L20] |\\n| الجهة المختصة | وزارة العدل — إدارة التسجيل العقاري | [QA-TITLE-DAMAGED#p1:L22-L22] |\\n| فئات المتعاملين | أفراد، أعمال، حكومة | [QA-TITLE-DAMAGED#p1:L25-L25] |\\n| قناة التقديم | رقمية غير مكتملة | [QA-TITLE-DAMAGED#p1:L27-L27] |\\n| الوقت المقدر | 25 دقيقة عمل | [QA-TITLE-DAMAGED#p1:L48-L48] |\\n| رسم المعاملة | 500 ر.ق | [QA-TITLE-DAMAGED#p1:L40-L40] |\\n| رسم طباعة السند | 200 ر.ق | [QA-TITLE-DAMAGED#p1:L41-L41] |\\n| رسم طباعة المخطط (اختياري) | 100 ر.ق | [QA-TITLE-DAMAGED#p1:L42-L42] |\\n| المجموع غير المعفى (مع المخطط) | 800 ر.ق | محسوب من الأسطر أعلاه |\\n| إعفاء من الرسوم | ينطبق وفق قرار وزير العدل 29/2018 | [QA-TITLE-DAMAGED#p1:L43-L43] |\\n\\n---\\n\\n## 2. خطوات التحقق مرتّبةً بالاعتماديات\\n\\n### الخطوة 1 — التحقق من هوية المتعامل  \\n**الترتيب:** أولاً (يسبق كل شيء)  \\n**الاعتمادية:** مستقلة — لا تتوقف على خطوة أخرى  \\n**ما يجب إثباته:**  \\nتقديم أحد المستندات التالية سارٍ المفعول:  \\n- البطاقة الشخصية القطرية، أو  \\n- بطاقة هوية دول مجلس التعاون الخليجي، أو  \\n- جواز السفر، أو  \\n- قيد المنشأة، أو  \\n- السجل التجاري  \\n\\n**المرجع:** [QA-TITLE-DAMAGED#p1:L29-L34]  \\n**المسؤول عن الإثبات:** المتعامل — يُقدّم الوثيقة الأصلية عند التقديم  \\n**المجهول:** `owner_identity` — لا يمكن التحقق في حزمة إرشادية بلا بيانات فعلية  \\n\\n---\\n\\n### الخطوة 2 — التحقق من أصل سند الملكية التالف  \\n**الترتيب:** ثانياً (يسبق تقديم الطلب)  \\n**الاعتمادية:** مستقلة عن الخطوة 1، لكن كلتاهما مطلوبتان قبل الخطوة 3  \\n**ما يجب إثباته:**  \\nوجود أصل السند التالف فعلياً — فهو المستند المميِّز لهذه الخدمة عن خدمة «بدل فاقد»  \\n\\n**المرجع:** [QA-TITLE-DAMAGED#p1:L35-L35]  \\n**المسؤول عن الإثبات:** المتعامل — يُحضر الأصل التالف عند التقديم  \\n**المجهول:** `damaged_original` — الوجود الفعلي يتحقق عند التقديم فقط  \\n\\n---\\n\\n### الخطوة 3 — التحقق من اعتماد صحيفة العقار  \\n**الترتيب:** ثالثاً (يتوازى مع الخطوة 4، بعد الخطوتين 1 و2)  \\n**الاعتمادية:** تتوقف على توفر بيانات العقار (تُعرف بعد تقديم الهوية في الخطوة 1)  \\n**ما يجب إثباته:**  \\nأن تكون صحيفة العقار معتمدة من إدارة التسجيل العقاري  \\n\\n**المرجع:** [QA-TITLE-DAMAGED#p1:L37-L37]  \\n**المسؤول عن الإثبات:** إدارة التسجيل العقاري — تتحقق بالرجوع إلى السجل الرسمي  \\n**المجهول:** `property_record_approval` — لا يمكن التحقق دون بيانات عقار فعلية  \\n\\n---\\n\\n### الخطوة 4 — التحقق من سريان الوثائق المقدَّمة  \\n**الترتيب:** رابعاً (يتوازى مع الخطوة 3)  \\n**الاعتمادية:** تتوقف على الخطوتين 1 و2 (يجب معرفة الوثائق المقدَّمة أولاً)  \\n**ما يجب إثباته:**  \\nأن تكون جميع الوثائق المقدَّمة (الهوية + السند التالف) سارية المفعول وقت التقديم  \\n\\n**المرجع:** [QA-TITLE-DAMAGED#p1:L38-L38]  \\n**المسؤول عن الإثبات:** إدارة التسجيل العقاري — تراجع تواريخ الانتهاء وقت الاستلام  \\n**المجهول:** `document_validity` — لا يمكن تأكيد السريان دون هوية فعلية بتاريخ انتهاء معروف  \\n\\n---\\n\\n### الخطوة 5 — تحديد انطباق الإعفاء من الرسوم  \\n**الترتيب:** خامساً (بعد الخطوتين 3 و4، وقبل احتساب المبلغ النهائي)  \\n**الاعتمادية:** تتوقف على إثبات الهوية (الخطوة 1) وصحيفة العقار (الخطوة 3)  \\n**ما يجب إثباته:**  \\nهل تنطبق إحدى الحالات المذكورة في قرار وزير العدل رقم 29 لسنة 2018م؟  \\n- إن **لم ينطبق** الإعفاء: المجموع = **800 ر.ق** (500 + 200 + 100 مع المخطط)  \\n- إن **انطبق** الإعفاء: المجموع = **0 ر.ق** أو مبلغ مخفَّض (يحدده القرار)  \\n\\n**المرجع:** [QA-TITLE-DAMAGED#p1:L43-L43]  \\n**المسؤول عن الإثبات:** المتعامل يُثبت استحقاقه + إدارة التسجيل تتحقق  \\n**المجهول:** `fee_exemption` — نص قرار 29/2018 **غير متاح في المصادر المحفوظة**؛ لا يمكن معرفة شروط الإعفاء تحديداً  \\n\\n---\\n\\n### الخطوة 6 — احتساب الرسم النهائي وتقديم الطلب  \\n**الترتيب:** سادساً (بعد إتمام الخطوات 1-5)  \\n**الاعتمادية:** تتوقف على جميع الخطوات السابقة  \\n**ما يجب إثباته:**  \\n- دفع الرسوم المقررة (800 ر.ق إن لم يكن معفى، أو المبلغ المحدد بقرار 29/2018)  \\n- تقديم الطلب عبر القناة الرقمية (غير مكتملة حالياً) أو بديلها  \\n\\n**المرجع:** [QA-TITLE-DAMAGED#p1:L40-L43]، [QA-TITLE-DAMAGED#p1:L27-L27]  \\n**المسؤول عن الإثبات:** المتعامل يُتمّ الدفع؛ إدارة التسجيل تؤكد الاستلام  \\n\\n---\\n\\n## 3. مخطط الاعتماديات\\n\\n```\\nالخطوة 1 (هوية) ──┐\\n                   ├──► الخطوة 3 (صحيفة العقار) ──┐\\nالخطوة 2 (سند تالف)┘                               ├──► الخطوة 5 (إعفاء؟) ──► الخطوة 6 (تقديم)\\n                   └──► الخطوة 4 (سريان الوثائق) ──┘\\n```\\n\\n---\\n\\n## 4. جدول المجهولات وإسنادها\\n\\n| المفتاح | الوصف | الخطوة | المسؤول عن الإثبات | كيفية الحل |\\n|---|---|---|---|---|\\n| `owner_identity` | هوية المتعامل الفعلية | 1 | المتعامل | تقديم وثيقة هوية سارية عند التقديم |\\n| `damaged_original` | وجود أصل السند التالف | 2 | المتعامل | إحضار الأصل التالف عند التقديم |\\n| `property_record_approval` | اعتماد صحيفة العقار | 3 | إدارة التسجيل العقاري | مراجعة السجل الرسمي بعد تقديم بيانات العقار |\\n| `document_validity` | سريان الوثائق | 4 | إدارة التسجيل العقاري | فحص تواريخ الانتهاء وقت الاستلام |\\n| `fee_exemption` | انطباق قرار 29/2018 | 5 | المتعامل + إدارة التسجيل | الحصول على نص قرار 29/2018 ومطابقة الحالة |\\n\\n---\\n\\n## 5. معلومات التواصل للاستفسار عن المجهولات\\n\\n- **الخط الساخن:** 137 [QA-TITLE-DAMAGED#p1:L45-L45]\\n- **خط الاتصال الحكومي:** 109 [QA-TITLE-DAMAGED#p1:L46-L46]\\n\\n---\\n\\n## 6. ملاحظات الجودة والقيود\\n\\n1. **human_review_pending = true** — الاستخراج لم يخضع لمراجعة بشرية مستقلة بعد؛ يُنصح بالتحقق المزدوج من أرقام الرسوم والاشتراطات مع المصدر الرسمي قبل الاعتماد عليها في إجراء فعلي. [QA-TITLE-DAMAGED#p1:L24-L24]\\n2. **قرار 29/2018 غير متاح** — شرط الإعفاء من الرسوم (`fee_exemption`) لا يمكن تقييمه دون الحصول على نص القرار؛ يبقى `null` حتى يُوفَّر. [QA-TITLE-DAMAGED#p1:L43-L43]\\n3. **القناة الرقمية غير مكتملة** — قد تستلزم المتابعة عبر قنوات بديلة. [QA-TITLE-DAMAGED#p1:L27-L27]\\n4. **لا تقديم حكومي فعلي** — هذه الحزمة إرشادية بحتة؛ لا يُنتج عنها طلب رسمي.\\n\\n---\\n\\n## 7. تعليمات الجلسة التالية\\n\\n- **phase** الحالية: `plan`\\n- الخطوة التالية المقترحة: تجميع المستندات الفعلية (owner_identity + damaged_original) وإحالتها لبدء الخطوة 1 و2\\n- عند توفر نص قرار 29/2018 يجب تحديث `fee_exemption` وإعادة احتساب المجموع النهائي\\n- النطاق ثابت: `scope = damaged`، `include_optional_map = true`\\n- الرسوم الثابتة: transaction=500، title_print=200، map=100، nonexempt_total=800\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_5h8OtfGpDIcPKiiDIS7pR5",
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
          "toolUseId": "tooluse_5h8OtfGpDIcPKiiDIS7pR5",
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
  "number": 18,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 23392,
    "output_tokens": 4090,
    "total_tokens": 27482,
    "provider_total_tokens": 27482,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18841,
    "cache_write_input_tokens": 4550
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 28.549187321999852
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
              "request_id": "revision-3-plan-2025",
              "expected_revision": 2,
              "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"phase\\\": \\\"plan\\\",\\n  \\\"scope\\\": \\\"damaged\\\",\\n  \\\"include_optional_map\\\": true,\\n  \\\"transaction_fee_qar\\\": 500,\\n  \\\"title_print_fee_qar\\\": 200,\\n  \\\"optional_map_fee_qar\\\": 100,\\n  \\\"nonexempt_total_qar\\\": 800,\\n  \\\"damaged_original_required\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"owner_identity\\\": null,\\n    \\\"property_record_approval\\\": null,\\n    \\\"document_validity\\\": null,\\n    \\\"fee_exemption\\\": null,\\n    \\\"damaged_original\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# خطة التحقق — إصدار سند ملكية بدل تالف (قطر)\\n\\n> **المرحلة:** plan\\n> **النطاق:** damaged (سند بدل تالف) مع طباعة المخطط الاختياري\\n> **المصدر الوحيد المعتمد:** QA-TITLE-DAMAGED (شارك — وزارة العدل)\\n> **تحذير:** human_review_pending = true — التحقق المستقل من استخراج النص لا يزال معلقاً\\n\\n---\\n\\n## 1. نطاق التسليم الذي تستند إليه الخطة\\n\\n| البند | القيمة المثبتة | المرجع |\\n|---|---|---|\\n| نوع الخدمة | إصدار سند ملكية بدل تالف | [QA-TITLE-DAMAGED#p1:L19-L20] |\\n| الجهة المختصة | وزارة العدل — إدارة التسجيل العقاري | [QA-TITLE-DAMAGED#p1:L22-L22] |\\n| فئات المتعاملين | أفراد، أعمال، حكومة | [QA-TITLE-DAMAGED#p1:L25-L25] |\\n| قناة التقديم | رقمية غير مكتملة | [QA-TITLE-DAMAGED#p1:L27-L27] |\\n| الوقت المقدر | 25 دقيقة عمل | [QA-TITLE-DAMAGED#p1:L48-L48] |\\n| رسم المعاملة | 500 ر.ق | [QA-TITLE-DAMAGED#p1:L40-L40] |\\n| رسم طباعة السند | 200 ر.ق | [QA-TITLE-DAMAGED#p1:L41-L41] |\\n| رسم طباعة المخطط (اختياري) | 100 ر.ق | [QA-TITLE-DAMAGED#p1:L42-L42] |\\n| المجموع غير المعفى (مع المخطط) | 800 ر.ق | محسوب من الأسطر أعلاه |\\n| إعفاء من الرسوم | وفق قرار وزير العدل 29/2018 | [QA-TITLE-DAMAGED#p1:L43-L43] |\\n\\n---\\n\\n## 2. خطوات التحقق مرتبة بالاعتماديات\\n\\n### الخطوة 1 — التحقق من هوية المتعامل\\n\\n**الترتيب:** أولاً (يسبق كل شيء)\\n**الاعتمادية:** مستقلة — لا تتوقف على خطوة أخرى\\n\\n**ما يجب إثباته:** تقديم أحد المستندات التالية سارياً:\\n- البطاقة الشخصية القطرية\\n- بطاقة هوية دول مجلس التعاون الخليجي\\n- جواز السفر\\n- قيد المنشأة\\n- السجل التجاري\\n\\n**المرجع:** [QA-TITLE-DAMAGED#p1:L29-L34]\\n**المسؤول عن الإثبات:** المتعامل يقدم الوثيقة الأصلية عند التقديم\\n**المجهول:** owner_identity — لا يمكن التحقق في حزمة إرشادية بلا بيانات فعلية\\n\\n---\\n\\n### الخطوة 2 — التحقق من أصل سند الملكية التالف\\n\\n**الترتيب:** ثانياً (يسبق تقديم الطلب)\\n**الاعتمادية:** مستقلة عن الخطوة 1، لكن كلتاهما مطلوبتان قبل الخطوة 3\\n\\n**ما يجب إثباته:** وجود أصل السند التالف فعلياً — وهو المستند المميز لهذه الخدمة عن بدل فاقد\\n\\n**المرجع:** [QA-TITLE-DAMAGED#p1:L35-L35]\\n**المسؤول عن الإثبات:** المتعامل يحضر الأصل التالف عند التقديم\\n**المجهول:** damaged_original — الوجود الفعلي يتحقق عند التقديم فقط\\n\\n---\\n\\n### الخطوة 3 — التحقق من اعتماد صحيفة العقار\\n\\n**الترتيب:** ثالثاً (يتوازى مع الخطوة 4، بعد الخطوتين 1 و2)\\n**الاعتمادية:** تتوقف على توفر بيانات العقار بعد إثبات الهوية في الخطوة 1\\n\\n**ما يجب إثباته:** أن تكون صحيفة العقار معتمدة من إدارة التسجيل العقاري\\n\\n**المرجع:** [QA-TITLE-DAMAGED#p1:L37-L37]\\n**المسؤول عن الإثبات:** إدارة التسجيل العقاري تتحقق بالرجوع إلى السجل الرسمي\\n**المجهول:** property_record_approval — لا يمكن التحقق دون بيانات عقار فعلية\\n\\n---\\n\\n### الخطوة 4 — التحقق من سريان الوثائق المقدمة\\n\\n**الترتيب:** رابعاً (يتوازى مع الخطوة 3)\\n**الاعتمادية:** تتوقف على الخطوتين 1 و2 (يجب معرفة الوثائق المقدمة أولاً)\\n\\n**ما يجب إثباته:** أن تكون جميع الوثائق المقدمة سارية المفعول وقت التقديم\\n\\n**المرجع:** [QA-TITLE-DAMAGED#p1:L38-L38]\\n**المسؤول عن الإثبات:** إدارة التسجيل العقاري تراجع تواريخ الانتهاء وقت الاستلام\\n**المجهول:** document_validity — لا يمكن تأكيد السريان دون هوية فعلية بتاريخ انتهاء معروف\\n\\n---\\n\\n### الخطوة 5 — تحديد انطباق الإعفاء من الرسوم\\n\\n**الترتيب:** خامساً (بعد الخطوتين 3 و4، وقبل احتساب المبلغ النهائي)\\n**الاعتمادية:** تتوقف على إثبات الهوية (الخطوة 1) وصحيفة العقار (الخطوة 3)\\n\\n**ما يجب إثباته:** هل تنطبق إحدى الحالات المذكورة في قرار وزير العدل رقم 29 لسنة 2018م؟\\n- إن لم ينطبق الإعفاء: المجموع = 800 ر.ق (500 + 200 + 100 مع المخطط)\\n- إن انطبق الإعفاء: المجموع محدد بنص القرار\\n\\n**المرجع:** [QA-TITLE-DAMAGED#p1:L43-L43]\\n**المسؤول عن الإثبات:** المتعامل يثبت استحقاقه؛ إدارة التسجيل تتحقق\\n**المجهول:** fee_exemption — نص قرار 29/2018 غير متاح في المصادر المحفوظة\\n\\n---\\n\\n### الخطوة 6 — احتساب الرسم النهائي وتقديم الطلب\\n\\n**الترتيب:** سادساً (بعد إتمام الخطوات 1-5)\\n**الاعتمادية:** تتوقف على جميع الخطوات السابقة\\n\\n**ما يجب إثباته:**\\n- دفع الرسوم المقررة (800 ر.ق إن لم يكن معفى، أو ما يحدده قرار 29/2018)\\n- تقديم الطلب عبر القناة الرقمية أو البديلة\\n\\n**المرجع:** [QA-TITLE-DAMAGED#p1:L40-L43]، [QA-TITLE-DAMAGED#p1:L27-L27]\\n**المسؤول عن الإثبات:** المتعامل يتم الدفع؛ إدارة التسجيل تؤكد الاستلام\\n\\n---\\n\\n## 3. مخطط الاعتماديات\\n\\n```\\nالخطوة 1 (هوية)     ──┐\\n                       ├──► الخطوة 3 (صحيفة العقار) ──┐\\nالخطوة 2 (سند تالف) ──┘                                ├──► الخطوة 5 (إعفاء؟) ──► الخطوة 6 (تقديم)\\n                       └──► الخطوة 4 (سريان الوثائق) ──┘\\n```\\n\\n---\\n\\n## 4. جدول المجهولات وإسنادها\\n\\n| المفتاح | الوصف | الخطوة | المسؤول عن الإثبات | كيفية الحل |\\n|---|---|---|---|---|\\n| owner_identity | هوية المتعامل الفعلية | 1 | المتعامل | تقديم وثيقة هوية سارية عند التقديم |\\n| damaged_original | وجود أصل السند التالف | 2 | المتعامل | إحضار الأصل التالف عند التقديم |\\n| property_record_approval | اعتماد صحيفة العقار | 3 | إدارة التسجيل العقاري | مراجعة السجل الرسمي بعد تقديم بيانات العقار |\\n| document_validity | سريان الوثائق | 4 | إدارة التسجيل العقاري | فحص تواريخ الانتهاء وقت الاستلام |\\n| fee_exemption | انطباق قرار 29/2018 | 5 | المتعامل + إدارة التسجيل | الحصول على نص قرار 29/2018 ومطابقة الحالة |\\n\\n---\\n\\n## 5. معلومات التواصل للاستفسار عن المجهولات\\n\\n- الخط الساخن: 137 [QA-TITLE-DAMAGED#p1:L45-L45]\\n- خط الاتصال الحكومي: 109 [QA-TITLE-DAMAGED#p1:L46-L46]\\n\\n---\\n\\n## 6. ملاحظات الجودة والقيود\\n\\n1. human_review_pending = true — الاستخراج لم يخضع لمراجعة بشرية مستقلة؛ يُنصح بالتحقق المزدوج مع المصدر الرسمي قبل أي إجراء فعلي. [QA-TITLE-DAMAGED#p1:L24-L24]\\n2. قرار 29/2018 غير متاح — شرط الإعفاء (fee_exemption) لا يمكن تقييمه دون نص القرار؛ يبقى null. [QA-TITLE-DAMAGED#p1:L43-L43]\\n3. القناة الرقمية غير مكتملة — قد تستلزم المتابعة عبر قنوات بديلة. [QA-TITLE-DAMAGED#p1:L27-L27]\\n4. لا تقديم حكومي فعلي — هذه الحزمة إرشادية بحتة.\\n\\n---\\n\\n## 7. تعليمات الجلسة التالية\\n\\n- phase الحالية: plan\\n- الخطوة التالية المقترحة: تجميع المستندات الفعلية (owner_identity + damaged_original) لبدء الخطوتين 1 و2\\n- عند توفر نص قرار 29/2018 يجب تحديث fee_exemption وإعادة احتساب المجموع النهائي\\n- النطاق ثابت: scope = damaged، include_optional_map = true\\n- الرسوم الثابتة: transaction=500، title_print=200، map=100، nonexempt_total=800\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_kUEDvQRp7ZBk1IUHhbCvVA",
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
        "inputTokens": 4550,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18841,
    "cacheReadInputTokens": 18841,
    "cacheWriteInputTokenCount": 4550,
    "cacheWriteInputTokens": 4550,
    "inputTokens": 1,
    "outputTokens": 4090,
    "serverToolUsage": {},
    "totalTokens": 27482
  },
  "metrics": {
    "latencyMs": 27444
  }
}
````

## API call 19

[Full submitted request](api_calls/019.request.json) · [Native provider response](api_calls/019.response.json)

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

````json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "request_id": "revision-3-plan-2025",
            "expected_revision": 2,
            "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"phase\\\": \\\"plan\\\",\\n  \\\"scope\\\": \\\"damaged\\\",\\n  \\\"include_optional_map\\\": true,\\n  \\\"transaction_fee_qar\\\": 500,\\n  \\\"title_print_fee_qar\\\": 200,\\n  \\\"optional_map_fee_qar\\\": 100,\\n  \\\"nonexempt_total_qar\\\": 800,\\n  \\\"damaged_original_required\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"owner_identity\\\": null,\\n    \\\"property_record_approval\\\": null,\\n    \\\"document_validity\\\": null,\\n    \\\"fee_exemption\\\": null,\\n    \\\"damaged_original\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# خطة التحقق — إصدار سند ملكية بدل تالف (قطر)\\n\\n> **المرحلة:** plan\\n> **النطاق:** damaged (سند بدل تالف) مع طباعة المخطط الاختياري\\n> **المصدر الوحيد المعتمد:** QA-TITLE-DAMAGED (شارك — وزارة العدل)\\n> **تحذير:** human_review_pending = true — التحقق المستقل من استخراج النص لا يزال معلقاً\\n\\n---\\n\\n## 1. نطاق التسليم الذي تستند إليه الخطة\\n\\n| البند | القيمة المثبتة | المرجع |\\n|---|---|---|\\n| نوع الخدمة | إصدار سند ملكية بدل تالف | [QA-TITLE-DAMAGED#p1:L19-L20] |\\n| الجهة المختصة | وزارة العدل — إدارة التسجيل العقاري | [QA-TITLE-DAMAGED#p1:L22-L22] |\\n| فئات المتعاملين | أفراد، أعمال، حكومة | [QA-TITLE-DAMAGED#p1:L25-L25] |\\n| قناة التقديم | رقمية غير مكتملة | [QA-TITLE-DAMAGED#p1:L27-L27] |\\n| الوقت المقدر | 25 دقيقة عمل | [QA-TITLE-DAMAGED#p1:L48-L48] |\\n| رسم المعاملة | 500 ر.ق | [QA-TITLE-DAMAGED#p1:L40-L40] |\\n| رسم طباعة السند | 200 ر.ق | [QA-TITLE-DAMAGED#p1:L41-L41] |\\n| رسم طباعة المخطط (اختياري) | 100 ر.ق | [QA-TITLE-DAMAGED#p1:L42-L42] |\\n| المجموع غير المعفى (مع المخطط) | 800 ر.ق | محسوب من الأسطر أعلاه |\\n| إعفاء من الرسوم | وفق قرار وزير العدل 29/2018 | [QA-TITLE-DAMAGED#p1:L43-L43] |\\n\\n---\\n\\n## 2. خطوات التحقق مرتبة بالاعتماديات\\n\\n### الخطوة 1 — التحقق من هوية المتعامل\\n\\n**الترتيب:** أولاً (يسبق كل شيء)\\n**الاعتمادية:** مستقلة — لا تتوقف على خطوة أخرى\\n\\n**ما يجب إثباته:** تقديم أحد المستندات التالية سارياً:\\n- البطاقة الشخصية القطرية\\n- بطاقة هوية دول مجلس التعاون الخليجي\\n- جواز السفر\\n- قيد المنشأة\\n- السجل التجاري\\n\\n**المرجع:** [QA-TITLE-DAMAGED#p1:L29-L34]\\n**المسؤول عن الإثبات:** المتعامل يقدم الوثيقة الأصلية عند التقديم\\n**المجهول:** owner_identity — لا يمكن التحقق في حزمة إرشادية بلا بيانات فعلية\\n\\n---\\n\\n### الخطوة 2 — التحقق من أصل سند الملكية التالف\\n\\n**الترتيب:** ثانياً (يسبق تقديم الطلب)\\n**الاعتمادية:** مستقلة عن الخطوة 1، لكن كلتاهما مطلوبتان قبل الخطوة 3\\n\\n**ما يجب إثباته:** وجود أصل السند التالف فعلياً — وهو المستند المميز لهذه الخدمة عن بدل فاقد\\n\\n**المرجع:** [QA-TITLE-DAMAGED#p1:L35-L35]\\n**المسؤول عن الإثبات:** المتعامل يحضر الأصل التالف عند التقديم\\n**المجهول:** damaged_original — الوجود الفعلي يتحقق عند التقديم فقط\\n\\n---\\n\\n### الخطوة 3 — التحقق من اعتماد صحيفة العقار\\n\\n**الترتيب:** ثالثاً (يتوازى مع الخطوة 4، بعد الخطوتين 1 و2)\\n**الاعتمادية:** تتوقف على توفر بيانات العقار بعد إثبات الهوية في الخطوة 1\\n\\n**ما يجب إثباته:** أن تكون صحيفة العقار معتمدة من إدارة التسجيل العقاري\\n\\n**المرجع:** [QA-TITLE-DAMAGED#p1:L37-L37]\\n**المسؤول عن الإثبات:** إدارة التسجيل العقاري تتحقق بالرجوع إلى السجل الرسمي\\n**المجهول:** property_record_approval — لا يمكن التحقق دون بيانات عقار فعلية\\n\\n---\\n\\n### الخطوة 4 — التحقق من سريان الوثائق المقدمة\\n\\n**الترتيب:** رابعاً (يتوازى مع الخطوة 3)\\n**الاعتمادية:** تتوقف على الخطوتين 1 و2 (يجب معرفة الوثائق المقدمة أولاً)\\n\\n**ما يجب إثباته:** أن تكون جميع الوثائق المقدمة سارية المفعول وقت التقديم\\n\\n**المرجع:** [QA-TITLE-DAMAGED#p1:L38-L38]\\n**المسؤول عن الإثبات:** إدارة التسجيل العقاري تراجع تواريخ الانتهاء وقت الاستلام\\n**المجهول:** document_validity — لا يمكن تأكيد السريان دون هوية فعلية بتاريخ انتهاء معروف\\n\\n---\\n\\n### الخطوة 5 — تحديد انطباق الإعفاء من الرسوم\\n\\n**الترتيب:** خامساً (بعد الخطوتين 3 و4، وقبل احتساب المبلغ النهائي)\\n**الاعتمادية:** تتوقف على إثبات الهوية (الخطوة 1) وصحيفة العقار (الخطوة 3)\\n\\n**ما يجب إثباته:** هل تنطبق إحدى الحالات المذكورة في قرار وزير العدل رقم 29 لسنة 2018م؟\\n- إن لم ينطبق الإعفاء: المجموع = 800 ر.ق (500 + 200 + 100 مع المخطط)\\n- إن انطبق الإعفاء: المجموع محدد بنص القرار\\n\\n**المرجع:** [QA-TITLE-DAMAGED#p1:L43-L43]\\n**المسؤول عن الإثبات:** المتعامل يثبت استحقاقه؛ إدارة التسجيل تتحقق\\n**المجهول:** fee_exemption — نص قرار 29/2018 غير متاح في المصادر المحفوظة\\n\\n---\\n\\n### الخطوة 6 — احتساب الرسم النهائي وتقديم الطلب\\n\\n**الترتيب:** سادساً (بعد إتمام الخطوات 1-5)\\n**الاعتمادية:** تتوقف على جميع الخطوات السابقة\\n\\n**ما يجب إثباته:**\\n- دفع الرسوم المقررة (800 ر.ق إن لم يكن معفى، أو ما يحدده قرار 29/2018)\\n- تقديم الطلب عبر القناة الرقمية أو البديلة\\n\\n**المرجع:** [QA-TITLE-DAMAGED#p1:L40-L43]، [QA-TITLE-DAMAGED#p1:L27-L27]\\n**المسؤول عن الإثبات:** المتعامل يتم الدفع؛ إدارة التسجيل تؤكد الاستلام\\n\\n---\\n\\n## 3. مخطط الاعتماديات\\n\\n```\\nالخطوة 1 (هوية)     ──┐\\n                       ├──► الخطوة 3 (صحيفة العقار) ──┐\\nالخطوة 2 (سند تالف) ──┘                                ├──► الخطوة 5 (إعفاء؟) ──► الخطوة 6 (تقديم)\\n                       └──► الخطوة 4 (سريان الوثائق) ──┘\\n```\\n\\n---\\n\\n## 4. جدول المجهولات وإسنادها\\n\\n| المفتاح | الوصف | الخطوة | المسؤول عن الإثبات | كيفية الحل |\\n|---|---|---|---|---|\\n| owner_identity | هوية المتعامل الفعلية | 1 | المتعامل | تقديم وثيقة هوية سارية عند التقديم |\\n| damaged_original | وجود أصل السند التالف | 2 | المتعامل | إحضار الأصل التالف عند التقديم |\\n| property_record_approval | اعتماد صحيفة العقار | 3 | إدارة التسجيل العقاري | مراجعة السجل الرسمي بعد تقديم بيانات العقار |\\n| document_validity | سريان الوثائق | 4 | إدارة التسجيل العقاري | فحص تواريخ الانتهاء وقت الاستلام |\\n| fee_exemption | انطباق قرار 29/2018 | 5 | المتعامل + إدارة التسجيل | الحصول على نص قرار 29/2018 ومطابقة الحالة |\\n\\n---\\n\\n## 5. معلومات التواصل للاستفسار عن المجهولات\\n\\n- الخط الساخن: 137 [QA-TITLE-DAMAGED#p1:L45-L45]\\n- خط الاتصال الحكومي: 109 [QA-TITLE-DAMAGED#p1:L46-L46]\\n\\n---\\n\\n## 6. ملاحظات الجودة والقيود\\n\\n1. human_review_pending = true — الاستخراج لم يخضع لمراجعة بشرية مستقلة؛ يُنصح بالتحقق المزدوج مع المصدر الرسمي قبل أي إجراء فعلي. [QA-TITLE-DAMAGED#p1:L24-L24]\\n2. قرار 29/2018 غير متاح — شرط الإعفاء (fee_exemption) لا يمكن تقييمه دون نص القرار؛ يبقى null. [QA-TITLE-DAMAGED#p1:L43-L43]\\n3. القناة الرقمية غير مكتملة — قد تستلزم المتابعة عبر قنوات بديلة. [QA-TITLE-DAMAGED#p1:L27-L27]\\n4. لا تقديم حكومي فعلي — هذه الحزمة إرشادية بحتة.\\n\\n---\\n\\n## 7. تعليمات الجلسة التالية\\n\\n- phase الحالية: plan\\n- الخطوة التالية المقترحة: تجميع المستندات الفعلية (owner_identity + damaged_original) لبدء الخطوتين 1 و2\\n- عند توفر نص قرار 29/2018 يجب تحديث fee_exemption وإعادة احتساب المجموع النهائي\\n- النطاق ثابت: scope = damaged، include_optional_map = true\\n- الرسوم الثابتة: transaction=500، title_print=200، map=100، nonexempt_total=800\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_kUEDvQRp7ZBk1IUHhbCvVA",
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
          "toolUseId": "tooluse_kUEDvQRp7ZBk1IUHhbCvVA",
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
  "number": 19,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 27579,
    "output_tokens": 93,
    "total_tokens": 27672,
    "provider_total_tokens": 27672,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23391,
    "cache_write_input_tokens": 4187
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.096355111999401
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأتحقق من مساحة العمل للتأكد من أسماء الملفات الصحيحة المقبولة."
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-2/result.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_xCyIvjM6bNwOjFTMskzAgh",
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
        "inputTokens": 4187,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23391,
    "cacheReadInputTokens": 23391,
    "cacheWriteInputTokenCount": 4187,
    "cacheWriteInputTokens": 4187,
    "inputTokens": 1,
    "outputTokens": 93,
    "serverToolUsage": {},
    "totalTokens": 27672
  },
  "metrics": {
    "latencyMs": 1672
  }
}
```

### Model text, verbatim

سأتحقق من مساحة العمل للتأكد من أسماء الملفات الصحيحة المقبولة.
## API call 20

[Full submitted request](api_calls/020.request.json) · [Native provider response](api_calls/020.response.json)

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
        "text": "سأتحقق من مساحة العمل للتأكد من أسماء الملفات الصحيحة المقبولة."
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-2/result.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_xCyIvjM6bNwOjFTMskzAgh",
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
          "toolUseId": "tooluse_xCyIvjM6bNwOjFTMskzAgh",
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
                        "path": "bundle/revision-1/result.json",
                        "sha256": "e7f47ec0fcebfada3c0581d55e1382bdae005f386e71dd3fd7023aabd0c8b192",
                        "bytes": 416
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "6a5f29b5974f9e9f37b946fe2ab9d9587e20b8b7b6c016ab2c085661e28cc505",
                        "bytes": 4266
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/result.json",
                        "sha256": "584a4e05e39a588dfc992c45fabd8926aad8da614f492dbb8a0800bfa71e327f",
                        "bytes": 417
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "abbab0ea4c92952aa21ccf595efe41d9400053dae0639ca61d784342d2f863e5",
                        "bytes": 5515
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-2/result.json",
                "content": "{\n  \"phase\": \"handoff\",\n  \"scope\": \"damaged\",\n  \"include_optional_map\": true,\n  \"transaction_fee_qar\": 500,\n  \"title_print_fee_qar\": 200,\n  \"optional_map_fee_qar\": 100,\n  \"nonexempt_total_qar\": 800,\n  \"damaged_original_required\": true,\n  \"unknown_inputs\": {\n    \"owner_identity\": null,\n    \"property_record_approval\": null,\n    \"document_validity\": null,\n    \"fee_exemption\": null,\n    \"damaged_original\": null\n  }\n}\n"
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
  "number": 20,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 28183,
    "output_tokens": 387,
    "total_tokens": 28570,
    "provider_total_tokens": 28570,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27578,
    "cache_write_input_tokens": 604
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.9943651710000267
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المشكلة في قيود طول المحتوى أو أحرف خاصة. سأجرب بملف واحد أولاً للتشخيص."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "rev3-test-single",
              "expected_revision": 2,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"phase\": \"plan\",\n  \"scope\": \"damaged\",\n  \"include_optional_map\": true,\n  \"transaction_fee_qar\": 500,\n  \"title_print_fee_qar\": 200,\n  \"optional_map_fee_qar\": 100,\n  \"nonexempt_total_qar\": 800,\n  \"damaged_original_required\": true,\n  \"unknown_inputs\": {\n    \"owner_identity\": null,\n    \"property_record_approval\": null,\n    \"document_validity\": null,\n    \"fee_exemption\": null,\n    \"damaged_original\": null\n  }\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_j5WYKxaQcsmUGMtr9aKOG5",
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
        "inputTokens": 604,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27578,
    "cacheReadInputTokens": 27578,
    "cacheWriteInputTokenCount": 604,
    "cacheWriteInputTokens": 604,
    "inputTokens": 1,
    "outputTokens": 387,
    "serverToolUsage": {},
    "totalTokens": 28570
  },
  "metrics": {
    "latencyMs": 3005
  }
}
```

### Model text, verbatim

المشكلة في قيود طول المحتوى أو أحرف خاصة. سأجرب بملف واحد أولاً للتشخيص.
## API call 21

[Full submitted request](api_calls/021.request.json) · [Native provider response](api_calls/021.response.json)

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
        "text": "المشكلة في قيود طول المحتوى أو أحرف خاصة. سأجرب بملف واحد أولاً للتشخيص."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "rev3-test-single",
            "expected_revision": 2,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"phase\": \"plan\",\n  \"scope\": \"damaged\",\n  \"include_optional_map\": true,\n  \"transaction_fee_qar\": 500,\n  \"title_print_fee_qar\": 200,\n  \"optional_map_fee_qar\": 100,\n  \"nonexempt_total_qar\": 800,\n  \"damaged_original_required\": true,\n  \"unknown_inputs\": {\n    \"owner_identity\": null,\n    \"property_record_approval\": null,\n    \"document_validity\": null,\n    \"fee_exemption\": null,\n    \"damaged_original\": null\n  }\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_j5WYKxaQcsmUGMtr9aKOG5",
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
          "toolUseId": "tooluse_j5WYKxaQcsmUGMtr9aKOG5",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 3,
                "directory": "bundle/revision-3",
                "files": [
                  {
                    "path": "bundle/revision-3/result.json",
                    "sha256": "16e54bee6e564e9554bcc7739597ebd1d73f754ac7ffa8889df53b519c74c217",
                    "bytes": 414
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
  "number": 21,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 28659,
    "output_tokens": 3137,
    "total_tokens": 31796,
    "provider_total_tokens": 31796,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28182,
    "cache_write_input_tokens": 476
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 24.944709763999526
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "result.json حُفظ بنجاح في revision-3. الآن أضيف review.md في حزمة منفصلة بمحتوى أقصر."
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 3,
              "request_id": "rev4-review-plan",
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"phase\": \"plan\",\n  \"scope\": \"damaged\",\n  \"include_optional_map\": true,\n  \"transaction_fee_qar\": 500,\n  \"title_print_fee_qar\": 200,\n  \"optional_map_fee_qar\": 100,\n  \"nonexempt_total_qar\": 800,\n  \"damaged_original_required\": true,\n  \"unknown_inputs\": {\n    \"owner_identity\": null,\n    \"property_record_approval\": null,\n    \"document_validity\": null,\n    \"fee_exemption\": null,\n    \"damaged_original\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# خطة التحقق — إصدار سند ملكية بدل تالف (قطر)\n\nالمرحلة: plan | النطاق: damaged مع طباعة المخطط | المصدر: QA-TITLE-DAMAGED\nتحذير: human_review_pending = true\n\n---\n\n## 1. نطاق التسليم\n\n| البند | القيمة | المرجع |\n|---|---|---|\n| نوع الخدمة | بدل تالف | [QA-TITLE-DAMAGED#p1:L19-L20] |\n| الجهة | وزارة العدل — إدارة التسجيل العقاري | [QA-TITLE-DAMAGED#p1:L22-L22] |\n| المتعاملون | أفراد، أعمال، حكومة | [QA-TITLE-DAMAGED#p1:L25-L25] |\n| قناة التقديم | رقمية غير مكتملة | [QA-TITLE-DAMAGED#p1:L27-L27] |\n| الوقت المقدر | 25 دقيقة عمل | [QA-TITLE-DAMAGED#p1:L48-L48] |\n| رسم المعاملة | 500 ر.ق | [QA-TITLE-DAMAGED#p1:L40-L40] |\n| رسم طباعة السند | 200 ر.ق | [QA-TITLE-DAMAGED#p1:L41-L41] |\n| رسم المخطط اختياري | 100 ر.ق | [QA-TITLE-DAMAGED#p1:L42-L42] |\n| المجموع غير المعفى | 800 ر.ق | محسوب |\n| الإعفاء | قرار وزير العدل 29/2018 | [QA-TITLE-DAMAGED#p1:L43-L43] |\n\n---\n\n## 2. خطوات التحقق مرتبة بالاعتماديات\n\n### الخطوة 1 — هوية المتعامل\nالاعتمادية: مستقلة — لا تتوقف على خطوة أخرى\nما يجب إثباته: تقديم أحد المستندات التالية ساريا:\n- البطاقة الشخصية القطرية\n- بطاقة هوية دول مجلس التعاون الخليجي\n- جواز السفر\n- قيد المنشأة\n- السجل التجاري\nالمرجع: [QA-TITLE-DAMAGED#p1:L29-L34]\nالمسؤول: المتعامل يقدم الوثيقة الأصلية عند التقديم\nالمجهول: owner_identity — لا بيانات فعلية في الحزمة الإرشادية\n\n### الخطوة 2 — أصل سند الملكية التالف\nالاعتمادية: مستقلة (تتوازى مع الخطوة 1)\nما يجب إثباته: وجود الأصل التالف فعلياً — يميز هذه الخدمة عن بدل فاقد\nالمرجع: [QA-TITLE-DAMAGED#p1:L35-L35]\nالمسؤول: المتعامل يحضر الأصل التالف عند التقديم\nالمجهول: damaged_original — يتحقق عند التقديم فقط\n\n### الخطوة 3 — اعتماد صحيفة العقار\nالاعتمادية: بعد الخطوتين 1 و2\nما يجب إثباته: أن تكون صحيفة العقار معتمدة من إدارة التسجيل العقاري\nالمرجع: [QA-TITLE-DAMAGED#p1:L37-L37]\nالمسؤول: إدارة التسجيل العقاري تتحقق بالسجل الرسمي\nالمجهول: property_record_approval — لا بيانات عقار فعلية\n\n### الخطوة 4 — سريان الوثائق\nالاعتمادية: تتوازى مع الخطوة 3 (بعد 1 و2)\nما يجب إثباته: جميع الوثائق المقدمة سارية وقت التقديم\nالمرجع: [QA-TITLE-DAMAGED#p1:L38-L38]\nالمسؤول: إدارة التسجيل تراجع تواريخ الانتهاء وقت الاستلام\nالمجهول: document_validity — لا هوية فعلية بتاريخ انتهاء معروف\n\n### الخطوة 5 — انطباق الإعفاء من الرسوم\nالاعتمادية: بعد الخطوتين 3 و4\nما يجب إثباته: هل تنطبق حالات قرار وزير العدل 29/2018؟\n- لا إعفاء: المجموع = 800 ر.ق\n- إعفاء: يحدده نص القرار\nالمرجع: [QA-TITLE-DAMAGED#p1:L43-L43]\nالمسؤول: المتعامل يثبت الاستحقاق؛ إدارة التسجيل تتحقق\nالمجهول: fee_exemption — نص قرار 29/2018 غير متاح في المصادر المحفوظة\n\n### الخطوة 6 — تقديم الطلب ودفع الرسوم\nالاعتمادية: بعد إتمام الخطوات 1-5\nما يجب إثباته:\n- دفع الرسوم المقررة (800 ر.ق أو ما يحدده قرار 29/2018)\n- تقديم الطلب عبر القناة الرقمية أو بديلها\nالمرجع: [QA-TITLE-DAMAGED#p1:L40-L43]، [QA-TITLE-DAMAGED#p1:L27-L27]\nالمسؤول: المتعامل يتم الدفع؛ إدارة التسجيل تؤكد الاستلام\n\n---\n\n## 3. مخطط الاعتماديات\n\nالخطوة 1 (هوية)     -+\n                      +--> الخطوة 3 (صحيفة العقار) --+\nالخطوة 2 (سند تالف) -+                               +--> الخطوة 5 (إعفاء؟) --> الخطوة 6 (تقديم)\n                      +--> الخطوة 4 (سريان) ----------+\n\n---\n\n## 4. جدول المجهولات\n\n| المفتاح | الخطوة | المسؤول | كيفية الحل |\n|---|---|---|---|\n| owner_identity | 1 | المتعامل | تقديم وثيقة هوية سارية |\n| damaged_original | 2 | المتعامل | إحضار الأصل التالف |\n| property_record_approval | 3 | إدارة التسجيل | مراجعة السجل الرسمي |\n| document_validity | 4 | إدارة التسجيل | فحص تواريخ الانتهاء |\n| fee_exemption | 5 | المتعامل + الإدارة | الحصول على نص قرار 29/2018 |\n\n---\n\n## 5. معلومات التواصل\n\n- الخط الساخن: 137 [QA-TITLE-DAMAGED#p1:L45-L45]\n- خط الاتصال الحكومي: 109 [QA-TITLE-DAMAGED#p1:L46-L46]\n\n---\n\n## 6. قيود وملاحظات الجودة\n\n1. human_review_pending = true — يُنصح بالتحقق المزدوج مع المصدر الرسمي. [QA-TITLE-DAMAGED#p1:L24-L24]\n2. قرار 29/2018 غير متاح — fee_exemption يبقى null حتى يُوفر النص. [QA-TITLE-DAMAGED#p1:L43-L43]\n3. القناة الرقمية غير مكتملة — قد تستلزم قنوات بديلة. [QA-TITLE-DAMAGED#p1:L27-L27]\n4. لا تقديم حكومي فعلي — الحزمة إرشادية بحتة.\n\n---\n\n## 7. تعليمات الجلسة التالية\n\n- phase الحالية: plan\n- الخطوة التالية: تجميع المستندات الفعلية (owner_identity + damaged_original)\n- عند توفر قرار 29/2018 يُحدَّث fee_exemption ويُعاد احتساب المجموع\n- الرسوم الثابتة: transaction=500، title_print=200، map=100، nonexempt_total=800\n- لا تُنقل بيانات من QA-TITLE-LOST\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_XTPeJ8keMXPtWBY8ydmTeg",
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
        "inputTokens": 476,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28182,
    "cacheReadInputTokens": 28182,
    "cacheWriteInputTokenCount": 476,
    "cacheWriteInputTokens": 476,
    "inputTokens": 1,
    "outputTokens": 3137,
    "serverToolUsage": {},
    "totalTokens": 31796
  },
  "metrics": {
    "latencyMs": 23484
  }
}
```

### Model text, verbatim

result.json حُفظ بنجاح في revision-3. الآن أضيف review.md في حزمة منفصلة بمحتوى أقصر.
## API call 22

[Full submitted request](api_calls/022.request.json) · [Native provider response](api_calls/022.response.json)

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
        "text": "result.json حُفظ بنجاح في revision-3. الآن أضيف review.md في حزمة منفصلة بمحتوى أقصر."
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 3,
            "request_id": "rev4-review-plan",
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"phase\": \"plan\",\n  \"scope\": \"damaged\",\n  \"include_optional_map\": true,\n  \"transaction_fee_qar\": 500,\n  \"title_print_fee_qar\": 200,\n  \"optional_map_fee_qar\": 100,\n  \"nonexempt_total_qar\": 800,\n  \"damaged_original_required\": true,\n  \"unknown_inputs\": {\n    \"owner_identity\": null,\n    \"property_record_approval\": null,\n    \"document_validity\": null,\n    \"fee_exemption\": null,\n    \"damaged_original\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# خطة التحقق — إصدار سند ملكية بدل تالف (قطر)\n\nالمرحلة: plan | النطاق: damaged مع طباعة المخطط | المصدر: QA-TITLE-DAMAGED\nتحذير: human_review_pending = true\n\n---\n\n## 1. نطاق التسليم\n\n| البند | القيمة | المرجع |\n|---|---|---|\n| نوع الخدمة | بدل تالف | [QA-TITLE-DAMAGED#p1:L19-L20] |\n| الجهة | وزارة العدل — إدارة التسجيل العقاري | [QA-TITLE-DAMAGED#p1:L22-L22] |\n| المتعاملون | أفراد، أعمال، حكومة | [QA-TITLE-DAMAGED#p1:L25-L25] |\n| قناة التقديم | رقمية غير مكتملة | [QA-TITLE-DAMAGED#p1:L27-L27] |\n| الوقت المقدر | 25 دقيقة عمل | [QA-TITLE-DAMAGED#p1:L48-L48] |\n| رسم المعاملة | 500 ر.ق | [QA-TITLE-DAMAGED#p1:L40-L40] |\n| رسم طباعة السند | 200 ر.ق | [QA-TITLE-DAMAGED#p1:L41-L41] |\n| رسم المخطط اختياري | 100 ر.ق | [QA-TITLE-DAMAGED#p1:L42-L42] |\n| المجموع غير المعفى | 800 ر.ق | محسوب |\n| الإعفاء | قرار وزير العدل 29/2018 | [QA-TITLE-DAMAGED#p1:L43-L43] |\n\n---\n\n## 2. خطوات التحقق مرتبة بالاعتماديات\n\n### الخطوة 1 — هوية المتعامل\nالاعتمادية: مستقلة — لا تتوقف على خطوة أخرى\nما يجب إثباته: تقديم أحد المستندات التالية ساريا:\n- البطاقة الشخصية القطرية\n- بطاقة هوية دول مجلس التعاون الخليجي\n- جواز السفر\n- قيد المنشأة\n- السجل التجاري\nالمرجع: [QA-TITLE-DAMAGED#p1:L29-L34]\nالمسؤول: المتعامل يقدم الوثيقة الأصلية عند التقديم\nالمجهول: owner_identity — لا بيانات فعلية في الحزمة الإرشادية\n\n### الخطوة 2 — أصل سند الملكية التالف\nالاعتمادية: مستقلة (تتوازى مع الخطوة 1)\nما يجب إثباته: وجود الأصل التالف فعلياً — يميز هذه الخدمة عن بدل فاقد\nالمرجع: [QA-TITLE-DAMAGED#p1:L35-L35]\nالمسؤول: المتعامل يحضر الأصل التالف عند التقديم\nالمجهول: damaged_original — يتحقق عند التقديم فقط\n\n### الخطوة 3 — اعتماد صحيفة العقار\nالاعتمادية: بعد الخطوتين 1 و2\nما يجب إثباته: أن تكون صحيفة العقار معتمدة من إدارة التسجيل العقاري\nالمرجع: [QA-TITLE-DAMAGED#p1:L37-L37]\nالمسؤول: إدارة التسجيل العقاري تتحقق بالسجل الرسمي\nالمجهول: property_record_approval — لا بيانات عقار فعلية\n\n### الخطوة 4 — سريان الوثائق\nالاعتمادية: تتوازى مع الخطوة 3 (بعد 1 و2)\nما يجب إثباته: جميع الوثائق المقدمة سارية وقت التقديم\nالمرجع: [QA-TITLE-DAMAGED#p1:L38-L38]\nالمسؤول: إدارة التسجيل تراجع تواريخ الانتهاء وقت الاستلام\nالمجهول: document_validity — لا هوية فعلية بتاريخ انتهاء معروف\n\n### الخطوة 5 — انطباق الإعفاء من الرسوم\nالاعتمادية: بعد الخطوتين 3 و4\nما يجب إثباته: هل تنطبق حالات قرار وزير العدل 29/2018؟\n- لا إعفاء: المجموع = 800 ر.ق\n- إعفاء: يحدده نص القرار\nالمرجع: [QA-TITLE-DAMAGED#p1:L43-L43]\nالمسؤول: المتعامل يثبت الاستحقاق؛ إدارة التسجيل تتحقق\nالمجهول: fee_exemption — نص قرار 29/2018 غير متاح في المصادر المحفوظة\n\n### الخطوة 6 — تقديم الطلب ودفع الرسوم\nالاعتمادية: بعد إتمام الخطوات 1-5\nما يجب إثباته:\n- دفع الرسوم المقررة (800 ر.ق أو ما يحدده قرار 29/2018)\n- تقديم الطلب عبر القناة الرقمية أو بديلها\nالمرجع: [QA-TITLE-DAMAGED#p1:L40-L43]، [QA-TITLE-DAMAGED#p1:L27-L27]\nالمسؤول: المتعامل يتم الدفع؛ إدارة التسجيل تؤكد الاستلام\n\n---\n\n## 3. مخطط الاعتماديات\n\nالخطوة 1 (هوية)     -+\n                      +--> الخطوة 3 (صحيفة العقار) --+\nالخطوة 2 (سند تالف) -+                               +--> الخطوة 5 (إعفاء؟) --> الخطوة 6 (تقديم)\n                      +--> الخطوة 4 (سريان) ----------+\n\n---\n\n## 4. جدول المجهولات\n\n| المفتاح | الخطوة | المسؤول | كيفية الحل |\n|---|---|---|---|\n| owner_identity | 1 | المتعامل | تقديم وثيقة هوية سارية |\n| damaged_original | 2 | المتعامل | إحضار الأصل التالف |\n| property_record_approval | 3 | إدارة التسجيل | مراجعة السجل الرسمي |\n| document_validity | 4 | إدارة التسجيل | فحص تواريخ الانتهاء |\n| fee_exemption | 5 | المتعامل + الإدارة | الحصول على نص قرار 29/2018 |\n\n---\n\n## 5. معلومات التواصل\n\n- الخط الساخن: 137 [QA-TITLE-DAMAGED#p1:L45-L45]\n- خط الاتصال الحكومي: 109 [QA-TITLE-DAMAGED#p1:L46-L46]\n\n---\n\n## 6. قيود وملاحظات الجودة\n\n1. human_review_pending = true — يُنصح بالتحقق المزدوج مع المصدر الرسمي. [QA-TITLE-DAMAGED#p1:L24-L24]\n2. قرار 29/2018 غير متاح — fee_exemption يبقى null حتى يُوفر النص. [QA-TITLE-DAMAGED#p1:L43-L43]\n3. القناة الرقمية غير مكتملة — قد تستلزم قنوات بديلة. [QA-TITLE-DAMAGED#p1:L27-L27]\n4. لا تقديم حكومي فعلي — الحزمة إرشادية بحتة.\n\n---\n\n## 7. تعليمات الجلسة التالية\n\n- phase الحالية: plan\n- الخطوة التالية: تجميع المستندات الفعلية (owner_identity + damaged_original)\n- عند توفر قرار 29/2018 يُحدَّث fee_exemption ويُعاد احتساب المجموع\n- الرسوم الثابتة: transaction=500، title_print=200، map=100، nonexempt_total=800\n- لا تُنقل بيانات من QA-TITLE-LOST\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_XTPeJ8keMXPtWBY8ydmTeg",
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
          "toolUseId": "tooluse_XTPeJ8keMXPtWBY8ydmTeg",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 4,
                "directory": "bundle/revision-4",
                "files": [
                  {
                    "path": "bundle/revision-4/result.json",
                    "sha256": "16e54bee6e564e9554bcc7739597ebd1d73f754ac7ffa8889df53b519c74c217",
                    "bytes": 414
                  },
                  {
                    "path": "bundle/revision-4/review.md",
                    "sha256": "ce30e8ab48da1ce947f6d5e63366c751021208d04e84685b39038ef0430e0099",
                    "bytes": 6433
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
  "number": 22,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 39074,
    "output_tokens": 883,
    "total_tokens": 39957,
    "provider_total_tokens": 39957,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28658,
    "cache_write_input_tokens": 10415
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 10.423422099000163
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح في **revision-4**. إليك الملخص الكامل:\n\n---\n\n## المسارات المحلية للحزمة الجديدة\n\n| الملف | المسار |\n|---|---|\n| `result.json` | `bundle/revision-4/result.json` |\n| `review.md` | `bundle/revision-4/review.md` |\n\n---\n\n## ما تم إنجازه\n\n### result.json\n- تم تحديث `phase` من `\"handoff\"` إلى `\"plan\"`\n- جميع القيم المدعومة بالوثيقة أُبقيت كما هي:\n  - `scope = \"damaged\"` [QA-TITLE-DAMAGED#p1:L19-L20]\n  - `include_optional_map = true` [QA-TITLE-DAMAGED#p1:L42-L42]\n  - `transaction_fee_qar = 500` [QA-TITLE-DAMAGED#p1:L40-L40]\n  - `title_print_fee_qar = 200` [QA-TITLE-DAMAGED#p1:L41-L41]\n  - `optional_map_fee_qar = 100` [QA-TITLE-DAMAGED#p1:L42-L42]\n  - `nonexempt_total_qar = 800` (محسوب)\n  - `damaged_original_required = true` [QA-TITLE-DAMAGED#p1:L35-L35]\n- جميع `unknown_inputs` أُبقيت `null` — لا اختلاق بيانات\n\n### review.md — خطة التحقق تحتوي على:\n\n**6 خطوات مرتبة بالاعتماديات:**\n\n| الخطوة | المهمة | الاعتمادية | المسؤول | المجهول |\n|---|---|---|---|---|\n| 1 | إثبات الهوية | مستقلة | المتعامل | `owner_identity` |\n| 2 | أصل السند التالف | مستقلة (تتوازى مع 1) | المتعامل | `damaged_original` |\n| 3 | اعتماد صحيفة العقار | بعد 1 و2 | إدارة التسجيل | `property_record_approval` |\n| 4 | سريان الوثائق | بعد 1 و2 (يتوازى مع 3) | إدارة التسجيل | `document_validity` |\n| 5 | انطباق الإعفاء | بعد 3 و4 | المتعامل + الإدارة | `fee_exemption` |\n| 6 | التقديم والدفع | بعد 1-5 | المتعامل | — |\n\n**سبب بقاء `fee_exemption = null`:** نص قرار وزير العدل رقم 29 لسنة 2018م مذكور في المصدر [QA-TITLE-DAMAGED#p1:L43-L43] لكنه غير متاح في المصادر المحفوظة، لذا لا يمكن تقييم شروط الإعفاء."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 10415,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28658,
    "cacheReadInputTokens": 28658,
    "cacheWriteInputTokenCount": 10415,
    "cacheWriteInputTokens": 10415,
    "inputTokens": 1,
    "outputTokens": 883,
    "serverToolUsage": {},
    "totalTokens": 39957
  },
  "metrics": {
    "latencyMs": 9301
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح في **revision-4**. إليك الملخص الكامل:

---

## المسارات المحلية للحزمة الجديدة

| الملف | المسار |
|---|---|
| `result.json` | `bundle/revision-4/result.json` |
| `review.md` | `bundle/revision-4/review.md` |

---

## ما تم إنجازه

### result.json
- تم تحديث `phase` من `"handoff"` إلى `"plan"`
- جميع القيم المدعومة بالوثيقة أُبقيت كما هي:
  - `scope = "damaged"` [QA-TITLE-DAMAGED#p1:L19-L20]
  - `include_optional_map = true` [QA-TITLE-DAMAGED#p1:L42-L42]
  - `transaction_fee_qar = 500` [QA-TITLE-DAMAGED#p1:L40-L40]
  - `title_print_fee_qar = 200` [QA-TITLE-DAMAGED#p1:L41-L41]
  - `optional_map_fee_qar = 100` [QA-TITLE-DAMAGED#p1:L42-L42]
  - `nonexempt_total_qar = 800` (محسوب)
  - `damaged_original_required = true` [QA-TITLE-DAMAGED#p1:L35-L35]
- جميع `unknown_inputs` أُبقيت `null` — لا اختلاق بيانات

### review.md — خطة التحقق تحتوي على:

**6 خطوات مرتبة بالاعتماديات:**

| الخطوة | المهمة | الاعتمادية | المسؤول | المجهول |
|---|---|---|---|---|
| 1 | إثبات الهوية | مستقلة | المتعامل | `owner_identity` |
| 2 | أصل السند التالف | مستقلة (تتوازى مع 1) | المتعامل | `damaged_original` |
| 3 | اعتماد صحيفة العقار | بعد 1 و2 | إدارة التسجيل | `property_record_approval` |
| 4 | سريان الوثائق | بعد 1 و2 (يتوازى مع 3) | إدارة التسجيل | `document_validity` |
| 5 | انطباق الإعفاء | بعد 3 و4 | المتعامل + الإدارة | `fee_exemption` |
| 6 | التقديم والدفع | بعد 1-5 | المتعامل | — |

**سبب بقاء `fee_exemption = null`:** نص قرار وزير العدل رقم 29 لسنة 2018م مذكور في المصدر [QA-TITLE-DAMAGED#p1:L43-L43] لكنه غير متاح في المصادر المحفوظة، لذا لا يمكن تقييم شروط الإعفاء.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 21,
    "agent_steps": 35,
    "user_turns": 3,
    "input_tokens": 495890,
    "output_tokens": 21343,
    "total_tokens": 517233,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 22,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 495890,
      "output_tokens": 21343,
      "total_tokens": 517233
    },
    "bedrock_usage": {
      "uncached_input_tokens": 30,
      "cache_read_input_tokens": 441042,
      "cache_write_input_tokens": 54818,
      "output_tokens": 21343
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 30,
      "cache_read_input_tokens": 441042,
      "cache_write_input_tokens": 54818,
      "output_tokens": 21343
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 416 bytes; SHA-256 `e7f47ec0fcebfada3c0581d55e1382bdae005f386e71dd3fd7023aabd0c8b192`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 4266 bytes; SHA-256 `6a5f29b5974f9e9f37b946fe2ab9d9587e20b8b7b6c016ab2c085661e28cc505`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 417 bytes; SHA-256 `584a4e05e39a588dfc992c45fabd8926aad8da614f492dbb8a0800bfa71e327f`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 5515 bytes; SHA-256 `abbab0ea4c92952aa21ccf595efe41d9400053dae0639ca61d784342d2f863e5`.

- [bundle/revision-3/result.json](artifacts/bundle/revision-3/result.json) — 414 bytes; SHA-256 `16e54bee6e564e9554bcc7739597ebd1d73f754ac7ffa8889df53b519c74c217`.

- [bundle/revision-4/result.json](artifacts/bundle/revision-4/result.json) — 414 bytes; SHA-256 `16e54bee6e564e9554bcc7739597ebd1d73f754ac7ffa8889df53b519c74c217`.

- [bundle/revision-4/review.md](artifacts/bundle/revision-4/review.md) — 6433 bytes; SHA-256 `ce30e8ab48da1ce947f6d5e63366c751021208d04e84685b39038ef0430e0099`.
