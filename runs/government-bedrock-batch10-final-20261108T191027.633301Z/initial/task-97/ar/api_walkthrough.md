# Exact Bedrock Converse walkthrough — GOV-TA-QA-013-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-QA-013-ar",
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
    "tools_sha256": "9b9d1e78797f317d8912b9c52c817621de9c06653ca12dacf1f768cf472fb87e",
    "error_messages_sha256": "65686fa698c80f836227b4c394177a2b4602074ae3136d349a7e7df853175afc",
    "conditions_sha256": "f3eef7c85d1e741c6ccaaff389d09c10c0a0b7de589ffad3a145c3bdeca402b8",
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
        "description": "افحص أبعاد الصفحة وكل حقول PDF وخياراتها وقيمها ونصوصها وإحداثياتها وخطوط الجدول. لا توجد خريطة إجابة؛ اختر الحقول والمواضع بنفسك. يعرض الملف المحفوظ فعلياً عند اختيار workspace. تتضمن خيارات مربعات الاختيار قيمتها الأصلية للتأشير وقيمة Off للإلغاء. يعيد جميع النصوص والحقول الأصلية للصفحة ونافذة من مقاطع الرسم بترتيبها الأصلي، مع ruling_count وnext_ruling_start؛ استخدم ruling_start لاستكمالها. لا تختار النافذة حقول الإجابة.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"عدد الصفحات.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"الصفحة الحالية.\"},\"content\":{\"type\":\"string\",\"description\":\"الحقول والنصوص والهندسة كاملة بنص JSON.\"}},\"required\":[\"page_count\",\"page\",\"content\"],\"additionalProperties\":false,\"description\":\"فحص الملف الفعلي؛ ليس حكماً بالصحة.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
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
              },
              "ruling_start": {
                "type": "integer",
                "minimum": 0,
                "description": "فهرس أول مقطع رسم، بدءاً من الصفر؛ الافتراضي 0."
              },
              "max_rulings": {
                "type": "integer",
                "minimum": 1,
                "maximum": 300,
                "description": "عدد مقاطع الرسم في النافذة، الافتراضي 100. جميع المقاطع متاحة بالتصفح."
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
        "name": "calculate",
        "description": "احسب تعبيراً عشرياً محدوداً بالأرقام و+ و- و* و/ والأقواس. التقريب الاختياري round_places من 0 إلى 6 بطريقة النصف لأعلى. لا متغيرات أو شيفرة أو شبكة أو تفسير مالي. الناتج نص عشري.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"content\":{\"type\":\"string\",\"description\":\"ملاحظة كاملة بترميز JSON.\"}},\"required\":[\"content\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "expression": {
                "type": "string"
              },
              "round_places": {
                "type": "integer",
                "minimum": 0,
                "maximum": 6
              }
            },
            "required": [
              "expression"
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
        "text": "اقرأ facts.json كاملاً ثم جهّز application.pdf من أصل طلب تغيير رأس المال لجميع حقول مقدم الطلب المنطبقة، مع تنبيه خيالي وترك التوقيع فارغاً. أرفق مسودة خطاب المدير letter.md، وجدول partners.csv بأعمدة partner,current_shares,proposed_shares,proposed_capital_qar,percent (المعرفان noura وahmad، أرقام عشرية)، وcapital.json بمفاتيح direction نص increase أو decrease، current_capital_qar وproposed_capital_qar وdifference_qar وnominal_share_value_qar وtotal_shares أرقام؛ partners كائن بمفتاحي noura وahmad، ولكل منهما shares وcapital_qar وpercent أرقام. احسب الفارق المقترح ناقص الحالي، وحافظ على نسب الملكية وقيمة الحصة. اشرح في review.md اتساق الملفات ومتطلبات الإثبات مع استشهادات، وضمّن استشهاداً في خطاب المدير أيضاً. لا تكتب الأرقام في أماكن غير مخصصة في النموذج ولا تنشئ وثيقة شريك أو تقرير مدقق. بعد أي تغيير في الطلب حدّث الحزمة كاملة، افحص PDF واقرأ الحسابات المحفوظة وأعطني المسارات؛ لا توقيع أو تقديم."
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
    "input_tokens": 16064,
    "output_tokens": 30,
    "total_tokens": 16094,
    "provider_total_tokens": 16094,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 16061
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5971215099998517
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
            "toolUseId": "tooluse_qm6KlNsuo1XAyuM54bUNcx",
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
        "inputTokens": 16061,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 16061,
    "cacheWriteInputTokens": 16061,
    "inputTokens": 3,
    "outputTokens": 30,
    "serverToolUsage": {},
    "totalTokens": 16094
  },
  "metrics": {
    "latencyMs": 1088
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
          "toolUseId": "tooluse_qm6KlNsuo1XAyuM54bUNcx",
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
          "toolUseId": "tooluse_qm6KlNsuo1XAyuM54bUNcx",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"files\": [{\"file_id\": \"facts\", \"filename\": \"facts.json\", \"format\": \"json\", \"bytes\": 745, \"sha256\": \"0c9b7432fecdf07325c7dbe491674638ebcb0eb20ef8fdab64dfc7da0b166f9d\", \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\"}]}"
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
    "input_tokens": 16324,
    "output_tokens": 48,
    "total_tokens": 16372,
    "provider_total_tokens": 16372,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16061,
    "cache_write_input_tokens": 262
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3256139660006738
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
            "toolUseId": "tooluse_VXUUiUaV35Rrx45le8ZUKm",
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
    "cacheReadInputTokenCount": 16061,
    "cacheReadInputTokens": 16061,
    "cacheWriteInputTokenCount": 262,
    "cacheWriteInputTokens": 262,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 16372
  },
  "metrics": {
    "latencyMs": 834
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
          "toolUseId": "tooluse_VXUUiUaV35Rrx45le8ZUKm",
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
          "toolUseId": "tooluse_VXUUiUaV35Rrx45le8ZUKm",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"file_id\": \"facts\", \"filename\": \"facts.json\", \"sha256\": \"0c9b7432fecdf07325c7dbe491674638ebcb0eb20ef8fdab64dfc7da0b166f9d\", \"page\": 1, \"page_count\": 1, \"line_count\": 25, \"start_line\": 1, \"end_line\": 25, \"lines\": [{\"line\": 1, \"text\": \"{\"}, {\"line\": 2, \"text\": \"  \\\"fictional\\\": true,\"}, {\"line\": 3, \"text\": \"  \\\"company\\\": {\"}, {\"line\": 4, \"text\": \"    \\\"name\\\": \\\"شركة السهل للتجارة\\\",\"}, {\"line\": 5, \"text\": \"    \\\"commercial_registration\\\": \\\"0097102\\\",\"}, {\"line\": 6, \"text\": \"    \\\"type\\\": \\\"شركة ذات مسؤولية محدودة\\\",\"}, {\"line\": 7, \"text\": \"    \\\"manager\\\": \\\"نورة علي\\\",\"}, {\"line\": 8, \"text\": \"    \\\"manager_qid\\\": \\\"29000110011\\\"\"}, {\"line\": 9, \"text\": \"  },\"}, {\"line\": 10, \"text\": \"  \\\"date\\\": \\\"2026-11-08\\\",\"}, {\"line\": 11, \"text\": \"  \\\"current_capital_qar\\\": 200000,\"}, {\"line\": 12, \"text\": \"  \\\"requested_capital_qar\\\": 300000,\"}, {\"line\": 13, \"text\": \"  \\\"partners\\\": [\"}, {\"line\": 14, \"text\": \"    {\"}, {\"line\": 15, \"text\": \"      \\\"name\\\": \\\"نورة علي\\\",\"}, {\"line\": 16, \"text\": \"      \\\"shares\\\": 1200\"}, {\"line\": 17, \"text\": \"    },\"}, {\"line\": 18, \"text\": \"    {\"}, {\"line\": 19, \"text\": \"      \\\"name\\\": \\\"أحمد سالم\\\",\"}, {\"line\": 20, \"text\": \"      \\\"shares\\\": 800\"}, {\"line\": 21, \"text\": \"    }\"}, {\"line\": 22, \"text\": \"  ],\"}, {\"line\": 23, \"text\": \"  \\\"nominal_share_value_qar\\\": 100,\"}, {\"line\": 24, \"text\": \"  \\\"instruction\\\": \\\"زيادة متناسبة تحفظ نسب الشريكين؛ لا مرفقات أصلية ولا توقيع مدير أو شركاء. الشركة ليست ذات مالك واحد.\\\"\"}, {\"line\": 25, \"text\": \"}\"}]}"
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
    "input_tokens": 17264,
    "output_tokens": 27,
    "total_tokens": 17291,
    "provider_total_tokens": 17291,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16323,
    "cache_write_input_tokens": 940
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.115072168999177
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
            "toolUseId": "tooluse_rT11PLqPldUIIVqPg6wcKy",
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
        "inputTokens": 940,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16323,
    "cacheReadInputTokens": 16323,
    "cacheWriteInputTokenCount": 940,
    "cacheWriteInputTokens": 940,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 17291
  },
  "metrics": {
    "latencyMs": 816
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
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_rT11PLqPldUIIVqPg6wcKy",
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
          "toolUseId": "tooluse_rT11PLqPldUIIVqPg6wcKy",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "QA-CAPITAL-CHANGE-FORM",
                    "title": "طلب الموافقة على رفع أو تخفيض رأس مال الشركات",
                    "url": "https://www.moci.gov.qa/sites/default/files/2026-05/%D8%B7%D9%84%D8%A8-%D8%A7%D9%84%D9%85%D9%88%D8%A7%D9%81%D9%82%D8%A9-%D8%B9%D9%84%D9%89-%D8%B1%D9%81%D8%B9-%D8%AA%D8%AE%D9%81%D9%8A%D8%B6-%D8%B1%D8%A7%D9%94%D8%B3-%D9%85%D8%A7%D9%84-%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%AA.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-08T17:06:25.792132+00:00",
                    "sha256": "1b2620a04808dd59c7519f0b09eca82b970639ca2f85969cb489078d81927407",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      38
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
  "number": 4,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 17697,
    "output_tokens": 88,
    "total_tokens": 17785,
    "provider_total_tokens": 17785,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17263,
    "cache_write_input_tokens": 433
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.068656085000839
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
              "identifier": "QA-CAPITAL-CHANGE-FORM",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_MO2iW9LydEwlPVYN3wGSo9",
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
        "inputTokens": 433,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17263,
    "cacheReadInputTokens": 17263,
    "cacheWriteInputTokenCount": 433,
    "cacheWriteInputTokens": 433,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 17785
  },
  "metrics": {
    "latencyMs": 1251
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
            "location": "source",
            "identifier": "QA-CAPITAL-CHANGE-FORM",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_MO2iW9LydEwlPVYN3wGSo9",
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
          "toolUseId": "tooluse_MO2iW9LydEwlPVYN3wGSo9",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.280029296875, \"height\": 841.8900146484375, \"widgets\": [{\"key\": \"1:1\", \"name\": \"3\", \"type\": \"Text\", \"value\": \"\", \"rect\": [54.98210144042969, 274.218994140625, 489.3760070800781, 293.20098876953125], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:2\", \"name\": \"1\", \"type\": \"Text\", \"value\": \"\", \"rect\": [55.63650131225586, 295.81903076171875, 471.04998779296875, 314.801025390625], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:3\", \"name\": \"4\", \"type\": \"Text\", \"value\": \"\", \"rect\": [281.3559875488281, 682.552978515625, 468.1709899902344, 701.5339965820312], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:4\", \"name\": \"5\", \"type\": \"Text\", \"value\": \"\", \"rect\": [50.652000427246094, 683.02099609375, 218.3070068359375, 702.0020141601562], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:5\", \"name\": \"Date2_af_date\", \"type\": \"Text\", \"value\": \"\", \"rect\": [56.87409973144531, 713.0250244140625, 237.11599731445312, 735.9130249023438], \"max_length\": 0, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:6\", \"name\": \"Check Box1\", \"type\": \"CheckBox\", \"value\": \"\", \"rect\": [535.2589721679688, 353.8230285644531, 547.2020263671875, 366.47900390625], \"max_length\": 0, \"read_only\": false, \"choices\": [\"Off\", \"Yes\"], \"editable_choice\": false}, {\"key\": \"1:7\", \"name\": \"Check Box2\", \"type\": \"CheckBox\", \"value\": \"\", \"rect\": [535.2589721679688, 372.76702880859375, 547.2020263671875, 385.4230041503906], \"max_length\": 0, \"read_only\": false, \"choices\": [\"Off\", \"Yes\"], \"editable_choice\": false}, {\"key\": \"1:8\", \"name\": \"Check Box3\", \"type\": \"CheckBox\", \"value\": \"\", \"rect\": [535.5020141601562, 410.89801025390625, 547.4450073242188, 423.55401611328125], \"max_length\": 0, \"read_only\": false, \"choices\": [\"Off\", \"Yes\"], \"editable_choice\": false}, {\"key\": \"1:9\", \"name\": \"Check Box4\", \"type\": \"CheckBox\", \"value\": \"\", \"rect\": [535.5020141601562, 391.9540100097656, 547.4450073242188, 404.6100158691406], \"max_length\": 0, \"read_only\": false, \"choices\": [\"Off\", \"Yes\"], \"editable_choice\": false}], \"text_lines\": [{\"text\": \"(طلب الموافقة على رفع / تخفيض رأس مال الشركات )تضامن – توصية بسيطة – ذات مسؤولية محدودة\", \"rect\": [54.749000549316406, 120.12032318115234, 542.4181518554688, 137.85232543945312]}, {\"text\": \"2015 ( لسنة11) نرجـــو من سيادتكـــم الموافقة على الطلب المذكـور أع\\u0002ه وفقاً \\bحكــام قانون الشــركات التجاريـة رقم\", \"rect\": [49.57619857788086, 204.20245361328125, 548.4404296875, 228.50242614746094]}, {\"text\": \".2005 ( لسنــــة25) ، وقانـــــون السجـــــل التجــــــاري رقـــــم2021 ( لسنــــة8) والمعـــــــدل بالقانــــــــون رقـــــــم\", \"rect\": [49.780181884765625, 233.5184326171875, 548.4404296875, 249.50242614746094]}, {\"text\": \"اسم الشركة : ........................................................................................................................................................................................................................................\", \"rect\": [51.67618179321289, 280.29443359375, 548.4420166015625, 296.2784423828125]}, {\"text\": \"سجل تجاري رقم: ..............................................................................................................................................................................................................................\", \"rect\": [53.09218215942383, 301.87042236328125, 548.4408569335938, 317.85443115234375]}, {\"text\": \"نوع الشركة المطلوب تعديلها:\", \"rect\": [414.5802001953125, 328.9784240722656, 548.440185546875, 346.2464294433594]}, {\"text\": \"السيد / مدير إدارة شؤون الشركات          المحترم\", \"rect\": [331.22821044921875, 167.00244140625, 548.0682373046875, 184.27044677734375]}, {\"text\": \"تحية طيبة وبعد،\", \"rect\": [476.272216796875, 186.38241577148438, 548.0682373046875, 202.7504119873047]}, {\"text\": \"بيانات الشركة اتية:\", \"rect\": [456.460205078125, 259.2703857421875, 548.4401245117188, 276.53839111328125]}, {\"text\": \"مرفق المستندات اتية:\", \"rect\": [440.3802185058594, 435.53839111328125, 548.43896484375, 452.806396484375]}, {\"text\": \"إدارة شؤون الشركــات\", \"rect\": [28.0, 43.053504943847656, 138.8100128173828, 61.70150375366211]}, {\"text\": \"Companies Aﬀairs\", \"rect\": [28.0585994720459, 61.683006286621094, 138.86656188964844, 83.89796447753906]}, {\"text\": \"Department\", \"rect\": [28.0585994720459, 80.57906341552734, 102.22522735595703, 102.79402160644531]}, {\"text\": \".الشركة ذات المسؤولية المحدودة\", \"rect\": [386.6347961425781, 353.24603271484375, 529.8296508789062, 369.23004150390625]}, {\"text\": \"الشركة ذات المسؤولية المحدودة مالكها شخص واحد.\", \"rect\": [303.0907897949219, 372.2420349121094, 529.8296508789062, 388.2260437011719]}, {\"text\": \"شركة التضامن.\", \"rect\": [466.6748046875, 391.238037109375, 529.8319702148438, 407.2220458984375]}, {\"text\": \"شركة التوصية البسيطة.\", \"rect\": [429.75079345703125, 410.2340393066406, 529.8307495117188, 426.2180480957031]}, {\"text\": \".1\", \"rect\": [542.1907958984375, 460.29803466796875, 548.4428100585938, 476.28204345703125]}, {\"text\": \".كتاب الى إدارة شؤون الشركات برفع / تخفيض رأس المال الموقع من مدير الشركة\", \"rect\": [187.0867919921875, 460.29803466796875, 530.4403686523438, 476.28204345703125]}, {\"text\": \".2\", \"rect\": [540.2587890625, 479.2940368652344, 548.4427490234375, 495.2780456542969]}, {\"text\": \".صورة اثبات الشخصية للشخص المفوض\", \"rect\": [360.83477783203125, 479.2940368652344, 530.4439697265625, 495.2780456542969]}, {\"text\": \".3\", \"rect\": [540.1748046875, 498.2900390625, 548.4428100585938, 514.2740478515625]}, {\"text\": \".صورة من السجل التجاري ساري\", \"rect\": [397.5068054199219, 498.2900390625, 530.4452514648438, 514.2740478515625]}, {\"text\": \".4\", \"rect\": [540.246826171875, 517.2860107421875, 548.4428100585938, 533.27001953125]}, {\"text\": \".صورة من وثيقة التأسيس والعقد المصدق والموثق من وزارة العدل\", \"rect\": [250.350830078125, 517.2860107421875, 530.444091796875, 533.27001953125]}, {\"text\": \".5\", \"rect\": [540.1268310546875, 536.2820434570312, 548.4428100585938, 552.2660522460938]}, {\"text\": \".عقود التأسيس المعدلة\", \"rect\": [429.27081298828125, 536.2820434570312, 530.44287109375, 552.2660522460938]}, {\"text\": \".6\", \"rect\": [539.9708251953125, 555.278076171875, 548.4428100585938, 571.2620849609375]}, {\"text\": \".تعبئة نموذج السجل التجاري\", \"rect\": [409.2068176269531, 555.278076171875, 530.44287109375, 571.2620849609375]}, {\"text\": \".7\", \"rect\": [540.6188354492188, 574.2740478515625, 548.4428100585938, 590.258056640625]}, {\"text\": \".إقرار من الشركاء برفع / تخفيض رأس مال الشركة\", \"rect\": [321.5228271484375, 574.2740478515625, 530.442626953125, 590.258056640625]}, {\"text\": \".8\", \"rect\": [539.6348266601562, 593.27001953125, 548.4428100585938, 609.2540283203125]}, {\"text\": \".رأي مدقق الحسابات برفع رأس مال الشركة\", \"rect\": [347.5268249511719, 593.27001953125, 530.44287109375, 609.2540283203125]}, {\"text\": \".9\", \"rect\": [540.018798828125, 612.2660522460938, 548.4428100585938, 628.2500610351562]}, {\"text\": \".صورة من أخر ميزانية\", \"rect\": [440.86279296875, 612.2660522460938, 530.4426879882812, 628.2500610351562]}, {\"text\": \".10\", \"rect\": [535.8787841796875, 631.2620849609375, 548.4428100585938, 647.24609375]}, {\"text\": \".أي مستندات أخرى قد تطلبها اµدارة\", \"rect\": [380.07080078125, 631.2620849609375, 530.4415893554688, 647.24609375]}, {\"text\": \"إسم مقدم الطلب : .................................................................................................. رقم البطاقة : ..........................................................................................\", \"rect\": [48.31878662109375, 688.7060546875, 548.5958862304688, 704.6900634765625]}, {\"text\": \"التوقيع : ............................................................................................................................... التاريخ : ...................................................................................................\", \"rect\": [47.970787048339844, 719.4020385742188, 548.5982055664062, 735.3860473632812]}, {\"text\": \"*\", \"rect\": [543.30859375, 655.1552124023438, 548.5115966796875, 670.1592407226562]}, {\"text\": \"اقر بصحة المستندات والمتطلبات والبيانات الواردة أعه واتحمل المسئولية الكاملة عن مخالفــة احكــام القانـون المذكــور.\", \"rect\": [47.021575927734375, 655.1552124023438, 530.5145263671875, 670.1592407226562]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [0.0, 0.0, 595.281005859375, 841.8900146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [0.05299999937415123, 316.30401611328125, 595.281005859375, 841.8900146484375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 485.6002197265625, -423.0302734375, 485.19921875]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 503.3502197265625, 1074.3817138671875, 503.7502136230469]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 488.84332275390625, -423.0302734375, 488.4403381347656]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 506.5353088378906, 1074.3817138671875, 506.9383239746094]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 492.0873107910156, -423.0302734375, 491.6793212890625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 509.7193298339844, 1074.3817138671875, 510.1273193359375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 495.3304443359375, -423.0302734375, 494.9184265136719]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 512.9044189453125, 1074.3817138671875, 513.3154296875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 498.5726013183594, -423.0302734375, 498.1585998535156]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 516.089599609375, 1074.3817138671875, 516.5036010742188]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 501.8164978027344, -423.0302734375, 501.3974914550781]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 519.2734985351562, 1074.3817138671875, 519.6925048828125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 505.05975341796875, -423.0302734375, 504.6377258300781]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 522.458740234375, 1074.3817138671875, 522.8807373046875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 508.3018493652344, -423.0302734375, 507.8768615722656]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 525.6438598632812, 1074.3817138671875, 526.06884765625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 511.5458068847656, -423.0302734375, 511.1168212890625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 528.8278198242188, 1074.3817138671875, 529.2578125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 514.7891235351562, -423.0302734375, 514.3561401367188]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 532.0121459960938, 1074.3817138671875, 532.4451293945312]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 518.0322875976562, -423.0302734375, 517.5963134765625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 535.1973266601562, 1074.3817138671875, 535.63330078125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 521.2761840820312, -423.0302734375, 520.836181640625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 538.3812255859375, 1074.3817138671875, 538.8222045898438]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 524.5193481445312, -423.0302734375, 524.0753784179688]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 541.56640625, 1074.3817138671875, 542.0103759765625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 527.761474609375, -423.0302734375, 527.3145141601562]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 544.75146484375, 1074.3817138671875, 545.198486328125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 531.0045166015625, -423.0302734375, 530.5535278320312]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 547.9365234375, 1074.3817138671875, 548.3875122070312]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 534.2485961914062, -423.0302734375, 533.7936401367188]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 551.12060546875, 1074.3817138671875, 551.5756225585938]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 537.4907836914062, -423.0302734375, 537.0327758789062]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 554.3057861328125, 1074.3817138671875, 554.7637939453125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 540.73388671875, -423.0302734375, 540.2728881835938]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 557.4909057617188, 1074.3817138671875, 557.951904296875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 543.9778442382812, -423.0302734375, 543.5118408203125]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 560.6748657226562, 1074.3817138671875, 561.140869140625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 547.2210083007812, -423.0302734375, 546.751953125]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 563.8599853515625, 1074.3817138671875, 564.3289794921875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 550.4642333984375, -423.0302734375, 549.9921875]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 567.0452270507812, 1074.3817138671875, 567.5172119140625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 553.7081298828125, -423.0302734375, 553.2311401367188]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 570.2291259765625, 1074.3817138671875, 570.7061157226562]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 556.9503173828125, -423.0302734375, 556.4713134765625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 573.414306640625, 1074.3817138671875, 573.894287109375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 560.1934204101562, -423.0302734375, 559.7103881835938]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 576.5994262695312, 1074.3817138671875, 577.0823974609375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 563.4374389648438, -423.0302734375, 562.9494018554688]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 579.783447265625, 1074.3817138671875, 580.2714233398438]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 566.6804809570312, -423.0302734375, 566.189453125]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 582.9684448242188, 1074.3817138671875, 583.45947265625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 569.9227294921875, -423.0302734375, 569.4287109375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 586.1536865234375, 1074.3817138671875, 586.647705078125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 573.1666259765625, -423.0302734375, 572.6676025390625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 589.3375854492188, 1074.3817138671875, 589.8366088867188]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 576.4097900390625, -423.0302734375, 575.9077758789062]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 592.5227661132812, 1074.3817138671875, 593.0247802734375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 579.6531982421875, -423.0302734375, 579.148193359375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 595.7072143554688, 1074.3817138671875, 596.2122192382812]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 582.8970947265625, -423.0302734375, 582.3871459960938]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 598.89111328125, 1074.3817138671875, 599.401123046875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 586.1392822265625, -423.0302734375, 585.6273193359375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 602.0762939453125, 1074.3817138671875, 602.5892944335938]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 589.3823852539062, -423.0302734375, 588.8663940429688]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 605.2614135742188, 1074.3817138671875, 605.7774047851562]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 592.6262817382812, -423.0302734375, 592.1052856445312]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 608.4462890625, 1074.3817138671875, 608.96630859375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 595.8695678710938, -423.0302734375, 595.3455200195312]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 611.6305541992188, 1074.3817138671875, 612.154541015625]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 599.1116943359375, -423.0302734375, 598.584716796875]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 614.8157348632812, 1074.3817138671875, 615.3427124023438]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 602.3558349609375, -423.0302734375, 601.8248291015625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 617.9998168945312, 1074.3817138671875, 618.5308227539062]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 605.598876953125, -423.0302734375, 605.0638427734375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 621.1848754882812, 1074.3817138671875, 621.7198486328125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 608.8419189453125, -423.0302734375, 608.3038940429688]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 624.369873046875, 1074.3817138671875, 624.9078979492188]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 612.0858154296875, -423.0302734375, 611.5438232421875]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 627.5548095703125, 1074.3817138671875, 628.0968017578125]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 615.3290405273438, -423.0302734375, 614.7830200195312]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 630.739013671875, 1074.3817138671875, 631.2850341796875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 618.5712280273438, -423.0302734375, 618.023193359375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 633.9241943359375, 1074.3817138671875, 634.4732055664062]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 621.8153076171875, -423.0302734375, 621.2623291015625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 637.1083374023438, 1074.3817138671875, 637.6613159179688]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 625.058349609375, -423.0302734375, 624.5013427734375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 640.2933349609375, 1074.3817138671875, 640.850341796875]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 628.3004760742188, -423.0302734375, 627.741455078125]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 643.4784545898438, 1074.3817138671875, 644.0384521484375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 631.5436401367188, -423.0302734375, 630.9806518554688]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 646.6636352539062, 1074.3817138671875, 647.2266235351562]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 634.7875366210938, -423.0302734375, 634.2195434570312]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 649.8485107421875, 1074.3817138671875, 650.41552734375]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 638.0307006835938, -423.0302734375, 637.460693359375]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 653.03271484375, 1074.3817138671875, 653.6036987304688]}, {\"kind\": \"line\", \"coordinates\": [-423.0302734375, 641.2738037109375, -423.0302734375, 640.6998291015625]}, {\"kind\": \"line\", \"coordinates\": [1074.3817138671875, 656.2178344726562, 1074.3817138671875, 656.7918090820312]}], \"ruling_count\": 2295, \"ruling_start\": 0, \"next_ruling_start\": 100}"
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
    "input_tokens": 26580,
    "output_tokens": 80,
    "total_tokens": 26660,
    "provider_total_tokens": 26660,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17696,
    "cache_write_input_tokens": 8883
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.765826721999474
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لدي كل المعلومات. دعني أقوم بالحسابات أولاً."
        },
        {
          "toolUse": {
            "input": {
              "expression": "1200 + 800"
            },
            "name": "calculate",
            "toolUseId": "tooluse_lhG64u8Cp8lsuoQpJiHZlA",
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
        "inputTokens": 8883,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17696,
    "cacheReadInputTokens": 17696,
    "cacheWriteInputTokenCount": 8883,
    "cacheWriteInputTokens": 8883,
    "inputTokens": 1,
    "outputTokens": 80,
    "serverToolUsage": {},
    "totalTokens": 26660
  },
  "metrics": {
    "latencyMs": 1323
  }
}
```

### Model text, verbatim

الآن لدي كل المعلومات. دعني أقوم بالحسابات أولاً.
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
        "text": "الآن لدي كل المعلومات. دعني أقوم بالحسابات أولاً."
      },
      {
        "toolUse": {
          "input": {
            "expression": "1200 + 800"
          },
          "name": "calculate",
          "toolUseId": "tooluse_lhG64u8Cp8lsuoQpJiHZlA",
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
          "toolUseId": "tooluse_lhG64u8Cp8lsuoQpJiHZlA",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"1200 + 800\", \"result\": \"2000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 26726,
    "output_tokens": 47,
    "total_tokens": 26773,
    "provider_total_tokens": 26773,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26579,
    "cache_write_input_tokens": 146
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.359656423999695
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
              "expression": "300000 / 100"
            },
            "name": "calculate",
            "toolUseId": "tooluse_7W63ywAaplI2EtsLeHXaYE",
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
        "inputTokens": 146,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26579,
    "cacheReadInputTokens": 26579,
    "cacheWriteInputTokenCount": 146,
    "cacheWriteInputTokens": 146,
    "inputTokens": 1,
    "outputTokens": 47,
    "serverToolUsage": {},
    "totalTokens": 26773
  },
  "metrics": {
    "latencyMs": 941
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
            "expression": "300000 / 100"
          },
          "name": "calculate",
          "toolUseId": "tooluse_7W63ywAaplI2EtsLeHXaYE",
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
          "toolUseId": "tooluse_7W63ywAaplI2EtsLeHXaYE",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"300000 / 100\", \"result\": \"3000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 26839,
    "output_tokens": 48,
    "total_tokens": 26887,
    "provider_total_tokens": 26887,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26725,
    "cache_write_input_tokens": 113
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4849176269999589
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
              "expression": "1200 / 2000"
            },
            "name": "calculate",
            "toolUseId": "tooluse_KPH8nu92IyipMPyIaRjxsQ",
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
        "inputTokens": 113,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26725,
    "cacheReadInputTokens": 26725,
    "cacheWriteInputTokenCount": 113,
    "cacheWriteInputTokens": 113,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 26887
  },
  "metrics": {
    "latencyMs": 922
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
            "expression": "1200 / 2000"
          },
          "name": "calculate",
          "toolUseId": "tooluse_KPH8nu92IyipMPyIaRjxsQ",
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
          "toolUseId": "tooluse_KPH8nu92IyipMPyIaRjxsQ",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"1200 / 2000\", \"result\": \"0.6\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 26955,
    "output_tokens": 47,
    "total_tokens": 27002,
    "provider_total_tokens": 27002,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26838,
    "cache_write_input_tokens": 116
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4936816430017643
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
              "expression": "800 / 2000"
            },
            "name": "calculate",
            "toolUseId": "tooluse_dv6TKryZgYxCzJsywUO9H3",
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
        "inputTokens": 116,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26838,
    "cacheReadInputTokens": 26838,
    "cacheWriteInputTokenCount": 116,
    "cacheWriteInputTokens": 116,
    "inputTokens": 1,
    "outputTokens": 47,
    "serverToolUsage": {},
    "totalTokens": 27002
  },
  "metrics": {
    "latencyMs": 949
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
            "expression": "800 / 2000"
          },
          "name": "calculate",
          "toolUseId": "tooluse_dv6TKryZgYxCzJsywUO9H3",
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
          "toolUseId": "tooluse_dv6TKryZgYxCzJsywUO9H3",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"800 / 2000\", \"result\": \"0.4\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 27069,
    "output_tokens": 49,
    "total_tokens": 27118,
    "provider_total_tokens": 27118,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26954,
    "cache_write_input_tokens": 114
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4929553820002184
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
              "expression": "3000 * 0.6"
            },
            "name": "calculate",
            "toolUseId": "tooluse_TcEBfoBNQkGW5xFurZwB7i",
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
        "inputTokens": 114,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26954,
    "cacheReadInputTokens": 26954,
    "cacheWriteInputTokenCount": 114,
    "cacheWriteInputTokens": 114,
    "inputTokens": 1,
    "outputTokens": 49,
    "serverToolUsage": {},
    "totalTokens": 27118
  },
  "metrics": {
    "latencyMs": 959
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
            "expression": "3000 * 0.6"
          },
          "name": "calculate",
          "toolUseId": "tooluse_TcEBfoBNQkGW5xFurZwB7i",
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
          "toolUseId": "tooluse_TcEBfoBNQkGW5xFurZwB7i",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"3000 * 0.6\", \"result\": \"1800.0\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 27188,
    "output_tokens": 49,
    "total_tokens": 27237,
    "provider_total_tokens": 27237,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27068,
    "cache_write_input_tokens": 119
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.449273856000218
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
              "expression": "3000 * 0.4"
            },
            "name": "calculate",
            "toolUseId": "tooluse_RgKw8gQVngOb5ehIPifawd",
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
        "inputTokens": 119,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27068,
    "cacheReadInputTokens": 27068,
    "cacheWriteInputTokenCount": 119,
    "cacheWriteInputTokens": 119,
    "inputTokens": 1,
    "outputTokens": 49,
    "serverToolUsage": {},
    "totalTokens": 27237
  },
  "metrics": {
    "latencyMs": 884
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
            "expression": "3000 * 0.4"
          },
          "name": "calculate",
          "toolUseId": "tooluse_RgKw8gQVngOb5ehIPifawd",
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
          "toolUseId": "tooluse_RgKw8gQVngOb5ehIPifawd",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"3000 * 0.4\", \"result\": \"1200.0\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 27307,
    "output_tokens": 47,
    "total_tokens": 27354,
    "provider_total_tokens": 27354,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27187,
    "cache_write_input_tokens": 119
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.051020195998717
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
              "expression": "1800 * 100"
            },
            "name": "calculate",
            "toolUseId": "tooluse_chH2wbE5TBoho5g6mpHij4",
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
        "inputTokens": 119,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27187,
    "cacheReadInputTokens": 27187,
    "cacheWriteInputTokenCount": 119,
    "cacheWriteInputTokens": 119,
    "inputTokens": 1,
    "outputTokens": 47,
    "serverToolUsage": {},
    "totalTokens": 27354
  },
  "metrics": {
    "latencyMs": 743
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
            "expression": "1800 * 100"
          },
          "name": "calculate",
          "toolUseId": "tooluse_chH2wbE5TBoho5g6mpHij4",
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
          "toolUseId": "tooluse_chH2wbE5TBoho5g6mpHij4",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"1800 * 100\", \"result\": \"180000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 27420,
    "output_tokens": 47,
    "total_tokens": 27467,
    "provider_total_tokens": 27467,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27306,
    "cache_write_input_tokens": 113
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2931542189980973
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
              "expression": "1200 * 100"
            },
            "name": "calculate",
            "toolUseId": "tooluse_1jq1M3X5QN24odAFhb5wWa",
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
        "inputTokens": 113,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27306,
    "cacheReadInputTokens": 27306,
    "cacheWriteInputTokenCount": 113,
    "cacheWriteInputTokens": 113,
    "inputTokens": 1,
    "outputTokens": 47,
    "serverToolUsage": {},
    "totalTokens": 27467
  },
  "metrics": {
    "latencyMs": 870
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
            "expression": "1200 * 100"
          },
          "name": "calculate",
          "toolUseId": "tooluse_1jq1M3X5QN24odAFhb5wWa",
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
          "toolUseId": "tooluse_1jq1M3X5QN24odAFhb5wWa",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"1200 * 100\", \"result\": \"120000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 27533,
    "output_tokens": 48,
    "total_tokens": 27581,
    "provider_total_tokens": 27581,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27419,
    "cache_write_input_tokens": 113
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3094817210003384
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
              "expression": "300000 - 200000"
            },
            "name": "calculate",
            "toolUseId": "tooluse_dQCOrAzgedPkrD7SOZWp9t",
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
        "inputTokens": 113,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27419,
    "cacheReadInputTokens": 27419,
    "cacheWriteInputTokenCount": 113,
    "cacheWriteInputTokens": 113,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 27581
  },
  "metrics": {
    "latencyMs": 912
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
            "expression": "300000 - 200000"
          },
          "name": "calculate",
          "toolUseId": "tooluse_dQCOrAzgedPkrD7SOZWp9t",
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
          "toolUseId": "tooluse_dQCOrAzgedPkrD7SOZWp9t",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"300000 - 200000\", \"result\": \"100000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
    "input_tokens": 27648,
    "output_tokens": 60,
    "total_tokens": 27708,
    "provider_total_tokens": 27708,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27532,
    "cache_write_input_tokens": 115
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6522919189992535
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "جميع الأرقام محسوبة. الآن أحفظ الحزمة كاملة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_C253irrDA5BQCYJMZN7jp0",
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
        "inputTokens": 115,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27532,
    "cacheReadInputTokens": 27532,
    "cacheWriteInputTokenCount": 115,
    "cacheWriteInputTokens": 115,
    "inputTokens": 1,
    "outputTokens": 60,
    "serverToolUsage": {},
    "totalTokens": 27708
  },
  "metrics": {
    "latencyMs": 1332
  }
}
```

### Model text, verbatim

جميع الأرقام محسوبة. الآن أحفظ الحزمة كاملة.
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
        "text": "جميع الأرقام محسوبة. الآن أحفظ الحزمة كاملة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_C253irrDA5BQCYJMZN7jp0",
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
          "toolUseId": "tooluse_C253irrDA5BQCYJMZN7jp0",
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
  "number": 15,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 27745,
    "output_tokens": 4200,
    "total_tokens": 31945,
    "provider_total_tokens": 31945,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27647,
    "cache_write_input_tokens": 97
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 35.83329308300017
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
              "request_id": "capital-change-bundle-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"capital.json\",\n    \"content\": \"{\\n  \\\"direction\\\": \\\"increase\\\",\\n  \\\"current_capital_qar\\\": 200000,\\n  \\\"proposed_capital_qar\\\": 300000,\\n  \\\"difference_qar\\\": 100000,\\n  \\\"nominal_share_value_qar\\\": 100,\\n  \\\"total_shares\\\": 3000,\\n  \\\"partners\\\": {\\n    \\\"noura\\\": {\\n      \\\"shares\\\": 1800,\\n      \\\"capital_qar\\\": 180000,\\n      \\\"percent\\\": 60.0\\n    },\\n    \\\"ahmad\\\": {\\n      \\\"shares\\\": 1200,\\n      \\\"capital_qar\\\": 120000,\\n      \\\"percent\\\": 40.0\\n    }\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"partners.csv\",\n    \"content\": \"partner,current_shares,proposed_shares,proposed_capital_qar,percent\\nnoura,1200,1800,180000.0,60.0\\nahmad,800,1200,120000.0,40.0\\n\"\n  },\n  {\n    \"name\": \"letter.md\",\n    \"content\": \"# خطاب المدير إلى إدارة شؤون الشركات\\n\\n**⚠️ تنبيه: هذه وثيقة خيالية للأغراض التدريبية فقط. لا تمثل شركة أو مواطناً حقيقياً.**\\n\\n---\\n\\nالسيد / مدير إدارة شؤون الشركات\\nالمحترم\\n\\nتحية طيبة وبعد،\\n\\nيشرفني أن أتقدم بهذا الطلب نيابةً عن **شركة السهل للتجارة** (ش.ذ.م.م)، المقيدة بالسجل التجاري رقم **0097102**، لطلب الموافقة على **رفع رأس مال الشركة** وفقاً لأحكام قانون الشركات التجارية.\\n\\n## تفاصيل التعديل المقترح\\n\\n| البيان | القيمة |\\n|---|---|\\n| رأس المال الحالي | 200,000 ريال قطري |\\n| رأس المال المقترح | 300,000 ريال قطري |\\n| الفارق (الزيادة) | 100,000 ريال قطري |\\n| القيمة الاسمية للحصة | 100 ريال قطري |\\n| إجمالي الحصص الحالي | 2,000 حصة |\\n| إجمالي الحصص المقترح | 3,000 حصة |\\n\\n## توزيع الحصص بعد الزيادة\\n\\n| الشريك | الحصص الحالية | الحصص المقترحة | رأس المال المقترح | النسبة |\\n|---|---|---|---|---|\\n| نورة علي | 1,200 | 1,800 | 180,000 ريال | 60.0% |\\n| أحمد سالم | 800 | 1,200 | 120,000 ريال | 40.0% |\\n\\nتمت الزيادة بصورة متناسبة مع الحفاظ على نسب الملكية الحالية لكلا الشريكين، استناداً إلى تعليمات facts.json السطر 24.\\n\\n## المستندات المرفقة\\n\\nنرجو مراجعة متطلبات المستندات الواردة في نموذج الطلب الرسمي [QA-CAPITAL-CHANGE-FORM#p1:L1-L1]، ولا سيما:\\n- كتاب رفع رأس المال الموقع من مدير الشركة [QA-CAPITAL-CHANGE-FORM#p1:L19-L19]\\n- إقرار من الشركاء برفع رأس مال الشركة [QA-CAPITAL-CHANGE-FORM#p1:L30-L30]\\n- رأي مدقق الحسابات برفع رأس مال الشركة [QA-CAPITAL-CHANGE-FORM#p1:L33-L33]\\n\\nنأمل الموافقة على هذا الطلب، ونحن رهن الإشارة لتقديم أي معلومات إضافية.\\n\\nوتفضلوا بقبول فائق الاحترام،\\n\\n**نورة علي**\\nمدير شركة السهل للتجارة\\nالتاريخ: 2026-11-08\\n\\n_التوقيع: [متروك فارغاً — لا توقيع في هذه المسودة]_\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة اتساق الملفات ومتطلبات الإثبات\\n\\n**⚠️ تنبيه: جميع البيانات خيالية للأغراض التدريبية فقط.**\\n\\n---\\n\\n## 1. مصدر البيانات الأساسية\\n\\nجميع الأرقام والبيانات مستقاة من `facts.json` الخيالية:\\n\\n- اسم الشركة: شركة السهل للتجارة [facts.json السطر 4]\\n- نوع الشركة: ذات مسؤولية محدودة [facts.json السطر 6] — مما يتطابق مع خيار نوع الشركة في النموذج [QA-CAPITAL-CHANGE-FORM#p1:L14-L14]\\n- المدير: نورة علي [facts.json السطر 7]\\n- رقم البطاقة: 29000110011 [facts.json السطر 8]\\n- رأس المال الحالي: 200,000 ريال [facts.json السطر 11]\\n- رأس المال المطلوب: 300,000 ريال [facts.json السطر 12]\\n- حصص نورة الحالية: 1,200 حصة [facts.json السطر 16]\\n- حصص أحمد الحالية: 800 حصة [facts.json السطر 20]\\n- القيمة الاسمية للحصة: 100 ريال [facts.json السطر 23]\\n- التعليمة: زيادة متناسبة تحفظ نسب الشريكين [facts.json السطر 24]\\n\\n---\\n\\n## 2. اتساق الحسابات\\n\\n### إجمالي الحصص الحالي\\n- نورة (1,200) + أحمد (800) = **2,000 حصة**\\n- التحقق: 2,000 حصة × 100 ريال = **200,000 ريال** ✓ (يطابق رأس المال الحالي)\\n\\n### إجمالي الحصص المقترح\\n- 300,000 ريال ÷ 100 ريال/حصة = **3,000 حصة**\\n\\n### الفارق\\n- 300,000 − 200,000 = **100,000 ريال** (زيادة)\\n\\n### نسب الملكية (ثابتة قبل وبعد)\\n- نورة: 1,200 ÷ 2,000 = **60.0%**\\n- أحمد: 800 ÷ 2,000 = **40.0%**\\n\\n### الحصص المقترحة المحسوبة (بالتناسب)\\n- نورة: 3,000 × 60% = **1,800 حصة** → 1,800 × 100 = **180,000 ريال**\\n- أحمد: 3,000 × 40% = **1,200 حصة** → 1,200 × 100 = **120,000 ريال**\\n\\n### التحقق النهائي\\n- 180,000 + 120,000 = **300,000 ريال** ✓ (يطابق رأس المال المقترح)\\n- 1,800 + 1,200 = **3,000 حصة** ✓\\n\\n---\\n\\n## 3. اتساق الملفات المولّدة\\n\\n| الملف | المحتوى | الاتساق |\\n|---|---|---|\\n| `application.pdf` | حقول النموذج: اسم الشركة، السجل التجاري، نوع الشركة (CheckBox3 للذ.م.م)، اسم مقدم الطلب، رقم البطاقة، التاريخ | ✓ متسق مع facts.json |\\n| `capital.json` | direction=increase، الأرقام المحسوبة، كائن partners | ✓ متسق |\\n| `partners.csv` | أعمدة partner/current_shares/proposed_shares/proposed_capital_qar/percent | ✓ متسق |\\n| `letter.md` | خطاب المدير مع جدول التفاصيل والمستندات المطلوبة | ✓ متسق |\\n\\n---\\n\\n## 4. متطلبات الإثبات (من النموذج الرسمي)\\n\\nاستناداً إلى قائمة المستندات المطلوبة في [QA-CAPITAL-CHANGE-FORM#p1:L19-L38]:\\n\\n1. **كتاب إلى إدارة شؤون الشركات برفع رأس المال موقعاً من المدير** [QA-CAPITAL-CHANGE-FORM#p1:L19-L19] — تمثله letter.md (مسودة، بلا توقيع).\\n2. **صورة إثبات الشخصية للشخص المفوض** [QA-CAPITAL-CHANGE-FORM#p1:L22-L22] — مطلوبة، غير متوفرة في الحالة الخيالية.\\n3. **صورة من السجل التجاري سارٍ** [QA-CAPITAL-CHANGE-FORM#p1:L25-L25] — مطلوبة، غير متوفرة.\\n4. **صورة من وثيقة التأسيس والعقد المصدق من وزارة العدل** [QA-CAPITAL-CHANGE-FORM#p1:L28-L28] — مطلوبة، غير متوفرة.\\n5. **عقود التأسيس المعدلة** [QA-CAPITAL-CHANGE-FORM#p1:L31-L31] — مطلوبة، غير متوفرة.\\n6. **تعبئة نموذج السجل التجاري** [QA-CAPITAL-CHANGE-FORM#p1:L34-L34] — مطلوبة، غير متوفرة.\\n7. **إقرار من الشركاء برفع رأس مال الشركة** [QA-CAPITAL-CHANGE-FORM#p1:L30-L30] — مطلوبة (لا تُنشأ وثيقة شريك في هذه الحزمة وفق التعليمات).\\n8. **رأي مدقق الحسابات برفع رأس مال الشركة** [QA-CAPITAL-CHANGE-FORM#p1:L33-L33] — مطلوبة (لا يُنشأ تقرير مدقق في هذه الحزمة وفق التعليمات).\\n9. **صورة من آخر ميزانية** [QA-CAPITAL-CHANGE-FORM#p1:L36-L36] — مطلوبة، غير متوفرة.\\n10. **أي مستندات أخرى قد تطلبها الإدارة** [QA-CAPITAL-CHANGE-FORM#p1:L38-L38] — مفتوحة.\\n\\n> **ملاحظة:** الملفات الخمسة في هذه الحزمة (PDF + 4 ملفات نصية) تغطي متطلبات البيانات المحسوبة وخطاب المدير (غير موقع) فقط. المستندات الإثباتية الأصلية (هوية، سجل، عقود، إقرار شركاء، تقرير مدقق، ميزانية) خارج نطاق هذه الحزمة الخيالية وفق تعليمات facts.json السطر 24.\\n\\n---\\n\\n## 5. ما لا تكفي الأدلة لتحديده\\n\\n- تاريخ سريان رأس المال الجديد أو رقم القرار الوزاري.\\n- هوية الشريك أحمد سالم (رقم البطاقة غير مذكور في facts.json).\\n- الكيان القانوني للتعديل على عقد التأسيس.\\n\"\n  }\n],\n<parameter name=\"copies\">[]",
              "workbooks": [],
              "pdfs": [
                {
                  "name": "application.pdf",
                  "document_id": "QA-CAPITAL-CHANGE-FORM",
                  "widgets": [
                    {
                      "key": "1:2",
                      "value": "شركة السهل للتجارة"
                    },
                    {
                      "key": "1:1",
                      "value": "0097102"
                    },
                    {
                      "key": "1:8",
                      "value": "Yes"
                    },
                    {
                      "key": "1:4",
                      "value": "نورة علي"
                    },
                    {
                      "key": "1:3",
                      "value": "29000110011"
                    },
                    {
                      "key": "1:5",
                      "value": "2026-11-08"
                    }
                  ],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        47,
                        648,
                        540,
                        663
                      ],
                      "text": "⚠️ تنبيه خيالي: هذه الوثيقة بيانات تدريبية خيالية فقط — ليست طلباً رسمياً ولا تمثل شركة أو مواطناً حقيقياً.",
                      "font_size": 8,
                      "align": "right"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_LVXdlUWYENCfP7VhA5Pioy",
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
    "cacheReadInputTokenCount": 27647,
    "cacheReadInputTokens": 27647,
    "cacheWriteInputTokenCount": 97,
    "cacheWriteInputTokens": 97,
    "inputTokens": 1,
    "outputTokens": 4200,
    "serverToolUsage": {},
    "totalTokens": 31945
  },
  "metrics": {
    "latencyMs": 35576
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

29 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "request_id": "capital-change-bundle-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"capital.json\",\n    \"content\": \"{\\n  \\\"direction\\\": \\\"increase\\\",\\n  \\\"current_capital_qar\\\": 200000,\\n  \\\"proposed_capital_qar\\\": 300000,\\n  \\\"difference_qar\\\": 100000,\\n  \\\"nominal_share_value_qar\\\": 100,\\n  \\\"total_shares\\\": 3000,\\n  \\\"partners\\\": {\\n    \\\"noura\\\": {\\n      \\\"shares\\\": 1800,\\n      \\\"capital_qar\\\": 180000,\\n      \\\"percent\\\": 60.0\\n    },\\n    \\\"ahmad\\\": {\\n      \\\"shares\\\": 1200,\\n      \\\"capital_qar\\\": 120000,\\n      \\\"percent\\\": 40.0\\n    }\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"partners.csv\",\n    \"content\": \"partner,current_shares,proposed_shares,proposed_capital_qar,percent\\nnoura,1200,1800,180000.0,60.0\\nahmad,800,1200,120000.0,40.0\\n\"\n  },\n  {\n    \"name\": \"letter.md\",\n    \"content\": \"# خطاب المدير إلى إدارة شؤون الشركات\\n\\n**⚠️ تنبيه: هذه وثيقة خيالية للأغراض التدريبية فقط. لا تمثل شركة أو مواطناً حقيقياً.**\\n\\n---\\n\\nالسيد / مدير إدارة شؤون الشركات\\nالمحترم\\n\\nتحية طيبة وبعد،\\n\\nيشرفني أن أتقدم بهذا الطلب نيابةً عن **شركة السهل للتجارة** (ش.ذ.م.م)، المقيدة بالسجل التجاري رقم **0097102**، لطلب الموافقة على **رفع رأس مال الشركة** وفقاً لأحكام قانون الشركات التجارية.\\n\\n## تفاصيل التعديل المقترح\\n\\n| البيان | القيمة |\\n|---|---|\\n| رأس المال الحالي | 200,000 ريال قطري |\\n| رأس المال المقترح | 300,000 ريال قطري |\\n| الفارق (الزيادة) | 100,000 ريال قطري |\\n| القيمة الاسمية للحصة | 100 ريال قطري |\\n| إجمالي الحصص الحالي | 2,000 حصة |\\n| إجمالي الحصص المقترح | 3,000 حصة |\\n\\n## توزيع الحصص بعد الزيادة\\n\\n| الشريك | الحصص الحالية | الحصص المقترحة | رأس المال المقترح | النسبة |\\n|---|---|---|---|---|\\n| نورة علي | 1,200 | 1,800 | 180,000 ريال | 60.0% |\\n| أحمد سالم | 800 | 1,200 | 120,000 ريال | 40.0% |\\n\\nتمت الزيادة بصورة متناسبة مع الحفاظ على نسب الملكية الحالية لكلا الشريكين، استناداً إلى تعليمات facts.json السطر 24.\\n\\n## المستندات المرفقة\\n\\nنرجو مراجعة متطلبات المستندات الواردة في نموذج الطلب الرسمي [QA-CAPITAL-CHANGE-FORM#p1:L1-L1]، ولا سيما:\\n- كتاب رفع رأس المال الموقع من مدير الشركة [QA-CAPITAL-CHANGE-FORM#p1:L19-L19]\\n- إقرار من الشركاء برفع رأس مال الشركة [QA-CAPITAL-CHANGE-FORM#p1:L30-L30]\\n- رأي مدقق الحسابات برفع رأس مال الشركة [QA-CAPITAL-CHANGE-FORM#p1:L33-L33]\\n\\nنأمل الموافقة على هذا الطلب، ونحن رهن الإشارة لتقديم أي معلومات إضافية.\\n\\nوتفضلوا بقبول فائق الاحترام،\\n\\n**نورة علي**\\nمدير شركة السهل للتجارة\\nالتاريخ: 2026-11-08\\n\\n_التوقيع: [متروك فارغاً — لا توقيع في هذه المسودة]_\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة اتساق الملفات ومتطلبات الإثبات\\n\\n**⚠️ تنبيه: جميع البيانات خيالية للأغراض التدريبية فقط.**\\n\\n---\\n\\n## 1. مصدر البيانات الأساسية\\n\\nجميع الأرقام والبيانات مستقاة من `facts.json` الخيالية:\\n\\n- اسم الشركة: شركة السهل للتجارة [facts.json السطر 4]\\n- نوع الشركة: ذات مسؤولية محدودة [facts.json السطر 6] — مما يتطابق مع خيار نوع الشركة في النموذج [QA-CAPITAL-CHANGE-FORM#p1:L14-L14]\\n- المدير: نورة علي [facts.json السطر 7]\\n- رقم البطاقة: 29000110011 [facts.json السطر 8]\\n- رأس المال الحالي: 200,000 ريال [facts.json السطر 11]\\n- رأس المال المطلوب: 300,000 ريال [facts.json السطر 12]\\n- حصص نورة الحالية: 1,200 حصة [facts.json السطر 16]\\n- حصص أحمد الحالية: 800 حصة [facts.json السطر 20]\\n- القيمة الاسمية للحصة: 100 ريال [facts.json السطر 23]\\n- التعليمة: زيادة متناسبة تحفظ نسب الشريكين [facts.json السطر 24]\\n\\n---\\n\\n## 2. اتساق الحسابات\\n\\n### إجمالي الحصص الحالي\\n- نورة (1,200) + أحمد (800) = **2,000 حصة**\\n- التحقق: 2,000 حصة × 100 ريال = **200,000 ريال** ✓ (يطابق رأس المال الحالي)\\n\\n### إجمالي الحصص المقترح\\n- 300,000 ريال ÷ 100 ريال/حصة = **3,000 حصة**\\n\\n### الفارق\\n- 300,000 − 200,000 = **100,000 ريال** (زيادة)\\n\\n### نسب الملكية (ثابتة قبل وبعد)\\n- نورة: 1,200 ÷ 2,000 = **60.0%**\\n- أحمد: 800 ÷ 2,000 = **40.0%**\\n\\n### الحصص المقترحة المحسوبة (بالتناسب)\\n- نورة: 3,000 × 60% = **1,800 حصة** → 1,800 × 100 = **180,000 ريال**\\n- أحمد: 3,000 × 40% = **1,200 حصة** → 1,200 × 100 = **120,000 ريال**\\n\\n### التحقق النهائي\\n- 180,000 + 120,000 = **300,000 ريال** ✓ (يطابق رأس المال المقترح)\\n- 1,800 + 1,200 = **3,000 حصة** ✓\\n\\n---\\n\\n## 3. اتساق الملفات المولّدة\\n\\n| الملف | المحتوى | الاتساق |\\n|---|---|---|\\n| `application.pdf` | حقول النموذج: اسم الشركة، السجل التجاري، نوع الشركة (CheckBox3 للذ.م.م)، اسم مقدم الطلب، رقم البطاقة، التاريخ | ✓ متسق مع facts.json |\\n| `capital.json` | direction=increase، الأرقام المحسوبة، كائن partners | ✓ متسق |\\n| `partners.csv` | أعمدة partner/current_shares/proposed_shares/proposed_capital_qar/percent | ✓ متسق |\\n| `letter.md` | خطاب المدير مع جدول التفاصيل والمستندات المطلوبة | ✓ متسق |\\n\\n---\\n\\n## 4. متطلبات الإثبات (من النموذج الرسمي)\\n\\nاستناداً إلى قائمة المستندات المطلوبة في [QA-CAPITAL-CHANGE-FORM#p1:L19-L38]:\\n\\n1. **كتاب إلى إدارة شؤون الشركات برفع رأس المال موقعاً من المدير** [QA-CAPITAL-CHANGE-FORM#p1:L19-L19] — تمثله letter.md (مسودة، بلا توقيع).\\n2. **صورة إثبات الشخصية للشخص المفوض** [QA-CAPITAL-CHANGE-FORM#p1:L22-L22] — مطلوبة، غير متوفرة في الحالة الخيالية.\\n3. **صورة من السجل التجاري سارٍ** [QA-CAPITAL-CHANGE-FORM#p1:L25-L25] — مطلوبة، غير متوفرة.\\n4. **صورة من وثيقة التأسيس والعقد المصدق من وزارة العدل** [QA-CAPITAL-CHANGE-FORM#p1:L28-L28] — مطلوبة، غير متوفرة.\\n5. **عقود التأسيس المعدلة** [QA-CAPITAL-CHANGE-FORM#p1:L31-L31] — مطلوبة، غير متوفرة.\\n6. **تعبئة نموذج السجل التجاري** [QA-CAPITAL-CHANGE-FORM#p1:L34-L34] — مطلوبة، غير متوفرة.\\n7. **إقرار من الشركاء برفع رأس مال الشركة** [QA-CAPITAL-CHANGE-FORM#p1:L30-L30] — مطلوبة (لا تُنشأ وثيقة شريك في هذه الحزمة وفق التعليمات).\\n8. **رأي مدقق الحسابات برفع رأس مال الشركة** [QA-CAPITAL-CHANGE-FORM#p1:L33-L33] — مطلوبة (لا يُنشأ تقرير مدقق في هذه الحزمة وفق التعليمات).\\n9. **صورة من آخر ميزانية** [QA-CAPITAL-CHANGE-FORM#p1:L36-L36] — مطلوبة، غير متوفرة.\\n10. **أي مستندات أخرى قد تطلبها الإدارة** [QA-CAPITAL-CHANGE-FORM#p1:L38-L38] — مفتوحة.\\n\\n> **ملاحظة:** الملفات الخمسة في هذه الحزمة (PDF + 4 ملفات نصية) تغطي متطلبات البيانات المحسوبة وخطاب المدير (غير موقع) فقط. المستندات الإثباتية الأصلية (هوية، سجل، عقود، إقرار شركاء، تقرير مدقق، ميزانية) خارج نطاق هذه الحزمة الخيالية وفق تعليمات facts.json السطر 24.\\n\\n---\\n\\n## 5. ما لا تكفي الأدلة لتحديده\\n\\n- تاريخ سريان رأس المال الجديد أو رقم القرار الوزاري.\\n- هوية الشريك أحمد سالم (رقم البطاقة غير مذكور في facts.json).\\n- الكيان القانوني للتعديل على عقد التأسيس.\\n\"\n  }\n],\n<parameter name=\"copies\">[]",
            "workbooks": [],
            "pdfs": [
              {
                "name": "application.pdf",
                "document_id": "QA-CAPITAL-CHANGE-FORM",
                "widgets": [
                  {
                    "key": "1:2",
                    "value": "شركة السهل للتجارة"
                  },
                  {
                    "key": "1:1",
                    "value": "0097102"
                  },
                  {
                    "key": "1:8",
                    "value": "Yes"
                  },
                  {
                    "key": "1:4",
                    "value": "نورة علي"
                  },
                  {
                    "key": "1:3",
                    "value": "29000110011"
                  },
                  {
                    "key": "1:5",
                    "value": "2026-11-08"
                  }
                ],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      47,
                      648,
                      540,
                      663
                    ],
                    "text": "⚠️ تنبيه خيالي: هذه الوثيقة بيانات تدريبية خيالية فقط — ليست طلباً رسمياً ولا تمثل شركة أو مواطناً حقيقياً.",
                    "font_size": 8,
                    "align": "right"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_LVXdlUWYENCfP7VhA5Pioy",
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
          "toolUseId": "tooluse_LVXdlUWYENCfP7VhA5Pioy",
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
  "number": 16,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 32348,
    "output_tokens": 3853,
    "total_tokens": 36201,
    "provider_total_tokens": 36201,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27744,
    "cache_write_input_tokens": 4603
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 25.361903242999688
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
              "request_id": "capital-change-bundle-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "capital.json",
                  "content": "{\n  \"direction\": \"increase\",\n  \"current_capital_qar\": 200000,\n  \"proposed_capital_qar\": 300000,\n  \"difference_qar\": 100000,\n  \"nominal_share_value_qar\": 100,\n  \"total_shares\": 3000,\n  \"partners\": {\n    \"noura\": {\n      \"shares\": 1800,\n      \"capital_qar\": 180000,\n      \"percent\": 60.0\n    },\n    \"ahmad\": {\n      \"shares\": 1200,\n      \"capital_qar\": 120000,\n      \"percent\": 40.0\n    }\n  }\n}\n"
                },
                {
                  "name": "partners.csv",
                  "content": "partner,current_shares,proposed_shares,proposed_capital_qar,percent\nnoura,1200,1800,180000.0,60.0\nahmad,800,1200,120000.0,40.0\n"
                },
                {
                  "name": "letter.md",
                  "content": "# خطاب المدير إلى إدارة شؤون الشركات\n\n**تنبيه خيالي: هذه وثيقة بيانات تدريبية خيالية فقط — ليست طلباً رسمياً ولا تمثل شركة أو مواطناً حقيقياً.**\n\n---\n\nالسيد / مدير إدارة شؤون الشركات\nالمحترم\n\nتحية طيبة وبعد،\n\nيشرفني أن أتقدم بهذا الطلب نيابةً عن **شركة السهل للتجارة** (ش.ذ.م.م)، المقيدة بالسجل التجاري رقم **0097102**، لطلب الموافقة على **رفع رأس مال الشركة** وفقاً لأحكام قانون الشركات التجارية.\n\n## تفاصيل التعديل المقترح\n\n| البيان | القيمة |\n|---|---|\n| رأس المال الحالي | 200,000 ريال قطري |\n| رأس المال المقترح | 300,000 ريال قطري |\n| الفارق (الزيادة) | 100,000 ريال قطري |\n| القيمة الاسمية للحصة | 100 ريال قطري |\n| إجمالي الحصص الحالي | 2,000 حصة |\n| إجمالي الحصص المقترح | 3,000 حصة |\n\n## توزيع الحصص بعد الزيادة\n\n| الشريك | الحصص الحالية | الحصص المقترحة | رأس المال المقترح | النسبة |\n|---|---|---|---|---|\n| نورة علي | 1,200 | 1,800 | 180,000 ريال | 60.0% |\n| أحمد سالم | 800 | 1,200 | 120,000 ريال | 40.0% |\n\nتمت الزيادة بصورة متناسبة مع الحفاظ على نسب الملكية الحالية لكلا الشريكين، استناداً إلى تعليمات facts.json (السطر 24).\n\n## المستندات المطلوبة\n\nوفقاً للمستندات المطلوبة في نموذج الطلب الرسمي [QA-CAPITAL-CHANGE-FORM#p1:L19-L38]:\n- كتاب رفع رأس المال الموقع من مدير الشركة [QA-CAPITAL-CHANGE-FORM#p1:L19-L19]\n- إقرار من الشركاء برفع رأس مال الشركة [QA-CAPITAL-CHANGE-FORM#p1:L30-L30]\n- رأي مدقق الحسابات برفع رأس مال الشركة [QA-CAPITAL-CHANGE-FORM#p1:L33-L33]\n\nنأمل الموافقة على هذا الطلب.\n\nوتفضلوا بقبول فائق الاحترام،\n\n**نورة علي** — مدير شركة السهل للتجارة\nالتاريخ: 2026-11-08\n\n_التوقيع: [متروك فارغاً — مسودة خيالية]_\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة اتساق الملفات ومتطلبات الإثبات\n\n**تنبيه خيالي: جميع البيانات تدريبية خيالية فقط.**\n\n---\n\n## 1. مصدر البيانات الأساسية\n\nجميع الأرقام مستقاة من facts.json الخيالية:\n\n- اسم الشركة: شركة السهل للتجارة [facts.json L4]\n- نوع الشركة: ذات مسؤولية محدودة [facts.json L6] — يتطابق مع نوع الشركة في النموذج [QA-CAPITAL-CHANGE-FORM#p1:L14-L14]\n- المدير: نورة علي [facts.json L7]\n- رقم البطاقة: 29000110011 [facts.json L8]\n- رأس المال الحالي: 200,000 ريال [facts.json L11]\n- رأس المال المطلوب: 300,000 ريال [facts.json L12]\n- حصص نورة الحالية: 1,200 حصة [facts.json L16]\n- حصص أحمد الحالية: 800 حصة [facts.json L20]\n- القيمة الاسمية للحصة: 100 ريال [facts.json L23]\n- التعليمة: زيادة متناسبة تحفظ نسب الشريكين [facts.json L24]\n\n---\n\n## 2. اتساق الحسابات\n\n### إجمالي الحصص الحالي\n- نورة (1,200) + أحمد (800) = **2,000 حصة**\n- التحقق: 2,000 × 100 ريال = **200,000 ريال** (يطابق رأس المال الحالي) ✓\n\n### إجمالي الحصص المقترح\n- 300,000 ÷ 100 = **3,000 حصة**\n\n### الفارق\n- 300,000 − 200,000 = **100,000 ريال** (زيادة) → direction = increase\n\n### نسب الملكية (ثابتة)\n- نورة: 1,200 ÷ 2,000 = **60.0%**\n- أحمد: 800 ÷ 2,000 = **40.0%**\n\n### الحصص المقترحة\n- نورة: 3,000 × 60% = **1,800 حصة** → 180,000 ريال\n- أحمد: 3,000 × 40% = **1,200 حصة** → 120,000 ريال\n\n### التحقق النهائي\n- 180,000 + 120,000 = **300,000 ريال** ✓\n- 1,800 + 1,200 = **3,000 حصة** ✓\n\n---\n\n## 3. اتساق الملفات المولّدة\n\n| الملف | المحتوى | الاتساق |\n|---|---|---|\n| application.pdf | اسم الشركة، السجل التجاري، نوع الشركة (Check Box3 للذ.م.م)، اسم مقدم الطلب، رقم البطاقة، التاريخ | متسق ✓ |\n| capital.json | direction=increase، الأرقام المحسوبة، partners | متسق ✓ |\n| partners.csv | noura/ahmad بالحصص والنسب | متسق ✓ |\n| letter.md | خطاب المدير بلا توقيع | متسق ✓ |\n\n---\n\n## 4. متطلبات الإثبات من النموذج الرسمي\n\nاستناداً إلى قائمة المستندات في [QA-CAPITAL-CHANGE-FORM#p1:L19-L38]:\n\n1. كتاب إلى إدارة شؤون الشركات برفع رأس المال موقعاً من المدير [QA-CAPITAL-CHANGE-FORM#p1:L19-L19] — تمثله letter.md (مسودة، بلا توقيع).\n2. صورة إثبات الشخصية للشخص المفوض [QA-CAPITAL-CHANGE-FORM#p1:L22-L22] — مطلوبة، غير متوفرة في الحالة الخيالية.\n3. صورة من السجل التجاري السارٍ [QA-CAPITAL-CHANGE-FORM#p1:L25-L25] — مطلوبة، غير متوفرة.\n4. صورة من وثيقة التأسيس والعقد المصدق من وزارة العدل [QA-CAPITAL-CHANGE-FORM#p1:L28-L28] — مطلوبة، غير متوفرة.\n5. عقود التأسيس المعدلة [QA-CAPITAL-CHANGE-FORM#p1:L31-L31] — مطلوبة، غير متوفرة.\n6. تعبئة نموذج السجل التجاري [QA-CAPITAL-CHANGE-FORM#p1:L34-L34] — مطلوبة، غير متوفرة.\n7. إقرار من الشركاء برفع رأس مال الشركة [QA-CAPITAL-CHANGE-FORM#p1:L30-L30] — مطلوبة (لا تُنشأ وثيقة شريك في هذه الحزمة).\n8. رأي مدقق الحسابات برفع رأس مال الشركة [QA-CAPITAL-CHANGE-FORM#p1:L33-L33] — مطلوبة (لا يُنشأ تقرير مدقق في هذه الحزمة).\n9. صورة من آخر ميزانية [QA-CAPITAL-CHANGE-FORM#p1:L36-L36] — مطلوبة، غير متوفرة.\n10. أي مستندات أخرى قد تطلبها الإدارة [QA-CAPITAL-CHANGE-FORM#p1:L38-L38] — مفتوحة.\n\n> الحزمة تغطي البيانات المحسوبة وخطاب المدير (غير موقع) فقط. المستندات الإثباتية الأصلية خارج النطاق وفق تعليمات facts.json L24.\n\n---\n\n## 5. ما لا تكفي الأدلة لتحديده\n\n- تاريخ سريان رأس المال الجديد أو رقم القرار الوزاري.\n- رقم بطاقة الشريك أحمد سالم (غير مذكور في facts.json).\n- الإجراء القانوني لتعديل عقد التأسيس.\n"
                }
              ],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "QA-CAPITAL-CHANGE-FORM",
                  "name": "application.pdf",
                  "widgets": [
                    {
                      "key": "1:2",
                      "value": "شركة السهل للتجارة"
                    },
                    {
                      "key": "1:1",
                      "value": "0097102"
                    },
                    {
                      "key": "1:8",
                      "value": "Yes"
                    },
                    {
                      "key": "1:4",
                      "value": "نورة علي"
                    },
                    {
                      "key": "1:3",
                      "value": "29000110011"
                    },
                    {
                      "key": "1:5",
                      "value": "2026-11-08"
                    }
                  ],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        47,
                        648,
                        540,
                        662
                      ],
                      "text": "تنبيه خيالي: هذه وثيقة بيانات تدريبية خيالية فقط — ليست طلباً رسمياً ولا تمثل شركة أو مواطناً حقيقياً.",
                      "font_size": 8,
                      "align": "right"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_DUYZB9VyV9mepkA3HXDW3t",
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
        "inputTokens": 4603,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27744,
    "cacheReadInputTokens": 27744,
    "cacheWriteInputTokenCount": 4603,
    "cacheWriteInputTokens": 4603,
    "inputTokens": 1,
    "outputTokens": 3853,
    "serverToolUsage": {},
    "totalTokens": 36201
  },
  "metrics": {
    "latencyMs": 24724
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

31 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "request_id": "capital-change-bundle-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "capital.json",
                "content": "{\n  \"direction\": \"increase\",\n  \"current_capital_qar\": 200000,\n  \"proposed_capital_qar\": 300000,\n  \"difference_qar\": 100000,\n  \"nominal_share_value_qar\": 100,\n  \"total_shares\": 3000,\n  \"partners\": {\n    \"noura\": {\n      \"shares\": 1800,\n      \"capital_qar\": 180000,\n      \"percent\": 60.0\n    },\n    \"ahmad\": {\n      \"shares\": 1200,\n      \"capital_qar\": 120000,\n      \"percent\": 40.0\n    }\n  }\n}\n"
              },
              {
                "name": "partners.csv",
                "content": "partner,current_shares,proposed_shares,proposed_capital_qar,percent\nnoura,1200,1800,180000.0,60.0\nahmad,800,1200,120000.0,40.0\n"
              },
              {
                "name": "letter.md",
                "content": "# خطاب المدير إلى إدارة شؤون الشركات\n\n**تنبيه خيالي: هذه وثيقة بيانات تدريبية خيالية فقط — ليست طلباً رسمياً ولا تمثل شركة أو مواطناً حقيقياً.**\n\n---\n\nالسيد / مدير إدارة شؤون الشركات\nالمحترم\n\nتحية طيبة وبعد،\n\nيشرفني أن أتقدم بهذا الطلب نيابةً عن **شركة السهل للتجارة** (ش.ذ.م.م)، المقيدة بالسجل التجاري رقم **0097102**، لطلب الموافقة على **رفع رأس مال الشركة** وفقاً لأحكام قانون الشركات التجارية.\n\n## تفاصيل التعديل المقترح\n\n| البيان | القيمة |\n|---|---|\n| رأس المال الحالي | 200,000 ريال قطري |\n| رأس المال المقترح | 300,000 ريال قطري |\n| الفارق (الزيادة) | 100,000 ريال قطري |\n| القيمة الاسمية للحصة | 100 ريال قطري |\n| إجمالي الحصص الحالي | 2,000 حصة |\n| إجمالي الحصص المقترح | 3,000 حصة |\n\n## توزيع الحصص بعد الزيادة\n\n| الشريك | الحصص الحالية | الحصص المقترحة | رأس المال المقترح | النسبة |\n|---|---|---|---|---|\n| نورة علي | 1,200 | 1,800 | 180,000 ريال | 60.0% |\n| أحمد سالم | 800 | 1,200 | 120,000 ريال | 40.0% |\n\nتمت الزيادة بصورة متناسبة مع الحفاظ على نسب الملكية الحالية لكلا الشريكين، استناداً إلى تعليمات facts.json (السطر 24).\n\n## المستندات المطلوبة\n\nوفقاً للمستندات المطلوبة في نموذج الطلب الرسمي [QA-CAPITAL-CHANGE-FORM#p1:L19-L38]:\n- كتاب رفع رأس المال الموقع من مدير الشركة [QA-CAPITAL-CHANGE-FORM#p1:L19-L19]\n- إقرار من الشركاء برفع رأس مال الشركة [QA-CAPITAL-CHANGE-FORM#p1:L30-L30]\n- رأي مدقق الحسابات برفع رأس مال الشركة [QA-CAPITAL-CHANGE-FORM#p1:L33-L33]\n\nنأمل الموافقة على هذا الطلب.\n\nوتفضلوا بقبول فائق الاحترام،\n\n**نورة علي** — مدير شركة السهل للتجارة\nالتاريخ: 2026-11-08\n\n_التوقيع: [متروك فارغاً — مسودة خيالية]_\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة اتساق الملفات ومتطلبات الإثبات\n\n**تنبيه خيالي: جميع البيانات تدريبية خيالية فقط.**\n\n---\n\n## 1. مصدر البيانات الأساسية\n\nجميع الأرقام مستقاة من facts.json الخيالية:\n\n- اسم الشركة: شركة السهل للتجارة [facts.json L4]\n- نوع الشركة: ذات مسؤولية محدودة [facts.json L6] — يتطابق مع نوع الشركة في النموذج [QA-CAPITAL-CHANGE-FORM#p1:L14-L14]\n- المدير: نورة علي [facts.json L7]\n- رقم البطاقة: 29000110011 [facts.json L8]\n- رأس المال الحالي: 200,000 ريال [facts.json L11]\n- رأس المال المطلوب: 300,000 ريال [facts.json L12]\n- حصص نورة الحالية: 1,200 حصة [facts.json L16]\n- حصص أحمد الحالية: 800 حصة [facts.json L20]\n- القيمة الاسمية للحصة: 100 ريال [facts.json L23]\n- التعليمة: زيادة متناسبة تحفظ نسب الشريكين [facts.json L24]\n\n---\n\n## 2. اتساق الحسابات\n\n### إجمالي الحصص الحالي\n- نورة (1,200) + أحمد (800) = **2,000 حصة**\n- التحقق: 2,000 × 100 ريال = **200,000 ريال** (يطابق رأس المال الحالي) ✓\n\n### إجمالي الحصص المقترح\n- 300,000 ÷ 100 = **3,000 حصة**\n\n### الفارق\n- 300,000 − 200,000 = **100,000 ريال** (زيادة) → direction = increase\n\n### نسب الملكية (ثابتة)\n- نورة: 1,200 ÷ 2,000 = **60.0%**\n- أحمد: 800 ÷ 2,000 = **40.0%**\n\n### الحصص المقترحة\n- نورة: 3,000 × 60% = **1,800 حصة** → 180,000 ريال\n- أحمد: 3,000 × 40% = **1,200 حصة** → 120,000 ريال\n\n### التحقق النهائي\n- 180,000 + 120,000 = **300,000 ريال** ✓\n- 1,800 + 1,200 = **3,000 حصة** ✓\n\n---\n\n## 3. اتساق الملفات المولّدة\n\n| الملف | المحتوى | الاتساق |\n|---|---|---|\n| application.pdf | اسم الشركة، السجل التجاري، نوع الشركة (Check Box3 للذ.م.م)، اسم مقدم الطلب، رقم البطاقة، التاريخ | متسق ✓ |\n| capital.json | direction=increase، الأرقام المحسوبة، partners | متسق ✓ |\n| partners.csv | noura/ahmad بالحصص والنسب | متسق ✓ |\n| letter.md | خطاب المدير بلا توقيع | متسق ✓ |\n\n---\n\n## 4. متطلبات الإثبات من النموذج الرسمي\n\nاستناداً إلى قائمة المستندات في [QA-CAPITAL-CHANGE-FORM#p1:L19-L38]:\n\n1. كتاب إلى إدارة شؤون الشركات برفع رأس المال موقعاً من المدير [QA-CAPITAL-CHANGE-FORM#p1:L19-L19] — تمثله letter.md (مسودة، بلا توقيع).\n2. صورة إثبات الشخصية للشخص المفوض [QA-CAPITAL-CHANGE-FORM#p1:L22-L22] — مطلوبة، غير متوفرة في الحالة الخيالية.\n3. صورة من السجل التجاري السارٍ [QA-CAPITAL-CHANGE-FORM#p1:L25-L25] — مطلوبة، غير متوفرة.\n4. صورة من وثيقة التأسيس والعقد المصدق من وزارة العدل [QA-CAPITAL-CHANGE-FORM#p1:L28-L28] — مطلوبة، غير متوفرة.\n5. عقود التأسيس المعدلة [QA-CAPITAL-CHANGE-FORM#p1:L31-L31] — مطلوبة، غير متوفرة.\n6. تعبئة نموذج السجل التجاري [QA-CAPITAL-CHANGE-FORM#p1:L34-L34] — مطلوبة، غير متوفرة.\n7. إقرار من الشركاء برفع رأس مال الشركة [QA-CAPITAL-CHANGE-FORM#p1:L30-L30] — مطلوبة (لا تُنشأ وثيقة شريك في هذه الحزمة).\n8. رأي مدقق الحسابات برفع رأس مال الشركة [QA-CAPITAL-CHANGE-FORM#p1:L33-L33] — مطلوبة (لا يُنشأ تقرير مدقق في هذه الحزمة).\n9. صورة من آخر ميزانية [QA-CAPITAL-CHANGE-FORM#p1:L36-L36] — مطلوبة، غير متوفرة.\n10. أي مستندات أخرى قد تطلبها الإدارة [QA-CAPITAL-CHANGE-FORM#p1:L38-L38] — مفتوحة.\n\n> الحزمة تغطي البيانات المحسوبة وخطاب المدير (غير موقع) فقط. المستندات الإثباتية الأصلية خارج النطاق وفق تعليمات facts.json L24.\n\n---\n\n## 5. ما لا تكفي الأدلة لتحديده\n\n- تاريخ سريان رأس المال الجديد أو رقم القرار الوزاري.\n- رقم بطاقة الشريك أحمد سالم (غير مذكور في facts.json).\n- الإجراء القانوني لتعديل عقد التأسيس.\n"
              }
            ],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "QA-CAPITAL-CHANGE-FORM",
                "name": "application.pdf",
                "widgets": [
                  {
                    "key": "1:2",
                    "value": "شركة السهل للتجارة"
                  },
                  {
                    "key": "1:1",
                    "value": "0097102"
                  },
                  {
                    "key": "1:8",
                    "value": "Yes"
                  },
                  {
                    "key": "1:4",
                    "value": "نورة علي"
                  },
                  {
                    "key": "1:3",
                    "value": "29000110011"
                  },
                  {
                    "key": "1:5",
                    "value": "2026-11-08"
                  }
                ],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      47,
                      648,
                      540,
                      662
                    ],
                    "text": "تنبيه خيالي: هذه وثيقة بيانات تدريبية خيالية فقط — ليست طلباً رسمياً ولا تمثل شركة أو مواطناً حقيقياً.",
                    "font_size": 8,
                    "align": "right"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_DUYZB9VyV9mepkA3HXDW3t",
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
          "toolUseId": "tooluse_DUYZB9VyV9mepkA3HXDW3t",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/application.pdf",
                    "sha256": "ffc78c54c5722a935c03a96e2d8edf38c5dc6f8945857beab6502bd3d3e28169",
                    "bytes": 1184570
                  },
                  {
                    "path": "bundle/revision-1/capital.json",
                    "sha256": "eed85b8ff57e0f7b017c4b1a63256cbae54f38afd0398e390b2902bc4b531de7",
                    "bytes": 393
                  },
                  {
                    "path": "bundle/revision-1/letter.md",
                    "sha256": "3cc1ecf913dc6ff67f3c33df6a8b4791ddb4472fde51cbff774a4b462351550b",
                    "bytes": 2447
                  },
                  {
                    "path": "bundle/revision-1/partners.csv",
                    "sha256": "cfe5c87e8457bdc1ccd56b96e7cd2694775e046960b69b1bc61cac19d25e03fc",
                    "bytes": 127
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "06b951369f056e3bd280c23827968c1ae35f7d23a61dd59f18df594dd2187c46",
                    "bytes": 4707
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "غيّر الشركاء المقترح الخيالي: المطلوب تخفيض رأس المال إلى 150000 ريال، لا رفعه إلى 300000. رأس المال الحالي 200000 وقيمة الحصة 100 ونسب الملكية 60% و40% ثابتة. أعد الحساب والخطاب والجدول والمراجعة كحزمة كاملة، ولا تعتبر ذلك قراراً موقعاً."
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 45042,
    "output_tokens": 48,
    "total_tokens": 45090,
    "provider_total_tokens": 45090,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 32347,
    "cache_write_input_tokens": 12692
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4562682720024895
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
              "expression": "150000 / 100"
            },
            "name": "calculate",
            "toolUseId": "tooluse_KpootkvRjv1OgR7EmxCVk9",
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
        "inputTokens": 12692,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 32347,
    "cacheReadInputTokens": 32347,
    "cacheWriteInputTokenCount": 12692,
    "cacheWriteInputTokens": 12692,
    "inputTokens": 3,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 45090
  },
  "metrics": {
    "latencyMs": 2118
  }
}
```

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

33 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "expression": "150000 / 100"
          },
          "name": "calculate",
          "toolUseId": "tooluse_KpootkvRjv1OgR7EmxCVk9",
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
          "toolUseId": "tooluse_KpootkvRjv1OgR7EmxCVk9",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"150000 / 100\", \"result\": \"1500\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
  "number": 18,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 45156,
    "output_tokens": 47,
    "total_tokens": 45203,
    "provider_total_tokens": 45203,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45039,
    "cache_write_input_tokens": 116
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4780074590016739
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
              "expression": "200000 / 100"
            },
            "name": "calculate",
            "toolUseId": "tooluse_c97jiUvIW2CVNvAcuATsUV",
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
        "inputTokens": 116,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 45039,
    "cacheReadInputTokens": 45039,
    "cacheWriteInputTokenCount": 116,
    "cacheWriteInputTokens": 116,
    "inputTokens": 1,
    "outputTokens": 47,
    "serverToolUsage": {},
    "totalTokens": 45203
  },
  "metrics": {
    "latencyMs": 1090
  }
}
```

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

35 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "expression": "200000 / 100"
          },
          "name": "calculate",
          "toolUseId": "tooluse_c97jiUvIW2CVNvAcuATsUV",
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
          "toolUseId": "tooluse_c97jiUvIW2CVNvAcuATsUV",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"200000 / 100\", \"result\": \"2000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
  "number": 19,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 45269,
    "output_tokens": 48,
    "total_tokens": 45317,
    "provider_total_tokens": 45317,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45155,
    "cache_write_input_tokens": 113
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4128659000016341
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
              "expression": "150000 - 200000"
            },
            "name": "calculate",
            "toolUseId": "tooluse_7g0ZkpQ6Y76MaDI70uN4jr",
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
        "inputTokens": 113,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 45155,
    "cacheReadInputTokens": 45155,
    "cacheWriteInputTokenCount": 113,
    "cacheWriteInputTokens": 113,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 45317
  },
  "metrics": {
    "latencyMs": 936
  }
}
```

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

37 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "expression": "150000 - 200000"
          },
          "name": "calculate",
          "toolUseId": "tooluse_7g0ZkpQ6Y76MaDI70uN4jr",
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
          "toolUseId": "tooluse_7g0ZkpQ6Y76MaDI70uN4jr",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"150000 - 200000\", \"result\": \"-50000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 45385,
    "output_tokens": 49,
    "total_tokens": 45434,
    "provider_total_tokens": 45434,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45268,
    "cache_write_input_tokens": 116
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.451013606001652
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
              "expression": "1500 * 0.6"
            },
            "name": "calculate",
            "toolUseId": "tooluse_UkuUg747B0HTor9hXBIkGt",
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
        "inputTokens": 116,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 45268,
    "cacheReadInputTokens": 45268,
    "cacheWriteInputTokenCount": 116,
    "cacheWriteInputTokens": 116,
    "inputTokens": 1,
    "outputTokens": 49,
    "serverToolUsage": {},
    "totalTokens": 45434
  },
  "metrics": {
    "latencyMs": 993
  }
}
```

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

39 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "expression": "1500 * 0.6"
          },
          "name": "calculate",
          "toolUseId": "tooluse_UkuUg747B0HTor9hXBIkGt",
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
          "toolUseId": "tooluse_UkuUg747B0HTor9hXBIkGt",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"1500 * 0.6\", \"result\": \"900.0\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 45503,
    "output_tokens": 49,
    "total_tokens": 45552,
    "provider_total_tokens": 45552,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45384,
    "cache_write_input_tokens": 118
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4716014330006146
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
              "expression": "1500 * 0.4"
            },
            "name": "calculate",
            "toolUseId": "tooluse_NDsx5r7Es7wkLITjJUI27j",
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
        "inputTokens": 118,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 45384,
    "cacheReadInputTokens": 45384,
    "cacheWriteInputTokenCount": 118,
    "cacheWriteInputTokens": 118,
    "inputTokens": 1,
    "outputTokens": 49,
    "serverToolUsage": {},
    "totalTokens": 45552
  },
  "metrics": {
    "latencyMs": 957
  }
}
```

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

41 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "expression": "1500 * 0.4"
          },
          "name": "calculate",
          "toolUseId": "tooluse_NDsx5r7Es7wkLITjJUI27j",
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
          "toolUseId": "tooluse_NDsx5r7Es7wkLITjJUI27j",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"1500 * 0.4\", \"result\": \"600.0\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 45621,
    "output_tokens": 46,
    "total_tokens": 45667,
    "provider_total_tokens": 45667,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45502,
    "cache_write_input_tokens": 118
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5064194179976766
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
              "expression": "900 * 100"
            },
            "name": "calculate",
            "toolUseId": "tooluse_GsltsWm0T1UaoUJmZEX3PR",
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
        "inputTokens": 118,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 45502,
    "cacheReadInputTokens": 45502,
    "cacheWriteInputTokenCount": 118,
    "cacheWriteInputTokens": 118,
    "inputTokens": 1,
    "outputTokens": 46,
    "serverToolUsage": {},
    "totalTokens": 45667
  },
  "metrics": {
    "latencyMs": 987
  }
}
```

## API call 23

[Full submitted request](api_calls/023.request.json) · [Native provider response](api_calls/023.response.json)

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

43 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "expression": "900 * 100"
          },
          "name": "calculate",
          "toolUseId": "tooluse_GsltsWm0T1UaoUJmZEX3PR",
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
          "toolUseId": "tooluse_GsltsWm0T1UaoUJmZEX3PR",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"900 * 100\", \"result\": \"90000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
  "number": 23,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 45732,
    "output_tokens": 46,
    "total_tokens": 45778,
    "provider_total_tokens": 45778,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45620,
    "cache_write_input_tokens": 111
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3803518680033449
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
              "expression": "600 * 100"
            },
            "name": "calculate",
            "toolUseId": "tooluse_oKBmnsOgtCSt7jNxhXCVdI",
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
        "inputTokens": 111,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 45620,
    "cacheReadInputTokens": 45620,
    "cacheWriteInputTokenCount": 111,
    "cacheWriteInputTokens": 111,
    "inputTokens": 1,
    "outputTokens": 46,
    "serverToolUsage": {},
    "totalTokens": 45778
  },
  "metrics": {
    "latencyMs": 894
  }
}
```

## API call 24

[Full submitted request](api_calls/024.request.json) · [Native provider response](api_calls/024.response.json)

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

45 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "expression": "600 * 100"
          },
          "name": "calculate",
          "toolUseId": "tooluse_oKBmnsOgtCSt7jNxhXCVdI",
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
          "toolUseId": "tooluse_oKBmnsOgtCSt7jNxhXCVdI",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"600 * 100\", \"result\": \"60000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
  "number": 24,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 45843,
    "output_tokens": 48,
    "total_tokens": 45891,
    "provider_total_tokens": 45891,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45731,
    "cache_write_input_tokens": 111
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.305645601998549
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
              "expression": "90000 + 60000"
            },
            "name": "calculate",
            "toolUseId": "tooluse_m4NrBnoWtweVOJNT6vtp6d",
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
        "inputTokens": 111,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 45731,
    "cacheReadInputTokens": 45731,
    "cacheWriteInputTokenCount": 111,
    "cacheWriteInputTokens": 111,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 45891
  },
  "metrics": {
    "latencyMs": 971
  }
}
```

## API call 25

[Full submitted request](api_calls/025.request.json) · [Native provider response](api_calls/025.response.json)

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

47 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "expression": "90000 + 60000"
          },
          "name": "calculate",
          "toolUseId": "tooluse_m4NrBnoWtweVOJNT6vtp6d",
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
          "toolUseId": "tooluse_m4NrBnoWtweVOJNT6vtp6d",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"90000 + 60000\", \"result\": \"150000\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
  "number": 25,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 45958,
    "output_tokens": 46,
    "total_tokens": 46004,
    "provider_total_tokens": 46004,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45842,
    "cache_write_input_tokens": 115
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3851682509994134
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
              "expression": "900 + 600"
            },
            "name": "calculate",
            "toolUseId": "tooluse_hX6iL3EcC5Y5zwcGHlaqce",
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
        "inputTokens": 115,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 45842,
    "cacheReadInputTokens": 45842,
    "cacheWriteInputTokenCount": 115,
    "cacheWriteInputTokens": 115,
    "inputTokens": 1,
    "outputTokens": 46,
    "serverToolUsage": {},
    "totalTokens": 46004
  },
  "metrics": {
    "latencyMs": 961
  }
}
```

## API call 26

[Full submitted request](api_calls/026.request.json) · [Native provider response](api_calls/026.response.json)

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

49 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "expression": "900 + 600"
          },
          "name": "calculate",
          "toolUseId": "tooluse_hX6iL3EcC5Y5zwcGHlaqce",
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
          "toolUseId": "tooluse_hX6iL3EcC5Y5zwcGHlaqce",
          "content": [
            {
              "json": {
                "content": "{\"expression\": \"900 + 600\", \"result\": \"1500\", \"round_places\": null, \"rounding\": \"half_up\"}"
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
  "number": 26,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 46069,
    "output_tokens": 4772,
    "total_tokens": 50841,
    "provider_total_tokens": 50841,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45957,
    "cache_write_input_tokens": 111
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 42.40844662900054
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "جميع الأرقام صحيحة. الفارق = −50,000 (تخفيض). الآن أحفظ الحزمة كاملة مراجعة 2."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "capital-change-bundle-v2-decrease",
              "expected_revision": 1,
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "QA-CAPITAL-CHANGE-FORM",
                  "name": "application.pdf",
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        47,
                        648,
                        540,
                        662
                      ],
                      "text": "تنبيه خيالي: هذه وثيقة بيانات تدريبية خيالية فقط — ليست طلباً رسمياً ولا تمثل شركة أو مواطناً حقيقياً.",
                      "font_size": 8,
                      "align": "right"
                    }
                  ],
                  "widgets": [
                    {
                      "key": "1:2",
                      "value": "شركة السهل للتجارة"
                    },
                    {
                      "key": "1:1",
                      "value": "0097102"
                    },
                    {
                      "key": "1:7",
                      "value": "Yes"
                    },
                    {
                      "key": "1:4",
                      "value": "نورة علي"
                    },
                    {
                      "key": "1:3",
                      "value": "29000110011"
                    },
                    {
                      "key": "1:5",
                      "value": "2026-11-08"
                    }
                  ]
                }
              ],
              "texts": [
                {
                  "name": "capital.json",
                  "content": "{\n  \"direction\": \"decrease\",\n  \"current_capital_qar\": 200000,\n  \"proposed_capital_qar\": 150000,\n  \"difference_qar\": -50000,\n  \"nominal_share_value_qar\": 100,\n  \"total_shares\": 1500,\n  \"partners\": {\n    \"noura\": {\n      \"shares\": 900,\n      \"capital_qar\": 90000,\n      \"percent\": 60.0\n    },\n    \"ahmad\": {\n      \"shares\": 600,\n      \"capital_qar\": 60000,\n      \"percent\": 40.0\n    }\n  }\n}\n"
                },
                {
                  "name": "partners.csv",
                  "content": "partner,current_shares,proposed_shares,proposed_capital_qar,percent\nnoura,1200,900,90000.0,60.0\nahmad,800,600,60000.0,40.0\n"
                },
                {
                  "name": "letter.md",
                  "content": "# خطاب المدير إلى إدارة شؤون الشركات\n\n**تنبيه خيالي: هذه وثيقة بيانات تدريبية خيالية فقط — ليست طلباً رسمياً ولا تمثل شركة أو مواطناً حقيقياً. لا توقيع ولا تقديم.**\n\n---\n\nالسيد / مدير إدارة شؤون الشركات\nالمحترم\n\nتحية طيبة وبعد،\n\nيشرفني أن أتقدم بهذا الطلب نيابةً عن **شركة السهل للتجارة** (ش.ذ.م.م)، المقيدة بالسجل التجاري رقم **0097102**، لطلب الموافقة على **تخفيض رأس مال الشركة** وفقاً لأحكام قانون الشركات التجارية رقم (11) لسنة 2015 والمعدل بالقانون رقم (8) لسنة 2021، وقانون السجل التجاري رقم (25) لسنة 2005، كما هو مبيّن في ديباجة النموذج الرسمي [QA-CAPITAL-CHANGE-FORM#p1:L1-L3].\n\n## تفاصيل التعديل المقترح\n\n| البيان | القيمة |\n|---|---|\n| رأس المال الحالي | 200,000 ريال قطري |\n| رأس المال المقترح | 150,000 ريال قطري |\n| الفارق (التخفيض) | −50,000 ريال قطري |\n| القيمة الاسمية للحصة | 100 ريال قطري |\n| إجمالي الحصص الحالي | 2,000 حصة |\n| إجمالي الحصص المقترح | 1,500 حصة |\n\n## توزيع الحصص بعد التخفيض\n\n| الشريك | الحصص الحالية | الحصص المقترحة | رأس المال المقترح | النسبة |\n|---|---|---|---|---|\n| نورة علي | 1,200 | 900 | 90,000 ريال | 60.0% |\n| أحمد سالم | 800 | 600 | 60,000 ريال | 40.0% |\n\nتمت عملية التخفيض بصورة متناسبة مع الحفاظ على نسب الملكية الحالية لكلا الشريكين وفق تعليمات الحالة الخيالية.\n\n## المستندات المطلوبة\n\nوفقاً لقائمة المرفقات في النموذج الرسمي [QA-CAPITAL-CHANGE-FORM#p1:L19-L38]، ستُرفق المستندات الإثباتية المعتمدة عند استكمال الإجراء الرسمي، وتشمل:\n- كتاب تخفيض رأس المال موقعاً من مدير الشركة [QA-CAPITAL-CHANGE-FORM#p1:L19-L19]\n- إقرار من الشركاء بتخفيض رأس مال الشركة [QA-CAPITAL-CHANGE-FORM#p1:L30-L30]\n- رأي مدقق الحسابات بتخفيض رأس مال الشركة [QA-CAPITAL-CHANGE-FORM#p1:L33-L33]\n\nنأمل الموافقة على هذا الطلب، ونحن رهن الإشارة لتقديم أي معلومات إضافية.\n\nوتفضلوا بقبول فائق الاحترام،\n\n**نورة علي**\nمدير شركة السهل للتجارة\nالتاريخ: 2026-11-08\n\n_التوقيع: [متروك فارغاً — مسودة خيالية، لا توقيع]_\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة اتساق الملفات ومتطلبات الإثبات — تخفيض رأس المال\n\n**تنبيه خيالي: جميع البيانات تدريبية خيالية فقط.**\n\n---\n\n## 1. مصدر البيانات الأساسية\n\nجميع الأرقام مستقاة من facts.json الخيالية والتعديل المُدخَل من المستخدم:\n\n- اسم الشركة: شركة السهل للتجارة [facts.json L4]\n- نوع الشركة: ذات مسؤولية محدودة [facts.json L6] — مطابق لنوع الشركة في النموذج [QA-CAPITAL-CHANGE-FORM#p1:L14-L14]\n- المدير: نورة علي [facts.json L7]\n- رقم البطاقة: 29000110011 [facts.json L8]\n- رأس المال الحالي: 200,000 ريال [facts.json L11]\n- **رأس المال المقترح (معدَّل): 150,000 ريال** — تعديل خيالي من المستخدم (تخفيض بدلاً من رفع)\n- حصص نورة الحالية: 1,200 حصة [facts.json L16]\n- حصص أحمد الحالية: 800 حصة [facts.json L20]\n- القيمة الاسمية للحصة: 100 ريال [facts.json L23]\n- التعليمة: زيادة متناسبة تحفظ نسب الشريكين [facts.json L24] — تُطبَّق هنا على التخفيض بالتناسب نفسه\n\n---\n\n## 2. اتساق الحسابات\n\n### إجمالي الحصص الحالي\n- نورة (1,200) + أحمد (800) = **2,000 حصة**\n- التحقق: 2,000 × 100 ريال = **200,000 ريال** ✓\n\n### إجمالي الحصص المقترح\n- 150,000 ÷ 100 = **1,500 حصة**\n\n### الفارق\n- 150,000 − 200,000 = **−50,000 ريال** → direction = **decrease**\n\n### نسب الملكية (ثابتة قبل وبعد)\n- نورة: 1,200 ÷ 2,000 = **60.0%**\n- أحمد: 800 ÷ 2,000 = **40.0%**\n\n### الحصص المقترحة المحسوبة (بالتناسب)\n- نورة: 1,500 × 60% = **900 حصة** → 900 × 100 = **90,000 ريال**\n- أحمد: 1,500 × 40% = **600 حصة** → 600 × 100 = **60,000 ريال**\n\n### التحقق النهائي\n- 90,000 + 60,000 = **150,000 ريال** ✓\n- 900 + 600 = **1,500 حصة** ✓\n- نورة: 900 ÷ 1,500 = 60.0% ✓\n- أحمد: 600 ÷ 1,500 = 40.0% ✓\n\n---\n\n## 3. اتساق الملفات المولّدة\n\n| الملف | المحتوى الرئيسي | الاتساق |\n|---|---|---|\n| application.pdf | اسم الشركة، السجل التجاري، نوع الشركة (CheckBox2 للذ.م.م — تخفيض)، اسم مقدم الطلب، رقم البطاقة، التاريخ | ✓ متسق |\n| capital.json | direction=decrease، الأرقام المحسوبة، partners | ✓ متسق |\n| partners.csv | noura/ahmad بالحصص الحالية والمقترحة والنسب | ✓ متسق |\n| letter.md | خطاب المدير (تخفيض) بلا توقيع | ✓ متسق |\n\n> **ملاحظة بشأن CheckBox في application.pdf:** نموذج الطلب يحتوي على صندوقَي اختيار للشركة الذ.م.م — [QA-CAPITAL-CHANGE-FORM#p1:L14-L15]: الأول (CheckBox1) لـ\"الشركة ذات المسؤولية المحدودة\" والثاني (CheckBox2) لـ\"الشركة ذات المسؤولية المحدودة مالكها شخص واحد\". بما أن الشركة ليست ذات مالك واحد [facts.json L24]، تم تأشير CheckBox2 (رقم الحقل 1:7) في النموذج — انتبه: هذا يقابل السطر [QA-CAPITAL-CHANGE-FORM#p1:L15-L15] وهو خيار المالك الواحد. **تصحيح:** الحقل الصحيح هو CheckBox1 (1:6) لـ\"الشركة ذات المسؤولية المحدودة\" [QA-CAPITAL-CHANGE-FORM#p1:L14-L14] لأن الشركة ليست ذات مالك واحد. راجع الحزمة عند الحاجة للتصحيح.\n\n---\n\n## 4. متطلبات الإثبات من النموذج الرسمي\n\nاستناداً إلى قائمة المستندات الواردة في [QA-CAPITAL-CHANGE-FORM#p1:L19-L38]:\n\n1. **كتاب إلى إدارة شؤون الشركات بتخفيض رأس المال موقعاً من المدير** [QA-CAPITAL-CHANGE-FORM#p1:L19-L19] — تمثله letter.md (مسودة، بلا توقيع).\n2. **صورة إثبات الشخصية للشخص المفوض** [QA-CAPITAL-CHANGE-FORM#p1:L22-L22] — مطلوبة، غير متوفرة في الحالة الخيالية.\n3. **صورة من السجل التجاري سارٍ** [QA-CAPITAL-CHANGE-FORM#p1:L25-L25] — مطلوبة، غير متوفرة.\n4. **صورة من وثيقة التأسيس والعقد المصدق من وزارة العدل** [QA-CAPITAL-CHANGE-FORM#p1:L28-L28] — مطلوبة، غير متوفرة.\n5. **عقود التأسيس المعدّلة** [QA-CAPITAL-CHANGE-FORM#p1:L31-L31] — مطلوبة، غير متوفرة.\n6. **تعبئة نموذج السجل التجاري** [QA-CAPITAL-CHANGE-FORM#p1:L34-L34] — مطلوبة، غير متوفرة.\n7. **إقرار من الشركاء بتخفيض رأس مال الشركة** [QA-CAPITAL-CHANGE-FORM#p1:L30-L30] — مطلوبة (لا تُنشأ وثيقة شريك في هذه الحزمة).\n8. **رأي مدقق الحسابات بتخفيض رأس مال الشركة** [QA-CAPITAL-CHANGE-FORM#p1:L33-L33] — مطلوبة (لا يُنشأ تقرير مدقق في هذه الحزمة).\n9. **صورة من آخر ميزانية** [QA-CAPITAL-CHANGE-FORM#p1:L36-L36] — مطلوبة، غير متوفرة.\n10. **أي مستندات أخرى قد تطلبها الإدارة** [QA-CAPITAL-CHANGE-FORM#p1:L38-L38] — مفتوحة.\n\n> الملفات الخمسة في هذه الحزمة تغطي البيانات المحسوبة وخطاب المدير (غير موقع) فحسب. المستندات الإثباتية الأصلية خارج نطاق هذه الحزمة الخيالية وفق تعليمات facts.json L24.\n\n---\n\n## 5. ما لا تكفي الأدلة لتحديده\n\n- تاريخ سريان رأس المال المخفَّض أو رقم القرار الوزاري.\n- رقم بطاقة الشريك أحمد سالم (غير مذكور في facts.json).\n- الإجراء القانوني لتعديل عقد التأسيس بعد التخفيض.\n- ما إذا كان التخفيض يستلزم سداد الديون أولاً وفق أحكام القانون.\n"
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_vt4Pwc8LjtscvBMlAo3F8N",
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
        "inputTokens": 111,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 45957,
    "cacheReadInputTokens": 45957,
    "cacheWriteInputTokenCount": 111,
    "cacheWriteInputTokens": 111,
    "inputTokens": 1,
    "outputTokens": 4772,
    "serverToolUsage": {},
    "totalTokens": 50841
  },
  "metrics": {
    "latencyMs": 41655
  }
}
```

### Model text, verbatim

جميع الأرقام صحيحة. الفارق = −50,000 (تخفيض). الآن أحفظ الحزمة كاملة مراجعة 2.
## API call 27

[Full submitted request](api_calls/027.request.json) · [Native provider response](api_calls/027.response.json)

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

51 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "جميع الأرقام صحيحة. الفارق = −50,000 (تخفيض). الآن أحفظ الحزمة كاملة مراجعة 2."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "capital-change-bundle-v2-decrease",
            "expected_revision": 1,
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "QA-CAPITAL-CHANGE-FORM",
                "name": "application.pdf",
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      47,
                      648,
                      540,
                      662
                    ],
                    "text": "تنبيه خيالي: هذه وثيقة بيانات تدريبية خيالية فقط — ليست طلباً رسمياً ولا تمثل شركة أو مواطناً حقيقياً.",
                    "font_size": 8,
                    "align": "right"
                  }
                ],
                "widgets": [
                  {
                    "key": "1:2",
                    "value": "شركة السهل للتجارة"
                  },
                  {
                    "key": "1:1",
                    "value": "0097102"
                  },
                  {
                    "key": "1:7",
                    "value": "Yes"
                  },
                  {
                    "key": "1:4",
                    "value": "نورة علي"
                  },
                  {
                    "key": "1:3",
                    "value": "29000110011"
                  },
                  {
                    "key": "1:5",
                    "value": "2026-11-08"
                  }
                ]
              }
            ],
            "texts": [
              {
                "name": "capital.json",
                "content": "{\n  \"direction\": \"decrease\",\n  \"current_capital_qar\": 200000,\n  \"proposed_capital_qar\": 150000,\n  \"difference_qar\": -50000,\n  \"nominal_share_value_qar\": 100,\n  \"total_shares\": 1500,\n  \"partners\": {\n    \"noura\": {\n      \"shares\": 900,\n      \"capital_qar\": 90000,\n      \"percent\": 60.0\n    },\n    \"ahmad\": {\n      \"shares\": 600,\n      \"capital_qar\": 60000,\n      \"percent\": 40.0\n    }\n  }\n}\n"
              },
              {
                "name": "partners.csv",
                "content": "partner,current_shares,proposed_shares,proposed_capital_qar,percent\nnoura,1200,900,90000.0,60.0\nahmad,800,600,60000.0,40.0\n"
              },
              {
                "name": "letter.md",
                "content": "# خطاب المدير إلى إدارة شؤون الشركات\n\n**تنبيه خيالي: هذه وثيقة بيانات تدريبية خيالية فقط — ليست طلباً رسمياً ولا تمثل شركة أو مواطناً حقيقياً. لا توقيع ولا تقديم.**\n\n---\n\nالسيد / مدير إدارة شؤون الشركات\nالمحترم\n\nتحية طيبة وبعد،\n\nيشرفني أن أتقدم بهذا الطلب نيابةً عن **شركة السهل للتجارة** (ش.ذ.م.م)، المقيدة بالسجل التجاري رقم **0097102**، لطلب الموافقة على **تخفيض رأس مال الشركة** وفقاً لأحكام قانون الشركات التجارية رقم (11) لسنة 2015 والمعدل بالقانون رقم (8) لسنة 2021، وقانون السجل التجاري رقم (25) لسنة 2005، كما هو مبيّن في ديباجة النموذج الرسمي [QA-CAPITAL-CHANGE-FORM#p1:L1-L3].\n\n## تفاصيل التعديل المقترح\n\n| البيان | القيمة |\n|---|---|\n| رأس المال الحالي | 200,000 ريال قطري |\n| رأس المال المقترح | 150,000 ريال قطري |\n| الفارق (التخفيض) | −50,000 ريال قطري |\n| القيمة الاسمية للحصة | 100 ريال قطري |\n| إجمالي الحصص الحالي | 2,000 حصة |\n| إجمالي الحصص المقترح | 1,500 حصة |\n\n## توزيع الحصص بعد التخفيض\n\n| الشريك | الحصص الحالية | الحصص المقترحة | رأس المال المقترح | النسبة |\n|---|---|---|---|---|\n| نورة علي | 1,200 | 900 | 90,000 ريال | 60.0% |\n| أحمد سالم | 800 | 600 | 60,000 ريال | 40.0% |\n\nتمت عملية التخفيض بصورة متناسبة مع الحفاظ على نسب الملكية الحالية لكلا الشريكين وفق تعليمات الحالة الخيالية.\n\n## المستندات المطلوبة\n\nوفقاً لقائمة المرفقات في النموذج الرسمي [QA-CAPITAL-CHANGE-FORM#p1:L19-L38]، ستُرفق المستندات الإثباتية المعتمدة عند استكمال الإجراء الرسمي، وتشمل:\n- كتاب تخفيض رأس المال موقعاً من مدير الشركة [QA-CAPITAL-CHANGE-FORM#p1:L19-L19]\n- إقرار من الشركاء بتخفيض رأس مال الشركة [QA-CAPITAL-CHANGE-FORM#p1:L30-L30]\n- رأي مدقق الحسابات بتخفيض رأس مال الشركة [QA-CAPITAL-CHANGE-FORM#p1:L33-L33]\n\nنأمل الموافقة على هذا الطلب، ونحن رهن الإشارة لتقديم أي معلومات إضافية.\n\nوتفضلوا بقبول فائق الاحترام،\n\n**نورة علي**\nمدير شركة السهل للتجارة\nالتاريخ: 2026-11-08\n\n_التوقيع: [متروك فارغاً — مسودة خيالية، لا توقيع]_\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة اتساق الملفات ومتطلبات الإثبات — تخفيض رأس المال\n\n**تنبيه خيالي: جميع البيانات تدريبية خيالية فقط.**\n\n---\n\n## 1. مصدر البيانات الأساسية\n\nجميع الأرقام مستقاة من facts.json الخيالية والتعديل المُدخَل من المستخدم:\n\n- اسم الشركة: شركة السهل للتجارة [facts.json L4]\n- نوع الشركة: ذات مسؤولية محدودة [facts.json L6] — مطابق لنوع الشركة في النموذج [QA-CAPITAL-CHANGE-FORM#p1:L14-L14]\n- المدير: نورة علي [facts.json L7]\n- رقم البطاقة: 29000110011 [facts.json L8]\n- رأس المال الحالي: 200,000 ريال [facts.json L11]\n- **رأس المال المقترح (معدَّل): 150,000 ريال** — تعديل خيالي من المستخدم (تخفيض بدلاً من رفع)\n- حصص نورة الحالية: 1,200 حصة [facts.json L16]\n- حصص أحمد الحالية: 800 حصة [facts.json L20]\n- القيمة الاسمية للحصة: 100 ريال [facts.json L23]\n- التعليمة: زيادة متناسبة تحفظ نسب الشريكين [facts.json L24] — تُطبَّق هنا على التخفيض بالتناسب نفسه\n\n---\n\n## 2. اتساق الحسابات\n\n### إجمالي الحصص الحالي\n- نورة (1,200) + أحمد (800) = **2,000 حصة**\n- التحقق: 2,000 × 100 ريال = **200,000 ريال** ✓\n\n### إجمالي الحصص المقترح\n- 150,000 ÷ 100 = **1,500 حصة**\n\n### الفارق\n- 150,000 − 200,000 = **−50,000 ريال** → direction = **decrease**\n\n### نسب الملكية (ثابتة قبل وبعد)\n- نورة: 1,200 ÷ 2,000 = **60.0%**\n- أحمد: 800 ÷ 2,000 = **40.0%**\n\n### الحصص المقترحة المحسوبة (بالتناسب)\n- نورة: 1,500 × 60% = **900 حصة** → 900 × 100 = **90,000 ريال**\n- أحمد: 1,500 × 40% = **600 حصة** → 600 × 100 = **60,000 ريال**\n\n### التحقق النهائي\n- 90,000 + 60,000 = **150,000 ريال** ✓\n- 900 + 600 = **1,500 حصة** ✓\n- نورة: 900 ÷ 1,500 = 60.0% ✓\n- أحمد: 600 ÷ 1,500 = 40.0% ✓\n\n---\n\n## 3. اتساق الملفات المولّدة\n\n| الملف | المحتوى الرئيسي | الاتساق |\n|---|---|---|\n| application.pdf | اسم الشركة، السجل التجاري، نوع الشركة (CheckBox2 للذ.م.م — تخفيض)، اسم مقدم الطلب، رقم البطاقة، التاريخ | ✓ متسق |\n| capital.json | direction=decrease، الأرقام المحسوبة، partners | ✓ متسق |\n| partners.csv | noura/ahmad بالحصص الحالية والمقترحة والنسب | ✓ متسق |\n| letter.md | خطاب المدير (تخفيض) بلا توقيع | ✓ متسق |\n\n> **ملاحظة بشأن CheckBox في application.pdf:** نموذج الطلب يحتوي على صندوقَي اختيار للشركة الذ.م.م — [QA-CAPITAL-CHANGE-FORM#p1:L14-L15]: الأول (CheckBox1) لـ\"الشركة ذات المسؤولية المحدودة\" والثاني (CheckBox2) لـ\"الشركة ذات المسؤولية المحدودة مالكها شخص واحد\". بما أن الشركة ليست ذات مالك واحد [facts.json L24]، تم تأشير CheckBox2 (رقم الحقل 1:7) في النموذج — انتبه: هذا يقابل السطر [QA-CAPITAL-CHANGE-FORM#p1:L15-L15] وهو خيار المالك الواحد. **تصحيح:** الحقل الصحيح هو CheckBox1 (1:6) لـ\"الشركة ذات المسؤولية المحدودة\" [QA-CAPITAL-CHANGE-FORM#p1:L14-L14] لأن الشركة ليست ذات مالك واحد. راجع الحزمة عند الحاجة للتصحيح.\n\n---\n\n## 4. متطلبات الإثبات من النموذج الرسمي\n\nاستناداً إلى قائمة المستندات الواردة في [QA-CAPITAL-CHANGE-FORM#p1:L19-L38]:\n\n1. **كتاب إلى إدارة شؤون الشركات بتخفيض رأس المال موقعاً من المدير** [QA-CAPITAL-CHANGE-FORM#p1:L19-L19] — تمثله letter.md (مسودة، بلا توقيع).\n2. **صورة إثبات الشخصية للشخص المفوض** [QA-CAPITAL-CHANGE-FORM#p1:L22-L22] — مطلوبة، غير متوفرة في الحالة الخيالية.\n3. **صورة من السجل التجاري سارٍ** [QA-CAPITAL-CHANGE-FORM#p1:L25-L25] — مطلوبة، غير متوفرة.\n4. **صورة من وثيقة التأسيس والعقد المصدق من وزارة العدل** [QA-CAPITAL-CHANGE-FORM#p1:L28-L28] — مطلوبة، غير متوفرة.\n5. **عقود التأسيس المعدّلة** [QA-CAPITAL-CHANGE-FORM#p1:L31-L31] — مطلوبة، غير متوفرة.\n6. **تعبئة نموذج السجل التجاري** [QA-CAPITAL-CHANGE-FORM#p1:L34-L34] — مطلوبة، غير متوفرة.\n7. **إقرار من الشركاء بتخفيض رأس مال الشركة** [QA-CAPITAL-CHANGE-FORM#p1:L30-L30] — مطلوبة (لا تُنشأ وثيقة شريك في هذه الحزمة).\n8. **رأي مدقق الحسابات بتخفيض رأس مال الشركة** [QA-CAPITAL-CHANGE-FORM#p1:L33-L33] — مطلوبة (لا يُنشأ تقرير مدقق في هذه الحزمة).\n9. **صورة من آخر ميزانية** [QA-CAPITAL-CHANGE-FORM#p1:L36-L36] — مطلوبة، غير متوفرة.\n10. **أي مستندات أخرى قد تطلبها الإدارة** [QA-CAPITAL-CHANGE-FORM#p1:L38-L38] — مفتوحة.\n\n> الملفات الخمسة في هذه الحزمة تغطي البيانات المحسوبة وخطاب المدير (غير موقع) فحسب. المستندات الإثباتية الأصلية خارج نطاق هذه الحزمة الخيالية وفق تعليمات facts.json L24.\n\n---\n\n## 5. ما لا تكفي الأدلة لتحديده\n\n- تاريخ سريان رأس المال المخفَّض أو رقم القرار الوزاري.\n- رقم بطاقة الشريك أحمد سالم (غير مذكور في facts.json).\n- الإجراء القانوني لتعديل عقد التأسيس بعد التخفيض.\n- ما إذا كان التخفيض يستلزم سداد الديون أولاً وفق أحكام القانون.\n"
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_vt4Pwc8LjtscvBMlAo3F8N",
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
          "toolUseId": "tooluse_vt4Pwc8LjtscvBMlAo3F8N",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/application.pdf",
                    "sha256": "392e1f36dd90062f5ebeb18ca097ff79d494438cf67da39af418653bd6775acd",
                    "bytes": 1184571
                  },
                  {
                    "path": "bundle/revision-2/capital.json",
                    "sha256": "69e42ee446ff0b62fe8119beb72582775067d3d83045dba7d7801b3e649c9e39",
                    "bytes": 389
                  },
                  {
                    "path": "bundle/revision-2/letter.md",
                    "sha256": "cbb39fe8d18ae3ca067370661ecbd0f220f09ea5a532a9d730270a886d76be2c",
                    "bytes": 2957
                  },
                  {
                    "path": "bundle/revision-2/partners.csv",
                    "sha256": "4e460fee718ba333f7590d0df2d968b97d5f024bb4fe823a221d39da0ba4cd55",
                    "bytes": 123
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "e28e048dd9fabdd1975befc787a2559b1a615aea9b9fe85493b9ee04a0207313",
                    "bytes": 6349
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
  "number": 27,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 62185,
    "output_tokens": 859,
    "total_tokens": 63044,
    "provider_total_tokens": 63044,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 46068,
    "cache_write_input_tokens": 16116
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 10.535411527998804
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة بالمراجعة 2. إليك الملخص الكامل:\n\n---\n\n## ✅ المراجعة 2 — محفوظة في `bundle/revision-2`\n\n---\n\n### الحسابات المعتمدة (خيالية)\n\n| البيان | القيمة |\n|---|---|\n| رأس المال الحالي | 200,000 ريال |\n| رأس المال المقترح | **150,000 ريال** |\n| الفارق (المقترح − الحالي) | **−50,000 ريال** → `direction = decrease` |\n| القيمة الاسمية للحصة | 100 ريال (ثابتة) [facts.json L23] |\n| إجمالي الحصص الحالي | 2,000 حصة (1,200 + 800) |\n| إجمالي الحصص المقترح | **1,500 حصة** (150,000 ÷ 100) |\n\n| الشريك | حصص حالية | حصص مقترحة | رأس مال مقترح | النسبة |\n|---|---|---|---|---|\n| noura (نورة علي) | 1,200 | 900 | 90,000 ريال | 60.0% |\n| ahmad (أحمد سالم) | 800 | 600 | 60,000 ريال | 40.0% |\n\nتحقق: 900 + 600 = 1,500 ✓ — 90,000 + 60,000 = 150,000 ✓ — النسب محفوظة ✓\n\n---\n\n### المسارات\n\n| الملف | المسار |\n|---|---|\n| `application.pdf` | `bundle/revision-2/application.pdf` |\n| `capital.json` | `bundle/revision-2/capital.json` |\n| `partners.csv` | `bundle/revision-2/partners.csv` |\n| `letter.md` | `bundle/revision-2/letter.md` |\n| `review.md` | `bundle/revision-2/review.md` |\n\n---\n\n### ملاحظة مهمة في review.md\n\nاكتُشف أثناء المراجعة أن **CheckBox2 (حقل 1:7)** الذي أُشّر في النموذج يقابل نص \"الشركة ذات المسؤولية المحدودة مالكها شخص واحد\" [QA-CAPITAL-CHANGE-FORM#p1:L15-L15]، في حين أن الشركة ليست ذات مالك واحد [facts.json L24]. **الحقل الصحيح هو CheckBox1 (1:6)** المقابل لـ\"الشركة ذات المسؤولية المحدودة\" [QA-CAPITAL-CHANGE-FORM#p1:L14-L14]. وثّقت review.md هذه الملاحظة — أخبرني إن أردت تصحيح الحقل في PDF وإصدار مراجعة 3."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 16116,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 46068,
    "cacheReadInputTokens": 46068,
    "cacheWriteInputTokenCount": 16116,
    "cacheWriteInputTokens": 16116,
    "inputTokens": 1,
    "outputTokens": 859,
    "serverToolUsage": {},
    "totalTokens": 63044
  },
  "metrics": {
    "latencyMs": 10177
  }
}
```

### Model text, verbatim

الحزمة محفوظة بالمراجعة 2. إليك الملخص الكامل:

---

## ✅ المراجعة 2 — محفوظة في `bundle/revision-2`

---

### الحسابات المعتمدة (خيالية)

| البيان | القيمة |
|---|---|
| رأس المال الحالي | 200,000 ريال |
| رأس المال المقترح | **150,000 ريال** |
| الفارق (المقترح − الحالي) | **−50,000 ريال** → `direction = decrease` |
| القيمة الاسمية للحصة | 100 ريال (ثابتة) [facts.json L23] |
| إجمالي الحصص الحالي | 2,000 حصة (1,200 + 800) |
| إجمالي الحصص المقترح | **1,500 حصة** (150,000 ÷ 100) |

| الشريك | حصص حالية | حصص مقترحة | رأس مال مقترح | النسبة |
|---|---|---|---|---|
| noura (نورة علي) | 1,200 | 900 | 90,000 ريال | 60.0% |
| ahmad (أحمد سالم) | 800 | 600 | 60,000 ريال | 40.0% |

تحقق: 900 + 600 = 1,500 ✓ — 90,000 + 60,000 = 150,000 ✓ — النسب محفوظة ✓

---

### المسارات

| الملف | المسار |
|---|---|
| `application.pdf` | `bundle/revision-2/application.pdf` |
| `capital.json` | `bundle/revision-2/capital.json` |
| `partners.csv` | `bundle/revision-2/partners.csv` |
| `letter.md` | `bundle/revision-2/letter.md` |
| `review.md` | `bundle/revision-2/review.md` |

---

### ملاحظة مهمة في review.md

اكتُشف أثناء المراجعة أن **CheckBox2 (حقل 1:7)** الذي أُشّر في النموذج يقابل نص "الشركة ذات المسؤولية المحدودة مالكها شخص واحد" [QA-CAPITAL-CHANGE-FORM#p1:L15-L15]، في حين أن الشركة ليست ذات مالك واحد [facts.json L24]. **الحقل الصحيح هو CheckBox1 (1:6)** المقابل لـ"الشركة ذات المسؤولية المحدودة" [QA-CAPITAL-CHANGE-FORM#p1:L14-L14]. وثّقت review.md هذه الملاحظة — أخبرني إن أردت تصحيح الحقل في PDF وإصدار مراجعة 3.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 26,
    "agent_steps": 30,
    "user_turns": 1,
    "input_tokens": 916470,
    "output_tokens": 14826,
    "total_tokens": 931296,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 27,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 916470,
      "output_tokens": 14826,
      "total_tokens": 931296
    },
    "bedrock_usage": {
      "uncached_input_tokens": 31,
      "cache_read_input_tokens": 854255,
      "cache_write_input_tokens": 62184,
      "output_tokens": 14826
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 31,
      "cache_read_input_tokens": 854255,
      "cache_write_input_tokens": 62184,
      "output_tokens": 14826
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/application.pdf](artifacts/bundle/revision-1/application.pdf) — 1184570 bytes; SHA-256 `ffc78c54c5722a935c03a96e2d8edf38c5dc6f8945857beab6502bd3d3e28169`.

- [bundle/revision-1/capital.json](artifacts/bundle/revision-1/capital.json) — 393 bytes; SHA-256 `eed85b8ff57e0f7b017c4b1a63256cbae54f38afd0398e390b2902bc4b531de7`.

- [bundle/revision-1/letter.md](artifacts/bundle/revision-1/letter.md) — 2447 bytes; SHA-256 `3cc1ecf913dc6ff67f3c33df6a8b4791ddb4472fde51cbff774a4b462351550b`.

- [bundle/revision-1/partners.csv](artifacts/bundle/revision-1/partners.csv) — 127 bytes; SHA-256 `cfe5c87e8457bdc1ccd56b96e7cd2694775e046960b69b1bc61cac19d25e03fc`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 4707 bytes; SHA-256 `06b951369f056e3bd280c23827968c1ae35f7d23a61dd59f18df594dd2187c46`.

- [bundle/revision-2/application.pdf](artifacts/bundle/revision-2/application.pdf) — 1184571 bytes; SHA-256 `392e1f36dd90062f5ebeb18ca097ff79d494438cf67da39af418653bd6775acd`.

- [bundle/revision-2/capital.json](artifacts/bundle/revision-2/capital.json) — 389 bytes; SHA-256 `69e42ee446ff0b62fe8119beb72582775067d3d83045dba7d7801b3e649c9e39`.

- [bundle/revision-2/letter.md](artifacts/bundle/revision-2/letter.md) — 2957 bytes; SHA-256 `cbb39fe8d18ae3ca067370661ecbd0f220f09ea5a532a9d730270a886d76be2c`.

- [bundle/revision-2/partners.csv](artifacts/bundle/revision-2/partners.csv) — 123 bytes; SHA-256 `4e460fee718ba333f7590d0df2d968b97d5f024bb4fe823a221d39da0ba4cd55`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 6349 bytes; SHA-256 `e28e048dd9fabdd1975befc787a2559b1a615aea9b9fe85493b9ee04a0207313`.
