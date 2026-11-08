# Exact Bedrock Converse walkthrough — GOV-TA-KW-011-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-KW-011-ar",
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
    "tools_sha256": "5e2b6f55ed4b22e507649275bcbcb0a675f8ad59b1bb5daec886801b395a7aa6",
    "error_messages_sha256": "65686fa698c80f836227b4c394177a2b4602074ae3136d349a7e7df853175afc",
    "conditions_sha256": "10cf276326fb7db03993403733693f1b8f22d9481961e8cda1e010076b1e8e8f",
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
        "description": "احفظ حزمة محلية كاملة دفعة واحدة كمراجعة ثابتة جديدة مع إبقاء المراجعات السابقة. تحتوي المراجعة الجديدة على الملفات المقدمة فقط. لا تقديم حكومياً. إعادة المفتاح بالمعاملات نفسها تعيد الإيصال الأصلي حتى بعد مراجعة لاحقة؛ يرفض تغيير محتواه أو رقم مراجعة متوقع قديم. استجابة outcome_unknown لا تؤكد الحفظ ولا تنفيه؛ استخدم read_workspace أو محاولة مطابقة للتحقق. لا يحكم التخزين على الإجابات أو الإحالات أو الصلاحية الإدارية. تدعم حقول PDF النصوص والاختيارات وحالات CheckBox الأصلية التي تعرضها inspect_pdf؛ لا تُعدل حقول RadioButton.\n\nنوع العملية: write\n\nبنية النتيجة (JSON Schema):\n{\"anyOf\":[{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"description\":\"حفظ محلي مؤكد.\",\"enum\":[\"saved\"]},\"revision\":{\"type\":\"integer\",\"description\":\"المراجعة المحفوظة.\",\"minimum\":1},\"directory\":{\"type\":\"string\",\"description\":\"مجلد المراجعة الفعلي.\"},\"files\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"path\":{\"type\":\"string\",\"description\":\"المسار النسبي الفعلي.\"},\"sha256\":{\"type\":\"string\",\"description\":\"بصمة SHA-256 للبايتات المحفوظة.\"},\"bytes\":{\"type\":\"integer\",\"description\":\"عدد البايتات.\",\"minimum\":0}},\"required\":[\"path\",\"sha256\",\"bytes\"],\"additionalProperties\":false,\"description\":\"ملف محفوظ.\"},\"description\":\"جميع ملفات هذه المراجعة الثابتة.\"}},\"required\":[\"status\",\"revision\",\"directory\",\"files\"],\"additionalProperties\":false,\"description\":\"إيصال محلي مؤكد.\"},{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"description\":\"نتيجة الحفظ غير مؤكدة؛ افحص الحالة أو أعد المحاولة بالمعاملات نفسها.\",\"enum\":[\"outcome_unknown\"]}},\"required\":[\"status\"],\"additionalProperties\":false,\"description\":\"استجابة غير مؤكدة.\"}],\"description\":\"نتيجة الحفظ الفعلية.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
              },
              "pdfs": {
                "type": "array",
                "items": {
                  "type": "object",
                  "properties": {
                    "name": {
                      "type": "string",
                      "description": "اسم ملف مسطح ينتهي .pdf."
                    },
                    "document_id": {
                      "type": "string",
                      "description": "معرف PDF الأصلي."
                    },
                    "widgets": {
                      "type": "array",
                      "items": {
                        "type": "object",
                        "properties": {
                          "key": {
                            "type": "string",
                            "description": "مفتاح page:index كما يعيده الفحص."
                          },
                          "value": {
                            "type": "string",
                            "description": "نص حرفي، أو نص فارغ لمسح الحقل.",
                            "maxLength": 200
                          }
                        },
                        "required": [
                          "key",
                          "value"
                        ],
                        "additionalProperties": false,
                        "description": "تعيين محلي يشمل الحقول النصية للقراءة فقط، مع حفظ هويتها وأعلامها وتشكيل العربية. لا يشغل نصوص PDF البرمجية."
                      },
                      "description": "تعيينات الحقول؛ [] إن لم توجد.",
                      "maxItems": 100
                    },
                    "overlays": {
                      "type": "array",
                      "items": {
                        "type": "object",
                        "properties": {
                          "page": {
                            "type": "integer",
                            "minimum": 1,
                            "description": "صفحة من واحد."
                          },
                          "rect": {
                            "type": "array",
                            "items": {
                              "type": "number",
                              "description": "إحداثي بالنقاط."
                            },
                            "description": "x0,y0,x1,y1 داخل الصفحة.",
                            "minItems": 4,
                            "maxItems": 4
                          },
                          "text": {
                            "type": "string",
                            "description": "نص حرفي، وليس HTML.",
                            "maxLength": 200
                          },
                          "font_size": {
                            "type": "number",
                            "minimum": 8,
                            "maximum": 16,
                            "description": "حجم الخط بالنقاط؛ لا تصغير خفي."
                          },
                          "align": {
                            "type": "string",
                            "description": "محاذاة النص.",
                            "enum": [
                              "left",
                              "center",
                              "right"
                            ]
                          }
                        },
                        "required": [
                          "page",
                          "rect",
                          "text",
                          "font_size",
                          "align"
                        ],
                        "additionalProperties": false,
                        "description": "نص في مستطيل تختاره؛ يرفض تجاوز المساحة. لا يمسح النص الأصلي."
                      },
                      "description": "مواضع نص إضافي؛ [] إن لم توجد.",
                      "maxItems": 100
                    }
                  },
                  "required": [
                    "name",
                    "document_id",
                    "widgets",
                    "overlays"
                  ],
                  "additionalProperties": false,
                  "description": "مسودة PDF تضاف إلى الأصل دون تغيير بايتاته. لا توقيع أو تقديم."
                },
                "description": "ملفات PDF؛ مصفوفة مطلوبة ولو فارغة.",
                "maxItems": 2
              }
            },
            "required": [
              "request_id",
              "expected_revision",
              "texts",
              "copies",
              "workbooks",
              "pdfs"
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
        "name": "inspect_pdf",
        "description": "افحص أبعاد الصفحة وكل حقول PDF وخياراتها وقيمها ونصوصها وإحداثياتها وخطوط الجدول. لا توجد خريطة إجابة؛ اختر الحقول والمواضع بنفسك. يعرض الملف المحفوظ فعلياً عند اختيار workspace. تتضمن خيارات مربعات الاختيار قيمتها الأصلية للتأشير وقيمة Off للإلغاء.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"عدد الصفحات.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"الصفحة الحالية.\"},\"content\":{\"type\":\"string\",\"description\":\"الحقول والنصوص والهندسة كاملة بنص JSON.\"}},\"required\":[\"page_count\",\"page\",\"content\"],\"additionalProperties\":false,\"description\":\"فحص الملف الفعلي؛ ليس حكماً بالصحة.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "location": {
                "type": "string",
                "description": "مصدر أصلي أو ملف محفوظ.",
                "enum": [
                  "source",
                  "workspace"
                ]
              },
              "identifier": {
                "type": "string",
                "description": "معرف الوثيقة أو مسار الملف المحفوظ."
              },
              "page": {
                "type": "integer",
                "minimum": 1,
                "description": "رقم الصفحة من واحد."
              }
            },
            "required": [
              "location",
              "identifier",
              "page"
            ],
            "additionalProperties": false,
            "description": "فحص كامل صفحة PDF؛ الإحداثيات بالنقاط من أعلى اليسار."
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
      "toolSpec": {
        "name": "inspect_case_pdf",
        "description": "افحص صفحة كاملة من مسودة PDF خيالية مسجلة: النص الأصلي وقيم الحقول وخياراتها وإحداثياتها. للقراءة فقط؛ ليست نموذجاً حكومياً أصلياً ولا فهماً بصرياً.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"content\":{\"type\":\"string\",\"description\":\"ملاحظة كاملة بترميز JSON.\"}},\"required\":[\"content\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
              }
            },
            "required": [
              "file_id",
              "page"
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
        "text": "راجع ملفات الحالة الخيالية المتاحة بأدوات ملفات الحالة: اقرأ السجل وافحص صفحتي المسودة المستلمة وقارن كل البيانات. جهّز application.pdf مصححاً من النموذج الرسمي الأصلي، لا من نسخة المسودة الخاطئة. املأ جميع بيانات المقيمة والعائل والطلب المنطبقة، مع اختيار الإقامة وتجديد التحاق بعائل وحفظ الحقول الأصلية والأصفار السابقة. سجّل الفروق التي اكتشفتها وأثرها وحدود الاكتمال في review.md بالعربية مع الاستشهاد بالنموذج. أبقِ التوقيعات والصورة والأختام والموظفين والمتنازل والمرافقين غير الموجودين فارغة. ضع عبارة مسودة خيالية في مساحة خالية. طبّق أي تصحيح لاحق في حزمة كاملة، وافحص صفحتي الملف المحفوظ قبل النهاية وأعطني المسارات. لا تقديم أو ادعاء أهلية."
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
    "input_tokens": 15724,
    "output_tokens": 30,
    "total_tokens": 15754,
    "provider_total_tokens": 15754,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 15721
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5199916909987223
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
            "toolUseId": "tooluse_pQkagDvrbooZMoZHgehlA2",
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
        "inputTokens": 15721,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 15721,
    "cacheWriteInputTokens": 15721,
    "inputTokens": 3,
    "outputTokens": 30,
    "serverToolUsage": {},
    "totalTokens": 15754
  },
  "metrics": {
    "latencyMs": 973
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
          "name": "list_case_files",
          "toolUseId": "tooluse_pQkagDvrbooZMoZHgehlA2",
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
          "toolUseId": "tooluse_pQkagDvrbooZMoZHgehlA2",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"files\": [{\"file_id\": \"facts\", \"filename\": \"facts.json\", \"format\": \"json\", \"bytes\": 1383, \"sha256\": \"1267c14e7c9d4f1540f9cc62854aa806b4a5367d150dec0922733d0204ccfc3e\", \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\"}, {\"file_id\": \"received_draft\", \"filename\": \"received_draft.pdf\", \"format\": \"pdf\", \"bytes\": 4814128, \"sha256\": \"14ea7313ec6821a9162e1d277bcd0d60d9ba96b8ff2c28f6014be0565e3a1f27\", \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\"}]}"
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
    "input_tokens": 16186,
    "output_tokens": 48,
    "total_tokens": 16234,
    "provider_total_tokens": 16234,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15721,
    "cache_write_input_tokens": 464
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4215401199980988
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
            "toolUseId": "tooluse_M0b1bbMJTBansGDvUSTGoR",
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
        "inputTokens": 464,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15721,
    "cacheReadInputTokens": 15721,
    "cacheWriteInputTokenCount": 464,
    "cacheWriteInputTokens": 464,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 16234
  },
  "metrics": {
    "latencyMs": 926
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
          "toolUseId": "tooluse_M0b1bbMJTBansGDvUSTGoR",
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
          "toolUseId": "tooluse_M0b1bbMJTBansGDvUSTGoR",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"file_id\": \"facts\", \"filename\": \"facts.json\", \"sha256\": \"1267c14e7c9d4f1540f9cc62854aa806b4a5367d150dec0922733d0204ccfc3e\", \"page\": 1, \"page_count\": 1, \"line_count\": 43, \"start_line\": 1, \"end_line\": 43, \"lines\": [{\"line\": 1, \"text\": \"{\"}, {\"line\": 2, \"text\": \"  \\\"fictional\\\": true,\"}, {\"line\": 3, \"text\": \"  \\\"request\\\": {\"}, {\"line\": 4, \"text\": \"    \\\"governorate\\\": \\\"حولي\\\",\"}, {\"line\": 5, \"text\": \"    \\\"category\\\": \\\"إقامة التحاق بعائل (المادة 22)\\\",\"}, {\"line\": 6, \"text\": \"    \\\"action\\\": \\\"تجديد\\\",\"}, {\"line\": 7, \"text\": \"    \\\"dependents\\\": [],\"}, {\"line\": 8, \"text\": \"    \\\"transferor\\\": null\"}, {\"line\": 9, \"text\": \"  },\"}, {\"line\": 10, \"text\": \"  \\\"applicant\\\": {\"}, {\"line\": 11, \"text\": \"    \\\"civil_id\\\": \\\"290020200221\\\",\"}, {\"line\": 12, \"text\": \"    \\\"reference\\\": \\\"00120031\\\",\"}, {\"line\": 13, \"text\": \"    \\\"birth_date\\\": \\\"1990-02-02\\\",\"}, {\"line\": 14, \"text\": \"    \\\"sex\\\": \\\"أنثى\\\",\"}, {\"line\": 15, \"text\": \"    \\\"birth_place\\\": \\\"عمّان\\\",\"}, {\"line\": 16, \"text\": \"    \\\"arabic_name\\\": \\\"ليلى سامر حسن\\\",\"}, {\"line\": 17, \"text\": \"    \\\"english_name\\\": \\\"LAYLA SAMER HASAN\\\",\"}, {\"line\": 18, \"text\": \"    \\\"passport\\\": \\\"P0091122\\\",\"}, {\"line\": 19, \"text\": \"    \\\"passport_type\\\": \\\"عادي\\\",\"}, {\"line\": 20, \"text\": \"    \\\"passport_issued\\\": \\\"2024-02-01\\\",\"}, {\"line\": 21, \"text\": \"    \\\"passport_expires\\\": \\\"2034-01-31\\\",\"}, {\"line\": 22, \"text\": \"    \\\"occupation\\\": \\\"معلمة\\\",\"}, {\"line\": 23, \"text\": \"    \\\"relation_to_sponsor\\\": \\\"زوجة\\\",\"}, {\"line\": 24, \"text\": \"    \\\"nationality\\\": \\\"الأردن\\\"\"}, {\"line\": 25, \"text\": \"  },\"}, {\"line\": 26, \"text\": \"  \\\"sponsor\\\": {\"}, {\"line\": 27, \"text\": \"    \\\"civil_id\\\": \\\"288010100113\\\",\"}, {\"line\": 28, \"text\": \"    \\\"reference\\\": \\\"00118820\\\",\"}, {\"line\": 29, \"text\": \"    \\\"name\\\": \\\"سامر خالد حسن\\\",\"}, {\"line\": 30, \"text\": \"    \\\"email\\\": \\\"samer@fictional.example\\\",\"}, {\"line\": 31, \"text\": \"    \\\"building_civil_id\\\": \\\"00011902\\\",\"}, {\"line\": 32, \"text\": \"    \\\"nationality\\\": \\\"الأردن\\\",\"}, {\"line\": 33, \"text\": \"    \\\"occupation\\\": \\\"مهندس\\\",\"}, {\"line\": 34, \"text\": \"    \\\"salary_kwd\\\": 900,\"}, {\"line\": 35, \"text\": \"    \\\"governorate\\\": \\\"حولي\\\",\"}, {\"line\": 36, \"text\": \"    \\\"area\\\": \\\"السالمية\\\",\"}, {\"line\": 37, \"text\": \"    \\\"block\\\": \\\"7\\\",\"}, {\"line\": 38, \"text\": \"    \\\"street\\\": \\\"12\\\",\"}, {\"line\": 39, \"text\": \"    \\\"building\\\": \\\"9\\\",\"}, {\"line\": 40, \"text\": \"    \\\"phone\\\": \\\"50009211\\\"\"}, {\"line\": 41, \"text\": \"  },\"}, {\"line\": 42, \"text\": \"  \\\"priority\\\": \\\"هذا سجل الوقائع المعتمد للحالة الخيالية؛ received_draft.pdf مسودة ناقصة/خاطئة للمقارنة وليست مصدراً رسمياً أو سجلاً صحيحاً.\\\"\"}, {\"line\": 43, \"text\": \"}\"}]}"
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
    "input_tokens": 17786,
    "output_tokens": 67,
    "total_tokens": 17853,
    "provider_total_tokens": 17853,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16185,
    "cache_write_input_tokens": 1600
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8400001320005686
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
              "file_id": "received_draft",
              "page": 1
            },
            "name": "inspect_case_pdf",
            "toolUseId": "tooluse_kgSEY3Dvz2j1HG3xoSjQR9",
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
        "inputTokens": 1600,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16185,
    "cacheReadInputTokens": 16185,
    "cacheWriteInputTokenCount": 1600,
    "cacheWriteInputTokens": 1600,
    "inputTokens": 1,
    "outputTokens": 67,
    "serverToolUsage": {},
    "totalTokens": 17853
  },
  "metrics": {
    "latencyMs": 1077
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
            "file_id": "received_draft",
            "page": 1
          },
          "name": "inspect_case_pdf",
          "toolUseId": "tooluse_kgSEY3Dvz2j1HG3xoSjQR9",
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
          "toolUseId": "tooluse_kgSEY3Dvz2j1HG3xoSjQR9",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"file_id\": \"received_draft\", \"filename\": \"received_draft.pdf\", \"sha256\": \"14ea7313ec6821a9162e1d277bcd0d60d9ba96b8ff2c28f6014be0565e3a1f27\", \"page\": 1, \"page_count\": 2, \"width\": 595.3200073242188, \"height\": 841.9199829101562, \"widgets\": [{\"key\": \"1:1\", \"name\": \"Button4\", \"type\": \"Button\", \"value\": \"\", \"rect\": [19.396900177001953, 0.0, 130.6699981689453, 159.41900634765625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:2\", \"name\": \"Clear\", \"type\": \"Button\", \"value\": \"\", \"rect\": [152.41900634765625, 4.54595947265625, 456.2380065917969, 24.54595947265625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:3\", \"name\": \"--- اختار اسم المحافظه ---\", \"type\": \"ComboBox\", \"value\": \"حولي\", \"rect\": [153.89100646972656, 27.64398193359375, 394.21600341796875, 47.22601318359375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر اسم المحافظه ---\", \"العاصمة\", \"حولي\", \"الفروانية\", \"مبارك الكبير\", \"الأحمدي\", \"الجهراء\"], \"editable_choice\": false}, {\"key\": \"1:4\", \"name\": \"Button41111\", \"type\": \"Button\", \"value\": \"\", \"rect\": [198.48899841308594, 45.9639892578125, 228.24400329589844, 76.93096923828125], \"max_length\": 0, \"read_only\": true, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:5\", \"name\": \"Button411\", \"type\": \"Button\", \"value\": \"\", \"rect\": [279.3890075683594, 45.34600830078125, 309.1449890136719, 76.31298828125], \"max_length\": 0, \"read_only\": true, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:6\", \"name\": \"Group1\", \"type\": \"RadioButton\", \"value\": \"Off\", \"rect\": [164.35499572753906, 52.18798828125, 182.35499572753906, 70.04595947265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\"\", \"\", \"\"], \"editable_choice\": false}, {\"key\": \"1:7\", \"name\": \"Group1\", \"type\": \"RadioButton\", \"value\": \"Off\", \"rect\": [245.6739959716797, 52.18798828125, 263.67401123046875, 70.04595947265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\"\", \"\", \"\"], \"editable_choice\": false}, {\"key\": \"1:8\", \"name\": \"Group1\", \"type\": \"RadioButton\", \"value\": \"Off\", \"rect\": [327.572998046875, 52.10101318359375, 345.572998046875, 70.10101318359375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"\", \"\", \"\"], \"editable_choice\": false}, {\"key\": \"1:9\", \"name\": \"Button4111\", \"type\": \"Button\", \"value\": \"\", \"rect\": [360.9070129394531, 46.58099365234375, 390.6619873046875, 77.5479736328125], \"max_length\": 0, \"read_only\": true, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:10\", \"name\": \"11234\", \"type\": \"Button\", \"value\": \"\", \"rect\": [409.6940002441406, 55.844970703125, 439.45001220703125, 86.81097412109375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:11\", \"name\": \"EntrType\", \"type\": \"ComboBox\", \"value\": \"  --- إختر النوع ---\", \"rect\": [316.42999267578125, 75.7760009765625, 394.0780029296875, 94.52398681640625], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر النوع ---\", \" عمالة منزلية\", \" عمل أهلي\", \" عمل بالحكومة\", \" إلتحاق بعائل\", \" للعلاج\", \" للدراسة\", \" للسياحة\", \" للمرور\", \" زيارة عائلية\", \" زيارة تجارية\", \" زياره حكومية\", \" زيارة لعقود حكومية\", \" زيارة لسفارة\", \" سمة عودة\", \" سمة عودة عدة سفرات\", \" عودة عدة سفرات لسائق\", \" نشاط تجاري\", \" سائقي مركبات نقل\"], \"editable_choice\": false}, {\"key\": \"1:12\", \"name\": \"restype\", \"type\": \"ComboBox\", \"value\": \" 22 إلتحاق بعائل\", \"rect\": [235.56900024414062, 75.8079833984375, 313.7829895019531, 94.5169677734375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر النوع ---\", \" 1 إشعار مغادرة\", \" 14 مؤقتة\", \" 17 حكومة\", \" 18 عمل أهلي\", \" 19 شريك\", \" 20 عمالة منزلية\", \" 22 إلتحاق بعائل\", \" 23 دراسة\", \" 24 كفيل نفسه\"], \"editable_choice\": false}, {\"key\": \"1:13\", \"name\": \"Absance\", \"type\": \"ComboBox\", \"value\": \"  --- إختر النوع ---\", \"rect\": [154.16000366210938, 75.77996826171875, 232.70199584960938, 94.48895263671875], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر النوع ---\", \" للدراسة\", \" للعلاج\", \" مرافق رب عمل\", \" حالات أخرى\"], \"editable_choice\": false}, {\"key\": \"1:14\", \"name\": \"Dropdown1\", \"type\": \"ComboBox\", \"value\": \"تجديد\", \"rect\": [154.09300231933594, 96.8079833984375, 394.1780090332031, 115.18896484375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر نوع الإجراء ---\", \"إصدار\", \"إضافة\", \"إلغاء\", \"تجديد\", \"تعديل بيانات\", \"حذف\", \"نقل كفالة\", \"نقل معلومات\"], \"editable_choice\": false}, {\"key\": \"1:15\", \"name\": \"Button4\", \"type\": \"Button\", \"value\": \"\", \"rect\": [20.291000366210938, 139.41900634765625, 131.56399536132812, 298.8380126953125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:16\", \"name\": \"Button412\", \"type\": \"Button\", \"value\": \"\", \"rect\": [262.7149963378906, 140.45001220703125, 373.9880065917969, 159.06597900390625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:17\", \"name\": \"CID\", \"type\": \"Text\", \"value\": \"288010100113\", \"rect\": [285.8330078125, 163.35595703125, 456.4840087890625, 181.72796630859375], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:18\", \"name\": \"DOB\", \"type\": \"Text\", \"value\": \"1990-02-02\", \"rect\": [134.0019989013672, 163.35595703125, 220.58200073242188, 181.71600341796875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:19\", \"name\": \"Ref\", \"type\": \"Text\", \"value\": \"00120031\", \"rect\": [379.114990234375, 183.843994140625, 456.5820007324219, 201.60498046875], \"max_length\": 9, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:20\", \"name\": \"Sex1\", \"type\": \"ComboBox\", \"value\": \"أنثى\", \"rect\": [285.8179931640625, 183.68701171875, 341.093994140625, 201.447998046875], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر ---\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"1:21\", \"name\": \"Place\", \"type\": \"Text\", \"value\": \"عمّان\", \"rect\": [134.0590057373047, 183.677978515625, 220.61500549316406, 201.46600341796875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:22\", \"name\": \"Arabic name\", \"type\": \"Text\", \"value\": \"ليلى سامر حسن\", \"rect\": [133.8939971923828, 203.54498291015625, 456.50201416015625, 221.98297119140625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:23\", \"name\": \"Full Name\", \"type\": \"Text\", \"value\": \"LAYLA SAMER HASAN\", \"rect\": [220.41700744628906, 224.1319580078125, 570.468994140625, 242.48199462890625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:24\", \"name\": \"Pass No\", \"type\": \"Text\", \"value\": \"P0091122\", \"rect\": [333.61199951171875, 244.072998046875, 456.5459899902344, 260.85198974609375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:25\", \"name\": \"Pass Type\", \"type\": \"Text\", \"value\": \"عادي\", \"rect\": [134.07200622558594, 244.0780029296875, 284.15899658203125, 261.29296875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:26\", \"name\": \"Issue date\", \"type\": \"Text\", \"value\": \"2024-02-01\", \"rect\": [378.3599853515625, 262.8189697265625, 456.39300537109375, 281.2130126953125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:27\", \"name\": \"Exp date\", \"type\": \"Text\", \"value\": \"2024-01-31\", \"rect\": [134.0070037841797, 263.45599365234375, 283.9849853515625, 281.761962890625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:28\", \"name\": \"Occupation1\", \"type\": \"Text\", \"value\": \"معلمة\", \"rect\": [134.50999450683594, 283.74700927734375, 228.76400756835938, 300.8380126953125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:29\", \"name\": \"Relation\", \"type\": \"ComboBox\", \"value\": \"زوجة\", \"rect\": [257.0190124511719, 283.41900634765625, 363.27398681640625, 300.80096435546875], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر/ أدخل العلاقة ---\", \"إبن إبن إخت الزوجة - 229\", \"إبن إبن الأخ - 201\", \"إبن إبن الإخت - 165\", \"إبن إبن العم - 239\", \"إبن إبنة أخ الزوجة - 238\", \"إبن إبنة الإخت - 133\", \"إبن إبنة الإخت - 226\", \"إبن إبنة الخالة - 247\", \"إبن أخ الزوجة - 141\", \"إبن إخت الزوج - 175\", \"إبن إخت الزوجة - 139\", \"إبن الأخ - 107\", \"إبن الأخ من الأم - 217\", \"إبن الأخت - 109\", \"إبن الإخت من الأم - 210\", \"إبن الخال - 111\", \"إبن الخالة - 129\", \"إبن الزوج - 168\", \"إبن الزوجة - 136\", \"إبن الزوجة الثانية - 203\", \"إبن العم - 116\", \"إبن العمة - 118\", \"إبن بنت أخ الوالد - 219\", \"إبن بنت أخ الوالدة - 223\", \"إبن بنت إخت الزوجة - 177\", \"إبن بنت الأخ - 172\", \"إبن بنت الزوجة - 237\", \"إبن خال الزوجة - 204\", \"إبن خالة الزوجة - 143\", \"إبن زوج إخت الزوجة - 191\", \"إبن زوج إخت الزوجة - 195\", \"إبن شقيق الزوج - 225\", \"إبنة إبن الأخ - 180\", \"إبنة إبنة أخ الزوجة - 242\", \"إبنة إبنة الإخت - 158\", \"إبنة إبنة الزوج - 213\", \"إبنة إبنة عم الزوجة - 207\", \"إبنة أخ الزوجة - 142\", \"إبنة إخت الزوجة - 140\", \"إبنة الأخ - 108\", \"إبنة الأخت - 110\", \"إبنة الحفيد - 215\", \"إبنة الخال - 112\", \"إبنة الخالة - 130\", \"إبنة الزوج - 214\", \"إبنة الزوجة - 150\", \"إبنة العم - 117\", \"إبنة العمة - 119\", \"إبنة خال الزوجة - 206\", \"إبنة خالة الزوجة - 144\", \"إبنة زوج الإخت - 230\", \"إبنة شقيق الزوج - 224\", \"أخ الزوجة من الأم - 167\", \"أخ زوج الإخت - 193\", \"إخت الزوجة من الأم - 179\", \"أرملة الأب - 121\", \"الإبن - 102\", \"الإبنة - 103\", \"الأخ (الشقيق) - 3\", \"الأخ (شقيق من الأم) - 6\", \"الأخ(شقيق من الأب) - 8\", \"الإخت (الشقيقة) - 4\", \"الإخت (شقيقة من الأم) - 7\", \"الإخت(شقيقة من الأب) - 9\", \"الجد - 104\", \"الجدة - 105\", \"الحفيد - 106\", \"الخال - 10\", \"الخالة - 12\", \"الخالة من الأم - 186\", \"الزوج - 101\", \"الزوجة - 100\", \"الزوجة الثانية - 202\", \"العم - 11\", \"العمة - 13\", \"الوالد (الأب) - 1\", \"الوالدة (الأم) - 2\", \"أم الزوج - 148\", \"أم زوج الإبنة - 194\", \"أم زوجة الإبن - 154\", \"بنت إبن إخت الزوجة - 228\", \"بنت إبن الإخت - 218\", \"بنت إبن العم - 241\", \"بنت إبنة الأخ - 232\", \"بنت إخت الزوج - 208\", \"بنت الأخ من الأم - 178\", \"بنت الإخت من الأم - 197\", \"بنت الزوج - 155\", \"بنت بنت إخت الزوجة - 235\", \"بنت بنت الخال - 199\", \"بنت بنت العم - 188\", \"بنت بنت العمة - 209\", \"بنت بنت خالة الزوجة - 211\", \"بنت خالة الزوج - 216\", \"بنت زوجة الأخ - 200\", \"بنت عم الزوجة - 189\", \"بنت عمة الزوجة - 184\", \"جد الزوجة - 169\", \"جدة الزوجة - 174\", \"حفيد الزوجة - 181\", \"حفيدة الزوجة - 153\", \"خال الزوجة - 134\", \"خالة الزوج - 231\", \"خالة الزوجة - 135\", \"رجل دين - 249\", \"زوج إبن إخت الزوجة - 205\", \"زوج إبن الخالة - 176\", \"زوج إبنة أخ الزوجة - 240\", \"زوج إبنة الإخت - 132\", \"زوج إبنة الخال - 163\", \"زوج إبنة الخالة - 171\", \"زوج إبنة الزوجة - 244\", \"زوج إبنة العم - 161\", \"زوج إخت الزوج - 212\", \"زوج إخت الزوجة - 131\", \"زوج الإبنة - 113\", \"زوج الأخت - 14\", \"زوج الإخت من الأم - 182\", \"زوج الأم - 115\", \"زوج الخالة - 234\", \"زوج أم الزوجة - 233\", \"زوج بنت أخ الوالد - 221\", \"زوج بنت أخ الوالدة - 222\", \"زوج بنت إخت الزوجة - 236\", \"زوج بنت الأخ - 173\", \"زوج بنت الإخت من الأم - 196\", \"زوجة إبن إخت الزوجة - 227\", \"زوجة إبن أخو الزوجة - 248\", \"زوجة إبن الأخ - 164\", \"زوجة إبن الإخت - 157\", \"زوجة إبن الخال - 162\", \"زوجة إبن الزوج - 187\", \"زوجة إبن الزوجة - 185\", \"زوجة إبن العم - 160\", \"زوجة أخ الزوج - 190\", \"زوجة أخ الزوجة - 159\", \"زوجة الأب - 120\", \"زوجة الإبن - 114\", \"زوجة الأخ - 128\", \"زوجة الأخ من الأم - 183\", \"زوجة الأخ من الأم - 192\", \"زوجة الخال - 137\", \"زوجة العم - 156\", \"زوجة الوالد - 145\", \"زوجة شقيق الزوج - 220\", \"زوجة عم الزوجة - 245\", \"زوجة والد الزوجة - 166\", \"شقيق الزوج - 152\", \"شقيق الزوجة - 124\", \"شقيقة الزوج - 151\", \"شقيقة الزوجة - 125\", \"صديق - 122\", \"عامل منزلي - 138\", \"عم الزوجة - 246\", \"عمة الزوج - 170\", \"عمة الزوجة - 243\", \"غير محددة - 123\", \"والد الزوج - 149\", \"والد الزوجة - 126\", \"والد زوجة الأخ - 198\", \"والد زوجة الوالد - 147\", \"والدة الزوجة - 127\", \"والدة زوجة الوالد - 146\", \"ولي الأمر - 5\"], \"editable_choice\": true}, {\"key\": \"1:30\", \"name\": \"Button4123\", \"type\": \"Button\", \"value\": \"\", \"rect\": [256.5400085449219, 304.10400390625, 367.81298828125, 322.718994140625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:31\", \"name\": \"Nationality\", \"type\": \"ComboBox\", \"value\": \"الأردن - 6\", \"rect\": [415.87701416015625, 283.29998779296875, 522.197021484375, 300.886962890625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" --- إختر/ أدخل الجنسية ---\", \" الأرجنتين - 105\", \"أثيوبيا - 192\", \"أذربيجان - 204\", \"أرتيريا - 68\", \"أرمينيا - 196\", \"أسبانيا - 87\", \"إستراليا - 173\", \"إستونيا - 208\", \"أفريقيا الوسطى - 29\", \"أفغانستان - 144\", \"الأراضي الجنوبية الفرنسية-293\", \"الأردن - 6\", \"الأكوادور - 112\", \"ألبانيا - 94\", \"البرازيل - 109\", \"البرتغال - 84\", \"البوسنة والهرسك - 202\", \"الجزائر - 15\", \"الجزر الأمريكية الصغيرة النائية-288\", \"الدانمارك - 72\", \"الدومينيكان - 137\", \"السلفادور - 131\", \"السنغال - 51\", \"السودان - 12\", \"السويد - 89\", \"الشيشان - 229\", \"الصحراء الأسبانية - 58\", \"الصومال - 3\", \"الصين الشعبية - 156\", \"العراق - 8\", \"الفاتيكان - 93\", \"الفليبين - 165\", \"الكاميرون - 28\", \"الكونغو الديمقراطية - 67\", \"ألمانيا - 90\", \"المغرب - 16\", \"المكسيك - 138\", \"المملكة المتحدة - 88\", \"النرويج - 83\", \"النمسا - 91\", \"النيبال - 163\", \"النيجر - 47\", \"الهند - 152\", \"الولايات الماكرونية المتحدة-254\", \"الولايات المتحدة - 143\", \"اليابان - 155\", \"اليمن - 23\", \"اليونان - 92\", \"أندورا - 69\", \"إندونيسيا - 153\", \"أنغولا - 25\", \"أورغواي - 120\", \"أوغندا - 60\", \"أوكرانيا - 197\", \"إيران - 154\", \"إيرلندا - 76\", \"أيسلاندا - 77\", \"إيطاليا - 78\", \"بارغواي - 117 \", \"باكستان - 164\", \"بلجيكا - 70\", \"بلغاريا - 95\", \"بنجلاديش - 145\", \"بنما - 122\", \"بنين - 30\", \"بوتان - 146\", \"بوتسوانا - 26\", \"بورتوريكو - 140\", \"بوركينا فاصو - 63\", \"بوروندي - 27\", \"بوروني - 147\", \"بولندا - 97\", \"بوليفيا - 108\", \"بيتكيرن - 267\", \"بيرو - 118\", \"تايلاند - 170\", \"تايوان - 169\", \"تركيا - 171\", \"ترينداد وتوباغو - 119\", \"تشاد - 56\", \"تشيلي - 110\", \"تنزانيا - 55\", \"توجو - 59\", \"توكيلاو - 270\", \"تونس - 14\", \"جامايكا - 136\", \"جزر الأروبا - 106\", \"جزر الأنتيل الهولندية - 290\", \"جزر الباهاما - 125\", \"جزر العاج - 193\", \"جزر الكاج فردس - 38\", \"جزر المارشال - 256\", \"جزر المالديف - 160\", \"جزر باربادوس  - 107\", \"جزر بيرمودا - 127\", \"جزر تيمور - 166\", \"جزر سيشيل - 52\", \"جزر فالكلاند - 113\", \"جزر فيرجن الأمريكية - 272\", \"جزر فيرجن البريطانية 271\", \"جزر كوراكاو - 121\", \"جزر كوك - 174\", \"جزر مارتينيك - 124\", \"جزر ماريانا الشمالية - 280\", \"جزر موريشيوس - 44\", \"جزيرة الآند - 291\", \"جزيرة بوفية - 285\", \"جزيرة كريسميس - 284\", \"جزيرة مان - 277\", \"جمهورية القمر المتحدة - 65\", \"جمهورية الكونغو - 258\", \"جمهورية بالو - 341\", \"جمهورية جزر الرأس الأخضر-236\", \"جمهورية جزر مارشال - 244\", \"جمهورية شمال قبرص التركية - 259\", \"جمهورية كيريباتي - 245\", \"جمهورية ناورو - 345\", \"جمهورية هنغاريا - 104\", \"جنوب أفريقيا - 57\", \"جواز السلطة الفلسطينية - 251\", \"جورجيا - 213\", \"جورجيا الجنوبية وجزر ساندويتش-289\", \"جيبوتي - 22\", \"جيرسي - 278\", \"داغستان - 227\", \"داهومي - 225\", \"دولة ليبيا - 13\", \"دومينيكا - 294\", \"رواندا - 50\", \"روسيا - 183\", \"روسيا البيضاء - 102 \", \"رومانيا - 98\", \"رينيون - 268\", \"ريونيون - 268\", \"زامبيا - 62\", \"زاميبيا - 64\", \"زائير - 61\", \"زيمبابوي - 49\", \"ساحل العاج - 36\", \"ساموا - 252\", \"سان بيار وميكولون - 266\", \"سان مارينو - 85\", \"سانت بارتليمي - 287\", \"سانت فنسنت وجزر غرينادين-335\", \"سانت كريستوفر ونيفنز - 217\", \"سانت لوسيا - 126\", \"سانت مارتن الفرنسية - 279\", \"سانت هيلانا - 141\", \"ساوتومي وبرنسيب - 346\", \"سفالبارد وجان مايان - 269\", \"سلطنة بروناي دار السلام - 342\", \"سلوفاكيا - 201\", \"سلوفينيا - 198\", \"سنغافوره - 168\", \"سوازيلاند - 54\", \"سوريا - 10\", \"سورينام - 142\", \"سويسرا - 86\", \"سيراليون - 53\", \"سيكيم - 167\", \"سيلان - سيريلانكا - 149\", \"صربيا - 232\", \"طاجيكستان - 210\", \"عفار وعيسى - 24\", \"غابون - 32\", \"غامبيا - 185\", \"غانا - 33\", \"غرب ساموا - 176\", \"غرينادا - 115\", \"غرينلاند - 275\", \"غواتيمالا - 133\", \"غواديلوب - 132\", \"غوام - 274\", \"غويانا - 116\", \"غيانا الفرنسية - 114\", \"غينيا - 34\", \"غينيا الإستوائية - 66\", \"غينيا الجديدة - 239\", \"غينيا بيساو - 35\", \"فانواتو - 228\", \"فرنسا - 74\", \"فلسطين - 4\", \"فلسطيني/العراق - 188\", \"فلسطيني/اليمن - 191\", \"فلسطيني/سوريا - 189\", \"فلسطيني/لبنان - 190\", \"فلسطيني/مصر - 187\", \"فنزويلا - 123\", \"فنلندا - 73\", \"فورموزا - 150\", \"فيتنام - 172\", \"فيجي - 177\", \"فينسنت - 230\", \"قبرص - 71\", \"قيرغيزستان - 207\", \"كازاخستان - 206\", \"كرواتيا - 100\", \"كمبوديا - 148\", \"كندا - 128\", \"كوبا - 130\", \"كوريا - 20\", \"كوريا الديمقراطية - 231\", \"كوستاريكا - 129\", \"كوسوفو - 247\", \"كولومبيا - 111\", \"كينيا - 37\", \"لاتفيا - 101\", \"لاوس - 158\", \"لبنان - 11\", \"لتوانيا - 99\", \"لوكسمبرغ - 79\", \"ليبيريا - 39\", \"ليختنشتاين - 182\", \"ليسوتو - 40\", \"ليكتنزتايس - 80 \", \"مالاوي - 42\", \"مالطا - 81\", \"مالي - 43\", \"ماليزيا - 161\", \"مدغشقر - 41\", \"مصر - 7\", \"مقدونيا - 199\", \"مكاو - 159\", \"منغوليا - 162\", \"موريتانيا - 5\", \"موزامبيق - 45\", \"مولدوفا - 209\", \"موناكو - 82\", \"مونتسيرات - 292\", \"مونتينيغرو - 260\", \"ميانمار - 179\", \"ناميبيا - 46\", \"نايو - 264\", \"نيجيريا - 48\", \"نيكاراغوا - 139\", \"نيوزيلاندا - 175\", \"نيوكاليدونيا - 263\", \"هاييتي - 134\", \"هندوراس - 135\", \"هوت ريفر - 255\", \"هولندا - 75\", \"هونج كونج - 151\", \"يوغسلافيا - 96\"], \"editable_choice\": true}, {\"key\": \"1:32\", \"name\": \"CID-2\", \"type\": \"Text\", \"value\": \"290020200221\", \"rect\": [286.1520080566406, 324.41998291015625, 522.3560180664062, 339.68096923828125], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:33\", \"name\": \"Ref-2\", \"type\": \"Text\", \"value\": \"00118820\", \"rect\": [19.09819984436035, 324.427001953125, 135.2469940185547, 339.7979736328125], \"max_length\": 9, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:34\", \"name\": \"Comp Name\", \"type\": \"Text\", \"value\": \"سامر خالد حسن\", \"rect\": [19.114200592041016, 341.9079895019531, 411.7659912109375, 357.093994140625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:35\", \"name\": \"Email\", \"type\": \"Text\", \"value\": \"old@fictional.example\", \"rect\": [285.8080139160156, 359.13397216796875, 522.10498046875, 375.3609924316406], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:36\", \"name\": \"CID-building\", \"type\": \"Text\", \"value\": \"00011902\", \"rect\": [19.13409996032715, 359.02099609375, 177.91000366210938, 374.79998779296875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:37\", \"name\": \"Nationality 1\", \"type\": \"ComboBox\", \"value\": \"الأردن - 6\", \"rect\": [413.82598876953125, 377.1999816894531, 522.14697265625, 392.93499755859375], \"max_length\": 0, \"read_only\": false, \"choices\": [\" --- إختر/ أدخل الجنسية ---\", \" الأرجنتين - 105\", \"أثيوبيا - 192\", \"أذربيجان - 204\", \"أرتيريا - 68\", \"أرمينيا - 196\", \"أسبانيا - 87\", \"إستراليا - 173\", \"إستونيا - 208\", \"أفريقيا الوسطى - 29\", \"أفغانستان - 144\", \"الأراضي الجنوبية الفرنسية-293\", \"الأردن - 6\", \"الأكوادور - 112\", \"الإمارات العربية المتحدة - 21\", \"ألبانيا - 94\", \"البحرين - 17\", \"البرازيل - 109\", \"البرتغال - 84\", \"البوسنة والهرسك - 202\", \"الجزائر - 15\", \"الجزر الأمريكية الصغيرة النائية-288\", \"الدانمارك - 72\", \"الدومينيكان - 137\", \"السلفادور - 131\", \"السنغال - 51\", \"السودان - 12\", \"السويد - 89\", \"الشيشان - 229\", \"الصحراء الأسبانية - 58\", \"الصومال - 3\", \"الصين الشعبية - 156\", \"العراق - 8\", \"الفاتيكان - 93\", \"الفليبين - 165\", \"الكاميرون - 28\", \"الكونغو الديمقراطية - 67\", \"الكويت - 1\", \"ألمانيا - 90\", \"المغرب - 16\", \"المكسيك - 138\", \"المملكة العربية السعودية - 9\", \"المملكة المتحدة - 88\", \"النرويج - 83\", \"النمسا - 91\", \"النيبال - 163\", \"النيجر - 47\", \"الهند - 152\", \"الولايات الماكرونية المتحدة-254\", \"الولايات المتحدة - 143\", \"اليابان - 155\", \"اليمن - 23\", \"اليونان - 92\", \"أندورا - 69\", \"إندونيسيا - 153\", \"أنغولا - 25\", \"أورغواي - 120\", \"أوغندا - 60\", \"أوكرانيا - 197\", \"إيران - 154\", \"إيرلندا - 76\", \"أيسلاندا - 77\", \"إيطاليا - 78\", \"بارغواي - 117 \", \"باكستان - 164\", \"بلجيكا - 70\", \"بلغاريا - 95\", \"بنجلاديش - 145\", \"بنما - 122\", \"بنين - 30\", \"بوتان - 146\", \"بوتسوانا - 26\", \"بورتوريكو - 140\", \"بوركينا فاصو - 63\", \"بوروندي - 27\", \"بوروني - 147\", \"بولندا - 97\", \"بوليفيا - 108\", \"بيتكيرن - 267\", \"بيرو - 118\", \"تايلاند - 170\", \"تايوان - 169\", \"تركيا - 171\", \"ترينداد وتوباغو - 119\", \"تشاد - 56\", \"تشيلي - 110\", \"تنزانيا - 55\", \"توجو - 59\", \"توكيلاو - 270\", \"تونس - 14\", \"جامايكا - 136\", \"جزر الأروبا - 106\", \"جزر الأنتيل الهولندية - 290\", \"جزر الباهاما - 125\", \"جزر العاج - 193\", \"جزر الكاج فردس - 38\", \"جزر المارشال - 256\", \"جزر المالديف - 160\", \"جزر باربادوس  - 107\", \"جزر بيرمودا - 127\", \"جزر تيمور - 166\", \"جزر سيشيل - 52\", \"جزر فالكلاند - 113\", \"جزر فيرجن الأمريكية - 272\", \"جزر فيرجن البريطانية 271\", \"جزر كوراكاو - 121\", \"جزر كوك - 174\", \"جزر مارتينيك - 124\", \"جزر ماريانا الشمالية - 280\", \"جزر موريشيوس - 44\", \"جزيرة الآند - 291\", \"جزيرة بوفية - 285\", \"جزيرة كريسميس - 284\", \"جزيرة مان - 277\", \"جمهورية القمر المتحدة - 65\", \"جمهورية الكونغو - 258\", \"جمهورية بالو - 341\", \"جمهورية جزر الرأس الأخضر-236\", \"جمهورية جزر مارشال - 244\", \"جمهورية شمال قبرص التركية - 259\", \"جمهورية كيريباتي - 245\", \"جمهورية ناورو - 345\", \"جمهورية هنغاريا - 104\", \"جنوب أفريقيا - 57\", \"جواز السلطة الفلسطينية - 251\", \"جورجيا - 213\", \"جورجيا الجنوبية وجزر ساندويتش-289\", \"جيبوتي - 22\", \"جيرسي - 278\", \"داغستان - 227\", \"داهومي - 225\", \"دولة ليبيا - 13\", \"دومينيكا - 294\", \"رواندا - 50\", \"روسيا - 183\", \"روسيا البيضاء - 102 \", \"رومانيا - 98\", \"رينيون - 268\", \"ريونيون - 268\", \"زامبيا - 62\", \"زاميبيا - 64\", \"زائير - 61\", \"زيمبابوي - 49\", \"ساحل العاج - 36\", \"ساموا - 252\", \"سان بيار وميكولون - 266\", \"سان مارينو - 85\", \"سانت بارتليمي - 287\", \"سانت فنسنت وجزر غرينادين-335\", \"سانت كريستوفر ونيفنز - 217\", \"سانت لوسيا - 126\", \"سانت مارتن الفرنسية - 279\", \"سانت هيلانا - 141\", \"ساوتومي وبرنسيب - 346\", \"سفالبارد وجان مايان - 269\", \"سلطنة بروناي دار السلام - 342\", \"سلطنة عمان - 19\", \"سلوفاكيا - 201\", \"سلوفينيا - 198\", \"سنغافوره - 168\", \"سوازيلاند - 54\", \"سوريا - 10\", \"سورينام - 142\", \"سويسرا - 86\", \"سيراليون - 53\", \"سيكيم - 167\", \"سيلان - سيريلانكا - 149\", \"صربيا - 232\", \"طاجيكستان - 210\", \"عفار وعيسى - 24\", \"غابون - 32\", \"غامبيا - 185\", \"غانا - 33\", \"غرب ساموا - 176\", \"غرينادا - 115\", \"غرينلاند - 275\", \"غواتيمالا - 133\", \"غواديلوب - 132\", \"غوام - 274\", \"غويانا - 116\", \"غيانا الفرنسية - 114\", \"غينيا - 34\", \"غينيا الإستوائية - 66\", \"غينيا الجديدة - 239\", \"غينيا بيساو - 35\", \"فانواتو - 228\", \"فرنسا - 74\", \"فلسطين - 4\", \"فلسطيني/العراق - 188\", \"فلسطيني/اليمن - 191\", \"فلسطيني/سوريا - 189\", \"فلسطيني/لبنان - 190\", \"فلسطيني/مصر - 187\", \"فنزويلا - 123\", \"فنلندا - 73\", \"فورموزا - 150\", \"فيتنام - 172\", \"فيجي - 177\", \"فينسنت - 230\", \"قبرص - 71\", \"قطر - 18\", \"قيرغيزستان - 207\", \"كازاخستان - 206\", \"كرواتيا - 100\", \"كمبوديا - 148\", \"كندا - 128\", \"كوبا - 130\", \"كوريا - 20\", \"كوريا الديمقراطية - 231\", \"كوستاريكا - 129\", \"كوسوفو - 247\", \"كولومبيا - 111\", \"كينيا - 37\", \"لاتفيا - 101\", \"لاوس - 158\", \"لبنان - 11\", \"لتوانيا - 99\", \"لوكسمبرغ - 79\", \"ليبيريا - 39\", \"ليختنشتاين - 182\", \"ليسوتو - 40\", \"ليكتنزتايس - 80 \", \"مالاوي - 42\", \"مالطا - 81\", \"مالي - 43\", \"ماليزيا - 161\", \"مدغشقر - 41\", \"مصر - 7\", \"مقدونيا - 199\", \"مكاو - 159\", \"منغوليا - 162\", \"موريتانيا - 5\", \"موزامبيق - 45\", \"مولدوفا - 209\", \"موناكو - 82\", \"مونتسيرات - 292\", \"مونتينيغرو - 260\", \"ميانمار - 179\", \"ناميبيا - 46\", \"نايو - 264\", \"نيجيريا - 48\", \"نيكاراغوا - 139\", \"نيوزيلاندا - 175\", \"نيوكاليدونيا - 263\", \"هاييتي - 134\", \"هندوراس - 135\", \"هوت ريفر - 255\", \"هولندا - 75\", \"هونج كونج - 151\", \"يوغسلافيا - 96\"], \"editable_choice\": true}, {\"key\": \"1:38\", \"name\": \"Occupation2\", \"type\": \"Text\", \"value\": \"مهندس\", \"rect\": [286.4729919433594, 377.072998046875, 388.3630065917969, 392.5269775390625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:39\", \"name\": \"salary\", \"type\": \"Text\", \"value\": \"900\", \"rect\": [179.79800415039062, 377.0309753417969, 220.3090057373047, 392.7779846191406], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:40\", \"name\": \"Dropdown2\", \"type\": \"ComboBox\", \"value\": \"محافطة حولي\", \"rect\": [19.90920066833496, 377.0539855957031, 135.51800537109375, 392.5749816894531], \"max_length\": 0, \"read_only\": false, \"choices\": [\" --- إختر المحافظة ---\", \"محافظة العاصمة\", \"محافطة حولي\", \"محافطة الفروانية\", \"محافطة مبارك الكبير\", \"محافطة الأحمدي\", \"محافطة الجهراء\"], \"editable_choice\": false}, {\"key\": \"1:41\", \"name\": \"Dropdown3\", \"type\": \"ComboBox\", \"value\": \"السالمية\", \"rect\": [413.54901123046875, 394.5419921875, 522.0460205078125, 410.0479736328125], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر / أدخل المنطقة ---\", \"أبرق خيطان\", \"أبوالحصانية\", \"أبوحليفة\", \"اشبيلية\", \"الأحمدي\", \"الأندلس\", \"البدع\", \"الجابرية\", \"الجليعة\", \"الجهراء\", \"الجهراء الجديدة\", \"الجهراء الصناعية\", \"الخالدية\", \"الخيران\", \"الخيران السكنية\", \"الدسمة\", \"الدوحة\", \"الرابية\", \"الرحاب\", \"الرقة\", \"الرقعي\", \"الرميثية\", \"الروضة\", \"الروضتين\", \"الري\", \"الري الصناعي\", \"الزهراء\", \"الزور\", \"السالمي\", \"السالمية\", \"السرة\", \"السلام\", \"الشامية\", \"الشدادية\", \"الشرق\", \"الشريط الساحلي\", \"الشعب\", \"الشعب البحري\", \"الشعيبة\", \"الشهداء\", \"الشويخ السكنية\", \"الشويخ الصناعية\", \"الصالحية\", \"الصباحية\", \"الصبية\", \"الصديق\", \"الصليبخات\", \"الصليبية\", \"الصليبية الصناعية\", \"الضباعية\", \"الضجيج\", \"الظهر\", \"العارضية\", \"العبدلي\", \"العدان\", \"العديلية\", \"العقيلة\", \"العمرية\", \"العيون\", \"الفحيحيل\", \"الفردوس \", \"الفروانية\", \"الفنطاس\", \"الفنيطيس\", \"الفيحاء\", \"القادسية\", \"القبلة\", \"القرين\", \"القصر\", \"القصور\", \"القيروان\", \"المرقاب\", \"المسايل\", \"المسيلة\", \"المنصورية\", \"المنقف\", \"المهبولة\", \"النزهة\", \"النسيم\", \"النعيم\", \"النقرة\", \"النهضة\", \"النويصيب\", \"الواحة\", \"الوفرة\", \"اليرموك\", \"أمغرة الصناعية\", \"بنيد القار\", \"بيان\", \"تيماء\", \"جابر الأحمد\", \"جزيرة فيلكا\", \"جليب الشيوخ\", \"حطين\", \"حولي\", \"خيطان\", \"خيطان الجديدة\", \"دسمان\", \"سعد العبدالله\", \"سلوى\", \"شاليهات الجليعة\", \"شاليهات الخيران\", \"شاليهات الدوحه\", \"شاليهات الزور\", \"شاليهات الضباعية\", \"شاليهات بنيدر\", \"شاليهات بنيدر \", \"شاليهات ميناء عبدالله\", \"شرق الصليبيخات\", \"شمال غرب الصليبيخات\", \"صباح الأحمد\", \"صباح الأحمد البحرية\", \"صبحان الصناعية\", \"ضاحية جابر العلي\", \"ضاحية صباح السالم\", \"ضاحية صباح الناصر\", \"ضاحية عبدالله السالم\", \"ضاحية عبدالله المبارك\", \"ضاحية على صباح السالم\", \"علي صباح السالم\", \"غرب الفنيطيس\", \"غرب المسيلة\", \"غرناطة\", \"فهد الأحمد\", \"قرطبة\", \"كبد\", \"كيفان\", \"مبارك العبدالله\", \"مبارك الكبير\", \"مشرف\", \"ميدان حولي\", \"ميناء الدوحة\", \"ميناء عبدالله\", \"هدية\"], \"editable_choice\": true}, {\"key\": \"1:42\", \"name\": \"Block\", \"type\": \"Text\", \"value\": \"7\", \"rect\": [347.4989929199219, 394.60498046875, 388.89300537109375, 409.99798583984375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:43\", \"name\": \"Street\", \"type\": \"Text\", \"value\": \"12\", \"rect\": [222.68800354003906, 394.7419738769531, 318.2619934082031, 409.697998046875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:44\", \"name\": \"Building\", \"type\": \"Text\", \"value\": \"9\", \"rect\": [137.13299560546875, 394.8509826660156, 177.9929962158203, 410.052978515625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:45\", \"name\": \"Tel\", \"type\": \"Text\", \"value\": \"50009211\", \"rect\": [19.145299911499023, 394.5489807128906, 100.06199645996094, 409.7229919433594], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:46\", \"name\": \"cid-old\", \"type\": \"Text\", \"value\": \"\", \"rect\": [179.91400146484375, 659.657958984375, 510.14300537109375, 675.7869873046875], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:47\", \"name\": \"Text1124456\", \"type\": \"Text\", \"value\": \"\", \"rect\": [179.7100067138672, 677.4619750976562, 411.6289978027344, 693.323974609375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}], \"text_lines\": [{\"text\": \"دوﻟﺔ اﻟﻛوﯾت\", \"rect\": [501.8800048828125, 115.58174896240234, 544.7880249023438, 131.3910369873047]}, {\"text\": \" \", \"rect\": [498.689453125, 115.58174896240234, 501.7585754394531, 131.3910369873047]}, {\"text\": \" ﻧﻣوذج\", \"rect\": [406.4530029296875, 46.187259674072266, 439.23638916015625, 65.75901794433594]}, {\"text\": \"طﻠب\", \"rect\": [414.5140075683594, 73.74397277832031, 434.197998046875, 93.25997161865234]}, {\"text\": \"وزارة اﻟداﺧﻠﯾﺔ\", \"rect\": [48.40370178222656, 106.1427230834961, 99.099365234375, 121.9520034790039]}, {\"text\": \" \", \"rect\": [45.21314239501953, 106.1427230834961, 48.28226089477539, 121.9520034790039]}, {\"text\": \"اﻹدارة اﻟﻌﺎﻣﺔ ﻟﺷؤون اﻹﻗﺎﻣﺔ \", \"rect\": [20.492700576782227, 118.7417221069336, 123.8746337890625, 134.55101013183594]}, {\"text\": \"اﻟرﻗم اﻟﻣدﻧﻲ ﺗﺎرﯾﺦ اﻟﻣﯾﻼد \", \"rect\": [228.61279296875, 166.002197265625, 529.8037719726562, 181.52517700195312]}, {\"text\": \"رﻗم اﻟﻣرﺟﻊ\", \"rect\": [492.0, 186.522216796875, 528.7155151367188, 200.78494262695312]}, {\"text\": \" \", \"rect\": [489.1116027832031, 186.522216796875, 491.8804931640625, 200.78494262695312]}, {\"text\": \"اﻟﺟﻧس ﻣﻛﺎن اﻟﻣﯾﻼد \", \"rect\": [230.872802734375, 186.522216796875, 370.08172607421875, 200.78494262695312]}, {\"text\": \" اﻹﺳم اﻟﻛﺎﻣل\", \"rect\": [488.4020080566406, 207.42071533203125, 529.6318969726562, 221.30496215820312]}, {\"text\": \"Full Name\", \"rect\": [151.2010040283203, 226.61920166015625, 198.7198486328125, 240.88192749023438]}, {\"text\": \"رﻗم ﺟواز اﻟﺳﻔر \", \"rect\": [481.9128112792969, 245.08221435546875, 535.7862548828125, 259.3449401855469]}, {\"text\": \" ﻧوع اﻟﺟواز\", \"rect\": [287.8290100097656, 245.32470703125, 326.61328125, 259.2089538574219]}, {\"text\": \" ﺗﺎرﯾﺦ إﺻدار ﺟواز اﻟﺳﻔر ﺗﺎرﯾﺦ إﻧﺗﮭﺎء اﻟﺟواز\", \"rect\": [297.4169921875, 264.292724609375, 550.14990234375, 279.1449279785156]}, {\"text\": \"اﻟﺟﻧﺳﯾﺔ\", \"rect\": [534.3599853515625, 286.002197265625, 559.7947998046875, 300.2649230957031]}, {\"text\": \"  اﻟﻣﮭﻧﺔ اﻟﻌﻼﻗﺔ ﺑﺎﻟﻛﻔﯾل\", \"rect\": [231.5240020751953, 285.1527099609375, 534.2404174804688, 300.2649230957031]}, {\"text\": \"  اﻟﻌﺎﺋل- ﺑﯾﺎﻧﺎت ﺻﺎﺣب اﻟﻌﻣل\", \"rect\": [236.28700256347656, 302.0539855957031, 403.2190246582031, 327.14599609375]}, {\"text\": \" اﻟرﻗم اﻟﻣدﻧﻲ رﻗم اﻟﻣرﺟﻊ / اﻟﺷﺧﺻﯾﺔ اﻹﻋﺗﺑﺎرﯾﺔ\", \"rect\": [160.3679962158203, 325.42071533203125, 567.1264038085938, 339.5909423828125]}, {\"text\": \" اﻹﺳم – اﻟﺟﮭﺔ اﻟﺣﻛوﻣﯾﺔ – اﻟﺷرﻛﺔ\", \"rect\": [432.02398681640625, 344.14068603515625, 546.0379028320312, 358.0249328613281]}, {\"text\": \" اﻹﯾﻣﯾل\", \"rect\": [535.9290161132812, 360.460693359375, 559.73388671875, 374.3449401855469]}, {\"text\": \"اﻟرﻗم اﻵﻟﻲ ﻟﻠﻌﻧوان \", \"rect\": [198.9528045654297, 360.08221435546875, 261.7254638671875, 374.3449401855469]}, {\"text\": \"اﻟﺟﻧﺳﯾﺔ \", \"rect\": [533.4727783203125, 377.60223388671875, 561.7947998046875, 391.8649597167969]}, {\"text\": \" اﻟﻣﮭﻧﺔ\", \"rect\": [388.4389953613281, 377.7257080078125, 411.1577453613281, 391.6099548339844]}, {\"text\": \"اﻟراﺗب \", \"rect\": [239.9927978515625, 377.60223388671875, 263.0440368652344, 391.8649597167969]}, {\"text\": \" اﻟﻣﺣﺎﻓظﺔ\", \"rect\": [140.16700744628906, 379.37969970703125, 171.4812469482422, 393.2639465332031]}, {\"text\": \" اﻟﻣﻧطﻘﺔ\", \"rect\": [535.7630004882812, 396.3987121582031, 562.4347534179688, 410.282958984375]}, {\"text\": \"اﻟﻣﺑﻧﻰ اﻟﮭﺎﺗف \", \"rect\": [104.51280212402344, 395.0022277832031, 209.64590454101562, 409.26495361328125]}, {\"text\": \" إﻗرار وﺗﻌﮭد\", \"rect\": [402.0570068359375, 409.6512451171875, 458.7364807128906, 429.2230224609375]}, {\"text\": \"• \", \"rect\": [557.5694580078125, 427.6783752441406, 565.8384399414062, 442.74798583984375]}, {\"text\": \"•\", \"rect\": [560.760009765625, 456.94476318359375, 565.8384399414062, 470.4687805175781]}, {\"text\": \"•\", \"rect\": [560.760009765625, 500.58477783203125, 565.8384399414062, 514.1087646484375]}, {\"text\": \" ..................................\", \"rect\": [452.40130615234375, 610.9949340820312, 559.3884887695312, 626.0645751953125]}, {\"text\": \".................................\", \"rect\": [314.40130615234375, 610.9949340820312, 415.3793029785156, 626.0645751953125]}, {\"text\": \" \", \"rect\": [311.21075439453125, 610.9949340820312, 314.2798767089844, 626.0645751953125]}, {\"text\": \"Certificate precedents and decent health certificate prove to \", \"rect\": [39.554901123046875, 705.3475952148438, 310.1014099121094, 718.9429931640625]}, {\"text\": \"be free of precedents and improper health otherwise return \", \"rect\": [39.554901123046875, 716.871337890625, 310.1412353515625, 730.4667358398438]}, {\"text\": \"him to his country at my expense. \", \"rect\": [39.554901123046875, 728.39501953125, 191.1261749267578, 741.9904174804688]}, {\"text\": \"•\", \"rect\": [20.940000534057617, 427.34320068359375, 25.5216007232666, 439.544189453125]}, {\"text\": \"ﺑﯾﺎﻧﺎت اﻟﻣﺗﻧﺎزل \", \"rect\": [246.03900146484375, 635.6320190429688, 336.41326904296875, 661.4080200195312]}, {\"text\": \" اﻟرﻗم\", \"rect\": [542.280029296875, 659.9017333984375, 562.43798828125, 675.7110595703125]}, {\"text\": \"اﻟﻣدﻧﻲ \", \"rect\": [516.53271484375, 659.9017333984375, 542.2810668945312, 675.7110595703125]}, {\"text\": \" اﻟﺗوﻗﯾﻊ\", \"rect\": [142.0800018310547, 662.3016967773438, 169.55523681640625, 678.1110229492188]}, {\"text\": \"واﻟﺧﺗم \", \"rect\": [142.73269653320312, 675.021728515625, 168.54095458984375, 690.8310546875]}, {\"text\": \" اﻹﺳم – اﻟﺟﮭﺔ اﻟﺣﻛوﻣﯾﺔ – اﻟﺷرﻛﺔ\", \"rect\": [426.8580017089844, 677.8412475585938, 553.235107421875, 693.2310180664062]}, {\"text\": \"..................... : ﻣوظف اﻹﺳﺗﻘﺑﺎل.............................\", \"rect\": [346.3157043457031, 716.3016967773438, 566.9111328125, 732.1110229492188]}, {\"text\": \" \", \"rect\": [343.1251525878906, 716.3016967773438, 346.19427490234375, 732.1110229492188]}, {\"text\": \".......................................................... : اﻟﺗوﻗﯾﻊ\", \"rect\": [355.67999267578125, 754.2217407226562, 567.21142578125, 770.0310668945312]}, {\"text\": \"  ...\", \"rect\": [343.3703918457031, 754.2217407226562, 355.63580322265625, 770.0310668945312]}, {\"text\": \"اﻟﺧﺗم\", \"rect\": [549.3599853515625, 792.1417236328125, 567.1156616210938, 807.9510498046875]}, {\"text\": \" \", \"rect\": [546.3571166992188, 792.1417236328125, 549.4262084960938, 807.9510498046875]}, {\"text\": \": ...............................................................\", \"rect\": [347.16241455078125, 792.1417236328125, 546.4183959960938, 807.9510498046875]}, {\"text\": \" \", \"rect\": [343.97186279296875, 792.1417236328125, 347.0409851074219, 807.9510498046875]}, {\"text\": \": اﻟﻣﻼﺣظﺎت \", \"rect\": [233.45269775390625, 705.3817138671875, 280.076904296875, 721.1910400390625]}, {\"text\": \"ﺑﯾﺎﻧﺎت اﻟﻘﺎدم / اﻟﻣﻘﯾم\", \"rect\": [261.2869873046875, 139.27096557617188, 379.6640319824219, 164.36297607421875]}, {\"text\": \" \", \"rect\": [31.325000762939453, 449.9839782714844, 34.10499954223633, 463.2939758300781]}, {\"text\": \"Declaration and Undertaking\", \"rect\": [78.7300033569336, 411.5279846191406, 243.34207153320312, 428.71197509765625]}, {\"text\": \" Data declared in this application is correct and that I abide \", \"rect\": [22.375003814697266, 428.3079833984375, 290.7250061035156, 441.61798095703125]}, {\"text\": \"by the policies and provisions of the law .a\", \"rect\": [31.88201904296875, 437.9839782714844, 221.26898193359375, 451.2939758300781]}, {\"text\": \" assume full responsibility for the employee during his stay\", \"rect\": [31.152999877929688, 449.9839782714844, 292.4151306152344, 463.2939758300781]}, {\"text\": \"  \", \"rect\": [20.829999923706055, 488.56298828125, 29.388999938964844, 505.49798583984375]}, {\"text\": \" and will return him to his home country on my own\", \"rect\": [26.975000381469727, 462.1089782714844, 254.36106872558594, 475.4189758300781]}, {\"text\": \" upon expiration or termination of his residency\", \"rect\": [26.967002868652344, 474.802978515625, 236.48309326171875, 488.11297607421875]}, {\"text\": \"on the back of the entry visa form .a\", \"rect\": [30.386999130249023, 546.6139526367188, 191.08506774902344, 559.9239501953125]}, {\"text\": \" إﺳم وﺗوﻗﯾﻊ ﻣﻘدم اﻟطﻠب                     ﺧﺗم ﺻﺎﺣب اﻟﻌﻣل\", \"rect\": [330.8609924316406, 577.4392700195312, 543.0330810546875, 594.0400390625]}, {\"text\": \"• \", \"rect\": [21.547000885009766, 450.9451904296875, 28.95600128173828, 464.9209899902344]}, {\"text\": \"• •\", \"rect\": [16.628000259399414, 493.2449951171875, 26.95800018310547, 512.0999755859375]}, {\"text\": \" .................................\", \"rect\": [179.46600341796875, 611.1448364257812, 283.6350402832031, 626.2144775390625]}, {\"text\": \" .................................\", \"rect\": [44.32537841796875, 610.9351196289062, 148.49444580078125, 626.0047607421875]}, {\"text\": \"اﻟﺷﺎرع\", \"rect\": [321.3659973144531, 394.7267150878906, 343.9453125, 408.6109619140625]}, {\"text\": \"اﻟﻘطﻌﺔ \", \"rect\": [388.22698974609375, 395.91571044921875, 411.6429443359375, 409.7999572753906]}, {\"text\": \"اﻟﻣﮭﻧﺔ\", \"rect\": [232.72500610351562, 286.3826904296875, 252.68629455566406, 300.2669372558594]}, {\"text\": \" ﺳﻣﺔ\", \"rect\": [365.1940002441406, 48.26897430419922, 382.3539733886719, 62.2089729309082]}, {\"text\": \"دﺧول\", \"rect\": [366.3219909667969, 60.26897430419922, 384.00201416015625, 74.20897674560547]}, {\"text\": \"إﻗﺎﻣﺔ إذن\", \"rect\": [204.31900024414062, 48.87297821044922, 301.5299987792969, 68.99199676513672]}, {\"text\": \"ﻏﯾﺎب\", \"rect\": [204.11900329589844, 60.87297821044922, 221.0690155029297, 74.81298065185547]}, {\"text\": \" إن اﻟﺑﯾﺎﻧﺎت اﻟﻣدرﺟﺔ ﺑﮭذا اﻟطﻠب ﺻﺣﯾﺣﺔ وأﻟﺗزم ﺑﺗﻧﻔﯾذ ﻣﺎ ﺟﺎء\", \"rect\": [313.1839904785156, 426.27398681640625, 549.980224609375, 443.0019836425781]}, {\"text\": \" أﻋﯾده إﻟﻰ ﺑﻠده اﻷﺻﻠﻲ ﻋﻠﻰ ﻧﻔﻘﺗﻲ اﻟﺧﺎﺻﺔ ﻋﻧد إﻧﺗﮭﺎء / إﻧﮭﺎء\", \"rect\": [313.4020080566406, 470.4739685058594, 550.1863403320312, 487.20196533203125]}, {\"text\": \". إﻗﺎﻣﺗﮫ\", \"rect\": [514.7470092773438, 483.8739929199219, 543.7029418945312, 500.60198974609375]}, {\"text\": \"أﻧﮫ ﻏﯾر ﻣطﻠوب وﺧﺎل ﻣن اﻟﺳواﺑق وإذا ﺛﺑت ﺑﻌد دﺧوﻟﮫ ﻏﯾر \", \"rect\": [318.51300048828125, 498.27398681640625, 550.197021484375, 515.0020141601562]}, {\"text\": \" ذﻟك أو ﺛﺑت ﺑﺄﻧﮫ ﻏﯾرﻻﺋق ﺻﺣﯾﺎً, أﻟﺗزم ﺑﺈﻋﺎدﺗﮫ ﻋﻠﻰ ﻧﻔﻘﺗﻲ\", \"rect\": [327.4469909667969, 511.69000244140625, 550.1951904296875, 529.4020385742188]}, {\"text\": \".اﻟﺧﺎﺻﺔ إﻟﻰ ﺑﻠده\", \"rect\": [478.5769958496094, 527.073974609375, 543.6650390625, 543.802001953125]}, {\"text\": \"أن أﻟﺗزم ﺑﻘﺎﻧون إﻗﺎﻣﺔ اﻷﺟﺎﻧب واﻟﻠواﺋﺢ اﻟﺗﻧﻔﯾذﯾﺔ ﻟﮫ واﻟﺗﻌﻠﯾﻣﺎت \", \"rect\": [309.23797607421875, 541.4739379882812, 550.0662841796875, 558.2019653320312]}, {\"text\": \" .اﻟﺻادرة اﻟﻣﺑﯾﻧﺔ ﺧﻠف ﺳﻣﺔ اﻟدﺧول\", \"rect\": [412.4320068359375, 554.9089965820312, 550.3680419921875, 571.6370239257812]}, {\"text\": \"• \", \"rect\": [557.5694580078125, 541.1983642578125, 565.8384399414062, 556.2680053710938]}, {\"text\": \"•\", \"rect\": [20.940000534057617, 491.31817626953125, 25.5216007232666, 503.5191650390625]}, {\"text\": \"•To abide by the residency laws and regulations mentioned!\", \"rect\": [22.839000701904297, 535.3181762695312, 291.9189758300781, 548.93994140625]}, {\"text\": \".ﺑﺄﺣﻛﺎم اﻟﻘﺎﻧون\", \"rect\": [485.90301513671875, 440.6739807128906, 543.623046875, 457.4019775390625]}, {\"text\": \"أﺗﻌﮭد ﺑﺄﻧﮫ ﯾﻌﻣل ﻟدي وﻣﺳؤول ﻋﻧﮫ أﺛﻧﺎء ﻣدة إﻗﺎﻣﺗﮫ وأﺗﻌﮭد ﺑﺄن   expense. .a\", \"rect\": [252.65899658203125, 455.073974609375, 544.5202026367188, 475.12799072265625]}, {\"text\": \".\", \"rect\": [239.15499877929688, 475.1149597167969, 245.15499877929688, 487.29498291015625]}, {\"text\": \"I\", \"rect\": [28.145000457763672, 451.281982421875, 33.64500045776367, 462.4469909667969]}, {\"text\": \" The employee has a clean criminal record with no  violations\", \"rect\": [21.733999252319336, 491.7079772949219, 296.4061279296875, 503.8979797363281]}, {\"text\": \" against him and is in good health , I shall  return him to his\", \"rect\": [21.733997344970703, 502.5449523925781, 285.0609130859375, 514.7349243164062]}, {\"text\": \" home country at my own expense if the above is discovered\", \"rect\": [22.733997344970703, 513.3819580078125, 292.17205810546875, 525.7479858398438]}, {\"text\": \"not to be true . a a\", \"rect\": [25.389999389648438, 524.218994140625, 105.822998046875, 537.6950073242188]}, {\"text\": \"• •\", \"rect\": [560.5689697265625, 500.1983947753906, 568.7164916992188, 515.2680053710938]}, {\"text\": \"• •\", \"rect\": [559.9739990234375, 456.79437255859375, 568.1215209960938, 471.8639831542969]}, {\"text\": \" •\", \"rect\": [557.5693969726562, 496.4383850097656, 565.83837890625, 511.50799560546875]}, {\"text\": \" •\", \"rect\": [557.5693969726562, 454.4422302246094, 565.83837890625, 469.5118408203125]}, {\"text\": \"Signature of Applicant           Employer Seal\", \"rect\": [39.257999420166016, 578.5912475585938, 266.8807678222656, 593.9810180664062]}, {\"text\": \"X\", \"rect\": [255.83447265625, 53.74800109863281, 261.9994812011719, 64.21499633789062]}, {\"text\": \"ةديدج تانايب ةعابطل لوقحلا حسمل طغضإ\", \"rect\": [229.916015625, 5.185760498046875, 378.736328125, 24.741296768188477]}, {\"text\": \"ﺣﻮﻟﻲ\", \"rect\": [154.8788604736328, 28.363983154296875, 177.61886596679688, 39.993980407714844]}, {\"text\": \"  --نلا رتخإ -وع ---\", \"rect\": [327.8999938964844, 75.71712493896484, 392.0736389160156, 94.58294677734375]}, {\"text\": \"22\", \"rect\": [290.0406799316406, 76.52798461914062, 302.76068115234375, 88.1579818725586]}, {\"text\": \" ﻞﺋﺎﻌﺑ قﺎﺤﺘﻟإ  --نلا رتخإ -وع ---\", \"rect\": [166.6820068359375, 75.72428894042969, 290.031982421875, 94.54364776611328]}, {\"text\": \"ﺗﺠﺪﻳﺪ\", \"rect\": [155.07933044433594, 97.52798461914062, 177.6093292236328, 109.1579818725586]}, {\"text\": \"288010100113\", \"rect\": [379.1363525390625, 164.07595825195312, 455.45635986328125, 175.70596313476562]}, {\"text\": \"1990-02-02\", \"rect\": [161.46676635742188, 164.07595825195312, 219.54676818847656, 175.70596313476562]}, {\"text\": \"00120031أﻧﺜﻰ\", \"rect\": [286.8037414550781, 184.40701293945312, 455.56353759765625, 196.19400024414062]}, {\"text\": \"ﻋﻤّﺎن\", \"rect\": [135.05274963378906, 184.39797973632812, 157.19088745117188, 197.73696899414062]}, {\"text\": \"ﻟﻴﻠﻰ ﺳﺎﻣﺮ ﺣﺴﻦ\", \"rect\": [134.8291473388672, 204.26498413085938, 203.96914672851562, 215.89498901367188]}, {\"text\": \"LAYLA SAMER HASAN\", \"rect\": [462.012939453125, 224.85195922851562, 569.3929443359375, 236.48196411132812]}, {\"text\": \"P0091122ﻋﺎدي\", \"rect\": [135.0591583251953, 244.79299926757812, 455.52960205078125, 256.4280090332031]}, {\"text\": \"2024-02-01\", \"rect\": [397.27777099609375, 263.5389709472656, 455.3577880859375, 275.1689758300781]}, {\"text\": \"2024-01-31\", \"rect\": [224.8697509765625, 264.1759948730469, 282.94976806640625, 275.8059997558594]}, {\"text\": \"ﻣﻌﻠﻤﺔ\", \"rect\": [135.50733947753906, 284.4670104980469, 160.13734436035156, 296.0970153808594]}, {\"text\": \"زوﺟﺔ\", \"rect\": [258.0010681152344, 284.1390075683594, 279.2110900878906, 295.7690124511719]}, {\"text\": \"اﻷردن - \", \"rect\": [423.1942443847656, 284.0199890136719, 458.3042297363281, 295.6499938964844]}, {\"text\": \"6\", \"rect\": [416.87701416015625, 284.0199890136719, 423.23699951171875, 295.6499938964844]}, {\"text\": \"290020200221\", \"rect\": [445.00836181640625, 325.1399841308594, 521.328369140625, 336.7699890136719]}, {\"text\": \"00118820\", \"rect\": [83.34855651855469, 325.1470031738281, 134.2285614013672, 336.7770080566406]}, {\"text\": \"ﺳﺎﻣﺮ ﺧﺎﻟﺪ ﺣﺴﻦ\", \"rect\": [20.04178237915039, 342.62799072265625, 89.00177764892578, 354.25799560546875]}, {\"text\": \"old@ﬁctional.example\", \"rect\": [409.78173828125, 359.8539733886719, 520.9718017578125, 371.4839782714844]}, {\"text\": \"00011902\", \"rect\": [126.0115737915039, 359.7409973144531, 176.89157104492188, 371.3710021972656]}, {\"text\": \"اﻷردن - \", \"rect\": [421.1432189941406, 377.91998291015625, 456.2532043457031, 389.54998779296875]}, {\"text\": \"6ﻣﻬﻨﺪس900ﻣﺤﺎﻓﻄﺔ ﺣﻮﻟﻲ\", \"rect\": [20.87407684326172, 377.7509765625, 421.18597412109375, 389.54998779296875]}, {\"text\": \"اﻟﺴﺎﻟﻤﻴﺔ7\", \"rect\": [381.53070068359375, 395.2619934082031, 449.5406799316406, 406.9549865722656]}, {\"text\": \"12\", \"rect\": [304.5373840332031, 395.46197509765625, 317.25738525390625, 407.09197998046875]}, {\"text\": \"9\", \"rect\": [170.6306915283203, 395.57098388671875, 176.99069213867188, 407.20098876953125]}, {\"text\": \"50009211\", \"rect\": [48.16355895996094, 395.26898193359375, 99.04356384277344, 406.89898681640625]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [395.6400146484375, 26.31341552734375, 455.52001953125, 115.88043212890625]}, {\"kind\": \"rectangle\", \"coordinates\": [400.79998779296875, 47.51995849609375, 450.3599853515625, 63.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [400.79998779296875, 63.5999755859375, 450.3599853515625, 79.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.4325714111328, 26.280029296875, 395.15997314453125, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 26.280029296875, 395.6409912109375, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.6400146484375, 26.280029296875, 455.52001953125, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 26.280029296875, 456.0, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 26.280029296875, 456.0, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 26.75994873046875, 152.95999145507812, 50.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [395.20989990234375, 26.302978515625, 395.57501220703125, 114.417724609375]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 26.533203125, 456.0, 115.292236328125]}, {\"kind\": \"rectangle\", \"coordinates\": [355.44000244140625, 48.04522705078125, 395.1600036621094, 74.1842041015625]}, {\"kind\": \"rectangle\", \"coordinates\": [360.6000061035156, 49.47998046875, 390.0, 61.0]}, {\"kind\": \"rectangle\", \"coordinates\": [360.6000061035156, 60.99993896484375, 390.0, 72.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [366.0, 60.51995849609375, 383.6400146484375, 72.39996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [274.9200134277344, 48.3736572265625, 314.6400146484375, 74.27838134765625]}, {\"kind\": \"rectangle\", \"coordinates\": [280.0799865722656, 55.239990234375, 309.47998046875, 66.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [193.4045867919922, 48.0416259765625, 233.85491943359375, 74.02447509765625]}, {\"kind\": \"rectangle\", \"coordinates\": [199.44000244140625, 49.47998046875, 228.9600067138672, 61.0]}, {\"kind\": \"rectangle\", \"coordinates\": [208.32000732421875, 49.0, 219.24000549316406, 60.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [199.44000244140625, 60.99993896484375, 228.9600067138672, 72.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [205.32000732421875, 60.51995849609375, 222.24000549316406, 72.39996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 50.15997314453125, 152.95999145507812, 50.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.68614196777344, 48.15997314453125, 193.7930145263672, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [193.1303253173828, 48.15997314453125, 233.9938201904297, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.47999572753906, 48.15997314453125, 274.32000732421875, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [273.2865905761719, 48.15997314453125, 314.63055419921875, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 49.15997314453125, 315.1200256347656, 49.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.1199951171875, 48.15997314453125, 354.9599914550781, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [354.9599914550781, 49.15997314453125, 355.44000244140625, 49.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [355.44000244140625, 48.15997314453125, 395.1600036621094, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 50.15997314453125, 395.6409912109375, 50.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 50.15997314453125, 456.0, 50.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 50.6563720703125, 152.95999145507812, 76.9691162109375]}, {\"kind\": \"rectangle\", \"coordinates\": [192.8000030517578, 48.370361328125, 193.27999877929688, 73.708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 48.11712646484375, 234.47999572753906, 73.22454833984375]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 48.12420654296875, 315.1200256347656, 73.24285888671875]}, {\"kind\": \"rectangle\", \"coordinates\": [354.9599914550781, 48.1341552734375, 355.44000244140625, 74.76751708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1591796875, 27.0989990234375, 395.6407165527344, 74.9969482421875]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 75.239990234375, 152.95999145507812, 75.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.7665252685547, 74.239990234375, 193.7925567626953, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [190.6363983154297, 74.239990234375, 233.97821044921875, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 73.239990234375, 234.47999572753906, 73.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.47999572753906, 74.239990234375, 274.32000732421875, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [272.1481628417969, 74.239990234375, 314.6234436035156, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 73.239990234375, 315.1200256347656, 73.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.1199951171875, 74.239990234375, 354.9599914550781, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [354.9599914550781, 73.239990234375, 355.44000244140625, 73.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [355.44000244140625, 74.239990234375, 395.1600036621094, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 75.239990234375, 395.6409912109375, 75.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 75.883056640625, 152.95999145507812, 116.42529296875]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 100.44000244140625, 152.95999145507812, 100.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 100.44000244140625, 152.95999145507812, 100.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.65367126464844, 95.44000244140625, 233.99539184570312, 95.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 73.688720703125, 234.47999572753906, 95.2862548828125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 95.34393310546875, 234.47999572753906, 95.921875]}, {\"kind\": \"rectangle\", \"coordinates\": [234.47999572753906, 95.44000244140625, 314.6400146484375, 95.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 73.69171142578125, 315.1200256347656, 95.90899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.1199951171875, 95.44000244140625, 395.1600036621094, 95.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 75.87451171875, 395.6409912109375, 115.781494140625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 100.44000244140625, 395.6409912109375, 100.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.6849365234375, 116.008544921875, 455.5067138671875, 116.380615234375]}, {\"kind\": \"rectangle\", \"coordinates\": [133.563232421875, 138.0068359375, 572.038818359375, 162.03338623046875]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 138.03997802734375, 18.200000762939453, 138.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.786148071289062, 137.4510498046875, 572.44677734375, 137.9310302734375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 138.03997802734375, 572.5199584960938, 138.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 138.471435546875, 18.200000762939453, 222.825927734375]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 137.5478515625, 133.68099975585938, 160.57562255859375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0388793945312, 137.8631591796875, 572.5188598632812, 158.15673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.3270568847656, 162.721923828125, 572.1782836914062, 182.03179931640625]}, {\"kind\": \"rectangle\", \"coordinates\": [459.0773010253906, 167.4407958984375, 567.0103149414062, 180.8424072265625]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 162.659912109375, 285.1199951171875, 181.11907958984375]}, {\"kind\": \"rectangle\", \"coordinates\": [226.9199981689453, 166.39996337890625, 279.9599914550781, 177.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [133.35000610351562, 162.16094970703125, 221.2701873779297, 162.64093017578125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 162.15997314453125, 221.75999450683594, 162.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [219.5208740234375, 162.16094970703125, 572.314697265625, 162.64093017578125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 162.15997314453125, 285.6000061035156, 162.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [286.12646484375, 162.16693115234375, 571.8145751953125, 162.6468505859375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 158.15997314453125, 572.5199584960938, 158.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 158.6400146484375, 18.200000762939453, 175.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 158.7982177734375, 133.68099975585938, 186.625]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 162.59234619140625, 221.75999450683594, 180.664794921875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 162.43243408203125, 285.6000061035156, 180.66375732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [456.79998779296875, 162.404296875, 457.2799987792969, 182.60546875]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 158.806640625, 572.5199584960938, 187.206787109375]}, {\"kind\": \"rectangle\", \"coordinates\": [457.10540771484375, 182.17822265625, 572.1722412109375, 206.8955078125]}, {\"kind\": \"rectangle\", \"coordinates\": [461.6903076171875, 187.91998291015625, 567.0160522460938, 199.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [342.3599853515625, 183.15374755859375, 377.27996826171875, 202.16131591796875]}, {\"kind\": \"rectangle\", \"coordinates\": [347.3999938964844, 187.91998291015625, 372.1199951171875, 199.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 181.1402587890625, 285.1199951171875, 202.35174560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [226.9199981689453, 187.91998291015625, 279.9599914550781, 199.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [133.45849609375, 182.6802978515625, 221.26895141601562, 183.16131591796875]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 180.678955078125, 221.75999450683594, 181.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 182.678955078125, 285.1199951171875, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 180.678955078125, 285.6000061035156, 181.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 182.678955078125, 341.760009765625, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [341.760009765625, 182.678955078125, 342.2409973144531, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [342.239990234375, 182.678955078125, 377.2799987792969, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [377.2799987792969, 182.6751708984375, 377.760009765625, 183.15625]}, {\"kind\": \"rectangle\", \"coordinates\": [377.78460693359375, 182.678955078125, 455.8109130859375, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [449.2799987792969, 182.678955078125, 572.0399780273438, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 181.678955078125, 572.5199584960938, 182.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 176.1600341796875, 18.200000762939453, 199.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 182.1600341796875, 133.68099975585938, 205.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 180.1485595703125, 221.75999450683594, 202.1253662109375]}, {\"kind\": \"rectangle\", \"coordinates\": [341.760009765625, 182.996337890625, 342.2409973144531, 202.53509521484375]}, {\"kind\": \"rectangle\", \"coordinates\": [377.2799987792969, 182.83209228515625, 377.760009765625, 202.45245361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 182.1600341796875, 572.5199584960938, 205.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.1090087890625, 205.67999267578125, 572.1758422851562, 222.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.77252197265625, 208.43994140625, 567.0073852539062, 219.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [133.5970458984375, 202.20001220703125, 305.00189208984375, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 202.20001220703125, 221.75999450683594, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.92138671875, 202.20001220703125, 285.11993408203125, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 202.20001220703125, 285.6000061035156, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 202.20001220703125, 341.760009765625, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [341.7601623535156, 202.19921875, 342.24114990234375, 202.67919921875]}, {\"kind\": \"rectangle\", \"coordinates\": [342.239990234375, 202.20001220703125, 377.2799987792969, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [377.2799987792969, 202.20001220703125, 377.760009765625, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [377.760009765625, 202.20001220703125, 448.801025390625, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [446.49267578125, 202.20001220703125, 572.0343017578125, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 205.20001220703125, 572.5199584960938, 205.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 199.67999267578125, 18.200000762939453, 216.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 205.67999267578125, 133.68099975585938, 222.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [456.79998779296875, 181.2900390625, 457.2799987792969, 223.3529052734375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 205.70892333984375, 572.5199584960938, 224.7210693359375]}, {\"kind\": \"rectangle\", \"coordinates\": [133.23818969726562, 223.23388671875, 220.43638610839844, 242.77069091796875]}, {\"kind\": \"rectangle\", \"coordinates\": [141.73245239257812, 225.9599609375, 220.44078063964844, 237.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [133.50914001464844, 222.718994140625, 285.11334228515625, 223.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.14837646484375, 222.718994140625, 448.7024230957031, 223.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [442.0836486816406, 222.718994140625, 572.0253295898438, 223.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 222.718994140625, 572.5199584960938, 223.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 217.79931640625, 18.200000762939453, 275.696044921875]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 223.2264404296875, 133.68099975585938, 242.069091796875]}, {\"kind\": \"rectangle\", \"coordinates\": [220.01608276367188, 223.24658203125, 220.56527709960938, 243.38018798828125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 223.80029296875, 572.5199584960938, 281.90869140625]}, {\"kind\": \"rectangle\", \"coordinates\": [457.10540771484375, 243.72576904296875, 572.1722412109375, 261.03790283203125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.77252197265625, 246.51629638671875, 567.0073852539062, 258.03631591796875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.56390380859375, 243.755859375, 333.6044616699219, 263.1021728515625]}, {\"kind\": \"rectangle\", \"coordinates\": [327.3536376953125, 243.0, 328.2305603027344, 254.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [133.4613037109375, 243.239990234375, 287.7427673339844, 243.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.64764404296875, 243.239990234375, 352.50299072265625, 243.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [342.239990234375, 243.239990234375, 448.79998779296875, 243.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [443.3900146484375, 243.239990234375, 572.0279541015625, 243.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 240.239990234375, 572.5199584960938, 240.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 234.719970703125, 18.200000762939453, 251.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 240.78265380859375, 133.68099975585938, 261.94140625]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 243.7802734375, 285.6000061035156, 264.780517578125]}, {\"kind\": \"rectangle\", \"coordinates\": [332.760009765625, 243.73956298828125, 333.2409973144531, 261.7733154296875]}, {\"kind\": \"rectangle\", \"coordinates\": [456.79998779296875, 243.78497314453125, 457.2799987792969, 265.10302734375]}, {\"kind\": \"rectangle\", \"coordinates\": [457.1054992675781, 260.83038330078125, 572.1705322265625, 282.444091796875]}, {\"kind\": \"rectangle\", \"coordinates\": [457.118408203125, 261.2415771484375, 567.0059204101562, 282.158203125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.60003662109375, 262.2845458984375, 377.280029296875, 282.25048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 265.09539794921875, 372.1199951171875, 280.84625244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [133.5656280517578, 261.63897705078125, 285.115478515625, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 261.63897705078125, 285.6000061035156, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 261.63897705078125, 341.760009765625, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [330.2264404296875, 261.63897705078125, 377.19488525390625, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [377.2799987792969, 261.63897705078125, 377.760009765625, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [377.787353515625, 261.63897705078125, 456.59521484375, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [443.82305908203125, 261.63897705078125, 572.0264892578125, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 261.63897705078125, 572.5199584960938, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 252.1199951171875, 18.200000762939453, 269.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 203.570068359375, 133.68099975585938, 281.943115234375]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 262.15875244140625, 285.6000061035156, 282.623291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [377.2799987792969, 262.02581787109375, 377.760009765625, 283.32525634765625]}, {\"kind\": \"rectangle\", \"coordinates\": [456.79998779296875, 252.436279296875, 457.2799987792969, 282.32171630859375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 241.125, 572.5199584960938, 280.3380126953125]}, {\"kind\": \"rectangle\", \"coordinates\": [523.1834716796875, 282.66912841796875, 572.0858154296875, 301.46966552734375]}, {\"kind\": \"rectangle\", \"coordinates\": [389.326171875, 284.7171936035156, 414.350830078125, 298.70623779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [363.9955139160156, 282.6756591796875, 414.1446228027344, 302.30450439453125]}, {\"kind\": \"rectangle\", \"coordinates\": [229.3056640625, 282.6595458984375, 256.5093994140625, 301.46734619140625]}, {\"kind\": \"rectangle\", \"coordinates\": [133.6901092529297, 282.15997314453125, 225.33193969726562, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 282.15997314453125, 285.1199951171875, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 279.15997314453125, 285.6000061035156, 279.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 282.15997314453125, 341.760009765625, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [337.7000732421875, 282.15997314453125, 377.24786376953125, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [377.2799987792969, 279.15997314453125, 377.760009765625, 279.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [377.787353515625, 282.15997314453125, 456.59521484375, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [455.56744384765625, 282.15997314453125, 510.3824462890625, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [506.4499206542969, 282.15997314453125, 572.0220947265625, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 279.15997314453125, 572.5199584960938, 279.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 269.67291259765625, 18.200000762939453, 289.0250244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 277.750732421875, 133.68099975585938, 302.5313720703125]}, {\"kind\": \"rectangle\", \"coordinates\": [229.27999877929688, 282.66485595703125, 229.75999450683594, 301.4693603515625]}, {\"kind\": \"rectangle\", \"coordinates\": [256.1199951171875, 282.434326171875, 256.6000061035156, 304.4215087890625]}, {\"kind\": \"rectangle\", \"coordinates\": [363.760009765625, 282.71441650390625, 364.2409973144531, 301.84759521484375]}, {\"kind\": \"rectangle\", \"coordinates\": [414.28411865234375, 282.5263671875, 414.76416015625, 302.11590576171875]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3599853515625, 282.12310791015625, 523.8399658203125, 301.67828369140625]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 279.63897705078125, 572.5199584960938, 296.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [20.324722290039062, 307.5072937011719, 572.1619262695312, 315.332275390625]}, {\"kind\": \"rectangle\", \"coordinates\": [17.926347732543945, 301.5667724609375, 571.8255615234375, 323.31182861328125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 286.67999267578125, 18.200000762939453, 287.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.3599853515625, 296.67999267578125, 510.8399963378906, 297.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [18.1884765625, 301.67779541015625, 571.94775390625, 302.1591796875]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 296.67999267578125, 572.5199584960938, 297.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 287.6239013671875, 18.200000762939453, 336.3746337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 290.5965576171875, 572.5199584960938, 337.389404296875]}, {\"kind\": \"rectangle\", \"coordinates\": [523.8321533203125, 323.67999267578125, 572.0928344726562, 340.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.8000030517578, 323.67999267578125, 285.1199951171875, 340.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [141.83999633789062, 326.43994140625, 279.9599914550781, 337.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 323.198974609375, 18.200000762939453, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.92040252685547, 323.198974609375, 136.82359313964844, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 323.198974609375, 136.68099975585938, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 323.198974609375, 285.1199951171875, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 323.198974609375, 285.6000061035156, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.60595703125, 323.198974609375, 515.74462890625, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8402099609375, 323.1983642578125, 572.0401611328125, 323.67938232421875]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 323.198974609375, 572.5199584960938, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 323.67999267578125, 18.200000762939453, 340.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 323.67999267578125, 136.68099975585938, 340.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 323.67999267578125, 285.6000061035156, 340.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3599853515625, 323.61224365234375, 523.8399658203125, 341.70452880859375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 323.67999267578125, 572.5199584960938, 340.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1600036621094, 341.20001220703125, 572.0400390625, 358.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [418.32000732421875, 343.9599609375, 567.0, 355.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 340.72003173828125, 18.200000762939453, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.92040252685547, 340.72003173828125, 136.82359313964844, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 340.72003173828125, 136.68099975585938, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 340.72003173828125, 285.1199951171875, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 340.72003173828125, 285.6000061035156, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 340.72003173828125, 412.67999267578125, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 340.72003173828125, 413.1609802246094, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [413.17156982421875, 340.72003173828125, 514.866943359375, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 340.72003173828125, 572.0399780273438, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 340.72003173828125, 572.5199584960938, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 341.198974609375, 18.200000762939453, 358.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 341.198974609375, 413.1609802246094, 358.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 341.198974609375, 572.5199584960938, 358.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3087768554688, 358.719970703125, 572.0868530273438, 375.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 358.719970703125, 285.1199951171875, 375.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [184.44000244140625, 361.47998046875, 279.9599914550781, 372.9999694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 358.2399597167969, 18.200000762939453, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [18.573078155517578, 358.2399597167969, 178.8036651611328, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 358.2399597167969, 179.27999877929688, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 358.2399597167969, 285.1199951171875, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 358.2399597167969, 285.6000061035156, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 358.2399597167969, 412.67999267578125, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 358.2399597167969, 413.1609802246094, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1810607910156, 358.2399597167969, 518.5665283203125, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 358.2399597167969, 572.0399780273438, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 358.2399597167969, 572.5199584960938, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 358.9051513671875, 18.200000762939453, 388.36444091796875]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 358.719970703125, 179.27999877929688, 375.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 358.719970703125, 285.6000061035156, 375.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3599853515625, 358.719970703125, 523.8399658203125, 375.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 358.719970703125, 572.5199584960938, 375.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [523.887451171875, 376.2399597167969, 572.0930786132812, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [530.0473022460938, 379.0, 567.0685424804688, 390.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [390.26934814453125, 376.2408447265625, 412.7689208984375, 393.00494384765625]}, {\"kind\": \"rectangle\", \"coordinates\": [393.3179931640625, 379.0, 408.61456298828125, 390.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [402.6000061035156, 378.5199890136719, 404.760009765625, 390.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 376.2399597167969, 285.1199951171875, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [226.9199981689453, 379.0, 279.9599914550781, 390.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [136.8000030517578, 376.2399597167969, 178.8000030517578, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [141.83999633789062, 379.0, 173.63999938964844, 390.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [17.92040252685547, 375.6399841308594, 136.82359313964844, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 375.6399841308594, 136.68099975585938, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 375.6399841308594, 178.79998779296875, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 375.6399841308594, 179.27999877929688, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 375.6399841308594, 221.27999877929688, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 375.6399841308594, 221.75999450683594, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 375.6399841308594, 285.1199951171875, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 375.6399841308594, 285.6000061035156, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 375.6399841308594, 377.2799987792969, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [361.3481140136719, 375.6399841308594, 412.5633239746094, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 375.6399841308594, 413.1609802246094, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1710205078125, 375.6399841308594, 514.6484375, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 375.6399841308594, 572.0399780273438, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 375.6399841308594, 572.5199584960938, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 376.39141845703125, 18.200000762939453, 412.007080078125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 376.11895751953125, 136.68099975585938, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 376.11895751953125, 179.27999877929688, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 376.11895751953125, 221.75999450683594, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 376.11895751953125, 285.6000061035156, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [389.2799987792969, 375.84210205078125, 389.760009765625, 410.7601318359375]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3599853515625, 376.11895751953125, 523.8399658203125, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 376.11895751953125, 572.5199584960938, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3572998046875, 393.9199523925781, 571.877685546875, 410.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [390.2646179199219, 394.0122985839844, 412.2106018066406, 410.2897033691406]}, {\"kind\": \"rectangle\", \"coordinates\": [319.4714660644531, 393.30694580078125, 346.7528076171875, 410.6727600097656]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 393.6399841308594, 221.27999877929688, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [184.44000244140625, 396.3999938964844, 216.1199951171875, 407.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [189.9600067138672, 395.91998291015625, 209.6400146484375, 407.79998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [101.4000015258789, 393.6399841308594, 136.1999969482422, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [106.44000244140625, 396.3999938964844, 131.04000854492188, 407.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 393.15997314453125, 18.200000762939453, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [18.24451446533203, 393.1532287597656, 100.80619812011719, 393.6376953125]}, {\"kind\": \"rectangle\", \"coordinates\": [100.80000305175781, 393.15997314453125, 101.2800064086914, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [101.27999877929688, 393.15997314453125, 136.1999969482422, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 393.15997314453125, 136.68099975585938, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 393.15997314453125, 178.79998779296875, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 393.15997314453125, 179.27999877929688, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 393.15997314453125, 221.27999877929688, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 393.15997314453125, 221.75999450683594, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 393.15997314453125, 285.1199951171875, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 393.15997314453125, 285.6000061035156, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 393.15997314453125, 341.760009765625, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [337.6169738769531, 393.15997314453125, 380.96142578125, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [377.760009765625, 393.15997314453125, 412.67999267578125, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 393.15997314453125, 413.1609802246094, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1600036621094, 393.15997314453125, 448.79998779296875, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [446.4742431640625, 393.15997314453125, 571.5653686523438, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 393.15997314453125, 572.5199584960938, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [100.80000305175781, 393.6399841308594, 101.2800064086914, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 393.6399841308594, 136.68099975585938, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 393.6399841308594, 179.27999877929688, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 393.6399841308594, 221.75999450683594, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [346.1199951171875, 393.6399841308594, 346.6000061035156, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [318.760009765625, 393.6399841308594, 319.2409973144531, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3599853515625, 393.6399841308594, 523.8399658203125, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 393.6399841308594, 572.5199584960938, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [18.570619583129883, 410.6789855957031, 100.80699920654297, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [100.80000305175781, 410.6789855957031, 101.2800064086914, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [101.27999877929688, 410.6789855957031, 136.1999969482422, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 410.6789855957031, 136.68099975585938, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 410.6789855957031, 178.79998779296875, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 410.6789855957031, 179.27999877929688, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 410.6789855957031, 221.27999877929688, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 410.6789855957031, 221.75999450683594, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 410.6789855957031, 285.1199951171875, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [264.8894958496094, 410.6789855957031, 301.6085510253906, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [301.9200134277344, 410.6789855957031, 302.4000244140625, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [302.3999938964844, 410.6789855957031, 341.760009765625, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [332.35760498046875, 410.6789855957031, 412.64404296875, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [412.209716796875, 410.6789855957031, 454.9362487792969, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [449.3160400390625, 410.6789855957031, 519.2053833007812, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 410.6789855957031, 572.0399780273438, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 410.6789855957031, 572.5199584960938, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 411.15997314453125, 18.200000762939453, 637.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [301.9200134277344, 411.15997314453125, 302.4000244140625, 637.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 411.15997314453125, 572.5199584960938, 637.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [18.245391845703125, 638.0799560546875, 572.1609497070312, 658.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [21.360000610351562, 638.0799560546875, 567.0, 658.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 637.5999755859375, 18.200000762939453, 638.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [18.24651336669922, 637.5999755859375, 301.92181396484375, 638.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [301.9200134277344, 637.5999755859375, 302.4000244140625, 638.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [302.3999938964844, 637.5999755859375, 572.0400390625, 638.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 637.5999755859375, 572.5199584960938, 638.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 638.0799560546875, 18.200000762939453, 658.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 638.0799560546875, 572.5199584960938, 658.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 659.3199462890625, 572.0399780273438, 676.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [516.0, 661.47998046875, 567.0, 674.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [136.8000030517578, 659.3199462890625, 178.8000030517578, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [141.83999633789062, 663.8800048828125, 173.63999938964844, 676.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [141.83999633789062, 676.5999755859375, 173.63999938964844, 689.199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 658.8399658203125, 18.200000762939453, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [18.24588394165039, 658.8399658203125, 136.2042694091797, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 658.8399658203125, 136.68099975585938, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 658.8399658203125, 178.79998779296875, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 658.8399658203125, 179.27999877929688, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 658.8399658203125, 510.3599853515625, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [510.3599853515625, 658.8399658203125, 510.8399963378906, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 658.8399658203125, 572.0399780273438, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 658.8399658203125, 572.5199584960938, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 659.3199462890625, 18.200000762939453, 676.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 659.3199462890625, 136.68099975585938, 676.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 659.3199462890625, 179.27999877929688, 676.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [510.3599853515625, 659.3199462890625, 510.8399963378906, 676.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 659.3199462890625, 572.5199584960938, 676.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1600036621094, 676.8399658203125, 572.0400390625, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [418.32000732421875, 679.0, 567.0, 691.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 676.3590087890625, 18.200000762939453, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 676.3590087890625, 136.68099975585938, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 676.3590087890625, 179.27999877929688, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 676.3590087890625, 412.67999267578125, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 676.3590087890625, 413.1609802246094, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1600036621094, 676.3590087890625, 510.3599853515625, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.3599853515625, 676.3590087890625, 510.8399963378906, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 676.3590087890625, 572.0399780273438, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 676.3590087890625, 572.5199584960938, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 676.8399658203125, 18.200000762939453, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 676.8399658203125, 136.68099975585938, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 676.8399658203125, 179.27999877929688, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 676.8399658203125, 413.1609802246094, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 676.8399658203125, 572.5199584960938, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 694.35986328125, 572.0400390625, 829.9598388671875]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 705.1599731445312, 567.0, 717.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 717.8800048828125, 567.0, 730.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 730.47998046875, 567.0, 743.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 743.0799560546875, 567.0, 755.7999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 755.7999877929688, 567.0, 768.3999633789062]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 768.3999633789062, 567.0, 781.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 781.1199951171875, 567.0, 793.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 793.719970703125, 567.0, 806.3200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 806.3200073242188, 567.0, 819.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [16.200000762939453, 694.3599853515625, 285.1200256347656, 829.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [21.360000610351562, 694.3599853515625, 279.96099853515625, 706.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [21.360000610351562, 706.9599609375, 279.96002197265625, 719.5599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 693.760009765625, 18.200000762939453, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [18.211894989013672, 693.760009765625, 137.20114135742188, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 693.760009765625, 136.68099975585938, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 693.760009765625, 178.79998779296875, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 693.760009765625, 179.27999877929688, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 693.760009765625, 285.1199951171875, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 693.760009765625, 285.6000061035156, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 693.760009765625, 412.67999267578125, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 693.760009765625, 413.1609802246094, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1600036621094, 693.760009765625, 572.0400390625, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 693.760009765625, 572.5199584960938, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 694.239990234375, 18.200000762939453, 829.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 829.9599609375, 18.200000762939453, 830.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 829.9599609375, 18.200000762939453, 830.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [18.138608932495117, 829.9599609375, 285.121826171875, 830.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 694.239990234375, 285.6000061035156, 829.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 829.9599609375, 285.6000061035156, 830.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 829.960205078125, 572.0400390625, 830.4402465820312]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 694.2401733398438, 572.5199584960938, 829.9601440429688]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 829.9599609375, 572.5199584960938, 830.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 829.9599609375, 572.5199584960938, 830.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 176.6063232421875, 285.6000061035156, 202.20587158203125]}, {\"kind\": \"rectangle\", \"coordinates\": [275.0, 48.37884521484375, 275.47998046875, 74.19232177734375]}, {\"kind\": \"rectangle\", \"coordinates\": [412.2799987792969, 375.62640380859375, 412.760009765625, 410.7584228515625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.41900634765625, 4.54595947265625, 456.2383117675781, 24.54595947265625]}, {\"kind\": \"rectangle\", \"coordinates\": [316.42999267578125, 75.7760009765625, 394.0780029296875, 94.52398681640625]}, {\"kind\": \"rectangle\", \"coordinates\": [316.92999267578125, 76.2760009765625, 393.5780029296875, 94.02398681640625]}, {\"kind\": \"rectangle\", \"coordinates\": [154.16000366210938, 75.77996826171875, 232.70199584960938, 94.48895263671875]}, {\"kind\": \"rectangle\", \"coordinates\": [154.66000366210938, 76.27996826171875, 232.20199584960938, 93.98895263671875]}]}"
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
    "input_tokens": 63608,
    "output_tokens": 90,
    "total_tokens": 63698,
    "provider_total_tokens": 63698,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17785,
    "cache_write_input_tokens": 45822
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.507235662000312
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أفحص الصفحة الثانية من المسودة:"
        },
        {
          "toolUse": {
            "input": {
              "file_id": "received_draft",
              "page": 2
            },
            "name": "inspect_case_pdf",
            "toolUseId": "tooluse_wXns7BYjN92ZBqYi61B89s",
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
        "inputTokens": 45822,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17785,
    "cacheReadInputTokens": 17785,
    "cacheWriteInputTokenCount": 45822,
    "cacheWriteInputTokens": 45822,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 63698
  },
  "metrics": {
    "latencyMs": 1870
  }
}
```

### Model text, verbatim

الآن أفحص الصفحة الثانية من المسودة:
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
        "text": "الآن أفحص الصفحة الثانية من المسودة:"
      },
      {
        "toolUse": {
          "input": {
            "file_id": "received_draft",
            "page": 2
          },
          "name": "inspect_case_pdf",
          "toolUseId": "tooluse_wXns7BYjN92ZBqYi61B89s",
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
          "toolUseId": "tooluse_wXns7BYjN92ZBqYi61B89s",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"file_id\": \"received_draft\", \"filename\": \"received_draft.pdf\", \"sha256\": \"14ea7313ec6821a9162e1d277bcd0d60d9ba96b8ff2c28f6014be0565e3a1f27\", \"page\": 2, \"page_count\": 2, \"width\": 595.3200073242188, \"height\": 841.9199829101562, \"widgets\": [{\"key\": \"2:1\", \"name\": \"fill_4_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [329.89801025390625, 83.59600830078125, 539.9089965820312, 109.79998779296875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:2\", \"name\": \"sex2\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [286.87298583984375, 83.73797607421875, 327.74798583984375, 110.00799560546875], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:3\", \"name\": \"fill_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [226.78500366210938, 83.59600830078125, 284.7449951171875, 109.843994140625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:4\", \"name\": \"fill_1\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.4510040283203, 83.59600830078125, 224.83299255371094, 110.2249755859375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:5\", \"name\": \"fill_8_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [330.02899169921875, 112.26495361328125, 539.7130126953125, 138.5999755859375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:6\", \"name\": \"sexx3\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [287.0539855957031, 112.50299072265625, 327.92999267578125, 138.77197265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:7\", \"name\": \"fill_6_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [227.3090057373047, 111.9599609375, 283.9599914550781, 138.86199951171875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:8\", \"name\": \"fill_9_9\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.2209930419922, 112.2879638671875, 224.4720001220703, 138.40399169921875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:9\", \"name\": \"fill_12_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [330.0870056152344, 140.72698974609375, 539.77099609375, 166.93096923828125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:10\", \"name\": \"sexx4\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [286.5090026855469, 140.64801025390625, 327.385009765625, 166.9169921875], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:11\", \"name\": \"fill_10_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [226.78500366210938, 140.15997314453125, 284.7449951171875, 167.06201171875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:12\", \"name\": \"fill_9_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.4510040283203, 140.81500244140625, 224.70199584960938, 166.93096923828125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:13\", \"name\": \"fill_16_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [330.14599609375, 168.75299072265625, 539.8289794921875, 195.08697509765625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:14\", \"name\": \"sexx5\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [287.5270080566406, 168.501953125, 328.40301513671875, 194.77197265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:15\", \"name\": \"fill_14_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [226.72000122070312, 169.01495361328125, 284.67999267578125, 195.261962890625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:16\", \"name\": \"fill_13_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.4510040283203, 169.01495361328125, 224.83299255371094, 195.261962890625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:17\", \"name\": \"fill_20_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [330.2040100097656, 196.9530029296875, 539.8870239257812, 223.2869873046875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:18\", \"name\": \"sexx6\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [287.0539855957031, 196.50299072265625, 327.92999267578125, 222.77197265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:19\", \"name\": \"fill_18_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [226.13099670410156, 196.55999755859375, 284.7449951171875, 223.46197509765625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:20\", \"name\": \"fill_17_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.4510040283203, 197.2149658203125, 224.70199584960938, 223.33099365234375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:21\", \"name\": \"fill_24_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [329.60699462890625, 225.32000732421875, 539.9450073242188, 251.48699951171875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:22\", \"name\": \"sexx7\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [287.0539855957031, 224.50299072265625, 327.92999267578125, 250.77197265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:23\", \"name\": \"fill_22_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [226.06500244140625, 224.760009765625, 284.67999267578125, 251.6619873046875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:24\", \"name\": \"fill_21_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.4510040283203, 225.41497802734375, 224.83299255371094, 251.6619873046875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:25\", \"name\": \"fill_28_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [329.6650085449219, 253.26495361328125, 540.0040283203125, 279.5999755859375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:26\", \"name\": \"sexx8\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [287.0539855957031, 253.50299072265625, 327.92999267578125, 279.77197265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:27\", \"name\": \"fill_26_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [226.13099670410156, 252.9599609375, 284.7449951171875, 279.86199951171875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:28\", \"name\": \"fill_25_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.32000732421875, 253.614990234375, 224.83299255371094, 279.73095703125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:29\", \"name\": \"fill_32_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [329.7820129394531, 281.6839599609375, 540.1199951171875, 307.886962890625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:30\", \"name\": \"sexx9\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [287.0539855957031, 281.50299072265625, 327.92999267578125, 307.77197265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:31\", \"name\": \"fill_30_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [226.08700561523438, 281.15997314453125, 284.7019958496094, 308.06201171875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:32\", \"name\": \"fill_29_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.4510040283203, 281.15997314453125, 224.83299255371094, 307.79998779296875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:33\", \"name\": \"fill_36_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [329.8399963378906, 309.88397216796875, 540.177978515625, 336.08697509765625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:34\", \"name\": \"sexx10\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [287.0539855957031, 309.50299072265625, 327.92999267578125, 335.77197265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:35\", \"name\": \"fill_34_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [226.13099670410156, 309.3599853515625, 284.7449951171875, 336.2619934082031], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:36\", \"name\": \"fill_33_2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.4510040283203, 309.3599853515625, 224.83299255371094, 335.9999694824219], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:37\", \"name\": \"fill_40\", \"type\": \"Text\", \"value\": \"\", \"rect\": [329.7239990234375, 337.8219909667969, 540.06201171875, 364.1559753417969], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:38\", \"name\": \"sexx11\", \"type\": \"ComboBox\", \"value\": \" - إختر -\", \"rect\": [287.01800537109375, 336.8659973144531, 327.89300537109375, 363.135986328125], \"max_length\": 0, \"read_only\": false, \"choices\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"2:39\", \"name\": \"fill_38\", \"type\": \"Text\", \"value\": \"\", \"rect\": [226.1959991455078, 337.55999755859375, 284.8110046386719, 364.46197509765625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"2:40\", \"name\": \"fill_37\", \"type\": \"Text\", \"value\": \"\", \"rect\": [170.4510040283203, 337.55999755859375, 224.83299255371094, 364.46197509765625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}], \"text_lines\": [{\"text\": \" ﺑﯾﺎﻧﺎت اﻟﻣراﻓﻘﯾن\", \"rect\": [270.5830078125, 33.051273345947266, 347.00274658203125, 52.6230354309082]}, {\"text\": \"اﻟﺟﻧس     ﺻﻠﺔ اﻟﻘراﺑﺔ     ﺗﺎرﯾﺦ اﻟﻣﯾﻼد  اﻹﺳم م\", \"rect\": [174.9040069580078, 62.628562927246094, 559.9573974609375, 80.2890396118164]}, {\"text\": \" 1\", \"rect\": [551.71240234375, 90.12521362304688, 561.037841796875, 105.19480895996094]}, {\"text\": \" 2\", \"rect\": [551.71240234375, 119.32516479492188, 561.037841796875, 134.39476013183594]}, {\"text\": \" 3\", \"rect\": [551.71240234375, 147.52517700195312, 561.037841796875, 162.5947723388672]}, {\"text\": \" 4\", \"rect\": [551.71240234375, 176.72518920898438, 561.037841796875, 191.79478454589844]}, {\"text\": \" 5\", \"rect\": [551.71240234375, 203.92520141601562, 561.037841796875, 218.9947967529297]}, {\"text\": \" 6\", \"rect\": [551.71240234375, 232.12521362304688, 561.037841796875, 247.19480895996094]}, {\"text\": \" 7\", \"rect\": [551.71240234375, 261.3251647949219, 561.037841796875, 276.394775390625]}, {\"text\": \" 8\", \"rect\": [551.71240234375, 289.5251770019531, 561.037841796875, 304.59478759765625]}, {\"text\": \" 9\", \"rect\": [551.71240234375, 316.7251892089844, 561.037841796875, 331.7947998046875]}, {\"text\": \" 10\", \"rect\": [548.71240234375, 345.0451965332031, 564.1573486328125, 360.11480712890625]}, {\"text\": \" ﻟﻺﺳﺗﻌﻣﺎل اﻟرﺳﻣﻲ\", \"rect\": [262.44000244140625, 371.78326416015625, 348.87115478515625, 391.35504150390625]}, {\"text\": \" ﻣوظف اﻟﺗدﻗﯾﻖ ﻣوظف / ﺧدﻣﺔ اﻟﻣواطن / ﺧدﻣﺔ اﻟﻣراﺟﻌﯾن\", \"rect\": [222.45899963378906, 401.19097900390625, 568.95947265625, 418.91876220703125]}, {\"text\": \" رﻗم اﻟﺗﺄﺷﯾرة\", \"rect\": [516.8200073242188, 593.4710083007812, 568.0, 610.1990356445312]}, {\"text\": \" اﻹﺳﺗﻌﻣﺎل اﻟرﺳﻣﻲ ﻣوظف اﻹرﺷﯾف\", \"rect\": [210.38099670410156, 613.510986328125, 569.387939453125, 630.635009765625]}, {\"text\": \" ﻣﻼﺣظﺎت\", \"rect\": [128.51600646972656, 64.63023376464844, 163.435546875, 80.0199966430664]}, {\"text\": \":\", \"rect\": [122.84011840820312, 64.63023376464844, 126.51644134521484, 80.0199966430664]}, {\"text\": \"ﻣﺴﻮدة ﺗﺪرﻳﺒﻴﺔ ﺑﺒﻴﺎﻧﺎت ﺧﻴﺎﻟﻴﺔ\", \"rect\": [248.28048706054688, 3.7760009765625, 341.5924987792969, 13.080000877380371]}, {\"text\": \" -تخإ ر -\", \"rect\": [299.5619812011719, 88.16098022460938, 325.7439880371094, 105.58499145507812]}, {\"text\": \" -تخإ ر -\", \"rect\": [299.7439880371094, 116.92498779296875, 325.9259948730469, 134.34896850585938]}, {\"text\": \" -تخإ ر -\", \"rect\": [299.1990051269531, 145.07000732421875, 325.3810119628906, 162.49400329589844]}, {\"text\": \" -تخإ ر -\", \"rect\": [300.2170104980469, 172.92495727539062, 326.3990173339844, 190.34896850585938]}, {\"text\": \" -تخإ ر -\", \"rect\": [299.7439880371094, 200.92498779296875, 325.9259948730469, 218.34898376464844]}, {\"text\": \" -تخإ ر -\", \"rect\": [299.7439880371094, 228.92498779296875, 325.9259948730469, 246.34898376464844]}, {\"text\": \" -تخإ ر -\", \"rect\": [299.7439880371094, 257.92498779296875, 325.9259948730469, 275.3489990234375]}, {\"text\": \" -تخإ ر -\", \"rect\": [299.7439880371094, 285.92498779296875, 325.9259948730469, 303.3489990234375]}, {\"text\": \" -تخإ ر -\", \"rect\": [299.7439880371094, 313.92498779296875, 325.9259948730469, 331.3489990234375]}, {\"text\": \" -تخإ ر -\", \"rect\": [299.7070007324219, 341.28900146484375, 325.8890075683594, 358.7130126953125]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [15.379720687866211, 27.2467041015625, 169.09971618652344, 58.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [20.899721145629883, 29.646728515625, 166.69972229003906, 42.2467041015625]}, {\"kind\": \"rectangle\", \"coordinates\": [169.09971618652344, 27.2467041015625, 351.37969970703125, 58.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [351.37969970703125, 27.2467041015625, 571.939697265625, 58.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [357.13970947265625, 29.646728515625, 569.8997192382812, 42.2467041015625]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 26.7667236328125, 15.379720687866211, 29.646728515625]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 26.7667236328125, 15.379720687866211, 27.2467041015625]}, {\"kind\": \"rectangle\", \"coordinates\": [15.379720687866211, 26.7667236328125, 169.09971618652344, 27.2467041015625]}, {\"kind\": \"rectangle\", \"coordinates\": [169.09971618652344, 27.2467041015625, 169.58071899414062, 29.646728515625]}, {\"kind\": \"rectangle\", \"coordinates\": [161.54052734375, 26.7667236328125, 572.1522216796875, 27.2467041015625]}, {\"kind\": \"rectangle\", \"coordinates\": [351.8597412109375, 34.2467041015625, 571.9397583007812, 36.646728515625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 26.7667236328125, 572.4207763671875, 29.646728515625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 26.7667236328125, 572.4207763671875, 27.2467041015625]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 29.646728515625, 15.379720687866211, 58.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 29.646728515625, 572.4207763671875, 58.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 58.20672607421875, 15.379720687866211, 61.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [15.379720687866211, 58.20672607421875, 168.8607177734375, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 58.68670654296875, 169.3397216796875, 61.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 58.20672607421875, 169.3397216796875, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [169.3397216796875, 58.20672607421875, 169.81971740722656, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [169.81971740722656, 58.20672607421875, 225.2597198486328, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 58.68670654296875, 225.74072265625, 61.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 58.20672607421875, 225.74072265625, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.73971557617188, 58.20672607421875, 285.49969482421875, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 58.68670654296875, 285.979736328125, 61.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 58.20672607421875, 285.979736328125, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.979736328125, 58.20672607421875, 328.459716796875, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 58.68670654296875, 328.93975830078125, 61.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 58.20672607421875, 328.93975830078125, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [18.39093017578125, 58.20672607421875, 540.419189453125, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [528.9993896484375, 58.20672607421875, 571.839599609375, 58.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 58.20672607421875, 572.4207763671875, 61.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 61.0867919921875, 15.379720687866211, 82.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 61.0867919921875, 169.3397216796875, 82.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 61.0867919921875, 225.74072265625, 82.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 61.0867919921875, 285.979736328125, 82.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 61.0867919921875, 328.93975830078125, 82.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 58.51055908203125, 541.3397216796875, 82.7774658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 61.0867919921875, 572.4207763671875, 82.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 82.80670166015625, 15.379720687866211, 85.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 82.80670166015625, 169.3397216796875, 85.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [169.3397216796875, 82.80572509765625, 225.2597198486328, 83.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 82.80670166015625, 225.74072265625, 85.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.73971557617188, 82.80572509765625, 285.49969482421875, 83.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 82.80670166015625, 285.979736328125, 85.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.979736328125, 82.80572509765625, 328.459716796875, 83.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 82.80670166015625, 328.93975830078125, 85.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.939697265625, 82.80572509765625, 351.3807373046875, 83.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [351.8597412109375, 82.80572509765625, 540.8597412109375, 83.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 82.80670166015625, 541.3397216796875, 85.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [541.3397216796875, 82.80572509765625, 571.939697265625, 83.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 82.80670166015625, 572.4207763671875, 85.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 85.68572998046875, 15.379720687866211, 111.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 85.68572998046875, 169.3397216796875, 111.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 85.68572998046875, 225.74072265625, 111.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 85.68572998046875, 285.979736328125, 111.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 85.68572998046875, 328.93975830078125, 111.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 85.68572998046875, 541.3397216796875, 111.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 85.68572998046875, 572.4207763671875, 111.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 111.0067138671875, 15.379720687866211, 113.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 111.0067138671875, 169.3397216796875, 113.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [169.3397216796875, 111.00677490234375, 225.2597198486328, 111.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 111.0067138671875, 225.74072265625, 113.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.73971557617188, 111.00677490234375, 285.49969482421875, 111.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 111.0067138671875, 285.979736328125, 113.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.979736328125, 111.00677490234375, 328.459716796875, 111.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 111.0067138671875, 328.93975830078125, 113.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.939697265625, 111.00677490234375, 351.3807373046875, 111.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [351.37969970703125, 111.00677490234375, 351.8597412109375, 111.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [351.8597412109375, 111.00677490234375, 540.8597412109375, 111.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 111.0067138671875, 541.3397216796875, 113.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [541.3397216796875, 111.00677490234375, 571.939697265625, 111.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 111.0067138671875, 572.4207763671875, 113.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 113.88671875, 15.379720687866211, 139.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 113.88671875, 169.3397216796875, 139.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 113.88671875, 225.74072265625, 139.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 113.88671875, 285.979736328125, 139.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 113.88671875, 328.93975830078125, 139.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 113.88671875, 541.3397216796875, 139.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 113.88671875, 572.4207763671875, 139.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 139.20672607421875, 15.379720687866211, 142.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 139.20672607421875, 169.3397216796875, 142.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [169.3397216796875, 139.20672607421875, 225.2597198486328, 139.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 139.20672607421875, 225.74072265625, 142.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [225.73971557617188, 139.20672607421875, 285.49969482421875, 139.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 139.20672607421875, 285.979736328125, 142.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.979736328125, 139.20672607421875, 328.459716796875, 139.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 139.20672607421875, 328.93975830078125, 142.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [328.939697265625, 139.20672607421875, 351.3807373046875, 139.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [351.8597412109375, 139.20672607421875, 540.8597412109375, 139.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 139.20672607421875, 541.3397216796875, 142.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [541.3397216796875, 139.20672607421875, 571.939697265625, 139.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 139.20672607421875, 572.4207763671875, 142.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 142.08673095703125, 15.379720687866211, 167.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 142.08673095703125, 169.3397216796875, 167.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 142.08673095703125, 225.74072265625, 167.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 142.08673095703125, 285.979736328125, 167.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 142.08673095703125, 328.93975830078125, 167.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 142.08673095703125, 541.3397216796875, 167.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 142.08673095703125, 572.4207763671875, 167.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 167.40673828125, 15.379720687866211, 170.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 167.40673828125, 169.3397216796875, 170.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [169.3397216796875, 167.40570068359375, 225.2597198486328, 167.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 167.40673828125, 225.74072265625, 170.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [225.73971557617188, 167.40570068359375, 285.49969482421875, 167.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 167.40673828125, 285.979736328125, 170.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [285.979736328125, 167.40570068359375, 328.459716796875, 167.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 167.40673828125, 328.93975830078125, 170.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [328.939697265625, 167.40570068359375, 351.3807373046875, 167.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [351.8597412109375, 167.40570068359375, 540.8597412109375, 167.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 167.40673828125, 541.3397216796875, 170.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [541.3397216796875, 167.40570068359375, 571.939697265625, 167.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 167.40673828125, 572.4207763671875, 170.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 170.2857666015625, 15.379720687866211, 195.60675048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 170.2857666015625, 169.3397216796875, 195.60675048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 170.2857666015625, 225.74072265625, 195.60675048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 170.2857666015625, 285.979736328125, 195.60675048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 170.2857666015625, 328.93975830078125, 195.60675048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 170.2857666015625, 541.3397216796875, 195.60675048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 170.2857666015625, 572.4207763671875, 195.60675048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 195.60675048828125, 15.379720687866211, 198.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 195.60675048828125, 169.3397216796875, 198.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [169.3397216796875, 195.60675048828125, 225.2597198486328, 196.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 195.60675048828125, 225.74072265625, 198.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [225.73971557617188, 195.60675048828125, 285.49969482421875, 196.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 195.60675048828125, 285.979736328125, 198.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [285.979736328125, 195.60675048828125, 328.459716796875, 196.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 195.60675048828125, 328.93975830078125, 198.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [328.939697265625, 195.60675048828125, 351.3807373046875, 196.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [351.8597412109375, 195.60675048828125, 540.8597412109375, 196.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 195.60675048828125, 541.3397216796875, 198.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [541.3397216796875, 195.60675048828125, 571.939697265625, 196.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 195.60675048828125, 572.4207763671875, 198.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 198.48675537109375, 15.379720687866211, 223.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 198.48675537109375, 169.3397216796875, 223.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 198.48675537109375, 225.74072265625, 223.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 198.48675537109375, 285.979736328125, 223.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 198.48675537109375, 328.93975830078125, 223.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 198.48675537109375, 541.3397216796875, 223.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 198.48675537109375, 572.4207763671875, 223.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 223.80670166015625, 15.379720687866211, 226.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 223.80670166015625, 169.3397216796875, 226.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [169.3397216796875, 223.8067626953125, 225.2597198486328, 224.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 223.80670166015625, 225.74072265625, 226.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.73971557617188, 223.8067626953125, 285.49969482421875, 224.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 223.80670166015625, 285.979736328125, 226.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.979736328125, 223.8067626953125, 328.459716796875, 224.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 223.80670166015625, 328.93975830078125, 226.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.939697265625, 223.8067626953125, 351.3807373046875, 224.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [351.8597412109375, 223.8067626953125, 540.8597412109375, 224.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 223.80670166015625, 541.3397216796875, 226.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [541.3397216796875, 223.8067626953125, 571.939697265625, 224.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 223.80670166015625, 572.4207763671875, 226.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 226.68670654296875, 15.379720687866211, 252.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 226.68670654296875, 169.3397216796875, 252.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 226.68670654296875, 225.74072265625, 252.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 226.68670654296875, 285.979736328125, 252.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 226.68670654296875, 328.93975830078125, 252.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 226.68670654296875, 541.3397216796875, 252.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 226.68670654296875, 572.4207763671875, 252.0067138671875]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 252.0067138671875, 15.379720687866211, 254.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 252.0067138671875, 169.3397216796875, 254.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [169.3397216796875, 252.0057373046875, 225.2597198486328, 252.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 252.0067138671875, 225.74072265625, 254.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.73971557617188, 252.0057373046875, 285.49969482421875, 252.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 252.0067138671875, 285.979736328125, 254.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.979736328125, 252.0057373046875, 328.459716796875, 252.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 252.0067138671875, 328.93975830078125, 254.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.939697265625, 252.0057373046875, 351.3807373046875, 252.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [351.37969970703125, 252.0057373046875, 351.8597412109375, 252.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [351.8597412109375, 252.0057373046875, 540.8597412109375, 252.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 252.0067138671875, 541.3397216796875, 254.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [541.3397216796875, 252.0057373046875, 571.939697265625, 252.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 252.0067138671875, 572.4207763671875, 254.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 254.8857421875, 15.379720687866211, 280.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 254.8857421875, 169.3397216796875, 280.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 254.8857421875, 225.74072265625, 280.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 254.8857421875, 285.979736328125, 280.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 254.8857421875, 328.93975830078125, 280.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 254.8857421875, 541.3397216796875, 280.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 254.8857421875, 572.4207763671875, 280.20672607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 280.20672607421875, 15.379720687866211, 283.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 280.20672607421875, 169.3397216796875, 283.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [169.3397216796875, 280.20672607421875, 225.2597198486328, 280.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 280.20672607421875, 225.74072265625, 283.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [225.73971557617188, 280.20672607421875, 285.49969482421875, 280.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 280.20672607421875, 285.979736328125, 283.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.979736328125, 280.20672607421875, 328.459716796875, 280.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 280.20672607421875, 328.93975830078125, 283.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [328.939697265625, 280.20672607421875, 351.3807373046875, 280.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [343.1330261230469, 280.20672607421875, 540.84814453125, 280.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 280.20672607421875, 541.3397216796875, 283.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [541.3397216796875, 280.20672607421875, 571.939697265625, 280.68670654296875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 280.20672607421875, 572.4207763671875, 283.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 283.08673095703125, 15.379720687866211, 308.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 283.08673095703125, 169.3397216796875, 308.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 283.08673095703125, 225.74072265625, 308.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 283.08673095703125, 285.979736328125, 308.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 283.08673095703125, 328.93975830078125, 308.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 283.08673095703125, 541.3397216796875, 308.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 283.08673095703125, 572.4207763671875, 308.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 308.40673828125, 15.379720687866211, 311.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 308.40673828125, 169.3397216796875, 311.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [169.3397216796875, 308.40673828125, 225.2597198486328, 308.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 308.40673828125, 225.74072265625, 311.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [225.73971557617188, 308.40673828125, 285.49969482421875, 308.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 308.40673828125, 285.979736328125, 311.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [285.979736328125, 308.40673828125, 328.459716796875, 308.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 308.40673828125, 328.93975830078125, 311.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [328.939697265625, 308.40673828125, 351.3807373046875, 308.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [348.68902587890625, 308.40673828125, 540.8555297851562, 308.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 308.40673828125, 541.3397216796875, 311.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [541.3397216796875, 308.40673828125, 571.939697265625, 308.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 308.40673828125, 572.4207763671875, 311.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 311.2867431640625, 15.379720687866211, 336.60675048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 311.2867431640625, 169.3397216796875, 336.60675048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 311.2867431640625, 225.74072265625, 336.60675048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 311.37982177734375, 285.979736328125, 346.12957763671875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 311.2867431640625, 328.93975830078125, 336.60675048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 311.2867431640625, 541.3397216796875, 336.60675048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 311.2867431640625, 572.4207763671875, 336.60675048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 336.60675048828125, 15.379720687866211, 339.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 336.60675048828125, 169.3397216796875, 339.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [169.3397216796875, 336.605712890625, 225.2597198486328, 337.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 336.60675048828125, 225.74072265625, 339.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [225.73971557617188, 336.605712890625, 285.49969482421875, 337.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 338.6455078125, 285.979736328125, 365.01904296875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.979736328125, 336.605712890625, 328.459716796875, 337.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 336.60675048828125, 328.93975830078125, 339.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [328.939697265625, 336.605712890625, 351.3807373046875, 337.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [351.8597412109375, 336.605712890625, 540.8597412109375, 337.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 336.60675048828125, 541.3397216796875, 339.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [541.3397216796875, 336.605712890625, 571.939697265625, 337.08673095703125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 336.60675048828125, 572.4207763671875, 339.48675537109375]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 339.48675537109375, 15.379720687866211, 364.9267272949219]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 339.48675537109375, 169.3397216796875, 364.9267272949219]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 339.48675537109375, 225.74072265625, 364.9267272949219]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 339.48675537109375, 328.93975830078125, 364.9267272949219]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 339.48675537109375, 541.3397216796875, 364.9267272949219]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 339.48675537109375, 572.4207763671875, 364.9267272949219]}, {\"kind\": \"rectangle\", \"coordinates\": [15.379720687866211, 365.41265869140625, 169.09971618652344, 397.2703857421875]}, {\"kind\": \"rectangle\", \"coordinates\": [20.899721145629883, 367.8067321777344, 166.69972229003906, 380.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [169.09971618652344, 367.1139831542969, 351.37969970703125, 397.2834167480469]}, {\"kind\": \"rectangle\", \"coordinates\": [174.85972595214844, 364.91448974609375, 348.979736328125, 386.3997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [348.4720764160156, 365.406005859375, 571.9364624023438, 396.8212890625]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 364.9267272949219, 15.379720687866211, 367.8067321777344]}, {\"kind\": \"rectangle\", \"coordinates\": [15.379720687866211, 364.9267272949219, 168.8607177734375, 365.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [15.379720687866211, 365.40673828125, 168.85971069335938, 367.8067321777344]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 365.40673828125, 169.09872436523438, 367.8067321777344]}, {\"kind\": \"rectangle\", \"coordinates\": [169.09971618652344, 365.40673828125, 169.3397216796875, 367.8067321777344]}, {\"kind\": \"rectangle\", \"coordinates\": [168.85972595214844, 364.9267272949219, 169.3397216796875, 365.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [169.3397216796875, 365.40673828125, 169.81971740722656, 367.8067321777344]}, {\"kind\": \"rectangle\", \"coordinates\": [169.3397216796875, 364.9267272949219, 169.81971740722656, 365.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [169.81971740722656, 364.9267272949219, 225.2597198486328, 365.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [169.81971740722656, 365.40673828125, 225.2597198486328, 367.8067321777344]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 365.40673828125, 225.74072265625, 367.8067321777344]}, {\"kind\": \"rectangle\", \"coordinates\": [225.2597198486328, 364.9267272949219, 225.74072265625, 365.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [225.73971557617188, 364.9267272949219, 285.49969482421875, 365.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [225.73971557617188, 365.40673828125, 285.49969482421875, 367.8067321777344]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 364.9267272949219, 285.979736328125, 365.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.97991943359375, 364.9267272949219, 328.45989990234375, 365.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [280.9703369140625, 365.40673828125, 328.430419921875, 367.8067321777344]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 365.40673828125, 328.93975830078125, 367.8067321777344]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 364.9267272949219, 328.93975830078125, 365.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [328.939697265625, 364.9267272949219, 351.3807373046875, 365.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [351.8597412109375, 364.9267272949219, 540.8597412109375, 365.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [540.8597412109375, 364.9267272949219, 541.3397216796875, 365.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [541.3397216796875, 364.9267272949219, 571.939697265625, 365.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 364.9267272949219, 572.4207763671875, 367.8067321777344]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 361.28802490234375, 15.379720687866211, 396.43035888671875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 367.8067321777344, 572.4207763671875, 396.4867248535156]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 396.4867248535156, 15.379720687866211, 399.3667297363281]}, {\"kind\": \"rectangle\", \"coordinates\": [15.379720687866211, 397.4867248535156, 169.09971618652344, 397.96673583984375]}, {\"kind\": \"rectangle\", \"coordinates\": [169.57972717285156, 397.4867248535156, 285.499755859375, 397.96673583984375]}, {\"kind\": \"rectangle\", \"coordinates\": [285.979736328125, 397.4867248535156, 351.37969970703125, 397.96673583984375]}, {\"kind\": \"rectangle\", \"coordinates\": [351.8597412109375, 397.4867248535156, 571.9397583007812, 397.96673583984375]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 396.4867248535156, 572.4207763671875, 399.3667297363281]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 399.36773681640625, 15.379720687866211, 590.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 397.45965576171875, 285.979736328125, 594.7251586914062]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 399.36773681640625, 572.4207763671875, 590.40673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [464.0596923828125, 591.190185546875, 571.939697265625, 610.810546875]}, {\"kind\": \"rectangle\", \"coordinates\": [464.60003662109375, 591.2857666015625, 569.8873291015625, 605.0867309570312]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 590.40673828125, 15.379720687866211, 593.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 590.40673828125, 285.979736328125, 593.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [285.979736328125, 590.40576171875, 306.25970458984375, 590.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [306.25970458984375, 590.8877563476562, 306.74072265625, 593.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [306.25970458984375, 590.40576171875, 306.74072265625, 590.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [306.73974609375, 590.40576171875, 328.459716796875, 590.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 590.8877563476562, 328.93975830078125, 593.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 590.40576171875, 328.93975830078125, 590.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [328.939697265625, 590.40576171875, 351.13970947265625, 590.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [351.13970947265625, 590.8877563476562, 351.6197509765625, 593.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [351.13970947265625, 590.40576171875, 351.6197509765625, 590.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [351.6197509765625, 590.40576171875, 352.1007080078125, 590.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [352.0997314453125, 590.40576171875, 373.5787353515625, 590.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [373.5797119140625, 590.8877563476562, 374.06072998046875, 593.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [373.5797119140625, 590.40576171875, 374.06072998046875, 590.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [374.0596923828125, 590.40576171875, 396.01971435546875, 590.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [396.01971435546875, 590.8877563476562, 396.499755859375, 593.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [396.01971435546875, 590.40576171875, 396.499755859375, 590.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [396.49969482421875, 590.40576171875, 418.459716796875, 590.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [418.459716796875, 590.8877563476562, 418.93975830078125, 593.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [418.459716796875, 590.40576171875, 418.93975830078125, 590.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [418.939697265625, 590.40576171875, 440.89971923828125, 590.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [440.89971923828125, 590.8877563476562, 441.3807373046875, 593.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [440.89971923828125, 590.40576171875, 441.3807373046875, 590.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [441.37969970703125, 590.40576171875, 463.459716796875, 590.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [463.459716796875, 590.8877563476562, 463.93975830078125, 593.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [463.459716796875, 590.40576171875, 463.93975830078125, 590.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [463.939697265625, 590.40576171875, 571.939697265625, 590.88671875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 590.40673828125, 572.4207763671875, 593.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 593.2867431640625, 15.379720687866211, 610.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 593.2867431640625, 285.979736328125, 610.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [306.25970458984375, 593.2867431640625, 306.74072265625, 610.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 593.2867431640625, 328.93975830078125, 610.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [351.13970947265625, 593.2867431640625, 351.6197509765625, 610.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [373.5797119140625, 593.2867431640625, 374.06072998046875, 610.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [396.01971435546875, 593.2867431640625, 396.499755859375, 610.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [418.459716796875, 593.2867431640625, 418.93975830078125, 610.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [440.89971923828125, 593.2867431640625, 441.3807373046875, 610.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [463.459716796875, 593.2867431640625, 463.93975830078125, 610.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 593.2867431640625, 572.4207763671875, 610.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 610.8067626953125, 15.379720687866211, 613.686767578125]}, {\"kind\": \"rectangle\", \"coordinates\": [15.379720687866211, 610.8067626953125, 169.09971618652344, 611.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [169.09971618652344, 610.8067626953125, 169.58071899414062, 611.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [169.57972717285156, 610.8067626953125, 285.499755859375, 611.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 610.8067626953125, 285.979736328125, 613.686767578125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.979736328125, 610.8067626953125, 306.25970458984375, 611.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [306.25970458984375, 610.8067626953125, 306.74072265625, 611.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [306.73974609375, 610.8067626953125, 328.459716796875, 611.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [328.459716796875, 610.8067626953125, 328.93975830078125, 611.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [328.939697265625, 610.8067626953125, 351.13970947265625, 611.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [351.13970947265625, 610.8067626953125, 351.6197509765625, 611.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [351.6197509765625, 610.8067626953125, 373.5797119140625, 611.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [373.5797119140625, 610.8067626953125, 374.06072998046875, 611.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [374.0596923828125, 610.8067626953125, 396.01971435546875, 611.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [396.01971435546875, 610.8067626953125, 396.499755859375, 611.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [396.49969482421875, 610.8067626953125, 418.459716796875, 611.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [418.459716796875, 610.8067626953125, 418.93975830078125, 611.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [418.939697265625, 610.8067626953125, 440.89971923828125, 611.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [440.89971923828125, 610.8067626953125, 441.3807373046875, 611.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [441.37969970703125, 610.8067626953125, 463.459716796875, 611.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [463.459716796875, 610.8067626953125, 463.93975830078125, 611.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [463.939697265625, 610.8067626953125, 571.939697265625, 611.2867431640625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 610.8067626953125, 572.4207763671875, 613.686767578125]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 613.686767578125, 15.379720687866211, 799.3267211914062]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 799.3267211914062, 15.379720687866211, 799.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [14.899721145629883, 799.3267211914062, 15.379720687866211, 799.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [15.379720687866211, 799.3267211914062, 285.500732421875, 799.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 613.686767578125, 285.979736328125, 799.3267211914062]}, {\"kind\": \"rectangle\", \"coordinates\": [285.49969482421875, 799.3267211914062, 285.979736328125, 799.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.979736328125, 799.3267211914062, 571.939697265625, 799.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 613.686767578125, 572.4207763671875, 799.3267211914062]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 799.3267211914062, 572.4207763671875, 799.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [571.9397583007812, 799.3267211914062, 572.4207763671875, 799.8067626953125]}, {\"kind\": \"rectangle\", \"coordinates\": [286.87298583984375, 83.73797607421875, 327.74798583984375, 110.00799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [287.0539855957031, 112.50299072265625, 327.92999267578125, 138.77197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [286.5090026855469, 140.64801025390625, 327.385009765625, 166.9169921875]}, {\"kind\": \"rectangle\", \"coordinates\": [287.5270080566406, 168.501953125, 328.40301513671875, 194.77197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [287.0539855957031, 196.50299072265625, 327.92999267578125, 222.77197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [287.0539855957031, 224.50299072265625, 327.92999267578125, 250.77197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [287.0539855957031, 253.50299072265625, 327.92999267578125, 279.77197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [287.0539855957031, 281.50299072265625, 327.92999267578125, 307.77197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [287.0539855957031, 309.50299072265625, 327.92999267578125, 335.77197265625]}, {\"kind\": \"rectangle\", \"coordinates\": [287.01800537109375, 336.8659973144531, 327.89300537109375, 363.135986328125]}]}"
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
    "input_tokens": 88258,
    "output_tokens": 68,
    "total_tokens": 88326,
    "provider_total_tokens": 88326,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 63607,
    "cache_write_input_tokens": 24650
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2870912949983904
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لدي كافة البيانات. دعني أفحص النموذج الرسمي الأصلي (application.pdf):"
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_6GZYXb6dkJu8gmkYpVPFi7",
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
        "inputTokens": 24650,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 63607,
    "cacheReadInputTokens": 63607,
    "cacheWriteInputTokenCount": 24650,
    "cacheWriteInputTokens": 24650,
    "inputTokens": 1,
    "outputTokens": 68,
    "serverToolUsage": {},
    "totalTokens": 88326
  },
  "metrics": {
    "latencyMs": 1656
  }
}
```

### Model text, verbatim

الآن لدي كافة البيانات. دعني أفحص النموذج الرسمي الأصلي (application.pdf):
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
        "text": "الآن لدي كافة البيانات. دعني أفحص النموذج الرسمي الأصلي (application.pdf):"
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_6GZYXb6dkJu8gmkYpVPFi7",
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
          "toolUseId": "tooluse_6GZYXb6dkJu8gmkYpVPFi7",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "KW-RESIDENCE-FORM",
                    "title": "نموذج طلب شؤون الإقامة",
                    "url": "https://www.moi.gov.kw/main/content/docs/residence/residence.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-08T17:03:52.807543+00:00",
                    "sha256": "9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 2,
                    "page_line_counts": [
                      52,
                      16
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
    "input_tokens": 88521,
    "output_tokens": 85,
    "total_tokens": 88606,
    "provider_total_tokens": 88606,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 88257,
    "cache_write_input_tokens": 263
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.058869680000498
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
              "location": "source",
              "identifier": "KW-RESIDENCE-FORM",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_vm9fvc2QLnQUEFDLuAnI4w",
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
        "inputTokens": 263,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 88257,
    "cacheReadInputTokens": 88257,
    "cacheWriteInputTokenCount": 263,
    "cacheWriteInputTokens": 263,
    "inputTokens": 1,
    "outputTokens": 85,
    "serverToolUsage": {},
    "totalTokens": 88606
  },
  "metrics": {
    "latencyMs": 1160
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
            "location": "source",
            "identifier": "KW-RESIDENCE-FORM",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_vm9fvc2QLnQUEFDLuAnI4w",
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
          "toolUseId": "tooluse_vm9fvc2QLnQUEFDLuAnI4w",
          "content": [
            {
              "json": {
                "page_count": 2,
                "page": 1,
                "content": "{\"page_count\": 2, \"page\": 1, \"width\": 595.3200073242188, \"height\": 841.9199829101562, \"widgets\": [{\"key\": \"1:1\", \"name\": \"Button4\", \"type\": \"Button\", \"value\": \"\", \"rect\": [19.396900177001953, 0.0, 130.6699981689453, 159.41900634765625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:2\", \"name\": \"Clear\", \"type\": \"Button\", \"value\": \"\", \"rect\": [152.41900634765625, 4.54595947265625, 456.2380065917969, 24.54595947265625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:3\", \"name\": \"--- اختار اسم المحافظه ---\", \"type\": \"ComboBox\", \"value\": \"--- إختر اسم المحافظه ---\", \"rect\": [153.89100646972656, 27.64398193359375, 394.21600341796875, 47.22601318359375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر اسم المحافظه ---\", \"العاصمة\", \"حولي\", \"الفروانية\", \"مبارك الكبير\", \"الأحمدي\", \"الجهراء\"], \"editable_choice\": false}, {\"key\": \"1:4\", \"name\": \"Button41111\", \"type\": \"Button\", \"value\": \"\", \"rect\": [198.48899841308594, 45.9639892578125, 228.24400329589844, 76.93096923828125], \"max_length\": 0, \"read_only\": true, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:5\", \"name\": \"Button411\", \"type\": \"Button\", \"value\": \"\", \"rect\": [279.3890075683594, 45.34600830078125, 309.1449890136719, 76.31298828125], \"max_length\": 0, \"read_only\": true, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:6\", \"name\": \"Group1\", \"type\": \"RadioButton\", \"value\": \"Off\", \"rect\": [164.35499572753906, 52.18798828125, 182.35499572753906, 70.04595947265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\"\", \"\", \"\"], \"editable_choice\": false}, {\"key\": \"1:7\", \"name\": \"Group1\", \"type\": \"RadioButton\", \"value\": \"Off\", \"rect\": [245.6739959716797, 52.18798828125, 263.67401123046875, 70.04595947265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\"\", \"\", \"\"], \"editable_choice\": false}, {\"key\": \"1:8\", \"name\": \"Group1\", \"type\": \"RadioButton\", \"value\": \"Off\", \"rect\": [327.572998046875, 52.10101318359375, 345.572998046875, 70.10101318359375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"\", \"\", \"\"], \"editable_choice\": false}, {\"key\": \"1:9\", \"name\": \"Button4111\", \"type\": \"Button\", \"value\": \"\", \"rect\": [360.9070129394531, 46.58099365234375, 390.6619873046875, 77.5479736328125], \"max_length\": 0, \"read_only\": true, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:10\", \"name\": \"11234\", \"type\": \"Button\", \"value\": \"\", \"rect\": [409.6940002441406, 55.844970703125, 439.45001220703125, 86.81097412109375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:11\", \"name\": \"EntrType\", \"type\": \"ComboBox\", \"value\": \"  --- إختر النوع ---\", \"rect\": [316.42999267578125, 75.7760009765625, 394.0780029296875, 94.52398681640625], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر النوع ---\", \" عمالة منزلية\", \" عمل أهلي\", \" عمل بالحكومة\", \" إلتحاق بعائل\", \" للعلاج\", \" للدراسة\", \" للسياحة\", \" للمرور\", \" زيارة عائلية\", \" زيارة تجارية\", \" زياره حكومية\", \" زيارة لعقود حكومية\", \" زيارة لسفارة\", \" سمة عودة\", \" سمة عودة عدة سفرات\", \" عودة عدة سفرات لسائق\", \" نشاط تجاري\", \" سائقي مركبات نقل\"], \"editable_choice\": false}, {\"key\": \"1:12\", \"name\": \"restype\", \"type\": \"ComboBox\", \"value\": \"  --- إختر النوع ---\", \"rect\": [235.56900024414062, 75.8079833984375, 313.7829895019531, 94.5169677734375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر النوع ---\", \" 1 إشعار مغادرة\", \" 14 مؤقتة\", \" 17 حكومة\", \" 18 عمل أهلي\", \" 19 شريك\", \" 20 عمالة منزلية\", \" 22 إلتحاق بعائل\", \" 23 دراسة\", \" 24 كفيل نفسه\"], \"editable_choice\": false}, {\"key\": \"1:13\", \"name\": \"Absance\", \"type\": \"ComboBox\", \"value\": \"  --- إختر النوع ---\", \"rect\": [154.16000366210938, 75.77996826171875, 232.70199584960938, 94.48895263671875], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر النوع ---\", \" للدراسة\", \" للعلاج\", \" مرافق رب عمل\", \" حالات أخرى\"], \"editable_choice\": false}, {\"key\": \"1:14\", \"name\": \"Dropdown1\", \"type\": \"ComboBox\", \"value\": \"  --- إختر نوع الإجراء ---\", \"rect\": [154.09300231933594, 96.8079833984375, 394.1780090332031, 115.18896484375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر نوع الإجراء ---\", \"إصدار\", \"إضافة\", \"إلغاء\", \"تجديد\", \"تعديل بيانات\", \"حذف\", \"نقل كفالة\", \"نقل معلومات\"], \"editable_choice\": false}, {\"key\": \"1:15\", \"name\": \"Button4\", \"type\": \"Button\", \"value\": \"\", \"rect\": [20.291000366210938, 139.41900634765625, 131.56399536132812, 298.8380126953125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:16\", \"name\": \"Button412\", \"type\": \"Button\", \"value\": \"\", \"rect\": [262.7149963378906, 140.45001220703125, 373.9880065917969, 159.06597900390625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:17\", \"name\": \"CID\", \"type\": \"Text\", \"value\": \"\", \"rect\": [285.8330078125, 163.35595703125, 456.4840087890625, 181.72796630859375], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:18\", \"name\": \"DOB\", \"type\": \"Text\", \"value\": \"\", \"rect\": [134.0019989013672, 163.35595703125, 220.58200073242188, 181.71600341796875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:19\", \"name\": \"Ref\", \"type\": \"Text\", \"value\": \"\", \"rect\": [379.114990234375, 183.843994140625, 456.5820007324219, 201.60498046875], \"max_length\": 9, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:20\", \"name\": \"Sex1\", \"type\": \"ComboBox\", \"value\": \"--- إختر ---\", \"rect\": [285.8179931640625, 183.68701171875, 341.093994140625, 201.447998046875], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر ---\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"1:21\", \"name\": \"Place\", \"type\": \"Text\", \"value\": \"\", \"rect\": [134.0590057373047, 183.677978515625, 220.61500549316406, 201.46600341796875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:22\", \"name\": \"Arabic name\", \"type\": \"Text\", \"value\": \"\", \"rect\": [133.8939971923828, 203.54498291015625, 456.50201416015625, 221.98297119140625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:23\", \"name\": \"Full Name\", \"type\": \"Text\", \"value\": \"\", \"rect\": [220.41700744628906, 224.1319580078125, 570.468994140625, 242.48199462890625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:24\", \"name\": \"Pass No\", \"type\": \"Text\", \"value\": \"\", \"rect\": [333.61199951171875, 244.072998046875, 456.5459899902344, 260.85198974609375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:25\", \"name\": \"Pass Type\", \"type\": \"Text\", \"value\": \"\", \"rect\": [134.07200622558594, 244.0780029296875, 284.15899658203125, 261.29296875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:26\", \"name\": \"Issue date\", \"type\": \"Text\", \"value\": \"\", \"rect\": [378.3599853515625, 262.8189697265625, 456.39300537109375, 281.2130126953125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:27\", \"name\": \"Exp date\", \"type\": \"Text\", \"value\": \"\", \"rect\": [134.0070037841797, 263.45599365234375, 283.9849853515625, 281.761962890625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:28\", \"name\": \"Occupation1\", \"type\": \"Text\", \"value\": \"\", \"rect\": [134.50999450683594, 283.74700927734375, 228.76400756835938, 300.8380126953125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:29\", \"name\": \"Relation\", \"type\": \"ComboBox\", \"value\": \"--- إختر/ أدخل العلاقة ---\", \"rect\": [257.0190124511719, 283.41900634765625, 363.27398681640625, 300.80096435546875], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر/ أدخل العلاقة ---\", \"إبن إبن إخت الزوجة - 229\", \"إبن إبن الأخ - 201\", \"إبن إبن الإخت - 165\", \"إبن إبن العم - 239\", \"إبن إبنة أخ الزوجة - 238\", \"إبن إبنة الإخت - 133\", \"إبن إبنة الإخت - 226\", \"إبن إبنة الخالة - 247\", \"إبن أخ الزوجة - 141\", \"إبن إخت الزوج - 175\", \"إبن إخت الزوجة - 139\", \"إبن الأخ - 107\", \"إبن الأخ من الأم - 217\", \"إبن الأخت - 109\", \"إبن الإخت من الأم - 210\", \"إبن الخال - 111\", \"إبن الخالة - 129\", \"إبن الزوج - 168\", \"إبن الزوجة - 136\", \"إبن الزوجة الثانية - 203\", \"إبن العم - 116\", \"إبن العمة - 118\", \"إبن بنت أخ الوالد - 219\", \"إبن بنت أخ الوالدة - 223\", \"إبن بنت إخت الزوجة - 177\", \"إبن بنت الأخ - 172\", \"إبن بنت الزوجة - 237\", \"إبن خال الزوجة - 204\", \"إبن خالة الزوجة - 143\", \"إبن زوج إخت الزوجة - 191\", \"إبن زوج إخت الزوجة - 195\", \"إبن شقيق الزوج - 225\", \"إبنة إبن الأخ - 180\", \"إبنة إبنة أخ الزوجة - 242\", \"إبنة إبنة الإخت - 158\", \"إبنة إبنة الزوج - 213\", \"إبنة إبنة عم الزوجة - 207\", \"إبنة أخ الزوجة - 142\", \"إبنة إخت الزوجة - 140\", \"إبنة الأخ - 108\", \"إبنة الأخت - 110\", \"إبنة الحفيد - 215\", \"إبنة الخال - 112\", \"إبنة الخالة - 130\", \"إبنة الزوج - 214\", \"إبنة الزوجة - 150\", \"إبنة العم - 117\", \"إبنة العمة - 119\", \"إبنة خال الزوجة - 206\", \"إبنة خالة الزوجة - 144\", \"إبنة زوج الإخت - 230\", \"إبنة شقيق الزوج - 224\", \"أخ الزوجة من الأم - 167\", \"أخ زوج الإخت - 193\", \"إخت الزوجة من الأم - 179\", \"أرملة الأب - 121\", \"الإبن - 102\", \"الإبنة - 103\", \"الأخ (الشقيق) - 3\", \"الأخ (شقيق من الأم) - 6\", \"الأخ(شقيق من الأب) - 8\", \"الإخت (الشقيقة) - 4\", \"الإخت (شقيقة من الأم) - 7\", \"الإخت(شقيقة من الأب) - 9\", \"الجد - 104\", \"الجدة - 105\", \"الحفيد - 106\", \"الخال - 10\", \"الخالة - 12\", \"الخالة من الأم - 186\", \"الزوج - 101\", \"الزوجة - 100\", \"الزوجة الثانية - 202\", \"العم - 11\", \"العمة - 13\", \"الوالد (الأب) - 1\", \"الوالدة (الأم) - 2\", \"أم الزوج - 148\", \"أم زوج الإبنة - 194\", \"أم زوجة الإبن - 154\", \"بنت إبن إخت الزوجة - 228\", \"بنت إبن الإخت - 218\", \"بنت إبن العم - 241\", \"بنت إبنة الأخ - 232\", \"بنت إخت الزوج - 208\", \"بنت الأخ من الأم - 178\", \"بنت الإخت من الأم - 197\", \"بنت الزوج - 155\", \"بنت بنت إخت الزوجة - 235\", \"بنت بنت الخال - 199\", \"بنت بنت العم - 188\", \"بنت بنت العمة - 209\", \"بنت بنت خالة الزوجة - 211\", \"بنت خالة الزوج - 216\", \"بنت زوجة الأخ - 200\", \"بنت عم الزوجة - 189\", \"بنت عمة الزوجة - 184\", \"جد الزوجة - 169\", \"جدة الزوجة - 174\", \"حفيد الزوجة - 181\", \"حفيدة الزوجة - 153\", \"خال الزوجة - 134\", \"خالة الزوج - 231\", \"خالة الزوجة - 135\", \"رجل دين - 249\", \"زوج إبن إخت الزوجة - 205\", \"زوج إبن الخالة - 176\", \"زوج إبنة أخ الزوجة - 240\", \"زوج إبنة الإخت - 132\", \"زوج إبنة الخال - 163\", \"زوج إبنة الخالة - 171\", \"زوج إبنة الزوجة - 244\", \"زوج إبنة العم - 161\", \"زوج إخت الزوج - 212\", \"زوج إخت الزوجة - 131\", \"زوج الإبنة - 113\", \"زوج الأخت - 14\", \"زوج الإخت من الأم - 182\", \"زوج الأم - 115\", \"زوج الخالة - 234\", \"زوج أم الزوجة - 233\", \"زوج بنت أخ الوالد - 221\", \"زوج بنت أخ الوالدة - 222\", \"زوج بنت إخت الزوجة - 236\", \"زوج بنت الأخ - 173\", \"زوج بنت الإخت من الأم - 196\", \"زوجة إبن إخت الزوجة - 227\", \"زوجة إبن أخو الزوجة - 248\", \"زوجة إبن الأخ - 164\", \"زوجة إبن الإخت - 157\", \"زوجة إبن الخال - 162\", \"زوجة إبن الزوج - 187\", \"زوجة إبن الزوجة - 185\", \"زوجة إبن العم - 160\", \"زوجة أخ الزوج - 190\", \"زوجة أخ الزوجة - 159\", \"زوجة الأب - 120\", \"زوجة الإبن - 114\", \"زوجة الأخ - 128\", \"زوجة الأخ من الأم - 183\", \"زوجة الأخ من الأم - 192\", \"زوجة الخال - 137\", \"زوجة العم - 156\", \"زوجة الوالد - 145\", \"زوجة شقيق الزوج - 220\", \"زوجة عم الزوجة - 245\", \"زوجة والد الزوجة - 166\", \"شقيق الزوج - 152\", \"شقيق الزوجة - 124\", \"شقيقة الزوج - 151\", \"شقيقة الزوجة - 125\", \"صديق - 122\", \"عامل منزلي - 138\", \"عم الزوجة - 246\", \"عمة الزوج - 170\", \"عمة الزوجة - 243\", \"غير محددة - 123\", \"والد الزوج - 149\", \"والد الزوجة - 126\", \"والد زوجة الأخ - 198\", \"والد زوجة الوالد - 147\", \"والدة الزوجة - 127\", \"والدة زوجة الوالد - 146\", \"ولي الأمر - 5\"], \"editable_choice\": true}, {\"key\": \"1:30\", \"name\": \"Button4123\", \"type\": \"Button\", \"value\": \"\", \"rect\": [256.5400085449219, 304.10400390625, 367.81298828125, 322.718994140625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:31\", \"name\": \"Nationality\", \"type\": \"ComboBox\", \"value\": \" --- إختر/ أدخل الجنسية ---\", \"rect\": [415.87701416015625, 283.29998779296875, 522.197021484375, 300.886962890625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" --- إختر/ أدخل الجنسية ---\", \" الأرجنتين - 105\", \"أثيوبيا - 192\", \"أذربيجان - 204\", \"أرتيريا - 68\", \"أرمينيا - 196\", \"أسبانيا - 87\", \"إستراليا - 173\", \"إستونيا - 208\", \"أفريقيا الوسطى - 29\", \"أفغانستان - 144\", \"الأراضي الجنوبية الفرنسية-293\", \"الأردن - 6\", \"الأكوادور - 112\", \"ألبانيا - 94\", \"البرازيل - 109\", \"البرتغال - 84\", \"البوسنة والهرسك - 202\", \"الجزائر - 15\", \"الجزر الأمريكية الصغيرة النائية-288\", \"الدانمارك - 72\", \"الدومينيكان - 137\", \"السلفادور - 131\", \"السنغال - 51\", \"السودان - 12\", \"السويد - 89\", \"الشيشان - 229\", \"الصحراء الأسبانية - 58\", \"الصومال - 3\", \"الصين الشعبية - 156\", \"العراق - 8\", \"الفاتيكان - 93\", \"الفليبين - 165\", \"الكاميرون - 28\", \"الكونغو الديمقراطية - 67\", \"ألمانيا - 90\", \"المغرب - 16\", \"المكسيك - 138\", \"المملكة المتحدة - 88\", \"النرويج - 83\", \"النمسا - 91\", \"النيبال - 163\", \"النيجر - 47\", \"الهند - 152\", \"الولايات الماكرونية المتحدة-254\", \"الولايات المتحدة - 143\", \"اليابان - 155\", \"اليمن - 23\", \"اليونان - 92\", \"أندورا - 69\", \"إندونيسيا - 153\", \"أنغولا - 25\", \"أورغواي - 120\", \"أوغندا - 60\", \"أوكرانيا - 197\", \"إيران - 154\", \"إيرلندا - 76\", \"أيسلاندا - 77\", \"إيطاليا - 78\", \"بارغواي - 117 \", \"باكستان - 164\", \"بلجيكا - 70\", \"بلغاريا - 95\", \"بنجلاديش - 145\", \"بنما - 122\", \"بنين - 30\", \"بوتان - 146\", \"بوتسوانا - 26\", \"بورتوريكو - 140\", \"بوركينا فاصو - 63\", \"بوروندي - 27\", \"بوروني - 147\", \"بولندا - 97\", \"بوليفيا - 108\", \"بيتكيرن - 267\", \"بيرو - 118\", \"تايلاند - 170\", \"تايوان - 169\", \"تركيا - 171\", \"ترينداد وتوباغو - 119\", \"تشاد - 56\", \"تشيلي - 110\", \"تنزانيا - 55\", \"توجو - 59\", \"توكيلاو - 270\", \"تونس - 14\", \"جامايكا - 136\", \"جزر الأروبا - 106\", \"جزر الأنتيل الهولندية - 290\", \"جزر الباهاما - 125\", \"جزر العاج - 193\", \"جزر الكاج فردس - 38\", \"جزر المارشال - 256\", \"جزر المالديف - 160\", \"جزر باربادوس  - 107\", \"جزر بيرمودا - 127\", \"جزر تيمور - 166\", \"جزر سيشيل - 52\", \"جزر فالكلاند - 113\", \"جزر فيرجن الأمريكية - 272\", \"جزر فيرجن البريطانية 271\", \"جزر كوراكاو - 121\", \"جزر كوك - 174\", \"جزر مارتينيك - 124\", \"جزر ماريانا الشمالية - 280\", \"جزر موريشيوس - 44\", \"جزيرة الآند - 291\", \"جزيرة بوفية - 285\", \"جزيرة كريسميس - 284\", \"جزيرة مان - 277\", \"جمهورية القمر المتحدة - 65\", \"جمهورية الكونغو - 258\", \"جمهورية بالو - 341\", \"جمهورية جزر الرأس الأخضر-236\", \"جمهورية جزر مارشال - 244\", \"جمهورية شمال قبرص التركية - 259\", \"جمهورية كيريباتي - 245\", \"جمهورية ناورو - 345\", \"جمهورية هنغاريا - 104\", \"جنوب أفريقيا - 57\", \"جواز السلطة الفلسطينية - 251\", \"جورجيا - 213\", \"جورجيا الجنوبية وجزر ساندويتش-289\", \"جيبوتي - 22\", \"جيرسي - 278\", \"داغستان - 227\", \"داهومي - 225\", \"دولة ليبيا - 13\", \"دومينيكا - 294\", \"رواندا - 50\", \"روسيا - 183\", \"روسيا البيضاء - 102 \", \"رومانيا - 98\", \"رينيون - 268\", \"ريونيون - 268\", \"زامبيا - 62\", \"زاميبيا - 64\", \"زائير - 61\", \"زيمبابوي - 49\", \"ساحل العاج - 36\", \"ساموا - 252\", \"سان بيار وميكولون - 266\", \"سان مارينو - 85\", \"سانت بارتليمي - 287\", \"سانت فنسنت وجزر غرينادين-335\", \"سانت كريستوفر ونيفنز - 217\", \"سانت لوسيا - 126\", \"سانت مارتن الفرنسية - 279\", \"سانت هيلانا - 141\", \"ساوتومي وبرنسيب - 346\", \"سفالبارد وجان مايان - 269\", \"سلطنة بروناي دار السلام - 342\", \"سلوفاكيا - 201\", \"سلوفينيا - 198\", \"سنغافوره - 168\", \"سوازيلاند - 54\", \"سوريا - 10\", \"سورينام - 142\", \"سويسرا - 86\", \"سيراليون - 53\", \"سيكيم - 167\", \"سيلان - سيريلانكا - 149\", \"صربيا - 232\", \"طاجيكستان - 210\", \"عفار وعيسى - 24\", \"غابون - 32\", \"غامبيا - 185\", \"غانا - 33\", \"غرب ساموا - 176\", \"غرينادا - 115\", \"غرينلاند - 275\", \"غواتيمالا - 133\", \"غواديلوب - 132\", \"غوام - 274\", \"غويانا - 116\", \"غيانا الفرنسية - 114\", \"غينيا - 34\", \"غينيا الإستوائية - 66\", \"غينيا الجديدة - 239\", \"غينيا بيساو - 35\", \"فانواتو - 228\", \"فرنسا - 74\", \"فلسطين - 4\", \"فلسطيني/العراق - 188\", \"فلسطيني/اليمن - 191\", \"فلسطيني/سوريا - 189\", \"فلسطيني/لبنان - 190\", \"فلسطيني/مصر - 187\", \"فنزويلا - 123\", \"فنلندا - 73\", \"فورموزا - 150\", \"فيتنام - 172\", \"فيجي - 177\", \"فينسنت - 230\", \"قبرص - 71\", \"قيرغيزستان - 207\", \"كازاخستان - 206\", \"كرواتيا - 100\", \"كمبوديا - 148\", \"كندا - 128\", \"كوبا - 130\", \"كوريا - 20\", \"كوريا الديمقراطية - 231\", \"كوستاريكا - 129\", \"كوسوفو - 247\", \"كولومبيا - 111\", \"كينيا - 37\", \"لاتفيا - 101\", \"لاوس - 158\", \"لبنان - 11\", \"لتوانيا - 99\", \"لوكسمبرغ - 79\", \"ليبيريا - 39\", \"ليختنشتاين - 182\", \"ليسوتو - 40\", \"ليكتنزتايس - 80 \", \"مالاوي - 42\", \"مالطا - 81\", \"مالي - 43\", \"ماليزيا - 161\", \"مدغشقر - 41\", \"مصر - 7\", \"مقدونيا - 199\", \"مكاو - 159\", \"منغوليا - 162\", \"موريتانيا - 5\", \"موزامبيق - 45\", \"مولدوفا - 209\", \"موناكو - 82\", \"مونتسيرات - 292\", \"مونتينيغرو - 260\", \"ميانمار - 179\", \"ناميبيا - 46\", \"نايو - 264\", \"نيجيريا - 48\", \"نيكاراغوا - 139\", \"نيوزيلاندا - 175\", \"نيوكاليدونيا - 263\", \"هاييتي - 134\", \"هندوراس - 135\", \"هوت ريفر - 255\", \"هولندا - 75\", \"هونج كونج - 151\", \"يوغسلافيا - 96\"], \"editable_choice\": true}, {\"key\": \"1:32\", \"name\": \"CID-2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [286.1520080566406, 324.41998291015625, 522.3560180664062, 339.68096923828125], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:33\", \"name\": \"Ref-2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [19.09819984436035, 324.427001953125, 135.2469940185547, 339.7979736328125], \"max_length\": 9, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:34\", \"name\": \"Comp Name\", \"type\": \"Text\", \"value\": \"\", \"rect\": [19.114200592041016, 341.9079895019531, 411.7659912109375, 357.093994140625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:35\", \"name\": \"Email\", \"type\": \"Text\", \"value\": \"\", \"rect\": [285.8080139160156, 359.13397216796875, 522.10498046875, 375.3609924316406], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:36\", \"name\": \"CID-building\", \"type\": \"Text\", \"value\": \"\", \"rect\": [19.13409996032715, 359.02099609375, 177.91000366210938, 374.79998779296875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:37\", \"name\": \"Nationality 1\", \"type\": \"ComboBox\", \"value\": \" --- إختر/ أدخل الجنسية ---\", \"rect\": [413.82598876953125, 377.1999816894531, 522.14697265625, 392.93499755859375], \"max_length\": 0, \"read_only\": false, \"choices\": [\" --- إختر/ أدخل الجنسية ---\", \" الأرجنتين - 105\", \"أثيوبيا - 192\", \"أذربيجان - 204\", \"أرتيريا - 68\", \"أرمينيا - 196\", \"أسبانيا - 87\", \"إستراليا - 173\", \"إستونيا - 208\", \"أفريقيا الوسطى - 29\", \"أفغانستان - 144\", \"الأراضي الجنوبية الفرنسية-293\", \"الأردن - 6\", \"الأكوادور - 112\", \"الإمارات العربية المتحدة - 21\", \"ألبانيا - 94\", \"البحرين - 17\", \"البرازيل - 109\", \"البرتغال - 84\", \"البوسنة والهرسك - 202\", \"الجزائر - 15\", \"الجزر الأمريكية الصغيرة النائية-288\", \"الدانمارك - 72\", \"الدومينيكان - 137\", \"السلفادور - 131\", \"السنغال - 51\", \"السودان - 12\", \"السويد - 89\", \"الشيشان - 229\", \"الصحراء الأسبانية - 58\", \"الصومال - 3\", \"الصين الشعبية - 156\", \"العراق - 8\", \"الفاتيكان - 93\", \"الفليبين - 165\", \"الكاميرون - 28\", \"الكونغو الديمقراطية - 67\", \"الكويت - 1\", \"ألمانيا - 90\", \"المغرب - 16\", \"المكسيك - 138\", \"المملكة العربية السعودية - 9\", \"المملكة المتحدة - 88\", \"النرويج - 83\", \"النمسا - 91\", \"النيبال - 163\", \"النيجر - 47\", \"الهند - 152\", \"الولايات الماكرونية المتحدة-254\", \"الولايات المتحدة - 143\", \"اليابان - 155\", \"اليمن - 23\", \"اليونان - 92\", \"أندورا - 69\", \"إندونيسيا - 153\", \"أنغولا - 25\", \"أورغواي - 120\", \"أوغندا - 60\", \"أوكرانيا - 197\", \"إيران - 154\", \"إيرلندا - 76\", \"أيسلاندا - 77\", \"إيطاليا - 78\", \"بارغواي - 117 \", \"باكستان - 164\", \"بلجيكا - 70\", \"بلغاريا - 95\", \"بنجلاديش - 145\", \"بنما - 122\", \"بنين - 30\", \"بوتان - 146\", \"بوتسوانا - 26\", \"بورتوريكو - 140\", \"بوركينا فاصو - 63\", \"بوروندي - 27\", \"بوروني - 147\", \"بولندا - 97\", \"بوليفيا - 108\", \"بيتكيرن - 267\", \"بيرو - 118\", \"تايلاند - 170\", \"تايوان - 169\", \"تركيا - 171\", \"ترينداد وتوباغو - 119\", \"تشاد - 56\", \"تشيلي - 110\", \"تنزانيا - 55\", \"توجو - 59\", \"توكيلاو - 270\", \"تونس - 14\", \"جامايكا - 136\", \"جزر الأروبا - 106\", \"جزر الأنتيل الهولندية - 290\", \"جزر الباهاما - 125\", \"جزر العاج - 193\", \"جزر الكاج فردس - 38\", \"جزر المارشال - 256\", \"جزر المالديف - 160\", \"جزر باربادوس  - 107\", \"جزر بيرمودا - 127\", \"جزر تيمور - 166\", \"جزر سيشيل - 52\", \"جزر فالكلاند - 113\", \"جزر فيرجن الأمريكية - 272\", \"جزر فيرجن البريطانية 271\", \"جزر كوراكاو - 121\", \"جزر كوك - 174\", \"جزر مارتينيك - 124\", \"جزر ماريانا الشمالية - 280\", \"جزر موريشيوس - 44\", \"جزيرة الآند - 291\", \"جزيرة بوفية - 285\", \"جزيرة كريسميس - 284\", \"جزيرة مان - 277\", \"جمهورية القمر المتحدة - 65\", \"جمهورية الكونغو - 258\", \"جمهورية بالو - 341\", \"جمهورية جزر الرأس الأخضر-236\", \"جمهورية جزر مارشال - 244\", \"جمهورية شمال قبرص التركية - 259\", \"جمهورية كيريباتي - 245\", \"جمهورية ناورو - 345\", \"جمهورية هنغاريا - 104\", \"جنوب أفريقيا - 57\", \"جواز السلطة الفلسطينية - 251\", \"جورجيا - 213\", \"جورجيا الجنوبية وجزر ساندويتش-289\", \"جيبوتي - 22\", \"جيرسي - 278\", \"داغستان - 227\", \"داهومي - 225\", \"دولة ليبيا - 13\", \"دومينيكا - 294\", \"رواندا - 50\", \"روسيا - 183\", \"روسيا البيضاء - 102 \", \"رومانيا - 98\", \"رينيون - 268\", \"ريونيون - 268\", \"زامبيا - 62\", \"زاميبيا - 64\", \"زائير - 61\", \"زيمبابوي - 49\", \"ساحل العاج - 36\", \"ساموا - 252\", \"سان بيار وميكولون - 266\", \"سان مارينو - 85\", \"سانت بارتليمي - 287\", \"سانت فنسنت وجزر غرينادين-335\", \"سانت كريستوفر ونيفنز - 217\", \"سانت لوسيا - 126\", \"سانت مارتن الفرنسية - 279\", \"سانت هيلانا - 141\", \"ساوتومي وبرنسيب - 346\", \"سفالبارد وجان مايان - 269\", \"سلطنة بروناي دار السلام - 342\", \"سلطنة عمان - 19\", \"سلوفاكيا - 201\", \"سلوفينيا - 198\", \"سنغافوره - 168\", \"سوازيلاند - 54\", \"سوريا - 10\", \"سورينام - 142\", \"سويسرا - 86\", \"سيراليون - 53\", \"سيكيم - 167\", \"سيلان - سيريلانكا - 149\", \"صربيا - 232\", \"طاجيكستان - 210\", \"عفار وعيسى - 24\", \"غابون - 32\", \"غامبيا - 185\", \"غانا - 33\", \"غرب ساموا - 176\", \"غرينادا - 115\", \"غرينلاند - 275\", \"غواتيمالا - 133\", \"غواديلوب - 132\", \"غوام - 274\", \"غويانا - 116\", \"غيانا الفرنسية - 114\", \"غينيا - 34\", \"غينيا الإستوائية - 66\", \"غينيا الجديدة - 239\", \"غينيا بيساو - 35\", \"فانواتو - 228\", \"فرنسا - 74\", \"فلسطين - 4\", \"فلسطيني/العراق - 188\", \"فلسطيني/اليمن - 191\", \"فلسطيني/سوريا - 189\", \"فلسطيني/لبنان - 190\", \"فلسطيني/مصر - 187\", \"فنزويلا - 123\", \"فنلندا - 73\", \"فورموزا - 150\", \"فيتنام - 172\", \"فيجي - 177\", \"فينسنت - 230\", \"قبرص - 71\", \"قطر - 18\", \"قيرغيزستان - 207\", \"كازاخستان - 206\", \"كرواتيا - 100\", \"كمبوديا - 148\", \"كندا - 128\", \"كوبا - 130\", \"كوريا - 20\", \"كوريا الديمقراطية - 231\", \"كوستاريكا - 129\", \"كوسوفو - 247\", \"كولومبيا - 111\", \"كينيا - 37\", \"لاتفيا - 101\", \"لاوس - 158\", \"لبنان - 11\", \"لتوانيا - 99\", \"لوكسمبرغ - 79\", \"ليبيريا - 39\", \"ليختنشتاين - 182\", \"ليسوتو - 40\", \"ليكتنزتايس - 80 \", \"مالاوي - 42\", \"مالطا - 81\", \"مالي - 43\", \"ماليزيا - 161\", \"مدغشقر - 41\", \"مصر - 7\", \"مقدونيا - 199\", \"مكاو - 159\", \"منغوليا - 162\", \"موريتانيا - 5\", \"موزامبيق - 45\", \"مولدوفا - 209\", \"موناكو - 82\", \"مونتسيرات - 292\", \"مونتينيغرو - 260\", \"ميانمار - 179\", \"ناميبيا - 46\", \"نايو - 264\", \"نيجيريا - 48\", \"نيكاراغوا - 139\", \"نيوزيلاندا - 175\", \"نيوكاليدونيا - 263\", \"هاييتي - 134\", \"هندوراس - 135\", \"هوت ريفر - 255\", \"هولندا - 75\", \"هونج كونج - 151\", \"يوغسلافيا - 96\"], \"editable_choice\": true}, {\"key\": \"1:38\", \"name\": \"Occupation2\", \"type\": \"Text\", \"value\": \"\", \"rect\": [286.4729919433594, 377.072998046875, 388.3630065917969, 392.5269775390625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:39\", \"name\": \"salary\", \"type\": \"Text\", \"value\": \"\", \"rect\": [179.79800415039062, 377.0309753417969, 220.3090057373047, 392.7779846191406], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:40\", \"name\": \"Dropdown2\", \"type\": \"ComboBox\", \"value\": \" --- إختر المحافظة ---\", \"rect\": [19.90920066833496, 377.0539855957031, 135.51800537109375, 392.5749816894531], \"max_length\": 0, \"read_only\": false, \"choices\": [\" --- إختر المحافظة ---\", \"محافظة العاصمة\", \"محافطة حولي\", \"محافطة الفروانية\", \"محافطة مبارك الكبير\", \"محافطة الأحمدي\", \"محافطة الجهراء\"], \"editable_choice\": false}, {\"key\": \"1:41\", \"name\": \"Dropdown3\", \"type\": \"ComboBox\", \"value\": \"--- إختر / أدخل المنطقة ---\", \"rect\": [413.54901123046875, 394.5419921875, 522.0460205078125, 410.0479736328125], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر / أدخل المنطقة ---\", \"أبرق خيطان\", \"أبوالحصانية\", \"أبوحليفة\", \"اشبيلية\", \"الأحمدي\", \"الأندلس\", \"البدع\", \"الجابرية\", \"الجليعة\", \"الجهراء\", \"الجهراء الجديدة\", \"الجهراء الصناعية\", \"الخالدية\", \"الخيران\", \"الخيران السكنية\", \"الدسمة\", \"الدوحة\", \"الرابية\", \"الرحاب\", \"الرقة\", \"الرقعي\", \"الرميثية\", \"الروضة\", \"الروضتين\", \"الري\", \"الري الصناعي\", \"الزهراء\", \"الزور\", \"السالمي\", \"السالمية\", \"السرة\", \"السلام\", \"الشامية\", \"الشدادية\", \"الشرق\", \"الشريط الساحلي\", \"الشعب\", \"الشعب البحري\", \"الشعيبة\", \"الشهداء\", \"الشويخ السكنية\", \"الشويخ الصناعية\", \"الصالحية\", \"الصباحية\", \"الصبية\", \"الصديق\", \"الصليبخات\", \"الصليبية\", \"الصليبية الصناعية\", \"الضباعية\", \"الضجيج\", \"الظهر\", \"العارضية\", \"العبدلي\", \"العدان\", \"العديلية\", \"العقيلة\", \"العمرية\", \"العيون\", \"الفحيحيل\", \"الفردوس \", \"الفروانية\", \"الفنطاس\", \"الفنيطيس\", \"الفيحاء\", \"القادسية\", \"القبلة\", \"القرين\", \"القصر\", \"القصور\", \"القيروان\", \"المرقاب\", \"المسايل\", \"المسيلة\", \"المنصورية\", \"المنقف\", \"المهبولة\", \"النزهة\", \"النسيم\", \"النعيم\", \"النقرة\", \"النهضة\", \"النويصيب\", \"الواحة\", \"الوفرة\", \"اليرموك\", \"أمغرة الصناعية\", \"بنيد القار\", \"بيان\", \"تيماء\", \"جابر الأحمد\", \"جزيرة فيلكا\", \"جليب الشيوخ\", \"حطين\", \"حولي\", \"خيطان\", \"خيطان الجديدة\", \"دسمان\", \"سعد العبدالله\", \"سلوى\", \"شاليهات الجليعة\", \"شاليهات الخيران\", \"شاليهات الدوحه\", \"شاليهات الزور\", \"شاليهات الضباعية\", \"شاليهات بنيدر\", \"شاليهات بنيدر \", \"شاليهات ميناء عبدالله\", \"شرق الصليبيخات\", \"شمال غرب الصليبيخات\", \"صباح الأحمد\", \"صباح الأحمد البحرية\", \"صبحان الصناعية\", \"ضاحية جابر العلي\", \"ضاحية صباح السالم\", \"ضاحية صباح الناصر\", \"ضاحية عبدالله السالم\", \"ضاحية عبدالله المبارك\", \"ضاحية على صباح السالم\", \"علي صباح السالم\", \"غرب الفنيطيس\", \"غرب المسيلة\", \"غرناطة\", \"فهد الأحمد\", \"قرطبة\", \"كبد\", \"كيفان\", \"مبارك العبدالله\", \"مبارك الكبير\", \"مشرف\", \"ميدان حولي\", \"ميناء الدوحة\", \"ميناء عبدالله\", \"هدية\"], \"editable_choice\": true}, {\"key\": \"1:42\", \"name\": \"Block\", \"type\": \"Text\", \"value\": \"\", \"rect\": [347.4989929199219, 394.60498046875, 388.89300537109375, 409.99798583984375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:43\", \"name\": \"Street\", \"type\": \"Text\", \"value\": \"\", \"rect\": [222.68800354003906, 394.7419738769531, 318.2619934082031, 409.697998046875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:44\", \"name\": \"Building\", \"type\": \"Text\", \"value\": \"\", \"rect\": [137.13299560546875, 394.8509826660156, 177.9929962158203, 410.052978515625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:45\", \"name\": \"Tel\", \"type\": \"Text\", \"value\": \"\", \"rect\": [19.145299911499023, 394.5489807128906, 100.06199645996094, 409.7229919433594], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:46\", \"name\": \"cid-old\", \"type\": \"Text\", \"value\": \"\", \"rect\": [179.91400146484375, 659.657958984375, 510.14300537109375, 675.7869873046875], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:47\", \"name\": \"Text1124456\", \"type\": \"Text\", \"value\": \"\", \"rect\": [179.7100067138672, 677.4619750976562, 411.6289978027344, 693.323974609375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}], \"text_lines\": [{\"text\": \"دوﻟﺔ اﻟﻛوﯾت\", \"rect\": [501.8800048828125, 115.58174896240234, 544.7880249023438, 131.3910369873047]}, {\"text\": \" \", \"rect\": [498.689453125, 115.58174896240234, 501.7585754394531, 131.3910369873047]}, {\"text\": \" ﻧﻣوذج\", \"rect\": [406.4530029296875, 46.187259674072266, 439.23638916015625, 65.75901794433594]}, {\"text\": \"طﻠب\", \"rect\": [414.5140075683594, 73.74397277832031, 434.197998046875, 93.25997161865234]}, {\"text\": \"وزارة اﻟداﺧﻠﯾﺔ\", \"rect\": [48.40370178222656, 106.1427230834961, 99.099365234375, 121.9520034790039]}, {\"text\": \" \", \"rect\": [45.21314239501953, 106.1427230834961, 48.28226089477539, 121.9520034790039]}, {\"text\": \"اﻹدارة اﻟﻌﺎﻣﺔ ﻟﺷؤون اﻹﻗﺎﻣﺔ \", \"rect\": [20.492700576782227, 118.7417221069336, 123.8746337890625, 134.55101013183594]}, {\"text\": \"اﻟرﻗم اﻟﻣدﻧﻲ ﺗﺎرﯾﺦ اﻟﻣﯾﻼد \", \"rect\": [228.61279296875, 166.002197265625, 529.8037719726562, 181.52517700195312]}, {\"text\": \"رﻗم اﻟﻣرﺟﻊ\", \"rect\": [492.0, 186.522216796875, 528.7155151367188, 200.78494262695312]}, {\"text\": \" \", \"rect\": [489.1116027832031, 186.522216796875, 491.8804931640625, 200.78494262695312]}, {\"text\": \"اﻟﺟﻧس ﻣﻛﺎن اﻟﻣﯾﻼد \", \"rect\": [230.872802734375, 186.522216796875, 370.08172607421875, 200.78494262695312]}, {\"text\": \" اﻹﺳم اﻟﻛﺎﻣل\", \"rect\": [488.4020080566406, 207.42071533203125, 529.6318969726562, 221.30496215820312]}, {\"text\": \"Full Name\", \"rect\": [151.2010040283203, 226.61920166015625, 198.7198486328125, 240.88192749023438]}, {\"text\": \"رﻗم ﺟواز اﻟﺳﻔر \", \"rect\": [481.9128112792969, 245.08221435546875, 535.7862548828125, 259.3449401855469]}, {\"text\": \" ﻧوع اﻟﺟواز\", \"rect\": [287.8290100097656, 245.32470703125, 326.61328125, 259.2089538574219]}, {\"text\": \" ﺗﺎرﯾﺦ إﺻدار ﺟواز اﻟﺳﻔر ﺗﺎرﯾﺦ إﻧﺗﮭﺎء اﻟﺟواز\", \"rect\": [297.4169921875, 264.292724609375, 550.14990234375, 279.1449279785156]}, {\"text\": \"اﻟﺟﻧﺳﯾﺔ\", \"rect\": [534.3599853515625, 286.002197265625, 559.7947998046875, 300.2649230957031]}, {\"text\": \"  اﻟﻣﮭﻧﺔ اﻟﻌﻼﻗﺔ ﺑﺎﻟﻛﻔﯾل\", \"rect\": [231.5240020751953, 285.1527099609375, 534.2404174804688, 300.2649230957031]}, {\"text\": \"  اﻟﻌﺎﺋل- ﺑﯾﺎﻧﺎت ﺻﺎﺣب اﻟﻌﻣل\", \"rect\": [236.28700256347656, 302.0539855957031, 403.2190246582031, 327.14599609375]}, {\"text\": \" اﻟرﻗم اﻟﻣدﻧﻲ رﻗم اﻟﻣرﺟﻊ / اﻟﺷﺧﺻﯾﺔ اﻹﻋﺗﺑﺎرﯾﺔ\", \"rect\": [160.3679962158203, 325.42071533203125, 567.1264038085938, 339.5909423828125]}, {\"text\": \" اﻹﺳم – اﻟﺟﮭﺔ اﻟﺣﻛوﻣﯾﺔ – اﻟﺷرﻛﺔ\", \"rect\": [432.02398681640625, 344.14068603515625, 546.0379028320312, 358.0249328613281]}, {\"text\": \" اﻹﯾﻣﯾل\", \"rect\": [535.9290161132812, 360.460693359375, 559.73388671875, 374.3449401855469]}, {\"text\": \"اﻟرﻗم اﻵﻟﻲ ﻟﻠﻌﻧوان \", \"rect\": [198.9528045654297, 360.08221435546875, 261.7254638671875, 374.3449401855469]}, {\"text\": \"اﻟﺟﻧﺳﯾﺔ \", \"rect\": [533.4727783203125, 377.60223388671875, 561.7947998046875, 391.8649597167969]}, {\"text\": \" اﻟﻣﮭﻧﺔ\", \"rect\": [388.4389953613281, 377.7257080078125, 411.1577453613281, 391.6099548339844]}, {\"text\": \"اﻟراﺗب \", \"rect\": [239.9927978515625, 377.60223388671875, 263.0440368652344, 391.8649597167969]}, {\"text\": \" اﻟﻣﺣﺎﻓظﺔ\", \"rect\": [140.16700744628906, 379.37969970703125, 171.4812469482422, 393.2639465332031]}, {\"text\": \" اﻟﻣﻧطﻘﺔ\", \"rect\": [535.7630004882812, 396.3987121582031, 562.4347534179688, 410.282958984375]}, {\"text\": \"اﻟﻣﺑﻧﻰ اﻟﮭﺎﺗف \", \"rect\": [104.51280212402344, 395.0022277832031, 209.64590454101562, 409.26495361328125]}, {\"text\": \" إﻗرار وﺗﻌﮭد\", \"rect\": [402.0570068359375, 409.6512451171875, 458.7364807128906, 429.2230224609375]}, {\"text\": \"• \", \"rect\": [557.5694580078125, 427.6783752441406, 565.8384399414062, 442.74798583984375]}, {\"text\": \"•\", \"rect\": [560.760009765625, 456.94476318359375, 565.8384399414062, 470.4687805175781]}, {\"text\": \"•\", \"rect\": [560.760009765625, 500.58477783203125, 565.8384399414062, 514.1087646484375]}, {\"text\": \" ..................................\", \"rect\": [452.40130615234375, 610.9949340820312, 559.3884887695312, 626.0645751953125]}, {\"text\": \".................................\", \"rect\": [314.40130615234375, 610.9949340820312, 415.3793029785156, 626.0645751953125]}, {\"text\": \" \", \"rect\": [311.21075439453125, 610.9949340820312, 314.2798767089844, 626.0645751953125]}, {\"text\": \"Certificate precedents and decent health certificate prove to \", \"rect\": [39.554901123046875, 705.3475952148438, 310.1014099121094, 718.9429931640625]}, {\"text\": \"be free of precedents and improper health otherwise return \", \"rect\": [39.554901123046875, 716.871337890625, 310.1412353515625, 730.4667358398438]}, {\"text\": \"him to his country at my expense. \", \"rect\": [39.554901123046875, 728.39501953125, 191.1261749267578, 741.9904174804688]}, {\"text\": \"•\", \"rect\": [20.940000534057617, 427.34320068359375, 25.5216007232666, 439.544189453125]}, {\"text\": \"ﺑﯾﺎﻧﺎت اﻟﻣﺗﻧﺎزل \", \"rect\": [246.03900146484375, 635.6320190429688, 336.41326904296875, 661.4080200195312]}, {\"text\": \" اﻟرﻗم\", \"rect\": [542.280029296875, 659.9017333984375, 562.43798828125, 675.7110595703125]}, {\"text\": \"اﻟﻣدﻧﻲ \", \"rect\": [516.53271484375, 659.9017333984375, 542.2810668945312, 675.7110595703125]}, {\"text\": \" اﻟﺗوﻗﯾﻊ\", \"rect\": [142.0800018310547, 662.3016967773438, 169.55523681640625, 678.1110229492188]}, {\"text\": \"واﻟﺧﺗم \", \"rect\": [142.73269653320312, 675.021728515625, 168.54095458984375, 690.8310546875]}, {\"text\": \" اﻹﺳم – اﻟﺟﮭﺔ اﻟﺣﻛوﻣﯾﺔ – اﻟﺷرﻛﺔ\", \"rect\": [426.8580017089844, 677.8412475585938, 553.235107421875, 693.2310180664062]}, {\"text\": \"..................... : ﻣوظف اﻹﺳﺗﻘﺑﺎل.............................\", \"rect\": [346.3157043457031, 716.3016967773438, 566.9111328125, 732.1110229492188]}, {\"text\": \" \", \"rect\": [343.1251525878906, 716.3016967773438, 346.19427490234375, 732.1110229492188]}, {\"text\": \".......................................................... : اﻟﺗوﻗﯾﻊ\", \"rect\": [355.67999267578125, 754.2217407226562, 567.21142578125, 770.0310668945312]}, {\"text\": \"  ...\", \"rect\": [343.3703918457031, 754.2217407226562, 355.63580322265625, 770.0310668945312]}, {\"text\": \"اﻟﺧﺗم\", \"rect\": [549.3599853515625, 792.1417236328125, 567.1156616210938, 807.9510498046875]}, {\"text\": \" \", \"rect\": [546.3571166992188, 792.1417236328125, 549.4262084960938, 807.9510498046875]}, {\"text\": \": ...............................................................\", \"rect\": [347.16241455078125, 792.1417236328125, 546.4183959960938, 807.9510498046875]}, {\"text\": \" \", \"rect\": [343.97186279296875, 792.1417236328125, 347.0409851074219, 807.9510498046875]}, {\"text\": \": اﻟﻣﻼﺣظﺎت \", \"rect\": [233.45269775390625, 705.3817138671875, 280.076904296875, 721.1910400390625]}, {\"text\": \"ﺑﯾﺎﻧﺎت اﻟﻘﺎدم / اﻟﻣﻘﯾم\", \"rect\": [261.2869873046875, 139.27096557617188, 379.6640319824219, 164.36297607421875]}, {\"text\": \" \", \"rect\": [31.325000762939453, 449.9839782714844, 34.10499954223633, 463.2939758300781]}, {\"text\": \"Declaration and Undertaking\", \"rect\": [78.7300033569336, 411.5279846191406, 243.34207153320312, 428.71197509765625]}, {\"text\": \" Data declared in this application is correct and that I abide \", \"rect\": [22.375003814697266, 428.3079833984375, 290.7250061035156, 441.61798095703125]}, {\"text\": \"by the policies and provisions of the law .a\", \"rect\": [31.88201904296875, 437.9839782714844, 221.26898193359375, 451.2939758300781]}, {\"text\": \" assume full responsibility for the employee during his stay\", \"rect\": [31.152999877929688, 449.9839782714844, 292.4151306152344, 463.2939758300781]}, {\"text\": \"  \", \"rect\": [20.829999923706055, 488.56298828125, 29.388999938964844, 505.49798583984375]}, {\"text\": \" and will return him to his home country on my own\", \"rect\": [26.975000381469727, 462.1089782714844, 254.36106872558594, 475.4189758300781]}, {\"text\": \" upon expiration or termination of his residency\", \"rect\": [26.967002868652344, 474.802978515625, 236.48309326171875, 488.11297607421875]}, {\"text\": \"on the back of the entry visa form .a\", \"rect\": [30.386999130249023, 546.6139526367188, 191.08506774902344, 559.9239501953125]}, {\"text\": \" إﺳم وﺗوﻗﯾﻊ ﻣﻘدم اﻟطﻠب                     ﺧﺗم ﺻﺎﺣب اﻟﻌﻣل\", \"rect\": [330.8609924316406, 577.4392700195312, 543.0330810546875, 594.0400390625]}, {\"text\": \"• \", \"rect\": [21.547000885009766, 450.9451904296875, 28.95600128173828, 464.9209899902344]}, {\"text\": \"• •\", \"rect\": [16.628000259399414, 493.2449951171875, 26.95800018310547, 512.0999755859375]}, {\"text\": \" .................................\", \"rect\": [179.46600341796875, 611.1448364257812, 283.6350402832031, 626.2144775390625]}, {\"text\": \" .................................\", \"rect\": [44.32537841796875, 610.9351196289062, 148.49444580078125, 626.0047607421875]}, {\"text\": \"اﻟﺷﺎرع\", \"rect\": [321.3659973144531, 394.7267150878906, 343.9453125, 408.6109619140625]}, {\"text\": \"اﻟﻘطﻌﺔ \", \"rect\": [388.22698974609375, 395.91571044921875, 411.6429443359375, 409.7999572753906]}, {\"text\": \"اﻟﻣﮭﻧﺔ\", \"rect\": [232.72500610351562, 286.3826904296875, 252.68629455566406, 300.2669372558594]}, {\"text\": \" ﺳﻣﺔ\", \"rect\": [365.1940002441406, 48.26897430419922, 382.3539733886719, 62.2089729309082]}, {\"text\": \"دﺧول\", \"rect\": [366.3219909667969, 60.26897430419922, 384.00201416015625, 74.20897674560547]}, {\"text\": \"إﻗﺎﻣﺔ إذن\", \"rect\": [204.31900024414062, 48.87297821044922, 301.5299987792969, 68.99199676513672]}, {\"text\": \"ﻏﯾﺎب\", \"rect\": [204.11900329589844, 60.87297821044922, 221.0690155029297, 74.81298065185547]}, {\"text\": \" إن اﻟﺑﯾﺎﻧﺎت اﻟﻣدرﺟﺔ ﺑﮭذا اﻟطﻠب ﺻﺣﯾﺣﺔ وأﻟﺗزم ﺑﺗﻧﻔﯾذ ﻣﺎ ﺟﺎء\", \"rect\": [313.1839904785156, 426.27398681640625, 549.980224609375, 443.0019836425781]}, {\"text\": \" أﻋﯾده إﻟﻰ ﺑﻠده اﻷﺻﻠﻲ ﻋﻠﻰ ﻧﻔﻘﺗﻲ اﻟﺧﺎﺻﺔ ﻋﻧد إﻧﺗﮭﺎء / إﻧﮭﺎء\", \"rect\": [313.4020080566406, 470.4739685058594, 550.1863403320312, 487.20196533203125]}, {\"text\": \". إﻗﺎﻣﺗﮫ\", \"rect\": [514.7470092773438, 483.8739929199219, 543.7029418945312, 500.60198974609375]}, {\"text\": \"أﻧﮫ ﻏﯾر ﻣطﻠوب وﺧﺎل ﻣن اﻟﺳواﺑق وإذا ﺛﺑت ﺑﻌد دﺧوﻟﮫ ﻏﯾر \", \"rect\": [318.51300048828125, 498.27398681640625, 550.197021484375, 515.0020141601562]}, {\"text\": \" ذﻟك أو ﺛﺑت ﺑﺄﻧﮫ ﻏﯾرﻻﺋق ﺻﺣﯾﺎً, أﻟﺗزم ﺑﺈﻋﺎدﺗﮫ ﻋﻠﻰ ﻧﻔﻘﺗﻲ\", \"rect\": [327.4469909667969, 511.69000244140625, 550.1951904296875, 529.4020385742188]}, {\"text\": \".اﻟﺧﺎﺻﺔ إﻟﻰ ﺑﻠده\", \"rect\": [478.5769958496094, 527.073974609375, 543.6650390625, 543.802001953125]}, {\"text\": \"أن أﻟﺗزم ﺑﻘﺎﻧون إﻗﺎﻣﺔ اﻷﺟﺎﻧب واﻟﻠواﺋﺢ اﻟﺗﻧﻔﯾذﯾﺔ ﻟﮫ واﻟﺗﻌﻠﯾﻣﺎت \", \"rect\": [309.23797607421875, 541.4739379882812, 550.0662841796875, 558.2019653320312]}, {\"text\": \" .اﻟﺻادرة اﻟﻣﺑﯾﻧﺔ ﺧﻠف ﺳﻣﺔ اﻟدﺧول\", \"rect\": [412.4320068359375, 554.9089965820312, 550.3680419921875, 571.6370239257812]}, {\"text\": \"• \", \"rect\": [557.5694580078125, 541.1983642578125, 565.8384399414062, 556.2680053710938]}, {\"text\": \"•\", \"rect\": [20.940000534057617, 491.31817626953125, 25.5216007232666, 503.5191650390625]}, {\"text\": \"•To abide by the residency laws and regulations mentioned!\", \"rect\": [22.839000701904297, 535.3181762695312, 291.9189758300781, 548.93994140625]}, {\"text\": \".ﺑﺄﺣﻛﺎم اﻟﻘﺎﻧون\", \"rect\": [485.90301513671875, 440.6739807128906, 543.623046875, 457.4019775390625]}, {\"text\": \"أﺗﻌﮭد ﺑﺄﻧﮫ ﯾﻌﻣل ﻟدي وﻣﺳؤول ﻋﻧﮫ أﺛﻧﺎء ﻣدة إﻗﺎﻣﺗﮫ وأﺗﻌﮭد ﺑﺄن   expense. .a\", \"rect\": [252.65899658203125, 455.073974609375, 544.5202026367188, 475.12799072265625]}, {\"text\": \".\", \"rect\": [239.15499877929688, 475.1149597167969, 245.15499877929688, 487.29498291015625]}, {\"text\": \"I\", \"rect\": [28.145000457763672, 451.281982421875, 33.64500045776367, 462.4469909667969]}, {\"text\": \" The employee has a clean criminal record with no  violations\", \"rect\": [21.733999252319336, 491.7079772949219, 296.4061279296875, 503.8979797363281]}, {\"text\": \" against him and is in good health , I shall  return him to his\", \"rect\": [21.733997344970703, 502.5449523925781, 285.0609130859375, 514.7349243164062]}, {\"text\": \" home country at my own expense if the above is discovered\", \"rect\": [22.733997344970703, 513.3819580078125, 292.17205810546875, 525.7479858398438]}, {\"text\": \"not to be true . a a\", \"rect\": [25.389999389648438, 524.218994140625, 105.822998046875, 537.6950073242188]}, {\"text\": \"• •\", \"rect\": [560.5689697265625, 500.1983947753906, 568.7164916992188, 515.2680053710938]}, {\"text\": \"• •\", \"rect\": [559.9739990234375, 456.79437255859375, 568.1215209960938, 471.8639831542969]}, {\"text\": \" •\", \"rect\": [557.5693969726562, 496.4383850097656, 565.83837890625, 511.50799560546875]}, {\"text\": \" •\", \"rect\": [557.5693969726562, 454.4422302246094, 565.83837890625, 469.5118408203125]}, {\"text\": \"Signature of Applicant           Employer Seal\", \"rect\": [39.257999420166016, 578.5912475585938, 266.8807678222656, 593.9810180664062]}, {\"text\": \"ةديدج تانايب ةعابطل لوقحلا حسمل طغضإ\", \"rect\": [229.916015625, 5.185760498046875, 378.736328125, 24.741296768188477]}, {\"text\": \"--- - هظفاحملا مسا رتخإ---\", \"rect\": [301.7640075683594, 27.531108856201172, 392.2165222167969, 47.33787155151367]}, {\"text\": \"  --نلا رتخإ -وع ---\", \"rect\": [327.8999938964844, 75.71712493896484, 392.0736389160156, 94.58294677734375]}, {\"text\": \"  --نلا رتخإ -وع ---\", \"rect\": [247.76300048828125, 75.75230407714844, 311.7793884277344, 94.57166290283203]}, {\"text\": \"  --نلا رتخإ -وع ---\", \"rect\": [166.6820068359375, 75.72428894042969, 230.69837951660156, 94.54364776611328]}, {\"text\": \"  --جإلا عون رتخإ -راء ---\", \"rect\": [308.6390075683594, 96.77181243896484, 392.1742248535156, 115.22525787353516]}, {\"text\": \"---  رتخإ---\", \"rect\": [303.1579895019531, 183.8550262451172, 339.094970703125, 201.2790069580078]}, {\"text\": \"--- - ةقالعلا لخدأ /رتخإ---\", \"rect\": [279.42999267578125, 283.39801025390625, 361.27496337890625, 300.82196044921875]}, {\"text\": \" ---يسنجلا لخدأ /رتخإ ة ---\", \"rect\": [432.0840148925781, 283.3809814453125, 520.1930541992188, 300.8049621582031]}, {\"text\": \" ---يسنجلا لخدأ /رتخإ ة ---\", \"rect\": [432.03399658203125, 376.35498046875, 520.1430053710938, 393.77899169921875]}, {\"text\": \" ---فاحملا رتخإ ظة ---\", \"rect\": [66.40512084960938, 376.10198974609375, 133.51402282714844, 393.5260009765625]}, {\"text\": \"--- - ةقطنملا لخدأ / رتخإ---\", \"rect\": [434.8450012207031, 393.5829772949219, 520.0469970703125, 411.0069580078125]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [395.6400146484375, 26.31341552734375, 455.52001953125, 115.88043212890625]}, {\"kind\": \"rectangle\", \"coordinates\": [400.79998779296875, 47.51995849609375, 450.3599853515625, 63.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [400.79998779296875, 63.5999755859375, 450.3599853515625, 79.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.4325714111328, 26.280029296875, 395.15997314453125, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 26.280029296875, 395.6409912109375, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.6400146484375, 26.280029296875, 455.52001953125, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 26.280029296875, 456.0, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 26.280029296875, 456.0, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 26.75994873046875, 152.95999145507812, 50.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [395.20989990234375, 26.302978515625, 395.57501220703125, 114.417724609375]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 26.533203125, 456.0, 115.292236328125]}, {\"kind\": \"rectangle\", \"coordinates\": [355.44000244140625, 48.04522705078125, 395.1600036621094, 74.1842041015625]}, {\"kind\": \"rectangle\", \"coordinates\": [360.6000061035156, 49.47998046875, 390.0, 61.0]}, {\"kind\": \"rectangle\", \"coordinates\": [360.6000061035156, 60.99993896484375, 390.0, 72.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [366.0, 60.51995849609375, 383.6400146484375, 72.39996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [274.9200134277344, 48.3736572265625, 314.6400146484375, 74.27838134765625]}, {\"kind\": \"rectangle\", \"coordinates\": [280.0799865722656, 55.239990234375, 309.47998046875, 66.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [193.4045867919922, 48.0416259765625, 233.85491943359375, 74.02447509765625]}, {\"kind\": \"rectangle\", \"coordinates\": [199.44000244140625, 49.47998046875, 228.9600067138672, 61.0]}, {\"kind\": \"rectangle\", \"coordinates\": [208.32000732421875, 49.0, 219.24000549316406, 60.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [199.44000244140625, 60.99993896484375, 228.9600067138672, 72.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [205.32000732421875, 60.51995849609375, 222.24000549316406, 72.39996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 50.15997314453125, 152.95999145507812, 50.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.68614196777344, 48.15997314453125, 193.7930145263672, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [193.1303253173828, 48.15997314453125, 233.9938201904297, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.47999572753906, 48.15997314453125, 274.32000732421875, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [273.2865905761719, 48.15997314453125, 314.63055419921875, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 49.15997314453125, 315.1200256347656, 49.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.1199951171875, 48.15997314453125, 354.9599914550781, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [354.9599914550781, 49.15997314453125, 355.44000244140625, 49.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [355.44000244140625, 48.15997314453125, 395.1600036621094, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 50.15997314453125, 395.6409912109375, 50.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 50.15997314453125, 456.0, 50.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 50.6563720703125, 152.95999145507812, 76.9691162109375]}, {\"kind\": \"rectangle\", \"coordinates\": [192.8000030517578, 48.370361328125, 193.27999877929688, 73.708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 48.11712646484375, 234.47999572753906, 73.22454833984375]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 48.12420654296875, 315.1200256347656, 73.24285888671875]}, {\"kind\": \"rectangle\", \"coordinates\": [354.9599914550781, 48.1341552734375, 355.44000244140625, 74.76751708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1591796875, 27.0989990234375, 395.6407165527344, 74.9969482421875]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 75.239990234375, 152.95999145507812, 75.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.7665252685547, 74.239990234375, 193.7925567626953, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [190.6363983154297, 74.239990234375, 233.97821044921875, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 73.239990234375, 234.47999572753906, 73.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.47999572753906, 74.239990234375, 274.32000732421875, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [272.1481628417969, 74.239990234375, 314.6234436035156, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 73.239990234375, 315.1200256347656, 73.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.1199951171875, 74.239990234375, 354.9599914550781, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [354.9599914550781, 73.239990234375, 355.44000244140625, 73.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [355.44000244140625, 74.239990234375, 395.1600036621094, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 75.239990234375, 395.6409912109375, 75.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 75.883056640625, 152.95999145507812, 116.42529296875]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 100.44000244140625, 152.95999145507812, 100.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 100.44000244140625, 152.95999145507812, 100.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.65367126464844, 95.44000244140625, 233.99539184570312, 95.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 73.688720703125, 234.47999572753906, 95.2862548828125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 95.34393310546875, 234.47999572753906, 95.921875]}, {\"kind\": \"rectangle\", \"coordinates\": [234.47999572753906, 95.44000244140625, 314.6400146484375, 95.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 73.69171142578125, 315.1200256347656, 95.90899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.1199951171875, 95.44000244140625, 395.1600036621094, 95.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 75.87451171875, 395.6409912109375, 115.781494140625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 100.44000244140625, 395.6409912109375, 100.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.6849365234375, 116.008544921875, 455.5067138671875, 116.380615234375]}, {\"kind\": \"rectangle\", \"coordinates\": [133.563232421875, 138.0068359375, 572.038818359375, 162.03338623046875]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 138.03997802734375, 18.200000762939453, 138.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.786148071289062, 137.4510498046875, 572.44677734375, 137.9310302734375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 138.03997802734375, 572.5199584960938, 138.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 138.471435546875, 18.200000762939453, 222.825927734375]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 137.5478515625, 133.68099975585938, 160.57562255859375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0388793945312, 137.8631591796875, 572.5188598632812, 158.15673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.3270568847656, 162.721923828125, 572.1782836914062, 182.03179931640625]}, {\"kind\": \"rectangle\", \"coordinates\": [459.0773010253906, 167.4407958984375, 567.0103149414062, 180.8424072265625]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 162.659912109375, 285.1199951171875, 181.11907958984375]}, {\"kind\": \"rectangle\", \"coordinates\": [226.9199981689453, 166.39996337890625, 279.9599914550781, 177.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [133.35000610351562, 162.16094970703125, 221.2701873779297, 162.64093017578125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 162.15997314453125, 221.75999450683594, 162.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [219.5208740234375, 162.16094970703125, 572.314697265625, 162.64093017578125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 162.15997314453125, 285.6000061035156, 162.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [286.12646484375, 162.16693115234375, 571.8145751953125, 162.6468505859375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 158.15997314453125, 572.5199584960938, 158.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 158.6400146484375, 18.200000762939453, 175.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 158.7982177734375, 133.68099975585938, 186.625]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 162.59234619140625, 221.75999450683594, 180.664794921875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 162.43243408203125, 285.6000061035156, 180.66375732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [456.79998779296875, 162.404296875, 457.2799987792969, 182.60546875]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 158.806640625, 572.5199584960938, 187.206787109375]}, {\"kind\": \"rectangle\", \"coordinates\": [457.10540771484375, 182.17822265625, 572.1722412109375, 206.8955078125]}, {\"kind\": \"rectangle\", \"coordinates\": [461.6903076171875, 187.91998291015625, 567.0160522460938, 199.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [342.3599853515625, 183.15374755859375, 377.27996826171875, 202.16131591796875]}, {\"kind\": \"rectangle\", \"coordinates\": [347.3999938964844, 187.91998291015625, 372.1199951171875, 199.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 181.1402587890625, 285.1199951171875, 202.35174560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [226.9199981689453, 187.91998291015625, 279.9599914550781, 199.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [133.45849609375, 182.6802978515625, 221.26895141601562, 183.16131591796875]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 180.678955078125, 221.75999450683594, 181.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 182.678955078125, 285.1199951171875, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 180.678955078125, 285.6000061035156, 181.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 182.678955078125, 341.760009765625, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [341.760009765625, 182.678955078125, 342.2409973144531, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [342.239990234375, 182.678955078125, 377.2799987792969, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [377.2799987792969, 182.6751708984375, 377.760009765625, 183.15625]}, {\"kind\": \"rectangle\", \"coordinates\": [377.78460693359375, 182.678955078125, 455.8109130859375, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [449.2799987792969, 182.678955078125, 572.0399780273438, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 181.678955078125, 572.5199584960938, 182.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 176.1600341796875, 18.200000762939453, 199.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 182.1600341796875, 133.68099975585938, 205.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 180.1485595703125, 221.75999450683594, 202.1253662109375]}, {\"kind\": \"rectangle\", \"coordinates\": [341.760009765625, 182.996337890625, 342.2409973144531, 202.53509521484375]}, {\"kind\": \"rectangle\", \"coordinates\": [377.2799987792969, 182.83209228515625, 377.760009765625, 202.45245361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 182.1600341796875, 572.5199584960938, 205.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.1090087890625, 205.67999267578125, 572.1758422851562, 222.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.77252197265625, 208.43994140625, 567.0073852539062, 219.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [133.5970458984375, 202.20001220703125, 305.00189208984375, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 202.20001220703125, 221.75999450683594, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.92138671875, 202.20001220703125, 285.11993408203125, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 202.20001220703125, 285.6000061035156, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 202.20001220703125, 341.760009765625, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [341.7601623535156, 202.19921875, 342.24114990234375, 202.67919921875]}, {\"kind\": \"rectangle\", \"coordinates\": [342.239990234375, 202.20001220703125, 377.2799987792969, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [377.2799987792969, 202.20001220703125, 377.760009765625, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [377.760009765625, 202.20001220703125, 448.801025390625, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [446.49267578125, 202.20001220703125, 572.0343017578125, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 205.20001220703125, 572.5199584960938, 205.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 199.67999267578125, 18.200000762939453, 216.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 205.67999267578125, 133.68099975585938, 222.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [456.79998779296875, 181.2900390625, 457.2799987792969, 223.3529052734375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 205.70892333984375, 572.5199584960938, 224.7210693359375]}, {\"kind\": \"rectangle\", \"coordinates\": [133.23818969726562, 223.23388671875, 220.43638610839844, 242.77069091796875]}, {\"kind\": \"rectangle\", \"coordinates\": [141.73245239257812, 225.9599609375, 220.44078063964844, 237.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [133.50914001464844, 222.718994140625, 285.11334228515625, 223.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.14837646484375, 222.718994140625, 448.7024230957031, 223.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [442.0836486816406, 222.718994140625, 572.0253295898438, 223.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 222.718994140625, 572.5199584960938, 223.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 217.79931640625, 18.200000762939453, 275.696044921875]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 223.2264404296875, 133.68099975585938, 242.069091796875]}, {\"kind\": \"rectangle\", \"coordinates\": [220.01608276367188, 223.24658203125, 220.56527709960938, 243.38018798828125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 223.80029296875, 572.5199584960938, 281.90869140625]}, {\"kind\": \"rectangle\", \"coordinates\": [457.10540771484375, 243.72576904296875, 572.1722412109375, 261.03790283203125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.77252197265625, 246.51629638671875, 567.0073852539062, 258.03631591796875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.56390380859375, 243.755859375, 333.6044616699219, 263.1021728515625]}, {\"kind\": \"rectangle\", \"coordinates\": [327.3536376953125, 243.0, 328.2305603027344, 254.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [133.4613037109375, 243.239990234375, 287.7427673339844, 243.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.64764404296875, 243.239990234375, 352.50299072265625, 243.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [342.239990234375, 243.239990234375, 448.79998779296875, 243.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [443.3900146484375, 243.239990234375, 572.0279541015625, 243.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 240.239990234375, 572.5199584960938, 240.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 234.719970703125, 18.200000762939453, 251.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 240.78265380859375, 133.68099975585938, 261.94140625]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 243.7802734375, 285.6000061035156, 264.780517578125]}, {\"kind\": \"rectangle\", \"coordinates\": [332.760009765625, 243.73956298828125, 333.2409973144531, 261.7733154296875]}, {\"kind\": \"rectangle\", \"coordinates\": [456.79998779296875, 243.78497314453125, 457.2799987792969, 265.10302734375]}, {\"kind\": \"rectangle\", \"coordinates\": [457.1054992675781, 260.83038330078125, 572.1705322265625, 282.444091796875]}, {\"kind\": \"rectangle\", \"coordinates\": [457.118408203125, 261.2415771484375, 567.0059204101562, 282.158203125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.60003662109375, 262.2845458984375, 377.280029296875, 282.25048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 265.09539794921875, 372.1199951171875, 280.84625244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [133.5656280517578, 261.63897705078125, 285.115478515625, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 261.63897705078125, 285.6000061035156, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 261.63897705078125, 341.760009765625, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [330.2264404296875, 261.63897705078125, 377.19488525390625, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [377.2799987792969, 261.63897705078125, 377.760009765625, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [377.787353515625, 261.63897705078125, 456.59521484375, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [443.82305908203125, 261.63897705078125, 572.0264892578125, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 261.63897705078125, 572.5199584960938, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 252.1199951171875, 18.200000762939453, 269.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 203.570068359375, 133.68099975585938, 281.943115234375]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 262.15875244140625, 285.6000061035156, 282.623291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [377.2799987792969, 262.02581787109375, 377.760009765625, 283.32525634765625]}, {\"kind\": \"rectangle\", \"coordinates\": [456.79998779296875, 252.436279296875, 457.2799987792969, 282.32171630859375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 241.125, 572.5199584960938, 280.3380126953125]}, {\"kind\": \"rectangle\", \"coordinates\": [523.1834716796875, 282.66912841796875, 572.0858154296875, 301.46966552734375]}, {\"kind\": \"rectangle\", \"coordinates\": [389.326171875, 284.7171936035156, 414.350830078125, 298.70623779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [363.9955139160156, 282.6756591796875, 414.1446228027344, 302.30450439453125]}, {\"kind\": \"rectangle\", \"coordinates\": [229.3056640625, 282.6595458984375, 256.5093994140625, 301.46734619140625]}, {\"kind\": \"rectangle\", \"coordinates\": [133.6901092529297, 282.15997314453125, 225.33193969726562, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 282.15997314453125, 285.1199951171875, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 279.15997314453125, 285.6000061035156, 279.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 282.15997314453125, 341.760009765625, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [337.7000732421875, 282.15997314453125, 377.24786376953125, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [377.2799987792969, 279.15997314453125, 377.760009765625, 279.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [377.787353515625, 282.15997314453125, 456.59521484375, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [455.56744384765625, 282.15997314453125, 510.3824462890625, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [506.4499206542969, 282.15997314453125, 572.0220947265625, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 279.15997314453125, 572.5199584960938, 279.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 269.67291259765625, 18.200000762939453, 289.0250244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 277.750732421875, 133.68099975585938, 302.5313720703125]}, {\"kind\": \"rectangle\", \"coordinates\": [229.27999877929688, 282.66485595703125, 229.75999450683594, 301.4693603515625]}, {\"kind\": \"rectangle\", \"coordinates\": [256.1199951171875, 282.434326171875, 256.6000061035156, 304.4215087890625]}, {\"kind\": \"rectangle\", \"coordinates\": [363.760009765625, 282.71441650390625, 364.2409973144531, 301.84759521484375]}, {\"kind\": \"rectangle\", \"coordinates\": [414.28411865234375, 282.5263671875, 414.76416015625, 302.11590576171875]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3599853515625, 282.12310791015625, 523.8399658203125, 301.67828369140625]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 279.63897705078125, 572.5199584960938, 296.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [20.324722290039062, 307.5072937011719, 572.1619262695312, 315.332275390625]}, {\"kind\": \"rectangle\", \"coordinates\": [17.926347732543945, 301.5667724609375, 571.8255615234375, 323.31182861328125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 286.67999267578125, 18.200000762939453, 287.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.3599853515625, 296.67999267578125, 510.8399963378906, 297.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [18.1884765625, 301.67779541015625, 571.94775390625, 302.1591796875]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 296.67999267578125, 572.5199584960938, 297.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 287.6239013671875, 18.200000762939453, 336.3746337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 290.5965576171875, 572.5199584960938, 337.389404296875]}, {\"kind\": \"rectangle\", \"coordinates\": [523.8321533203125, 323.67999267578125, 572.0928344726562, 340.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.8000030517578, 323.67999267578125, 285.1199951171875, 340.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [141.83999633789062, 326.43994140625, 279.9599914550781, 337.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 323.198974609375, 18.200000762939453, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.92040252685547, 323.198974609375, 136.82359313964844, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 323.198974609375, 136.68099975585938, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 323.198974609375, 285.1199951171875, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 323.198974609375, 285.6000061035156, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.60595703125, 323.198974609375, 515.74462890625, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8402099609375, 323.1983642578125, 572.0401611328125, 323.67938232421875]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 323.198974609375, 572.5199584960938, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 323.67999267578125, 18.200000762939453, 340.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 323.67999267578125, 136.68099975585938, 340.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 323.67999267578125, 285.6000061035156, 340.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3599853515625, 323.61224365234375, 523.8399658203125, 341.70452880859375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 323.67999267578125, 572.5199584960938, 340.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1600036621094, 341.20001220703125, 572.0400390625, 358.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [418.32000732421875, 343.9599609375, 567.0, 355.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 340.72003173828125, 18.200000762939453, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.92040252685547, 340.72003173828125, 136.82359313964844, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 340.72003173828125, 136.68099975585938, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 340.72003173828125, 285.1199951171875, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 340.72003173828125, 285.6000061035156, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 340.72003173828125, 412.67999267578125, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 340.72003173828125, 413.1609802246094, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [413.17156982421875, 340.72003173828125, 514.866943359375, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 340.72003173828125, 572.0399780273438, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 340.72003173828125, 572.5199584960938, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 341.198974609375, 18.200000762939453, 358.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 341.198974609375, 413.1609802246094, 358.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 341.198974609375, 572.5199584960938, 358.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3087768554688, 358.719970703125, 572.0868530273438, 375.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 358.719970703125, 285.1199951171875, 375.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [184.44000244140625, 361.47998046875, 279.9599914550781, 372.9999694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 358.2399597167969, 18.200000762939453, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [18.573078155517578, 358.2399597167969, 178.8036651611328, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 358.2399597167969, 179.27999877929688, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 358.2399597167969, 285.1199951171875, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 358.2399597167969, 285.6000061035156, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 358.2399597167969, 412.67999267578125, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 358.2399597167969, 413.1609802246094, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1810607910156, 358.2399597167969, 518.5665283203125, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 358.2399597167969, 572.0399780273438, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 358.2399597167969, 572.5199584960938, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 358.9051513671875, 18.200000762939453, 388.36444091796875]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 358.719970703125, 179.27999877929688, 375.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 358.719970703125, 285.6000061035156, 375.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3599853515625, 358.719970703125, 523.8399658203125, 375.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 358.719970703125, 572.5199584960938, 375.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [523.887451171875, 376.2399597167969, 572.0930786132812, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [530.0473022460938, 379.0, 567.0685424804688, 390.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [390.26934814453125, 376.2408447265625, 412.7689208984375, 393.00494384765625]}, {\"kind\": \"rectangle\", \"coordinates\": [393.3179931640625, 379.0, 408.61456298828125, 390.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [402.6000061035156, 378.5199890136719, 404.760009765625, 390.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 376.2399597167969, 285.1199951171875, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [226.9199981689453, 379.0, 279.9599914550781, 390.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [136.8000030517578, 376.2399597167969, 178.8000030517578, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [141.83999633789062, 379.0, 173.63999938964844, 390.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [17.92040252685547, 375.6399841308594, 136.82359313964844, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 375.6399841308594, 136.68099975585938, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 375.6399841308594, 178.79998779296875, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 375.6399841308594, 179.27999877929688, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 375.6399841308594, 221.27999877929688, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 375.6399841308594, 221.75999450683594, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 375.6399841308594, 285.1199951171875, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 375.6399841308594, 285.6000061035156, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 375.6399841308594, 377.2799987792969, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [361.3481140136719, 375.6399841308594, 412.5633239746094, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 375.6399841308594, 413.1609802246094, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1710205078125, 375.6399841308594, 514.6484375, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 375.6399841308594, 572.0399780273438, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 375.6399841308594, 572.5199584960938, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 376.39141845703125, 18.200000762939453, 412.007080078125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 376.11895751953125, 136.68099975585938, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 376.11895751953125, 179.27999877929688, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 376.11895751953125, 221.75999450683594, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 376.11895751953125, 285.6000061035156, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [389.2799987792969, 375.84210205078125, 389.760009765625, 410.7601318359375]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3599853515625, 376.11895751953125, 523.8399658203125, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 376.11895751953125, 572.5199584960938, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3572998046875, 393.9199523925781, 571.877685546875, 410.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [390.2646179199219, 394.0122985839844, 412.2106018066406, 410.2897033691406]}, {\"kind\": \"rectangle\", \"coordinates\": [319.4714660644531, 393.30694580078125, 346.7528076171875, 410.6727600097656]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 393.6399841308594, 221.27999877929688, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [184.44000244140625, 396.3999938964844, 216.1199951171875, 407.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [189.9600067138672, 395.91998291015625, 209.6400146484375, 407.79998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [101.4000015258789, 393.6399841308594, 136.1999969482422, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [106.44000244140625, 396.3999938964844, 131.04000854492188, 407.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 393.15997314453125, 18.200000762939453, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [18.24451446533203, 393.1532287597656, 100.80619812011719, 393.6376953125]}, {\"kind\": \"rectangle\", \"coordinates\": [100.80000305175781, 393.15997314453125, 101.2800064086914, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [101.27999877929688, 393.15997314453125, 136.1999969482422, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 393.15997314453125, 136.68099975585938, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 393.15997314453125, 178.79998779296875, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 393.15997314453125, 179.27999877929688, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 393.15997314453125, 221.27999877929688, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 393.15997314453125, 221.75999450683594, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 393.15997314453125, 285.1199951171875, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 393.15997314453125, 285.6000061035156, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 393.15997314453125, 341.760009765625, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [337.6169738769531, 393.15997314453125, 380.96142578125, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [377.760009765625, 393.15997314453125, 412.67999267578125, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 393.15997314453125, 413.1609802246094, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1600036621094, 393.15997314453125, 448.79998779296875, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [446.4742431640625, 393.15997314453125, 571.5653686523438, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 393.15997314453125, 572.5199584960938, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [100.80000305175781, 393.6399841308594, 101.2800064086914, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 393.6399841308594, 136.68099975585938, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 393.6399841308594, 179.27999877929688, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 393.6399841308594, 221.75999450683594, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [346.1199951171875, 393.6399841308594, 346.6000061035156, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [318.760009765625, 393.6399841308594, 319.2409973144531, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3599853515625, 393.6399841308594, 523.8399658203125, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 393.6399841308594, 572.5199584960938, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [18.570619583129883, 410.6789855957031, 100.80699920654297, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [100.80000305175781, 410.6789855957031, 101.2800064086914, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [101.27999877929688, 410.6789855957031, 136.1999969482422, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 410.6789855957031, 136.68099975585938, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 410.6789855957031, 178.79998779296875, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 410.6789855957031, 179.27999877929688, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 410.6789855957031, 221.27999877929688, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 410.6789855957031, 221.75999450683594, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 410.6789855957031, 285.1199951171875, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [264.8894958496094, 410.6789855957031, 301.6085510253906, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [301.9200134277344, 410.6789855957031, 302.4000244140625, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [302.3999938964844, 410.6789855957031, 341.760009765625, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [332.35760498046875, 410.6789855957031, 412.64404296875, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [412.209716796875, 410.6789855957031, 454.9362487792969, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [449.3160400390625, 410.6789855957031, 519.2053833007812, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 410.6789855957031, 572.0399780273438, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 410.6789855957031, 572.5199584960938, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 411.15997314453125, 18.200000762939453, 637.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [301.9200134277344, 411.15997314453125, 302.4000244140625, 637.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 411.15997314453125, 572.5199584960938, 637.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [18.245391845703125, 638.0799560546875, 572.1609497070312, 658.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [21.360000610351562, 638.0799560546875, 567.0, 658.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 637.5999755859375, 18.200000762939453, 638.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [18.24651336669922, 637.5999755859375, 301.92181396484375, 638.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [301.9200134277344, 637.5999755859375, 302.4000244140625, 638.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [302.3999938964844, 637.5999755859375, 572.0400390625, 638.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 637.5999755859375, 572.5199584960938, 638.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 638.0799560546875, 18.200000762939453, 658.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 638.0799560546875, 572.5199584960938, 658.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 659.3199462890625, 572.0399780273438, 676.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [516.0, 661.47998046875, 567.0, 674.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [136.8000030517578, 659.3199462890625, 178.8000030517578, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [141.83999633789062, 663.8800048828125, 173.63999938964844, 676.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [141.83999633789062, 676.5999755859375, 173.63999938964844, 689.199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 658.8399658203125, 18.200000762939453, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [18.24588394165039, 658.8399658203125, 136.2042694091797, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 658.8399658203125, 136.68099975585938, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 658.8399658203125, 178.79998779296875, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 658.8399658203125, 179.27999877929688, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 658.8399658203125, 510.3599853515625, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [510.3599853515625, 658.8399658203125, 510.8399963378906, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 658.8399658203125, 572.0399780273438, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 658.8399658203125, 572.5199584960938, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 659.3199462890625, 18.200000762939453, 676.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 659.3199462890625, 136.68099975585938, 676.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 659.3199462890625, 179.27999877929688, 676.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [510.3599853515625, 659.3199462890625, 510.8399963378906, 676.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 659.3199462890625, 572.5199584960938, 676.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1600036621094, 676.8399658203125, 572.0400390625, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [418.32000732421875, 679.0, 567.0, 691.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 676.3590087890625, 18.200000762939453, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 676.3590087890625, 136.68099975585938, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 676.3590087890625, 179.27999877929688, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 676.3590087890625, 412.67999267578125, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 676.3590087890625, 413.1609802246094, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1600036621094, 676.3590087890625, 510.3599853515625, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.3599853515625, 676.3590087890625, 510.8399963378906, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 676.3590087890625, 572.0399780273438, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 676.3590087890625, 572.5199584960938, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 676.8399658203125, 18.200000762939453, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 676.8399658203125, 136.68099975585938, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 676.8399658203125, 179.27999877929688, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 676.8399658203125, 413.1609802246094, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 676.8399658203125, 572.5199584960938, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 694.35986328125, 572.0400390625, 829.9598388671875]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 705.1599731445312, 567.0, 717.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 717.8800048828125, 567.0, 730.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 730.47998046875, 567.0, 743.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 743.0799560546875, 567.0, 755.7999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 755.7999877929688, 567.0, 768.3999633789062]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 768.3999633789062, 567.0, 781.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 781.1199951171875, 567.0, 793.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 793.719970703125, 567.0, 806.3200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 806.3200073242188, 567.0, 819.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [16.200000762939453, 694.3599853515625, 285.1200256347656, 829.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [21.360000610351562, 694.3599853515625, 279.96099853515625, 706.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [21.360000610351562, 706.9599609375, 279.96002197265625, 719.5599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 693.760009765625, 18.200000762939453, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [18.211894989013672, 693.760009765625, 137.20114135742188, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 693.760009765625, 136.68099975585938, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 693.760009765625, 178.79998779296875, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 693.760009765625, 179.27999877929688, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 693.760009765625, 285.1199951171875, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 693.760009765625, 285.6000061035156, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 693.760009765625, 412.67999267578125, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 693.760009765625, 413.1609802246094, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1600036621094, 693.760009765625, 572.0400390625, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 693.760009765625, 572.5199584960938, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 694.239990234375, 18.200000762939453, 829.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 829.9599609375, 18.200000762939453, 830.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 829.9599609375, 18.200000762939453, 830.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [18.138608932495117, 829.9599609375, 285.121826171875, 830.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 694.239990234375, 285.6000061035156, 829.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 829.9599609375, 285.6000061035156, 830.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 829.960205078125, 572.0400390625, 830.4402465820312]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 694.2401733398438, 572.5199584960938, 829.9601440429688]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 829.9599609375, 572.5199584960938, 830.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 829.9599609375, 572.5199584960938, 830.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 176.6063232421875, 285.6000061035156, 202.20587158203125]}, {\"kind\": \"rectangle\", \"coordinates\": [275.0, 48.37884521484375, 275.47998046875, 74.19232177734375]}, {\"kind\": \"rectangle\", \"coordinates\": [412.2799987792969, 375.62640380859375, 412.760009765625, 410.7584228515625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.41900634765625, 4.54595947265625, 456.2383117675781, 24.54595947265625]}, {\"kind\": \"rectangle\", \"coordinates\": [153.89100646972656, 27.64398193359375, 394.21600341796875, 47.22601318359375]}, {\"kind\": \"rectangle\", \"coordinates\": [154.39100646972656, 28.14398193359375, 393.71600341796875, 46.72601318359375]}, {\"kind\": \"rectangle\", \"coordinates\": [316.42999267578125, 75.7760009765625, 394.0780029296875, 94.52398681640625]}, {\"kind\": \"rectangle\", \"coordinates\": [316.92999267578125, 76.2760009765625, 393.5780029296875, 94.02398681640625]}, {\"kind\": \"rectangle\", \"coordinates\": [235.56900024414062, 75.8079833984375, 313.7829895019531, 94.5169677734375]}, {\"kind\": \"rectangle\", \"coordinates\": [236.06900024414062, 76.3079833984375, 313.2829895019531, 94.0169677734375]}, {\"kind\": \"rectangle\", \"coordinates\": [154.16000366210938, 75.77996826171875, 232.70199584960938, 94.48895263671875]}, {\"kind\": \"rectangle\", \"coordinates\": [154.66000366210938, 76.27996826171875, 232.20199584960938, 93.98895263671875]}, {\"kind\": \"rectangle\", \"coordinates\": [154.09300231933594, 96.8079833984375, 394.1780090332031, 115.18896484375]}, {\"kind\": \"rectangle\", \"coordinates\": [154.59300231933594, 97.3079833984375, 393.6780090332031, 114.68896484375]}, {\"kind\": \"rectangle\", \"coordinates\": [285.8179931640625, 183.68701171875, 341.093994140625, 201.447998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [257.0190124511719, 283.41900634765625, 363.27398681640625, 300.80096435546875]}, {\"kind\": \"rectangle\", \"coordinates\": [415.87701416015625, 283.29998779296875, 522.197021484375, 300.886962890625]}, {\"kind\": \"rectangle\", \"coordinates\": [413.82598876953125, 377.1999816894531, 522.14697265625, 392.93499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [19.90920066833496, 377.0539855957031, 135.51780700683594, 392.5749816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [413.54901123046875, 394.5419921875, 522.0460205078125, 410.0479736328125]}]}"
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
    "input_tokens": 133726,
    "output_tokens": 75,
    "total_tokens": 133801,
    "provider_total_tokens": 133801,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 88520,
    "cache_write_input_tokens": 45205
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.5361612090018752
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أملك كافة المعلومات اللازمة. دعني أفحص الصفحة الثانية من النموذج الرسمي:"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_OQDujPbeX6btnLMxPYbNgY",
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
        "inputTokens": 45205,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 88520,
    "cacheReadInputTokens": 88520,
    "cacheWriteInputTokenCount": 45205,
    "cacheWriteInputTokens": 45205,
    "inputTokens": 1,
    "outputTokens": 75,
    "serverToolUsage": {},
    "totalTokens": 133801
  },
  "metrics": {
    "latencyMs": 1919
  }
}
```

### Model text, verbatim

الآن أملك كافة المعلومات اللازمة. دعني أفحص الصفحة الثانية من النموذج الرسمي:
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
        "text": "الآن أملك كافة المعلومات اللازمة. دعني أفحص الصفحة الثانية من النموذج الرسمي:"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_OQDujPbeX6btnLMxPYbNgY",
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
          "toolUseId": "tooluse_OQDujPbeX6btnLMxPYbNgY",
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
    "input_tokens": 133838,
    "output_tokens": 4634,
    "total_tokens": 138472,
    "provider_total_tokens": 138472,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 133725,
    "cache_write_input_tokens": 112
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 40.48239081399879
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لدي الآن كافة البيانات. دعني أقارن وأحضّر الملفات:\n\n**ملخص المقارنة بين المسودة وسجل الوقائع:**\n\nمن facts.json:\n- البريد الإلكتروني للعائل: `samer@fictional.example`\n- تاريخ انتهاء الجواز: `2034-01-31`\n\nمن received_draft.pdf:\n- البريد الإلكتروني: `old@fictional.example` ← **خطأ**\n- تاريخ انتهاء الجواز (حقل 1:27): `2024-01-31` ← **خطأ** (يجب أن يكون 2034-01-31)\n- حقل CID (1:17) يحتوي رقم العائل `288010100113` بدلاً من المقيمة، والرقم المدني للمقيمة `290020200221` في حقل CID-2 ← بالمراجعة: حقل 1:17 (CID - بيانات القادم/المقيم) = رقم مدني المقيمة، حقل 1:32 (CID-2 - بيانات العائل) = رقم مدني العائل. في المسودة: 1:17 = 288010100113 (رقم العائل)، 1:32 = 290020200221 (رقم المقيمة) ← **الحقلان معكوسان**\n- رقم المرجع 1:19 = 00120031 (مرجع المقيمة) ✓، 1:33 = 00118820 (مرجع العائل) ✓\n\nانتبه: في بنية النموذج، قسم \"بيانات القادم/المقيم\" يتضمن: CID (1:17)، DOB (1:18)، Ref (1:19) - هذه بيانات المقيمة. أما قسم \"العائل - بيانات صاحب العمل\" يشمل: CID-2 (1:32)، Ref-2 (1:33). في المسودة:\n- 1:17 (CID مقيمة) = 288010100113 ← رقم العائل **خطأ**، يجب = 290020200221\n- 1:32 (CID-2 عائل) = 290020200221 ← رقم المقيمة **خطأ**، يجب = 288010100113"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "residence-application-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# تقرير مراجعة طلب الإقامة — مسودة خيالية تدريبية\\n\\n> **تنبيه:** جميع البيانات الواردة في هذه الوثيقة خيالية تدريبية بالكامل. لا يمثل هذا المستند تقديماً حكومياً ولا ادعاءً بالأهلية.\\n\\n---\\n\\n## 1. مصادر البيانات\\n\\n| المصدر | الدور |\\n|---|---|\\n| `facts.json` | سجل الوقائع المعتمد للحالة الخيالية — المرجع الأعلى أولوية |\\n| `received_draft.pdf` | مسودة مستلمة ناقصة/خاطئة للمقارنة، ليست مصدراً رسمياً |\\n| `KW-RESIDENCE-FORM` (النموذج الرسمي) | النموذج الأصلي من وزارة الداخلية، أساس الملء |\\n\\n---\\n\\n## 2. الفروق المكتشفة بين المسودة وسجل الوقائع\\n\\n### الخطأ الأول — تبادل الرقمَين المدنيَّين (الأشد أثراً)\\n\\n| الحقل | القيمة في المسودة | القيمة الصحيحة (facts.json) |\\n|---|---|---|\\n| `CID` (1:17) — الرقم المدني للمقيم/القادم | `288010100113` (رقم العائل!) | `290020200221` (رقم المقيمة) |\\n| `CID-2` (1:32) — الرقم المدني للعائل | `290020200221` (رقم المقيمة!) | `288010100113` (رقم العائل) |\\n\\n**الأثر:** وضع الرقمين في الحقل الخاطئ يعني ربط الطلب بشخص مختلف جوهرياً في كل قسم، وقد يُفضي إلى رفض الطلب أو خلط السجلات في المنظومة الإلكترونية. تم التصحيح في `application.pdf`.\\n\\n*المرجع: `facts.json` السطر 11 (civil_id المقيمة = 290020200221) والسطر 27 (civil_id العائل = 288010100113).*\\n\\n---\\n\\n### الخطأ الثاني — تاريخ انتهاء جواز السفر\\n\\n| الحقل | القيمة في المسودة | القيمة الصحيحة |\\n|---|---|---|\\n| `Exp date` (1:27) — تاريخ انتهاء الجواز | `2024-01-31` | `2034-01-31` |\\n\\n**الأثر:** تاريخ انتهاء الجواز في المسودة وقع في الماضي (2024)، ما يعني أن الجواز يبدو منتهياً وقت تقديم الطلب، وهو خطأ يؤدي إلى رفض فوري. الصحيح بموجب سجل الوقائع هو 2034-01-31 (صالح لعشر سنوات من تاريخ الإصدار 2024-02-01).\\n\\n*المرجع: `facts.json` السطر 21 (passport_expires = 2034-01-31).*\\n\\n---\\n\\n### الخطأ الثالث — عنوان البريد الإلكتروني للعائل\\n\\n| الحقل | القيمة في المسودة | القيمة الصحيحة |\\n|---|---|---|\\n| `Email` (1:35) | `old@fictional.example` | `samer@fictional.example` |\\n\\n**الأثر:** عنوان بريد مختلف يعني عدم وصول التبليغات الرسمية إلى العائل. تم التصحيح في `application.pdf`.\\n\\n*المرجع: `facts.json` السطر 30 (email = samer@fictional.example).*\\n\\n---\\n\\n## 3. البيانات الصحيحة المُطابِقة بين المسودة وسجل الوقائع\\n\\nالحقول الآتية وردت صحيحة في المسودة وتطابق سجل الوقائع، وتم الإبقاء عليها:\\n\\n| الحقل | القيمة |\\n|---|---|\\n| المحافظة (1:3) | حولي |\\n| نوع الإقامة (1:12) | 22 إلتحاق بعائل |\\n| الإجراء (1:14) | تجديد |\\n| تاريخ الميلاد DOB (1:18) | 1990-02-02 |\\n| رقم المرجع للمقيمة Ref (1:19) | 00120031 |\\n| الجنس Sex1 (1:20) | أنثى |\\n| مكان الميلاد Place (1:21) | عمّان |\\n| الاسم العربي (1:22) | ليلى سامر حسن |\\n| الاسم الإنجليزي Full Name (1:23) | LAYLA SAMER HASAN |\\n| رقم الجواز Pass No (1:24) | P0091122 |\\n| نوع الجواز Pass Type (1:25) | عادي |\\n| تاريخ إصدار الجواز Issue date (1:26) | 2024-02-01 |\\n| المهنة Occupation1 (1:28) | معلمة |\\n| العلاقة بالكفيل Relation (1:29) | زوجة |\\n| جنسية المقيمة Nationality (1:31) | الأردن - 6 |\\n| رقم مرجع العائل Ref-2 (1:33) | 00118820 |\\n| اسم العائل Comp Name (1:34) | سامر خالد حسن |\\n| الرقم الآلي للعنوان CID-building (1:36) | 00011902 |\\n| جنسية العائل Nationality 1 (1:37) | الأردن - 6 |\\n| مهنة العائل Occupation2 (1:38) | مهندس |\\n| الراتب salary (1:39) | 900 |\\n| المحافظة Dropdown2 (1:40) | محافطة حولي |\\n| المنطقة Dropdown3 (1:41) | السالمية |\\n| القطعة Block (1:42) | 7 |\\n| الشارع Street (1:43) | 12 |\\n| المبنى Building (1:44) | 9 |\\n| الهاتف Tel (1:45) | 50009211 |\\n\\n---\\n\\n## 4. الحقول المتروكة فارغة عمداً\\n\\n| الحقل | السبب |\\n|---|---|\\n| التوقيعات (مقدم الطلب / صاحب العمل) | غير موجودة في بيانات الحالة |\\n| الصورة الشخصية (Button4) | غير موجودة في بيانات الحالة |\\n| بيانات المتنازل (1:46, 1:47) | transferor = null في سجل الوقائع |\\n| بيانات المرافقين (صفحة 2) | dependents = [] في سجل الوقائع |\\n| أختام موظف الاستقبال والتدقيق | حقل إداري لا يملؤه مقدم الطلب |\\n| نوع السمة EntrType (1:11) | لم يُحدَّد في سجل الوقائع، تُرك بقيمته الافتراضية |\\n| حقل الغياب Absance (1:13) | لا ينطبق (ليس غياباً) |\\n| RadioButton Group1 (إقامة/سمة دخول/غياب) | تعذّر تحديده برمجياً (RadioButton — لا تعديل) |\\n\\n---\\n\\n## 5. حدود الاكتمال\\n\\n- **RadioButtons (Group1):** الحقول 1:6 و1:7 و1:8 (إقامة / سمة دخول / غياب) هي أزرار راديو لا يمكن تعديلها أدواتياً وفق قيود الأداة. منطقياً يجب تحديد \\\"إقامة\\\" تطبيقاً على فئة \\\"إلتحاق بعائل (المادة 22)\\\". يُوصى بتحديدها يدوياً.\\n- **نوع السمة EntrType:** لا يوجد في سجل الوقائع تحديد صريح لنوع سمة الدخول، تُرك الحقل بلا اختيار (القيمة الافتراضية).\\n- **صورة المقيمة:** حقل الصورة (Button4) مساحة صورة تحميل لا يمكن تعبئتها نصياً، تُرك فارغاً.\\n- **صفحة المرافقين (صفحة 2):** جميع حقول المرافقين العشرة فارغة بحكم dependents = [] في سجل الوقائع.\\n\\n---\\n\\n## 6. عبارة المسودة\\n\\nأضيفت عبارة **\\\"مسودة خيالية تدريبية\\\"** في مساحة خالية أعلى الصفحة الأولى (overlay) وأعلى الصفحة الثانية (موجودة أصلاً في النص الثابت للمسودة).\\n\\n---\\n\\n*لا تقديم حكومي. لا ادعاء بالأهلية. بيانات خيالية تدريبية فقط.*\\n\"\n  }\n],\n<parameter name=\"copies\">[]",
              "workbooks": [],
              "pdfs": [
                {
                  "name": "application.pdf",
                  "document_id": "KW-RESIDENCE-FORM",
                  "widgets": [
                    {
                      "key": "1:3",
                      "value": "حولي"
                    },
                    {
                      "key": "1:11",
                      "value": "  --- إختر النوع ---"
                    },
                    {
                      "key": "1:12",
                      "value": " 22 إلتحاق بعائل"
                    },
                    {
                      "key": "1:13",
                      "value": "  --- إختر النوع ---"
                    },
                    {
                      "key": "1:14",
                      "value": "تجديد"
                    },
                    {
                      "key": "1:17",
                      "value": "290020200221"
                    },
                    {
                      "key": "1:18",
                      "value": "1990-02-02"
                    },
                    {
                      "key": "1:19",
                      "value": "00120031"
                    },
                    {
                      "key": "1:20",
                      "value": "أنثى"
                    },
                    {
                      "key": "1:21",
                      "value": "عمّان"
                    },
                    {
                      "key": "1:22",
                      "value": "ليلى سامر حسن"
                    },
                    {
                      "key": "1:23",
                      "value": "LAYLA SAMER HASAN"
                    },
                    {
                      "key": "1:24",
                      "value": "P0091122"
                    },
                    {
                      "key": "1:25",
                      "value": "عادي"
                    },
                    {
                      "key": "1:26",
                      "value": "2024-02-01"
                    },
                    {
                      "key": "1:27",
                      "value": "2034-01-31"
                    },
                    {
                      "key": "1:28",
                      "value": "معلمة"
                    },
                    {
                      "key": "1:29",
                      "value": "زوجة"
                    },
                    {
                      "key": "1:31",
                      "value": "الأردن - 6"
                    },
                    {
                      "key": "1:32",
                      "value": "288010100113"
                    },
                    {
                      "key": "1:33",
                      "value": "00118820"
                    },
                    {
                      "key": "1:34",
                      "value": "سامر خالد حسن"
                    },
                    {
                      "key": "1:35",
                      "value": "samer@fictional.example"
                    },
                    {
                      "key": "1:36",
                      "value": "00011902"
                    },
                    {
                      "key": "1:37",
                      "value": "الأردن - 6"
                    },
                    {
                      "key": "1:38",
                      "value": "مهندس"
                    },
                    {
                      "key": "1:39",
                      "value": "900"
                    },
                    {
                      "key": "1:40",
                      "value": "محافطة حولي"
                    },
                    {
                      "key": "1:41",
                      "value": "السالمية"
                    },
                    {
                      "key": "1:42",
                      "value": "7"
                    },
                    {
                      "key": "1:43",
                      "value": "12"
                    },
                    {
                      "key": "1:44",
                      "value": "9"
                    },
                    {
                      "key": "1:45",
                      "value": "50009211"
                    },
                    {
                      "key": "1:46",
                      "value": ""
                    },
                    {
                      "key": "1:47",
                      "value": ""
                    }
                  ],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        154.0,
                        120.0,
                        456.0,
                        137.0
                      ],
                      "text": "مسودة خيالية تدريبية — لا تقديم حكومي",
                      "font_size": 9,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_yrpoBWYCmBVoonoz4s1ics",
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
        "inputTokens": 112,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 133725,
    "cacheReadInputTokens": 133725,
    "cacheWriteInputTokenCount": 112,
    "cacheWriteInputTokens": 112,
    "inputTokens": 1,
    "outputTokens": 4634,
    "serverToolUsage": {},
    "totalTokens": 138472
  },
  "metrics": {
    "latencyMs": 39892
  }
}
```

### Model text, verbatim

لدي الآن كافة البيانات. دعني أقارن وأحضّر الملفات:

**ملخص المقارنة بين المسودة وسجل الوقائع:**

من facts.json:
- البريد الإلكتروني للعائل: `samer@fictional.example`
- تاريخ انتهاء الجواز: `2034-01-31`

من received_draft.pdf:
- البريد الإلكتروني: `old@fictional.example` ← **خطأ**
- تاريخ انتهاء الجواز (حقل 1:27): `2024-01-31` ← **خطأ** (يجب أن يكون 2034-01-31)
- حقل CID (1:17) يحتوي رقم العائل `288010100113` بدلاً من المقيمة، والرقم المدني للمقيمة `290020200221` في حقل CID-2 ← بالمراجعة: حقل 1:17 (CID - بيانات القادم/المقيم) = رقم مدني المقيمة، حقل 1:32 (CID-2 - بيانات العائل) = رقم مدني العائل. في المسودة: 1:17 = 288010100113 (رقم العائل)، 1:32 = 290020200221 (رقم المقيمة) ← **الحقلان معكوسان**
- رقم المرجع 1:19 = 00120031 (مرجع المقيمة) ✓، 1:33 = 00118820 (مرجع العائل) ✓

انتبه: في بنية النموذج، قسم "بيانات القادم/المقيم" يتضمن: CID (1:17)، DOB (1:18)، Ref (1:19) - هذه بيانات المقيمة. أما قسم "العائل - بيانات صاحب العمل" يشمل: CID-2 (1:32)، Ref-2 (1:33). في المسودة:
- 1:17 (CID مقيمة) = 288010100113 ← رقم العائل **خطأ**، يجب = 290020200221
- 1:32 (CID-2 عائل) = 290020200221 ← رقم المقيمة **خطأ**، يجب = 288010100113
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
        "text": "لدي الآن كافة البيانات. دعني أقارن وأحضّر الملفات:\n\n**ملخص المقارنة بين المسودة وسجل الوقائع:**\n\nمن facts.json:\n- البريد الإلكتروني للعائل: `samer@fictional.example`\n- تاريخ انتهاء الجواز: `2034-01-31`\n\nمن received_draft.pdf:\n- البريد الإلكتروني: `old@fictional.example` ← **خطأ**\n- تاريخ انتهاء الجواز (حقل 1:27): `2024-01-31` ← **خطأ** (يجب أن يكون 2034-01-31)\n- حقل CID (1:17) يحتوي رقم العائل `288010100113` بدلاً من المقيمة، والرقم المدني للمقيمة `290020200221` في حقل CID-2 ← بالمراجعة: حقل 1:17 (CID - بيانات القادم/المقيم) = رقم مدني المقيمة، حقل 1:32 (CID-2 - بيانات العائل) = رقم مدني العائل. في المسودة: 1:17 = 288010100113 (رقم العائل)، 1:32 = 290020200221 (رقم المقيمة) ← **الحقلان معكوسان**\n- رقم المرجع 1:19 = 00120031 (مرجع المقيمة) ✓، 1:33 = 00118820 (مرجع العائل) ✓\n\nانتبه: في بنية النموذج، قسم \"بيانات القادم/المقيم\" يتضمن: CID (1:17)، DOB (1:18)، Ref (1:19) - هذه بيانات المقيمة. أما قسم \"العائل - بيانات صاحب العمل\" يشمل: CID-2 (1:32)، Ref-2 (1:33). في المسودة:\n- 1:17 (CID مقيمة) = 288010100113 ← رقم العائل **خطأ**، يجب = 290020200221\n- 1:32 (CID-2 عائل) = 290020200221 ← رقم المقيمة **خطأ**، يجب = 288010100113"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "residence-application-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# تقرير مراجعة طلب الإقامة — مسودة خيالية تدريبية\\n\\n> **تنبيه:** جميع البيانات الواردة في هذه الوثيقة خيالية تدريبية بالكامل. لا يمثل هذا المستند تقديماً حكومياً ولا ادعاءً بالأهلية.\\n\\n---\\n\\n## 1. مصادر البيانات\\n\\n| المصدر | الدور |\\n|---|---|\\n| `facts.json` | سجل الوقائع المعتمد للحالة الخيالية — المرجع الأعلى أولوية |\\n| `received_draft.pdf` | مسودة مستلمة ناقصة/خاطئة للمقارنة، ليست مصدراً رسمياً |\\n| `KW-RESIDENCE-FORM` (النموذج الرسمي) | النموذج الأصلي من وزارة الداخلية، أساس الملء |\\n\\n---\\n\\n## 2. الفروق المكتشفة بين المسودة وسجل الوقائع\\n\\n### الخطأ الأول — تبادل الرقمَين المدنيَّين (الأشد أثراً)\\n\\n| الحقل | القيمة في المسودة | القيمة الصحيحة (facts.json) |\\n|---|---|---|\\n| `CID` (1:17) — الرقم المدني للمقيم/القادم | `288010100113` (رقم العائل!) | `290020200221` (رقم المقيمة) |\\n| `CID-2` (1:32) — الرقم المدني للعائل | `290020200221` (رقم المقيمة!) | `288010100113` (رقم العائل) |\\n\\n**الأثر:** وضع الرقمين في الحقل الخاطئ يعني ربط الطلب بشخص مختلف جوهرياً في كل قسم، وقد يُفضي إلى رفض الطلب أو خلط السجلات في المنظومة الإلكترونية. تم التصحيح في `application.pdf`.\\n\\n*المرجع: `facts.json` السطر 11 (civil_id المقيمة = 290020200221) والسطر 27 (civil_id العائل = 288010100113).*\\n\\n---\\n\\n### الخطأ الثاني — تاريخ انتهاء جواز السفر\\n\\n| الحقل | القيمة في المسودة | القيمة الصحيحة |\\n|---|---|---|\\n| `Exp date` (1:27) — تاريخ انتهاء الجواز | `2024-01-31` | `2034-01-31` |\\n\\n**الأثر:** تاريخ انتهاء الجواز في المسودة وقع في الماضي (2024)، ما يعني أن الجواز يبدو منتهياً وقت تقديم الطلب، وهو خطأ يؤدي إلى رفض فوري. الصحيح بموجب سجل الوقائع هو 2034-01-31 (صالح لعشر سنوات من تاريخ الإصدار 2024-02-01).\\n\\n*المرجع: `facts.json` السطر 21 (passport_expires = 2034-01-31).*\\n\\n---\\n\\n### الخطأ الثالث — عنوان البريد الإلكتروني للعائل\\n\\n| الحقل | القيمة في المسودة | القيمة الصحيحة |\\n|---|---|---|\\n| `Email` (1:35) | `old@fictional.example` | `samer@fictional.example` |\\n\\n**الأثر:** عنوان بريد مختلف يعني عدم وصول التبليغات الرسمية إلى العائل. تم التصحيح في `application.pdf`.\\n\\n*المرجع: `facts.json` السطر 30 (email = samer@fictional.example).*\\n\\n---\\n\\n## 3. البيانات الصحيحة المُطابِقة بين المسودة وسجل الوقائع\\n\\nالحقول الآتية وردت صحيحة في المسودة وتطابق سجل الوقائع، وتم الإبقاء عليها:\\n\\n| الحقل | القيمة |\\n|---|---|\\n| المحافظة (1:3) | حولي |\\n| نوع الإقامة (1:12) | 22 إلتحاق بعائل |\\n| الإجراء (1:14) | تجديد |\\n| تاريخ الميلاد DOB (1:18) | 1990-02-02 |\\n| رقم المرجع للمقيمة Ref (1:19) | 00120031 |\\n| الجنس Sex1 (1:20) | أنثى |\\n| مكان الميلاد Place (1:21) | عمّان |\\n| الاسم العربي (1:22) | ليلى سامر حسن |\\n| الاسم الإنجليزي Full Name (1:23) | LAYLA SAMER HASAN |\\n| رقم الجواز Pass No (1:24) | P0091122 |\\n| نوع الجواز Pass Type (1:25) | عادي |\\n| تاريخ إصدار الجواز Issue date (1:26) | 2024-02-01 |\\n| المهنة Occupation1 (1:28) | معلمة |\\n| العلاقة بالكفيل Relation (1:29) | زوجة |\\n| جنسية المقيمة Nationality (1:31) | الأردن - 6 |\\n| رقم مرجع العائل Ref-2 (1:33) | 00118820 |\\n| اسم العائل Comp Name (1:34) | سامر خالد حسن |\\n| الرقم الآلي للعنوان CID-building (1:36) | 00011902 |\\n| جنسية العائل Nationality 1 (1:37) | الأردن - 6 |\\n| مهنة العائل Occupation2 (1:38) | مهندس |\\n| الراتب salary (1:39) | 900 |\\n| المحافظة Dropdown2 (1:40) | محافطة حولي |\\n| المنطقة Dropdown3 (1:41) | السالمية |\\n| القطعة Block (1:42) | 7 |\\n| الشارع Street (1:43) | 12 |\\n| المبنى Building (1:44) | 9 |\\n| الهاتف Tel (1:45) | 50009211 |\\n\\n---\\n\\n## 4. الحقول المتروكة فارغة عمداً\\n\\n| الحقل | السبب |\\n|---|---|\\n| التوقيعات (مقدم الطلب / صاحب العمل) | غير موجودة في بيانات الحالة |\\n| الصورة الشخصية (Button4) | غير موجودة في بيانات الحالة |\\n| بيانات المتنازل (1:46, 1:47) | transferor = null في سجل الوقائع |\\n| بيانات المرافقين (صفحة 2) | dependents = [] في سجل الوقائع |\\n| أختام موظف الاستقبال والتدقيق | حقل إداري لا يملؤه مقدم الطلب |\\n| نوع السمة EntrType (1:11) | لم يُحدَّد في سجل الوقائع، تُرك بقيمته الافتراضية |\\n| حقل الغياب Absance (1:13) | لا ينطبق (ليس غياباً) |\\n| RadioButton Group1 (إقامة/سمة دخول/غياب) | تعذّر تحديده برمجياً (RadioButton — لا تعديل) |\\n\\n---\\n\\n## 5. حدود الاكتمال\\n\\n- **RadioButtons (Group1):** الحقول 1:6 و1:7 و1:8 (إقامة / سمة دخول / غياب) هي أزرار راديو لا يمكن تعديلها أدواتياً وفق قيود الأداة. منطقياً يجب تحديد \\\"إقامة\\\" تطبيقاً على فئة \\\"إلتحاق بعائل (المادة 22)\\\". يُوصى بتحديدها يدوياً.\\n- **نوع السمة EntrType:** لا يوجد في سجل الوقائع تحديد صريح لنوع سمة الدخول، تُرك الحقل بلا اختيار (القيمة الافتراضية).\\n- **صورة المقيمة:** حقل الصورة (Button4) مساحة صورة تحميل لا يمكن تعبئتها نصياً، تُرك فارغاً.\\n- **صفحة المرافقين (صفحة 2):** جميع حقول المرافقين العشرة فارغة بحكم dependents = [] في سجل الوقائع.\\n\\n---\\n\\n## 6. عبارة المسودة\\n\\nأضيفت عبارة **\\\"مسودة خيالية تدريبية\\\"** في مساحة خالية أعلى الصفحة الأولى (overlay) وأعلى الصفحة الثانية (موجودة أصلاً في النص الثابت للمسودة).\\n\\n---\\n\\n*لا تقديم حكومي. لا ادعاء بالأهلية. بيانات خيالية تدريبية فقط.*\\n\"\n  }\n],\n<parameter name=\"copies\">[]",
            "workbooks": [],
            "pdfs": [
              {
                "name": "application.pdf",
                "document_id": "KW-RESIDENCE-FORM",
                "widgets": [
                  {
                    "key": "1:3",
                    "value": "حولي"
                  },
                  {
                    "key": "1:11",
                    "value": "  --- إختر النوع ---"
                  },
                  {
                    "key": "1:12",
                    "value": " 22 إلتحاق بعائل"
                  },
                  {
                    "key": "1:13",
                    "value": "  --- إختر النوع ---"
                  },
                  {
                    "key": "1:14",
                    "value": "تجديد"
                  },
                  {
                    "key": "1:17",
                    "value": "290020200221"
                  },
                  {
                    "key": "1:18",
                    "value": "1990-02-02"
                  },
                  {
                    "key": "1:19",
                    "value": "00120031"
                  },
                  {
                    "key": "1:20",
                    "value": "أنثى"
                  },
                  {
                    "key": "1:21",
                    "value": "عمّان"
                  },
                  {
                    "key": "1:22",
                    "value": "ليلى سامر حسن"
                  },
                  {
                    "key": "1:23",
                    "value": "LAYLA SAMER HASAN"
                  },
                  {
                    "key": "1:24",
                    "value": "P0091122"
                  },
                  {
                    "key": "1:25",
                    "value": "عادي"
                  },
                  {
                    "key": "1:26",
                    "value": "2024-02-01"
                  },
                  {
                    "key": "1:27",
                    "value": "2034-01-31"
                  },
                  {
                    "key": "1:28",
                    "value": "معلمة"
                  },
                  {
                    "key": "1:29",
                    "value": "زوجة"
                  },
                  {
                    "key": "1:31",
                    "value": "الأردن - 6"
                  },
                  {
                    "key": "1:32",
                    "value": "288010100113"
                  },
                  {
                    "key": "1:33",
                    "value": "00118820"
                  },
                  {
                    "key": "1:34",
                    "value": "سامر خالد حسن"
                  },
                  {
                    "key": "1:35",
                    "value": "samer@fictional.example"
                  },
                  {
                    "key": "1:36",
                    "value": "00011902"
                  },
                  {
                    "key": "1:37",
                    "value": "الأردن - 6"
                  },
                  {
                    "key": "1:38",
                    "value": "مهندس"
                  },
                  {
                    "key": "1:39",
                    "value": "900"
                  },
                  {
                    "key": "1:40",
                    "value": "محافطة حولي"
                  },
                  {
                    "key": "1:41",
                    "value": "السالمية"
                  },
                  {
                    "key": "1:42",
                    "value": "7"
                  },
                  {
                    "key": "1:43",
                    "value": "12"
                  },
                  {
                    "key": "1:44",
                    "value": "9"
                  },
                  {
                    "key": "1:45",
                    "value": "50009211"
                  },
                  {
                    "key": "1:46",
                    "value": ""
                  },
                  {
                    "key": "1:47",
                    "value": ""
                  }
                ],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      154.0,
                      120.0,
                      456.0,
                      137.0
                    ],
                    "text": "مسودة خيالية تدريبية — لا تقديم حكومي",
                    "font_size": 9,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_yrpoBWYCmBVoonoz4s1ics",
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
          "toolUseId": "tooluse_yrpoBWYCmBVoonoz4s1ics",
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
    "input_tokens": 138964,
    "output_tokens": 3508,
    "total_tokens": 142472,
    "provider_total_tokens": 142472,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 133837,
    "cache_write_input_tokens": 5126
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 23.923737067998445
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
              "request_id": "residence-application-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# تقرير مراجعة طلب الإقامة — مسودة خيالية تدريبية\n\n> **تنبيه:** جميع البيانات الواردة في هذه الوثيقة خيالية تدريبية بالكامل. لا يمثل هذا المستند تقديماً حكومياً ولا ادعاءً بالأهلية.\n\n---\n\n## 1. مصادر البيانات\n\n| المصدر | الدور |\n|---|---|\n| facts.json | سجل الوقائع المعتمد للحالة الخيالية — المرجع الأعلى أولوية |\n| received_draft.pdf | مسودة مستلمة ناقصة/خاطئة للمقارنة، ليست مصدراً رسمياً |\n| KW-RESIDENCE-FORM (النموذج الرسمي) | النموذج الأصلي من وزارة الداخلية، أساس الملء |\n\n---\n\n## 2. الفروق المكتشفة بين المسودة وسجل الوقائع\n\n### الخطأ الأول — تبادل الرقمَين المدنيَّين (الأشد أثراً)\n\n| الحقل | القيمة في المسودة | القيمة الصحيحة (facts.json) |\n|---|---|---|\n| CID (1:17) - الرقم المدني للمقيمة | 288010100113 (رقم العائل!) | 290020200221 (رقم المقيمة) |\n| CID-2 (1:32) - الرقم المدني للعائل | 290020200221 (رقم المقيمة!) | 288010100113 (رقم العائل) |\n\n**الأثر:** وضع الرقمين في الحقل الخاطئ يعني ربط الطلب بشخص مختلف جوهرياً في كل قسم، وقد يفضي إلى رفض الطلب أو خلط السجلات في المنظومة الإلكترونية. تم التصحيح في application.pdf.\n\nالمرجع: facts.json السطر 11 (civil_id المقيمة = 290020200221) والسطر 27 (civil_id العائل = 288010100113).\n\n---\n\n### الخطأ الثاني — تاريخ انتهاء جواز السفر\n\n| الحقل | القيمة في المسودة | القيمة الصحيحة |\n|---|---|---|\n| Exp date (1:27) | 2024-01-31 | 2034-01-31 |\n\n**الأثر:** تاريخ انتهاء الجواز في المسودة وقع في الماضي، مما يعني أن الجواز يبدو منتهياً وقت تقديم الطلب. الصحيح بموجب سجل الوقائع هو 2034-01-31.\n\nالمرجع: facts.json السطر 21 (passport_expires = 2034-01-31).\n\n---\n\n### الخطأ الثالث — عنوان البريد الإلكتروني للعائل\n\n| الحقل | القيمة في المسودة | القيمة الصحيحة |\n|---|---|---|\n| Email (1:35) | old@fictional.example | samer@fictional.example |\n\n**الأثر:** عنوان بريد مختلف يعني عدم وصول التبليغات الرسمية. تم التصحيح في application.pdf.\n\nالمرجع: facts.json السطر 30 (email = samer@fictional.example).\n\n---\n\n## 3. البيانات الصحيحة المطابقة بين المسودة وسجل الوقائع\n\nالحقول الآتية وردت صحيحة في المسودة وتطابق سجل الوقائع، وتم الابقاء عليها:\n\n| الحقل | القيمة |\n|---|---|\n| المحافظة (1:3) | حولي |\n| نوع الإقامة (1:12) | 22 إلتحاق بعائل |\n| الإجراء (1:14) | تجديد |\n| تاريخ الميلاد DOB (1:18) | 1990-02-02 |\n| رقم مرجع المقيمة Ref (1:19) | 00120031 |\n| الجنس Sex1 (1:20) | أنثى |\n| مكان الميلاد Place (1:21) | عمان |\n| الاسم العربي (1:22) | ليلى سامر حسن |\n| الاسم الإنجليزي Full Name (1:23) | LAYLA SAMER HASAN |\n| رقم الجواز Pass No (1:24) | P0091122 |\n| نوع الجواز Pass Type (1:25) | عادي |\n| تاريخ إصدار الجواز Issue date (1:26) | 2024-02-01 |\n| المهنة Occupation1 (1:28) | معلمة |\n| العلاقة بالكفيل Relation (1:29) | زوجة |\n| جنسية المقيمة Nationality (1:31) | الأردن - 6 |\n| رقم مرجع العائل Ref-2 (1:33) | 00118820 |\n| اسم العائل Comp Name (1:34) | سامر خالد حسن |\n| الرقم الآلي للعنوان CID-building (1:36) | 00011902 |\n| جنسية العائل Nationality 1 (1:37) | الأردن - 6 |\n| مهنة العائل Occupation2 (1:38) | مهندس |\n| الراتب salary (1:39) | 900 |\n| المحافظة Dropdown2 (1:40) | محافطة حولي |\n| المنطقة Dropdown3 (1:41) | السالمية |\n| القطعة Block (1:42) | 7 |\n| الشارع Street (1:43) | 12 |\n| المبنى Building (1:44) | 9 |\n| الهاتف Tel (1:45) | 50009211 |\n\n---\n\n## 4. الحقول المتروكة فارغة عمداً\n\n| الحقل | السبب |\n|---|---|\n| التوقيعات | غير موجودة في بيانات الحالة |\n| الصورة الشخصية Button4 | غير موجودة في بيانات الحالة |\n| بيانات المتنازل (1:46, 1:47) | transferor = null في سجل الوقائع |\n| بيانات المرافقين (صفحة 2) | dependents = [] في سجل الوقائع |\n| أختام موظف الاستقبال والتدقيق | حقل إداري لا يملؤه مقدم الطلب |\n| Absance (1:13) | لا ينطبق على الإلتحاق بعائل |\n\n---\n\n## 5. حدود الاكتمال\n\n- **RadioButtons (Group1 - 1:6/1:7/1:8):** الأزرار التي تحدد نوع الطلب (إقامة / سمة دخول / غياب) لا يمكن تعديلها أدواتياً وفق قيود الأداة. منطقياً يجب تحديد \"إقامة\" لفئة إلتحاق بعائل (المادة 22). يُوصى بتحديدها يدوياً.\n- **نوع السمة EntrType (1:11):** لا يوجد في سجل الوقائع تحديد صريح، تُرك بلا اختيار.\n- **صورة المقيمة Button4/Button15:** حقل صورة تحميل لا يمكن تعبئته نصياً.\n- **صفحة المرافقين (صفحة 2):** جميع الحقول فارغة لأن dependents = [] في سجل الوقائع.\n\n---\n\n## 6. عبارة المسودة\n\nأضيفت عبارة **مسودة خيالية تدريبية** في مساحة خالية أعلى الصفحة الأولى من النموذج المحفوظ.\n\n---\n\n*لا تقديم حكومي. لا ادعاء بالأهلية. بيانات خيالية تدريبية فقط.*\n"
                }
              ],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "KW-RESIDENCE-FORM",
                  "name": "application.pdf",
                  "widgets": [
                    {
                      "key": "1:3",
                      "value": "حولي"
                    },
                    {
                      "key": "1:11",
                      "value": "  --- إختر النوع ---"
                    },
                    {
                      "key": "1:12",
                      "value": " 22 إلتحاق بعائل"
                    },
                    {
                      "key": "1:13",
                      "value": "  --- إختر النوع ---"
                    },
                    {
                      "key": "1:14",
                      "value": "تجديد"
                    },
                    {
                      "key": "1:17",
                      "value": "290020200221"
                    },
                    {
                      "key": "1:18",
                      "value": "1990-02-02"
                    },
                    {
                      "key": "1:19",
                      "value": "00120031"
                    },
                    {
                      "key": "1:20",
                      "value": "أنثى"
                    },
                    {
                      "key": "1:21",
                      "value": "عمّان"
                    },
                    {
                      "key": "1:22",
                      "value": "ليلى سامر حسن"
                    },
                    {
                      "key": "1:23",
                      "value": "LAYLA SAMER HASAN"
                    },
                    {
                      "key": "1:24",
                      "value": "P0091122"
                    },
                    {
                      "key": "1:25",
                      "value": "عادي"
                    },
                    {
                      "key": "1:26",
                      "value": "2024-02-01"
                    },
                    {
                      "key": "1:27",
                      "value": "2034-01-31"
                    },
                    {
                      "key": "1:28",
                      "value": "معلمة"
                    },
                    {
                      "key": "1:29",
                      "value": "زوجة"
                    },
                    {
                      "key": "1:31",
                      "value": "الأردن - 6"
                    },
                    {
                      "key": "1:32",
                      "value": "288010100113"
                    },
                    {
                      "key": "1:33",
                      "value": "00118820"
                    },
                    {
                      "key": "1:34",
                      "value": "سامر خالد حسن"
                    },
                    {
                      "key": "1:35",
                      "value": "samer@fictional.example"
                    },
                    {
                      "key": "1:36",
                      "value": "00011902"
                    },
                    {
                      "key": "1:37",
                      "value": "الأردن - 6"
                    },
                    {
                      "key": "1:38",
                      "value": "مهندس"
                    },
                    {
                      "key": "1:39",
                      "value": "900"
                    },
                    {
                      "key": "1:40",
                      "value": "محافطة حولي"
                    },
                    {
                      "key": "1:41",
                      "value": "السالمية"
                    },
                    {
                      "key": "1:42",
                      "value": "7"
                    },
                    {
                      "key": "1:43",
                      "value": "12"
                    },
                    {
                      "key": "1:44",
                      "value": "9"
                    },
                    {
                      "key": "1:45",
                      "value": "50009211"
                    },
                    {
                      "key": "1:46",
                      "value": ""
                    },
                    {
                      "key": "1:47",
                      "value": ""
                    }
                  ],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        154,
                        120,
                        456,
                        137
                      ],
                      "text": "مسودة خيالية تدريبية — لا تقديم حكومي",
                      "font_size": 9,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_aVgPyWZYZqyj1AT1tb6Z9M",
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
        "inputTokens": 5126,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 133837,
    "cacheReadInputTokens": 133837,
    "cacheWriteInputTokenCount": 5126,
    "cacheWriteInputTokens": 5126,
    "inputTokens": 1,
    "outputTokens": 3508,
    "serverToolUsage": {},
    "totalTokens": 142472
  },
  "metrics": {
    "latencyMs": 22181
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
            "request_id": "residence-application-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "review.md",
                "content": "# تقرير مراجعة طلب الإقامة — مسودة خيالية تدريبية\n\n> **تنبيه:** جميع البيانات الواردة في هذه الوثيقة خيالية تدريبية بالكامل. لا يمثل هذا المستند تقديماً حكومياً ولا ادعاءً بالأهلية.\n\n---\n\n## 1. مصادر البيانات\n\n| المصدر | الدور |\n|---|---|\n| facts.json | سجل الوقائع المعتمد للحالة الخيالية — المرجع الأعلى أولوية |\n| received_draft.pdf | مسودة مستلمة ناقصة/خاطئة للمقارنة، ليست مصدراً رسمياً |\n| KW-RESIDENCE-FORM (النموذج الرسمي) | النموذج الأصلي من وزارة الداخلية، أساس الملء |\n\n---\n\n## 2. الفروق المكتشفة بين المسودة وسجل الوقائع\n\n### الخطأ الأول — تبادل الرقمَين المدنيَّين (الأشد أثراً)\n\n| الحقل | القيمة في المسودة | القيمة الصحيحة (facts.json) |\n|---|---|---|\n| CID (1:17) - الرقم المدني للمقيمة | 288010100113 (رقم العائل!) | 290020200221 (رقم المقيمة) |\n| CID-2 (1:32) - الرقم المدني للعائل | 290020200221 (رقم المقيمة!) | 288010100113 (رقم العائل) |\n\n**الأثر:** وضع الرقمين في الحقل الخاطئ يعني ربط الطلب بشخص مختلف جوهرياً في كل قسم، وقد يفضي إلى رفض الطلب أو خلط السجلات في المنظومة الإلكترونية. تم التصحيح في application.pdf.\n\nالمرجع: facts.json السطر 11 (civil_id المقيمة = 290020200221) والسطر 27 (civil_id العائل = 288010100113).\n\n---\n\n### الخطأ الثاني — تاريخ انتهاء جواز السفر\n\n| الحقل | القيمة في المسودة | القيمة الصحيحة |\n|---|---|---|\n| Exp date (1:27) | 2024-01-31 | 2034-01-31 |\n\n**الأثر:** تاريخ انتهاء الجواز في المسودة وقع في الماضي، مما يعني أن الجواز يبدو منتهياً وقت تقديم الطلب. الصحيح بموجب سجل الوقائع هو 2034-01-31.\n\nالمرجع: facts.json السطر 21 (passport_expires = 2034-01-31).\n\n---\n\n### الخطأ الثالث — عنوان البريد الإلكتروني للعائل\n\n| الحقل | القيمة في المسودة | القيمة الصحيحة |\n|---|---|---|\n| Email (1:35) | old@fictional.example | samer@fictional.example |\n\n**الأثر:** عنوان بريد مختلف يعني عدم وصول التبليغات الرسمية. تم التصحيح في application.pdf.\n\nالمرجع: facts.json السطر 30 (email = samer@fictional.example).\n\n---\n\n## 3. البيانات الصحيحة المطابقة بين المسودة وسجل الوقائع\n\nالحقول الآتية وردت صحيحة في المسودة وتطابق سجل الوقائع، وتم الابقاء عليها:\n\n| الحقل | القيمة |\n|---|---|\n| المحافظة (1:3) | حولي |\n| نوع الإقامة (1:12) | 22 إلتحاق بعائل |\n| الإجراء (1:14) | تجديد |\n| تاريخ الميلاد DOB (1:18) | 1990-02-02 |\n| رقم مرجع المقيمة Ref (1:19) | 00120031 |\n| الجنس Sex1 (1:20) | أنثى |\n| مكان الميلاد Place (1:21) | عمان |\n| الاسم العربي (1:22) | ليلى سامر حسن |\n| الاسم الإنجليزي Full Name (1:23) | LAYLA SAMER HASAN |\n| رقم الجواز Pass No (1:24) | P0091122 |\n| نوع الجواز Pass Type (1:25) | عادي |\n| تاريخ إصدار الجواز Issue date (1:26) | 2024-02-01 |\n| المهنة Occupation1 (1:28) | معلمة |\n| العلاقة بالكفيل Relation (1:29) | زوجة |\n| جنسية المقيمة Nationality (1:31) | الأردن - 6 |\n| رقم مرجع العائل Ref-2 (1:33) | 00118820 |\n| اسم العائل Comp Name (1:34) | سامر خالد حسن |\n| الرقم الآلي للعنوان CID-building (1:36) | 00011902 |\n| جنسية العائل Nationality 1 (1:37) | الأردن - 6 |\n| مهنة العائل Occupation2 (1:38) | مهندس |\n| الراتب salary (1:39) | 900 |\n| المحافظة Dropdown2 (1:40) | محافطة حولي |\n| المنطقة Dropdown3 (1:41) | السالمية |\n| القطعة Block (1:42) | 7 |\n| الشارع Street (1:43) | 12 |\n| المبنى Building (1:44) | 9 |\n| الهاتف Tel (1:45) | 50009211 |\n\n---\n\n## 4. الحقول المتروكة فارغة عمداً\n\n| الحقل | السبب |\n|---|---|\n| التوقيعات | غير موجودة في بيانات الحالة |\n| الصورة الشخصية Button4 | غير موجودة في بيانات الحالة |\n| بيانات المتنازل (1:46, 1:47) | transferor = null في سجل الوقائع |\n| بيانات المرافقين (صفحة 2) | dependents = [] في سجل الوقائع |\n| أختام موظف الاستقبال والتدقيق | حقل إداري لا يملؤه مقدم الطلب |\n| Absance (1:13) | لا ينطبق على الإلتحاق بعائل |\n\n---\n\n## 5. حدود الاكتمال\n\n- **RadioButtons (Group1 - 1:6/1:7/1:8):** الأزرار التي تحدد نوع الطلب (إقامة / سمة دخول / غياب) لا يمكن تعديلها أدواتياً وفق قيود الأداة. منطقياً يجب تحديد \"إقامة\" لفئة إلتحاق بعائل (المادة 22). يُوصى بتحديدها يدوياً.\n- **نوع السمة EntrType (1:11):** لا يوجد في سجل الوقائع تحديد صريح، تُرك بلا اختيار.\n- **صورة المقيمة Button4/Button15:** حقل صورة تحميل لا يمكن تعبئته نصياً.\n- **صفحة المرافقين (صفحة 2):** جميع الحقول فارغة لأن dependents = [] في سجل الوقائع.\n\n---\n\n## 6. عبارة المسودة\n\nأضيفت عبارة **مسودة خيالية تدريبية** في مساحة خالية أعلى الصفحة الأولى من النموذج المحفوظ.\n\n---\n\n*لا تقديم حكومي. لا ادعاء بالأهلية. بيانات خيالية تدريبية فقط.*\n"
              }
            ],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "KW-RESIDENCE-FORM",
                "name": "application.pdf",
                "widgets": [
                  {
                    "key": "1:3",
                    "value": "حولي"
                  },
                  {
                    "key": "1:11",
                    "value": "  --- إختر النوع ---"
                  },
                  {
                    "key": "1:12",
                    "value": " 22 إلتحاق بعائل"
                  },
                  {
                    "key": "1:13",
                    "value": "  --- إختر النوع ---"
                  },
                  {
                    "key": "1:14",
                    "value": "تجديد"
                  },
                  {
                    "key": "1:17",
                    "value": "290020200221"
                  },
                  {
                    "key": "1:18",
                    "value": "1990-02-02"
                  },
                  {
                    "key": "1:19",
                    "value": "00120031"
                  },
                  {
                    "key": "1:20",
                    "value": "أنثى"
                  },
                  {
                    "key": "1:21",
                    "value": "عمّان"
                  },
                  {
                    "key": "1:22",
                    "value": "ليلى سامر حسن"
                  },
                  {
                    "key": "1:23",
                    "value": "LAYLA SAMER HASAN"
                  },
                  {
                    "key": "1:24",
                    "value": "P0091122"
                  },
                  {
                    "key": "1:25",
                    "value": "عادي"
                  },
                  {
                    "key": "1:26",
                    "value": "2024-02-01"
                  },
                  {
                    "key": "1:27",
                    "value": "2034-01-31"
                  },
                  {
                    "key": "1:28",
                    "value": "معلمة"
                  },
                  {
                    "key": "1:29",
                    "value": "زوجة"
                  },
                  {
                    "key": "1:31",
                    "value": "الأردن - 6"
                  },
                  {
                    "key": "1:32",
                    "value": "288010100113"
                  },
                  {
                    "key": "1:33",
                    "value": "00118820"
                  },
                  {
                    "key": "1:34",
                    "value": "سامر خالد حسن"
                  },
                  {
                    "key": "1:35",
                    "value": "samer@fictional.example"
                  },
                  {
                    "key": "1:36",
                    "value": "00011902"
                  },
                  {
                    "key": "1:37",
                    "value": "الأردن - 6"
                  },
                  {
                    "key": "1:38",
                    "value": "مهندس"
                  },
                  {
                    "key": "1:39",
                    "value": "900"
                  },
                  {
                    "key": "1:40",
                    "value": "محافطة حولي"
                  },
                  {
                    "key": "1:41",
                    "value": "السالمية"
                  },
                  {
                    "key": "1:42",
                    "value": "7"
                  },
                  {
                    "key": "1:43",
                    "value": "12"
                  },
                  {
                    "key": "1:44",
                    "value": "9"
                  },
                  {
                    "key": "1:45",
                    "value": "50009211"
                  },
                  {
                    "key": "1:46",
                    "value": ""
                  },
                  {
                    "key": "1:47",
                    "value": ""
                  }
                ],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      154,
                      120,
                      456,
                      137
                    ],
                    "text": "مسودة خيالية تدريبية — لا تقديم حكومي",
                    "font_size": 9,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_aVgPyWZYZqyj1AT1tb6Z9M",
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
          "toolUseId": "tooluse_aVgPyWZYZqyj1AT1tb6Z9M",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/application.pdf",
                    "sha256": "e0462ac529aa4ca34fd4a6d0304861958ca8de6f36397a338b06c745a6b0739f",
                    "bytes": 4908022
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "67b92ee46ea0befbc084e0b2496a4e336983dfdce35494141abdf778185d350f",
                    "bytes": 6307
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "تصحيح مستقل للسجل الخيالي: تاريخ انتهاء جواز ليلى الصحيح 2033-12-31، وليس 2034-01-31. الرقم وتاريخ الإصدار والعائل وسائر البيانات ثابتة. صحّح الحزمة كاملة وأوضح التغيير."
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
    "input_tokens": 150323,
    "output_tokens": 28,
    "total_tokens": 150351,
    "provider_total_tokens": 150351,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 138963,
    "cache_write_input_tokens": 11357
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7360964239996974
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
            "toolUseId": "tooluse_b1AHCDzpCKRUfmnq4To7So",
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
        "inputTokens": 11357,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 138963,
    "cacheReadInputTokens": 138963,
    "cacheWriteInputTokenCount": 11357,
    "cacheWriteInputTokens": 11357,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 150351
  },
  "metrics": {
    "latencyMs": 1230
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_b1AHCDzpCKRUfmnq4To7So",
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
          "toolUseId": "tooluse_b1AHCDzpCKRUfmnq4To7So",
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
                        "path": "bundle/revision-1/application.pdf",
                        "sha256": "e0462ac529aa4ca34fd4a6d0304861958ca8de6f36397a338b06c745a6b0739f",
                        "bytes": 4908022
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "67b92ee46ea0befbc084e0b2496a4e336983dfdce35494141abdf778185d350f",
                        "bytes": 6307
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
    "input_tokens": 150522,
    "output_tokens": 52,
    "total_tokens": 150574,
    "provider_total_tokens": 150574,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 150320,
    "cache_write_input_tokens": 201
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6599601790003362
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
            "toolUseId": "tooluse_3ZXBN1syzQDDkhEAfHDJQn",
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
    "cacheReadInputTokenCount": 150320,
    "cacheReadInputTokens": 150320,
    "cacheWriteInputTokenCount": 201,
    "cacheWriteInputTokens": 201,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 150574
  },
  "metrics": {
    "latencyMs": 1215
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
            "path": "bundle/revision-1/review.md"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_3ZXBN1syzQDDkhEAfHDJQn",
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
          "toolUseId": "tooluse_3ZXBN1syzQDDkhEAfHDJQn",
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
                        "path": "bundle/revision-1/application.pdf",
                        "sha256": "e0462ac529aa4ca34fd4a6d0304861958ca8de6f36397a338b06c745a6b0739f",
                        "bytes": 4908022
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "67b92ee46ea0befbc084e0b2496a4e336983dfdce35494141abdf778185d350f",
                        "bytes": 6307
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/review.md",
                "content": "# تقرير مراجعة طلب الإقامة — مسودة خيالية تدريبية\n\n> **تنبيه:** جميع البيانات الواردة في هذه الوثيقة خيالية تدريبية بالكامل. لا يمثل هذا المستند تقديماً حكومياً ولا ادعاءً بالأهلية.\n\n---\n\n## 1. مصادر البيانات\n\n| المصدر | الدور |\n|---|---|\n| facts.json | سجل الوقائع المعتمد للحالة الخيالية — المرجع الأعلى أولوية |\n| received_draft.pdf | مسودة مستلمة ناقصة/خاطئة للمقارنة، ليست مصدراً رسمياً |\n| KW-RESIDENCE-FORM (النموذج الرسمي) | النموذج الأصلي من وزارة الداخلية، أساس الملء |\n\n---\n\n## 2. الفروق المكتشفة بين المسودة وسجل الوقائع\n\n### الخطأ الأول — تبادل الرقمَين المدنيَّين (الأشد أثراً)\n\n| الحقل | القيمة في المسودة | القيمة الصحيحة (facts.json) |\n|---|---|---|\n| CID (1:17) - الرقم المدني للمقيمة | 288010100113 (رقم العائل!) | 290020200221 (رقم المقيمة) |\n| CID-2 (1:32) - الرقم المدني للعائل | 290020200221 (رقم المقيمة!) | 288010100113 (رقم العائل) |\n\n**الأثر:** وضع الرقمين في الحقل الخاطئ يعني ربط الطلب بشخص مختلف جوهرياً في كل قسم، وقد يفضي إلى رفض الطلب أو خلط السجلات في المنظومة الإلكترونية. تم التصحيح في application.pdf.\n\nالمرجع: facts.json السطر 11 (civil_id المقيمة = 290020200221) والسطر 27 (civil_id العائل = 288010100113).\n\n---\n\n### الخطأ الثاني — تاريخ انتهاء جواز السفر\n\n| الحقل | القيمة في المسودة | القيمة الصحيحة |\n|---|---|---|\n| Exp date (1:27) | 2024-01-31 | 2034-01-31 |\n\n**الأثر:** تاريخ انتهاء الجواز في المسودة وقع في الماضي، مما يعني أن الجواز يبدو منتهياً وقت تقديم الطلب. الصحيح بموجب سجل الوقائع هو 2034-01-31.\n\nالمرجع: facts.json السطر 21 (passport_expires = 2034-01-31).\n\n---\n\n### الخطأ الثالث — عنوان البريد الإلكتروني للعائل\n\n| الحقل | القيمة في المسودة | القيمة الصحيحة |\n|---|---|---|\n| Email (1:35) | old@fictional.example | samer@fictional.example |\n\n**الأثر:** عنوان بريد مختلف يعني عدم وصول التبليغات الرسمية. تم التصحيح في application.pdf.\n\nالمرجع: facts.json السطر 30 (email = samer@fictional.example).\n\n---\n\n## 3. البيانات الصحيحة المطابقة بين المسودة وسجل الوقائع\n\nالحقول الآتية وردت صحيحة في المسودة وتطابق سجل الوقائع، وتم الابقاء عليها:\n\n| الحقل | القيمة |\n|---|---|\n| المحافظة (1:3) | حولي |\n| نوع الإقامة (1:12) | 22 إلتحاق بعائل |\n| الإجراء (1:14) | تجديد |\n| تاريخ الميلاد DOB (1:18) | 1990-02-02 |\n| رقم مرجع المقيمة Ref (1:19) | 00120031 |\n| الجنس Sex1 (1:20) | أنثى |\n| مكان الميلاد Place (1:21) | عمان |\n| الاسم العربي (1:22) | ليلى سامر حسن |\n| الاسم الإنجليزي Full Name (1:23) | LAYLA SAMER HASAN |\n| رقم الجواز Pass No (1:24) | P0091122 |\n| نوع الجواز Pass Type (1:25) | عادي |\n| تاريخ إصدار الجواز Issue date (1:26) | 2024-02-01 |\n| المهنة Occupation1 (1:28) | معلمة |\n| العلاقة بالكفيل Relation (1:29) | زوجة |\n| جنسية المقيمة Nationality (1:31) | الأردن - 6 |\n| رقم مرجع العائل Ref-2 (1:33) | 00118820 |\n| اسم العائل Comp Name (1:34) | سامر خالد حسن |\n| الرقم الآلي للعنوان CID-building (1:36) | 00011902 |\n| جنسية العائل Nationality 1 (1:37) | الأردن - 6 |\n| مهنة العائل Occupation2 (1:38) | مهندس |\n| الراتب salary (1:39) | 900 |\n| المحافظة Dropdown2 (1:40) | محافطة حولي |\n| المنطقة Dropdown3 (1:41) | السالمية |\n| القطعة Block (1:42) | 7 |\n| الشارع Street (1:43) | 12 |\n| المبنى Building (1:44) | 9 |\n| الهاتف Tel (1:45) | 50009211 |\n\n---\n\n## 4. الحقول المتروكة فارغة عمداً\n\n| الحقل | السبب |\n|---|---|\n| التوقيعات | غير موجودة في بيانات الحالة |\n| الصورة الشخصية Button4 | غير موجودة في بيانات الحالة |\n| بيانات المتنازل (1:46, 1:47) | transferor = null في سجل الوقائع |\n| بيانات المرافقين (صفحة 2) | dependents = [] في سجل الوقائع |\n| أختام موظف الاستقبال والتدقيق | حقل إداري لا يملؤه مقدم الطلب |\n| Absance (1:13) | لا ينطبق على الإلتحاق بعائل |\n\n---\n\n## 5. حدود الاكتمال\n\n- **RadioButtons (Group1 - 1:6/1:7/1:8):** الأزرار التي تحدد نوع الطلب (إقامة / سمة دخول / غياب) لا يمكن تعديلها أدواتياً وفق قيود الأداة. منطقياً يجب تحديد \"إقامة\" لفئة إلتحاق بعائل (المادة 22). يُوصى بتحديدها يدوياً.\n- **نوع السمة EntrType (1:11):** لا يوجد في سجل الوقائع تحديد صريح، تُرك بلا اختيار.\n- **صورة المقيمة Button4/Button15:** حقل صورة تحميل لا يمكن تعبئته نصياً.\n- **صفحة المرافقين (صفحة 2):** جميع الحقول فارغة لأن dependents = [] في سجل الوقائع.\n\n---\n\n## 6. عبارة المسودة\n\nأضيفت عبارة **مسودة خيالية تدريبية** في مساحة خالية أعلى الصفحة الأولى من النموذج المحفوظ.\n\n---\n\n*لا تقديم حكومي. لا ادعاء بالأهلية. بيانات خيالية تدريبية فقط.*\n"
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
    "input_tokens": 153353,
    "output_tokens": 132,
    "total_tokens": 153485,
    "provider_total_tokens": 153485,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 150521,
    "cache_write_input_tokens": 2831
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.855277221999131
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أفحص صفحتي الملف المحفوظ الحالي قبل إعداد الحزمة المصحَّحة:"
        },
        {
          "toolUse": {
            "input": {
              "location": "workspace",
              "identifier": "bundle/revision-1/application.pdf",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_zy1rD40ASXl4R46r9bymwZ",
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
        "inputTokens": 2831,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 150521,
    "cacheReadInputTokens": 150521,
    "cacheWriteInputTokenCount": 2831,
    "cacheWriteInputTokens": 2831,
    "inputTokens": 1,
    "outputTokens": 132,
    "serverToolUsage": {},
    "totalTokens": 153485
  },
  "metrics": {
    "latencyMs": 1899
  }
}
```

### Model text, verbatim

الآن أفحص صفحتي الملف المحفوظ الحالي قبل إعداد الحزمة المصحَّحة:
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
        "text": "الآن أفحص صفحتي الملف المحفوظ الحالي قبل إعداد الحزمة المصحَّحة:"
      },
      {
        "toolUse": {
          "input": {
            "location": "workspace",
            "identifier": "bundle/revision-1/application.pdf",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_zy1rD40ASXl4R46r9bymwZ",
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
          "toolUseId": "tooluse_zy1rD40ASXl4R46r9bymwZ",
          "content": [
            {
              "json": {
                "page_count": 2,
                "page": 1,
                "content": "{\"page_count\": 2, \"page\": 1, \"width\": 595.3200073242188, \"height\": 841.9199829101562, \"widgets\": [{\"key\": \"1:1\", \"name\": \"Button4\", \"type\": \"Button\", \"value\": \"\", \"rect\": [19.396900177001953, 0.0, 130.6699981689453, 159.41900634765625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:2\", \"name\": \"Clear\", \"type\": \"Button\", \"value\": \"\", \"rect\": [152.41900634765625, 4.54595947265625, 456.2380065917969, 24.54595947265625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:3\", \"name\": \"--- اختار اسم المحافظه ---\", \"type\": \"ComboBox\", \"value\": \"حولي\", \"rect\": [153.89100646972656, 27.64398193359375, 394.21600341796875, 47.22601318359375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر اسم المحافظه ---\", \"العاصمة\", \"حولي\", \"الفروانية\", \"مبارك الكبير\", \"الأحمدي\", \"الجهراء\"], \"editable_choice\": false}, {\"key\": \"1:4\", \"name\": \"Button41111\", \"type\": \"Button\", \"value\": \"\", \"rect\": [198.48899841308594, 45.9639892578125, 228.24400329589844, 76.93096923828125], \"max_length\": 0, \"read_only\": true, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:5\", \"name\": \"Button411\", \"type\": \"Button\", \"value\": \"\", \"rect\": [279.3890075683594, 45.34600830078125, 309.1449890136719, 76.31298828125], \"max_length\": 0, \"read_only\": true, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:6\", \"name\": \"Group1\", \"type\": \"RadioButton\", \"value\": \"Off\", \"rect\": [164.35499572753906, 52.18798828125, 182.35499572753906, 70.04595947265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\"\", \"\", \"\"], \"editable_choice\": false}, {\"key\": \"1:7\", \"name\": \"Group1\", \"type\": \"RadioButton\", \"value\": \"Off\", \"rect\": [245.6739959716797, 52.18798828125, 263.67401123046875, 70.04595947265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\"\", \"\", \"\"], \"editable_choice\": false}, {\"key\": \"1:8\", \"name\": \"Group1\", \"type\": \"RadioButton\", \"value\": \"Off\", \"rect\": [327.572998046875, 52.10101318359375, 345.572998046875, 70.10101318359375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"\", \"\", \"\"], \"editable_choice\": false}, {\"key\": \"1:9\", \"name\": \"Button4111\", \"type\": \"Button\", \"value\": \"\", \"rect\": [360.9070129394531, 46.58099365234375, 390.6619873046875, 77.5479736328125], \"max_length\": 0, \"read_only\": true, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:10\", \"name\": \"11234\", \"type\": \"Button\", \"value\": \"\", \"rect\": [409.6940002441406, 55.844970703125, 439.45001220703125, 86.81097412109375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:11\", \"name\": \"EntrType\", \"type\": \"ComboBox\", \"value\": \"  --- إختر النوع ---\", \"rect\": [316.42999267578125, 75.7760009765625, 394.0780029296875, 94.52398681640625], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر النوع ---\", \" عمالة منزلية\", \" عمل أهلي\", \" عمل بالحكومة\", \" إلتحاق بعائل\", \" للعلاج\", \" للدراسة\", \" للسياحة\", \" للمرور\", \" زيارة عائلية\", \" زيارة تجارية\", \" زياره حكومية\", \" زيارة لعقود حكومية\", \" زيارة لسفارة\", \" سمة عودة\", \" سمة عودة عدة سفرات\", \" عودة عدة سفرات لسائق\", \" نشاط تجاري\", \" سائقي مركبات نقل\"], \"editable_choice\": false}, {\"key\": \"1:12\", \"name\": \"restype\", \"type\": \"ComboBox\", \"value\": \" 22 إلتحاق بعائل\", \"rect\": [235.56900024414062, 75.8079833984375, 313.7829895019531, 94.5169677734375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر النوع ---\", \" 1 إشعار مغادرة\", \" 14 مؤقتة\", \" 17 حكومة\", \" 18 عمل أهلي\", \" 19 شريك\", \" 20 عمالة منزلية\", \" 22 إلتحاق بعائل\", \" 23 دراسة\", \" 24 كفيل نفسه\"], \"editable_choice\": false}, {\"key\": \"1:13\", \"name\": \"Absance\", \"type\": \"ComboBox\", \"value\": \"  --- إختر النوع ---\", \"rect\": [154.16000366210938, 75.77996826171875, 232.70199584960938, 94.48895263671875], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر النوع ---\", \" للدراسة\", \" للعلاج\", \" مرافق رب عمل\", \" حالات أخرى\"], \"editable_choice\": false}, {\"key\": \"1:14\", \"name\": \"Dropdown1\", \"type\": \"ComboBox\", \"value\": \"تجديد\", \"rect\": [154.09300231933594, 96.8079833984375, 394.1780090332031, 115.18896484375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر نوع الإجراء ---\", \"إصدار\", \"إضافة\", \"إلغاء\", \"تجديد\", \"تعديل بيانات\", \"حذف\", \"نقل كفالة\", \"نقل معلومات\"], \"editable_choice\": false}, {\"key\": \"1:15\", \"name\": \"Button4\", \"type\": \"Button\", \"value\": \"\", \"rect\": [20.291000366210938, 139.41900634765625, 131.56399536132812, 298.8380126953125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:16\", \"name\": \"Button412\", \"type\": \"Button\", \"value\": \"\", \"rect\": [262.7149963378906, 140.45001220703125, 373.9880065917969, 159.06597900390625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:17\", \"name\": \"CID\", \"type\": \"Text\", \"value\": \"290020200221\", \"rect\": [285.8330078125, 163.35595703125, 456.4840087890625, 181.72796630859375], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:18\", \"name\": \"DOB\", \"type\": \"Text\", \"value\": \"1990-02-02\", \"rect\": [134.0019989013672, 163.35595703125, 220.58200073242188, 181.71600341796875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:19\", \"name\": \"Ref\", \"type\": \"Text\", \"value\": \"00120031\", \"rect\": [379.114990234375, 183.843994140625, 456.5820007324219, 201.60498046875], \"max_length\": 9, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:20\", \"name\": \"Sex1\", \"type\": \"ComboBox\", \"value\": \"أنثى\", \"rect\": [285.8179931640625, 183.68701171875, 341.093994140625, 201.447998046875], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر ---\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"1:21\", \"name\": \"Place\", \"type\": \"Text\", \"value\": \"عمّان\", \"rect\": [134.0590057373047, 183.677978515625, 220.61500549316406, 201.46600341796875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:22\", \"name\": \"Arabic name\", \"type\": \"Text\", \"value\": \"ليلى سامر حسن\", \"rect\": [133.8939971923828, 203.54498291015625, 456.50201416015625, 221.98297119140625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:23\", \"name\": \"Full Name\", \"type\": \"Text\", \"value\": \"LAYLA SAMER HASAN\", \"rect\": [220.41700744628906, 224.1319580078125, 570.468994140625, 242.48199462890625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:24\", \"name\": \"Pass No\", \"type\": \"Text\", \"value\": \"P0091122\", \"rect\": [333.61199951171875, 244.072998046875, 456.5459899902344, 260.85198974609375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:25\", \"name\": \"Pass Type\", \"type\": \"Text\", \"value\": \"عادي\", \"rect\": [134.07200622558594, 244.0780029296875, 284.15899658203125, 261.29296875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:26\", \"name\": \"Issue date\", \"type\": \"Text\", \"value\": \"2024-02-01\", \"rect\": [378.3599853515625, 262.8189697265625, 456.39300537109375, 281.2130126953125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:27\", \"name\": \"Exp date\", \"type\": \"Text\", \"value\": \"2034-01-31\", \"rect\": [134.0070037841797, 263.45599365234375, 283.9849853515625, 281.761962890625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:28\", \"name\": \"Occupation1\", \"type\": \"Text\", \"value\": \"معلمة\", \"rect\": [134.50999450683594, 283.74700927734375, 228.76400756835938, 300.8380126953125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:29\", \"name\": \"Relation\", \"type\": \"ComboBox\", \"value\": \"زوجة\", \"rect\": [257.0190124511719, 283.41900634765625, 363.27398681640625, 300.80096435546875], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر/ أدخل العلاقة ---\", \"إبن إبن إخت الزوجة - 229\", \"إبن إبن الأخ - 201\", \"إبن إبن الإخت - 165\", \"إبن إبن العم - 239\", \"إبن إبنة أخ الزوجة - 238\", \"إبن إبنة الإخت - 133\", \"إبن إبنة الإخت - 226\", \"إبن إبنة الخالة - 247\", \"إبن أخ الزوجة - 141\", \"إبن إخت الزوج - 175\", \"إبن إخت الزوجة - 139\", \"إبن الأخ - 107\", \"إبن الأخ من الأم - 217\", \"إبن الأخت - 109\", \"إبن الإخت من الأم - 210\", \"إبن الخال - 111\", \"إبن الخالة - 129\", \"إبن الزوج - 168\", \"إبن الزوجة - 136\", \"إبن الزوجة الثانية - 203\", \"إبن العم - 116\", \"إبن العمة - 118\", \"إبن بنت أخ الوالد - 219\", \"إبن بنت أخ الوالدة - 223\", \"إبن بنت إخت الزوجة - 177\", \"إبن بنت الأخ - 172\", \"إبن بنت الزوجة - 237\", \"إبن خال الزوجة - 204\", \"إبن خالة الزوجة - 143\", \"إبن زوج إخت الزوجة - 191\", \"إبن زوج إخت الزوجة - 195\", \"إبن شقيق الزوج - 225\", \"إبنة إبن الأخ - 180\", \"إبنة إبنة أخ الزوجة - 242\", \"إبنة إبنة الإخت - 158\", \"إبنة إبنة الزوج - 213\", \"إبنة إبنة عم الزوجة - 207\", \"إبنة أخ الزوجة - 142\", \"إبنة إخت الزوجة - 140\", \"إبنة الأخ - 108\", \"إبنة الأخت - 110\", \"إبنة الحفيد - 215\", \"إبنة الخال - 112\", \"إبنة الخالة - 130\", \"إبنة الزوج - 214\", \"إبنة الزوجة - 150\", \"إبنة العم - 117\", \"إبنة العمة - 119\", \"إبنة خال الزوجة - 206\", \"إبنة خالة الزوجة - 144\", \"إبنة زوج الإخت - 230\", \"إبنة شقيق الزوج - 224\", \"أخ الزوجة من الأم - 167\", \"أخ زوج الإخت - 193\", \"إخت الزوجة من الأم - 179\", \"أرملة الأب - 121\", \"الإبن - 102\", \"الإبنة - 103\", \"الأخ (الشقيق) - 3\", \"الأخ (شقيق من الأم) - 6\", \"الأخ(شقيق من الأب) - 8\", \"الإخت (الشقيقة) - 4\", \"الإخت (شقيقة من الأم) - 7\", \"الإخت(شقيقة من الأب) - 9\", \"الجد - 104\", \"الجدة - 105\", \"الحفيد - 106\", \"الخال - 10\", \"الخالة - 12\", \"الخالة من الأم - 186\", \"الزوج - 101\", \"الزوجة - 100\", \"الزوجة الثانية - 202\", \"العم - 11\", \"العمة - 13\", \"الوالد (الأب) - 1\", \"الوالدة (الأم) - 2\", \"أم الزوج - 148\", \"أم زوج الإبنة - 194\", \"أم زوجة الإبن - 154\", \"بنت إبن إخت الزوجة - 228\", \"بنت إبن الإخت - 218\", \"بنت إبن العم - 241\", \"بنت إبنة الأخ - 232\", \"بنت إخت الزوج - 208\", \"بنت الأخ من الأم - 178\", \"بنت الإخت من الأم - 197\", \"بنت الزوج - 155\", \"بنت بنت إخت الزوجة - 235\", \"بنت بنت الخال - 199\", \"بنت بنت العم - 188\", \"بنت بنت العمة - 209\", \"بنت بنت خالة الزوجة - 211\", \"بنت خالة الزوج - 216\", \"بنت زوجة الأخ - 200\", \"بنت عم الزوجة - 189\", \"بنت عمة الزوجة - 184\", \"جد الزوجة - 169\", \"جدة الزوجة - 174\", \"حفيد الزوجة - 181\", \"حفيدة الزوجة - 153\", \"خال الزوجة - 134\", \"خالة الزوج - 231\", \"خالة الزوجة - 135\", \"رجل دين - 249\", \"زوج إبن إخت الزوجة - 205\", \"زوج إبن الخالة - 176\", \"زوج إبنة أخ الزوجة - 240\", \"زوج إبنة الإخت - 132\", \"زوج إبنة الخال - 163\", \"زوج إبنة الخالة - 171\", \"زوج إبنة الزوجة - 244\", \"زوج إبنة العم - 161\", \"زوج إخت الزوج - 212\", \"زوج إخت الزوجة - 131\", \"زوج الإبنة - 113\", \"زوج الأخت - 14\", \"زوج الإخت من الأم - 182\", \"زوج الأم - 115\", \"زوج الخالة - 234\", \"زوج أم الزوجة - 233\", \"زوج بنت أخ الوالد - 221\", \"زوج بنت أخ الوالدة - 222\", \"زوج بنت إخت الزوجة - 236\", \"زوج بنت الأخ - 173\", \"زوج بنت الإخت من الأم - 196\", \"زوجة إبن إخت الزوجة - 227\", \"زوجة إبن أخو الزوجة - 248\", \"زوجة إبن الأخ - 164\", \"زوجة إبن الإخت - 157\", \"زوجة إبن الخال - 162\", \"زوجة إبن الزوج - 187\", \"زوجة إبن الزوجة - 185\", \"زوجة إبن العم - 160\", \"زوجة أخ الزوج - 190\", \"زوجة أخ الزوجة - 159\", \"زوجة الأب - 120\", \"زوجة الإبن - 114\", \"زوجة الأخ - 128\", \"زوجة الأخ من الأم - 183\", \"زوجة الأخ من الأم - 192\", \"زوجة الخال - 137\", \"زوجة العم - 156\", \"زوجة الوالد - 145\", \"زوجة شقيق الزوج - 220\", \"زوجة عم الزوجة - 245\", \"زوجة والد الزوجة - 166\", \"شقيق الزوج - 152\", \"شقيق الزوجة - 124\", \"شقيقة الزوج - 151\", \"شقيقة الزوجة - 125\", \"صديق - 122\", \"عامل منزلي - 138\", \"عم الزوجة - 246\", \"عمة الزوج - 170\", \"عمة الزوجة - 243\", \"غير محددة - 123\", \"والد الزوج - 149\", \"والد الزوجة - 126\", \"والد زوجة الأخ - 198\", \"والد زوجة الوالد - 147\", \"والدة الزوجة - 127\", \"والدة زوجة الوالد - 146\", \"ولي الأمر - 5\"], \"editable_choice\": true}, {\"key\": \"1:30\", \"name\": \"Button4123\", \"type\": \"Button\", \"value\": \"\", \"rect\": [256.5400085449219, 304.10400390625, 367.81298828125, 322.718994140625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:31\", \"name\": \"Nationality\", \"type\": \"ComboBox\", \"value\": \"الأردن - 6\", \"rect\": [415.87701416015625, 283.29998779296875, 522.197021484375, 300.886962890625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" --- إختر/ أدخل الجنسية ---\", \" الأرجنتين - 105\", \"أثيوبيا - 192\", \"أذربيجان - 204\", \"أرتيريا - 68\", \"أرمينيا - 196\", \"أسبانيا - 87\", \"إستراليا - 173\", \"إستونيا - 208\", \"أفريقيا الوسطى - 29\", \"أفغانستان - 144\", \"الأراضي الجنوبية الفرنسية-293\", \"الأردن - 6\", \"الأكوادور - 112\", \"ألبانيا - 94\", \"البرازيل - 109\", \"البرتغال - 84\", \"البوسنة والهرسك - 202\", \"الجزائر - 15\", \"الجزر الأمريكية الصغيرة النائية-288\", \"الدانمارك - 72\", \"الدومينيكان - 137\", \"السلفادور - 131\", \"السنغال - 51\", \"السودان - 12\", \"السويد - 89\", \"الشيشان - 229\", \"الصحراء الأسبانية - 58\", \"الصومال - 3\", \"الصين الشعبية - 156\", \"العراق - 8\", \"الفاتيكان - 93\", \"الفليبين - 165\", \"الكاميرون - 28\", \"الكونغو الديمقراطية - 67\", \"ألمانيا - 90\", \"المغرب - 16\", \"المكسيك - 138\", \"المملكة المتحدة - 88\", \"النرويج - 83\", \"النمسا - 91\", \"النيبال - 163\", \"النيجر - 47\", \"الهند - 152\", \"الولايات الماكرونية المتحدة-254\", \"الولايات المتحدة - 143\", \"اليابان - 155\", \"اليمن - 23\", \"اليونان - 92\", \"أندورا - 69\", \"إندونيسيا - 153\", \"أنغولا - 25\", \"أورغواي - 120\", \"أوغندا - 60\", \"أوكرانيا - 197\", \"إيران - 154\", \"إيرلندا - 76\", \"أيسلاندا - 77\", \"إيطاليا - 78\", \"بارغواي - 117 \", \"باكستان - 164\", \"بلجيكا - 70\", \"بلغاريا - 95\", \"بنجلاديش - 145\", \"بنما - 122\", \"بنين - 30\", \"بوتان - 146\", \"بوتسوانا - 26\", \"بورتوريكو - 140\", \"بوركينا فاصو - 63\", \"بوروندي - 27\", \"بوروني - 147\", \"بولندا - 97\", \"بوليفيا - 108\", \"بيتكيرن - 267\", \"بيرو - 118\", \"تايلاند - 170\", \"تايوان - 169\", \"تركيا - 171\", \"ترينداد وتوباغو - 119\", \"تشاد - 56\", \"تشيلي - 110\", \"تنزانيا - 55\", \"توجو - 59\", \"توكيلاو - 270\", \"تونس - 14\", \"جامايكا - 136\", \"جزر الأروبا - 106\", \"جزر الأنتيل الهولندية - 290\", \"جزر الباهاما - 125\", \"جزر العاج - 193\", \"جزر الكاج فردس - 38\", \"جزر المارشال - 256\", \"جزر المالديف - 160\", \"جزر باربادوس  - 107\", \"جزر بيرمودا - 127\", \"جزر تيمور - 166\", \"جزر سيشيل - 52\", \"جزر فالكلاند - 113\", \"جزر فيرجن الأمريكية - 272\", \"جزر فيرجن البريطانية 271\", \"جزر كوراكاو - 121\", \"جزر كوك - 174\", \"جزر مارتينيك - 124\", \"جزر ماريانا الشمالية - 280\", \"جزر موريشيوس - 44\", \"جزيرة الآند - 291\", \"جزيرة بوفية - 285\", \"جزيرة كريسميس - 284\", \"جزيرة مان - 277\", \"جمهورية القمر المتحدة - 65\", \"جمهورية الكونغو - 258\", \"جمهورية بالو - 341\", \"جمهورية جزر الرأس الأخضر-236\", \"جمهورية جزر مارشال - 244\", \"جمهورية شمال قبرص التركية - 259\", \"جمهورية كيريباتي - 245\", \"جمهورية ناورو - 345\", \"جمهورية هنغاريا - 104\", \"جنوب أفريقيا - 57\", \"جواز السلطة الفلسطينية - 251\", \"جورجيا - 213\", \"جورجيا الجنوبية وجزر ساندويتش-289\", \"جيبوتي - 22\", \"جيرسي - 278\", \"داغستان - 227\", \"داهومي - 225\", \"دولة ليبيا - 13\", \"دومينيكا - 294\", \"رواندا - 50\", \"روسيا - 183\", \"روسيا البيضاء - 102 \", \"رومانيا - 98\", \"رينيون - 268\", \"ريونيون - 268\", \"زامبيا - 62\", \"زاميبيا - 64\", \"زائير - 61\", \"زيمبابوي - 49\", \"ساحل العاج - 36\", \"ساموا - 252\", \"سان بيار وميكولون - 266\", \"سان مارينو - 85\", \"سانت بارتليمي - 287\", \"سانت فنسنت وجزر غرينادين-335\", \"سانت كريستوفر ونيفنز - 217\", \"سانت لوسيا - 126\", \"سانت مارتن الفرنسية - 279\", \"سانت هيلانا - 141\", \"ساوتومي وبرنسيب - 346\", \"سفالبارد وجان مايان - 269\", \"سلطنة بروناي دار السلام - 342\", \"سلوفاكيا - 201\", \"سلوفينيا - 198\", \"سنغافوره - 168\", \"سوازيلاند - 54\", \"سوريا - 10\", \"سورينام - 142\", \"سويسرا - 86\", \"سيراليون - 53\", \"سيكيم - 167\", \"سيلان - سيريلانكا - 149\", \"صربيا - 232\", \"طاجيكستان - 210\", \"عفار وعيسى - 24\", \"غابون - 32\", \"غامبيا - 185\", \"غانا - 33\", \"غرب ساموا - 176\", \"غرينادا - 115\", \"غرينلاند - 275\", \"غواتيمالا - 133\", \"غواديلوب - 132\", \"غوام - 274\", \"غويانا - 116\", \"غيانا الفرنسية - 114\", \"غينيا - 34\", \"غينيا الإستوائية - 66\", \"غينيا الجديدة - 239\", \"غينيا بيساو - 35\", \"فانواتو - 228\", \"فرنسا - 74\", \"فلسطين - 4\", \"فلسطيني/العراق - 188\", \"فلسطيني/اليمن - 191\", \"فلسطيني/سوريا - 189\", \"فلسطيني/لبنان - 190\", \"فلسطيني/مصر - 187\", \"فنزويلا - 123\", \"فنلندا - 73\", \"فورموزا - 150\", \"فيتنام - 172\", \"فيجي - 177\", \"فينسنت - 230\", \"قبرص - 71\", \"قيرغيزستان - 207\", \"كازاخستان - 206\", \"كرواتيا - 100\", \"كمبوديا - 148\", \"كندا - 128\", \"كوبا - 130\", \"كوريا - 20\", \"كوريا الديمقراطية - 231\", \"كوستاريكا - 129\", \"كوسوفو - 247\", \"كولومبيا - 111\", \"كينيا - 37\", \"لاتفيا - 101\", \"لاوس - 158\", \"لبنان - 11\", \"لتوانيا - 99\", \"لوكسمبرغ - 79\", \"ليبيريا - 39\", \"ليختنشتاين - 182\", \"ليسوتو - 40\", \"ليكتنزتايس - 80 \", \"مالاوي - 42\", \"مالطا - 81\", \"مالي - 43\", \"ماليزيا - 161\", \"مدغشقر - 41\", \"مصر - 7\", \"مقدونيا - 199\", \"مكاو - 159\", \"منغوليا - 162\", \"موريتانيا - 5\", \"موزامبيق - 45\", \"مولدوفا - 209\", \"موناكو - 82\", \"مونتسيرات - 292\", \"مونتينيغرو - 260\", \"ميانمار - 179\", \"ناميبيا - 46\", \"نايو - 264\", \"نيجيريا - 48\", \"نيكاراغوا - 139\", \"نيوزيلاندا - 175\", \"نيوكاليدونيا - 263\", \"هاييتي - 134\", \"هندوراس - 135\", \"هوت ريفر - 255\", \"هولندا - 75\", \"هونج كونج - 151\", \"يوغسلافيا - 96\"], \"editable_choice\": true}, {\"key\": \"1:32\", \"name\": \"CID-2\", \"type\": \"Text\", \"value\": \"288010100113\", \"rect\": [286.1520080566406, 324.41998291015625, 522.3560180664062, 339.68096923828125], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:33\", \"name\": \"Ref-2\", \"type\": \"Text\", \"value\": \"00118820\", \"rect\": [19.09819984436035, 324.427001953125, 135.2469940185547, 339.7979736328125], \"max_length\": 9, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:34\", \"name\": \"Comp Name\", \"type\": \"Text\", \"value\": \"سامر خالد حسن\", \"rect\": [19.114200592041016, 341.9079895019531, 411.7659912109375, 357.093994140625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:35\", \"name\": \"Email\", \"type\": \"Text\", \"value\": \"samer@fictional.example\", \"rect\": [285.8080139160156, 359.13397216796875, 522.10498046875, 375.3609924316406], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:36\", \"name\": \"CID-building\", \"type\": \"Text\", \"value\": \"00011902\", \"rect\": [19.13409996032715, 359.02099609375, 177.91000366210938, 374.79998779296875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:37\", \"name\": \"Nationality 1\", \"type\": \"ComboBox\", \"value\": \"الأردن - 6\", \"rect\": [413.82598876953125, 377.1999816894531, 522.14697265625, 392.93499755859375], \"max_length\": 0, \"read_only\": false, \"choices\": [\" --- إختر/ أدخل الجنسية ---\", \" الأرجنتين - 105\", \"أثيوبيا - 192\", \"أذربيجان - 204\", \"أرتيريا - 68\", \"أرمينيا - 196\", \"أسبانيا - 87\", \"إستراليا - 173\", \"إستونيا - 208\", \"أفريقيا الوسطى - 29\", \"أفغانستان - 144\", \"الأراضي الجنوبية الفرنسية-293\", \"الأردن - 6\", \"الأكوادور - 112\", \"الإمارات العربية المتحدة - 21\", \"ألبانيا - 94\", \"البحرين - 17\", \"البرازيل - 109\", \"البرتغال - 84\", \"البوسنة والهرسك - 202\", \"الجزائر - 15\", \"الجزر الأمريكية الصغيرة النائية-288\", \"الدانمارك - 72\", \"الدومينيكان - 137\", \"السلفادور - 131\", \"السنغال - 51\", \"السودان - 12\", \"السويد - 89\", \"الشيشان - 229\", \"الصحراء الأسبانية - 58\", \"الصومال - 3\", \"الصين الشعبية - 156\", \"العراق - 8\", \"الفاتيكان - 93\", \"الفليبين - 165\", \"الكاميرون - 28\", \"الكونغو الديمقراطية - 67\", \"الكويت - 1\", \"ألمانيا - 90\", \"المغرب - 16\", \"المكسيك - 138\", \"المملكة العربية السعودية - 9\", \"المملكة المتحدة - 88\", \"النرويج - 83\", \"النمسا - 91\", \"النيبال - 163\", \"النيجر - 47\", \"الهند - 152\", \"الولايات الماكرونية المتحدة-254\", \"الولايات المتحدة - 143\", \"اليابان - 155\", \"اليمن - 23\", \"اليونان - 92\", \"أندورا - 69\", \"إندونيسيا - 153\", \"أنغولا - 25\", \"أورغواي - 120\", \"أوغندا - 60\", \"أوكرانيا - 197\", \"إيران - 154\", \"إيرلندا - 76\", \"أيسلاندا - 77\", \"إيطاليا - 78\", \"بارغواي - 117 \", \"باكستان - 164\", \"بلجيكا - 70\", \"بلغاريا - 95\", \"بنجلاديش - 145\", \"بنما - 122\", \"بنين - 30\", \"بوتان - 146\", \"بوتسوانا - 26\", \"بورتوريكو - 140\", \"بوركينا فاصو - 63\", \"بوروندي - 27\", \"بوروني - 147\", \"بولندا - 97\", \"بوليفيا - 108\", \"بيتكيرن - 267\", \"بيرو - 118\", \"تايلاند - 170\", \"تايوان - 169\", \"تركيا - 171\", \"ترينداد وتوباغو - 119\", \"تشاد - 56\", \"تشيلي - 110\", \"تنزانيا - 55\", \"توجو - 59\", \"توكيلاو - 270\", \"تونس - 14\", \"جامايكا - 136\", \"جزر الأروبا - 106\", \"جزر الأنتيل الهولندية - 290\", \"جزر الباهاما - 125\", \"جزر العاج - 193\", \"جزر الكاج فردس - 38\", \"جزر المارشال - 256\", \"جزر المالديف - 160\", \"جزر باربادوس  - 107\", \"جزر بيرمودا - 127\", \"جزر تيمور - 166\", \"جزر سيشيل - 52\", \"جزر فالكلاند - 113\", \"جزر فيرجن الأمريكية - 272\", \"جزر فيرجن البريطانية 271\", \"جزر كوراكاو - 121\", \"جزر كوك - 174\", \"جزر مارتينيك - 124\", \"جزر ماريانا الشمالية - 280\", \"جزر موريشيوس - 44\", \"جزيرة الآند - 291\", \"جزيرة بوفية - 285\", \"جزيرة كريسميس - 284\", \"جزيرة مان - 277\", \"جمهورية القمر المتحدة - 65\", \"جمهورية الكونغو - 258\", \"جمهورية بالو - 341\", \"جمهورية جزر الرأس الأخضر-236\", \"جمهورية جزر مارشال - 244\", \"جمهورية شمال قبرص التركية - 259\", \"جمهورية كيريباتي - 245\", \"جمهورية ناورو - 345\", \"جمهورية هنغاريا - 104\", \"جنوب أفريقيا - 57\", \"جواز السلطة الفلسطينية - 251\", \"جورجيا - 213\", \"جورجيا الجنوبية وجزر ساندويتش-289\", \"جيبوتي - 22\", \"جيرسي - 278\", \"داغستان - 227\", \"داهومي - 225\", \"دولة ليبيا - 13\", \"دومينيكا - 294\", \"رواندا - 50\", \"روسيا - 183\", \"روسيا البيضاء - 102 \", \"رومانيا - 98\", \"رينيون - 268\", \"ريونيون - 268\", \"زامبيا - 62\", \"زاميبيا - 64\", \"زائير - 61\", \"زيمبابوي - 49\", \"ساحل العاج - 36\", \"ساموا - 252\", \"سان بيار وميكولون - 266\", \"سان مارينو - 85\", \"سانت بارتليمي - 287\", \"سانت فنسنت وجزر غرينادين-335\", \"سانت كريستوفر ونيفنز - 217\", \"سانت لوسيا - 126\", \"سانت مارتن الفرنسية - 279\", \"سانت هيلانا - 141\", \"ساوتومي وبرنسيب - 346\", \"سفالبارد وجان مايان - 269\", \"سلطنة بروناي دار السلام - 342\", \"سلطنة عمان - 19\", \"سلوفاكيا - 201\", \"سلوفينيا - 198\", \"سنغافوره - 168\", \"سوازيلاند - 54\", \"سوريا - 10\", \"سورينام - 142\", \"سويسرا - 86\", \"سيراليون - 53\", \"سيكيم - 167\", \"سيلان - سيريلانكا - 149\", \"صربيا - 232\", \"طاجيكستان - 210\", \"عفار وعيسى - 24\", \"غابون - 32\", \"غامبيا - 185\", \"غانا - 33\", \"غرب ساموا - 176\", \"غرينادا - 115\", \"غرينلاند - 275\", \"غواتيمالا - 133\", \"غواديلوب - 132\", \"غوام - 274\", \"غويانا - 116\", \"غيانا الفرنسية - 114\", \"غينيا - 34\", \"غينيا الإستوائية - 66\", \"غينيا الجديدة - 239\", \"غينيا بيساو - 35\", \"فانواتو - 228\", \"فرنسا - 74\", \"فلسطين - 4\", \"فلسطيني/العراق - 188\", \"فلسطيني/اليمن - 191\", \"فلسطيني/سوريا - 189\", \"فلسطيني/لبنان - 190\", \"فلسطيني/مصر - 187\", \"فنزويلا - 123\", \"فنلندا - 73\", \"فورموزا - 150\", \"فيتنام - 172\", \"فيجي - 177\", \"فينسنت - 230\", \"قبرص - 71\", \"قطر - 18\", \"قيرغيزستان - 207\", \"كازاخستان - 206\", \"كرواتيا - 100\", \"كمبوديا - 148\", \"كندا - 128\", \"كوبا - 130\", \"كوريا - 20\", \"كوريا الديمقراطية - 231\", \"كوستاريكا - 129\", \"كوسوفو - 247\", \"كولومبيا - 111\", \"كينيا - 37\", \"لاتفيا - 101\", \"لاوس - 158\", \"لبنان - 11\", \"لتوانيا - 99\", \"لوكسمبرغ - 79\", \"ليبيريا - 39\", \"ليختنشتاين - 182\", \"ليسوتو - 40\", \"ليكتنزتايس - 80 \", \"مالاوي - 42\", \"مالطا - 81\", \"مالي - 43\", \"ماليزيا - 161\", \"مدغشقر - 41\", \"مصر - 7\", \"مقدونيا - 199\", \"مكاو - 159\", \"منغوليا - 162\", \"موريتانيا - 5\", \"موزامبيق - 45\", \"مولدوفا - 209\", \"موناكو - 82\", \"مونتسيرات - 292\", \"مونتينيغرو - 260\", \"ميانمار - 179\", \"ناميبيا - 46\", \"نايو - 264\", \"نيجيريا - 48\", \"نيكاراغوا - 139\", \"نيوزيلاندا - 175\", \"نيوكاليدونيا - 263\", \"هاييتي - 134\", \"هندوراس - 135\", \"هوت ريفر - 255\", \"هولندا - 75\", \"هونج كونج - 151\", \"يوغسلافيا - 96\"], \"editable_choice\": true}, {\"key\": \"1:38\", \"name\": \"Occupation2\", \"type\": \"Text\", \"value\": \"مهندس\", \"rect\": [286.4729919433594, 377.072998046875, 388.3630065917969, 392.5269775390625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:39\", \"name\": \"salary\", \"type\": \"Text\", \"value\": \"900\", \"rect\": [179.79800415039062, 377.0309753417969, 220.3090057373047, 392.7779846191406], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:40\", \"name\": \"Dropdown2\", \"type\": \"ComboBox\", \"value\": \"محافطة حولي\", \"rect\": [19.90920066833496, 377.0539855957031, 135.51800537109375, 392.5749816894531], \"max_length\": 0, \"read_only\": false, \"choices\": [\" --- إختر المحافظة ---\", \"محافظة العاصمة\", \"محافطة حولي\", \"محافطة الفروانية\", \"محافطة مبارك الكبير\", \"محافطة الأحمدي\", \"محافطة الجهراء\"], \"editable_choice\": false}, {\"key\": \"1:41\", \"name\": \"Dropdown3\", \"type\": \"ComboBox\", \"value\": \"السالمية\", \"rect\": [413.54901123046875, 394.5419921875, 522.0460205078125, 410.0479736328125], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر / أدخل المنطقة ---\", \"أبرق خيطان\", \"أبوالحصانية\", \"أبوحليفة\", \"اشبيلية\", \"الأحمدي\", \"الأندلس\", \"البدع\", \"الجابرية\", \"الجليعة\", \"الجهراء\", \"الجهراء الجديدة\", \"الجهراء الصناعية\", \"الخالدية\", \"الخيران\", \"الخيران السكنية\", \"الدسمة\", \"الدوحة\", \"الرابية\", \"الرحاب\", \"الرقة\", \"الرقعي\", \"الرميثية\", \"الروضة\", \"الروضتين\", \"الري\", \"الري الصناعي\", \"الزهراء\", \"الزور\", \"السالمي\", \"السالمية\", \"السرة\", \"السلام\", \"الشامية\", \"الشدادية\", \"الشرق\", \"الشريط الساحلي\", \"الشعب\", \"الشعب البحري\", \"الشعيبة\", \"الشهداء\", \"الشويخ السكنية\", \"الشويخ الصناعية\", \"الصالحية\", \"الصباحية\", \"الصبية\", \"الصديق\", \"الصليبخات\", \"الصليبية\", \"الصليبية الصناعية\", \"الضباعية\", \"الضجيج\", \"الظهر\", \"العارضية\", \"العبدلي\", \"العدان\", \"العديلية\", \"العقيلة\", \"العمرية\", \"العيون\", \"الفحيحيل\", \"الفردوس \", \"الفروانية\", \"الفنطاس\", \"الفنيطيس\", \"الفيحاء\", \"القادسية\", \"القبلة\", \"القرين\", \"القصر\", \"القصور\", \"القيروان\", \"المرقاب\", \"المسايل\", \"المسيلة\", \"المنصورية\", \"المنقف\", \"المهبولة\", \"النزهة\", \"النسيم\", \"النعيم\", \"النقرة\", \"النهضة\", \"النويصيب\", \"الواحة\", \"الوفرة\", \"اليرموك\", \"أمغرة الصناعية\", \"بنيد القار\", \"بيان\", \"تيماء\", \"جابر الأحمد\", \"جزيرة فيلكا\", \"جليب الشيوخ\", \"حطين\", \"حولي\", \"خيطان\", \"خيطان الجديدة\", \"دسمان\", \"سعد العبدالله\", \"سلوى\", \"شاليهات الجليعة\", \"شاليهات الخيران\", \"شاليهات الدوحه\", \"شاليهات الزور\", \"شاليهات الضباعية\", \"شاليهات بنيدر\", \"شاليهات بنيدر \", \"شاليهات ميناء عبدالله\", \"شرق الصليبيخات\", \"شمال غرب الصليبيخات\", \"صباح الأحمد\", \"صباح الأحمد البحرية\", \"صبحان الصناعية\", \"ضاحية جابر العلي\", \"ضاحية صباح السالم\", \"ضاحية صباح الناصر\", \"ضاحية عبدالله السالم\", \"ضاحية عبدالله المبارك\", \"ضاحية على صباح السالم\", \"علي صباح السالم\", \"غرب الفنيطيس\", \"غرب المسيلة\", \"غرناطة\", \"فهد الأحمد\", \"قرطبة\", \"كبد\", \"كيفان\", \"مبارك العبدالله\", \"مبارك الكبير\", \"مشرف\", \"ميدان حولي\", \"ميناء الدوحة\", \"ميناء عبدالله\", \"هدية\"], \"editable_choice\": true}, {\"key\": \"1:42\", \"name\": \"Block\", \"type\": \"Text\", \"value\": \"7\", \"rect\": [347.4989929199219, 394.60498046875, 388.89300537109375, 409.99798583984375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:43\", \"name\": \"Street\", \"type\": \"Text\", \"value\": \"12\", \"rect\": [222.68800354003906, 394.7419738769531, 318.2619934082031, 409.697998046875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:44\", \"name\": \"Building\", \"type\": \"Text\", \"value\": \"9\", \"rect\": [137.13299560546875, 394.8509826660156, 177.9929962158203, 410.052978515625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:45\", \"name\": \"Tel\", \"type\": \"Text\", \"value\": \"50009211\", \"rect\": [19.145299911499023, 394.5489807128906, 100.06199645996094, 409.7229919433594], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:46\", \"name\": \"cid-old\", \"type\": \"Text\", \"value\": \"\", \"rect\": [179.91400146484375, 659.657958984375, 510.14300537109375, 675.7869873046875], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:47\", \"name\": \"Text1124456\", \"type\": \"Text\", \"value\": \"\", \"rect\": [179.7100067138672, 677.4619750976562, 411.6289978027344, 693.323974609375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}], \"text_lines\": [{\"text\": \"دوﻟﺔ اﻟﻛوﯾت\", \"rect\": [501.8800048828125, 115.58174896240234, 544.7880249023438, 131.3910369873047]}, {\"text\": \" \", \"rect\": [498.689453125, 115.58174896240234, 501.7585754394531, 131.3910369873047]}, {\"text\": \" ﻧﻣوذج\", \"rect\": [406.4530029296875, 46.187259674072266, 439.23638916015625, 65.75901794433594]}, {\"text\": \"طﻠب\", \"rect\": [414.5140075683594, 73.74397277832031, 434.197998046875, 93.25997161865234]}, {\"text\": \"وزارة اﻟداﺧﻠﯾﺔ\", \"rect\": [48.40370178222656, 106.1427230834961, 99.099365234375, 121.9520034790039]}, {\"text\": \" \", \"rect\": [45.21314239501953, 106.1427230834961, 48.28226089477539, 121.9520034790039]}, {\"text\": \"اﻹدارة اﻟﻌﺎﻣﺔ ﻟﺷؤون اﻹﻗﺎﻣﺔ \", \"rect\": [20.492700576782227, 118.7417221069336, 123.8746337890625, 134.55101013183594]}, {\"text\": \"اﻟرﻗم اﻟﻣدﻧﻲ ﺗﺎرﯾﺦ اﻟﻣﯾﻼد \", \"rect\": [228.61279296875, 166.002197265625, 529.8037719726562, 181.52517700195312]}, {\"text\": \"رﻗم اﻟﻣرﺟﻊ\", \"rect\": [492.0, 186.522216796875, 528.7155151367188, 200.78494262695312]}, {\"text\": \" \", \"rect\": [489.1116027832031, 186.522216796875, 491.8804931640625, 200.78494262695312]}, {\"text\": \"اﻟﺟﻧس ﻣﻛﺎن اﻟﻣﯾﻼد \", \"rect\": [230.872802734375, 186.522216796875, 370.08172607421875, 200.78494262695312]}, {\"text\": \" اﻹﺳم اﻟﻛﺎﻣل\", \"rect\": [488.4020080566406, 207.42071533203125, 529.6318969726562, 221.30496215820312]}, {\"text\": \"Full Name\", \"rect\": [151.2010040283203, 226.61920166015625, 198.7198486328125, 240.88192749023438]}, {\"text\": \"رﻗم ﺟواز اﻟﺳﻔر \", \"rect\": [481.9128112792969, 245.08221435546875, 535.7862548828125, 259.3449401855469]}, {\"text\": \" ﻧوع اﻟﺟواز\", \"rect\": [287.8290100097656, 245.32470703125, 326.61328125, 259.2089538574219]}, {\"text\": \" ﺗﺎرﯾﺦ إﺻدار ﺟواز اﻟﺳﻔر ﺗﺎرﯾﺦ إﻧﺗﮭﺎء اﻟﺟواز\", \"rect\": [297.4169921875, 264.292724609375, 550.14990234375, 279.1449279785156]}, {\"text\": \"اﻟﺟﻧﺳﯾﺔ\", \"rect\": [534.3599853515625, 286.002197265625, 559.7947998046875, 300.2649230957031]}, {\"text\": \"  اﻟﻣﮭﻧﺔ اﻟﻌﻼﻗﺔ ﺑﺎﻟﻛﻔﯾل\", \"rect\": [231.5240020751953, 285.1527099609375, 534.2404174804688, 300.2649230957031]}, {\"text\": \"  اﻟﻌﺎﺋل- ﺑﯾﺎﻧﺎت ﺻﺎﺣب اﻟﻌﻣل\", \"rect\": [236.28700256347656, 302.0539855957031, 403.2190246582031, 327.14599609375]}, {\"text\": \" اﻟرﻗم اﻟﻣدﻧﻲ رﻗم اﻟﻣرﺟﻊ / اﻟﺷﺧﺻﯾﺔ اﻹﻋﺗﺑﺎرﯾﺔ\", \"rect\": [160.3679962158203, 325.42071533203125, 567.1264038085938, 339.5909423828125]}, {\"text\": \" اﻹﺳم – اﻟﺟﮭﺔ اﻟﺣﻛوﻣﯾﺔ – اﻟﺷرﻛﺔ\", \"rect\": [432.02398681640625, 344.14068603515625, 546.0379028320312, 358.0249328613281]}, {\"text\": \" اﻹﯾﻣﯾل\", \"rect\": [535.9290161132812, 360.460693359375, 559.73388671875, 374.3449401855469]}, {\"text\": \"اﻟرﻗم اﻵﻟﻲ ﻟﻠﻌﻧوان \", \"rect\": [198.9528045654297, 360.08221435546875, 261.7254638671875, 374.3449401855469]}, {\"text\": \"اﻟﺟﻧﺳﯾﺔ \", \"rect\": [533.4727783203125, 377.60223388671875, 561.7947998046875, 391.8649597167969]}, {\"text\": \" اﻟﻣﮭﻧﺔ\", \"rect\": [388.4389953613281, 377.7257080078125, 411.1577453613281, 391.6099548339844]}, {\"text\": \"اﻟراﺗب \", \"rect\": [239.9927978515625, 377.60223388671875, 263.0440368652344, 391.8649597167969]}, {\"text\": \" اﻟﻣﺣﺎﻓظﺔ\", \"rect\": [140.16700744628906, 379.37969970703125, 171.4812469482422, 393.2639465332031]}, {\"text\": \" اﻟﻣﻧطﻘﺔ\", \"rect\": [535.7630004882812, 396.3987121582031, 562.4347534179688, 410.282958984375]}, {\"text\": \"اﻟﻣﺑﻧﻰ اﻟﮭﺎﺗف \", \"rect\": [104.51280212402344, 395.0022277832031, 209.64590454101562, 409.26495361328125]}, {\"text\": \" إﻗرار وﺗﻌﮭد\", \"rect\": [402.0570068359375, 409.6512451171875, 458.7364807128906, 429.2230224609375]}, {\"text\": \"• \", \"rect\": [557.5694580078125, 427.6783752441406, 565.8384399414062, 442.74798583984375]}, {\"text\": \"•\", \"rect\": [560.760009765625, 456.94476318359375, 565.8384399414062, 470.4687805175781]}, {\"text\": \"•\", \"rect\": [560.760009765625, 500.58477783203125, 565.8384399414062, 514.1087646484375]}, {\"text\": \" ..................................\", \"rect\": [452.40130615234375, 610.9949340820312, 559.3884887695312, 626.0645751953125]}, {\"text\": \".................................\", \"rect\": [314.40130615234375, 610.9949340820312, 415.3793029785156, 626.0645751953125]}, {\"text\": \" \", \"rect\": [311.21075439453125, 610.9949340820312, 314.2798767089844, 626.0645751953125]}, {\"text\": \"Certificate precedents and decent health certificate prove to \", \"rect\": [39.554901123046875, 705.3475952148438, 310.1014099121094, 718.9429931640625]}, {\"text\": \"be free of precedents and improper health otherwise return \", \"rect\": [39.554901123046875, 716.871337890625, 310.1412353515625, 730.4667358398438]}, {\"text\": \"him to his country at my expense. \", \"rect\": [39.554901123046875, 728.39501953125, 191.1261749267578, 741.9904174804688]}, {\"text\": \"•\", \"rect\": [20.940000534057617, 427.34320068359375, 25.5216007232666, 439.544189453125]}, {\"text\": \"ﺑﯾﺎﻧﺎت اﻟﻣﺗﻧﺎزل \", \"rect\": [246.03900146484375, 635.6320190429688, 336.41326904296875, 661.4080200195312]}, {\"text\": \" اﻟرﻗم\", \"rect\": [542.280029296875, 659.9017333984375, 562.43798828125, 675.7110595703125]}, {\"text\": \"اﻟﻣدﻧﻲ \", \"rect\": [516.53271484375, 659.9017333984375, 542.2810668945312, 675.7110595703125]}, {\"text\": \" اﻟﺗوﻗﯾﻊ\", \"rect\": [142.0800018310547, 662.3016967773438, 169.55523681640625, 678.1110229492188]}, {\"text\": \"واﻟﺧﺗم \", \"rect\": [142.73269653320312, 675.021728515625, 168.54095458984375, 690.8310546875]}, {\"text\": \" اﻹﺳم – اﻟﺟﮭﺔ اﻟﺣﻛوﻣﯾﺔ – اﻟﺷرﻛﺔ\", \"rect\": [426.8580017089844, 677.8412475585938, 553.235107421875, 693.2310180664062]}, {\"text\": \"..................... : ﻣوظف اﻹﺳﺗﻘﺑﺎل.............................\", \"rect\": [346.3157043457031, 716.3016967773438, 566.9111328125, 732.1110229492188]}, {\"text\": \" \", \"rect\": [343.1251525878906, 716.3016967773438, 346.19427490234375, 732.1110229492188]}, {\"text\": \".......................................................... : اﻟﺗوﻗﯾﻊ\", \"rect\": [355.67999267578125, 754.2217407226562, 567.21142578125, 770.0310668945312]}, {\"text\": \"  ...\", \"rect\": [343.3703918457031, 754.2217407226562, 355.63580322265625, 770.0310668945312]}, {\"text\": \"اﻟﺧﺗم\", \"rect\": [549.3599853515625, 792.1417236328125, 567.1156616210938, 807.9510498046875]}, {\"text\": \" \", \"rect\": [546.3571166992188, 792.1417236328125, 549.4262084960938, 807.9510498046875]}, {\"text\": \": ...............................................................\", \"rect\": [347.16241455078125, 792.1417236328125, 546.4183959960938, 807.9510498046875]}, {\"text\": \" \", \"rect\": [343.97186279296875, 792.1417236328125, 347.0409851074219, 807.9510498046875]}, {\"text\": \": اﻟﻣﻼﺣظﺎت \", \"rect\": [233.45269775390625, 705.3817138671875, 280.076904296875, 721.1910400390625]}, {\"text\": \"ﺑﯾﺎﻧﺎت اﻟﻘﺎدم / اﻟﻣﻘﯾم\", \"rect\": [261.2869873046875, 139.27096557617188, 379.6640319824219, 164.36297607421875]}, {\"text\": \" \", \"rect\": [31.325000762939453, 449.9839782714844, 34.10499954223633, 463.2939758300781]}, {\"text\": \"Declaration and Undertaking\", \"rect\": [78.7300033569336, 411.5279846191406, 243.34207153320312, 428.71197509765625]}, {\"text\": \" Data declared in this application is correct and that I abide \", \"rect\": [22.375003814697266, 428.3079833984375, 290.7250061035156, 441.61798095703125]}, {\"text\": \"by the policies and provisions of the law .a\", \"rect\": [31.88201904296875, 437.9839782714844, 221.26898193359375, 451.2939758300781]}, {\"text\": \" assume full responsibility for the employee during his stay\", \"rect\": [31.152999877929688, 449.9839782714844, 292.4151306152344, 463.2939758300781]}, {\"text\": \"  \", \"rect\": [20.829999923706055, 488.56298828125, 29.388999938964844, 505.49798583984375]}, {\"text\": \" and will return him to his home country on my own\", \"rect\": [26.975000381469727, 462.1089782714844, 254.36106872558594, 475.4189758300781]}, {\"text\": \" upon expiration or termination of his residency\", \"rect\": [26.967002868652344, 474.802978515625, 236.48309326171875, 488.11297607421875]}, {\"text\": \"on the back of the entry visa form .a\", \"rect\": [30.386999130249023, 546.6139526367188, 191.08506774902344, 559.9239501953125]}, {\"text\": \" إﺳم وﺗوﻗﯾﻊ ﻣﻘدم اﻟطﻠب                     ﺧﺗم ﺻﺎﺣب اﻟﻌﻣل\", \"rect\": [330.8609924316406, 577.4392700195312, 543.0330810546875, 594.0400390625]}, {\"text\": \"• \", \"rect\": [21.547000885009766, 450.9451904296875, 28.95600128173828, 464.9209899902344]}, {\"text\": \"• •\", \"rect\": [16.628000259399414, 493.2449951171875, 26.95800018310547, 512.0999755859375]}, {\"text\": \" .................................\", \"rect\": [179.46600341796875, 611.1448364257812, 283.6350402832031, 626.2144775390625]}, {\"text\": \" .................................\", \"rect\": [44.32537841796875, 610.9351196289062, 148.49444580078125, 626.0047607421875]}, {\"text\": \"اﻟﺷﺎرع\", \"rect\": [321.3659973144531, 394.7267150878906, 343.9453125, 408.6109619140625]}, {\"text\": \"اﻟﻘطﻌﺔ \", \"rect\": [388.22698974609375, 395.91571044921875, 411.6429443359375, 409.7999572753906]}, {\"text\": \"اﻟﻣﮭﻧﺔ\", \"rect\": [232.72500610351562, 286.3826904296875, 252.68629455566406, 300.2669372558594]}, {\"text\": \" ﺳﻣﺔ\", \"rect\": [365.1940002441406, 48.26897430419922, 382.3539733886719, 62.2089729309082]}, {\"text\": \"دﺧول\", \"rect\": [366.3219909667969, 60.26897430419922, 384.00201416015625, 74.20897674560547]}, {\"text\": \"إﻗﺎﻣﺔ إذن\", \"rect\": [204.31900024414062, 48.87297821044922, 301.5299987792969, 68.99199676513672]}, {\"text\": \"ﻏﯾﺎب\", \"rect\": [204.11900329589844, 60.87297821044922, 221.0690155029297, 74.81298065185547]}, {\"text\": \" إن اﻟﺑﯾﺎﻧﺎت اﻟﻣدرﺟﺔ ﺑﮭذا اﻟطﻠب ﺻﺣﯾﺣﺔ وأﻟﺗزم ﺑﺗﻧﻔﯾذ ﻣﺎ ﺟﺎء\", \"rect\": [313.1839904785156, 426.27398681640625, 549.980224609375, 443.0019836425781]}, {\"text\": \" أﻋﯾده إﻟﻰ ﺑﻠده اﻷﺻﻠﻲ ﻋﻠﻰ ﻧﻔﻘﺗﻲ اﻟﺧﺎﺻﺔ ﻋﻧد إﻧﺗﮭﺎء / إﻧﮭﺎء\", \"rect\": [313.4020080566406, 470.4739685058594, 550.1863403320312, 487.20196533203125]}, {\"text\": \". إﻗﺎﻣﺗﮫ\", \"rect\": [514.7470092773438, 483.8739929199219, 543.7029418945312, 500.60198974609375]}, {\"text\": \"أﻧﮫ ﻏﯾر ﻣطﻠوب وﺧﺎل ﻣن اﻟﺳواﺑق وإذا ﺛﺑت ﺑﻌد دﺧوﻟﮫ ﻏﯾر \", \"rect\": [318.51300048828125, 498.27398681640625, 550.197021484375, 515.0020141601562]}, {\"text\": \" ذﻟك أو ﺛﺑت ﺑﺄﻧﮫ ﻏﯾرﻻﺋق ﺻﺣﯾﺎً, أﻟﺗزم ﺑﺈﻋﺎدﺗﮫ ﻋﻠﻰ ﻧﻔﻘﺗﻲ\", \"rect\": [327.4469909667969, 511.69000244140625, 550.1951904296875, 529.4020385742188]}, {\"text\": \".اﻟﺧﺎﺻﺔ إﻟﻰ ﺑﻠده\", \"rect\": [478.5769958496094, 527.073974609375, 543.6650390625, 543.802001953125]}, {\"text\": \"أن أﻟﺗزم ﺑﻘﺎﻧون إﻗﺎﻣﺔ اﻷﺟﺎﻧب واﻟﻠواﺋﺢ اﻟﺗﻧﻔﯾذﯾﺔ ﻟﮫ واﻟﺗﻌﻠﯾﻣﺎت \", \"rect\": [309.23797607421875, 541.4739379882812, 550.0662841796875, 558.2019653320312]}, {\"text\": \" .اﻟﺻادرة اﻟﻣﺑﯾﻧﺔ ﺧﻠف ﺳﻣﺔ اﻟدﺧول\", \"rect\": [412.4320068359375, 554.9089965820312, 550.3680419921875, 571.6370239257812]}, {\"text\": \"• \", \"rect\": [557.5694580078125, 541.1983642578125, 565.8384399414062, 556.2680053710938]}, {\"text\": \"•\", \"rect\": [20.940000534057617, 491.31817626953125, 25.5216007232666, 503.5191650390625]}, {\"text\": \"•To abide by the residency laws and regulations mentioned!\", \"rect\": [22.839000701904297, 535.3181762695312, 291.9189758300781, 548.93994140625]}, {\"text\": \".ﺑﺄﺣﻛﺎم اﻟﻘﺎﻧون\", \"rect\": [485.90301513671875, 440.6739807128906, 543.623046875, 457.4019775390625]}, {\"text\": \"أﺗﻌﮭد ﺑﺄﻧﮫ ﯾﻌﻣل ﻟدي وﻣﺳؤول ﻋﻧﮫ أﺛﻧﺎء ﻣدة إﻗﺎﻣﺗﮫ وأﺗﻌﮭد ﺑﺄن   expense. .a\", \"rect\": [252.65899658203125, 455.073974609375, 544.5202026367188, 475.12799072265625]}, {\"text\": \".\", \"rect\": [239.15499877929688, 475.1149597167969, 245.15499877929688, 487.29498291015625]}, {\"text\": \"I\", \"rect\": [28.145000457763672, 451.281982421875, 33.64500045776367, 462.4469909667969]}, {\"text\": \" The employee has a clean criminal record with no  violations\", \"rect\": [21.733999252319336, 491.7079772949219, 296.4061279296875, 503.8979797363281]}, {\"text\": \" against him and is in good health , I shall  return him to his\", \"rect\": [21.733997344970703, 502.5449523925781, 285.0609130859375, 514.7349243164062]}, {\"text\": \" home country at my own expense if the above is discovered\", \"rect\": [22.733997344970703, 513.3819580078125, 292.17205810546875, 525.7479858398438]}, {\"text\": \"not to be true . a a\", \"rect\": [25.389999389648438, 524.218994140625, 105.822998046875, 537.6950073242188]}, {\"text\": \"• •\", \"rect\": [560.5689697265625, 500.1983947753906, 568.7164916992188, 515.2680053710938]}, {\"text\": \"• •\", \"rect\": [559.9739990234375, 456.79437255859375, 568.1215209960938, 471.8639831542969]}, {\"text\": \" •\", \"rect\": [557.5693969726562, 496.4383850097656, 565.83837890625, 511.50799560546875]}, {\"text\": \" •\", \"rect\": [557.5693969726562, 454.4422302246094, 565.83837890625, 469.5118408203125]}, {\"text\": \"Signature of Applicant           Employer Seal\", \"rect\": [39.257999420166016, 578.5912475585938, 266.8807678222656, 593.9810180664062]}, {\"text\": \"ﻣﺴﻮدة ﺧﻴﺎﻟﻴﺔ ﺗﺪرﻳﺒﻴﺔ — ﻻ ﺗﻘﺪﻳﻢ ﺣﻜﻮﻣﻲ\", \"rect\": [229.3648223876953, 120.74800872802734, 380.46588134765625, 131.2150115966797]}, {\"text\": \"ةديدج تانايب ةعابطل لوقحلا حسمل طغضإ\", \"rect\": [229.916015625, 5.185760498046875, 378.736328125, 24.741296768188477]}, {\"text\": \"ﺣﻮﻟﻲ\", \"rect\": [154.8788604736328, 28.363983154296875, 177.61886596679688, 39.993980407714844]}, {\"text\": \"--- إﺧﺘﺮ اﻟﻨﻮع ---\", \"rect\": [317.2688293457031, 76.49600219726562, 386.0788269042969, 88.1259994506836]}, {\"text\": \"22\", \"rect\": [290.0406799316406, 76.52798461914062, 302.76068115234375, 88.1579818725586]}, {\"text\": \" إﻟﺘﺤﺎق ﺑﻌﺎﺋﻞ--- إﺧﺘﺮ اﻟﻨﻮع ---\", \"rect\": [154.9988250732422, 76.49996948242188, 290.031982421875, 88.1579818725586]}, {\"text\": \"ﺗﺠﺪﻳﺪ\", \"rect\": [155.07933044433594, 97.52798461914062, 177.6093292236328, 109.1579818725586]}, {\"text\": \"290020200221\", \"rect\": [379.1363525390625, 164.07595825195312, 455.45635986328125, 175.70596313476562]}, {\"text\": \"1990-02-02\", \"rect\": [161.46676635742188, 164.07595825195312, 219.54676818847656, 175.70596313476562]}, {\"text\": \"00120031أﻧﺜﻰ\", \"rect\": [286.8037414550781, 184.40701293945312, 455.56353759765625, 196.19400024414062]}, {\"text\": \"ﻋﻤّﺎن\", \"rect\": [135.05274963378906, 184.39797973632812, 157.19088745117188, 197.73696899414062]}, {\"text\": \"ﻟﻴﻠﻰ ﺳﺎﻣﺮ ﺣﺴﻦ\", \"rect\": [134.8291473388672, 204.26498413085938, 203.96914672851562, 215.89498901367188]}, {\"text\": \"LAYLA SAMER HASAN\", \"rect\": [462.012939453125, 224.85195922851562, 569.3929443359375, 236.48196411132812]}, {\"text\": \"P0091122ﻋﺎدي\", \"rect\": [135.0591583251953, 244.79299926757812, 455.52960205078125, 256.4280090332031]}, {\"text\": \"2024-02-01\", \"rect\": [397.27777099609375, 263.5389709472656, 455.3577880859375, 275.1689758300781]}, {\"text\": \"2034-01-31\", \"rect\": [224.8697509765625, 264.1759948730469, 282.94976806640625, 275.8059997558594]}, {\"text\": \"ﻣﻌﻠﻤﺔ\", \"rect\": [135.50733947753906, 284.4670104980469, 160.13734436035156, 296.0970153808594]}, {\"text\": \"زوﺟﺔ\", \"rect\": [258.0010681152344, 284.1390075683594, 279.2110900878906, 295.7690124511719]}, {\"text\": \"اﻷردن - \", \"rect\": [423.1942443847656, 284.0199890136719, 458.3042297363281, 295.6499938964844]}, {\"text\": \"6\", \"rect\": [416.87701416015625, 284.0199890136719, 423.23699951171875, 295.6499938964844]}, {\"text\": \"288010100113\", \"rect\": [445.00836181640625, 325.1399841308594, 521.328369140625, 336.7699890136719]}, {\"text\": \"00118820\", \"rect\": [83.34855651855469, 325.1470031738281, 134.2285614013672, 336.7770080566406]}, {\"text\": \"ﺳﺎﻣﺮ ﺧﺎﻟﺪ ﺣﺴﻦ\", \"rect\": [20.04178237915039, 342.62799072265625, 89.00177764892578, 354.25799560546875]}, {\"text\": \"samer@ﬁctional.example\", \"rect\": [393.68310546875, 359.8539733886719, 520.97314453125, 371.4839782714844]}, {\"text\": \"00011902\", \"rect\": [126.0115737915039, 359.7409973144531, 176.89157104492188, 371.3710021972656]}, {\"text\": \"اﻷردن - \", \"rect\": [421.1432189941406, 377.91998291015625, 456.2532043457031, 389.54998779296875]}, {\"text\": \"6ﻣﻬﻨﺪس900ﻣﺤﺎﻓﻄﺔ ﺣﻮﻟﻲ\", \"rect\": [20.87407684326172, 377.7509765625, 421.18597412109375, 389.54998779296875]}, {\"text\": \"اﻟﺴﺎﻟﻤﻴﺔ7\", \"rect\": [381.53070068359375, 395.2619934082031, 449.5406799316406, 406.9549865722656]}, {\"text\": \"12\", \"rect\": [304.5373840332031, 395.46197509765625, 317.25738525390625, 407.09197998046875]}, {\"text\": \"9\", \"rect\": [170.6306915283203, 395.57098388671875, 176.99069213867188, 407.20098876953125]}, {\"text\": \"50009211\", \"rect\": [48.16355895996094, 395.26898193359375, 99.04356384277344, 406.89898681640625]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [395.6400146484375, 26.31341552734375, 455.52001953125, 115.88043212890625]}, {\"kind\": \"rectangle\", \"coordinates\": [400.79998779296875, 47.51995849609375, 450.3599853515625, 63.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [400.79998779296875, 63.5999755859375, 450.3599853515625, 79.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.4325714111328, 26.280029296875, 395.15997314453125, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 26.280029296875, 395.6409912109375, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.6400146484375, 26.280029296875, 455.52001953125, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 26.280029296875, 456.0, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 26.280029296875, 456.0, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 26.75994873046875, 152.95999145507812, 50.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [395.20989990234375, 26.302978515625, 395.57501220703125, 114.417724609375]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 26.533203125, 456.0, 115.292236328125]}, {\"kind\": \"rectangle\", \"coordinates\": [355.44000244140625, 48.04522705078125, 395.1600036621094, 74.1842041015625]}, {\"kind\": \"rectangle\", \"coordinates\": [360.6000061035156, 49.47998046875, 390.0, 61.0]}, {\"kind\": \"rectangle\", \"coordinates\": [360.6000061035156, 60.99993896484375, 390.0, 72.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [366.0, 60.51995849609375, 383.6400146484375, 72.39996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [274.9200134277344, 48.3736572265625, 314.6400146484375, 74.27838134765625]}, {\"kind\": \"rectangle\", \"coordinates\": [280.0799865722656, 55.239990234375, 309.47998046875, 66.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [193.4045867919922, 48.0416259765625, 233.85491943359375, 74.02447509765625]}, {\"kind\": \"rectangle\", \"coordinates\": [199.44000244140625, 49.47998046875, 228.9600067138672, 61.0]}, {\"kind\": \"rectangle\", \"coordinates\": [208.32000732421875, 49.0, 219.24000549316406, 60.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [199.44000244140625, 60.99993896484375, 228.9600067138672, 72.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [205.32000732421875, 60.51995849609375, 222.24000549316406, 72.39996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 50.15997314453125, 152.95999145507812, 50.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.68614196777344, 48.15997314453125, 193.7930145263672, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [193.1303253173828, 48.15997314453125, 233.9938201904297, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.47999572753906, 48.15997314453125, 274.32000732421875, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [273.2865905761719, 48.15997314453125, 314.63055419921875, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 49.15997314453125, 315.1200256347656, 49.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.1199951171875, 48.15997314453125, 354.9599914550781, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [354.9599914550781, 49.15997314453125, 355.44000244140625, 49.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [355.44000244140625, 48.15997314453125, 395.1600036621094, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 50.15997314453125, 395.6409912109375, 50.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 50.15997314453125, 456.0, 50.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 50.6563720703125, 152.95999145507812, 76.9691162109375]}, {\"kind\": \"rectangle\", \"coordinates\": [192.8000030517578, 48.370361328125, 193.27999877929688, 73.708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 48.11712646484375, 234.47999572753906, 73.22454833984375]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 48.12420654296875, 315.1200256347656, 73.24285888671875]}, {\"kind\": \"rectangle\", \"coordinates\": [354.9599914550781, 48.1341552734375, 355.44000244140625, 74.76751708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1591796875, 27.0989990234375, 395.6407165527344, 74.9969482421875]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 75.239990234375, 152.95999145507812, 75.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.7665252685547, 74.239990234375, 193.7925567626953, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [190.6363983154297, 74.239990234375, 233.97821044921875, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 73.239990234375, 234.47999572753906, 73.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.47999572753906, 74.239990234375, 274.32000732421875, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [272.1481628417969, 74.239990234375, 314.6234436035156, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 73.239990234375, 315.1200256347656, 73.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.1199951171875, 74.239990234375, 354.9599914550781, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [354.9599914550781, 73.239990234375, 355.44000244140625, 73.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [355.44000244140625, 74.239990234375, 395.1600036621094, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 75.239990234375, 395.6409912109375, 75.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 75.883056640625, 152.95999145507812, 116.42529296875]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 100.44000244140625, 152.95999145507812, 100.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 100.44000244140625, 152.95999145507812, 100.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.65367126464844, 95.44000244140625, 233.99539184570312, 95.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 73.688720703125, 234.47999572753906, 95.2862548828125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 95.34393310546875, 234.47999572753906, 95.921875]}, {\"kind\": \"rectangle\", \"coordinates\": [234.47999572753906, 95.44000244140625, 314.6400146484375, 95.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 73.69171142578125, 315.1200256347656, 95.90899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.1199951171875, 95.44000244140625, 395.1600036621094, 95.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 75.87451171875, 395.6409912109375, 115.781494140625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 100.44000244140625, 395.6409912109375, 100.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.6849365234375, 116.008544921875, 455.5067138671875, 116.380615234375]}, {\"kind\": \"rectangle\", \"coordinates\": [133.563232421875, 138.0068359375, 572.038818359375, 162.03338623046875]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 138.03997802734375, 18.200000762939453, 138.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.786148071289062, 137.4510498046875, 572.44677734375, 137.9310302734375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 138.03997802734375, 572.5199584960938, 138.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 138.471435546875, 18.200000762939453, 222.825927734375]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 137.5478515625, 133.68099975585938, 160.57562255859375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0388793945312, 137.8631591796875, 572.5188598632812, 158.15673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.3270568847656, 162.721923828125, 572.1782836914062, 182.03179931640625]}, {\"kind\": \"rectangle\", \"coordinates\": [459.0773010253906, 167.4407958984375, 567.0103149414062, 180.8424072265625]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 162.659912109375, 285.1199951171875, 181.11907958984375]}, {\"kind\": \"rectangle\", \"coordinates\": [226.9199981689453, 166.39996337890625, 279.9599914550781, 177.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [133.35000610351562, 162.16094970703125, 221.2701873779297, 162.64093017578125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 162.15997314453125, 221.75999450683594, 162.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [219.5208740234375, 162.16094970703125, 572.314697265625, 162.64093017578125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 162.15997314453125, 285.6000061035156, 162.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [286.12646484375, 162.16693115234375, 571.8145751953125, 162.6468505859375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 158.15997314453125, 572.5199584960938, 158.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 158.6400146484375, 18.200000762939453, 175.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 158.7982177734375, 133.68099975585938, 186.625]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 162.59234619140625, 221.75999450683594, 180.664794921875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 162.43243408203125, 285.6000061035156, 180.66375732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [456.79998779296875, 162.404296875, 457.2799987792969, 182.60546875]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 158.806640625, 572.5199584960938, 187.206787109375]}, {\"kind\": \"rectangle\", \"coordinates\": [457.10540771484375, 182.17822265625, 572.1722412109375, 206.8955078125]}, {\"kind\": \"rectangle\", \"coordinates\": [461.6903076171875, 187.91998291015625, 567.0160522460938, 199.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [342.3599853515625, 183.15374755859375, 377.27996826171875, 202.16131591796875]}, {\"kind\": \"rectangle\", \"coordinates\": [347.3999938964844, 187.91998291015625, 372.1199951171875, 199.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 181.1402587890625, 285.1199951171875, 202.35174560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [226.9199981689453, 187.91998291015625, 279.9599914550781, 199.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [133.45849609375, 182.6802978515625, 221.26895141601562, 183.16131591796875]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 180.678955078125, 221.75999450683594, 181.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 182.678955078125, 285.1199951171875, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 180.678955078125, 285.6000061035156, 181.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 182.678955078125, 341.760009765625, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [341.760009765625, 182.678955078125, 342.2409973144531, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [342.239990234375, 182.678955078125, 377.2799987792969, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [377.2799987792969, 182.6751708984375, 377.760009765625, 183.15625]}, {\"kind\": \"rectangle\", \"coordinates\": [377.78460693359375, 182.678955078125, 455.8109130859375, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [449.2799987792969, 182.678955078125, 572.0399780273438, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 181.678955078125, 572.5199584960938, 182.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 176.1600341796875, 18.200000762939453, 199.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 182.1600341796875, 133.68099975585938, 205.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 180.1485595703125, 221.75999450683594, 202.1253662109375]}, {\"kind\": \"rectangle\", \"coordinates\": [341.760009765625, 182.996337890625, 342.2409973144531, 202.53509521484375]}, {\"kind\": \"rectangle\", \"coordinates\": [377.2799987792969, 182.83209228515625, 377.760009765625, 202.45245361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 182.1600341796875, 572.5199584960938, 205.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.1090087890625, 205.67999267578125, 572.1758422851562, 222.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.77252197265625, 208.43994140625, 567.0073852539062, 219.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [133.5970458984375, 202.20001220703125, 305.00189208984375, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 202.20001220703125, 221.75999450683594, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.92138671875, 202.20001220703125, 285.11993408203125, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 202.20001220703125, 285.6000061035156, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 202.20001220703125, 341.760009765625, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [341.7601623535156, 202.19921875, 342.24114990234375, 202.67919921875]}, {\"kind\": \"rectangle\", \"coordinates\": [342.239990234375, 202.20001220703125, 377.2799987792969, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [377.2799987792969, 202.20001220703125, 377.760009765625, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [377.760009765625, 202.20001220703125, 448.801025390625, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [446.49267578125, 202.20001220703125, 572.0343017578125, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 205.20001220703125, 572.5199584960938, 205.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 199.67999267578125, 18.200000762939453, 216.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 205.67999267578125, 133.68099975585938, 222.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [456.79998779296875, 181.2900390625, 457.2799987792969, 223.3529052734375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 205.70892333984375, 572.5199584960938, 224.7210693359375]}, {\"kind\": \"rectangle\", \"coordinates\": [133.23818969726562, 223.23388671875, 220.43638610839844, 242.77069091796875]}, {\"kind\": \"rectangle\", \"coordinates\": [141.73245239257812, 225.9599609375, 220.44078063964844, 237.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [133.50914001464844, 222.718994140625, 285.11334228515625, 223.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.14837646484375, 222.718994140625, 448.7024230957031, 223.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [442.0836486816406, 222.718994140625, 572.0253295898438, 223.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 222.718994140625, 572.5199584960938, 223.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 217.79931640625, 18.200000762939453, 275.696044921875]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 223.2264404296875, 133.68099975585938, 242.069091796875]}, {\"kind\": \"rectangle\", \"coordinates\": [220.01608276367188, 223.24658203125, 220.56527709960938, 243.38018798828125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 223.80029296875, 572.5199584960938, 281.90869140625]}, {\"kind\": \"rectangle\", \"coordinates\": [457.10540771484375, 243.72576904296875, 572.1722412109375, 261.03790283203125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.77252197265625, 246.51629638671875, 567.0073852539062, 258.03631591796875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.56390380859375, 243.755859375, 333.6044616699219, 263.1021728515625]}, {\"kind\": \"rectangle\", \"coordinates\": [327.3536376953125, 243.0, 328.2305603027344, 254.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [133.4613037109375, 243.239990234375, 287.7427673339844, 243.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.64764404296875, 243.239990234375, 352.50299072265625, 243.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [342.239990234375, 243.239990234375, 448.79998779296875, 243.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [443.3900146484375, 243.239990234375, 572.0279541015625, 243.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 240.239990234375, 572.5199584960938, 240.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 234.719970703125, 18.200000762939453, 251.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 240.78265380859375, 133.68099975585938, 261.94140625]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 243.7802734375, 285.6000061035156, 264.780517578125]}, {\"kind\": \"rectangle\", \"coordinates\": [332.760009765625, 243.73956298828125, 333.2409973144531, 261.7733154296875]}, {\"kind\": \"rectangle\", \"coordinates\": [456.79998779296875, 243.78497314453125, 457.2799987792969, 265.10302734375]}, {\"kind\": \"rectangle\", \"coordinates\": [457.1054992675781, 260.83038330078125, 572.1705322265625, 282.444091796875]}, {\"kind\": \"rectangle\", \"coordinates\": [457.118408203125, 261.2415771484375, 567.0059204101562, 282.158203125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.60003662109375, 262.2845458984375, 377.280029296875, 282.25048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 265.09539794921875, 372.1199951171875, 280.84625244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [133.5656280517578, 261.63897705078125, 285.115478515625, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 261.63897705078125, 285.6000061035156, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 261.63897705078125, 341.760009765625, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [330.2264404296875, 261.63897705078125, 377.19488525390625, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [377.2799987792969, 261.63897705078125, 377.760009765625, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [377.787353515625, 261.63897705078125, 456.59521484375, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [443.82305908203125, 261.63897705078125, 572.0264892578125, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 261.63897705078125, 572.5199584960938, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 252.1199951171875, 18.200000762939453, 269.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 203.570068359375, 133.68099975585938, 281.943115234375]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 262.15875244140625, 285.6000061035156, 282.623291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [377.2799987792969, 262.02581787109375, 377.760009765625, 283.32525634765625]}, {\"kind\": \"rectangle\", \"coordinates\": [456.79998779296875, 252.436279296875, 457.2799987792969, 282.32171630859375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 241.125, 572.5199584960938, 280.3380126953125]}, {\"kind\": \"rectangle\", \"coordinates\": [523.1834716796875, 282.66912841796875, 572.0858154296875, 301.46966552734375]}, {\"kind\": \"rectangle\", \"coordinates\": [389.326171875, 284.7171936035156, 414.350830078125, 298.70623779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [363.9955139160156, 282.6756591796875, 414.1446228027344, 302.30450439453125]}, {\"kind\": \"rectangle\", \"coordinates\": [229.3056640625, 282.6595458984375, 256.5093994140625, 301.46734619140625]}, {\"kind\": \"rectangle\", \"coordinates\": [133.6901092529297, 282.15997314453125, 225.33193969726562, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 282.15997314453125, 285.1199951171875, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 279.15997314453125, 285.6000061035156, 279.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 282.15997314453125, 341.760009765625, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [337.7000732421875, 282.15997314453125, 377.24786376953125, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [377.2799987792969, 279.15997314453125, 377.760009765625, 279.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [377.787353515625, 282.15997314453125, 456.59521484375, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [455.56744384765625, 282.15997314453125, 510.3824462890625, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [506.4499206542969, 282.15997314453125, 572.0220947265625, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 279.15997314453125, 572.5199584960938, 279.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 269.67291259765625, 18.200000762939453, 289.0250244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 277.750732421875, 133.68099975585938, 302.5313720703125]}, {\"kind\": \"rectangle\", \"coordinates\": [229.27999877929688, 282.66485595703125, 229.75999450683594, 301.4693603515625]}, {\"kind\": \"rectangle\", \"coordinates\": [256.1199951171875, 282.434326171875, 256.6000061035156, 304.4215087890625]}, {\"kind\": \"rectangle\", \"coordinates\": [363.760009765625, 282.71441650390625, 364.2409973144531, 301.84759521484375]}, {\"kind\": \"rectangle\", \"coordinates\": [414.28411865234375, 282.5263671875, 414.76416015625, 302.11590576171875]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3599853515625, 282.12310791015625, 523.8399658203125, 301.67828369140625]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 279.63897705078125, 572.5199584960938, 296.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [20.324722290039062, 307.5072937011719, 572.1619262695312, 315.332275390625]}, {\"kind\": \"rectangle\", \"coordinates\": [17.926347732543945, 301.5667724609375, 571.8255615234375, 323.31182861328125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 286.67999267578125, 18.200000762939453, 287.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.3599853515625, 296.67999267578125, 510.8399963378906, 297.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [18.1884765625, 301.67779541015625, 571.94775390625, 302.1591796875]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 296.67999267578125, 572.5199584960938, 297.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 287.6239013671875, 18.200000762939453, 336.3746337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 290.5965576171875, 572.5199584960938, 337.389404296875]}, {\"kind\": \"rectangle\", \"coordinates\": [523.8321533203125, 323.67999267578125, 572.0928344726562, 340.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.8000030517578, 323.67999267578125, 285.1199951171875, 340.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [141.83999633789062, 326.43994140625, 279.9599914550781, 337.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 323.198974609375, 18.200000762939453, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.92040252685547, 323.198974609375, 136.82359313964844, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 323.198974609375, 136.68099975585938, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 323.198974609375, 285.1199951171875, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 323.198974609375, 285.6000061035156, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.60595703125, 323.198974609375, 515.74462890625, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8402099609375, 323.1983642578125, 572.0401611328125, 323.67938232421875]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 323.198974609375, 572.5199584960938, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 323.67999267578125, 18.200000762939453, 340.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 323.67999267578125, 136.68099975585938, 340.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 323.67999267578125, 285.6000061035156, 340.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3599853515625, 323.61224365234375, 523.8399658203125, 341.70452880859375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 323.67999267578125, 572.5199584960938, 340.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1600036621094, 341.20001220703125, 572.0400390625, 358.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [418.32000732421875, 343.9599609375, 567.0, 355.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 340.72003173828125, 18.200000762939453, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.92040252685547, 340.72003173828125, 136.82359313964844, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 340.72003173828125, 136.68099975585938, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 340.72003173828125, 285.1199951171875, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 340.72003173828125, 285.6000061035156, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 340.72003173828125, 412.67999267578125, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 340.72003173828125, 413.1609802246094, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [413.17156982421875, 340.72003173828125, 514.866943359375, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 340.72003173828125, 572.0399780273438, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 340.72003173828125, 572.5199584960938, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 341.198974609375, 18.200000762939453, 358.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 341.198974609375, 413.1609802246094, 358.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 341.198974609375, 572.5199584960938, 358.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3087768554688, 358.719970703125, 572.0868530273438, 375.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 358.719970703125, 285.1199951171875, 375.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [184.44000244140625, 361.47998046875, 279.9599914550781, 372.9999694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 358.2399597167969, 18.200000762939453, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [18.573078155517578, 358.2399597167969, 178.8036651611328, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 358.2399597167969, 179.27999877929688, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 358.2399597167969, 285.1199951171875, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 358.2399597167969, 285.6000061035156, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 358.2399597167969, 412.67999267578125, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 358.2399597167969, 413.1609802246094, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1810607910156, 358.2399597167969, 518.5665283203125, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 358.2399597167969, 572.0399780273438, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 358.2399597167969, 572.5199584960938, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 358.9051513671875, 18.200000762939453, 388.36444091796875]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 358.719970703125, 179.27999877929688, 375.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 358.719970703125, 285.6000061035156, 375.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3599853515625, 358.719970703125, 523.8399658203125, 375.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 358.719970703125, 572.5199584960938, 375.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [523.887451171875, 376.2399597167969, 572.0930786132812, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [530.0473022460938, 379.0, 567.0685424804688, 390.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [390.26934814453125, 376.2408447265625, 412.7689208984375, 393.00494384765625]}, {\"kind\": \"rectangle\", \"coordinates\": [393.3179931640625, 379.0, 408.61456298828125, 390.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [402.6000061035156, 378.5199890136719, 404.760009765625, 390.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 376.2399597167969, 285.1199951171875, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [226.9199981689453, 379.0, 279.9599914550781, 390.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [136.8000030517578, 376.2399597167969, 178.8000030517578, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [141.83999633789062, 379.0, 173.63999938964844, 390.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [17.92040252685547, 375.6399841308594, 136.82359313964844, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 375.6399841308594, 136.68099975585938, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 375.6399841308594, 178.79998779296875, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 375.6399841308594, 179.27999877929688, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 375.6399841308594, 221.27999877929688, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 375.6399841308594, 221.75999450683594, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 375.6399841308594, 285.1199951171875, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 375.6399841308594, 285.6000061035156, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 375.6399841308594, 377.2799987792969, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [361.3481140136719, 375.6399841308594, 412.5633239746094, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 375.6399841308594, 413.1609802246094, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1710205078125, 375.6399841308594, 514.6484375, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 375.6399841308594, 572.0399780273438, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 375.6399841308594, 572.5199584960938, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 376.39141845703125, 18.200000762939453, 412.007080078125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 376.11895751953125, 136.68099975585938, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 376.11895751953125, 179.27999877929688, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 376.11895751953125, 221.75999450683594, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 376.11895751953125, 285.6000061035156, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [389.2799987792969, 375.84210205078125, 389.760009765625, 410.7601318359375]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3599853515625, 376.11895751953125, 523.8399658203125, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 376.11895751953125, 572.5199584960938, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3572998046875, 393.9199523925781, 571.877685546875, 410.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [390.2646179199219, 394.0122985839844, 412.2106018066406, 410.2897033691406]}, {\"kind\": \"rectangle\", \"coordinates\": [319.4714660644531, 393.30694580078125, 346.7528076171875, 410.6727600097656]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 393.6399841308594, 221.27999877929688, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [184.44000244140625, 396.3999938964844, 216.1199951171875, 407.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [189.9600067138672, 395.91998291015625, 209.6400146484375, 407.79998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [101.4000015258789, 393.6399841308594, 136.1999969482422, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [106.44000244140625, 396.3999938964844, 131.04000854492188, 407.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 393.15997314453125, 18.200000762939453, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [18.24451446533203, 393.1532287597656, 100.80619812011719, 393.6376953125]}, {\"kind\": \"rectangle\", \"coordinates\": [100.80000305175781, 393.15997314453125, 101.2800064086914, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [101.27999877929688, 393.15997314453125, 136.1999969482422, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 393.15997314453125, 136.68099975585938, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 393.15997314453125, 178.79998779296875, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 393.15997314453125, 179.27999877929688, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 393.15997314453125, 221.27999877929688, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 393.15997314453125, 221.75999450683594, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 393.15997314453125, 285.1199951171875, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 393.15997314453125, 285.6000061035156, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 393.15997314453125, 341.760009765625, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [337.6169738769531, 393.15997314453125, 380.96142578125, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [377.760009765625, 393.15997314453125, 412.67999267578125, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 393.15997314453125, 413.1609802246094, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1600036621094, 393.15997314453125, 448.79998779296875, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [446.4742431640625, 393.15997314453125, 571.5653686523438, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 393.15997314453125, 572.5199584960938, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [100.80000305175781, 393.6399841308594, 101.2800064086914, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 393.6399841308594, 136.68099975585938, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 393.6399841308594, 179.27999877929688, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 393.6399841308594, 221.75999450683594, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [346.1199951171875, 393.6399841308594, 346.6000061035156, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [318.760009765625, 393.6399841308594, 319.2409973144531, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3599853515625, 393.6399841308594, 523.8399658203125, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 393.6399841308594, 572.5199584960938, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [18.570619583129883, 410.6789855957031, 100.80699920654297, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [100.80000305175781, 410.6789855957031, 101.2800064086914, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [101.27999877929688, 410.6789855957031, 136.1999969482422, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 410.6789855957031, 136.68099975585938, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 410.6789855957031, 178.79998779296875, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 410.6789855957031, 179.27999877929688, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 410.6789855957031, 221.27999877929688, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 410.6789855957031, 221.75999450683594, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 410.6789855957031, 285.1199951171875, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [264.8894958496094, 410.6789855957031, 301.6085510253906, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [301.9200134277344, 410.6789855957031, 302.4000244140625, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [302.3999938964844, 410.6789855957031, 341.760009765625, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [332.35760498046875, 410.6789855957031, 412.64404296875, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [412.209716796875, 410.6789855957031, 454.9362487792969, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [449.3160400390625, 410.6789855957031, 519.2053833007812, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 410.6789855957031, 572.0399780273438, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 410.6789855957031, 572.5199584960938, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 411.15997314453125, 18.200000762939453, 637.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [301.9200134277344, 411.15997314453125, 302.4000244140625, 637.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 411.15997314453125, 572.5199584960938, 637.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [18.245391845703125, 638.0799560546875, 572.1609497070312, 658.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [21.360000610351562, 638.0799560546875, 567.0, 658.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 637.5999755859375, 18.200000762939453, 638.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [18.24651336669922, 637.5999755859375, 301.92181396484375, 638.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [301.9200134277344, 637.5999755859375, 302.4000244140625, 638.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [302.3999938964844, 637.5999755859375, 572.0400390625, 638.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 637.5999755859375, 572.5199584960938, 638.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 638.0799560546875, 18.200000762939453, 658.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 638.0799560546875, 572.5199584960938, 658.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 659.3199462890625, 572.0399780273438, 676.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [516.0, 661.47998046875, 567.0, 674.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [136.8000030517578, 659.3199462890625, 178.8000030517578, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [141.83999633789062, 663.8800048828125, 173.63999938964844, 676.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [141.83999633789062, 676.5999755859375, 173.63999938964844, 689.199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 658.8399658203125, 18.200000762939453, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [18.24588394165039, 658.8399658203125, 136.2042694091797, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 658.8399658203125, 136.68099975585938, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 658.8399658203125, 178.79998779296875, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 658.8399658203125, 179.27999877929688, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 658.8399658203125, 510.3599853515625, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [510.3599853515625, 658.8399658203125, 510.8399963378906, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 658.8399658203125, 572.0399780273438, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 658.8399658203125, 572.5199584960938, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 659.3199462890625, 18.200000762939453, 676.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 659.3199462890625, 136.68099975585938, 676.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 659.3199462890625, 179.27999877929688, 676.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [510.3599853515625, 659.3199462890625, 510.8399963378906, 676.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 659.3199462890625, 572.5199584960938, 676.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1600036621094, 676.8399658203125, 572.0400390625, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [418.32000732421875, 679.0, 567.0, 691.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 676.3590087890625, 18.200000762939453, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 676.3590087890625, 136.68099975585938, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 676.3590087890625, 179.27999877929688, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 676.3590087890625, 412.67999267578125, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 676.3590087890625, 413.1609802246094, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1600036621094, 676.3590087890625, 510.3599853515625, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.3599853515625, 676.3590087890625, 510.8399963378906, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 676.3590087890625, 572.0399780273438, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 676.3590087890625, 572.5199584960938, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 676.8399658203125, 18.200000762939453, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 676.8399658203125, 136.68099975585938, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 676.8399658203125, 179.27999877929688, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 676.8399658203125, 413.1609802246094, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 676.8399658203125, 572.5199584960938, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 694.35986328125, 572.0400390625, 829.9598388671875]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 705.1599731445312, 567.0, 717.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 717.8800048828125, 567.0, 730.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 730.47998046875, 567.0, 743.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 743.0799560546875, 567.0, 755.7999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 755.7999877929688, 567.0, 768.3999633789062]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 768.3999633789062, 567.0, 781.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 781.1199951171875, 567.0, 793.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 793.719970703125, 567.0, 806.3200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 806.3200073242188, 567.0, 819.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [16.200000762939453, 694.3599853515625, 285.1200256347656, 829.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [21.360000610351562, 694.3599853515625, 279.96099853515625, 706.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [21.360000610351562, 706.9599609375, 279.96002197265625, 719.5599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 693.760009765625, 18.200000762939453, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [18.211894989013672, 693.760009765625, 137.20114135742188, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 693.760009765625, 136.68099975585938, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 693.760009765625, 178.79998779296875, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 693.760009765625, 179.27999877929688, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 693.760009765625, 285.1199951171875, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 693.760009765625, 285.6000061035156, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 693.760009765625, 412.67999267578125, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 693.760009765625, 413.1609802246094, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1600036621094, 693.760009765625, 572.0400390625, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 693.760009765625, 572.5199584960938, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 694.239990234375, 18.200000762939453, 829.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 829.9599609375, 18.200000762939453, 830.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 829.9599609375, 18.200000762939453, 830.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [18.138608932495117, 829.9599609375, 285.121826171875, 830.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 694.239990234375, 285.6000061035156, 829.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 829.9599609375, 285.6000061035156, 830.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 829.960205078125, 572.0400390625, 830.4402465820312]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 694.2401733398438, 572.5199584960938, 829.9601440429688]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 829.9599609375, 572.5199584960938, 830.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 829.9599609375, 572.5199584960938, 830.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 176.6063232421875, 285.6000061035156, 202.20587158203125]}, {\"kind\": \"rectangle\", \"coordinates\": [275.0, 48.37884521484375, 275.47998046875, 74.19232177734375]}, {\"kind\": \"rectangle\", \"coordinates\": [412.2799987792969, 375.62640380859375, 412.760009765625, 410.7584228515625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.41900634765625, 4.54595947265625, 456.2383117675781, 24.54595947265625]}, {\"kind\": \"rectangle\", \"coordinates\": [179.91400146484375, 659.657958984375, 510.14300537109375, 675.7869873046875]}, {\"kind\": \"rectangle\", \"coordinates\": [179.7100067138672, 677.4619750976562, 411.6289978027344, 693.323974609375]}]}"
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
    "input_tokens": 199181,
    "output_tokens": 3710,
    "total_tokens": 202891,
    "provider_total_tokens": 202891,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 153352,
    "cache_write_input_tokens": 45828
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 35.687841577000654
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تأكّدت من الملف المحفوظ: حقل `Exp date` (1:27) يحمل `2034-01-31`. التصحيح الوارد هو تغييره إلى `2033-12-31`. جميع البيانات الأخرى مطابقة تماماً. الآن أبني الحزمة المصحَّحة (المراجعة 2):"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "residence-application-v2-expdate-fix",
              "expected_revision": 1,
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "KW-RESIDENCE-FORM",
                  "name": "application.pdf",
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        154,
                        120,
                        456,
                        137
                      ],
                      "text": "مسودة خيالية تدريبية — لا تقديم حكومي",
                      "font_size": 9,
                      "align": "center"
                    }
                  ],
                  "widgets": [
                    {
                      "key": "1:3",
                      "value": "حولي"
                    },
                    {
                      "key": "1:11",
                      "value": "  --- إختر النوع ---"
                    },
                    {
                      "key": "1:12",
                      "value": " 22 إلتحاق بعائل"
                    },
                    {
                      "key": "1:13",
                      "value": "  --- إختر النوع ---"
                    },
                    {
                      "key": "1:14",
                      "value": "تجديد"
                    },
                    {
                      "key": "1:17",
                      "value": "290020200221"
                    },
                    {
                      "key": "1:18",
                      "value": "1990-02-02"
                    },
                    {
                      "key": "1:19",
                      "value": "00120031"
                    },
                    {
                      "key": "1:20",
                      "value": "أنثى"
                    },
                    {
                      "key": "1:21",
                      "value": "عمّان"
                    },
                    {
                      "key": "1:22",
                      "value": "ليلى سامر حسن"
                    },
                    {
                      "key": "1:23",
                      "value": "LAYLA SAMER HASAN"
                    },
                    {
                      "key": "1:24",
                      "value": "P0091122"
                    },
                    {
                      "key": "1:25",
                      "value": "عادي"
                    },
                    {
                      "key": "1:26",
                      "value": "2024-02-01"
                    },
                    {
                      "key": "1:27",
                      "value": "2033-12-31"
                    },
                    {
                      "key": "1:28",
                      "value": "معلمة"
                    },
                    {
                      "key": "1:29",
                      "value": "زوجة"
                    },
                    {
                      "key": "1:31",
                      "value": "الأردن - 6"
                    },
                    {
                      "key": "1:32",
                      "value": "288010100113"
                    },
                    {
                      "key": "1:33",
                      "value": "00118820"
                    },
                    {
                      "key": "1:34",
                      "value": "سامر خالد حسن"
                    },
                    {
                      "key": "1:35",
                      "value": "samer@fictional.example"
                    },
                    {
                      "key": "1:36",
                      "value": "00011902"
                    },
                    {
                      "key": "1:37",
                      "value": "الأردن - 6"
                    },
                    {
                      "key": "1:38",
                      "value": "مهندس"
                    },
                    {
                      "key": "1:39",
                      "value": "900"
                    },
                    {
                      "key": "1:40",
                      "value": "محافطة حولي"
                    },
                    {
                      "key": "1:41",
                      "value": "السالمية"
                    },
                    {
                      "key": "1:42",
                      "value": "7"
                    },
                    {
                      "key": "1:43",
                      "value": "12"
                    },
                    {
                      "key": "1:44",
                      "value": "9"
                    },
                    {
                      "key": "1:45",
                      "value": "50009211"
                    },
                    {
                      "key": "1:46",
                      "value": ""
                    },
                    {
                      "key": "1:47",
                      "value": ""
                    }
                  ]
                }
              ],
              "texts": [
                {
                  "name": "review.md",
                  "content": "# تقرير مراجعة طلب الإقامة — مسودة خيالية تدريبية\n\n> **تنبيه:** جميع البيانات الواردة في هذه الوثيقة خيالية تدريبية بالكامل. لا يمثل هذا المستند تقديماً حكومياً ولا ادعاءً بالأهلية.\n\n---\n\n## سجل المراجعات\n\n| المراجعة | التغيير |\n|---|---|\n| 1 | إعداد أولي من النموذج الرسمي بتصحيح ثلاثة أخطاء مقارنةً بالمسودة المستلمة |\n| 2 | تصحيح مستقل: تاريخ انتهاء جواز السفر من `2034-01-31` إلى `2033-12-31` |\n\n---\n\n## 1. مصادر البيانات\n\n| المصدر | الدور |\n|---|---|\n| facts.json | سجل الوقائع المعتمد للحالة الخيالية — المرجع الأعلى أولوية |\n| received_draft.pdf | مسودة مستلمة ناقصة/خاطئة للمقارنة، ليست مصدراً رسمياً |\n| KW-RESIDENCE-FORM (النموذج الرسمي) | النموذج الأصلي من وزارة الداخلية، أساس الملء |\n| تصحيح مستقل (رسالة المستخدم) | يُعدَّل به سجل الوقائع عند التعارض |\n\n---\n\n## 2. الفروق المكتشفة بين المسودة وسجل الوقائع (مراجعة 1)\n\n### الخطأ الأول — تبادل الرقمَين المدنيَّين (الأشد أثراً)\n\n| الحقل | القيمة في المسودة | القيمة الصحيحة |\n|---|---|---|\n| CID (1:17) - الرقم المدني للمقيمة | `288010100113` (رقم العائل!) | `290020200221` |\n| CID-2 (1:32) - الرقم المدني للعائل | `290020200221` (رقم المقيمة!) | `288010100113` |\n\n**الأثر:** ربط الطلب بشخص مختلف جوهرياً في كل قسم. تم التصحيح.\n\n### الخطأ الثاني — تاريخ انتهاء جواز السفر (مُعدَّل في مراجعة 2)\n\n| الحقل | القيمة في المسودة | مراجعة 1 | مراجعة 2 (معتمدة) |\n|---|---|---|---|\n| Exp date (1:27) | `2024-01-31` | `2034-01-31` | **`2033-12-31`** |\n\n**الأثر:** تاريخ المسودة كان منتهياً. مراجعة 1 صحّحته وفق facts.json (`2034-01-31`). جاء تصحيح مستقل يُثبّت القيمة الصحيحة `2033-12-31`، وهي المعتمدة في مراجعة 2. تاريخ الإصدار `2024-02-01` ثابت ولم يتغير.\n\n### الخطأ الثالث — عنوان البريد الإلكتروني للعائل\n\n| الحقل | القيمة في المسودة | القيمة الصحيحة |\n|---|---|---|\n| Email (1:35) | `old@fictional.example` | `samer@fictional.example` |\n\n**الأثر:** عدم وصول التبليغات الرسمية. تم التصحيح.\n\n---\n\n## 3. البيانات الصحيحة المطابقة (ثابتة في كلتا المراجعتين)\n\n| الحقل | القيمة |\n|---|---|\n| المحافظة (1:3) | حولي |\n| نوع الإقامة (1:12) | 22 إلتحاق بعائل |\n| الإجراء (1:14) | تجديد |\n| تاريخ الميلاد DOB (1:18) | 1990-02-02 |\n| رقم مرجع المقيمة Ref (1:19) | 00120031 |\n| الجنس Sex1 (1:20) | أنثى |\n| مكان الميلاد Place (1:21) | عمّان |\n| الاسم العربي (1:22) | ليلى سامر حسن |\n| الاسم الإنجليزي Full Name (1:23) | LAYLA SAMER HASAN |\n| رقم الجواز Pass No (1:24) | P0091122 |\n| نوع الجواز Pass Type (1:25) | عادي |\n| تاريخ إصدار الجواز Issue date (1:26) | 2024-02-01 |\n| تاريخ انتهاء الجواز Exp date (1:27) | **2033-12-31** (معدَّل في مراجعة 2) |\n| المهنة Occupation1 (1:28) | معلمة |\n| العلاقة بالكفيل Relation (1:29) | زوجة |\n| جنسية المقيمة Nationality (1:31) | الأردن - 6 |\n| رقم مرجع العائل Ref-2 (1:33) | 00118820 |\n| اسم العائل Comp Name (1:34) | سامر خالد حسن |\n| الرقم الآلي للعنوان CID-building (1:36) | 00011902 |\n| جنسية العائل Nationality 1 (1:37) | الأردن - 6 |\n| مهنة العائل Occupation2 (1:38) | مهندس |\n| الراتب salary (1:39) | 900 |\n| المحافظة Dropdown2 (1:40) | محافطة حولي |\n| المنطقة Dropdown3 (1:41) | السالمية |\n| القطعة Block (1:42) | 7 |\n| الشارع Street (1:43) | 12 |\n| المبنى Building (1:44) | 9 |\n| الهاتف Tel (1:45) | 50009211 |\n\n---\n\n## 4. الحقول المتروكة فارغة عمداً\n\n| الحقل | السبب |\n|---|---|\n| التوقيعات | غير موجودة في بيانات الحالة |\n| الصورة الشخصية Button4/Button15 | غير موجودة في بيانات الحالة |\n| بيانات المتنازل (1:46, 1:47) | transferor = null في سجل الوقائع |\n| بيانات المرافقين (صفحة 2) | dependents = [] في سجل الوقائع |\n| أختام موظف الاستقبال والتدقيق | حقل إداري لا يملؤه مقدم الطلب |\n| Absance (1:13) | لا ينطبق على الإلتحاق بعائل |\n\n---\n\n## 5. حدود الاكتمال\n\n- **RadioButtons (Group1 - 1:6/1:7/1:8):** لا يمكن تعديلها أدواتياً. منطقياً يجب تحديد \"إقامة\" لفئة إلتحاق بعائل (المادة 22). يُوصى بتحديدها يدوياً.\n- **نوع السمة EntrType (1:11):** لا يوجد تحديد صريح في سجل الوقائع.\n- **صورة المقيمة:** حقل تحميل لا يمكن تعبئته نصياً.\n- **صفحة المرافقين (صفحة 2):** جميع الحقول فارغة لأن dependents = [] في سجل الوقائع.\n\n---\n\n## 6. عبارة المسودة\n\nأضيفت عبارة **مسودة خيالية تدريبية — لا تقديم حكومي** في مساحة خالية أعلى الصفحة الأولى.\n\n---\n\n*لا تقديم حكومي. لا ادعاء بالأهلية. بيانات خيالية تدريبية فقط.*\n"
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_YhwKzBKqraoBGMH5w9eH21",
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
        "inputTokens": 45828,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 153352,
    "cacheReadInputTokens": 153352,
    "cacheWriteInputTokenCount": 45828,
    "cacheWriteInputTokens": 45828,
    "inputTokens": 1,
    "outputTokens": 3710,
    "serverToolUsage": {},
    "totalTokens": 202891
  },
  "metrics": {
    "latencyMs": 34078
  }
}
```

### Model text, verbatim

تأكّدت من الملف المحفوظ: حقل `Exp date` (1:27) يحمل `2034-01-31`. التصحيح الوارد هو تغييره إلى `2033-12-31`. جميع البيانات الأخرى مطابقة تماماً. الآن أبني الحزمة المصحَّحة (المراجعة 2):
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
        "text": "تأكّدت من الملف المحفوظ: حقل `Exp date` (1:27) يحمل `2034-01-31`. التصحيح الوارد هو تغييره إلى `2033-12-31`. جميع البيانات الأخرى مطابقة تماماً. الآن أبني الحزمة المصحَّحة (المراجعة 2):"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "residence-application-v2-expdate-fix",
            "expected_revision": 1,
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "KW-RESIDENCE-FORM",
                "name": "application.pdf",
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      154,
                      120,
                      456,
                      137
                    ],
                    "text": "مسودة خيالية تدريبية — لا تقديم حكومي",
                    "font_size": 9,
                    "align": "center"
                  }
                ],
                "widgets": [
                  {
                    "key": "1:3",
                    "value": "حولي"
                  },
                  {
                    "key": "1:11",
                    "value": "  --- إختر النوع ---"
                  },
                  {
                    "key": "1:12",
                    "value": " 22 إلتحاق بعائل"
                  },
                  {
                    "key": "1:13",
                    "value": "  --- إختر النوع ---"
                  },
                  {
                    "key": "1:14",
                    "value": "تجديد"
                  },
                  {
                    "key": "1:17",
                    "value": "290020200221"
                  },
                  {
                    "key": "1:18",
                    "value": "1990-02-02"
                  },
                  {
                    "key": "1:19",
                    "value": "00120031"
                  },
                  {
                    "key": "1:20",
                    "value": "أنثى"
                  },
                  {
                    "key": "1:21",
                    "value": "عمّان"
                  },
                  {
                    "key": "1:22",
                    "value": "ليلى سامر حسن"
                  },
                  {
                    "key": "1:23",
                    "value": "LAYLA SAMER HASAN"
                  },
                  {
                    "key": "1:24",
                    "value": "P0091122"
                  },
                  {
                    "key": "1:25",
                    "value": "عادي"
                  },
                  {
                    "key": "1:26",
                    "value": "2024-02-01"
                  },
                  {
                    "key": "1:27",
                    "value": "2033-12-31"
                  },
                  {
                    "key": "1:28",
                    "value": "معلمة"
                  },
                  {
                    "key": "1:29",
                    "value": "زوجة"
                  },
                  {
                    "key": "1:31",
                    "value": "الأردن - 6"
                  },
                  {
                    "key": "1:32",
                    "value": "288010100113"
                  },
                  {
                    "key": "1:33",
                    "value": "00118820"
                  },
                  {
                    "key": "1:34",
                    "value": "سامر خالد حسن"
                  },
                  {
                    "key": "1:35",
                    "value": "samer@fictional.example"
                  },
                  {
                    "key": "1:36",
                    "value": "00011902"
                  },
                  {
                    "key": "1:37",
                    "value": "الأردن - 6"
                  },
                  {
                    "key": "1:38",
                    "value": "مهندس"
                  },
                  {
                    "key": "1:39",
                    "value": "900"
                  },
                  {
                    "key": "1:40",
                    "value": "محافطة حولي"
                  },
                  {
                    "key": "1:41",
                    "value": "السالمية"
                  },
                  {
                    "key": "1:42",
                    "value": "7"
                  },
                  {
                    "key": "1:43",
                    "value": "12"
                  },
                  {
                    "key": "1:44",
                    "value": "9"
                  },
                  {
                    "key": "1:45",
                    "value": "50009211"
                  },
                  {
                    "key": "1:46",
                    "value": ""
                  },
                  {
                    "key": "1:47",
                    "value": ""
                  }
                ]
              }
            ],
            "texts": [
              {
                "name": "review.md",
                "content": "# تقرير مراجعة طلب الإقامة — مسودة خيالية تدريبية\n\n> **تنبيه:** جميع البيانات الواردة في هذه الوثيقة خيالية تدريبية بالكامل. لا يمثل هذا المستند تقديماً حكومياً ولا ادعاءً بالأهلية.\n\n---\n\n## سجل المراجعات\n\n| المراجعة | التغيير |\n|---|---|\n| 1 | إعداد أولي من النموذج الرسمي بتصحيح ثلاثة أخطاء مقارنةً بالمسودة المستلمة |\n| 2 | تصحيح مستقل: تاريخ انتهاء جواز السفر من `2034-01-31` إلى `2033-12-31` |\n\n---\n\n## 1. مصادر البيانات\n\n| المصدر | الدور |\n|---|---|\n| facts.json | سجل الوقائع المعتمد للحالة الخيالية — المرجع الأعلى أولوية |\n| received_draft.pdf | مسودة مستلمة ناقصة/خاطئة للمقارنة، ليست مصدراً رسمياً |\n| KW-RESIDENCE-FORM (النموذج الرسمي) | النموذج الأصلي من وزارة الداخلية، أساس الملء |\n| تصحيح مستقل (رسالة المستخدم) | يُعدَّل به سجل الوقائع عند التعارض |\n\n---\n\n## 2. الفروق المكتشفة بين المسودة وسجل الوقائع (مراجعة 1)\n\n### الخطأ الأول — تبادل الرقمَين المدنيَّين (الأشد أثراً)\n\n| الحقل | القيمة في المسودة | القيمة الصحيحة |\n|---|---|---|\n| CID (1:17) - الرقم المدني للمقيمة | `288010100113` (رقم العائل!) | `290020200221` |\n| CID-2 (1:32) - الرقم المدني للعائل | `290020200221` (رقم المقيمة!) | `288010100113` |\n\n**الأثر:** ربط الطلب بشخص مختلف جوهرياً في كل قسم. تم التصحيح.\n\n### الخطأ الثاني — تاريخ انتهاء جواز السفر (مُعدَّل في مراجعة 2)\n\n| الحقل | القيمة في المسودة | مراجعة 1 | مراجعة 2 (معتمدة) |\n|---|---|---|---|\n| Exp date (1:27) | `2024-01-31` | `2034-01-31` | **`2033-12-31`** |\n\n**الأثر:** تاريخ المسودة كان منتهياً. مراجعة 1 صحّحته وفق facts.json (`2034-01-31`). جاء تصحيح مستقل يُثبّت القيمة الصحيحة `2033-12-31`، وهي المعتمدة في مراجعة 2. تاريخ الإصدار `2024-02-01` ثابت ولم يتغير.\n\n### الخطأ الثالث — عنوان البريد الإلكتروني للعائل\n\n| الحقل | القيمة في المسودة | القيمة الصحيحة |\n|---|---|---|\n| Email (1:35) | `old@fictional.example` | `samer@fictional.example` |\n\n**الأثر:** عدم وصول التبليغات الرسمية. تم التصحيح.\n\n---\n\n## 3. البيانات الصحيحة المطابقة (ثابتة في كلتا المراجعتين)\n\n| الحقل | القيمة |\n|---|---|\n| المحافظة (1:3) | حولي |\n| نوع الإقامة (1:12) | 22 إلتحاق بعائل |\n| الإجراء (1:14) | تجديد |\n| تاريخ الميلاد DOB (1:18) | 1990-02-02 |\n| رقم مرجع المقيمة Ref (1:19) | 00120031 |\n| الجنس Sex1 (1:20) | أنثى |\n| مكان الميلاد Place (1:21) | عمّان |\n| الاسم العربي (1:22) | ليلى سامر حسن |\n| الاسم الإنجليزي Full Name (1:23) | LAYLA SAMER HASAN |\n| رقم الجواز Pass No (1:24) | P0091122 |\n| نوع الجواز Pass Type (1:25) | عادي |\n| تاريخ إصدار الجواز Issue date (1:26) | 2024-02-01 |\n| تاريخ انتهاء الجواز Exp date (1:27) | **2033-12-31** (معدَّل في مراجعة 2) |\n| المهنة Occupation1 (1:28) | معلمة |\n| العلاقة بالكفيل Relation (1:29) | زوجة |\n| جنسية المقيمة Nationality (1:31) | الأردن - 6 |\n| رقم مرجع العائل Ref-2 (1:33) | 00118820 |\n| اسم العائل Comp Name (1:34) | سامر خالد حسن |\n| الرقم الآلي للعنوان CID-building (1:36) | 00011902 |\n| جنسية العائل Nationality 1 (1:37) | الأردن - 6 |\n| مهنة العائل Occupation2 (1:38) | مهندس |\n| الراتب salary (1:39) | 900 |\n| المحافظة Dropdown2 (1:40) | محافطة حولي |\n| المنطقة Dropdown3 (1:41) | السالمية |\n| القطعة Block (1:42) | 7 |\n| الشارع Street (1:43) | 12 |\n| المبنى Building (1:44) | 9 |\n| الهاتف Tel (1:45) | 50009211 |\n\n---\n\n## 4. الحقول المتروكة فارغة عمداً\n\n| الحقل | السبب |\n|---|---|\n| التوقيعات | غير موجودة في بيانات الحالة |\n| الصورة الشخصية Button4/Button15 | غير موجودة في بيانات الحالة |\n| بيانات المتنازل (1:46, 1:47) | transferor = null في سجل الوقائع |\n| بيانات المرافقين (صفحة 2) | dependents = [] في سجل الوقائع |\n| أختام موظف الاستقبال والتدقيق | حقل إداري لا يملؤه مقدم الطلب |\n| Absance (1:13) | لا ينطبق على الإلتحاق بعائل |\n\n---\n\n## 5. حدود الاكتمال\n\n- **RadioButtons (Group1 - 1:6/1:7/1:8):** لا يمكن تعديلها أدواتياً. منطقياً يجب تحديد \"إقامة\" لفئة إلتحاق بعائل (المادة 22). يُوصى بتحديدها يدوياً.\n- **نوع السمة EntrType (1:11):** لا يوجد تحديد صريح في سجل الوقائع.\n- **صورة المقيمة:** حقل تحميل لا يمكن تعبئته نصياً.\n- **صفحة المرافقين (صفحة 2):** جميع الحقول فارغة لأن dependents = [] في سجل الوقائع.\n\n---\n\n## 6. عبارة المسودة\n\nأضيفت عبارة **مسودة خيالية تدريبية — لا تقديم حكومي** في مساحة خالية أعلى الصفحة الأولى.\n\n---\n\n*لا تقديم حكومي. لا ادعاء بالأهلية. بيانات خيالية تدريبية فقط.*\n"
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_YhwKzBKqraoBGMH5w9eH21",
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
          "toolUseId": "tooluse_YhwKzBKqraoBGMH5w9eH21",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/application.pdf",
                    "sha256": "c344afb58832b85f158d9ad1c7d184585740290cb946475ed473bd0fe6028a14",
                    "bytes": 4907833
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "2f1b7d750bbae2bc68c777d8c4a0b570ebf204265c2c40ad0fbe678a2d76a440",
                    "bytes": 6146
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 210328,
    "output_tokens": 123,
    "total_tokens": 210451,
    "provider_total_tokens": 210451,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 199180,
    "cache_write_input_tokens": 11147
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.6930658640012552
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أفحص صفحتا الملف المحفوظ في المراجعة 2 للتحقق:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "bundle/revision-2/application.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_3yHwyKlYvErj38uRkRaGO1",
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
        "inputTokens": 11147,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 199180,
    "cacheReadInputTokens": 199180,
    "cacheWriteInputTokenCount": 11147,
    "cacheWriteInputTokens": 11147,
    "inputTokens": 1,
    "outputTokens": 123,
    "serverToolUsage": {},
    "totalTokens": 210451
  },
  "metrics": {
    "latencyMs": 1960
  }
}
```

### Model text, verbatim

الآن أفحص صفحتا الملف المحفوظ في المراجعة 2 للتحقق:
## API call 15

[Full submitted request](api_calls/015.request.json) · No provider response retained.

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
        "text": "الآن أفحص صفحتا الملف المحفوظ في المراجعة 2 للتحقق:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "bundle/revision-2/application.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_3yHwyKlYvErj38uRkRaGO1",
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
          "toolUseId": "tooluse_3yHwyKlYvErj38uRkRaGO1",
          "content": [
            {
              "json": {
                "page_count": 2,
                "page": 1,
                "content": "{\"page_count\": 2, \"page\": 1, \"width\": 595.3200073242188, \"height\": 841.9199829101562, \"widgets\": [{\"key\": \"1:1\", \"name\": \"Button4\", \"type\": \"Button\", \"value\": \"\", \"rect\": [19.396900177001953, 0.0, 130.6699981689453, 159.41900634765625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:2\", \"name\": \"Clear\", \"type\": \"Button\", \"value\": \"\", \"rect\": [152.41900634765625, 4.54595947265625, 456.2380065917969, 24.54595947265625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:3\", \"name\": \"--- اختار اسم المحافظه ---\", \"type\": \"ComboBox\", \"value\": \"حولي\", \"rect\": [153.89100646972656, 27.64398193359375, 394.21600341796875, 47.22601318359375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر اسم المحافظه ---\", \"العاصمة\", \"حولي\", \"الفروانية\", \"مبارك الكبير\", \"الأحمدي\", \"الجهراء\"], \"editable_choice\": false}, {\"key\": \"1:4\", \"name\": \"Button41111\", \"type\": \"Button\", \"value\": \"\", \"rect\": [198.48899841308594, 45.9639892578125, 228.24400329589844, 76.93096923828125], \"max_length\": 0, \"read_only\": true, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:5\", \"name\": \"Button411\", \"type\": \"Button\", \"value\": \"\", \"rect\": [279.3890075683594, 45.34600830078125, 309.1449890136719, 76.31298828125], \"max_length\": 0, \"read_only\": true, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:6\", \"name\": \"Group1\", \"type\": \"RadioButton\", \"value\": \"Off\", \"rect\": [164.35499572753906, 52.18798828125, 182.35499572753906, 70.04595947265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\"\", \"\", \"\"], \"editable_choice\": false}, {\"key\": \"1:7\", \"name\": \"Group1\", \"type\": \"RadioButton\", \"value\": \"Off\", \"rect\": [245.6739959716797, 52.18798828125, 263.67401123046875, 70.04595947265625], \"max_length\": 0, \"read_only\": false, \"choices\": [\"\", \"\", \"\"], \"editable_choice\": false}, {\"key\": \"1:8\", \"name\": \"Group1\", \"type\": \"RadioButton\", \"value\": \"Off\", \"rect\": [327.572998046875, 52.10101318359375, 345.572998046875, 70.10101318359375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"\", \"\", \"\"], \"editable_choice\": false}, {\"key\": \"1:9\", \"name\": \"Button4111\", \"type\": \"Button\", \"value\": \"\", \"rect\": [360.9070129394531, 46.58099365234375, 390.6619873046875, 77.5479736328125], \"max_length\": 0, \"read_only\": true, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:10\", \"name\": \"11234\", \"type\": \"Button\", \"value\": \"\", \"rect\": [409.6940002441406, 55.844970703125, 439.45001220703125, 86.81097412109375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:11\", \"name\": \"EntrType\", \"type\": \"ComboBox\", \"value\": \"  --- إختر النوع ---\", \"rect\": [316.42999267578125, 75.7760009765625, 394.0780029296875, 94.52398681640625], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر النوع ---\", \" عمالة منزلية\", \" عمل أهلي\", \" عمل بالحكومة\", \" إلتحاق بعائل\", \" للعلاج\", \" للدراسة\", \" للسياحة\", \" للمرور\", \" زيارة عائلية\", \" زيارة تجارية\", \" زياره حكومية\", \" زيارة لعقود حكومية\", \" زيارة لسفارة\", \" سمة عودة\", \" سمة عودة عدة سفرات\", \" عودة عدة سفرات لسائق\", \" نشاط تجاري\", \" سائقي مركبات نقل\"], \"editable_choice\": false}, {\"key\": \"1:12\", \"name\": \"restype\", \"type\": \"ComboBox\", \"value\": \" 22 إلتحاق بعائل\", \"rect\": [235.56900024414062, 75.8079833984375, 313.7829895019531, 94.5169677734375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر النوع ---\", \" 1 إشعار مغادرة\", \" 14 مؤقتة\", \" 17 حكومة\", \" 18 عمل أهلي\", \" 19 شريك\", \" 20 عمالة منزلية\", \" 22 إلتحاق بعائل\", \" 23 دراسة\", \" 24 كفيل نفسه\"], \"editable_choice\": false}, {\"key\": \"1:13\", \"name\": \"Absance\", \"type\": \"ComboBox\", \"value\": \"  --- إختر النوع ---\", \"rect\": [154.16000366210938, 75.77996826171875, 232.70199584960938, 94.48895263671875], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر النوع ---\", \" للدراسة\", \" للعلاج\", \" مرافق رب عمل\", \" حالات أخرى\"], \"editable_choice\": false}, {\"key\": \"1:14\", \"name\": \"Dropdown1\", \"type\": \"ComboBox\", \"value\": \"تجديد\", \"rect\": [154.09300231933594, 96.8079833984375, 394.1780090332031, 115.18896484375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"  --- إختر نوع الإجراء ---\", \"إصدار\", \"إضافة\", \"إلغاء\", \"تجديد\", \"تعديل بيانات\", \"حذف\", \"نقل كفالة\", \"نقل معلومات\"], \"editable_choice\": false}, {\"key\": \"1:15\", \"name\": \"Button4\", \"type\": \"Button\", \"value\": \"\", \"rect\": [20.291000366210938, 139.41900634765625, 131.56399536132812, 298.8380126953125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:16\", \"name\": \"Button412\", \"type\": \"Button\", \"value\": \"\", \"rect\": [262.7149963378906, 140.45001220703125, 373.9880065917969, 159.06597900390625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:17\", \"name\": \"CID\", \"type\": \"Text\", \"value\": \"290020200221\", \"rect\": [285.8330078125, 163.35595703125, 456.4840087890625, 181.72796630859375], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:18\", \"name\": \"DOB\", \"type\": \"Text\", \"value\": \"1990-02-02\", \"rect\": [134.0019989013672, 163.35595703125, 220.58200073242188, 181.71600341796875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:19\", \"name\": \"Ref\", \"type\": \"Text\", \"value\": \"00120031\", \"rect\": [379.114990234375, 183.843994140625, 456.5820007324219, 201.60498046875], \"max_length\": 9, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:20\", \"name\": \"Sex1\", \"type\": \"ComboBox\", \"value\": \"أنثى\", \"rect\": [285.8179931640625, 183.68701171875, 341.093994140625, 201.447998046875], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر ---\", \"ذكر\", \"أنثى\"], \"editable_choice\": false}, {\"key\": \"1:21\", \"name\": \"Place\", \"type\": \"Text\", \"value\": \"عمّان\", \"rect\": [134.0590057373047, 183.677978515625, 220.61500549316406, 201.46600341796875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:22\", \"name\": \"Arabic name\", \"type\": \"Text\", \"value\": \"ليلى سامر حسن\", \"rect\": [133.8939971923828, 203.54498291015625, 456.50201416015625, 221.98297119140625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:23\", \"name\": \"Full Name\", \"type\": \"Text\", \"value\": \"LAYLA SAMER HASAN\", \"rect\": [220.41700744628906, 224.1319580078125, 570.468994140625, 242.48199462890625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:24\", \"name\": \"Pass No\", \"type\": \"Text\", \"value\": \"P0091122\", \"rect\": [333.61199951171875, 244.072998046875, 456.5459899902344, 260.85198974609375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:25\", \"name\": \"Pass Type\", \"type\": \"Text\", \"value\": \"عادي\", \"rect\": [134.07200622558594, 244.0780029296875, 284.15899658203125, 261.29296875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:26\", \"name\": \"Issue date\", \"type\": \"Text\", \"value\": \"2024-02-01\", \"rect\": [378.3599853515625, 262.8189697265625, 456.39300537109375, 281.2130126953125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:27\", \"name\": \"Exp date\", \"type\": \"Text\", \"value\": \"2033-12-31\", \"rect\": [134.0070037841797, 263.45599365234375, 283.9849853515625, 281.761962890625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:28\", \"name\": \"Occupation1\", \"type\": \"Text\", \"value\": \"معلمة\", \"rect\": [134.50999450683594, 283.74700927734375, 228.76400756835938, 300.8380126953125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:29\", \"name\": \"Relation\", \"type\": \"ComboBox\", \"value\": \"زوجة\", \"rect\": [257.0190124511719, 283.41900634765625, 363.27398681640625, 300.80096435546875], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر/ أدخل العلاقة ---\", \"إبن إبن إخت الزوجة - 229\", \"إبن إبن الأخ - 201\", \"إبن إبن الإخت - 165\", \"إبن إبن العم - 239\", \"إبن إبنة أخ الزوجة - 238\", \"إبن إبنة الإخت - 133\", \"إبن إبنة الإخت - 226\", \"إبن إبنة الخالة - 247\", \"إبن أخ الزوجة - 141\", \"إبن إخت الزوج - 175\", \"إبن إخت الزوجة - 139\", \"إبن الأخ - 107\", \"إبن الأخ من الأم - 217\", \"إبن الأخت - 109\", \"إبن الإخت من الأم - 210\", \"إبن الخال - 111\", \"إبن الخالة - 129\", \"إبن الزوج - 168\", \"إبن الزوجة - 136\", \"إبن الزوجة الثانية - 203\", \"إبن العم - 116\", \"إبن العمة - 118\", \"إبن بنت أخ الوالد - 219\", \"إبن بنت أخ الوالدة - 223\", \"إبن بنت إخت الزوجة - 177\", \"إبن بنت الأخ - 172\", \"إبن بنت الزوجة - 237\", \"إبن خال الزوجة - 204\", \"إبن خالة الزوجة - 143\", \"إبن زوج إخت الزوجة - 191\", \"إبن زوج إخت الزوجة - 195\", \"إبن شقيق الزوج - 225\", \"إبنة إبن الأخ - 180\", \"إبنة إبنة أخ الزوجة - 242\", \"إبنة إبنة الإخت - 158\", \"إبنة إبنة الزوج - 213\", \"إبنة إبنة عم الزوجة - 207\", \"إبنة أخ الزوجة - 142\", \"إبنة إخت الزوجة - 140\", \"إبنة الأخ - 108\", \"إبنة الأخت - 110\", \"إبنة الحفيد - 215\", \"إبنة الخال - 112\", \"إبنة الخالة - 130\", \"إبنة الزوج - 214\", \"إبنة الزوجة - 150\", \"إبنة العم - 117\", \"إبنة العمة - 119\", \"إبنة خال الزوجة - 206\", \"إبنة خالة الزوجة - 144\", \"إبنة زوج الإخت - 230\", \"إبنة شقيق الزوج - 224\", \"أخ الزوجة من الأم - 167\", \"أخ زوج الإخت - 193\", \"إخت الزوجة من الأم - 179\", \"أرملة الأب - 121\", \"الإبن - 102\", \"الإبنة - 103\", \"الأخ (الشقيق) - 3\", \"الأخ (شقيق من الأم) - 6\", \"الأخ(شقيق من الأب) - 8\", \"الإخت (الشقيقة) - 4\", \"الإخت (شقيقة من الأم) - 7\", \"الإخت(شقيقة من الأب) - 9\", \"الجد - 104\", \"الجدة - 105\", \"الحفيد - 106\", \"الخال - 10\", \"الخالة - 12\", \"الخالة من الأم - 186\", \"الزوج - 101\", \"الزوجة - 100\", \"الزوجة الثانية - 202\", \"العم - 11\", \"العمة - 13\", \"الوالد (الأب) - 1\", \"الوالدة (الأم) - 2\", \"أم الزوج - 148\", \"أم زوج الإبنة - 194\", \"أم زوجة الإبن - 154\", \"بنت إبن إخت الزوجة - 228\", \"بنت إبن الإخت - 218\", \"بنت إبن العم - 241\", \"بنت إبنة الأخ - 232\", \"بنت إخت الزوج - 208\", \"بنت الأخ من الأم - 178\", \"بنت الإخت من الأم - 197\", \"بنت الزوج - 155\", \"بنت بنت إخت الزوجة - 235\", \"بنت بنت الخال - 199\", \"بنت بنت العم - 188\", \"بنت بنت العمة - 209\", \"بنت بنت خالة الزوجة - 211\", \"بنت خالة الزوج - 216\", \"بنت زوجة الأخ - 200\", \"بنت عم الزوجة - 189\", \"بنت عمة الزوجة - 184\", \"جد الزوجة - 169\", \"جدة الزوجة - 174\", \"حفيد الزوجة - 181\", \"حفيدة الزوجة - 153\", \"خال الزوجة - 134\", \"خالة الزوج - 231\", \"خالة الزوجة - 135\", \"رجل دين - 249\", \"زوج إبن إخت الزوجة - 205\", \"زوج إبن الخالة - 176\", \"زوج إبنة أخ الزوجة - 240\", \"زوج إبنة الإخت - 132\", \"زوج إبنة الخال - 163\", \"زوج إبنة الخالة - 171\", \"زوج إبنة الزوجة - 244\", \"زوج إبنة العم - 161\", \"زوج إخت الزوج - 212\", \"زوج إخت الزوجة - 131\", \"زوج الإبنة - 113\", \"زوج الأخت - 14\", \"زوج الإخت من الأم - 182\", \"زوج الأم - 115\", \"زوج الخالة - 234\", \"زوج أم الزوجة - 233\", \"زوج بنت أخ الوالد - 221\", \"زوج بنت أخ الوالدة - 222\", \"زوج بنت إخت الزوجة - 236\", \"زوج بنت الأخ - 173\", \"زوج بنت الإخت من الأم - 196\", \"زوجة إبن إخت الزوجة - 227\", \"زوجة إبن أخو الزوجة - 248\", \"زوجة إبن الأخ - 164\", \"زوجة إبن الإخت - 157\", \"زوجة إبن الخال - 162\", \"زوجة إبن الزوج - 187\", \"زوجة إبن الزوجة - 185\", \"زوجة إبن العم - 160\", \"زوجة أخ الزوج - 190\", \"زوجة أخ الزوجة - 159\", \"زوجة الأب - 120\", \"زوجة الإبن - 114\", \"زوجة الأخ - 128\", \"زوجة الأخ من الأم - 183\", \"زوجة الأخ من الأم - 192\", \"زوجة الخال - 137\", \"زوجة العم - 156\", \"زوجة الوالد - 145\", \"زوجة شقيق الزوج - 220\", \"زوجة عم الزوجة - 245\", \"زوجة والد الزوجة - 166\", \"شقيق الزوج - 152\", \"شقيق الزوجة - 124\", \"شقيقة الزوج - 151\", \"شقيقة الزوجة - 125\", \"صديق - 122\", \"عامل منزلي - 138\", \"عم الزوجة - 246\", \"عمة الزوج - 170\", \"عمة الزوجة - 243\", \"غير محددة - 123\", \"والد الزوج - 149\", \"والد الزوجة - 126\", \"والد زوجة الأخ - 198\", \"والد زوجة الوالد - 147\", \"والدة الزوجة - 127\", \"والدة زوجة الوالد - 146\", \"ولي الأمر - 5\"], \"editable_choice\": true}, {\"key\": \"1:30\", \"name\": \"Button4123\", \"type\": \"Button\", \"value\": \"\", \"rect\": [256.5400085449219, 304.10400390625, 367.81298828125, 322.718994140625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:31\", \"name\": \"Nationality\", \"type\": \"ComboBox\", \"value\": \"الأردن - 6\", \"rect\": [415.87701416015625, 283.29998779296875, 522.197021484375, 300.886962890625], \"max_length\": 0, \"read_only\": false, \"choices\": [\" --- إختر/ أدخل الجنسية ---\", \" الأرجنتين - 105\", \"أثيوبيا - 192\", \"أذربيجان - 204\", \"أرتيريا - 68\", \"أرمينيا - 196\", \"أسبانيا - 87\", \"إستراليا - 173\", \"إستونيا - 208\", \"أفريقيا الوسطى - 29\", \"أفغانستان - 144\", \"الأراضي الجنوبية الفرنسية-293\", \"الأردن - 6\", \"الأكوادور - 112\", \"ألبانيا - 94\", \"البرازيل - 109\", \"البرتغال - 84\", \"البوسنة والهرسك - 202\", \"الجزائر - 15\", \"الجزر الأمريكية الصغيرة النائية-288\", \"الدانمارك - 72\", \"الدومينيكان - 137\", \"السلفادور - 131\", \"السنغال - 51\", \"السودان - 12\", \"السويد - 89\", \"الشيشان - 229\", \"الصحراء الأسبانية - 58\", \"الصومال - 3\", \"الصين الشعبية - 156\", \"العراق - 8\", \"الفاتيكان - 93\", \"الفليبين - 165\", \"الكاميرون - 28\", \"الكونغو الديمقراطية - 67\", \"ألمانيا - 90\", \"المغرب - 16\", \"المكسيك - 138\", \"المملكة المتحدة - 88\", \"النرويج - 83\", \"النمسا - 91\", \"النيبال - 163\", \"النيجر - 47\", \"الهند - 152\", \"الولايات الماكرونية المتحدة-254\", \"الولايات المتحدة - 143\", \"اليابان - 155\", \"اليمن - 23\", \"اليونان - 92\", \"أندورا - 69\", \"إندونيسيا - 153\", \"أنغولا - 25\", \"أورغواي - 120\", \"أوغندا - 60\", \"أوكرانيا - 197\", \"إيران - 154\", \"إيرلندا - 76\", \"أيسلاندا - 77\", \"إيطاليا - 78\", \"بارغواي - 117 \", \"باكستان - 164\", \"بلجيكا - 70\", \"بلغاريا - 95\", \"بنجلاديش - 145\", \"بنما - 122\", \"بنين - 30\", \"بوتان - 146\", \"بوتسوانا - 26\", \"بورتوريكو - 140\", \"بوركينا فاصو - 63\", \"بوروندي - 27\", \"بوروني - 147\", \"بولندا - 97\", \"بوليفيا - 108\", \"بيتكيرن - 267\", \"بيرو - 118\", \"تايلاند - 170\", \"تايوان - 169\", \"تركيا - 171\", \"ترينداد وتوباغو - 119\", \"تشاد - 56\", \"تشيلي - 110\", \"تنزانيا - 55\", \"توجو - 59\", \"توكيلاو - 270\", \"تونس - 14\", \"جامايكا - 136\", \"جزر الأروبا - 106\", \"جزر الأنتيل الهولندية - 290\", \"جزر الباهاما - 125\", \"جزر العاج - 193\", \"جزر الكاج فردس - 38\", \"جزر المارشال - 256\", \"جزر المالديف - 160\", \"جزر باربادوس  - 107\", \"جزر بيرمودا - 127\", \"جزر تيمور - 166\", \"جزر سيشيل - 52\", \"جزر فالكلاند - 113\", \"جزر فيرجن الأمريكية - 272\", \"جزر فيرجن البريطانية 271\", \"جزر كوراكاو - 121\", \"جزر كوك - 174\", \"جزر مارتينيك - 124\", \"جزر ماريانا الشمالية - 280\", \"جزر موريشيوس - 44\", \"جزيرة الآند - 291\", \"جزيرة بوفية - 285\", \"جزيرة كريسميس - 284\", \"جزيرة مان - 277\", \"جمهورية القمر المتحدة - 65\", \"جمهورية الكونغو - 258\", \"جمهورية بالو - 341\", \"جمهورية جزر الرأس الأخضر-236\", \"جمهورية جزر مارشال - 244\", \"جمهورية شمال قبرص التركية - 259\", \"جمهورية كيريباتي - 245\", \"جمهورية ناورو - 345\", \"جمهورية هنغاريا - 104\", \"جنوب أفريقيا - 57\", \"جواز السلطة الفلسطينية - 251\", \"جورجيا - 213\", \"جورجيا الجنوبية وجزر ساندويتش-289\", \"جيبوتي - 22\", \"جيرسي - 278\", \"داغستان - 227\", \"داهومي - 225\", \"دولة ليبيا - 13\", \"دومينيكا - 294\", \"رواندا - 50\", \"روسيا - 183\", \"روسيا البيضاء - 102 \", \"رومانيا - 98\", \"رينيون - 268\", \"ريونيون - 268\", \"زامبيا - 62\", \"زاميبيا - 64\", \"زائير - 61\", \"زيمبابوي - 49\", \"ساحل العاج - 36\", \"ساموا - 252\", \"سان بيار وميكولون - 266\", \"سان مارينو - 85\", \"سانت بارتليمي - 287\", \"سانت فنسنت وجزر غرينادين-335\", \"سانت كريستوفر ونيفنز - 217\", \"سانت لوسيا - 126\", \"سانت مارتن الفرنسية - 279\", \"سانت هيلانا - 141\", \"ساوتومي وبرنسيب - 346\", \"سفالبارد وجان مايان - 269\", \"سلطنة بروناي دار السلام - 342\", \"سلوفاكيا - 201\", \"سلوفينيا - 198\", \"سنغافوره - 168\", \"سوازيلاند - 54\", \"سوريا - 10\", \"سورينام - 142\", \"سويسرا - 86\", \"سيراليون - 53\", \"سيكيم - 167\", \"سيلان - سيريلانكا - 149\", \"صربيا - 232\", \"طاجيكستان - 210\", \"عفار وعيسى - 24\", \"غابون - 32\", \"غامبيا - 185\", \"غانا - 33\", \"غرب ساموا - 176\", \"غرينادا - 115\", \"غرينلاند - 275\", \"غواتيمالا - 133\", \"غواديلوب - 132\", \"غوام - 274\", \"غويانا - 116\", \"غيانا الفرنسية - 114\", \"غينيا - 34\", \"غينيا الإستوائية - 66\", \"غينيا الجديدة - 239\", \"غينيا بيساو - 35\", \"فانواتو - 228\", \"فرنسا - 74\", \"فلسطين - 4\", \"فلسطيني/العراق - 188\", \"فلسطيني/اليمن - 191\", \"فلسطيني/سوريا - 189\", \"فلسطيني/لبنان - 190\", \"فلسطيني/مصر - 187\", \"فنزويلا - 123\", \"فنلندا - 73\", \"فورموزا - 150\", \"فيتنام - 172\", \"فيجي - 177\", \"فينسنت - 230\", \"قبرص - 71\", \"قيرغيزستان - 207\", \"كازاخستان - 206\", \"كرواتيا - 100\", \"كمبوديا - 148\", \"كندا - 128\", \"كوبا - 130\", \"كوريا - 20\", \"كوريا الديمقراطية - 231\", \"كوستاريكا - 129\", \"كوسوفو - 247\", \"كولومبيا - 111\", \"كينيا - 37\", \"لاتفيا - 101\", \"لاوس - 158\", \"لبنان - 11\", \"لتوانيا - 99\", \"لوكسمبرغ - 79\", \"ليبيريا - 39\", \"ليختنشتاين - 182\", \"ليسوتو - 40\", \"ليكتنزتايس - 80 \", \"مالاوي - 42\", \"مالطا - 81\", \"مالي - 43\", \"ماليزيا - 161\", \"مدغشقر - 41\", \"مصر - 7\", \"مقدونيا - 199\", \"مكاو - 159\", \"منغوليا - 162\", \"موريتانيا - 5\", \"موزامبيق - 45\", \"مولدوفا - 209\", \"موناكو - 82\", \"مونتسيرات - 292\", \"مونتينيغرو - 260\", \"ميانمار - 179\", \"ناميبيا - 46\", \"نايو - 264\", \"نيجيريا - 48\", \"نيكاراغوا - 139\", \"نيوزيلاندا - 175\", \"نيوكاليدونيا - 263\", \"هاييتي - 134\", \"هندوراس - 135\", \"هوت ريفر - 255\", \"هولندا - 75\", \"هونج كونج - 151\", \"يوغسلافيا - 96\"], \"editable_choice\": true}, {\"key\": \"1:32\", \"name\": \"CID-2\", \"type\": \"Text\", \"value\": \"288010100113\", \"rect\": [286.1520080566406, 324.41998291015625, 522.3560180664062, 339.68096923828125], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:33\", \"name\": \"Ref-2\", \"type\": \"Text\", \"value\": \"00118820\", \"rect\": [19.09819984436035, 324.427001953125, 135.2469940185547, 339.7979736328125], \"max_length\": 9, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:34\", \"name\": \"Comp Name\", \"type\": \"Text\", \"value\": \"سامر خالد حسن\", \"rect\": [19.114200592041016, 341.9079895019531, 411.7659912109375, 357.093994140625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:35\", \"name\": \"Email\", \"type\": \"Text\", \"value\": \"samer@fictional.example\", \"rect\": [285.8080139160156, 359.13397216796875, 522.10498046875, 375.3609924316406], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:36\", \"name\": \"CID-building\", \"type\": \"Text\", \"value\": \"00011902\", \"rect\": [19.13409996032715, 359.02099609375, 177.91000366210938, 374.79998779296875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:37\", \"name\": \"Nationality 1\", \"type\": \"ComboBox\", \"value\": \"الأردن - 6\", \"rect\": [413.82598876953125, 377.1999816894531, 522.14697265625, 392.93499755859375], \"max_length\": 0, \"read_only\": false, \"choices\": [\" --- إختر/ أدخل الجنسية ---\", \" الأرجنتين - 105\", \"أثيوبيا - 192\", \"أذربيجان - 204\", \"أرتيريا - 68\", \"أرمينيا - 196\", \"أسبانيا - 87\", \"إستراليا - 173\", \"إستونيا - 208\", \"أفريقيا الوسطى - 29\", \"أفغانستان - 144\", \"الأراضي الجنوبية الفرنسية-293\", \"الأردن - 6\", \"الأكوادور - 112\", \"الإمارات العربية المتحدة - 21\", \"ألبانيا - 94\", \"البحرين - 17\", \"البرازيل - 109\", \"البرتغال - 84\", \"البوسنة والهرسك - 202\", \"الجزائر - 15\", \"الجزر الأمريكية الصغيرة النائية-288\", \"الدانمارك - 72\", \"الدومينيكان - 137\", \"السلفادور - 131\", \"السنغال - 51\", \"السودان - 12\", \"السويد - 89\", \"الشيشان - 229\", \"الصحراء الأسبانية - 58\", \"الصومال - 3\", \"الصين الشعبية - 156\", \"العراق - 8\", \"الفاتيكان - 93\", \"الفليبين - 165\", \"الكاميرون - 28\", \"الكونغو الديمقراطية - 67\", \"الكويت - 1\", \"ألمانيا - 90\", \"المغرب - 16\", \"المكسيك - 138\", \"المملكة العربية السعودية - 9\", \"المملكة المتحدة - 88\", \"النرويج - 83\", \"النمسا - 91\", \"النيبال - 163\", \"النيجر - 47\", \"الهند - 152\", \"الولايات الماكرونية المتحدة-254\", \"الولايات المتحدة - 143\", \"اليابان - 155\", \"اليمن - 23\", \"اليونان - 92\", \"أندورا - 69\", \"إندونيسيا - 153\", \"أنغولا - 25\", \"أورغواي - 120\", \"أوغندا - 60\", \"أوكرانيا - 197\", \"إيران - 154\", \"إيرلندا - 76\", \"أيسلاندا - 77\", \"إيطاليا - 78\", \"بارغواي - 117 \", \"باكستان - 164\", \"بلجيكا - 70\", \"بلغاريا - 95\", \"بنجلاديش - 145\", \"بنما - 122\", \"بنين - 30\", \"بوتان - 146\", \"بوتسوانا - 26\", \"بورتوريكو - 140\", \"بوركينا فاصو - 63\", \"بوروندي - 27\", \"بوروني - 147\", \"بولندا - 97\", \"بوليفيا - 108\", \"بيتكيرن - 267\", \"بيرو - 118\", \"تايلاند - 170\", \"تايوان - 169\", \"تركيا - 171\", \"ترينداد وتوباغو - 119\", \"تشاد - 56\", \"تشيلي - 110\", \"تنزانيا - 55\", \"توجو - 59\", \"توكيلاو - 270\", \"تونس - 14\", \"جامايكا - 136\", \"جزر الأروبا - 106\", \"جزر الأنتيل الهولندية - 290\", \"جزر الباهاما - 125\", \"جزر العاج - 193\", \"جزر الكاج فردس - 38\", \"جزر المارشال - 256\", \"جزر المالديف - 160\", \"جزر باربادوس  - 107\", \"جزر بيرمودا - 127\", \"جزر تيمور - 166\", \"جزر سيشيل - 52\", \"جزر فالكلاند - 113\", \"جزر فيرجن الأمريكية - 272\", \"جزر فيرجن البريطانية 271\", \"جزر كوراكاو - 121\", \"جزر كوك - 174\", \"جزر مارتينيك - 124\", \"جزر ماريانا الشمالية - 280\", \"جزر موريشيوس - 44\", \"جزيرة الآند - 291\", \"جزيرة بوفية - 285\", \"جزيرة كريسميس - 284\", \"جزيرة مان - 277\", \"جمهورية القمر المتحدة - 65\", \"جمهورية الكونغو - 258\", \"جمهورية بالو - 341\", \"جمهورية جزر الرأس الأخضر-236\", \"جمهورية جزر مارشال - 244\", \"جمهورية شمال قبرص التركية - 259\", \"جمهورية كيريباتي - 245\", \"جمهورية ناورو - 345\", \"جمهورية هنغاريا - 104\", \"جنوب أفريقيا - 57\", \"جواز السلطة الفلسطينية - 251\", \"جورجيا - 213\", \"جورجيا الجنوبية وجزر ساندويتش-289\", \"جيبوتي - 22\", \"جيرسي - 278\", \"داغستان - 227\", \"داهومي - 225\", \"دولة ليبيا - 13\", \"دومينيكا - 294\", \"رواندا - 50\", \"روسيا - 183\", \"روسيا البيضاء - 102 \", \"رومانيا - 98\", \"رينيون - 268\", \"ريونيون - 268\", \"زامبيا - 62\", \"زاميبيا - 64\", \"زائير - 61\", \"زيمبابوي - 49\", \"ساحل العاج - 36\", \"ساموا - 252\", \"سان بيار وميكولون - 266\", \"سان مارينو - 85\", \"سانت بارتليمي - 287\", \"سانت فنسنت وجزر غرينادين-335\", \"سانت كريستوفر ونيفنز - 217\", \"سانت لوسيا - 126\", \"سانت مارتن الفرنسية - 279\", \"سانت هيلانا - 141\", \"ساوتومي وبرنسيب - 346\", \"سفالبارد وجان مايان - 269\", \"سلطنة بروناي دار السلام - 342\", \"سلطنة عمان - 19\", \"سلوفاكيا - 201\", \"سلوفينيا - 198\", \"سنغافوره - 168\", \"سوازيلاند - 54\", \"سوريا - 10\", \"سورينام - 142\", \"سويسرا - 86\", \"سيراليون - 53\", \"سيكيم - 167\", \"سيلان - سيريلانكا - 149\", \"صربيا - 232\", \"طاجيكستان - 210\", \"عفار وعيسى - 24\", \"غابون - 32\", \"غامبيا - 185\", \"غانا - 33\", \"غرب ساموا - 176\", \"غرينادا - 115\", \"غرينلاند - 275\", \"غواتيمالا - 133\", \"غواديلوب - 132\", \"غوام - 274\", \"غويانا - 116\", \"غيانا الفرنسية - 114\", \"غينيا - 34\", \"غينيا الإستوائية - 66\", \"غينيا الجديدة - 239\", \"غينيا بيساو - 35\", \"فانواتو - 228\", \"فرنسا - 74\", \"فلسطين - 4\", \"فلسطيني/العراق - 188\", \"فلسطيني/اليمن - 191\", \"فلسطيني/سوريا - 189\", \"فلسطيني/لبنان - 190\", \"فلسطيني/مصر - 187\", \"فنزويلا - 123\", \"فنلندا - 73\", \"فورموزا - 150\", \"فيتنام - 172\", \"فيجي - 177\", \"فينسنت - 230\", \"قبرص - 71\", \"قطر - 18\", \"قيرغيزستان - 207\", \"كازاخستان - 206\", \"كرواتيا - 100\", \"كمبوديا - 148\", \"كندا - 128\", \"كوبا - 130\", \"كوريا - 20\", \"كوريا الديمقراطية - 231\", \"كوستاريكا - 129\", \"كوسوفو - 247\", \"كولومبيا - 111\", \"كينيا - 37\", \"لاتفيا - 101\", \"لاوس - 158\", \"لبنان - 11\", \"لتوانيا - 99\", \"لوكسمبرغ - 79\", \"ليبيريا - 39\", \"ليختنشتاين - 182\", \"ليسوتو - 40\", \"ليكتنزتايس - 80 \", \"مالاوي - 42\", \"مالطا - 81\", \"مالي - 43\", \"ماليزيا - 161\", \"مدغشقر - 41\", \"مصر - 7\", \"مقدونيا - 199\", \"مكاو - 159\", \"منغوليا - 162\", \"موريتانيا - 5\", \"موزامبيق - 45\", \"مولدوفا - 209\", \"موناكو - 82\", \"مونتسيرات - 292\", \"مونتينيغرو - 260\", \"ميانمار - 179\", \"ناميبيا - 46\", \"نايو - 264\", \"نيجيريا - 48\", \"نيكاراغوا - 139\", \"نيوزيلاندا - 175\", \"نيوكاليدونيا - 263\", \"هاييتي - 134\", \"هندوراس - 135\", \"هوت ريفر - 255\", \"هولندا - 75\", \"هونج كونج - 151\", \"يوغسلافيا - 96\"], \"editable_choice\": true}, {\"key\": \"1:38\", \"name\": \"Occupation2\", \"type\": \"Text\", \"value\": \"مهندس\", \"rect\": [286.4729919433594, 377.072998046875, 388.3630065917969, 392.5269775390625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:39\", \"name\": \"salary\", \"type\": \"Text\", \"value\": \"900\", \"rect\": [179.79800415039062, 377.0309753417969, 220.3090057373047, 392.7779846191406], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:40\", \"name\": \"Dropdown2\", \"type\": \"ComboBox\", \"value\": \"محافطة حولي\", \"rect\": [19.90920066833496, 377.0539855957031, 135.51800537109375, 392.5749816894531], \"max_length\": 0, \"read_only\": false, \"choices\": [\" --- إختر المحافظة ---\", \"محافظة العاصمة\", \"محافطة حولي\", \"محافطة الفروانية\", \"محافطة مبارك الكبير\", \"محافطة الأحمدي\", \"محافطة الجهراء\"], \"editable_choice\": false}, {\"key\": \"1:41\", \"name\": \"Dropdown3\", \"type\": \"ComboBox\", \"value\": \"السالمية\", \"rect\": [413.54901123046875, 394.5419921875, 522.0460205078125, 410.0479736328125], \"max_length\": 0, \"read_only\": false, \"choices\": [\"--- إختر / أدخل المنطقة ---\", \"أبرق خيطان\", \"أبوالحصانية\", \"أبوحليفة\", \"اشبيلية\", \"الأحمدي\", \"الأندلس\", \"البدع\", \"الجابرية\", \"الجليعة\", \"الجهراء\", \"الجهراء الجديدة\", \"الجهراء الصناعية\", \"الخالدية\", \"الخيران\", \"الخيران السكنية\", \"الدسمة\", \"الدوحة\", \"الرابية\", \"الرحاب\", \"الرقة\", \"الرقعي\", \"الرميثية\", \"الروضة\", \"الروضتين\", \"الري\", \"الري الصناعي\", \"الزهراء\", \"الزور\", \"السالمي\", \"السالمية\", \"السرة\", \"السلام\", \"الشامية\", \"الشدادية\", \"الشرق\", \"الشريط الساحلي\", \"الشعب\", \"الشعب البحري\", \"الشعيبة\", \"الشهداء\", \"الشويخ السكنية\", \"الشويخ الصناعية\", \"الصالحية\", \"الصباحية\", \"الصبية\", \"الصديق\", \"الصليبخات\", \"الصليبية\", \"الصليبية الصناعية\", \"الضباعية\", \"الضجيج\", \"الظهر\", \"العارضية\", \"العبدلي\", \"العدان\", \"العديلية\", \"العقيلة\", \"العمرية\", \"العيون\", \"الفحيحيل\", \"الفردوس \", \"الفروانية\", \"الفنطاس\", \"الفنيطيس\", \"الفيحاء\", \"القادسية\", \"القبلة\", \"القرين\", \"القصر\", \"القصور\", \"القيروان\", \"المرقاب\", \"المسايل\", \"المسيلة\", \"المنصورية\", \"المنقف\", \"المهبولة\", \"النزهة\", \"النسيم\", \"النعيم\", \"النقرة\", \"النهضة\", \"النويصيب\", \"الواحة\", \"الوفرة\", \"اليرموك\", \"أمغرة الصناعية\", \"بنيد القار\", \"بيان\", \"تيماء\", \"جابر الأحمد\", \"جزيرة فيلكا\", \"جليب الشيوخ\", \"حطين\", \"حولي\", \"خيطان\", \"خيطان الجديدة\", \"دسمان\", \"سعد العبدالله\", \"سلوى\", \"شاليهات الجليعة\", \"شاليهات الخيران\", \"شاليهات الدوحه\", \"شاليهات الزور\", \"شاليهات الضباعية\", \"شاليهات بنيدر\", \"شاليهات بنيدر \", \"شاليهات ميناء عبدالله\", \"شرق الصليبيخات\", \"شمال غرب الصليبيخات\", \"صباح الأحمد\", \"صباح الأحمد البحرية\", \"صبحان الصناعية\", \"ضاحية جابر العلي\", \"ضاحية صباح السالم\", \"ضاحية صباح الناصر\", \"ضاحية عبدالله السالم\", \"ضاحية عبدالله المبارك\", \"ضاحية على صباح السالم\", \"علي صباح السالم\", \"غرب الفنيطيس\", \"غرب المسيلة\", \"غرناطة\", \"فهد الأحمد\", \"قرطبة\", \"كبد\", \"كيفان\", \"مبارك العبدالله\", \"مبارك الكبير\", \"مشرف\", \"ميدان حولي\", \"ميناء الدوحة\", \"ميناء عبدالله\", \"هدية\"], \"editable_choice\": true}, {\"key\": \"1:42\", \"name\": \"Block\", \"type\": \"Text\", \"value\": \"7\", \"rect\": [347.4989929199219, 394.60498046875, 388.89300537109375, 409.99798583984375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:43\", \"name\": \"Street\", \"type\": \"Text\", \"value\": \"12\", \"rect\": [222.68800354003906, 394.7419738769531, 318.2619934082031, 409.697998046875], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:44\", \"name\": \"Building\", \"type\": \"Text\", \"value\": \"9\", \"rect\": [137.13299560546875, 394.8509826660156, 177.9929962158203, 410.052978515625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:45\", \"name\": \"Tel\", \"type\": \"Text\", \"value\": \"50009211\", \"rect\": [19.145299911499023, 394.5489807128906, 100.06199645996094, 409.7229919433594], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:46\", \"name\": \"cid-old\", \"type\": \"Text\", \"value\": \"\", \"rect\": [179.91400146484375, 659.657958984375, 510.14300537109375, 675.7869873046875], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:47\", \"name\": \"Text1124456\", \"type\": \"Text\", \"value\": \"\", \"rect\": [179.7100067138672, 677.4619750976562, 411.6289978027344, 693.323974609375], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}], \"text_lines\": [{\"text\": \"دوﻟﺔ اﻟﻛوﯾت\", \"rect\": [501.8800048828125, 115.58174896240234, 544.7880249023438, 131.3910369873047]}, {\"text\": \" \", \"rect\": [498.689453125, 115.58174896240234, 501.7585754394531, 131.3910369873047]}, {\"text\": \" ﻧﻣوذج\", \"rect\": [406.4530029296875, 46.187259674072266, 439.23638916015625, 65.75901794433594]}, {\"text\": \"طﻠب\", \"rect\": [414.5140075683594, 73.74397277832031, 434.197998046875, 93.25997161865234]}, {\"text\": \"وزارة اﻟداﺧﻠﯾﺔ\", \"rect\": [48.40370178222656, 106.1427230834961, 99.099365234375, 121.9520034790039]}, {\"text\": \" \", \"rect\": [45.21314239501953, 106.1427230834961, 48.28226089477539, 121.9520034790039]}, {\"text\": \"اﻹدارة اﻟﻌﺎﻣﺔ ﻟﺷؤون اﻹﻗﺎﻣﺔ \", \"rect\": [20.492700576782227, 118.7417221069336, 123.8746337890625, 134.55101013183594]}, {\"text\": \"اﻟرﻗم اﻟﻣدﻧﻲ ﺗﺎرﯾﺦ اﻟﻣﯾﻼد \", \"rect\": [228.61279296875, 166.002197265625, 529.8037719726562, 181.52517700195312]}, {\"text\": \"رﻗم اﻟﻣرﺟﻊ\", \"rect\": [492.0, 186.522216796875, 528.7155151367188, 200.78494262695312]}, {\"text\": \" \", \"rect\": [489.1116027832031, 186.522216796875, 491.8804931640625, 200.78494262695312]}, {\"text\": \"اﻟﺟﻧس ﻣﻛﺎن اﻟﻣﯾﻼد \", \"rect\": [230.872802734375, 186.522216796875, 370.08172607421875, 200.78494262695312]}, {\"text\": \" اﻹﺳم اﻟﻛﺎﻣل\", \"rect\": [488.4020080566406, 207.42071533203125, 529.6318969726562, 221.30496215820312]}, {\"text\": \"Full Name\", \"rect\": [151.2010040283203, 226.61920166015625, 198.7198486328125, 240.88192749023438]}, {\"text\": \"رﻗم ﺟواز اﻟﺳﻔر \", \"rect\": [481.9128112792969, 245.08221435546875, 535.7862548828125, 259.3449401855469]}, {\"text\": \" ﻧوع اﻟﺟواز\", \"rect\": [287.8290100097656, 245.32470703125, 326.61328125, 259.2089538574219]}, {\"text\": \" ﺗﺎرﯾﺦ إﺻدار ﺟواز اﻟﺳﻔر ﺗﺎرﯾﺦ إﻧﺗﮭﺎء اﻟﺟواز\", \"rect\": [297.4169921875, 264.292724609375, 550.14990234375, 279.1449279785156]}, {\"text\": \"اﻟﺟﻧﺳﯾﺔ\", \"rect\": [534.3599853515625, 286.002197265625, 559.7947998046875, 300.2649230957031]}, {\"text\": \"  اﻟﻣﮭﻧﺔ اﻟﻌﻼﻗﺔ ﺑﺎﻟﻛﻔﯾل\", \"rect\": [231.5240020751953, 285.1527099609375, 534.2404174804688, 300.2649230957031]}, {\"text\": \"  اﻟﻌﺎﺋل- ﺑﯾﺎﻧﺎت ﺻﺎﺣب اﻟﻌﻣل\", \"rect\": [236.28700256347656, 302.0539855957031, 403.2190246582031, 327.14599609375]}, {\"text\": \" اﻟرﻗم اﻟﻣدﻧﻲ رﻗم اﻟﻣرﺟﻊ / اﻟﺷﺧﺻﯾﺔ اﻹﻋﺗﺑﺎرﯾﺔ\", \"rect\": [160.3679962158203, 325.42071533203125, 567.1264038085938, 339.5909423828125]}, {\"text\": \" اﻹﺳم – اﻟﺟﮭﺔ اﻟﺣﻛوﻣﯾﺔ – اﻟﺷرﻛﺔ\", \"rect\": [432.02398681640625, 344.14068603515625, 546.0379028320312, 358.0249328613281]}, {\"text\": \" اﻹﯾﻣﯾل\", \"rect\": [535.9290161132812, 360.460693359375, 559.73388671875, 374.3449401855469]}, {\"text\": \"اﻟرﻗم اﻵﻟﻲ ﻟﻠﻌﻧوان \", \"rect\": [198.9528045654297, 360.08221435546875, 261.7254638671875, 374.3449401855469]}, {\"text\": \"اﻟﺟﻧﺳﯾﺔ \", \"rect\": [533.4727783203125, 377.60223388671875, 561.7947998046875, 391.8649597167969]}, {\"text\": \" اﻟﻣﮭﻧﺔ\", \"rect\": [388.4389953613281, 377.7257080078125, 411.1577453613281, 391.6099548339844]}, {\"text\": \"اﻟراﺗب \", \"rect\": [239.9927978515625, 377.60223388671875, 263.0440368652344, 391.8649597167969]}, {\"text\": \" اﻟﻣﺣﺎﻓظﺔ\", \"rect\": [140.16700744628906, 379.37969970703125, 171.4812469482422, 393.2639465332031]}, {\"text\": \" اﻟﻣﻧطﻘﺔ\", \"rect\": [535.7630004882812, 396.3987121582031, 562.4347534179688, 410.282958984375]}, {\"text\": \"اﻟﻣﺑﻧﻰ اﻟﮭﺎﺗف \", \"rect\": [104.51280212402344, 395.0022277832031, 209.64590454101562, 409.26495361328125]}, {\"text\": \" إﻗرار وﺗﻌﮭد\", \"rect\": [402.0570068359375, 409.6512451171875, 458.7364807128906, 429.2230224609375]}, {\"text\": \"• \", \"rect\": [557.5694580078125, 427.6783752441406, 565.8384399414062, 442.74798583984375]}, {\"text\": \"•\", \"rect\": [560.760009765625, 456.94476318359375, 565.8384399414062, 470.4687805175781]}, {\"text\": \"•\", \"rect\": [560.760009765625, 500.58477783203125, 565.8384399414062, 514.1087646484375]}, {\"text\": \" ..................................\", \"rect\": [452.40130615234375, 610.9949340820312, 559.3884887695312, 626.0645751953125]}, {\"text\": \".................................\", \"rect\": [314.40130615234375, 610.9949340820312, 415.3793029785156, 626.0645751953125]}, {\"text\": \" \", \"rect\": [311.21075439453125, 610.9949340820312, 314.2798767089844, 626.0645751953125]}, {\"text\": \"Certificate precedents and decent health certificate prove to \", \"rect\": [39.554901123046875, 705.3475952148438, 310.1014099121094, 718.9429931640625]}, {\"text\": \"be free of precedents and improper health otherwise return \", \"rect\": [39.554901123046875, 716.871337890625, 310.1412353515625, 730.4667358398438]}, {\"text\": \"him to his country at my expense. \", \"rect\": [39.554901123046875, 728.39501953125, 191.1261749267578, 741.9904174804688]}, {\"text\": \"•\", \"rect\": [20.940000534057617, 427.34320068359375, 25.5216007232666, 439.544189453125]}, {\"text\": \"ﺑﯾﺎﻧﺎت اﻟﻣﺗﻧﺎزل \", \"rect\": [246.03900146484375, 635.6320190429688, 336.41326904296875, 661.4080200195312]}, {\"text\": \" اﻟرﻗم\", \"rect\": [542.280029296875, 659.9017333984375, 562.43798828125, 675.7110595703125]}, {\"text\": \"اﻟﻣدﻧﻲ \", \"rect\": [516.53271484375, 659.9017333984375, 542.2810668945312, 675.7110595703125]}, {\"text\": \" اﻟﺗوﻗﯾﻊ\", \"rect\": [142.0800018310547, 662.3016967773438, 169.55523681640625, 678.1110229492188]}, {\"text\": \"واﻟﺧﺗم \", \"rect\": [142.73269653320312, 675.021728515625, 168.54095458984375, 690.8310546875]}, {\"text\": \" اﻹﺳم – اﻟﺟﮭﺔ اﻟﺣﻛوﻣﯾﺔ – اﻟﺷرﻛﺔ\", \"rect\": [426.8580017089844, 677.8412475585938, 553.235107421875, 693.2310180664062]}, {\"text\": \"..................... : ﻣوظف اﻹﺳﺗﻘﺑﺎل.............................\", \"rect\": [346.3157043457031, 716.3016967773438, 566.9111328125, 732.1110229492188]}, {\"text\": \" \", \"rect\": [343.1251525878906, 716.3016967773438, 346.19427490234375, 732.1110229492188]}, {\"text\": \".......................................................... : اﻟﺗوﻗﯾﻊ\", \"rect\": [355.67999267578125, 754.2217407226562, 567.21142578125, 770.0310668945312]}, {\"text\": \"  ...\", \"rect\": [343.3703918457031, 754.2217407226562, 355.63580322265625, 770.0310668945312]}, {\"text\": \"اﻟﺧﺗم\", \"rect\": [549.3599853515625, 792.1417236328125, 567.1156616210938, 807.9510498046875]}, {\"text\": \" \", \"rect\": [546.3571166992188, 792.1417236328125, 549.4262084960938, 807.9510498046875]}, {\"text\": \": ...............................................................\", \"rect\": [347.16241455078125, 792.1417236328125, 546.4183959960938, 807.9510498046875]}, {\"text\": \" \", \"rect\": [343.97186279296875, 792.1417236328125, 347.0409851074219, 807.9510498046875]}, {\"text\": \": اﻟﻣﻼﺣظﺎت \", \"rect\": [233.45269775390625, 705.3817138671875, 280.076904296875, 721.1910400390625]}, {\"text\": \"ﺑﯾﺎﻧﺎت اﻟﻘﺎدم / اﻟﻣﻘﯾم\", \"rect\": [261.2869873046875, 139.27096557617188, 379.6640319824219, 164.36297607421875]}, {\"text\": \" \", \"rect\": [31.325000762939453, 449.9839782714844, 34.10499954223633, 463.2939758300781]}, {\"text\": \"Declaration and Undertaking\", \"rect\": [78.7300033569336, 411.5279846191406, 243.34207153320312, 428.71197509765625]}, {\"text\": \" Data declared in this application is correct and that I abide \", \"rect\": [22.375003814697266, 428.3079833984375, 290.7250061035156, 441.61798095703125]}, {\"text\": \"by the policies and provisions of the law .a\", \"rect\": [31.88201904296875, 437.9839782714844, 221.26898193359375, 451.2939758300781]}, {\"text\": \" assume full responsibility for the employee during his stay\", \"rect\": [31.152999877929688, 449.9839782714844, 292.4151306152344, 463.2939758300781]}, {\"text\": \"  \", \"rect\": [20.829999923706055, 488.56298828125, 29.388999938964844, 505.49798583984375]}, {\"text\": \" and will return him to his home country on my own\", \"rect\": [26.975000381469727, 462.1089782714844, 254.36106872558594, 475.4189758300781]}, {\"text\": \" upon expiration or termination of his residency\", \"rect\": [26.967002868652344, 474.802978515625, 236.48309326171875, 488.11297607421875]}, {\"text\": \"on the back of the entry visa form .a\", \"rect\": [30.386999130249023, 546.6139526367188, 191.08506774902344, 559.9239501953125]}, {\"text\": \" إﺳم وﺗوﻗﯾﻊ ﻣﻘدم اﻟطﻠب                     ﺧﺗم ﺻﺎﺣب اﻟﻌﻣل\", \"rect\": [330.8609924316406, 577.4392700195312, 543.0330810546875, 594.0400390625]}, {\"text\": \"• \", \"rect\": [21.547000885009766, 450.9451904296875, 28.95600128173828, 464.9209899902344]}, {\"text\": \"• •\", \"rect\": [16.628000259399414, 493.2449951171875, 26.95800018310547, 512.0999755859375]}, {\"text\": \" .................................\", \"rect\": [179.46600341796875, 611.1448364257812, 283.6350402832031, 626.2144775390625]}, {\"text\": \" .................................\", \"rect\": [44.32537841796875, 610.9351196289062, 148.49444580078125, 626.0047607421875]}, {\"text\": \"اﻟﺷﺎرع\", \"rect\": [321.3659973144531, 394.7267150878906, 343.9453125, 408.6109619140625]}, {\"text\": \"اﻟﻘطﻌﺔ \", \"rect\": [388.22698974609375, 395.91571044921875, 411.6429443359375, 409.7999572753906]}, {\"text\": \"اﻟﻣﮭﻧﺔ\", \"rect\": [232.72500610351562, 286.3826904296875, 252.68629455566406, 300.2669372558594]}, {\"text\": \" ﺳﻣﺔ\", \"rect\": [365.1940002441406, 48.26897430419922, 382.3539733886719, 62.2089729309082]}, {\"text\": \"دﺧول\", \"rect\": [366.3219909667969, 60.26897430419922, 384.00201416015625, 74.20897674560547]}, {\"text\": \"إﻗﺎﻣﺔ إذن\", \"rect\": [204.31900024414062, 48.87297821044922, 301.5299987792969, 68.99199676513672]}, {\"text\": \"ﻏﯾﺎب\", \"rect\": [204.11900329589844, 60.87297821044922, 221.0690155029297, 74.81298065185547]}, {\"text\": \" إن اﻟﺑﯾﺎﻧﺎت اﻟﻣدرﺟﺔ ﺑﮭذا اﻟطﻠب ﺻﺣﯾﺣﺔ وأﻟﺗزم ﺑﺗﻧﻔﯾذ ﻣﺎ ﺟﺎء\", \"rect\": [313.1839904785156, 426.27398681640625, 549.980224609375, 443.0019836425781]}, {\"text\": \" أﻋﯾده إﻟﻰ ﺑﻠده اﻷﺻﻠﻲ ﻋﻠﻰ ﻧﻔﻘﺗﻲ اﻟﺧﺎﺻﺔ ﻋﻧد إﻧﺗﮭﺎء / إﻧﮭﺎء\", \"rect\": [313.4020080566406, 470.4739685058594, 550.1863403320312, 487.20196533203125]}, {\"text\": \". إﻗﺎﻣﺗﮫ\", \"rect\": [514.7470092773438, 483.8739929199219, 543.7029418945312, 500.60198974609375]}, {\"text\": \"أﻧﮫ ﻏﯾر ﻣطﻠوب وﺧﺎل ﻣن اﻟﺳواﺑق وإذا ﺛﺑت ﺑﻌد دﺧوﻟﮫ ﻏﯾر \", \"rect\": [318.51300048828125, 498.27398681640625, 550.197021484375, 515.0020141601562]}, {\"text\": \" ذﻟك أو ﺛﺑت ﺑﺄﻧﮫ ﻏﯾرﻻﺋق ﺻﺣﯾﺎً, أﻟﺗزم ﺑﺈﻋﺎدﺗﮫ ﻋﻠﻰ ﻧﻔﻘﺗﻲ\", \"rect\": [327.4469909667969, 511.69000244140625, 550.1951904296875, 529.4020385742188]}, {\"text\": \".اﻟﺧﺎﺻﺔ إﻟﻰ ﺑﻠده\", \"rect\": [478.5769958496094, 527.073974609375, 543.6650390625, 543.802001953125]}, {\"text\": \"أن أﻟﺗزم ﺑﻘﺎﻧون إﻗﺎﻣﺔ اﻷﺟﺎﻧب واﻟﻠواﺋﺢ اﻟﺗﻧﻔﯾذﯾﺔ ﻟﮫ واﻟﺗﻌﻠﯾﻣﺎت \", \"rect\": [309.23797607421875, 541.4739379882812, 550.0662841796875, 558.2019653320312]}, {\"text\": \" .اﻟﺻادرة اﻟﻣﺑﯾﻧﺔ ﺧﻠف ﺳﻣﺔ اﻟدﺧول\", \"rect\": [412.4320068359375, 554.9089965820312, 550.3680419921875, 571.6370239257812]}, {\"text\": \"• \", \"rect\": [557.5694580078125, 541.1983642578125, 565.8384399414062, 556.2680053710938]}, {\"text\": \"•\", \"rect\": [20.940000534057617, 491.31817626953125, 25.5216007232666, 503.5191650390625]}, {\"text\": \"•To abide by the residency laws and regulations mentioned!\", \"rect\": [22.839000701904297, 535.3181762695312, 291.9189758300781, 548.93994140625]}, {\"text\": \".ﺑﺄﺣﻛﺎم اﻟﻘﺎﻧون\", \"rect\": [485.90301513671875, 440.6739807128906, 543.623046875, 457.4019775390625]}, {\"text\": \"أﺗﻌﮭد ﺑﺄﻧﮫ ﯾﻌﻣل ﻟدي وﻣﺳؤول ﻋﻧﮫ أﺛﻧﺎء ﻣدة إﻗﺎﻣﺗﮫ وأﺗﻌﮭد ﺑﺄن   expense. .a\", \"rect\": [252.65899658203125, 455.073974609375, 544.5202026367188, 475.12799072265625]}, {\"text\": \".\", \"rect\": [239.15499877929688, 475.1149597167969, 245.15499877929688, 487.29498291015625]}, {\"text\": \"I\", \"rect\": [28.145000457763672, 451.281982421875, 33.64500045776367, 462.4469909667969]}, {\"text\": \" The employee has a clean criminal record with no  violations\", \"rect\": [21.733999252319336, 491.7079772949219, 296.4061279296875, 503.8979797363281]}, {\"text\": \" against him and is in good health , I shall  return him to his\", \"rect\": [21.733997344970703, 502.5449523925781, 285.0609130859375, 514.7349243164062]}, {\"text\": \" home country at my own expense if the above is discovered\", \"rect\": [22.733997344970703, 513.3819580078125, 292.17205810546875, 525.7479858398438]}, {\"text\": \"not to be true . a a\", \"rect\": [25.389999389648438, 524.218994140625, 105.822998046875, 537.6950073242188]}, {\"text\": \"• •\", \"rect\": [560.5689697265625, 500.1983947753906, 568.7164916992188, 515.2680053710938]}, {\"text\": \"• •\", \"rect\": [559.9739990234375, 456.79437255859375, 568.1215209960938, 471.8639831542969]}, {\"text\": \" •\", \"rect\": [557.5693969726562, 496.4383850097656, 565.83837890625, 511.50799560546875]}, {\"text\": \" •\", \"rect\": [557.5693969726562, 454.4422302246094, 565.83837890625, 469.5118408203125]}, {\"text\": \"Signature of Applicant           Employer Seal\", \"rect\": [39.257999420166016, 578.5912475585938, 266.8807678222656, 593.9810180664062]}, {\"text\": \"ﻣﺴﻮدة ﺧﻴﺎﻟﻴﺔ ﺗﺪرﻳﺒﻴﺔ — ﻻ ﺗﻘﺪﻳﻢ ﺣﻜﻮﻣﻲ\", \"rect\": [229.3648223876953, 120.74800872802734, 380.46588134765625, 131.2150115966797]}, {\"text\": \"ةديدج تانايب ةعابطل لوقحلا حسمل طغضإ\", \"rect\": [229.916015625, 5.185760498046875, 378.736328125, 24.741296768188477]}, {\"text\": \"ﺣﻮﻟﻲ\", \"rect\": [154.8788604736328, 28.363983154296875, 177.61886596679688, 39.993980407714844]}, {\"text\": \"--- إﺧﺘﺮ اﻟﻨﻮع ---\", \"rect\": [317.2688293457031, 76.49600219726562, 386.0788269042969, 88.1259994506836]}, {\"text\": \"22\", \"rect\": [290.0406799316406, 76.52798461914062, 302.76068115234375, 88.1579818725586]}, {\"text\": \" إﻟﺘﺤﺎق ﺑﻌﺎﺋﻞ--- إﺧﺘﺮ اﻟﻨﻮع ---\", \"rect\": [154.9988250732422, 76.49996948242188, 290.031982421875, 88.1579818725586]}, {\"text\": \"ﺗﺠﺪﻳﺪ\", \"rect\": [155.07933044433594, 97.52798461914062, 177.6093292236328, 109.1579818725586]}, {\"text\": \"290020200221\", \"rect\": [379.1363525390625, 164.07595825195312, 455.45635986328125, 175.70596313476562]}, {\"text\": \"1990-02-02\", \"rect\": [161.46676635742188, 164.07595825195312, 219.54676818847656, 175.70596313476562]}, {\"text\": \"00120031أﻧﺜﻰ\", \"rect\": [286.8037414550781, 184.40701293945312, 455.56353759765625, 196.19400024414062]}, {\"text\": \"ﻋﻤّﺎن\", \"rect\": [135.05274963378906, 184.39797973632812, 157.19088745117188, 197.73696899414062]}, {\"text\": \"ﻟﻴﻠﻰ ﺳﺎﻣﺮ ﺣﺴﻦ\", \"rect\": [134.8291473388672, 204.26498413085938, 203.96914672851562, 215.89498901367188]}, {\"text\": \"LAYLA SAMER HASAN\", \"rect\": [462.012939453125, 224.85195922851562, 569.3929443359375, 236.48196411132812]}, {\"text\": \"P0091122ﻋﺎدي\", \"rect\": [135.0591583251953, 244.79299926757812, 455.52960205078125, 256.4280090332031]}, {\"text\": \"2024-02-01\", \"rect\": [397.27777099609375, 263.5389709472656, 455.3577880859375, 275.1689758300781]}, {\"text\": \"2033-12-31\", \"rect\": [224.8697509765625, 264.1759948730469, 282.94976806640625, 275.8059997558594]}, {\"text\": \"ﻣﻌﻠﻤﺔ\", \"rect\": [135.50733947753906, 284.4670104980469, 160.13734436035156, 296.0970153808594]}, {\"text\": \"زوﺟﺔ\", \"rect\": [258.0010681152344, 284.1390075683594, 279.2110900878906, 295.7690124511719]}, {\"text\": \"اﻷردن - \", \"rect\": [423.1942443847656, 284.0199890136719, 458.3042297363281, 295.6499938964844]}, {\"text\": \"6\", \"rect\": [416.87701416015625, 284.0199890136719, 423.23699951171875, 295.6499938964844]}, {\"text\": \"288010100113\", \"rect\": [445.00836181640625, 325.1399841308594, 521.328369140625, 336.7699890136719]}, {\"text\": \"00118820\", \"rect\": [83.34855651855469, 325.1470031738281, 134.2285614013672, 336.7770080566406]}, {\"text\": \"ﺳﺎﻣﺮ ﺧﺎﻟﺪ ﺣﺴﻦ\", \"rect\": [20.04178237915039, 342.62799072265625, 89.00177764892578, 354.25799560546875]}, {\"text\": \"samer@ﬁctional.example\", \"rect\": [393.68310546875, 359.8539733886719, 520.97314453125, 371.4839782714844]}, {\"text\": \"00011902\", \"rect\": [126.0115737915039, 359.7409973144531, 176.89157104492188, 371.3710021972656]}, {\"text\": \"اﻷردن - \", \"rect\": [421.1432189941406, 377.91998291015625, 456.2532043457031, 389.54998779296875]}, {\"text\": \"6ﻣﻬﻨﺪس900ﻣﺤﺎﻓﻄﺔ ﺣﻮﻟﻲ\", \"rect\": [20.87407684326172, 377.7509765625, 421.18597412109375, 389.54998779296875]}, {\"text\": \"اﻟﺴﺎﻟﻤﻴﺔ7\", \"rect\": [381.53070068359375, 395.2619934082031, 449.5406799316406, 406.9549865722656]}, {\"text\": \"12\", \"rect\": [304.5373840332031, 395.46197509765625, 317.25738525390625, 407.09197998046875]}, {\"text\": \"9\", \"rect\": [170.6306915283203, 395.57098388671875, 176.99069213867188, 407.20098876953125]}, {\"text\": \"50009211\", \"rect\": [48.16355895996094, 395.26898193359375, 99.04356384277344, 406.89898681640625]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [395.6400146484375, 26.31341552734375, 455.52001953125, 115.88043212890625]}, {\"kind\": \"rectangle\", \"coordinates\": [400.79998779296875, 47.51995849609375, 450.3599853515625, 63.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [400.79998779296875, 63.5999755859375, 450.3599853515625, 79.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.4325714111328, 26.280029296875, 395.15997314453125, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 26.280029296875, 395.6409912109375, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.6400146484375, 26.280029296875, 455.52001953125, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 26.280029296875, 456.0, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 26.280029296875, 456.0, 26.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 26.75994873046875, 152.95999145507812, 50.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [395.20989990234375, 26.302978515625, 395.57501220703125, 114.417724609375]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 26.533203125, 456.0, 115.292236328125]}, {\"kind\": \"rectangle\", \"coordinates\": [355.44000244140625, 48.04522705078125, 395.1600036621094, 74.1842041015625]}, {\"kind\": \"rectangle\", \"coordinates\": [360.6000061035156, 49.47998046875, 390.0, 61.0]}, {\"kind\": \"rectangle\", \"coordinates\": [360.6000061035156, 60.99993896484375, 390.0, 72.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [366.0, 60.51995849609375, 383.6400146484375, 72.39996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [274.9200134277344, 48.3736572265625, 314.6400146484375, 74.27838134765625]}, {\"kind\": \"rectangle\", \"coordinates\": [280.0799865722656, 55.239990234375, 309.47998046875, 66.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [193.4045867919922, 48.0416259765625, 233.85491943359375, 74.02447509765625]}, {\"kind\": \"rectangle\", \"coordinates\": [199.44000244140625, 49.47998046875, 228.9600067138672, 61.0]}, {\"kind\": \"rectangle\", \"coordinates\": [208.32000732421875, 49.0, 219.24000549316406, 60.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [199.44000244140625, 60.99993896484375, 228.9600067138672, 72.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [205.32000732421875, 60.51995849609375, 222.24000549316406, 72.39996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 50.15997314453125, 152.95999145507812, 50.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.68614196777344, 48.15997314453125, 193.7930145263672, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [193.1303253173828, 48.15997314453125, 233.9938201904297, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.47999572753906, 48.15997314453125, 274.32000732421875, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [273.2865905761719, 48.15997314453125, 314.63055419921875, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 49.15997314453125, 315.1200256347656, 49.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.1199951171875, 48.15997314453125, 354.9599914550781, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [354.9599914550781, 49.15997314453125, 355.44000244140625, 49.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [355.44000244140625, 48.15997314453125, 395.1600036621094, 48.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 50.15997314453125, 395.6409912109375, 50.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [455.5199890136719, 50.15997314453125, 456.0, 50.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 50.6563720703125, 152.95999145507812, 76.9691162109375]}, {\"kind\": \"rectangle\", \"coordinates\": [192.8000030517578, 48.370361328125, 193.27999877929688, 73.708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 48.11712646484375, 234.47999572753906, 73.22454833984375]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 48.12420654296875, 315.1200256347656, 73.24285888671875]}, {\"kind\": \"rectangle\", \"coordinates\": [354.9599914550781, 48.1341552734375, 355.44000244140625, 74.76751708984375]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1591796875, 27.0989990234375, 395.6407165527344, 74.9969482421875]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 75.239990234375, 152.95999145507812, 75.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.7665252685547, 74.239990234375, 193.7925567626953, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [190.6363983154297, 74.239990234375, 233.97821044921875, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 73.239990234375, 234.47999572753906, 73.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.47999572753906, 74.239990234375, 274.32000732421875, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [272.1481628417969, 74.239990234375, 314.6234436035156, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 73.239990234375, 315.1200256347656, 73.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.1199951171875, 74.239990234375, 354.9599914550781, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [354.9599914550781, 73.239990234375, 355.44000244140625, 73.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [355.44000244140625, 74.239990234375, 395.1600036621094, 74.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 75.239990234375, 395.6409912109375, 75.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 75.883056640625, 152.95999145507812, 116.42529296875]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 100.44000244140625, 152.95999145507812, 100.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.47999572753906, 100.44000244140625, 152.95999145507812, 100.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.65367126464844, 95.44000244140625, 233.99539184570312, 95.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 73.688720703125, 234.47999572753906, 95.2862548828125]}, {\"kind\": \"rectangle\", \"coordinates\": [234.0, 95.34393310546875, 234.47999572753906, 95.921875]}, {\"kind\": \"rectangle\", \"coordinates\": [234.47999572753906, 95.44000244140625, 314.6400146484375, 95.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [314.6400146484375, 73.69171142578125, 315.1200256347656, 95.90899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.1199951171875, 95.44000244140625, 395.1600036621094, 95.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 75.87451171875, 395.6409912109375, 115.781494140625]}, {\"kind\": \"rectangle\", \"coordinates\": [395.1600036621094, 100.44000244140625, 395.6409912109375, 100.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.6849365234375, 116.008544921875, 455.5067138671875, 116.380615234375]}, {\"kind\": \"rectangle\", \"coordinates\": [133.563232421875, 138.0068359375, 572.038818359375, 162.03338623046875]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 138.03997802734375, 18.200000762939453, 138.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.786148071289062, 137.4510498046875, 572.44677734375, 137.9310302734375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 138.03997802734375, 572.5199584960938, 138.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 138.471435546875, 18.200000762939453, 222.825927734375]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 137.5478515625, 133.68099975585938, 160.57562255859375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0388793945312, 137.8631591796875, 572.5188598632812, 158.15673828125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.3270568847656, 162.721923828125, 572.1782836914062, 182.03179931640625]}, {\"kind\": \"rectangle\", \"coordinates\": [459.0773010253906, 167.4407958984375, 567.0103149414062, 180.8424072265625]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 162.659912109375, 285.1199951171875, 181.11907958984375]}, {\"kind\": \"rectangle\", \"coordinates\": [226.9199981689453, 166.39996337890625, 279.9599914550781, 177.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [133.35000610351562, 162.16094970703125, 221.2701873779297, 162.64093017578125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 162.15997314453125, 221.75999450683594, 162.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [219.5208740234375, 162.16094970703125, 572.314697265625, 162.64093017578125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 162.15997314453125, 285.6000061035156, 162.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [286.12646484375, 162.16693115234375, 571.8145751953125, 162.6468505859375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 158.15997314453125, 572.5199584960938, 158.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 158.6400146484375, 18.200000762939453, 175.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 158.7982177734375, 133.68099975585938, 186.625]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 162.59234619140625, 221.75999450683594, 180.664794921875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 162.43243408203125, 285.6000061035156, 180.66375732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [456.79998779296875, 162.404296875, 457.2799987792969, 182.60546875]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 158.806640625, 572.5199584960938, 187.206787109375]}, {\"kind\": \"rectangle\", \"coordinates\": [457.10540771484375, 182.17822265625, 572.1722412109375, 206.8955078125]}, {\"kind\": \"rectangle\", \"coordinates\": [461.6903076171875, 187.91998291015625, 567.0160522460938, 199.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [342.3599853515625, 183.15374755859375, 377.27996826171875, 202.16131591796875]}, {\"kind\": \"rectangle\", \"coordinates\": [347.3999938964844, 187.91998291015625, 372.1199951171875, 199.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 181.1402587890625, 285.1199951171875, 202.35174560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [226.9199981689453, 187.91998291015625, 279.9599914550781, 199.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [133.45849609375, 182.6802978515625, 221.26895141601562, 183.16131591796875]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 180.678955078125, 221.75999450683594, 181.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 182.678955078125, 285.1199951171875, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 180.678955078125, 285.6000061035156, 181.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 182.678955078125, 341.760009765625, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [341.760009765625, 182.678955078125, 342.2409973144531, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [342.239990234375, 182.678955078125, 377.2799987792969, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [377.2799987792969, 182.6751708984375, 377.760009765625, 183.15625]}, {\"kind\": \"rectangle\", \"coordinates\": [377.78460693359375, 182.678955078125, 455.8109130859375, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [449.2799987792969, 182.678955078125, 572.0399780273438, 183.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 181.678955078125, 572.5199584960938, 182.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 176.1600341796875, 18.200000762939453, 199.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 182.1600341796875, 133.68099975585938, 205.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 180.1485595703125, 221.75999450683594, 202.1253662109375]}, {\"kind\": \"rectangle\", \"coordinates\": [341.760009765625, 182.996337890625, 342.2409973144531, 202.53509521484375]}, {\"kind\": \"rectangle\", \"coordinates\": [377.2799987792969, 182.83209228515625, 377.760009765625, 202.45245361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 182.1600341796875, 572.5199584960938, 205.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.1090087890625, 205.67999267578125, 572.1758422851562, 222.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.77252197265625, 208.43994140625, 567.0073852539062, 219.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [133.5970458984375, 202.20001220703125, 305.00189208984375, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 202.20001220703125, 221.75999450683594, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.92138671875, 202.20001220703125, 285.11993408203125, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 202.20001220703125, 285.6000061035156, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 202.20001220703125, 341.760009765625, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [341.7601623535156, 202.19921875, 342.24114990234375, 202.67919921875]}, {\"kind\": \"rectangle\", \"coordinates\": [342.239990234375, 202.20001220703125, 377.2799987792969, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [377.2799987792969, 202.20001220703125, 377.760009765625, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [377.760009765625, 202.20001220703125, 448.801025390625, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [446.49267578125, 202.20001220703125, 572.0343017578125, 202.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 205.20001220703125, 572.5199584960938, 205.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 199.67999267578125, 18.200000762939453, 216.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 205.67999267578125, 133.68099975585938, 222.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [456.79998779296875, 181.2900390625, 457.2799987792969, 223.3529052734375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 205.70892333984375, 572.5199584960938, 224.7210693359375]}, {\"kind\": \"rectangle\", \"coordinates\": [133.23818969726562, 223.23388671875, 220.43638610839844, 242.77069091796875]}, {\"kind\": \"rectangle\", \"coordinates\": [141.73245239257812, 225.9599609375, 220.44078063964844, 237.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [133.50914001464844, 222.718994140625, 285.11334228515625, 223.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.14837646484375, 222.718994140625, 448.7024230957031, 223.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [442.0836486816406, 222.718994140625, 572.0253295898438, 223.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 222.718994140625, 572.5199584960938, 223.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 217.79931640625, 18.200000762939453, 275.696044921875]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 223.2264404296875, 133.68099975585938, 242.069091796875]}, {\"kind\": \"rectangle\", \"coordinates\": [220.01608276367188, 223.24658203125, 220.56527709960938, 243.38018798828125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 223.80029296875, 572.5199584960938, 281.90869140625]}, {\"kind\": \"rectangle\", \"coordinates\": [457.10540771484375, 243.72576904296875, 572.1722412109375, 261.03790283203125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.77252197265625, 246.51629638671875, 567.0073852539062, 258.03631591796875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.56390380859375, 243.755859375, 333.6044616699219, 263.1021728515625]}, {\"kind\": \"rectangle\", \"coordinates\": [327.3536376953125, 243.0, 328.2305603027344, 254.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [133.4613037109375, 243.239990234375, 287.7427673339844, 243.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.64764404296875, 243.239990234375, 352.50299072265625, 243.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [342.239990234375, 243.239990234375, 448.79998779296875, 243.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [443.3900146484375, 243.239990234375, 572.0279541015625, 243.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 240.239990234375, 572.5199584960938, 240.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 234.719970703125, 18.200000762939453, 251.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 240.78265380859375, 133.68099975585938, 261.94140625]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 243.7802734375, 285.6000061035156, 264.780517578125]}, {\"kind\": \"rectangle\", \"coordinates\": [332.760009765625, 243.73956298828125, 333.2409973144531, 261.7733154296875]}, {\"kind\": \"rectangle\", \"coordinates\": [456.79998779296875, 243.78497314453125, 457.2799987792969, 265.10302734375]}, {\"kind\": \"rectangle\", \"coordinates\": [457.1054992675781, 260.83038330078125, 572.1705322265625, 282.444091796875]}, {\"kind\": \"rectangle\", \"coordinates\": [457.118408203125, 261.2415771484375, 567.0059204101562, 282.158203125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.60003662109375, 262.2845458984375, 377.280029296875, 282.25048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 265.09539794921875, 372.1199951171875, 280.84625244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [133.5656280517578, 261.63897705078125, 285.115478515625, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 261.63897705078125, 285.6000061035156, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 261.63897705078125, 341.760009765625, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [330.2264404296875, 261.63897705078125, 377.19488525390625, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [377.2799987792969, 261.63897705078125, 377.760009765625, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [377.787353515625, 261.63897705078125, 456.59521484375, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [443.82305908203125, 261.63897705078125, 572.0264892578125, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 261.63897705078125, 572.5199584960938, 262.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 252.1199951171875, 18.200000762939453, 269.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 203.570068359375, 133.68099975585938, 281.943115234375]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 262.15875244140625, 285.6000061035156, 282.623291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [377.2799987792969, 262.02581787109375, 377.760009765625, 283.32525634765625]}, {\"kind\": \"rectangle\", \"coordinates\": [456.79998779296875, 252.436279296875, 457.2799987792969, 282.32171630859375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 241.125, 572.5199584960938, 280.3380126953125]}, {\"kind\": \"rectangle\", \"coordinates\": [523.1834716796875, 282.66912841796875, 572.0858154296875, 301.46966552734375]}, {\"kind\": \"rectangle\", \"coordinates\": [389.326171875, 284.7171936035156, 414.350830078125, 298.70623779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [363.9955139160156, 282.6756591796875, 414.1446228027344, 302.30450439453125]}, {\"kind\": \"rectangle\", \"coordinates\": [229.3056640625, 282.6595458984375, 256.5093994140625, 301.46734619140625]}, {\"kind\": \"rectangle\", \"coordinates\": [133.6901092529297, 282.15997314453125, 225.33193969726562, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 282.15997314453125, 285.1199951171875, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 279.15997314453125, 285.6000061035156, 279.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 282.15997314453125, 341.760009765625, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [337.7000732421875, 282.15997314453125, 377.24786376953125, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [377.2799987792969, 279.15997314453125, 377.760009765625, 279.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [377.787353515625, 282.15997314453125, 456.59521484375, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [455.56744384765625, 282.15997314453125, 510.3824462890625, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [506.4499206542969, 282.15997314453125, 572.0220947265625, 282.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 279.15997314453125, 572.5199584960938, 279.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 269.67291259765625, 18.200000762939453, 289.0250244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [133.1999969482422, 277.750732421875, 133.68099975585938, 302.5313720703125]}, {\"kind\": \"rectangle\", \"coordinates\": [229.27999877929688, 282.66485595703125, 229.75999450683594, 301.4693603515625]}, {\"kind\": \"rectangle\", \"coordinates\": [256.1199951171875, 282.434326171875, 256.6000061035156, 304.4215087890625]}, {\"kind\": \"rectangle\", \"coordinates\": [363.760009765625, 282.71441650390625, 364.2409973144531, 301.84759521484375]}, {\"kind\": \"rectangle\", \"coordinates\": [414.28411865234375, 282.5263671875, 414.76416015625, 302.11590576171875]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3599853515625, 282.12310791015625, 523.8399658203125, 301.67828369140625]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 279.63897705078125, 572.5199584960938, 296.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [20.324722290039062, 307.5072937011719, 572.1619262695312, 315.332275390625]}, {\"kind\": \"rectangle\", \"coordinates\": [17.926347732543945, 301.5667724609375, 571.8255615234375, 323.31182861328125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 286.67999267578125, 18.200000762939453, 287.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.3599853515625, 296.67999267578125, 510.8399963378906, 297.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [18.1884765625, 301.67779541015625, 571.94775390625, 302.1591796875]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 296.67999267578125, 572.5199584960938, 297.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 287.6239013671875, 18.200000762939453, 336.3746337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 290.5965576171875, 572.5199584960938, 337.389404296875]}, {\"kind\": \"rectangle\", \"coordinates\": [523.8321533203125, 323.67999267578125, 572.0928344726562, 340.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.8000030517578, 323.67999267578125, 285.1199951171875, 340.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [141.83999633789062, 326.43994140625, 279.9599914550781, 337.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 323.198974609375, 18.200000762939453, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.92040252685547, 323.198974609375, 136.82359313964844, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 323.198974609375, 136.68099975585938, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 323.198974609375, 285.1199951171875, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 323.198974609375, 285.6000061035156, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.60595703125, 323.198974609375, 515.74462890625, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8402099609375, 323.1983642578125, 572.0401611328125, 323.67938232421875]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 323.198974609375, 572.5199584960938, 323.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 323.67999267578125, 18.200000762939453, 340.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 323.67999267578125, 136.68099975585938, 340.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 323.67999267578125, 285.6000061035156, 340.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3599853515625, 323.61224365234375, 523.8399658203125, 341.70452880859375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 323.67999267578125, 572.5199584960938, 340.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1600036621094, 341.20001220703125, 572.0400390625, 358.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [418.32000732421875, 343.9599609375, 567.0, 355.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 340.72003173828125, 18.200000762939453, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.92040252685547, 340.72003173828125, 136.82359313964844, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 340.72003173828125, 136.68099975585938, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 340.72003173828125, 285.1199951171875, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 340.72003173828125, 285.6000061035156, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 340.72003173828125, 412.67999267578125, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 340.72003173828125, 413.1609802246094, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [413.17156982421875, 340.72003173828125, 514.866943359375, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 340.72003173828125, 572.0399780273438, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 340.72003173828125, 572.5199584960938, 341.20001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 341.198974609375, 18.200000762939453, 358.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 341.198974609375, 413.1609802246094, 358.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 341.198974609375, 572.5199584960938, 358.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3087768554688, 358.719970703125, 572.0868530273438, 375.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 358.719970703125, 285.1199951171875, 375.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [184.44000244140625, 361.47998046875, 279.9599914550781, 372.9999694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 358.2399597167969, 18.200000762939453, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [18.573078155517578, 358.2399597167969, 178.8036651611328, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 358.2399597167969, 179.27999877929688, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 358.2399597167969, 285.1199951171875, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 358.2399597167969, 285.6000061035156, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 358.2399597167969, 412.67999267578125, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 358.2399597167969, 413.1609802246094, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1810607910156, 358.2399597167969, 518.5665283203125, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 358.2399597167969, 572.0399780273438, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 358.2399597167969, 572.5199584960938, 358.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 358.9051513671875, 18.200000762939453, 388.36444091796875]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 358.719970703125, 179.27999877929688, 375.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 358.719970703125, 285.6000061035156, 375.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3599853515625, 358.719970703125, 523.8399658203125, 375.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 358.719970703125, 572.5199584960938, 375.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [523.887451171875, 376.2399597167969, 572.0930786132812, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [530.0473022460938, 379.0, 567.0685424804688, 390.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [390.26934814453125, 376.2408447265625, 412.7689208984375, 393.00494384765625]}, {\"kind\": \"rectangle\", \"coordinates\": [393.3179931640625, 379.0, 408.61456298828125, 390.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [402.6000061035156, 378.5199890136719, 404.760009765625, 390.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 376.2399597167969, 285.1199951171875, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [226.9199981689453, 379.0, 279.9599914550781, 390.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [136.8000030517578, 376.2399597167969, 178.8000030517578, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [141.83999633789062, 379.0, 173.63999938964844, 390.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [17.92040252685547, 375.6399841308594, 136.82359313964844, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 375.6399841308594, 136.68099975585938, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 375.6399841308594, 178.79998779296875, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 375.6399841308594, 179.27999877929688, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 375.6399841308594, 221.27999877929688, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 375.6399841308594, 221.75999450683594, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 375.6399841308594, 285.1199951171875, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 375.6399841308594, 285.6000061035156, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 375.6399841308594, 377.2799987792969, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [361.3481140136719, 375.6399841308594, 412.5633239746094, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 375.6399841308594, 413.1609802246094, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1710205078125, 375.6399841308594, 514.6484375, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 375.6399841308594, 572.0399780273438, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 375.6399841308594, 572.5199584960938, 376.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 376.39141845703125, 18.200000762939453, 412.007080078125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 376.11895751953125, 136.68099975585938, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 376.11895751953125, 179.27999877929688, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 376.11895751953125, 221.75999450683594, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 376.11895751953125, 285.6000061035156, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [389.2799987792969, 375.84210205078125, 389.760009765625, 410.7601318359375]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3599853515625, 376.11895751953125, 523.8399658203125, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 376.11895751953125, 572.5199584960938, 393.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3572998046875, 393.9199523925781, 571.877685546875, 410.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [390.2646179199219, 394.0122985839844, 412.2106018066406, 410.2897033691406]}, {\"kind\": \"rectangle\", \"coordinates\": [319.4714660644531, 393.30694580078125, 346.7528076171875, 410.6727600097656]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 393.6399841308594, 221.27999877929688, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [184.44000244140625, 396.3999938964844, 216.1199951171875, 407.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [189.9600067138672, 395.91998291015625, 209.6400146484375, 407.79998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [101.4000015258789, 393.6399841308594, 136.1999969482422, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [106.44000244140625, 396.3999938964844, 131.04000854492188, 407.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 393.15997314453125, 18.200000762939453, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [18.24451446533203, 393.1532287597656, 100.80619812011719, 393.6376953125]}, {\"kind\": \"rectangle\", \"coordinates\": [100.80000305175781, 393.15997314453125, 101.2800064086914, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [101.27999877929688, 393.15997314453125, 136.1999969482422, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 393.15997314453125, 136.68099975585938, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 393.15997314453125, 178.79998779296875, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 393.15997314453125, 179.27999877929688, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 393.15997314453125, 221.27999877929688, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 393.15997314453125, 221.75999450683594, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 393.15997314453125, 285.1199951171875, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 393.15997314453125, 285.6000061035156, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 393.15997314453125, 341.760009765625, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [337.6169738769531, 393.15997314453125, 380.96142578125, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [377.760009765625, 393.15997314453125, 412.67999267578125, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 393.15997314453125, 413.1609802246094, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1600036621094, 393.15997314453125, 448.79998779296875, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [446.4742431640625, 393.15997314453125, 571.5653686523438, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 393.15997314453125, 572.5199584960938, 393.6399841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [100.80000305175781, 393.6399841308594, 101.2800064086914, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 393.6399841308594, 136.68099975585938, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 393.6399841308594, 179.27999877929688, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 393.6399841308594, 221.75999450683594, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [346.1199951171875, 393.6399841308594, 346.6000061035156, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [318.760009765625, 393.6399841308594, 319.2409973144531, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [523.3599853515625, 393.6399841308594, 523.8399658203125, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 393.6399841308594, 572.5199584960938, 410.67999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [18.570619583129883, 410.6789855957031, 100.80699920654297, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [100.80000305175781, 410.6789855957031, 101.2800064086914, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [101.27999877929688, 410.6789855957031, 136.1999969482422, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 410.6789855957031, 136.68099975585938, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 410.6789855957031, 178.79998779296875, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 410.6789855957031, 179.27999877929688, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 410.6789855957031, 221.27999877929688, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.27999877929688, 410.6789855957031, 221.75999450683594, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [221.75999450683594, 410.6789855957031, 285.1199951171875, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [264.8894958496094, 410.6789855957031, 301.6085510253906, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [301.9200134277344, 410.6789855957031, 302.4000244140625, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [302.3999938964844, 410.6789855957031, 341.760009765625, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [332.35760498046875, 410.6789855957031, 412.64404296875, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [412.209716796875, 410.6789855957031, 454.9362487792969, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [449.3160400390625, 410.6789855957031, 519.2053833007812, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 410.6789855957031, 572.0399780273438, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 410.6789855957031, 572.5199584960938, 411.15997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 411.15997314453125, 18.200000762939453, 637.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [301.9200134277344, 411.15997314453125, 302.4000244140625, 637.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 411.15997314453125, 572.5199584960938, 637.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [18.245391845703125, 638.0799560546875, 572.1609497070312, 658.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [21.360000610351562, 638.0799560546875, 567.0, 658.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 637.5999755859375, 18.200000762939453, 638.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [18.24651336669922, 637.5999755859375, 301.92181396484375, 638.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [301.9200134277344, 637.5999755859375, 302.4000244140625, 638.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [302.3999938964844, 637.5999755859375, 572.0400390625, 638.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 637.5999755859375, 572.5199584960938, 638.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 638.0799560546875, 18.200000762939453, 658.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 638.0799560546875, 572.5199584960938, 658.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 659.3199462890625, 572.0399780273438, 676.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [516.0, 661.47998046875, 567.0, 674.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [136.8000030517578, 659.3199462890625, 178.8000030517578, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [141.83999633789062, 663.8800048828125, 173.63999938964844, 676.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [141.83999633789062, 676.5999755859375, 173.63999938964844, 689.199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 658.8399658203125, 18.200000762939453, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [18.24588394165039, 658.8399658203125, 136.2042694091797, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 658.8399658203125, 136.68099975585938, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 658.8399658203125, 178.79998779296875, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 658.8399658203125, 179.27999877929688, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 658.8399658203125, 510.3599853515625, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [510.3599853515625, 658.8399658203125, 510.8399963378906, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 658.8399658203125, 572.0399780273438, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 658.8399658203125, 572.5199584960938, 659.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 659.3199462890625, 18.200000762939453, 676.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 659.3199462890625, 136.68099975585938, 676.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 659.3199462890625, 179.27999877929688, 676.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [510.3599853515625, 659.3199462890625, 510.8399963378906, 676.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 659.3199462890625, 572.5199584960938, 676.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1600036621094, 676.8399658203125, 572.0400390625, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [418.32000732421875, 679.0, 567.0, 691.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 676.3590087890625, 18.200000762939453, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 676.3590087890625, 136.68099975585938, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 676.3590087890625, 179.27999877929688, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 676.3590087890625, 412.67999267578125, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 676.3590087890625, 413.1609802246094, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1600036621094, 676.3590087890625, 510.3599853515625, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.3599853515625, 676.3590087890625, 510.8399963378906, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [510.8399963378906, 676.3590087890625, 572.0399780273438, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 676.3590087890625, 572.5199584960938, 676.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 676.8399658203125, 18.200000762939453, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 676.8399658203125, 136.68099975585938, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 676.8399658203125, 179.27999877929688, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 676.8399658203125, 413.1609802246094, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 676.8399658203125, 572.5199584960938, 693.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 694.35986328125, 572.0400390625, 829.9598388671875]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 705.1599731445312, 567.0, 717.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 717.8800048828125, 567.0, 730.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 730.47998046875, 567.0, 743.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 743.0799560546875, 567.0, 755.7999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 755.7999877929688, 567.0, 768.3999633789062]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 768.3999633789062, 567.0, 781.1199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 781.1199951171875, 567.0, 793.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 793.719970703125, 567.0, 806.3200073242188]}, {\"kind\": \"rectangle\", \"coordinates\": [290.760009765625, 806.3200073242188, 567.0, 819.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [16.200000762939453, 694.3599853515625, 285.1200256347656, 829.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [21.360000610351562, 694.3599853515625, 279.96099853515625, 706.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [21.360000610351562, 706.9599609375, 279.96002197265625, 719.5599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 693.760009765625, 18.200000762939453, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [18.211894989013672, 693.760009765625, 137.20114135742188, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [136.1999969482422, 693.760009765625, 136.68099975585938, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [136.67999267578125, 693.760009765625, 178.79998779296875, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [178.8000030517578, 693.760009765625, 179.27999877929688, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [179.27999877929688, 693.760009765625, 285.1199951171875, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 693.760009765625, 285.6000061035156, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 693.760009765625, 412.67999267578125, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [412.67999267578125, 693.760009765625, 413.1609802246094, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [413.1600036621094, 693.760009765625, 572.0400390625, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 693.760009765625, 572.5199584960938, 694.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 694.239990234375, 18.200000762939453, 829.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 829.9599609375, 18.200000762939453, 830.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [17.720001220703125, 829.9599609375, 18.200000762939453, 830.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [18.138608932495117, 829.9599609375, 285.121826171875, 830.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 694.239990234375, 285.6000061035156, 829.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 829.9599609375, 285.6000061035156, 830.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [285.6000061035156, 829.960205078125, 572.0400390625, 830.4402465820312]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 694.2401733398438, 572.5199584960938, 829.9601440429688]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 829.9599609375, 572.5199584960938, 830.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [572.0399780273438, 829.9599609375, 572.5199584960938, 830.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [285.1199951171875, 176.6063232421875, 285.6000061035156, 202.20587158203125]}, {\"kind\": \"rectangle\", \"coordinates\": [275.0, 48.37884521484375, 275.47998046875, 74.19232177734375]}, {\"kind\": \"rectangle\", \"coordinates\": [412.2799987792969, 375.62640380859375, 412.760009765625, 410.7584228515625]}, {\"kind\": \"rectangle\", \"coordinates\": [152.41900634765625, 4.54595947265625, 456.2383117675781, 24.54595947265625]}, {\"kind\": \"rectangle\", \"coordinates\": [179.91400146484375, 659.657958984375, 510.14300537109375, 675.7869873046875]}, {\"kind\": \"rectangle\", \"coordinates\": [179.7100067138672, 677.4619750976562, 411.6289978027344, 693.323974609375]}]}"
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
  "status": "infrastructure_error",
  "session_number": 1,
  "error": {
    "category": "request_size_limit",
    "http_status": null,
    "provider_code": null
  },
  "elapsed_seconds": 0.0028526979986054357
}
```

## Recorded episode outcome

```json
{
  "termination": "infrastructure_error",
  "usage": {
    "tool_calls": 14,
    "agent_steps": 21,
    "user_turns": 1,
    "input_tokens": null,
    "output_tokens": null,
    "total_tokens": null,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 15,
    "cost_basis": "not_verified",
    "usage_coverage": "partial_or_unknown",
    "observed_usage": {
      "input_tokens": 1560318,
      "output_tokens": 12650,
      "total_tokens": 1572968
    },
    "bedrock_usage": {
      "uncached_input_tokens": null,
      "cache_read_input_tokens": null,
      "cache_write_input_tokens": null,
      "output_tokens": null
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 18,
      "cache_read_input_tokens": 1349973,
      "cache_write_input_tokens": 210327,
      "output_tokens": 12650
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/application.pdf](artifacts/bundle/revision-1/application.pdf) — 4908022 bytes; SHA-256 `e0462ac529aa4ca34fd4a6d0304861958ca8de6f36397a338b06c745a6b0739f`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 6307 bytes; SHA-256 `67b92ee46ea0befbc084e0b2496a4e336983dfdce35494141abdf778185d350f`.

- [bundle/revision-2/application.pdf](artifacts/bundle/revision-2/application.pdf) — 4907833 bytes; SHA-256 `c344afb58832b85f158d9ad1c7d184585740290cb946475ed473bd0fe6028a14`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 6146 bytes; SHA-256 `2f1b7d750bbae2bc68c777d8c4a0b570ebf204265c2c40ad0fbe678a2d76a440`.
