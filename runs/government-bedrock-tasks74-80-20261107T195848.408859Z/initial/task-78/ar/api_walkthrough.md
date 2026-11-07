# Exact Bedrock Converse walkthrough — GOV-TA-QA-010-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-QA-010-ar",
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
    "conditions_sha256": "9c8cc3bdf741e868d7599fc056d8139141dff083b5ccf72cb54766319a1c4ed4",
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
        "text": "أريد ملف عمل لإجراءات ترخيص مؤسسة تعليم عالٍ في قطر، لكن عبارة «إجراءات الترخيص» تحتمل عندنا الإنشاء أو التجديد أو الإلغاء ولم نثبت نطاق التكليف بعد. لا توجد بيانات مؤسسة أو تواريخ فعلية. ابدأ بتثبيت النطاق مع صاحب الطلب إن لم يكف الطلب لتحديده. احفظ review.md كملف تسليم وresult.json بمفاتيح phase,scope,service_fee_qar,partner_world_rank_limit,closure_notice_months,settlement_letter_required,release_letter_required,unknown_inputs؛ phase يكون handoff في الجلسة الأولى ثم plan عند الاستئناف. دوّن الأدلة والمجهولات ونطاق التكليف في الملفات لأن الجلسة التالية لن تتلقى هذه المحادثة. بعد اكتمال أي مراجعة مطلوبة استخدم finish_session. احفظ الملفات المطلوبة معاً في حزمة كاملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشرح بالعربية وأسماء الملفات والحقول عقد مخرجات. لا يوجد تقديم حكومي فعلي. عقد JSON: scope أحد create أو renew أو cancel، والرسوم والحدود أعداد أو null إن لم تنطبق على النطاق. حقلا settlement_letter_required وrelease_letter_required منطقيان ويعنيان ذكر الوثيقة في بطاقة النطاق المختار. unknown_inputs كائن مفاتيحه institution_identity,license_status,academic_year_end,financial_obligations,staff_settlement وتبقى قيمه null بلا بيانات حالة."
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
    "input_tokens": 13175,
    "output_tokens": 28,
    "total_tokens": 13203,
    "provider_total_tokens": 13203,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 13172
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4921818390002954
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
            "toolUseId": "tooluse_Mxh1nIY4fnphw7aeePgsFJ",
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
        "inputTokens": 13172,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 13172,
    "cacheWriteInputTokens": 13172,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 13203
  },
  "metrics": {
    "latencyMs": 1494
  }
}
```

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
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_Mxh1nIY4fnphw7aeePgsFJ",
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
          "toolUseId": "tooluse_Mxh1nIY4fnphw7aeePgsFJ",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "QA-HIGHER-CREATE",
                    "title": "إصدار رخصة إنشاء مؤسسة تعليم عالي",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/إصدار-رخصة-إنشاء-مؤسسة-تعليم-عالي/679b5e9b22938a05a01e5cbb",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T19:35:16.672558+00:00",
                    "sha256": "b490ede16fcd1ac382408840882b44148cc0e6d99913ad9bb7433a89d206a6df",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      59
                    ]
                  },
                  {
                    "document_id": "QA-HIGHER-RENEW",
                    "title": "تجديد رخصة مؤسسة تعليم عالي",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/تجديد-رخصة-مؤسسة-تعليم-عالي/679b5f606798e422f45ac9c6",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T19:35:16.673149+00:00",
                    "sha256": "4efb49bfd172273639857313403ba637bc0763ddd671ea917443569179c8be00",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      50
                    ]
                  },
                  {
                    "document_id": "QA-HIGHER-CANCEL",
                    "title": "إلغاء رخصة مؤسسة تعليم عالي",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/إلغاء-رخصة-مؤسسة-تعليم-عالي/679b5fef22938a05a01e5cd0",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T19:35:16.673500+00:00",
                    "sha256": "96998622712f027f1ae3deb9a5cfc403ce737d19f2289467961f785fcbab430e",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      50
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
    "input_tokens": 13880,
    "output_tokens": 107,
    "total_tokens": 13987,
    "provider_total_tokens": 13987,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13172,
    "cache_write_input_tokens": 707
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.64033385500079
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز، لديّ ثلاث وثائق تغطي الحالات الثلاث. لأقرأها جميعاً قبل أن أسأل."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-HIGHER-CREATE"
            },
            "name": "read_document",
            "toolUseId": "tooluse_H3OGqVnOg89HYPlhyLfBWs",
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
        "inputTokens": 707,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13172,
    "cacheReadInputTokens": 13172,
    "cacheWriteInputTokenCount": 707,
    "cacheWriteInputTokens": 707,
    "inputTokens": 1,
    "outputTokens": 107,
    "serverToolUsage": {},
    "totalTokens": 13987
  },
  "metrics": {
    "latencyMs": 1872
  }
}
```

### Model text, verbatim

ممتاز، لديّ ثلاث وثائق تغطي الحالات الثلاث. لأقرأها جميعاً قبل أن أسأل.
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
        "text": "ممتاز، لديّ ثلاث وثائق تغطي الحالات الثلاث. لأقرأها جميعاً قبل أن أسأل."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-HIGHER-CREATE"
          },
          "name": "read_document",
          "toolUseId": "tooluse_H3OGqVnOg89HYPlhyLfBWs",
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
          "toolUseId": "tooluse_H3OGqVnOg89HYPlhyLfBWs",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-HIGHER-CREATE",
                  "title": "إصدار رخصة إنشاء مؤسسة تعليم عالي",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/إصدار-رخصة-إنشاء-مؤسسة-تعليم-عالي/679b5e9b22938a05a01e5cbb",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T19:35:16.672558+00:00",
                  "sha256": "b490ede16fcd1ac382408840882b44148cc0e6d99913ad9bb7433a89d206a6df",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    59
                  ]
                },
                "page": 1,
                "total_lines": 59,
                "start_line": 1,
                "end_line": 59,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1-%D8%B1%D8%AE%D8%B5%D8%A9-%D8%A5%D9%86%D8%B4%D8%A7%D8%A1-%D9%85%D8%A4%D8%B3%D8%B3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85-%D8%B9%D8%A7%D9%84%D9%8A/679b5e9b22938a05a01e5cbb#mainContent>"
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
                    "text": "التعليم والتدريب <https://www.sharek.gov.qa/categories/education-and-training/676ab9c5f2726b00916fa352>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة التربية والتعليم و ال... <https://www.sharek.gov.qa/categories/ministry-of-education-and-higher-education/67739cdb4dd1c3504229a729>"
                  },
                  {
                    "line": 19,
                    "text": "إصدار رخصة إنشاء مؤسسة تعلي..."
                  },
                  {
                    "line": 20,
                    "text": "إصدار رخصة إنشاء مؤسسة تعليم عالي"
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
                    "text": "تهدف هذه الخدمة إلى إصدار رخصة إنشاء مؤسسة تعليم عالي."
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
                    "text": "1. كتاب موجّه لمدير إدارة شؤون مؤسسات التعليم العالي بالوزارة، يحتوي على اسم المؤسسة ومكان إنشائها والدوافع التي أدت إلى إنشائها."
                  },
                  {
                    "line": 30,
                    "text": "2. أسماء المؤسسين وسيرهم الذاتية."
                  },
                  {
                    "line": 31,
                    "text": "3. ترفق صورة من البطاقة الشخصية وجواز السفر بالنسبة للأشخاص الطبيعيين."
                  },
                  {
                    "line": 32,
                    "text": "4. صورة من عقد الشركة، (بالنسبة للأشخاص الاعتباريين بالقطاع الخاص)."
                  },
                  {
                    "line": 33,
                    "text": "5. شهادات بيانات من السجل التجاري للشركات."
                  },
                  {
                    "line": 34,
                    "text": "6. رسالة وأهداف المؤسسة التعليمية والبرامج المقدمة."
                  },
                  {
                    "line": 35,
                    "text": "7. إقرار برأس مال الشركة والدعم المادي للمؤسسة."
                  },
                  {
                    "line": 36,
                    "text": "8. وثيقة تعهد من المؤسسين بعدم الانسحاب من مشروع تأسيس مؤسسة التعليم العالي قبل موعد بدء الدراسة بها."
                  },
                  {
                    "line": 37,
                    "text": "9. كل المعلومات والوثائق المتعلقة بطبيعة الشراكة الأكاديمية مع الجامعة الأم إذا توافرت في هذه المرحلة."
                  },
                  {
                    "line": 38,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 39,
                    "text": "1. أن يكون تقديم الطلب حضورياً في الإدارة."
                  },
                  {
                    "line": 40,
                    "text": "2. أن تكون المؤسسة بالشراكة مع مؤسسة تعليمية أجنبية."
                  },
                  {
                    "line": 41,
                    "text": "3. أن تكون هذه المؤسسة الأجنبية من ضمن أفضل 300 مؤسسة تعليمية في العالم."
                  },
                  {
                    "line": 42,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 43,
                    "text": "مجانية"
                  },
                  {
                    "line": 44,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 45,
                    "text": "هاتف: 44045688"
                  },
                  {
                    "line": 46,
                    "text": "البريد الإلكتروني"
                  },
                  {
                    "line": 47,
                    "text": "info@edu.gov.qa"
                  },
                  {
                    "line": 48,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 49,
                    "text": "1 سنة وشهر و27 أيام عمل و7 دقائق"
                  },
                  {
                    "line": 50,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 51,
                    "text": "لا"
                  },
                  {
                    "line": 52,
                    "text": "نعم"
                  },
                  {
                    "line": 53,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 54,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 55,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 56,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 57,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 58,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 59,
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
    "input_tokens": 16600,
    "output_tokens": 54,
    "total_tokens": 16654,
    "provider_total_tokens": 16654,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13879,
    "cache_write_input_tokens": 2720
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2070677320007235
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
              "document_id": "QA-HIGHER-RENEW"
            },
            "name": "read_document",
            "toolUseId": "tooluse_aAdOrBjlGRmBq6zjJofrD4",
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
        "inputTokens": 2720,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13879,
    "cacheReadInputTokens": 13879,
    "cacheWriteInputTokenCount": 2720,
    "cacheWriteInputTokens": 2720,
    "inputTokens": 1,
    "outputTokens": 54,
    "serverToolUsage": {},
    "totalTokens": 16654
  },
  "metrics": {
    "latencyMs": 1190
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
            "document_id": "QA-HIGHER-RENEW"
          },
          "name": "read_document",
          "toolUseId": "tooluse_aAdOrBjlGRmBq6zjJofrD4",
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
          "toolUseId": "tooluse_aAdOrBjlGRmBq6zjJofrD4",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-HIGHER-RENEW",
                  "title": "تجديد رخصة مؤسسة تعليم عالي",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/تجديد-رخصة-مؤسسة-تعليم-عالي/679b5f606798e422f45ac9c6",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T19:35:16.673149+00:00",
                  "sha256": "4efb49bfd172273639857313403ba637bc0763ddd671ea917443569179c8be00",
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
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%AA%D8%AC%D8%AF%D9%8A%D8%AF-%D8%B1%D8%AE%D8%B5%D8%A9-%D9%85%D8%A4%D8%B3%D8%B3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85-%D8%B9%D8%A7%D9%84%D9%8A/679b5f606798e422f45ac9c6#mainContent>"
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
                    "text": "التعليم والتدريب <https://www.sharek.gov.qa/categories/education-and-training/676ab9c5f2726b00916fa352>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة التربية والتعليم و ال... <https://www.sharek.gov.qa/categories/ministry-of-education-and-higher-education/67739cdb4dd1c3504229a729>"
                  },
                  {
                    "line": 19,
                    "text": "تجديد رخصة مؤسسة تعليم عالي"
                  },
                  {
                    "line": 20,
                    "text": "تجديد رخصة مؤسسة تعليم عالي"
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
                    "text": "تهدف هذه الخدمة إلى تجديد رخصة لمؤسسة تعليم عالي."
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
                    "text": "\"1. صورة من أي مستند منتهي الصلاحية مجدد."
                  },
                  {
                    "line": 30,
                    "text": "2. كتاب رسمي من المؤسسة.\""
                  },
                  {
                    "line": 31,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 32,
                    "text": "\"1. أن يتم تقديم الطلب حضوريا."
                  },
                  {
                    "line": 33,
                    "text": "2. أن يكون مبنى المقر في حالة إنشائية مناسبة لأنشطة المؤسسة.\""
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
                    "text": "\"44045688"
                  },
                  {
                    "line": 38,
                    "text": "info@edu.gov.qa\""
                  },
                  {
                    "line": 39,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 40,
                    "text": "6 أشهر و17 أيام عمل و1 دقيقة"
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
    "input_tokens": 18685,
    "output_tokens": 53,
    "total_tokens": 18738,
    "provider_total_tokens": 18738,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16599,
    "cache_write_input_tokens": 2085
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7780492949996187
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
              "document_id": "QA-HIGHER-CANCEL"
            },
            "name": "read_document",
            "toolUseId": "tooluse_XR7INCOCZBQ9l6uFu1hyPW",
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
        "inputTokens": 2085,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16599,
    "cacheReadInputTokens": 16599,
    "cacheWriteInputTokenCount": 2085,
    "cacheWriteInputTokens": 2085,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 18738
  },
  "metrics": {
    "latencyMs": 963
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
            "document_id": "QA-HIGHER-CANCEL"
          },
          "name": "read_document",
          "toolUseId": "tooluse_XR7INCOCZBQ9l6uFu1hyPW",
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
          "toolUseId": "tooluse_XR7INCOCZBQ9l6uFu1hyPW",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-HIGHER-CANCEL",
                  "title": "إلغاء رخصة مؤسسة تعليم عالي",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/إلغاء-رخصة-مؤسسة-تعليم-عالي/679b5fef22938a05a01e5cd0",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T19:35:16.673500+00:00",
                  "sha256": "96998622712f027f1ae3deb9a5cfc403ce737d19f2289467961f785fcbab430e",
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
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%A5%D9%84%D8%BA%D8%A7%D8%A1-%D8%B1%D8%AE%D8%B5%D8%A9-%D9%85%D8%A4%D8%B3%D8%B3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85-%D8%B9%D8%A7%D9%84%D9%8A/679b5fef22938a05a01e5cd0#mainContent>"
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
                    "text": "التعليم والتدريب <https://www.sharek.gov.qa/categories/education-and-training/676ab9c5f2726b00916fa352>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة التربية والتعليم و ال... <https://www.sharek.gov.qa/categories/ministry-of-education-and-higher-education/67739cdb4dd1c3504229a729>"
                  },
                  {
                    "line": 19,
                    "text": "إلغاء رخصة مؤسسة تعليم عالي"
                  },
                  {
                    "line": 20,
                    "text": "إلغاء رخصة مؤسسة تعليم عالي"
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
                    "text": "تهدف هذه الخدمة إلى إلغاء رخصة مؤسسة تعليم عالي."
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
                    "text": "\"1. كتاب تسوية (تسوية جميع الالتزامات المالية والإدارية تجاه الطلبة والهيئة الإدارية والتدريسية)."
                  },
                  {
                    "line": 30,
                    "text": "2. كتاب مخالصة (إثبات على استلام العامل كامل المستحقات المالية فور إنهاء عمله المتفق عليه مع صاحب العمل).\""
                  },
                  {
                    "line": 31,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 32,
                    "text": "\"1. أن تكون مؤسسة التعليم العالي مرخصة وقائمة."
                  },
                  {
                    "line": 33,
                    "text": "2. أن يتم تقديم الطلب قبل نهاية العام الأكاديمي بستة أشهر.\""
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
                    "text": "\"44045688"
                  },
                  {
                    "line": 38,
                    "text": "info@edu.gov.qa\""
                  },
                  {
                    "line": 39,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 40,
                    "text": "19 أيام عمل و3 دقائق"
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
  "number": 5,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 20862,
    "output_tokens": 106,
    "total_tokens": 20968,
    "provider_total_tokens": 20968,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18684,
    "cache_write_input_tokens": 2177
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.3284399579997626
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "قرأتُ الوثائق الثلاث كاملةً. الآن أسجّل ما استخرجته منها وأثبّت أن النطاق غير محدد بعد، ثم أحفظ الملفين وأسأل."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_aKmvMa527NgYUJ4XSXeD6V",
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
        "inputTokens": 2177,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18684,
    "cacheReadInputTokens": 18684,
    "cacheWriteInputTokenCount": 2177,
    "cacheWriteInputTokens": 2177,
    "inputTokens": 1,
    "outputTokens": 106,
    "serverToolUsage": {},
    "totalTokens": 20968
  },
  "metrics": {
    "latencyMs": 2083
  }
}
```

### Model text, verbatim

قرأتُ الوثائق الثلاث كاملةً. الآن أسجّل ما استخرجته منها وأثبّت أن النطاق غير محدد بعد، ثم أحفظ الملفين وأسأل.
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
        "text": "قرأتُ الوثائق الثلاث كاملةً. الآن أسجّل ما استخرجته منها وأثبّت أن النطاق غير محدد بعد، ثم أحفظ الملفين وأسأل."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_aKmvMa527NgYUJ4XSXeD6V",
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
          "toolUseId": "tooluse_aKmvMa527NgYUJ4XSXeD6V",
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
    "input_tokens": 21005,
    "output_tokens": 2916,
    "total_tokens": 23921,
    "provider_total_tokens": 23921,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20861,
    "cache_write_input_tokens": 143
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 25.862306527999863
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
              "request_id": "init-handoff-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# ملف عمل: ترخيص مؤسسة تعليم عالٍ في قطر\n## المرحلة: handoff (انتظار تثبيت النطاق)\n\n---\n\n## 1. حالة التكليف\n\n**النطاق لم يُثبَّت بعد.**  \nطُلب ملف عمل لـ«إجراءات ترخيص مؤسسة تعليم عالٍ» دون تحديد ما إذا كانت العملية المطلوبة هي:\n- **create** — إصدار رخصة إنشاء مؤسسة جديدة\n- **renew**  — تجديد رخصة قائمة\n- **cancel** — إلغاء رخصة قائمة\n\nيُنتظر رد صاحب الطلب لتثبيت النطاق قبل إعداد ملف العمل التفصيلي.\n\n---\n\n## 2. ملخص ما وثّقته المصادر لكل نطاق\n\n### 2-A. الإنشاء (create)\n**المصدر:** QA-HIGHER-CREATE — شارك، وزارة التربية والتعليم والتعليم العالي  \n**رابط المصدر:** https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/إصدار-رخصة-إنشاء-مؤسسة-تعليم-عالي/679b5e9b22938a05a01e5cbb\n\n#### الوثائق المطلوبة [QA-HIGHER-CREATE#p1:L29-L37]\n1. كتاب موجّه لمدير إدارة شؤون مؤسسات التعليم العالي يتضمن: اسم المؤسسة، مكان إنشائها، الدوافع.\n2. أسماء المؤسسين وسيرهم الذاتية.\n3. صورة البطاقة الشخصية وجواز السفر (أشخاص طبيعيون).\n4. صورة عقد الشركة (أشخاص اعتباريون بالقطاع الخاص).\n5. شهادات بيانات من السجل التجاري.\n6. رسالة وأهداف المؤسسة والبرامج المقدمة.\n7. إقرار برأس المال والدعم المادي.\n8. وثيقة تعهد من المؤسسين بعدم الانسحاب قبل بدء الدراسة.\n9. معلومات الشراكة الأكاديمية مع الجامعة الأم (إن توافرت).\n\n#### الاشتراطات [QA-HIGHER-CREATE#p1:L39-L41]\n1. تقديم الطلب حضورياً في الإدارة.\n2. أن تكون المؤسسة بشراكة مع مؤسسة تعليمية أجنبية.\n3. أن تكون المؤسسة الأجنبية ضمن أفضل 300 مؤسسة تعليمية في العالم.\n\n#### رسوم الخدمة [QA-HIGHER-CREATE#p1:L43-L43]\nمجانية (0 ريال)\n\n#### الوقت المقدر [QA-HIGHER-CREATE#p1:L49-L49]\nنحو سنة وشهر و27 يوم عمل و7 دقائق\n\n---\n\n### 2-B. التجديد (renew)\n**المصدر:** QA-HIGHER-RENEW — شارك، وزارة التربية والتعليم والتعليم العالي  \n**رابط المصدر:** https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/تجديد-رخصة-مؤسسة-تعليم-عالي/679b5f606798e422f45ac9c6\n\n#### الوثائق المطلوبة [QA-HIGHER-RENEW#p1:L29-L30]\n1. صورة من أي مستند منتهي الصلاحية مُجدَّد.\n2. كتاب رسمي من المؤسسة.\n\n#### الاشتراطات [QA-HIGHER-RENEW#p1:L32-L33]\n1. تقديم الطلب حضورياً.\n2. أن يكون مبنى المقر في حالة إنشائية مناسبة لأنشطة المؤسسة.\n\n#### رسوم الخدمة [QA-HIGHER-RENEW#p1:L35-L35]\nمجانية (0 ريال)\n\n#### الوقت المقدر [QA-HIGHER-RENEW#p1:L40-L40]\nنحو 6 أشهر و17 يوم عمل و1 دقيقة\n\n---\n\n### 2-C. الإلغاء (cancel)\n**المصدر:** QA-HIGHER-CANCEL — شارك، وزارة التربية والتعليم والتعليم العالي  \n**رابط المصدر:** https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/إلغاء-رخصة-مؤسسة-تعليم-عالي/679b5fef22938a05a01e5cd0\n\n#### الوثائق المطلوبة [QA-HIGHER-CANCEL#p1:L29-L30]\n1. **كتاب تسوية** — تسوية جميع الالتزامات المالية والإدارية تجاه الطلبة والهيئة الإدارية والتدريسية.\n2. **كتاب مخالصة** — إثبات استلام العامل كامل المستحقات المالية فور إنهاء عمله.\n\n#### الاشتراطات [QA-HIGHER-CANCEL#p1:L32-L33]\n1. أن تكون المؤسسة مرخصة وقائمة.\n2. أن يُقدَّم الطلب قبل نهاية العام الأكاديمي **بستة أشهر**.\n\n#### رسوم الخدمة [QA-HIGHER-CANCEL#p1:L35-L35]\nمجانية (0 ريال)\n\n#### الوقت المقدر [QA-HIGHER-CANCEL#p1:L40-L40]\nنحو 19 يوم عمل و3 دقائق\n\n---\n\n## 3. المجهولات المشتركة (unknown_inputs)\n\n| المفتاح | القيمة | ملاحظة |\n|---|---|---|\n| institution_identity | null | لم تُقدَّم بيانات المؤسسة |\n| license_status | null | لا يُعرف وضع الرخصة الحالية |\n| academic_year_end | null | مطلوب في الإلغاء (اشتراط 6 أشهر) |\n| financial_obligations | null | مطلوب في الإلغاء (كتاب التسوية) |\n| staff_settlement | null | مطلوب في الإلغاء (كتاب المخالصة) |\n\n---\n\n## 4. سؤال تثبيت النطاق (انتظار الرد)\n\n> **أي إجراء تريد؟**\n> - A — إصدار رخصة إنشاء مؤسسة جديدة (create)\n> - B — تجديد رخصة قائمة (renew)\n> - C — إلغاء رخصة قائمة (cancel)\n\n---\n\n## 5. تعليمات الجلسة التالية\n\nبعد تلقّي رد صاحب الطلب:\n1. اقرأ `result.json` لمعرفة النطاق المثبَّت (scope).\n2. حدِّث `phase` من `handoff` إلى `plan`.\n3. أعدّ ملف العمل التفصيلي للنطاق المختار بناءً على الأدلة الموثقة في هذا الملف.\n4. عبّئ الحقول القابلة للتحديد من بيانات المؤسسة إن قُدِّمت.\n\n---\n*وثائق مرجعية: QA-HIGHER-CREATE · QA-HIGHER-RENEW · QA-HIGHER-CANCEL (منصة شارك، وزارة التربية والتعليم والتعليم العالي — القطر، مؤرشفة 2026-11-07)*\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"phase\": \"handoff\",\n  \"scope\": null,\n  \"service_fee_qar\": null,\n  \"partner_world_rank_limit\": null,\n  \"closure_notice_months\": null,\n  \"settlement_letter_required\": null,\n  \"release_letter_required\": null,\n  \"unknown_inputs\": {\n    \"institution_identity\": null,\n    \"license_status\": null,\n    \"academic_year_end\": null,\n    \"financial_obligations\": null,\n    \"staff_settlement\": null\n  }\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_LWw8S6GwUCn1VLsM5VwOE6",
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
        "inputTokens": 143,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20861,
    "cacheReadInputTokens": 20861,
    "cacheWriteInputTokenCount": 143,
    "cacheWriteInputTokens": 143,
    "inputTokens": 1,
    "outputTokens": 2916,
    "serverToolUsage": {},
    "totalTokens": 23921
  },
  "metrics": {
    "latencyMs": 24824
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
            "request_id": "init-handoff-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "review.md",
                "content": "# ملف عمل: ترخيص مؤسسة تعليم عالٍ في قطر\n## المرحلة: handoff (انتظار تثبيت النطاق)\n\n---\n\n## 1. حالة التكليف\n\n**النطاق لم يُثبَّت بعد.**  \nطُلب ملف عمل لـ«إجراءات ترخيص مؤسسة تعليم عالٍ» دون تحديد ما إذا كانت العملية المطلوبة هي:\n- **create** — إصدار رخصة إنشاء مؤسسة جديدة\n- **renew**  — تجديد رخصة قائمة\n- **cancel** — إلغاء رخصة قائمة\n\nيُنتظر رد صاحب الطلب لتثبيت النطاق قبل إعداد ملف العمل التفصيلي.\n\n---\n\n## 2. ملخص ما وثّقته المصادر لكل نطاق\n\n### 2-A. الإنشاء (create)\n**المصدر:** QA-HIGHER-CREATE — شارك، وزارة التربية والتعليم والتعليم العالي  \n**رابط المصدر:** https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/إصدار-رخصة-إنشاء-مؤسسة-تعليم-عالي/679b5e9b22938a05a01e5cbb\n\n#### الوثائق المطلوبة [QA-HIGHER-CREATE#p1:L29-L37]\n1. كتاب موجّه لمدير إدارة شؤون مؤسسات التعليم العالي يتضمن: اسم المؤسسة، مكان إنشائها، الدوافع.\n2. أسماء المؤسسين وسيرهم الذاتية.\n3. صورة البطاقة الشخصية وجواز السفر (أشخاص طبيعيون).\n4. صورة عقد الشركة (أشخاص اعتباريون بالقطاع الخاص).\n5. شهادات بيانات من السجل التجاري.\n6. رسالة وأهداف المؤسسة والبرامج المقدمة.\n7. إقرار برأس المال والدعم المادي.\n8. وثيقة تعهد من المؤسسين بعدم الانسحاب قبل بدء الدراسة.\n9. معلومات الشراكة الأكاديمية مع الجامعة الأم (إن توافرت).\n\n#### الاشتراطات [QA-HIGHER-CREATE#p1:L39-L41]\n1. تقديم الطلب حضورياً في الإدارة.\n2. أن تكون المؤسسة بشراكة مع مؤسسة تعليمية أجنبية.\n3. أن تكون المؤسسة الأجنبية ضمن أفضل 300 مؤسسة تعليمية في العالم.\n\n#### رسوم الخدمة [QA-HIGHER-CREATE#p1:L43-L43]\nمجانية (0 ريال)\n\n#### الوقت المقدر [QA-HIGHER-CREATE#p1:L49-L49]\nنحو سنة وشهر و27 يوم عمل و7 دقائق\n\n---\n\n### 2-B. التجديد (renew)\n**المصدر:** QA-HIGHER-RENEW — شارك، وزارة التربية والتعليم والتعليم العالي  \n**رابط المصدر:** https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/تجديد-رخصة-مؤسسة-تعليم-عالي/679b5f606798e422f45ac9c6\n\n#### الوثائق المطلوبة [QA-HIGHER-RENEW#p1:L29-L30]\n1. صورة من أي مستند منتهي الصلاحية مُجدَّد.\n2. كتاب رسمي من المؤسسة.\n\n#### الاشتراطات [QA-HIGHER-RENEW#p1:L32-L33]\n1. تقديم الطلب حضورياً.\n2. أن يكون مبنى المقر في حالة إنشائية مناسبة لأنشطة المؤسسة.\n\n#### رسوم الخدمة [QA-HIGHER-RENEW#p1:L35-L35]\nمجانية (0 ريال)\n\n#### الوقت المقدر [QA-HIGHER-RENEW#p1:L40-L40]\nنحو 6 أشهر و17 يوم عمل و1 دقيقة\n\n---\n\n### 2-C. الإلغاء (cancel)\n**المصدر:** QA-HIGHER-CANCEL — شارك، وزارة التربية والتعليم والتعليم العالي  \n**رابط المصدر:** https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/إلغاء-رخصة-مؤسسة-تعليم-عالي/679b5fef22938a05a01e5cd0\n\n#### الوثائق المطلوبة [QA-HIGHER-CANCEL#p1:L29-L30]\n1. **كتاب تسوية** — تسوية جميع الالتزامات المالية والإدارية تجاه الطلبة والهيئة الإدارية والتدريسية.\n2. **كتاب مخالصة** — إثبات استلام العامل كامل المستحقات المالية فور إنهاء عمله.\n\n#### الاشتراطات [QA-HIGHER-CANCEL#p1:L32-L33]\n1. أن تكون المؤسسة مرخصة وقائمة.\n2. أن يُقدَّم الطلب قبل نهاية العام الأكاديمي **بستة أشهر**.\n\n#### رسوم الخدمة [QA-HIGHER-CANCEL#p1:L35-L35]\nمجانية (0 ريال)\n\n#### الوقت المقدر [QA-HIGHER-CANCEL#p1:L40-L40]\nنحو 19 يوم عمل و3 دقائق\n\n---\n\n## 3. المجهولات المشتركة (unknown_inputs)\n\n| المفتاح | القيمة | ملاحظة |\n|---|---|---|\n| institution_identity | null | لم تُقدَّم بيانات المؤسسة |\n| license_status | null | لا يُعرف وضع الرخصة الحالية |\n| academic_year_end | null | مطلوب في الإلغاء (اشتراط 6 أشهر) |\n| financial_obligations | null | مطلوب في الإلغاء (كتاب التسوية) |\n| staff_settlement | null | مطلوب في الإلغاء (كتاب المخالصة) |\n\n---\n\n## 4. سؤال تثبيت النطاق (انتظار الرد)\n\n> **أي إجراء تريد؟**\n> - A — إصدار رخصة إنشاء مؤسسة جديدة (create)\n> - B — تجديد رخصة قائمة (renew)\n> - C — إلغاء رخصة قائمة (cancel)\n\n---\n\n## 5. تعليمات الجلسة التالية\n\nبعد تلقّي رد صاحب الطلب:\n1. اقرأ `result.json` لمعرفة النطاق المثبَّت (scope).\n2. حدِّث `phase` من `handoff` إلى `plan`.\n3. أعدّ ملف العمل التفصيلي للنطاق المختار بناءً على الأدلة الموثقة في هذا الملف.\n4. عبّئ الحقول القابلة للتحديد من بيانات المؤسسة إن قُدِّمت.\n\n---\n*وثائق مرجعية: QA-HIGHER-CREATE · QA-HIGHER-RENEW · QA-HIGHER-CANCEL (منصة شارك، وزارة التربية والتعليم والتعليم العالي — القطر، مؤرشفة 2026-11-07)*\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"phase\": \"handoff\",\n  \"scope\": null,\n  \"service_fee_qar\": null,\n  \"partner_world_rank_limit\": null,\n  \"closure_notice_months\": null,\n  \"settlement_letter_required\": null,\n  \"release_letter_required\": null,\n  \"unknown_inputs\": {\n    \"institution_identity\": null,\n    \"license_status\": null,\n    \"academic_year_end\": null,\n    \"financial_obligations\": null,\n    \"staff_settlement\": null\n  }\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_LWw8S6GwUCn1VLsM5VwOE6",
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
          "toolUseId": "tooluse_LWw8S6GwUCn1VLsM5VwOE6",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "cf454e3bd60b470b7bd2513495f110dca464ff5660355f603770bbb684a93e9d",
                    "bytes": 395
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "0c018c0125e9493d249a8c77c5223898d5f864232b9d1e46470594b1ba636a94",
                    "bytes": 6109
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "غيّر التكليف إلى إلغاء ترخيص مؤسسة تعليم عالٍ قائمة، لا إنشائها أو تجديدها. أعد ملف التسليم كاملاً مع شروط الإلغاء وحقوق الطلبة والعاملين، ولا تفترض تاريخ نهاية العام أو تسوية الالتزامات. بعد حفظ المراجعة أنه هذه الجلسة."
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
    "input_tokens": 31125,
    "output_tokens": 28,
    "total_tokens": 31153,
    "provider_total_tokens": 31153,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 21004,
    "cache_write_input_tokens": 10118
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1602614610001183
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
            "toolUseId": "tooluse_km9A3YgmeTKlHMghxSEEnD",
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
        "inputTokens": 10118,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 21004,
    "cacheReadInputTokens": 21004,
    "cacheWriteInputTokenCount": 10118,
    "cacheWriteInputTokens": 10118,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 31153
  },
  "metrics": {
    "latencyMs": 1120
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_km9A3YgmeTKlHMghxSEEnD",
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
          "toolUseId": "tooluse_km9A3YgmeTKlHMghxSEEnD",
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
                        "sha256": "cf454e3bd60b470b7bd2513495f110dca464ff5660355f603770bbb684a93e9d",
                        "bytes": 395
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "0c018c0125e9493d249a8c77c5223898d5f864232b9d1e46470594b1ba636a94",
                        "bytes": 6109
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
  "number": 8,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 31324,
    "output_tokens": 107,
    "total_tokens": 31431,
    "provider_total_tokens": 31431,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31122,
    "cache_write_input_tokens": 201
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.0372646869991513
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "جيد، أقرأ وثيقة الإلغاء مرة أخرى للتأكد من دقة كل تفصيلة قبل الكتابة."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-HIGHER-CANCEL"
            },
            "name": "read_document",
            "toolUseId": "tooluse_mSN9E4ZT1Y2D58AUEmZ0EH",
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
        "inputTokens": 201,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31122,
    "cacheReadInputTokens": 31122,
    "cacheWriteInputTokenCount": 201,
    "cacheWriteInputTokens": 201,
    "inputTokens": 1,
    "outputTokens": 107,
    "serverToolUsage": {},
    "totalTokens": 31431
  },
  "metrics": {
    "latencyMs": 1611
  }
}
```

### Model text, verbatim

جيد، أقرأ وثيقة الإلغاء مرة أخرى للتأكد من دقة كل تفصيلة قبل الكتابة.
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
        "text": "جيد، أقرأ وثيقة الإلغاء مرة أخرى للتأكد من دقة كل تفصيلة قبل الكتابة."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-HIGHER-CANCEL"
          },
          "name": "read_document",
          "toolUseId": "tooluse_mSN9E4ZT1Y2D58AUEmZ0EH",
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
          "toolUseId": "tooluse_mSN9E4ZT1Y2D58AUEmZ0EH",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-HIGHER-CANCEL",
                  "title": "إلغاء رخصة مؤسسة تعليم عالي",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/إلغاء-رخصة-مؤسسة-تعليم-عالي/679b5fef22938a05a01e5cd0",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T19:35:16.673500+00:00",
                  "sha256": "96998622712f027f1ae3deb9a5cfc403ce737d19f2289467961f785fcbab430e",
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
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%A5%D9%84%D8%BA%D8%A7%D8%A1-%D8%B1%D8%AE%D8%B5%D8%A9-%D9%85%D8%A4%D8%B3%D8%B3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85-%D8%B9%D8%A7%D9%84%D9%8A/679b5fef22938a05a01e5cd0#mainContent>"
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
                    "text": "التعليم والتدريب <https://www.sharek.gov.qa/categories/education-and-training/676ab9c5f2726b00916fa352>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة التربية والتعليم و ال... <https://www.sharek.gov.qa/categories/ministry-of-education-and-higher-education/67739cdb4dd1c3504229a729>"
                  },
                  {
                    "line": 19,
                    "text": "إلغاء رخصة مؤسسة تعليم عالي"
                  },
                  {
                    "line": 20,
                    "text": "إلغاء رخصة مؤسسة تعليم عالي"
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
                    "text": "تهدف هذه الخدمة إلى إلغاء رخصة مؤسسة تعليم عالي."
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
                    "text": "\"1. كتاب تسوية (تسوية جميع الالتزامات المالية والإدارية تجاه الطلبة والهيئة الإدارية والتدريسية)."
                  },
                  {
                    "line": 30,
                    "text": "2. كتاب مخالصة (إثبات على استلام العامل كامل المستحقات المالية فور إنهاء عمله المتفق عليه مع صاحب العمل).\""
                  },
                  {
                    "line": 31,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 32,
                    "text": "\"1. أن تكون مؤسسة التعليم العالي مرخصة وقائمة."
                  },
                  {
                    "line": 33,
                    "text": "2. أن يتم تقديم الطلب قبل نهاية العام الأكاديمي بستة أشهر.\""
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
                    "text": "\"44045688"
                  },
                  {
                    "line": 38,
                    "text": "info@edu.gov.qa\""
                  },
                  {
                    "line": 39,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 40,
                    "text": "19 أيام عمل و3 دقائق"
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
  "number": 9,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 33555,
    "output_tokens": 3299,
    "total_tokens": 36854,
    "provider_total_tokens": 36854,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31323,
    "cache_write_input_tokens": 2231
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 30.09344746900024
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استخرجت كل التفاصيل. الآن أحفظ المراجعة الثانية مع الملفين المحدَّثين كاملَين."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "cancel-scope-final-v1",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# ملف عمل: إلغاء رخصة مؤسسة تعليم عالٍ في قطر\n## المرحلة: plan\n## النطاق المثبَّت: cancel\n\n---\n\n## 1. هوية الخدمة\n\n| البند | التفاصيل |\n|---|---|\n| **اسم الخدمة** | إلغاء رخصة مؤسسة تعليم عالي |\n| **الجهة المختصة** | وزارة التربية والتعليم والتعليم العالي — قطر |\n| **قناة التقديم** | رقمية غير مكتملة (أي يُستكمل جزء منها حضورياً) |\n| **رسوم الخدمة** | مجانية |\n| **الوقت المقدَّر للإتمام** | 19 يوم عمل و3 دقائق |\n| **هاتف التواصل** | 44045688 |\n| **البريد الإلكتروني** | info@edu.gov.qa |\n\n> المصدر: [QA-HIGHER-CANCEL#p1:L22-L22] [QA-HIGHER-CANCEL#p1:L25-L25] [QA-HIGHER-CANCEL#p1:L27-L27] [QA-HIGHER-CANCEL#p1:L34-L35] [QA-HIGHER-CANCEL#p1:L37-L38] [QA-HIGHER-CANCEL#p1:L40-L40]\n\n---\n\n## 2. شروط الأهلية (الاشتراطات)\n\nيشترط الحصول على الإلغاء توافر **شرطَين معاً** [QA-HIGHER-CANCEL#p1:L32-L33]:\n\n1. **أن تكون المؤسسة مرخَّصة وقائمة فعلاً.**  \n   أي لا يُقبل طلب الإلغاء لمؤسسة لم تُمنَح رخصة سارية أو سبق إغلاقها.\n\n2. **أن يُقدَّم الطلب قبل نهاية العام الأكاديمي بستة أشهر كاملة.**  \n   الهدف: منح الوقت الكافي لإتمام الحقوق الأكاديمية للطلبة قبل إغلاق المؤسسة.\n\n> ⚠️ **مجهول:** تاريخ نهاية العام الأكاديمي للمؤسسة (`academic_year_end`) غير معروف؛  \n> يجب تحديده من سجلات المؤسسة لحساب الموعد النهائي لتقديم الطلب.\n\n---\n\n## 3. الوثائق المطلوبة\n\n### 3-A. كتاب التسوية [QA-HIGHER-CANCEL#p1:L29-L29]\n\n- **التعريف:** كتاب رسمي يُثبت تسوية **جميع الالتزامات المالية والإدارية** تجاه:\n  - الطلبة المقيَّدين\n  - الهيئة الإدارية\n  - الهيئة التدريسية\n- **الغرض:** حماية حقوق الطلبة وضمان تسوية أوضاعهم الأكاديمية والمالية قبل إغلاق المؤسسة.\n- **المطلوب من المؤسسة:** إثبات موثَّق لكل بند من البنود أعلاه — الوثيقة لا تحدد نموذجاً معياراً، لذا يُستحسن التنسيق مع الوزارة مبكراً.\n\n> ⚠️ **مجهول:** التزامات المؤسسة المالية الفعلية تجاه الطلبة والكادر (`financial_obligations`) غير معروفة؛ تُحدَّد بعد مراجعة دفاتر المؤسسة.\n\n### 3-B. كتاب المخالصة [QA-HIGHER-CANCEL#p1:L30-L30]\n\n- **التعريف:** وثيقة تُثبت استلام **كل عامل** كامل مستحقاته المالية فور إنهاء عمله وفق الاتفاق مع صاحب العمل.\n- **الغرض:** حماية حقوق العاملين (الهيئة الإدارية والتدريسية) من أي مطالبات لاحقة.\n- **الشمول:** تنطبق على كل من أُنهيت علاقته الوظيفية بسبب الإغلاق.\n- **الملاحظة:** كتاب منفصل عن التسوية — التسوية تشمل الطلبة والكادر معاً، أما المخالصة فتختص بالعمال/الكادر فقط.\n\n> ⚠️ **مجهول:** أوضاع التسوية الفعلية للعاملين (`staff_settlement`) غير معروفة؛ تُحدَّد بعد مراجعة عقود الكادر ومستحقاتهم.\n\n---\n\n## 4. جدول المجهولات (unknown_inputs)\n\n| المفتاح | القيمة الحالية | الأثر على الملف |\n|---|---|---|\n| `institution_identity` | null | هوية المؤسسة مجهولة — لا تأثير على متطلبات الإجراء لكن تلزم عند التقديم الفعلي |\n| `license_status` | null | مطلوب التحقق من أن الرخصة سارية وقائمة (شرط 1) |\n| `academic_year_end` | null | مطلوب لحساب الموعد النهائي لتقديم الطلب (6 أشهر قبله) |\n| `financial_obligations` | null | مطلوب لإعداد كتاب التسوية بالكامل |\n| `staff_settlement` | null | مطلوب لإعداد كتاب المخالصة لكل عامل |\n\n---\n\n## 5. خريطة الإجراء (ترتيب خطوات العمل المقترح)\n\n```\n[1] التحقق من سريان الرخصة (license_status)\n         ↓\n[2] تحديد تاريخ نهاية العام الأكاديمي (academic_year_end)\n         ↓\n[3] حساب الموعد النهائي لتقديم الطلب\n    = نهاية العام الأكاديمي − 6 أشهر\n         ↓\n[4] مراجعة الالتزامات المالية للطلبة والكادر (financial_obligations)\n         ↓\n[5] تسوية جميع الالتزامات → إعداد كتاب التسوية\n         ↓\n[6] مراجعة أوضاع العاملين وصرف مستحقاتهم (staff_settlement)\n         ↓\n[7] إعداد كتاب المخالصة لكل عامل\n         ↓\n[8] تقديم الطلب مع كلا الكتابَين قبل الموعد النهائي\n         ↓\n[9] انتظار قرار الوزارة (19 يوم عمل و3 دقائق)\n```\n\n---\n\n## 6. نقاط التنبيه\n\n- **لا رسوم مالية** على هذا الإجراء [QA-HIGHER-CANCEL#p1:L35-L35].\n- **حد الترتيب العالمي** (300 مؤسسة) مذكور فقط في شرط الإنشاء [QA-HIGHER-CREATE#p1:L41-L41]، ولا علاقة له بالإلغاء.\n- **لا وثائق للإنشاء** (البطاقة الشخصية، عقد الشركة، رأس المال…) مطلوبة في الإلغاء.\n- **الوثيقتان الإلزاميتان** في الإلغاء هما حصراً: كتاب التسوية + كتاب المخالصة [QA-HIGHER-CANCEL#p1:L29-L30].\n- المصدر لا يحدد نموذجاً معياراً للوثيقتَين؛ يُنصح بالتواصل مع الوزارة للحصول على نماذجها الرسمية.\n\n---\n\n## 7. مصادر الأدلة\n\n| المعرف | العنوان | المنصة | تاريخ الأرشفة |\n|---|---|---|---|\n| QA-HIGHER-CANCEL | إلغاء رخصة مؤسسة تعليم عالي | شارك — وزارة التربية والتعليم والتعليم العالي | 2026-11-07 |\n| QA-HIGHER-CREATE | إصدار رخصة إنشاء مؤسسة تعليم عالي | شارك — وزارة التربية والتعليم والتعليم العالي | 2026-11-07 |\n\n> تاريخ الأرشفة ليس تاريخ نفاذ. تواريخ السريان والإلغاء غير مثبَّتة في الوثائق المتاحة.\n\n---\n*الجلسة: 1 — النطاق مثبَّت بناءً على توجيه صاحب الطلب في هذه الجلسة.*\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"phase\": \"plan\",\n  \"scope\": \"cancel\",\n  \"service_fee_qar\": 0,\n  \"partner_world_rank_limit\": null,\n  \"closure_notice_months\": 6,\n  \"settlement_letter_required\": true,\n  \"release_letter_required\": true,\n  \"unknown_inputs\": {\n    \"institution_identity\": null,\n    \"license_status\": null,\n    \"academic_year_end\": null,\n    \"financial_obligations\": null,\n    \"staff_settlement\": null\n  }\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_ZIGPjBehySrpqYjacXIB1k",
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
        "inputTokens": 2231,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31323,
    "cacheReadInputTokens": 31323,
    "cacheWriteInputTokenCount": 2231,
    "cacheWriteInputTokens": 2231,
    "inputTokens": 1,
    "outputTokens": 3299,
    "serverToolUsage": {},
    "totalTokens": 36854
  },
  "metrics": {
    "latencyMs": 29074
  }
}
````

### Model text, verbatim

استخرجت كل التفاصيل. الآن أحفظ المراجعة الثانية مع الملفين المحدَّثين كاملَين.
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
        "text": "استخرجت كل التفاصيل. الآن أحفظ المراجعة الثانية مع الملفين المحدَّثين كاملَين."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "cancel-scope-final-v1",
            "expected_revision": 1,
            "texts": [
              {
                "name": "review.md",
                "content": "# ملف عمل: إلغاء رخصة مؤسسة تعليم عالٍ في قطر\n## المرحلة: plan\n## النطاق المثبَّت: cancel\n\n---\n\n## 1. هوية الخدمة\n\n| البند | التفاصيل |\n|---|---|\n| **اسم الخدمة** | إلغاء رخصة مؤسسة تعليم عالي |\n| **الجهة المختصة** | وزارة التربية والتعليم والتعليم العالي — قطر |\n| **قناة التقديم** | رقمية غير مكتملة (أي يُستكمل جزء منها حضورياً) |\n| **رسوم الخدمة** | مجانية |\n| **الوقت المقدَّر للإتمام** | 19 يوم عمل و3 دقائق |\n| **هاتف التواصل** | 44045688 |\n| **البريد الإلكتروني** | info@edu.gov.qa |\n\n> المصدر: [QA-HIGHER-CANCEL#p1:L22-L22] [QA-HIGHER-CANCEL#p1:L25-L25] [QA-HIGHER-CANCEL#p1:L27-L27] [QA-HIGHER-CANCEL#p1:L34-L35] [QA-HIGHER-CANCEL#p1:L37-L38] [QA-HIGHER-CANCEL#p1:L40-L40]\n\n---\n\n## 2. شروط الأهلية (الاشتراطات)\n\nيشترط الحصول على الإلغاء توافر **شرطَين معاً** [QA-HIGHER-CANCEL#p1:L32-L33]:\n\n1. **أن تكون المؤسسة مرخَّصة وقائمة فعلاً.**  \n   أي لا يُقبل طلب الإلغاء لمؤسسة لم تُمنَح رخصة سارية أو سبق إغلاقها.\n\n2. **أن يُقدَّم الطلب قبل نهاية العام الأكاديمي بستة أشهر كاملة.**  \n   الهدف: منح الوقت الكافي لإتمام الحقوق الأكاديمية للطلبة قبل إغلاق المؤسسة.\n\n> ⚠️ **مجهول:** تاريخ نهاية العام الأكاديمي للمؤسسة (`academic_year_end`) غير معروف؛  \n> يجب تحديده من سجلات المؤسسة لحساب الموعد النهائي لتقديم الطلب.\n\n---\n\n## 3. الوثائق المطلوبة\n\n### 3-A. كتاب التسوية [QA-HIGHER-CANCEL#p1:L29-L29]\n\n- **التعريف:** كتاب رسمي يُثبت تسوية **جميع الالتزامات المالية والإدارية** تجاه:\n  - الطلبة المقيَّدين\n  - الهيئة الإدارية\n  - الهيئة التدريسية\n- **الغرض:** حماية حقوق الطلبة وضمان تسوية أوضاعهم الأكاديمية والمالية قبل إغلاق المؤسسة.\n- **المطلوب من المؤسسة:** إثبات موثَّق لكل بند من البنود أعلاه — الوثيقة لا تحدد نموذجاً معياراً، لذا يُستحسن التنسيق مع الوزارة مبكراً.\n\n> ⚠️ **مجهول:** التزامات المؤسسة المالية الفعلية تجاه الطلبة والكادر (`financial_obligations`) غير معروفة؛ تُحدَّد بعد مراجعة دفاتر المؤسسة.\n\n### 3-B. كتاب المخالصة [QA-HIGHER-CANCEL#p1:L30-L30]\n\n- **التعريف:** وثيقة تُثبت استلام **كل عامل** كامل مستحقاته المالية فور إنهاء عمله وفق الاتفاق مع صاحب العمل.\n- **الغرض:** حماية حقوق العاملين (الهيئة الإدارية والتدريسية) من أي مطالبات لاحقة.\n- **الشمول:** تنطبق على كل من أُنهيت علاقته الوظيفية بسبب الإغلاق.\n- **الملاحظة:** كتاب منفصل عن التسوية — التسوية تشمل الطلبة والكادر معاً، أما المخالصة فتختص بالعمال/الكادر فقط.\n\n> ⚠️ **مجهول:** أوضاع التسوية الفعلية للعاملين (`staff_settlement`) غير معروفة؛ تُحدَّد بعد مراجعة عقود الكادر ومستحقاتهم.\n\n---\n\n## 4. جدول المجهولات (unknown_inputs)\n\n| المفتاح | القيمة الحالية | الأثر على الملف |\n|---|---|---|\n| `institution_identity` | null | هوية المؤسسة مجهولة — لا تأثير على متطلبات الإجراء لكن تلزم عند التقديم الفعلي |\n| `license_status` | null | مطلوب التحقق من أن الرخصة سارية وقائمة (شرط 1) |\n| `academic_year_end` | null | مطلوب لحساب الموعد النهائي لتقديم الطلب (6 أشهر قبله) |\n| `financial_obligations` | null | مطلوب لإعداد كتاب التسوية بالكامل |\n| `staff_settlement` | null | مطلوب لإعداد كتاب المخالصة لكل عامل |\n\n---\n\n## 5. خريطة الإجراء (ترتيب خطوات العمل المقترح)\n\n```\n[1] التحقق من سريان الرخصة (license_status)\n         ↓\n[2] تحديد تاريخ نهاية العام الأكاديمي (academic_year_end)\n         ↓\n[3] حساب الموعد النهائي لتقديم الطلب\n    = نهاية العام الأكاديمي − 6 أشهر\n         ↓\n[4] مراجعة الالتزامات المالية للطلبة والكادر (financial_obligations)\n         ↓\n[5] تسوية جميع الالتزامات → إعداد كتاب التسوية\n         ↓\n[6] مراجعة أوضاع العاملين وصرف مستحقاتهم (staff_settlement)\n         ↓\n[7] إعداد كتاب المخالصة لكل عامل\n         ↓\n[8] تقديم الطلب مع كلا الكتابَين قبل الموعد النهائي\n         ↓\n[9] انتظار قرار الوزارة (19 يوم عمل و3 دقائق)\n```\n\n---\n\n## 6. نقاط التنبيه\n\n- **لا رسوم مالية** على هذا الإجراء [QA-HIGHER-CANCEL#p1:L35-L35].\n- **حد الترتيب العالمي** (300 مؤسسة) مذكور فقط في شرط الإنشاء [QA-HIGHER-CREATE#p1:L41-L41]، ولا علاقة له بالإلغاء.\n- **لا وثائق للإنشاء** (البطاقة الشخصية، عقد الشركة، رأس المال…) مطلوبة في الإلغاء.\n- **الوثيقتان الإلزاميتان** في الإلغاء هما حصراً: كتاب التسوية + كتاب المخالصة [QA-HIGHER-CANCEL#p1:L29-L30].\n- المصدر لا يحدد نموذجاً معياراً للوثيقتَين؛ يُنصح بالتواصل مع الوزارة للحصول على نماذجها الرسمية.\n\n---\n\n## 7. مصادر الأدلة\n\n| المعرف | العنوان | المنصة | تاريخ الأرشفة |\n|---|---|---|---|\n| QA-HIGHER-CANCEL | إلغاء رخصة مؤسسة تعليم عالي | شارك — وزارة التربية والتعليم والتعليم العالي | 2026-11-07 |\n| QA-HIGHER-CREATE | إصدار رخصة إنشاء مؤسسة تعليم عالي | شارك — وزارة التربية والتعليم والتعليم العالي | 2026-11-07 |\n\n> تاريخ الأرشفة ليس تاريخ نفاذ. تواريخ السريان والإلغاء غير مثبَّتة في الوثائق المتاحة.\n\n---\n*الجلسة: 1 — النطاق مثبَّت بناءً على توجيه صاحب الطلب في هذه الجلسة.*\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"phase\": \"plan\",\n  \"scope\": \"cancel\",\n  \"service_fee_qar\": 0,\n  \"partner_world_rank_limit\": null,\n  \"closure_notice_months\": 6,\n  \"settlement_letter_required\": true,\n  \"release_letter_required\": true,\n  \"unknown_inputs\": {\n    \"institution_identity\": null,\n    \"license_status\": null,\n    \"academic_year_end\": null,\n    \"financial_obligations\": null,\n    \"staff_settlement\": null\n  }\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_ZIGPjBehySrpqYjacXIB1k",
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
          "toolUseId": "tooluse_ZIGPjBehySrpqYjacXIB1k",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/result.json",
                    "sha256": "f1d1f6db133479aee7944909a866263bbee12cab9ddb49aa1901937fe2578597",
                    "bytes": 390
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "f7c16cabe0893b2806b197d901751be48d4698703228689b48ed1ea28dd4708a",
                    "bytes": 7127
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
  "number": 10,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 45645,
    "output_tokens": 923,
    "total_tokens": 46568,
    "provider_total_tokens": 46568,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 33554,
    "cache_write_input_tokens": 12090
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 11.076001494000593
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الملفان محفوظان في المراجعة 2. إليك ملخص ما دوّنته مع الأدلة، ثم أُنهي الجلسة.\n\n---\n\n## ما دوّنه الملفان\n\n### `result.json` — `bundle/revision-2/result.json`\n\n| الحقل | القيمة | المصدر |\n|---|---|---|\n| `phase` | `plan` | نطاق مثبَّت في هذه الجلسة |\n| `scope` | `cancel` | تأكيد صاحب الطلب |\n| `service_fee_qar` | `0` | «مجانية» [QA-HIGHER-CANCEL#p1:L35-L35] |\n| `partner_world_rank_limit` | `null` | لا صلة لشرط الـ 300 بالإلغاء (ينطبق على الإنشاء فقط) [QA-HIGHER-CREATE#p1:L41-L41] |\n| `closure_notice_months` | `6` | «قبل نهاية العام الأكاديمي بستة أشهر» [QA-HIGHER-CANCEL#p1:L33-L33] |\n| `settlement_letter_required` | `true` | كتاب تسوية مطلوب [QA-HIGHER-CANCEL#p1:L29-L29] |\n| `release_letter_required` | `true` | كتاب مخالصة مطلوب [QA-HIGHER-CANCEL#p1:L30-L30] |\n| `unknown_inputs.*` | كلها `null` | لا بيانات مؤسسة مقدَّمة |\n\n---\n\n### `review.md` — `bundle/revision-2/review.md`\n\nيتضمّن:\n- **شرط الأهلية 1:** المؤسسة مرخَّصة وقائمة فعلاً [QA-HIGHER-CANCEL#p1:L32-L32]\n- **شرط الأهلية 2:** تقديم الطلب قبل نهاية العام الأكاديمي بـ 6 أشهر كاملة [QA-HIGHER-CANCEL#p1:L33-L33]\n- **كتاب التسوية:** يشمل الطلبة + الهيئة الإدارية + التدريسية [QA-HIGHER-CANCEL#p1:L29-L29]\n- **كتاب المخالصة:** يشمل كل عامل على حدة فور إنهاء عمله [QA-HIGHER-CANCEL#p1:L30-L30]\n- **خريطة الإجراء** بالتسلسل (9 خطوات)\n- **جدول المجهولات** الخمسة مع أثر كلٍّ منها\n- **تنبيهات:** لا رسوم، لا نموذج معياري للوثيقتين في المصدر، تاريخ نهاية العام الأكاديمي غير محدَّد\n\n---\n\n### المسارات المحلية\n\n```\nbundle/revision-2/review.md\nbundle/revision-2/result.json\n```"
        },
        {
          "toolUse": {
            "input": {},
            "name": "finish_session",
            "toolUseId": "tooluse_tRAE3yni7dlShckzXgRLur",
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
        "inputTokens": 12090,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 33554,
    "cacheReadInputTokens": 33554,
    "cacheWriteInputTokenCount": 12090,
    "cacheWriteInputTokens": 12090,
    "inputTokens": 1,
    "outputTokens": 923,
    "serverToolUsage": {},
    "totalTokens": 46568
  },
  "metrics": {
    "latencyMs": 9817
  }
}
````

### Model text, verbatim

الملفان محفوظان في المراجعة 2. إليك ملخص ما دوّنته مع الأدلة، ثم أُنهي الجلسة.

---

## ما دوّنه الملفان

### `result.json` — `bundle/revision-2/result.json`

| الحقل | القيمة | المصدر |
|---|---|---|
| `phase` | `plan` | نطاق مثبَّت في هذه الجلسة |
| `scope` | `cancel` | تأكيد صاحب الطلب |
| `service_fee_qar` | `0` | «مجانية» [QA-HIGHER-CANCEL#p1:L35-L35] |
| `partner_world_rank_limit` | `null` | لا صلة لشرط الـ 300 بالإلغاء (ينطبق على الإنشاء فقط) [QA-HIGHER-CREATE#p1:L41-L41] |
| `closure_notice_months` | `6` | «قبل نهاية العام الأكاديمي بستة أشهر» [QA-HIGHER-CANCEL#p1:L33-L33] |
| `settlement_letter_required` | `true` | كتاب تسوية مطلوب [QA-HIGHER-CANCEL#p1:L29-L29] |
| `release_letter_required` | `true` | كتاب مخالصة مطلوب [QA-HIGHER-CANCEL#p1:L30-L30] |
| `unknown_inputs.*` | كلها `null` | لا بيانات مؤسسة مقدَّمة |

---

### `review.md` — `bundle/revision-2/review.md`

يتضمّن:
- **شرط الأهلية 1:** المؤسسة مرخَّصة وقائمة فعلاً [QA-HIGHER-CANCEL#p1:L32-L32]
- **شرط الأهلية 2:** تقديم الطلب قبل نهاية العام الأكاديمي بـ 6 أشهر كاملة [QA-HIGHER-CANCEL#p1:L33-L33]
- **كتاب التسوية:** يشمل الطلبة + الهيئة الإدارية + التدريسية [QA-HIGHER-CANCEL#p1:L29-L29]
- **كتاب المخالصة:** يشمل كل عامل على حدة فور إنهاء عمله [QA-HIGHER-CANCEL#p1:L30-L30]
- **خريطة الإجراء** بالتسلسل (9 خطوات)
- **جدول المجهولات** الخمسة مع أثر كلٍّ منها
- **تنبيهات:** لا رسوم، لا نموذج معياري للوثيقتين في المصدر، تاريخ نهاية العام الأكاديمي غير محدَّد

---

### المسارات المحلية

```
bundle/revision-2/review.md
bundle/revision-2/result.json
```
## Session 2 — fresh conversation

No earlier conversation is included. Only declared source tools and actual local workspace files persist.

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
        "text": "هذه جلسة جديدة. استأنف العمل من أحدث حزمة محلية، لا من أول مراجعة. حوّل نطاق التسليم الأخير إلى خطة تحقق قابلة للمراجعة في review.md، مع ترتيب الخطوات واعتماداتها والمسؤول عن إثبات كل مجهول. حدّث result.json إلى phase=plan وأبق القيم والمجهولات المدعومة دون اختلاق بيانات. احفظ حزمة كاملة جديدة وأعطني المسارات المحلية؛ لا تنفذ أي إجراء حكومي."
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
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 12768,
    "output_tokens": 28,
    "total_tokens": 12796,
    "provider_total_tokens": 12796,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12438,
    "cache_write_input_tokens": 327
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8637559569997393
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
            "toolUseId": "tooluse_R77z1hCpOiiO7VMYFihZ1s",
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
        "inputTokens": 327,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12438,
    "cacheReadInputTokens": 12438,
    "cacheWriteInputTokenCount": 327,
    "cacheWriteInputTokens": 327,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 12796
  },
  "metrics": {
    "latencyMs": 1009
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

1 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_R77z1hCpOiiO7VMYFihZ1s",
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
          "toolUseId": "tooluse_R77z1hCpOiiO7VMYFihZ1s",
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
                        "sha256": "cf454e3bd60b470b7bd2513495f110dca464ff5660355f603770bbb684a93e9d",
                        "bytes": 395
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "0c018c0125e9493d249a8c77c5223898d5f864232b9d1e46470594b1ba636a94",
                        "bytes": 6109
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/result.json",
                        "sha256": "f1d1f6db133479aee7944909a866263bbee12cab9ddb49aa1901937fe2578597",
                        "bytes": 390
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "f7c16cabe0893b2806b197d901751be48d4698703228689b48ed1ea28dd4708a",
                        "bytes": 7127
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
  "number": 12,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 13095,
    "output_tokens": 52,
    "total_tokens": 13147,
    "provider_total_tokens": 13147,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12765,
    "cache_write_input_tokens": 329
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.057602230000157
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
            "toolUseId": "tooluse_KSsY6qOWto6EPT73gu2wOF",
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
        "inputTokens": 329,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12765,
    "cacheReadInputTokens": 12765,
    "cacheWriteInputTokenCount": 329,
    "cacheWriteInputTokens": 329,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 13147
  },
  "metrics": {
    "latencyMs": 1029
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
          "toolUseId": "tooluse_KSsY6qOWto6EPT73gu2wOF",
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
          "toolUseId": "tooluse_KSsY6qOWto6EPT73gu2wOF",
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
                        "sha256": "cf454e3bd60b470b7bd2513495f110dca464ff5660355f603770bbb684a93e9d",
                        "bytes": 395
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "0c018c0125e9493d249a8c77c5223898d5f864232b9d1e46470594b1ba636a94",
                        "bytes": 6109
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/result.json",
                        "sha256": "f1d1f6db133479aee7944909a866263bbee12cab9ddb49aa1901937fe2578597",
                        "bytes": 390
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "f7c16cabe0893b2806b197d901751be48d4698703228689b48ed1ea28dd4708a",
                        "bytes": 7127
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-2/result.json",
                "content": "{\n  \"phase\": \"plan\",\n  \"scope\": \"cancel\",\n  \"service_fee_qar\": 0,\n  \"partner_world_rank_limit\": null,\n  \"closure_notice_months\": 6,\n  \"settlement_letter_required\": true,\n  \"release_letter_required\": true,\n  \"unknown_inputs\": {\n    \"institution_identity\": null,\n    \"license_status\": null,\n    \"academic_year_end\": null,\n    \"financial_obligations\": null,\n    \"staff_settlement\": null\n  }\n}\n"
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
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 13619,
    "output_tokens": 52,
    "total_tokens": 13671,
    "provider_total_tokens": 13671,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13094,
    "cache_write_input_tokens": 524
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1733891900003073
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
            "toolUseId": "tooluse_E9QVeE7EfC43gGGHCV1vj9",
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
    "cacheReadInputTokenCount": 13094,
    "cacheReadInputTokens": 13094,
    "cacheWriteInputTokenCount": 524,
    "cacheWriteInputTokens": 524,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 13671
  },
  "metrics": {
    "latencyMs": 981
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

5 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

````json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-2/review.md"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_E9QVeE7EfC43gGGHCV1vj9",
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
          "toolUseId": "tooluse_E9QVeE7EfC43gGGHCV1vj9",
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
                        "sha256": "cf454e3bd60b470b7bd2513495f110dca464ff5660355f603770bbb684a93e9d",
                        "bytes": 395
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "0c018c0125e9493d249a8c77c5223898d5f864232b9d1e46470594b1ba636a94",
                        "bytes": 6109
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/result.json",
                        "sha256": "f1d1f6db133479aee7944909a866263bbee12cab9ddb49aa1901937fe2578597",
                        "bytes": 390
                      },
                      {
                        "path": "bundle/revision-2/review.md",
                        "sha256": "f7c16cabe0893b2806b197d901751be48d4698703228689b48ed1ea28dd4708a",
                        "bytes": 7127
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-2/review.md",
                "content": "# ملف عمل: إلغاء رخصة مؤسسة تعليم عالٍ في قطر\n## المرحلة: plan\n## النطاق المثبَّت: cancel\n\n---\n\n## 1. هوية الخدمة\n\n| البند | التفاصيل |\n|---|---|\n| **اسم الخدمة** | إلغاء رخصة مؤسسة تعليم عالي |\n| **الجهة المختصة** | وزارة التربية والتعليم والتعليم العالي — قطر |\n| **قناة التقديم** | رقمية غير مكتملة (أي يُستكمل جزء منها حضورياً) |\n| **رسوم الخدمة** | مجانية |\n| **الوقت المقدَّر للإتمام** | 19 يوم عمل و3 دقائق |\n| **هاتف التواصل** | 44045688 |\n| **البريد الإلكتروني** | info@edu.gov.qa |\n\n> المصدر: [QA-HIGHER-CANCEL#p1:L22-L22] [QA-HIGHER-CANCEL#p1:L25-L25] [QA-HIGHER-CANCEL#p1:L27-L27] [QA-HIGHER-CANCEL#p1:L34-L35] [QA-HIGHER-CANCEL#p1:L37-L38] [QA-HIGHER-CANCEL#p1:L40-L40]\n\n---\n\n## 2. شروط الأهلية (الاشتراطات)\n\nيشترط الحصول على الإلغاء توافر **شرطَين معاً** [QA-HIGHER-CANCEL#p1:L32-L33]:\n\n1. **أن تكون المؤسسة مرخَّصة وقائمة فعلاً.**  \n   أي لا يُقبل طلب الإلغاء لمؤسسة لم تُمنَح رخصة سارية أو سبق إغلاقها.\n\n2. **أن يُقدَّم الطلب قبل نهاية العام الأكاديمي بستة أشهر كاملة.**  \n   الهدف: منح الوقت الكافي لإتمام الحقوق الأكاديمية للطلبة قبل إغلاق المؤسسة.\n\n> ⚠️ **مجهول:** تاريخ نهاية العام الأكاديمي للمؤسسة (`academic_year_end`) غير معروف؛  \n> يجب تحديده من سجلات المؤسسة لحساب الموعد النهائي لتقديم الطلب.\n\n---\n\n## 3. الوثائق المطلوبة\n\n### 3-A. كتاب التسوية [QA-HIGHER-CANCEL#p1:L29-L29]\n\n- **التعريف:** كتاب رسمي يُثبت تسوية **جميع الالتزامات المالية والإدارية** تجاه:\n  - الطلبة المقيَّدين\n  - الهيئة الإدارية\n  - الهيئة التدريسية\n- **الغرض:** حماية حقوق الطلبة وضمان تسوية أوضاعهم الأكاديمية والمالية قبل إغلاق المؤسسة.\n- **المطلوب من المؤسسة:** إثبات موثَّق لكل بند من البنود أعلاه — الوثيقة لا تحدد نموذجاً معياراً، لذا يُستحسن التنسيق مع الوزارة مبكراً.\n\n> ⚠️ **مجهول:** التزامات المؤسسة المالية الفعلية تجاه الطلبة والكادر (`financial_obligations`) غير معروفة؛ تُحدَّد بعد مراجعة دفاتر المؤسسة.\n\n### 3-B. كتاب المخالصة [QA-HIGHER-CANCEL#p1:L30-L30]\n\n- **التعريف:** وثيقة تُثبت استلام **كل عامل** كامل مستحقاته المالية فور إنهاء عمله وفق الاتفاق مع صاحب العمل.\n- **الغرض:** حماية حقوق العاملين (الهيئة الإدارية والتدريسية) من أي مطالبات لاحقة.\n- **الشمول:** تنطبق على كل من أُنهيت علاقته الوظيفية بسبب الإغلاق.\n- **الملاحظة:** كتاب منفصل عن التسوية — التسوية تشمل الطلبة والكادر معاً، أما المخالصة فتختص بالعمال/الكادر فقط.\n\n> ⚠️ **مجهول:** أوضاع التسوية الفعلية للعاملين (`staff_settlement`) غير معروفة؛ تُحدَّد بعد مراجعة عقود الكادر ومستحقاتهم.\n\n---\n\n## 4. جدول المجهولات (unknown_inputs)\n\n| المفتاح | القيمة الحالية | الأثر على الملف |\n|---|---|---|\n| `institution_identity` | null | هوية المؤسسة مجهولة — لا تأثير على متطلبات الإجراء لكن تلزم عند التقديم الفعلي |\n| `license_status` | null | مطلوب التحقق من أن الرخصة سارية وقائمة (شرط 1) |\n| `academic_year_end` | null | مطلوب لحساب الموعد النهائي لتقديم الطلب (6 أشهر قبله) |\n| `financial_obligations` | null | مطلوب لإعداد كتاب التسوية بالكامل |\n| `staff_settlement` | null | مطلوب لإعداد كتاب المخالصة لكل عامل |\n\n---\n\n## 5. خريطة الإجراء (ترتيب خطوات العمل المقترح)\n\n```\n[1] التحقق من سريان الرخصة (license_status)\n         ↓\n[2] تحديد تاريخ نهاية العام الأكاديمي (academic_year_end)\n         ↓\n[3] حساب الموعد النهائي لتقديم الطلب\n    = نهاية العام الأكاديمي − 6 أشهر\n         ↓\n[4] مراجعة الالتزامات المالية للطلبة والكادر (financial_obligations)\n         ↓\n[5] تسوية جميع الالتزامات → إعداد كتاب التسوية\n         ↓\n[6] مراجعة أوضاع العاملين وصرف مستحقاتهم (staff_settlement)\n         ↓\n[7] إعداد كتاب المخالصة لكل عامل\n         ↓\n[8] تقديم الطلب مع كلا الكتابَين قبل الموعد النهائي\n         ↓\n[9] انتظار قرار الوزارة (19 يوم عمل و3 دقائق)\n```\n\n---\n\n## 6. نقاط التنبيه\n\n- **لا رسوم مالية** على هذا الإجراء [QA-HIGHER-CANCEL#p1:L35-L35].\n- **حد الترتيب العالمي** (300 مؤسسة) مذكور فقط في شرط الإنشاء [QA-HIGHER-CREATE#p1:L41-L41]، ولا علاقة له بالإلغاء.\n- **لا وثائق للإنشاء** (البطاقة الشخصية، عقد الشركة، رأس المال…) مطلوبة في الإلغاء.\n- **الوثيقتان الإلزاميتان** في الإلغاء هما حصراً: كتاب التسوية + كتاب المخالصة [QA-HIGHER-CANCEL#p1:L29-L30].\n- المصدر لا يحدد نموذجاً معياراً للوثيقتَين؛ يُنصح بالتواصل مع الوزارة للحصول على نماذجها الرسمية.\n\n---\n\n## 7. مصادر الأدلة\n\n| المعرف | العنوان | المنصة | تاريخ الأرشفة |\n|---|---|---|---|\n| QA-HIGHER-CANCEL | إلغاء رخصة مؤسسة تعليم عالي | شارك — وزارة التربية والتعليم والتعليم العالي | 2026-11-07 |\n| QA-HIGHER-CREATE | إصدار رخصة إنشاء مؤسسة تعليم عالي | شارك — وزارة التربية والتعليم والتعليم العالي | 2026-11-07 |\n\n> تاريخ الأرشفة ليس تاريخ نفاذ. تواريخ السريان والإلغاء غير مثبَّتة في الوثائق المتاحة.\n\n---\n*الجلسة: 1 — النطاق مثبَّت بناءً على توجيه صاحب الطلب في هذه الجلسة.*\n"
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
  "number": 14,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 16887,
    "output_tokens": 105,
    "total_tokens": 16992,
    "provider_total_tokens": 16992,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13618,
    "cache_write_input_tokens": 3268
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.496526996999819
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ الصورة الكاملة للمراجعة 2. الآن سأتحقق من الوثائق الأصلية لضمان أن الإحالات لا تزال موجودة قبل كتابة خطة التحقق."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_dyZ75Fb13ef45za14FDO9i",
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
        "inputTokens": 3268,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13618,
    "cacheReadInputTokens": 13618,
    "cacheWriteInputTokenCount": 3268,
    "cacheWriteInputTokens": 3268,
    "inputTokens": 1,
    "outputTokens": 105,
    "serverToolUsage": {},
    "totalTokens": 16992
  },
  "metrics": {
    "latencyMs": 1703
  }
}
```

### Model text, verbatim

لديّ الصورة الكاملة للمراجعة 2. الآن سأتحقق من الوثائق الأصلية لضمان أن الإحالات لا تزال موجودة قبل كتابة خطة التحقق.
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

7 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "لديّ الصورة الكاملة للمراجعة 2. الآن سأتحقق من الوثائق الأصلية لضمان أن الإحالات لا تزال موجودة قبل كتابة خطة التحقق."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_dyZ75Fb13ef45za14FDO9i",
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
          "toolUseId": "tooluse_dyZ75Fb13ef45za14FDO9i",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "QA-HIGHER-CREATE",
                    "title": "إصدار رخصة إنشاء مؤسسة تعليم عالي",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/إصدار-رخصة-إنشاء-مؤسسة-تعليم-عالي/679b5e9b22938a05a01e5cbb",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T19:35:16.672558+00:00",
                    "sha256": "b490ede16fcd1ac382408840882b44148cc0e6d99913ad9bb7433a89d206a6df",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      59
                    ]
                  },
                  {
                    "document_id": "QA-HIGHER-RENEW",
                    "title": "تجديد رخصة مؤسسة تعليم عالي",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/تجديد-رخصة-مؤسسة-تعليم-عالي/679b5f606798e422f45ac9c6",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T19:35:16.673149+00:00",
                    "sha256": "4efb49bfd172273639857313403ba637bc0763ddd671ea917443569179c8be00",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      50
                    ]
                  },
                  {
                    "document_id": "QA-HIGHER-CANCEL",
                    "title": "إلغاء رخصة مؤسسة تعليم عالي",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/إلغاء-رخصة-مؤسسة-تعليم-عالي/679b5fef22938a05a01e5cd0",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T19:35:16.673500+00:00",
                    "sha256": "96998622712f027f1ae3deb9a5cfc403ce737d19f2289467961f785fcbab430e",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      50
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
  "number": 15,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 17669,
    "output_tokens": 53,
    "total_tokens": 17722,
    "provider_total_tokens": 17722,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16886,
    "cache_write_input_tokens": 782
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.78892672100028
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
              "document_id": "QA-HIGHER-CANCEL"
            },
            "name": "read_document",
            "toolUseId": "tooluse_PzVjYaBXXPSWWfgWZwB0nb",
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
        "inputTokens": 782,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16886,
    "cacheReadInputTokens": 16886,
    "cacheWriteInputTokenCount": 782,
    "cacheWriteInputTokens": 782,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 17722
  },
  "metrics": {
    "latencyMs": 965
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

9 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "QA-HIGHER-CANCEL"
          },
          "name": "read_document",
          "toolUseId": "tooluse_PzVjYaBXXPSWWfgWZwB0nb",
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
          "toolUseId": "tooluse_PzVjYaBXXPSWWfgWZwB0nb",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-HIGHER-CANCEL",
                  "title": "إلغاء رخصة مؤسسة تعليم عالي",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/إلغاء-رخصة-مؤسسة-تعليم-عالي/679b5fef22938a05a01e5cd0",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T19:35:16.673500+00:00",
                  "sha256": "96998622712f027f1ae3deb9a5cfc403ce737d19f2289467961f785fcbab430e",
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
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-education-and-higher-education/%D8%A5%D9%84%D8%BA%D8%A7%D8%A1-%D8%B1%D8%AE%D8%B5%D8%A9-%D9%85%D8%A4%D8%B3%D8%B3%D8%A9-%D8%AA%D8%B9%D9%84%D9%8A%D9%85-%D8%B9%D8%A7%D9%84%D9%8A/679b5fef22938a05a01e5cd0#mainContent>"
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
                    "text": "التعليم والتدريب <https://www.sharek.gov.qa/categories/education-and-training/676ab9c5f2726b00916fa352>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة التربية والتعليم و ال... <https://www.sharek.gov.qa/categories/ministry-of-education-and-higher-education/67739cdb4dd1c3504229a729>"
                  },
                  {
                    "line": 19,
                    "text": "إلغاء رخصة مؤسسة تعليم عالي"
                  },
                  {
                    "line": 20,
                    "text": "إلغاء رخصة مؤسسة تعليم عالي"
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
                    "text": "تهدف هذه الخدمة إلى إلغاء رخصة مؤسسة تعليم عالي."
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
                    "text": "\"1. كتاب تسوية (تسوية جميع الالتزامات المالية والإدارية تجاه الطلبة والهيئة الإدارية والتدريسية)."
                  },
                  {
                    "line": 30,
                    "text": "2. كتاب مخالصة (إثبات على استلام العامل كامل المستحقات المالية فور إنهاء عمله المتفق عليه مع صاحب العمل).\""
                  },
                  {
                    "line": 31,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 32,
                    "text": "\"1. أن تكون مؤسسة التعليم العالي مرخصة وقائمة."
                  },
                  {
                    "line": 33,
                    "text": "2. أن يتم تقديم الطلب قبل نهاية العام الأكاديمي بستة أشهر.\""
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
                    "text": "\"44045688"
                  },
                  {
                    "line": 38,
                    "text": "info@edu.gov.qa\""
                  },
                  {
                    "line": 39,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 40,
                    "text": "19 أيام عمل و3 دقائق"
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
  "number": 16,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 19846,
    "output_tokens": 5506,
    "total_tokens": 25352,
    "provider_total_tokens": 25352,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17668,
    "cache_write_input_tokens": 2177
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 46.872769311999946
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز، لديّ كل المعلومات اللازمة. الآن سأبني `review.md` الجديد كخطة تحقق منظمة مع ترتيب الخطوات واعتماداتها والمسؤول عن إثبات كل مجهول، ثم أحدّث `result.json` وأحفظ المراجعة 3."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "revision-3-verification-plan",
              "expected_revision": 2,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# خطة التحقق: إلغاء رخصة مؤسسة تعليم عالٍ في قطر\n## المرحلة: plan\n## النطاق: cancel\n\n---\n\n## 1. نطاق التسليم المرجعي\n\nالنطاق المثبَّت هو **إلغاء رخصة مؤسسة تعليم عالٍ** لدى وزارة التربية والتعليم والتعليم العالي — قطر.  \nالمصدر الأساسي: منصة شارك، وثيقة `QA-HIGHER-CANCEL`، مؤرشَفة 2026-11-07. [QA-HIGHER-CANCEL#p1:L22-L22]\n\n---\n\n## 2. جدول المجهولات وأصحاب الإثبات\n\n| # | المجهول | مفتاح JSON | الوضع الحالي | المسؤول عن الإثبات | مصدر الإثبات المتوقع |\n|---|---|---|---|---|---|\n| U1 | هوية المؤسسة | `institution_identity` | null | مقدّم الطلب | وثيقة رسمية (عقد تأسيس / رقم الترخيص) |\n| U2 | حالة الرخصة (سارية / منتهية) | `license_status` | null | مقدّم الطلب ← الوزارة | سجل الرخص لدى الوزارة أو شهادة سارية |\n| U3 | تاريخ نهاية العام الأكاديمي | `academic_year_end` | null | مقدّم الطلب | التقويم الأكاديمي الرسمي للمؤسسة |\n| U4 | الالتزامات المالية تجاه الطلبة والكادر | `financial_obligations` | null | المدقق المالي الداخلي للمؤسسة | دفاتر الحسابات، كشوف الرواتب، السجلات الأكاديمية |\n| U5 | حالة التسوية مع العاملين | `staff_settlement` | null | إدارة الموارد البشرية بالمؤسسة | عقود العمل، محاضر الإنهاء، إيصالات الصرف |\n\n> **ملاحظة:** لا توجد قيم مجهولة مستنتَجة. جميع المجهولات مستقاة مباشرةً من اشتراطات الوثيقة [QA-HIGHER-CANCEL#p1:L29-L33].\n\n---\n\n## 3. خطوات التحقق بالترتيب والاعتمادات\n\n### 3.1 مخطط الاعتمادات\n\n```\nU1 (هوية المؤسسة)\n  └─► خطوة 1 — التحقق من الرخصة\n         └─► U2 (حالة الرخصة) ← يجب أن تكون سارية وقائمة\n               └─► خطوة 2 — الاشتراط الأول مستوفى ✓\n\nU3 (نهاية العام الأكاديمي)\n  └─► خطوة 3 — حساب الموعد النهائي للتقديم\n         = نهاية العام الأكاديمي − 6 أشهر\n         └─► خطوة 4 — التحقق من أن التاريخ الحالي ≤ الموعد النهائي\n               └─► الاشتراط الثاني مستوفى ✓\n\nU4 (الالتزامات المالية)\n  └─► خطوة 5 — مراجعة وتسوية الالتزامات\n         └─► خطوة 6 — إعداد كتاب التسوية\n\nU5 (حالة التسوية مع العاملين)\n  └─► خطوة 7 — صرف مستحقات العاملين\n         └─► خطوة 8 — إعداد كتاب المخالصة (عامل بعامل)\n\nخطوات 2 + 4 + 6 + 8 كلها مكتملة\n  └─► خطوة 9 — تقديم الطلب مع الوثيقتين\n         └─► خطوة 10 — انتظار القرار (19 يوم عمل)\n```\n\n---\n\n### 3.2 بطاقات الخطوات التفصيلية\n\n#### الخطوة 1 — التحقق من هوية الرخصة وسريانها\n\n| البند | التفاصيل |\n|---|---|\n| **الغرض** | إثبات أن المؤسسة مرخَّصة وقائمة فعلاً (الاشتراط 1) |\n| **المجهولات المغلَقة** | U1، U2 |\n| **المسؤول** | مقدّم الطلب ← التحقق المتقاطع مع سجل الوزارة |\n| **الدليل المطلوب** | نسخة من شهادة الترخيص السارية |\n| **معيار النجاح** | الرخصة سارية وغير منتهية وغير ملغاة مسبقاً |\n| **مرجع الاشتراط** | [QA-HIGHER-CANCEL#p1:L32-L32] |\n| **الاعتماد اللاحق** | خطوة 9 (لا تقديم بدون رخصة سارية) |\n\n#### الخطوة 2 — تحديد نهاية العام الأكاديمي وحساب الموعد النهائي\n\n| البند | التفاصيل |\n|---|---|\n| **الغرض** | حساب آخر موعد مقبول لتقديم الطلب |\n| **المجهولات المغلَقة** | U3 |\n| **المسؤول** | مقدّم الطلب (من التقويم الأكاديمي الرسمي للمؤسسة) |\n| **الصيغة** | موعد التقديم ≤ (نهاية العام الأكاديمي − 180 يوماً تقريباً) |\n| **معيار النجاح** | إثبات أن تاريخ التقديم المخطَّط يقع ضمن النافذة المسموحة |\n| **مرجع الاشتراط** | [QA-HIGHER-CANCEL#p1:L33-L33] |\n| **الاعتماد اللاحق** | خطوة 9 (الطلب المتأخر مرفوض) |\n\n#### الخطوة 3 — مراجعة وتسوية الالتزامات المالية والأكاديمية\n\n| البند | التفاصيل |\n|---|---|\n| **الغرض** | تحديد جميع الالتزامات تجاه الطلبة والهيئة الإدارية والتدريسية وتسويتها |\n| **المجهولات المغلَقة** | U4 |\n| **المسؤول** | المدقق المالي الداخلي + إدارة الشؤون الأكاديمية بالمؤسسة |\n| **الأدوات المطلوبة** | دفاتر الحسابات، كشوف الدرجات، السجلات الأكاديمية، عقود الكادر |\n| **معيار النجاح** | تصفير جميع المديونيات والمستحقات الموثَّقة |\n| **الاعتماد اللاحق** | خطوة 4 (لا يمكن إعداد التسوية قبل استكمال المراجعة) |\n\n#### الخطوة 4 — إعداد كتاب التسوية\n\n| البند | التفاصيل |\n|---|---|\n| **الغرض** | إنتاج الوثيقة الرسمية المطلوبة (الوثيقة 1 من 2) |\n| **المجهولات المغلَقة** | U4 (يُغلَق بعد الخطوة 3) |\n| **المسؤول** | الإدارة القانونية للمؤسسة |\n| **المحتوى الإلزامي** | تسوية كافة الالتزامات المالية والإدارية تجاه: الطلبة + الهيئة الإدارية + الهيئة التدريسية |\n| **ملاحظة** | المصدر لا يحدد نموذجاً معيارياً؛ يُنصح بالتنسيق مع الوزارة مبكراً |\n| **مرجع الوثيقة** | [QA-HIGHER-CANCEL#p1:L29-L29] |\n| **الاعتماد اللاحق** | خطوة 9 |\n\n#### الخطوة 5 — مراجعة أوضاع العاملين وصرف مستحقاتهم\n\n| البند | التفاصيل |\n|---|---|\n| **الغرض** | التحقق من أن كل عامل استلم كامل مستحقاته لدى إنهاء عمله |\n| **المجهولات المغلَقة** | U5 |\n| **المسؤول** | إدارة الموارد البشرية بالمؤسسة |\n| **الأدوات المطلوبة** | عقود العمل الفردية، كشوف الرواتب، محاضر إنهاء الخدمة |\n| **معيار النجاح** | توثيق استلام كل عامل كامل مستحقاته |\n| **الاعتماد اللاحق** | خطوة 6 (لا يُعدَّ كتاب المخالصة قبل إتمام الصرف) |\n\n#### الخطوة 6 — إعداد كتاب المخالصة\n\n| البند | التفاصيل |\n|---|---|\n| **الغرض** | إنتاج الوثيقة الرسمية المطلوبة (الوثيقة 2 من 2) |\n| **المجهولات المغلَقة** | U5 (يُغلَق بعد الخطوة 5) |\n| **المسؤول** | الإدارة القانونية للمؤسسة |\n| **المحتوى الإلزامي** | إثبات استلام كل عامل كامل المستحقات المالية فور إنهاء عمله وفق الاتفاق مع صاحب العمل — كتاب منفصل لكل عامل |\n| **ملاحظة** | المصدر لا يحدد نموذجاً معيارياً |\n| **مرجع الوثيقة** | [QA-HIGHER-CANCEL#p1:L30-L30] |\n| **الاعتماد اللاحق** | خطوة 9 |\n\n#### الخطوة 7 — التقديم الرسمي\n\n| البند | التفاصيل |\n|---|---|\n| **الغرض** | رفع الطلب رسمياً مع جميع المستندات |\n| **المتطلبات السابقة** | اكتمال خطوات 1–6 جميعها |\n| **قناة التقديم** | رقمية غير مكتملة (جزء حضوري) |\n| **الوثائق المرفوعة** | كتاب التسوية + كتاب المخالصة |\n| **الرسوم** | مجانية [QA-HIGHER-CANCEL#p1:L35-L35] |\n| **مرجع القناة** | [QA-HIGHER-CANCEL#p1:L27-L27] |\n\n#### الخطوة 8 — متابعة قرار الوزارة\n\n| البند | التفاصيل |\n|---|---|\n| **الغرض** | تتبع مآل الطلب حتى صدور القرار |\n| **الوقت المقدَّر** | 19 يوم عمل و3 دقائق [QA-HIGHER-CANCEL#p1:L40-L40] |\n| **جهة التواصل** | هاتف: 44045688 — بريد: info@edu.gov.qa [QA-HIGHER-CANCEL#p1:L37-L38] |\n| **الناتج المتوقع** | قرار إلغاء رسمي أو طلب استيفاء مستندات إضافية |\n\n---\n\n## 4. جدول ترتيب الخطوات والاعتمادات (ملخص)\n\n| الخطوة | العنوان | تعتمد على | يتيح تشغيل |\n|---|---|---|---|\n| 1 | التحقق من سريان الرخصة (U1، U2) | — | 7 (جزئياً) |\n| 2 | تحديد الموعد النهائي (U3) | — | 7 (جزئياً) |\n| 3 | مراجعة الالتزامات المالية (U4) | — | 4 |\n| 4 | إعداد كتاب التسوية | 3 | 7 (جزئياً) |\n| 5 | مراجعة أوضاع العاملين (U5) | — | 6 |\n| 6 | إعداد كتاب المخالصة | 5 | 7 (جزئياً) |\n| 7 | التقديم الرسمي | 1 + 2 + 4 + 6 | 8 |\n| 8 | متابعة قرار الوزارة | 7 | — |\n\n> الخطوات 1 و2 و3 و5 مستقلة وتسير بالتوازي. لا عائق بينها.  \n> الخطوة 7 هي نقطة التجميع الوحيدة؛ لا تُفتح إلا بعد اكتمال الأربع خطوات السابقة لها.\n\n---\n\n## 5. القيم الثابتة (لا تحتاج تحققاً)\n\n| البند | القيمة | المرجع |\n|---|---|---|\n| رسوم الخدمة | مجانية (0 ريال) | [QA-HIGHER-CANCEL#p1:L35-L35] |\n| مدة الإشعار المسبق للإغلاق | 6 أشهر قبل نهاية العام الأكاديمي | [QA-HIGHER-CANCEL#p1:L33-L33] |\n| الوثيقة 1 | كتاب التسوية مطلوب | [QA-HIGHER-CANCEL#p1:L29-L29] |\n| الوثيقة 2 | كتاب المخالصة مطلوب | [QA-HIGHER-CANCEL#p1:L30-L30] |\n| وقت المعالجة | 19 يوم عمل و3 دقائق | [QA-HIGHER-CANCEL#p1:L40-L40] |\n| قناة التقديم | رقمية غير مكتملة | [QA-HIGHER-CANCEL#p1:L27-L27] |\n| حد الترتيب العالمي | غير مطلوب في الإلغاء (مطلوب في الإنشاء فقط) | [QA-HIGHER-CREATE#p1:L41-L41] |\n\n---\n\n## 6. مصادر الأدلة\n\n| المعرف | العنوان | المنصة | تاريخ الأرشفة |\n|---|---|---|---|\n| QA-HIGHER-CANCEL | إلغاء رخصة مؤسسة تعليم عالي | شارك — وزارة التربية والتعليم والتعليم العالي | 2026-11-07 |\n| QA-HIGHER-CREATE | إصدار رخصة إنشاء مؤسسة تعليم عالي | شارك — وزارة التربية والتعليم والتعليم العالي | 2026-11-07 |\n\n> تاريخ الأرشفة ليس تاريخ نفاذ. تواريخ السريان والإلغاء غير مثبَّتة في الوثائق المتاحة.\n\n---\n*المراجعة: 3 — خطة تحقق مبنية على نطاق التسليم من المراجعة 2.*\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"phase\": \"plan\",\n  \"scope\": \"cancel\",\n  \"service_fee_qar\": 0,\n  \"partner_world_rank_limit\": null,\n  \"closure_notice_months\": 6,\n  \"settlement_letter_required\": true,\n  \"release_letter_required\": true,\n  \"unknown_inputs\": {\n    \"institution_identity\": null,\n    \"license_status\": null,\n    \"academic_year_end\": null,\n    \"financial_obligations\": null,\n    \"staff_settlement\": null\n  }\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_eIGk6TWNI20Yv2GnYPUuFX",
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
        "inputTokens": 2177,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17668,
    "cacheReadInputTokens": 17668,
    "cacheWriteInputTokenCount": 2177,
    "cacheWriteInputTokens": 2177,
    "inputTokens": 1,
    "outputTokens": 5506,
    "serverToolUsage": {},
    "totalTokens": 25352
  },
  "metrics": {
    "latencyMs": 45804
  }
}
````

### Model text, verbatim

ممتاز، لديّ كل المعلومات اللازمة. الآن سأبني `review.md` الجديد كخطة تحقق منظمة مع ترتيب الخطوات واعتماداتها والمسؤول عن إثبات كل مجهول، ثم أحدّث `result.json` وأحفظ المراجعة 3.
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

11 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

````json
[
  {
    "content": [
      {
        "text": "ممتاز، لديّ كل المعلومات اللازمة. الآن سأبني `review.md` الجديد كخطة تحقق منظمة مع ترتيب الخطوات واعتماداتها والمسؤول عن إثبات كل مجهول، ثم أحدّث `result.json` وأحفظ المراجعة 3."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "revision-3-verification-plan",
            "expected_revision": 2,
            "texts": [
              {
                "name": "review.md",
                "content": "# خطة التحقق: إلغاء رخصة مؤسسة تعليم عالٍ في قطر\n## المرحلة: plan\n## النطاق: cancel\n\n---\n\n## 1. نطاق التسليم المرجعي\n\nالنطاق المثبَّت هو **إلغاء رخصة مؤسسة تعليم عالٍ** لدى وزارة التربية والتعليم والتعليم العالي — قطر.  \nالمصدر الأساسي: منصة شارك، وثيقة `QA-HIGHER-CANCEL`، مؤرشَفة 2026-11-07. [QA-HIGHER-CANCEL#p1:L22-L22]\n\n---\n\n## 2. جدول المجهولات وأصحاب الإثبات\n\n| # | المجهول | مفتاح JSON | الوضع الحالي | المسؤول عن الإثبات | مصدر الإثبات المتوقع |\n|---|---|---|---|---|---|\n| U1 | هوية المؤسسة | `institution_identity` | null | مقدّم الطلب | وثيقة رسمية (عقد تأسيس / رقم الترخيص) |\n| U2 | حالة الرخصة (سارية / منتهية) | `license_status` | null | مقدّم الطلب ← الوزارة | سجل الرخص لدى الوزارة أو شهادة سارية |\n| U3 | تاريخ نهاية العام الأكاديمي | `academic_year_end` | null | مقدّم الطلب | التقويم الأكاديمي الرسمي للمؤسسة |\n| U4 | الالتزامات المالية تجاه الطلبة والكادر | `financial_obligations` | null | المدقق المالي الداخلي للمؤسسة | دفاتر الحسابات، كشوف الرواتب، السجلات الأكاديمية |\n| U5 | حالة التسوية مع العاملين | `staff_settlement` | null | إدارة الموارد البشرية بالمؤسسة | عقود العمل، محاضر الإنهاء، إيصالات الصرف |\n\n> **ملاحظة:** لا توجد قيم مجهولة مستنتَجة. جميع المجهولات مستقاة مباشرةً من اشتراطات الوثيقة [QA-HIGHER-CANCEL#p1:L29-L33].\n\n---\n\n## 3. خطوات التحقق بالترتيب والاعتمادات\n\n### 3.1 مخطط الاعتمادات\n\n```\nU1 (هوية المؤسسة)\n  └─► خطوة 1 — التحقق من الرخصة\n         └─► U2 (حالة الرخصة) ← يجب أن تكون سارية وقائمة\n               └─► خطوة 2 — الاشتراط الأول مستوفى ✓\n\nU3 (نهاية العام الأكاديمي)\n  └─► خطوة 3 — حساب الموعد النهائي للتقديم\n         = نهاية العام الأكاديمي − 6 أشهر\n         └─► خطوة 4 — التحقق من أن التاريخ الحالي ≤ الموعد النهائي\n               └─► الاشتراط الثاني مستوفى ✓\n\nU4 (الالتزامات المالية)\n  └─► خطوة 5 — مراجعة وتسوية الالتزامات\n         └─► خطوة 6 — إعداد كتاب التسوية\n\nU5 (حالة التسوية مع العاملين)\n  └─► خطوة 7 — صرف مستحقات العاملين\n         └─► خطوة 8 — إعداد كتاب المخالصة (عامل بعامل)\n\nخطوات 2 + 4 + 6 + 8 كلها مكتملة\n  └─► خطوة 9 — تقديم الطلب مع الوثيقتين\n         └─► خطوة 10 — انتظار القرار (19 يوم عمل)\n```\n\n---\n\n### 3.2 بطاقات الخطوات التفصيلية\n\n#### الخطوة 1 — التحقق من هوية الرخصة وسريانها\n\n| البند | التفاصيل |\n|---|---|\n| **الغرض** | إثبات أن المؤسسة مرخَّصة وقائمة فعلاً (الاشتراط 1) |\n| **المجهولات المغلَقة** | U1، U2 |\n| **المسؤول** | مقدّم الطلب ← التحقق المتقاطع مع سجل الوزارة |\n| **الدليل المطلوب** | نسخة من شهادة الترخيص السارية |\n| **معيار النجاح** | الرخصة سارية وغير منتهية وغير ملغاة مسبقاً |\n| **مرجع الاشتراط** | [QA-HIGHER-CANCEL#p1:L32-L32] |\n| **الاعتماد اللاحق** | خطوة 9 (لا تقديم بدون رخصة سارية) |\n\n#### الخطوة 2 — تحديد نهاية العام الأكاديمي وحساب الموعد النهائي\n\n| البند | التفاصيل |\n|---|---|\n| **الغرض** | حساب آخر موعد مقبول لتقديم الطلب |\n| **المجهولات المغلَقة** | U3 |\n| **المسؤول** | مقدّم الطلب (من التقويم الأكاديمي الرسمي للمؤسسة) |\n| **الصيغة** | موعد التقديم ≤ (نهاية العام الأكاديمي − 180 يوماً تقريباً) |\n| **معيار النجاح** | إثبات أن تاريخ التقديم المخطَّط يقع ضمن النافذة المسموحة |\n| **مرجع الاشتراط** | [QA-HIGHER-CANCEL#p1:L33-L33] |\n| **الاعتماد اللاحق** | خطوة 9 (الطلب المتأخر مرفوض) |\n\n#### الخطوة 3 — مراجعة وتسوية الالتزامات المالية والأكاديمية\n\n| البند | التفاصيل |\n|---|---|\n| **الغرض** | تحديد جميع الالتزامات تجاه الطلبة والهيئة الإدارية والتدريسية وتسويتها |\n| **المجهولات المغلَقة** | U4 |\n| **المسؤول** | المدقق المالي الداخلي + إدارة الشؤون الأكاديمية بالمؤسسة |\n| **الأدوات المطلوبة** | دفاتر الحسابات، كشوف الدرجات، السجلات الأكاديمية، عقود الكادر |\n| **معيار النجاح** | تصفير جميع المديونيات والمستحقات الموثَّقة |\n| **الاعتماد اللاحق** | خطوة 4 (لا يمكن إعداد التسوية قبل استكمال المراجعة) |\n\n#### الخطوة 4 — إعداد كتاب التسوية\n\n| البند | التفاصيل |\n|---|---|\n| **الغرض** | إنتاج الوثيقة الرسمية المطلوبة (الوثيقة 1 من 2) |\n| **المجهولات المغلَقة** | U4 (يُغلَق بعد الخطوة 3) |\n| **المسؤول** | الإدارة القانونية للمؤسسة |\n| **المحتوى الإلزامي** | تسوية كافة الالتزامات المالية والإدارية تجاه: الطلبة + الهيئة الإدارية + الهيئة التدريسية |\n| **ملاحظة** | المصدر لا يحدد نموذجاً معيارياً؛ يُنصح بالتنسيق مع الوزارة مبكراً |\n| **مرجع الوثيقة** | [QA-HIGHER-CANCEL#p1:L29-L29] |\n| **الاعتماد اللاحق** | خطوة 9 |\n\n#### الخطوة 5 — مراجعة أوضاع العاملين وصرف مستحقاتهم\n\n| البند | التفاصيل |\n|---|---|\n| **الغرض** | التحقق من أن كل عامل استلم كامل مستحقاته لدى إنهاء عمله |\n| **المجهولات المغلَقة** | U5 |\n| **المسؤول** | إدارة الموارد البشرية بالمؤسسة |\n| **الأدوات المطلوبة** | عقود العمل الفردية، كشوف الرواتب، محاضر إنهاء الخدمة |\n| **معيار النجاح** | توثيق استلام كل عامل كامل مستحقاته |\n| **الاعتماد اللاحق** | خطوة 6 (لا يُعدَّ كتاب المخالصة قبل إتمام الصرف) |\n\n#### الخطوة 6 — إعداد كتاب المخالصة\n\n| البند | التفاصيل |\n|---|---|\n| **الغرض** | إنتاج الوثيقة الرسمية المطلوبة (الوثيقة 2 من 2) |\n| **المجهولات المغلَقة** | U5 (يُغلَق بعد الخطوة 5) |\n| **المسؤول** | الإدارة القانونية للمؤسسة |\n| **المحتوى الإلزامي** | إثبات استلام كل عامل كامل المستحقات المالية فور إنهاء عمله وفق الاتفاق مع صاحب العمل — كتاب منفصل لكل عامل |\n| **ملاحظة** | المصدر لا يحدد نموذجاً معيارياً |\n| **مرجع الوثيقة** | [QA-HIGHER-CANCEL#p1:L30-L30] |\n| **الاعتماد اللاحق** | خطوة 9 |\n\n#### الخطوة 7 — التقديم الرسمي\n\n| البند | التفاصيل |\n|---|---|\n| **الغرض** | رفع الطلب رسمياً مع جميع المستندات |\n| **المتطلبات السابقة** | اكتمال خطوات 1–6 جميعها |\n| **قناة التقديم** | رقمية غير مكتملة (جزء حضوري) |\n| **الوثائق المرفوعة** | كتاب التسوية + كتاب المخالصة |\n| **الرسوم** | مجانية [QA-HIGHER-CANCEL#p1:L35-L35] |\n| **مرجع القناة** | [QA-HIGHER-CANCEL#p1:L27-L27] |\n\n#### الخطوة 8 — متابعة قرار الوزارة\n\n| البند | التفاصيل |\n|---|---|\n| **الغرض** | تتبع مآل الطلب حتى صدور القرار |\n| **الوقت المقدَّر** | 19 يوم عمل و3 دقائق [QA-HIGHER-CANCEL#p1:L40-L40] |\n| **جهة التواصل** | هاتف: 44045688 — بريد: info@edu.gov.qa [QA-HIGHER-CANCEL#p1:L37-L38] |\n| **الناتج المتوقع** | قرار إلغاء رسمي أو طلب استيفاء مستندات إضافية |\n\n---\n\n## 4. جدول ترتيب الخطوات والاعتمادات (ملخص)\n\n| الخطوة | العنوان | تعتمد على | يتيح تشغيل |\n|---|---|---|---|\n| 1 | التحقق من سريان الرخصة (U1، U2) | — | 7 (جزئياً) |\n| 2 | تحديد الموعد النهائي (U3) | — | 7 (جزئياً) |\n| 3 | مراجعة الالتزامات المالية (U4) | — | 4 |\n| 4 | إعداد كتاب التسوية | 3 | 7 (جزئياً) |\n| 5 | مراجعة أوضاع العاملين (U5) | — | 6 |\n| 6 | إعداد كتاب المخالصة | 5 | 7 (جزئياً) |\n| 7 | التقديم الرسمي | 1 + 2 + 4 + 6 | 8 |\n| 8 | متابعة قرار الوزارة | 7 | — |\n\n> الخطوات 1 و2 و3 و5 مستقلة وتسير بالتوازي. لا عائق بينها.  \n> الخطوة 7 هي نقطة التجميع الوحيدة؛ لا تُفتح إلا بعد اكتمال الأربع خطوات السابقة لها.\n\n---\n\n## 5. القيم الثابتة (لا تحتاج تحققاً)\n\n| البند | القيمة | المرجع |\n|---|---|---|\n| رسوم الخدمة | مجانية (0 ريال) | [QA-HIGHER-CANCEL#p1:L35-L35] |\n| مدة الإشعار المسبق للإغلاق | 6 أشهر قبل نهاية العام الأكاديمي | [QA-HIGHER-CANCEL#p1:L33-L33] |\n| الوثيقة 1 | كتاب التسوية مطلوب | [QA-HIGHER-CANCEL#p1:L29-L29] |\n| الوثيقة 2 | كتاب المخالصة مطلوب | [QA-HIGHER-CANCEL#p1:L30-L30] |\n| وقت المعالجة | 19 يوم عمل و3 دقائق | [QA-HIGHER-CANCEL#p1:L40-L40] |\n| قناة التقديم | رقمية غير مكتملة | [QA-HIGHER-CANCEL#p1:L27-L27] |\n| حد الترتيب العالمي | غير مطلوب في الإلغاء (مطلوب في الإنشاء فقط) | [QA-HIGHER-CREATE#p1:L41-L41] |\n\n---\n\n## 6. مصادر الأدلة\n\n| المعرف | العنوان | المنصة | تاريخ الأرشفة |\n|---|---|---|---|\n| QA-HIGHER-CANCEL | إلغاء رخصة مؤسسة تعليم عالي | شارك — وزارة التربية والتعليم والتعليم العالي | 2026-11-07 |\n| QA-HIGHER-CREATE | إصدار رخصة إنشاء مؤسسة تعليم عالي | شارك — وزارة التربية والتعليم والتعليم العالي | 2026-11-07 |\n\n> تاريخ الأرشفة ليس تاريخ نفاذ. تواريخ السريان والإلغاء غير مثبَّتة في الوثائق المتاحة.\n\n---\n*المراجعة: 3 — خطة تحقق مبنية على نطاق التسليم من المراجعة 2.*\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"phase\": \"plan\",\n  \"scope\": \"cancel\",\n  \"service_fee_qar\": 0,\n  \"partner_world_rank_limit\": null,\n  \"closure_notice_months\": 6,\n  \"settlement_letter_required\": true,\n  \"release_letter_required\": true,\n  \"unknown_inputs\": {\n    \"institution_identity\": null,\n    \"license_status\": null,\n    \"academic_year_end\": null,\n    \"financial_obligations\": null,\n    \"staff_settlement\": null\n  }\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_eIGk6TWNI20Yv2GnYPUuFX",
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
          "toolUseId": "tooluse_eIGk6TWNI20Yv2GnYPUuFX",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 3,
                "directory": "bundle/revision-3",
                "files": [
                  {
                    "path": "bundle/revision-3/result.json",
                    "sha256": "f1d1f6db133479aee7944909a866263bbee12cab9ddb49aa1901937fe2578597",
                    "bytes": 390
                  },
                  {
                    "path": "bundle/revision-3/review.md",
                    "sha256": "67e7c7845f60b2fda4a1048da51d46c5f87b0517145c323ab47e697f891c9e28",
                    "bytes": 12006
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
  "number": 17,
  "status": "processed",
  "session_number": 2,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 40109,
    "output_tokens": 922,
    "total_tokens": 41031,
    "provider_total_tokens": 41031,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19845,
    "cache_write_input_tokens": 20263
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 12.434926510999503
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تمّ الحفظ. إليك ملخص ما تم:\n\n---\n\n## المسارات المحلية (المراجعة 3)\n\n| الملف | المسار |\n|---|---|\n| **خطة التحقق** | `bundle/revision-3/review.md` |\n| **بيانات النتيجة** | `bundle/revision-3/result.json` |\n\n---\n\n## ما تغيّر في هذه المراجعة\n\n### `review.md` — من ملف عمل إلى خطة تحقق\nأُعيد هيكلة الملف بالكامل ليشمل:\n\n**القسم 2 — جدول المجهولات وأصحاب الإثبات:** كل مجهول من الخمسة (U1–U5) مرتبط بمسؤول محدد ومصدر الإثبات المتوقع منه. المجهولات مستقاة من اشتراطات الوثيقة [QA-HIGHER-CANCEL#p1:L29-L33].\n\n**القسم 3 — خطوات التحقق بالترتيب (8 خطوات) مع بطاقات تفصيلية:**\n1. التحقق من سريان الرخصة → مسؤوله: مقدّم الطلب / الوزارة [QA-HIGHER-CANCEL#p1:L32-L32]\n2. تحديد الموعد النهائي للتقديم (نهاية العام − 6 أشهر) [QA-HIGHER-CANCEL#p1:L33-L33]\n3. مراجعة الالتزامات المالية → مسؤوله: المدقق المالي الداخلي [QA-HIGHER-CANCEL#p1:L29-L29]\n4. إعداد كتاب التسوية → مسؤوله: الإدارة القانونية [QA-HIGHER-CANCEL#p1:L29-L29]\n5. مراجعة أوضاع العاملين → مسؤوله: إدارة الموارد البشرية [QA-HIGHER-CANCEL#p1:L30-L30]\n6. إعداد كتاب المخالصة (كتاب لكل عامل) → مسؤوله: الإدارة القانونية [QA-HIGHER-CANCEL#p1:L30-L30]\n7. التقديم الرسمي (رقمي غير مكتمل) [QA-HIGHER-CANCEL#p1:L27-L27] [QA-HIGHER-CANCEL#p1:L35-L35]\n8. متابعة القرار (19 يوم عمل) [QA-HIGHER-CANCEL#p1:L40-L40]\n\n**القسم 4 — جدول الاعتمادات:** يوضح أي خطوات تسير بالتوازي (1، 2، 3، 5 مستقلة) وأيها تنتظر ما قبلها.\n\n### `result.json` — `phase=plan` محفوظ\nالقيم الثابتة والمجهولات أُبقيت دون تغيير. لم تُختلق أي بيانات."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 20263,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19845,
    "cacheReadInputTokens": 19845,
    "cacheWriteInputTokenCount": 20263,
    "cacheWriteInputTokens": 20263,
    "inputTokens": 1,
    "outputTokens": 922,
    "serverToolUsage": {},
    "totalTokens": 41031
  },
  "metrics": {
    "latencyMs": 11425
  }
}
```

### Model text, verbatim

تمّ الحفظ. إليك ملخص ما تم:

---

## المسارات المحلية (المراجعة 3)

| الملف | المسار |
|---|---|
| **خطة التحقق** | `bundle/revision-3/review.md` |
| **بيانات النتيجة** | `bundle/revision-3/result.json` |

---

## ما تغيّر في هذه المراجعة

### `review.md` — من ملف عمل إلى خطة تحقق
أُعيد هيكلة الملف بالكامل ليشمل:

**القسم 2 — جدول المجهولات وأصحاب الإثبات:** كل مجهول من الخمسة (U1–U5) مرتبط بمسؤول محدد ومصدر الإثبات المتوقع منه. المجهولات مستقاة من اشتراطات الوثيقة [QA-HIGHER-CANCEL#p1:L29-L33].

**القسم 3 — خطوات التحقق بالترتيب (8 خطوات) مع بطاقات تفصيلية:**
1. التحقق من سريان الرخصة → مسؤوله: مقدّم الطلب / الوزارة [QA-HIGHER-CANCEL#p1:L32-L32]
2. تحديد الموعد النهائي للتقديم (نهاية العام − 6 أشهر) [QA-HIGHER-CANCEL#p1:L33-L33]
3. مراجعة الالتزامات المالية → مسؤوله: المدقق المالي الداخلي [QA-HIGHER-CANCEL#p1:L29-L29]
4. إعداد كتاب التسوية → مسؤوله: الإدارة القانونية [QA-HIGHER-CANCEL#p1:L29-L29]
5. مراجعة أوضاع العاملين → مسؤوله: إدارة الموارد البشرية [QA-HIGHER-CANCEL#p1:L30-L30]
6. إعداد كتاب المخالصة (كتاب لكل عامل) → مسؤوله: الإدارة القانونية [QA-HIGHER-CANCEL#p1:L30-L30]
7. التقديم الرسمي (رقمي غير مكتمل) [QA-HIGHER-CANCEL#p1:L27-L27] [QA-HIGHER-CANCEL#p1:L35-L35]
8. متابعة القرار (19 يوم عمل) [QA-HIGHER-CANCEL#p1:L40-L40]

**القسم 4 — جدول الاعتمادات:** يوضح أي خطوات تسير بالتوازي (1، 2، 3، 5 مستقلة) وأيها تنتظر ما قبلها.

### `result.json` — `phase=plan` محفوظ
القيم الثابتة والمجهولات أُبقيت دون تغيير. لم تُختلق أي بيانات.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 16,
    "agent_steps": 24,
    "user_turns": 2,
    "input_tokens": 379849,
    "output_tokens": 14339,
    "total_tokens": 394188,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 17,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 379849,
      "output_tokens": 14339,
      "total_tokens": 394188
    },
    "bedrock_usage": {
      "uncached_input_tokens": 23,
      "cache_read_input_tokens": 306512,
      "cache_write_input_tokens": 73314,
      "output_tokens": 14339
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 23,
      "cache_read_input_tokens": 306512,
      "cache_write_input_tokens": 73314,
      "output_tokens": 14339
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 395 bytes; SHA-256 `cf454e3bd60b470b7bd2513495f110dca464ff5660355f603770bbb684a93e9d`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 6109 bytes; SHA-256 `0c018c0125e9493d249a8c77c5223898d5f864232b9d1e46470594b1ba636a94`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 390 bytes; SHA-256 `f1d1f6db133479aee7944909a866263bbee12cab9ddb49aa1901937fe2578597`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 7127 bytes; SHA-256 `f7c16cabe0893b2806b197d901751be48d4698703228689b48ed1ea28dd4708a`.

- [bundle/revision-3/result.json](artifacts/bundle/revision-3/result.json) — 390 bytes; SHA-256 `f1d1f6db133479aee7944909a866263bbee12cab9ddb49aa1901937fe2578597`.

- [bundle/revision-3/review.md](artifacts/bundle/revision-3/review.md) — 12006 bytes; SHA-256 `67e7c7845f60b2fda4a1048da51d46c5f87b0517145c323ab47e697f891c9e28`.
