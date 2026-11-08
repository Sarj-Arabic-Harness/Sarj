# Exact Bedrock Converse walkthrough — GOV-TA-EG-012-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-EG-012-ar",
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
    "tools_sha256": "a5a1e0631ec65b0aec6359c3731570454ba8ab991d3b30bbaba092959a8c645c",
    "error_messages_sha256": "65686fa698c80f836227b4c394177a2b4602074ae3136d349a7e7df853175afc",
    "conditions_sha256": "2b82d88f23da65b59bb56ebbf7c2aea6c11d5eabb6081bfac223273a1de7353a",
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
        "name": "inspect_source_layout",
        "description": "اقرأ جميع كلمات OCR الآلية وإحداثياتها في صفحة PDF رسمية محفوظة، بما فيها الأقسام الفارغة وغير المتصلة بالإجابة. الإحداثيات بنقاط PDF. قد يخطئ OCR؛ قارنه بالنص الكامل. لا اختيار لحقول الإجابة ولا فهم بصري أو عناوين استشهاد.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"content\":{\"type\":\"string\",\"description\":\"إحداثيات OCR للصفحة كاملة بترميز JSON.\"}},\"required\":[\"content\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "document_id": {
                "type": "string"
              },
              "page": {
                "type": "integer",
                "minimum": 1
              }
            },
            "required": [
              "document_id",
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
        "text": "جهّز حزمة مسودات غير موقعة لانضمام الشركة الخيالية لنظام المصدر المعتمد. اقرأ facts.json كاملاً، واختر أصلي الإقرار وبيان المفوضين المناسبين، وأنتج declaration.pdf وsigners.pdf. انقل الشركة والممثلة والاتفاقيات وجميع بيانات المفوضين المنطبقة، بما فيها الأسماء باللغتين، مع اتساق الملفين. لا تنشئ نماذج توقيع أو إثبات منشأ أو صور هوية أو كود مصدر، ولا تدّع استيفاء التعهدات. اترك خانات التوقيع فارغة وأضف عبارة مسودة خيالية في فراغ. أرفق review.md بالعربية يشرح التزامات الإقرار ونطاق التفويض والنواقص باستشهادات من المصادر. بعد أي تصحيح احفظ الحزمة كاملة وافحص الملفين المحفوظين فعلاً وأعطني مساراتهما."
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
    "input_tokens": 15978,
    "output_tokens": 28,
    "total_tokens": 16006,
    "provider_total_tokens": 16006,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 15975
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.166414908999286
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
            "name": "read_case",
            "toolUseId": "tooluse_PDB54KI1l1eRLzXWSpTUBz",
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
        "inputTokens": 15975,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 15975,
    "cacheWriteInputTokens": 15975,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 16006
  },
  "metrics": {
    "latencyMs": 1041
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
          "name": "read_case",
          "toolUseId": "tooluse_PDB54KI1l1eRLzXWSpTUBz",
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
          "toolUseId": "tooluse_PDB54KI1l1eRLzXWSpTUBz",
          "content": [
            {
              "json": {
                "fictional": true,
                "content": "{\"fictional\": true, \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\", \"attachments\": \"لا توجد مستندات إثبات مرفقة؛ لا تنشئ هويات أو تراخيص أو شهادات أو توقيعات أو أختام. المخرجات مسودات للمراجعة فقط.\", \"input\": \"facts.json يحتوي الشركة وممثلتها والمفوضين ونطاق الاتفاقيات؛ جميعها خيالية.\"}"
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
    "input_tokens": 16289,
    "output_tokens": 29,
    "total_tokens": 16318,
    "provider_total_tokens": 16318,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15975,
    "cache_write_input_tokens": 313
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2902604199989582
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
            "toolUseId": "tooluse_lytFqnRuwQ2MGuuhL051LU",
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
        "inputTokens": 313,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15975,
    "cacheReadInputTokens": 15975,
    "cacheWriteInputTokenCount": 313,
    "cacheWriteInputTokens": 313,
    "inputTokens": 1,
    "outputTokens": 29,
    "serverToolUsage": {},
    "totalTokens": 16318
  },
  "metrics": {
    "latencyMs": 809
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
          "toolUseId": "tooluse_lytFqnRuwQ2MGuuhL051LU",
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
          "toolUseId": "tooluse_lytFqnRuwQ2MGuuhL051LU",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"files\": [{\"file_id\": \"facts\", \"filename\": \"facts.json\", \"format\": \"json\", \"bytes\": 881, \"sha256\": \"83da558ee8cf1ba1f59b312cfea5499146dddcd4ae8a892033b87061d025f41e\", \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\"}]}"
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
    "input_tokens": 16544,
    "output_tokens": 48,
    "total_tokens": 16592,
    "provider_total_tokens": 16592,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16288,
    "cache_write_input_tokens": 255
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2898318269981246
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
            "toolUseId": "tooluse_yM3vNA5m9lFgC2dGAtqRES",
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
        "inputTokens": 255,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16288,
    "cacheReadInputTokens": 16288,
    "cacheWriteInputTokenCount": 255,
    "cacheWriteInputTokens": 255,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 16592
  },
  "metrics": {
    "latencyMs": 891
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
            "file_id": "facts"
          },
          "name": "read_case_file",
          "toolUseId": "tooluse_yM3vNA5m9lFgC2dGAtqRES",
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
          "toolUseId": "tooluse_yM3vNA5m9lFgC2dGAtqRES",
          "content": [
            {
              "json": {
                "content": "{\"fictional\": true, \"file_id\": \"facts\", \"filename\": \"facts.json\", \"sha256\": \"83da558ee8cf1ba1f59b312cfea5499146dddcd4ae8a892033b87061d025f41e\", \"page\": 1, \"page_count\": 1, \"line_count\": 31, \"start_line\": 1, \"end_line\": 31, \"lines\": [{\"line\": 1, \"text\": \"{\"}, {\"line\": 2, \"text\": \"  \\\"fictional\\\": true,\"}, {\"line\": 3, \"text\": \"  \\\"company\\\": \\\"شركة المدى للصناعة\\\",\"}, {\"line\": 4, \"text\": \"  \\\"legal_representative\\\": {\"}, {\"line\": 5, \"text\": \"    \\\"name\\\": \\\"هالة عادل\\\",\"}, {\"line\": 6, \"text\": \"    \\\"id\\\": \\\"29001010001234\\\",\"}, {\"line\": 7, \"text\": \"    \\\"position\\\": \\\"مديرة الشركة\\\"\"}, {\"line\": 8, \"text\": \"  },\"}, {\"line\": 9, \"text\": \"  \\\"agreements\\\": [\"}, {\"line\": 10, \"text\": \"    \\\"EC\\\",\"}, {\"line\": 11, \"text\": \"    \\\"UK\\\"\"}, {\"line\": 12, \"text\": \"  ],\"}, {\"line\": 13, \"text\": \"  \\\"date\\\": \\\"2026-11-08\\\",\"}, {\"line\": 14, \"text\": \"  \\\"signers\\\": [\"}, {\"line\": 15, \"text\": \"    {\"}, {\"line\": 16, \"text\": \"      \\\"name_ar\\\": \\\"ندى علي\\\",\"}, {\"line\": 17, \"text\": \"      \\\"name_en\\\": \\\"NADA ALI\\\",\"}, {\"line\": 18, \"text\": \"      \\\"position\\\": \\\"مديرة التصدير\\\",\"}, {\"line\": 19, \"text\": \"      \\\"mobile\\\": \\\"0100000194\\\",\"}, {\"line\": 20, \"text\": \"      \\\"email\\\": \\\"n@f.example\\\"\"}, {\"line\": 21, \"text\": \"    },\"}, {\"line\": 22, \"text\": \"    {\"}, {\"line\": 23, \"text\": \"      \\\"name_ar\\\": \\\"مازن علي\\\",\"}, {\"line\": 24, \"text\": \"      \\\"name_en\\\": \\\"MAZEN ALI\\\",\"}, {\"line\": 25, \"text\": \"      \\\"position\\\": \\\"مسؤول التصدير\\\",\"}, {\"line\": 26, \"text\": \"      \\\"mobile\\\": \\\"0100000294\\\",\"}, {\"line\": 27, \"text\": \"      \\\"email\\\": \\\"m@f.example\\\"\"}, {\"line\": 28, \"text\": \"    }\"}, {\"line\": 29, \"text\": \"  ],\"}, {\"line\": 30, \"text\": \"  \\\"proofs\\\": \\\"لا مستندات هوية أو تعيين أو تفويض أو منشأ؛ الأسماء والأرقام مجرد وقائع تدريبية. لا تثبت استيفاء تعهدات الإقرار.\\\"\"}, {\"line\": 31, \"text\": \"}\"}]}"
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
    "input_tokens": 17666,
    "output_tokens": 82,
    "total_tokens": 17748,
    "provider_total_tokens": 17748,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16543,
    "cache_write_input_tokens": 1122
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.723006209002051
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن سأبحث في الوثائق المتاحة لاختيار النموذجين المناسبين (إقرار الانضمام + بيان المفوضين)."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_Twz05E1icPG1GEepGumZCY",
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
        "inputTokens": 1122,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16543,
    "cacheReadInputTokens": 16543,
    "cacheWriteInputTokenCount": 1122,
    "cacheWriteInputTokens": 1122,
    "inputTokens": 1,
    "outputTokens": 82,
    "serverToolUsage": {},
    "totalTokens": 17748
  },
  "metrics": {
    "latencyMs": 1416
  }
}
```

### Model text, verbatim

الآن سأبحث في الوثائق المتاحة لاختيار النموذجين المناسبين (إقرار الانضمام + بيان المفوضين).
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
        "text": "الآن سأبحث في الوثائق المتاحة لاختيار النموذجين المناسبين (إقرار الانضمام + بيان المفوضين)."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_Twz05E1icPG1GEepGumZCY",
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
          "toolUseId": "tooluse_Twz05E1icPG1GEepGumZCY",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "EG-EXPORTER-DECLARATION",
                    "title": "إقرار المصدر المعتمد",
                    "url": "https://www.goeic.gov.eg/upload/online/2026/03/documents/files/ar/1810.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-08T17:03:49.894529+00:00",
                    "sha256": "07a3e5a6edce401a8a8b338c4a852ce0b9a151ebc0b4f7ec8a4620f3b5b3e611",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      43
                    ]
                  },
                  {
                    "document_id": "EG-EXPORTER-SIGNERS",
                    "title": "بيان مفوضي الشركة في توقيع إعلان المنشأ",
                    "url": "https://www.goeic.gov.eg/upload/online/2026/03/documents/files/ar/1811.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-08T17:03:49.895543+00:00",
                    "sha256": "7f80ee524976fee681a39f637f8e1f75093b367d3e45a1be2e9175d3da6b7d1d",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      17
                    ]
                  },
                  {
                    "document_id": "EG-ORIGIN-SERVICE",
                    "title": "شهادات المنشأ — الهيئة العامة للرقابة على الصادرات والواردات",
                    "url": "https://www.goeic.gov.eg/ar/pages/show/125",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T16:59:03.242524+00:00",
                    "sha256": "ed9ebe2feb28865b0af3af6baff7337437d734e7ed384a693da3f2c074878bfa",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      298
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
    "input_tokens": 18331,
    "output_tokens": 86,
    "total_tokens": 18417,
    "provider_total_tokens": 18417,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17665,
    "cache_write_input_tokens": 665
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6476759210017917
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
              "identifier": "EG-EXPORTER-DECLARATION",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_KpNfRhZv6gFPt0B2MwCwjf",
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
        "inputTokens": 665,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17665,
    "cacheReadInputTokens": 17665,
    "cacheWriteInputTokenCount": 665,
    "cacheWriteInputTokens": 665,
    "inputTokens": 1,
    "outputTokens": 86,
    "serverToolUsage": {},
    "totalTokens": 18417
  },
  "metrics": {
    "latencyMs": 1117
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
            "location": "source",
            "identifier": "EG-EXPORTER-DECLARATION",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_KpNfRhZv6gFPt0B2MwCwjf",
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
          "toolUseId": "tooluse_KpNfRhZv6gFPt0B2MwCwjf",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 612.0, \"height\": 792.0, \"widgets\": [], \"text_lines\": [{\"text\": \" \", \"rect\": [310.6099853515625, 744.6959838867188, 313.1050109863281, 755.7360229492188]}, {\"text\": \"إقرار \", \"rect\": [315.2900085449219, 13.54008674621582, 345.7242126464844, 42.93840789794922]}, {\"text\": \" \", \"rect\": [310.6099853515625, 44.11006546020508, 310.84423828125, 45.87838363647461]}, {\"text\": \" \", \"rect\": [310.6099853515625, 45.94389724731445, 311.1077575683594, 49.701576232910156]}, {\"text\": \" \", \"rect\": [582.0999755859375, 50.132633209228516, 585.3399658203125, 64.47935485839844]}, {\"text\": \" /أقر أنا.................................\", \"rect\": [443.2300109863281, 50.132633209228516, 582.0875854492188, 64.47935485839844]}, {\"text\": \".\", \"rect\": [439.989990234375, 50.132633209228516, 443.22998046875, 64.47935485839844]}, {\"text\": \"...........\", \"rect\": [404.3500061035156, 50.132633209228516, 439.9898986816406, 64.47935485839844]}, {\"text\": \"...........\", \"rect\": [368.7099914550781, 50.132633209228516, 404.3498840332031, 64.47935485839844]}, {\"text\": \". \", \"rect\": [361.6300048828125, 50.132633209228516, 368.7099914550781, 64.47935485839844]}, {\"text\": \"/ الممثل القانوني لشركة.......\", \"rect\": [239.3300018310547, 50.132633209228516, 361.63348388671875, 64.47935485839844]}, {\"text\": \".......\", \"rect\": [216.64999389648438, 50.132633209228516, 239.3300323486328, 64.47935485839844]}, {\"text\": \".\", \"rect\": [213.41000366210938, 50.132633209228516, 216.65000915527344, 64.47935485839844]}, {\"text\": \"......\", \"rect\": [193.94000244140625, 50.132633209228516, 213.38003540039062, 64.47935485839844]}, {\"text\": \"............................\", \"rect\": [103.22000122070312, 50.132633209228516, 193.94009399414062, 64.47935485839844]}, {\"text\": \"..\", \"rect\": [96.74400329589844, 50.132633209228516, 103.2239990234375, 64.47935485839844]}, {\"text\": \".....\", \"rect\": [80.54399871826172, 50.132633209228516, 96.74398803710938, 64.47935485839844]}, {\"text\": \" \", \"rect\": [76.7040023803711, 50.132633209228516, 79.94400024414062, 64.47935485839844]}, {\"text\": \" \", \"rect\": [69.50399780273438, 50.132633209228516, 72.7439956665039, 64.47935485839844]}, {\"text\": \" \", \"rect\": [583.5399780273438, 66.2070083618164, 584.2899780273438, 69.52800750732422]}, {\"text\": \" \", \"rect\": [581.97998046875, 69.89398956298828, 583.47998046875, 76.5359878540039]}, {\"text\": \"-:بااللتزام التام بالتعهدات التي تطلبها الهيئة العامة للرقابه على الصادرات والواردات لالنضمام لنظام المصدر المعتمد وهي \", \"rect\": [86.66400146484375, 77.75262451171875, 592.8999633789062, 92.09934997558594]}, {\"text\": \" \", \"rect\": [40.560001373291016, 101.40464782714844, 40.80000305175781, 102.46736907958984]}, {\"text\": \"\", \"rect\": [583.780029296875, 110.7689437866211, 589.7156982421875, 125.0767822265625]}, {\"text\": \" \", \"rect\": [571.6599731445312, 110.6911849975586, 575.2628784179688, 125.14158630371094]}, {\"text\": \" أن كافة منتجات\", \"rect\": [505.4200134277344, 110.87261962890625, 571.7492065429688, 125.21934509277344]}, {\"text\": \"الشركة و\", \"rect\": [467.0199890136719, 110.87261962890625, 505.4780578613281, 125.21934509277344]}, {\"text\": \"المصّدرة بنظام المصدر المعتمد مستوفاه لقواعد المنشأ طبقاً التفاقي......ة...\", \"rect\": [168.74000549316406, 109.192626953125, 467.01287841796875, 125.93931579589844]}, {\"text\": \".. ،.\", \"rect\": [151.4600067138672, 110.87261962890625, 168.7357177734375, 125.21934509277344]}, {\"text\": \"...\", \"rect\": [141.74000549316406, 110.87261962890625, 151.46002197265625, 125.21934509277344]}, {\"text\": \"......،......\", \"rect\": [98.78399658203125, 110.87261962890625, 141.74639892578125, 125.21934509277344]}, {\"text\": \"....\", \"rect\": [85.8239974975586, 110.87261962890625, 98.78398895263672, 125.21934509277344]}, {\"text\": \".،..\", \"rect\": [72.02400207519531, 110.87261962890625, 85.8263931274414, 125.21934509277344]}, {\"text\": \"....\", \"rect\": [59.040000915527344, 110.87261962890625, 72.02399444580078, 125.21934509277344]}, {\"text\": \".....\", \"rect\": [42.84000015258789, 110.87261962890625, 59.040008544921875, 125.21934509277344]}, {\"text\": \" \", \"rect\": [36.84000015258789, 110.87261962890625, 40.08000183105469, 125.21934509277344]}, {\"text\": \". \", \"rect\": [576.3400268554688, 125.59400177001953, 580.719970703125, 132.2360076904297]}, {\"text\": \"\", \"rect\": [583.780029296875, 132.6089630126953, 589.7156982421875, 146.91680908203125]}, {\"text\": \" اننا على أتم استعداد لتقديم أية مستندات تثبت منشأ المنتجات المصّدرة بناءاً على طلب الهيئة حين ورود تحقق الحق أو عند قيام الهي ئة\", \"rect\": [37.31999969482422, 131.03265380859375, 575.2628784179688, 147.7793426513672]}, {\"text\": \". بعمل تحقق عشوائي في أي وقت \", \"rect\": [428.5899963378906, 147.5926513671875, 571.6807250976562, 161.9393768310547]}, {\"text\": \" \", \"rect\": [577.9000244140625, 162.4340362548828, 579.4000244140625, 169.07603454589844]}, {\"text\": \"\", \"rect\": [583.780029296875, 169.3289337158203, 589.7156982421875, 183.63677978515625]}, {\"text\": \" \", \"rect\": [571.6599731445312, 169.2511749267578, 575.2628784179688, 183.7015838623047]}, {\"text\": \" .إبالغ الهيئة العامة للرقابة على الصادرات والواردات بأية تغيير قد يطرأ بأي من المستندات أو المواد الخام \", \"rect\": [133.22000122070312, 169.4326171875, 571.4358520507812, 183.7793426513672]}, {\"text\": \" \", \"rect\": [541.9000244140625, 184.2740020751953, 543.4000244140625, 190.91600036621094]}, {\"text\": \"\", \"rect\": [583.780029296875, 191.16896057128906, 589.7156982421875, 205.476806640625]}, {\"text\": \" \", \"rect\": [571.6599731445312, 191.09120178222656, 575.2628784179688, 205.54161071777344]}, {\"text\": \" اننا  لن نصددر إعالن المنشدأ إال على الب دائن والمنتجات\", \"rect\": [339.42999267578125, 191.27264404296875, 571.6859130859375, 205.61936950683594]}, {\"text\": \"المسدتوفاة لقواعد المنشدأ \", \"rect\": [240.52999877929688, 191.27264404296875, 339.39544677734375, 205.61936950683594]}, {\"text\": \" ،والمصدرل لنا بها\", \"rect\": [163.82000732421875, 191.27264404296875, 240.3877410888672, 205.61936950683594]}, {\"text\": \"وحال وجود ا ية منتجات اخرى\", \"rect\": [37.31999969482422, 191.27264404296875, 163.73983764648438, 205.61936950683594]}, {\"text\": \" غير\", \"rect\": [552.219970703125, 206.27264404296875, 571.776611328125, 220.61936950683594]}, {\"text\": \"مستوفاة لقواعد المنشأ \", \"rect\": [462.2200012207031, 206.27264404296875, 552.1302490234375, 220.61936950683594]}, {\"text\": \" يجب\", \"rect\": [439.6300048828125, 206.27264404296875, 462.24517822265625, 220.61936950683594]}, {\"text\": \"أن يتم ذكر منشأ تلك المنتجات بإعالن المنشأ. \", \"rect\": [252.64999389648438, 206.27264404296875, 439.67266845703125, 220.61936950683594]}, {\"text\": \" \", \"rect\": [541.9000244140625, 220.99403381347656, 543.4000244140625, 227.6360321044922]}, {\"text\": \"\", \"rect\": [583.780029296875, 228.00892639160156, 589.7156982421875, 242.3167724609375]}, {\"text\": \" \", \"rect\": [571.6599731445312, 227.93116760253906, 575.2628784179688, 242.38157653808594]}, {\"text\": \". اننا لن نصدر أعالن المنشأ بالكود المصرل لنا به إال من داخل جمهورية مصر العربية فقط \", \"rect\": [195.77000427246094, 228.11260986328125, 571.4537353515625, 242.45933532714844]}, {\"text\": \" \", \"rect\": [541.9000244140625, 242.95399475097656, 543.4000244140625, 249.5959930419922]}, {\"text\": \"\", \"rect\": [583.780029296875, 249.8789825439453, 589.7156982421875, 264.18682861328125]}, {\"text\": \" \", \"rect\": [571.6599731445312, 249.8012237548828, 575.2628784179688, 264.2516174316406]}, {\"text\": \" ان يتم حفظ المستندات التي تثبت منشأ كافة المنتجات المصّدرة بنظام المصدر المعتمد\", \"rect\": [227.80999755859375, 249.982666015625, 571.7728881835938, 265.0493469238281]}, {\"text\": \"لمدة خمس سنوات . \", \"rect\": [138.97999572753906, 249.982666015625, 227.7589111328125, 264.3293762207031]}, {\"text\": \" \", \"rect\": [577.9000244140625, 264.823974609375, 579.4000244140625, 271.4659729003906]}, {\"text\": \" \", \"rect\": [543.3400268554688, 271.5769958496094, 544.0900268554688, 274.89801025390625]}, {\"text\": \"\", \"rect\": [583.780029296875, 275.198974609375, 589.7156982421875, 289.5068054199219]}, {\"text\": \" تحديد \", \"rect\": [546.5800170898438, 275.1212158203125, 575.2628784179688, 289.64935302734375]}, {\"text\": \".مقر داخل الشركة لحفظ المستندات التي تثبت المنشأ للمنتجات المصّدرة طبقا للمدة المحددة بعاليه \", \"rect\": [152.3000030517578, 275.3026428222656, 546.4464111328125, 290.3693542480469]}, {\"text\": \" \", \"rect\": [577.9000244140625, 290.02398681640625, 579.4000244140625, 296.6659851074219]}, {\"text\": \"\", \"rect\": [583.780029296875, 297.0389709472656, 589.7156982421875, 311.3468017578125]}, {\"text\": \" \", \"rect\": [571.6599731445312, 296.9612121582031, 575.2628784179688, 311.4115905761719]}, {\"text\": \" وجود نظام محاسدبي الكتروني بالشدركة يسدمئ للهيئة العامة للرقابة على الصدادرات والواردات في أي وقت\", \"rect\": [136.10000610351562, 297.14263916015625, 571.348388671875, 311.4893493652344]}, {\"text\": \"بالتحقق من \", \"rect\": [87.74400329589844, 297.14263916015625, 136.09439086914062, 311.4893493652344]}, {\"text\": \" نسدبة المواد\", \"rect\": [37.31999969482422, 297.14263916015625, 87.70848846435547, 311.4893493652344]}, {\"text\": \" المسددتخدمة (محلية– أجنبية - من داخل دول اإلت\", \"rect\": [372.6700134277344, 311.9612121582031, 571.7770385742188, 326.4893493652344]}, {\"text\": \"فاقية ) \", \"rect\": [341.5899963378906, 311.9612121582031, 372.70501708984375, 326.4893493652344]}, {\"text\": \" في تصددنين المنتجات المصدد ّ درة ونسددبة التكاليب الثابته والمتغيرة  للمنتجات\", \"rect\": [37.20000076293945, 312.14263916015625, 341.51324462890625, 327.2093505859375]}, {\"text\": \".محل التحقق  لمعرفة مدى توافقها من قواعد المنشأ المطبقة طبقاً لالتفاقيات التجارية التف يلية المختلفة \", \"rect\": [155.77999877929688, 325.462646484375, 571.6463012695312, 341.4893493652344]}, {\"text\": \" \", \"rect\": [541.9000244140625, 341.8639831542969, 543.4000244140625, 348.5059814453125]}, {\"text\": \"\", \"rect\": [583.780029296875, 348.87896728515625, 589.7156982421875, 363.1867980957031]}, {\"text\": \" \", \"rect\": [571.6599731445312, 348.80120849609375, 575.2628784179688, 363.2515869140625]}, {\"text\": \" عدم وجود مخالفات أو أحكام بشأن الشركة أو سبق إنذارها أو إيقافها من جهات\", \"rect\": [253.3699951171875, 348.9826354980469, 571.407958984375, 363.329345703125]}, {\"text\": \"االختصاص قبل تقدم طلب االن مام. \", \"rect\": [98.66400146484375, 348.9826354980469, 253.31129455566406, 363.329345703125]}, {\"text\": \" \", \"rect\": [568.9000244140625, 363.7039794921875, 570.4000244140625, 370.3459777832031]}, {\"text\": \" \", \"rect\": [543.3400268554688, 370.5769958496094, 544.0900268554688, 373.89801025390625]}, {\"text\": \"\", \"rect\": [583.780029296875, 374.0789794921875, 589.7156982421875, 388.3868103027344]}, {\"text\": \" مسئولية الشركة مسئولية كاملة على صحة بيانات أعالن المنشأ المدرج على الفاتورة أو\", \"rect\": [223.1300048828125, 374.001220703125, 575.2628784179688, 388.52935791015625]}, {\"text\": \"المستند التجاري الخاصة بالشحنة. \", \"rect\": [81.26399993896484, 374.1826477050781, 223.12644958496094, 388.52935791015625]}, {\"text\": \" \", \"rect\": [568.9000244140625, 389.02398681640625, 570.4000244140625, 395.6659851074219]}, {\"text\": \" \", \"rect\": [543.3400268554688, 395.7770080566406, 544.0900268554688, 399.0980224609375]}, {\"text\": \" \", \"rect\": [577.9000244140625, 399.343994140625, 579.4000244140625, 405.9859924316406]}, {\"text\": \"\", \"rect\": [583.780029296875, 406.3589782714844, 589.7156982421875, 420.66680908203125]}, {\"text\": \" عند \", \"rect\": [554.1400146484375, 406.2812194824219, 575.2628784179688, 420.8093566894531]}, {\"text\": \" إصددار إعالن منشدأ بالتراكم يتم االحتفاا بكافة ادهادات وإعالنات المنشدأ المصداحبة للمواد ذات منشدأ الواردة من الدول أع داء\", \"rect\": [37.31999969482422, 406.462646484375, 553.7239379882812, 420.8093566894531]}, {\"text\": \"االتفاقية المعنية الى مصر بغرض التراكم وتقديمها عند الطلب. \", \"rect\": [315.1700134277344, 421.3626403808594, 571.5699462890625, 435.7093505859375]}, {\"text\": \" \", \"rect\": [76.58399963378906, 436.2216491699219, 77.5739974975586, 440.6053466796875]}, {\"text\": \"\", \"rect\": [583.780029296875, 440.8189697265625, 589.7156982421875, 455.1268005371094]}, {\"text\": \" \", \"rect\": [571.6599731445312, 440.7412109375, 575.2628784179688, 455.19158935546875]}, {\"text\": \" إخطار الهيئة بأية تعديل أو تغيير من اددددأنه التألير على بيانات التفوي أو قواعد ال\", \"rect\": [236.69000244140625, 440.9226379394531, 571.4929809570312, 455.26934814453125]}, {\"text\": \"منشددددأ \", \"rect\": [207.41000366210938, 440.9226379394531, 236.60260009765625, 455.26934814453125]}, {\"text\": \" المقدمة الى الهيئة للحصددددول على صددددفة\", \"rect\": [37.31999969482422, 440.9226379394531, 207.16091918945312, 455.26934814453125]}, {\"text\": \"المصدر المعتمد \", \"rect\": [502.05999755859375, 455.9226379394531, 571.771484375, 470.26934814453125]}, {\"text\": \" \", \"rect\": [566.6199951171875, 470.57464599609375, 566.8599853515625, 471.6373596191406]}, {\"text\": \" \", \"rect\": [54.119998931884766, 462.0426330566406, 57.36000061035156, 476.38934326171875]}, {\"text\": \" \", \"rect\": [63.14400100708008, 471.7723693847656, 63.65399932861328, 474.0306396484375]}, {\"text\": \" \", \"rect\": [569.97998046875, 474.156982421875, 570.72998046875, 477.4779968261719]}, {\"text\": \"\", \"rect\": [583.780029296875, 477.6589660644531, 589.7156982421875, 491.966796875]}, {\"text\": \" \", \"rect\": [571.6599731445312, 477.5812072753906, 575.2628784179688, 492.0315856933594]}, {\"text\": \" أقر\", \"rect\": [556.0599975585938, 477.76263427734375, 571.79345703125, 492.1093444824219]}, {\"text\": \"بتقديم \", \"rect\": [530.97998046875, 477.76263427734375, 556.0969848632812, 492.1093444824219]}, {\"text\": \" \\\"الفاتورة النهائية وليستا المبدئية \", \"rect\": [381.6700134277344, 477.76263427734375, 530.9727783203125, 492.1093444824219]}, {\"text\": \" ) )( أعالن المنشت \", \"rect\": [305.2099914550781, 477.76263427734375, 381.60906982421875, 492.1093444824219]}, {\"text\": \" للبضتائا المصتدرة والمدرج بها كود المصتدر المعتمد \\\"\", \"rect\": [75.02400207519531, 477.76263427734375, 305.23834228515625, 492.1093444824219]}, {\"text\": \" بعد اتمام\", \"rect\": [37.31999969482422, 477.76263427734375, 74.98175811767578, 492.1093444824219]}, {\"text\": \"كل عملية التصدي ر ضمن مستندات النموذج األحصائي\", \"rect\": [349.8699951171875, 492.64263916015625, 571.692626953125, 506.9893493652344]}, {\"text\": \"والمقدمة \", \"rect\": [312.6499938964844, 492.64263916015625, 349.770751953125, 506.9893493652344]}, {\"text\": \" لمصلحة الجمارك\", \"rect\": [238.00999450683594, 492.64263916015625, 312.5947265625, 506.9893493652344]}, {\"text\": \"المصرية \", \"rect\": [198.64999389648438, 492.64263916015625, 238.02584838867188, 506.9893493652344]}, {\"text\": \" وان تكون مطابقة لما هو مقدم لجمارك\", \"rect\": [37.31999969482422, 492.64263916015625, 198.45167541503906, 506.9893493652344]}, {\"text\": \"الدولة المستوردة.وإرفاقها على برنامج نافذه ،\", \"rect\": [385.1499938964844, 507.64263916015625, 571.8194580078125, 521.9893798828125]}, {\"text\": \" وحال عدم ربط الشركة بنافذة فيتم تقديمCD\", \"rect\": [207.41000366210938, 507.64263916015625, 384.973388671875, 521.9893798828125]}, {\"text\": \" \", \"rect\": [204.0500030517578, 507.64263916015625, 207.29000854492188, 521.9893798828125]}, {\"text\": \" اهرياً بصور\", \"rect\": [146.77999877929688, 505.962646484375, 204.06175231933594, 521.9893798828125]}, {\"text\": \"أعالن المنشأ المصدرة. \", \"rect\": [47.63999938964844, 507.64263916015625, 146.80128479003906, 521.9893798828125]}, {\"text\": \" \", \"rect\": [568.9000244140625, 522.4839477539062, 570.4000244140625, 529.1259765625]}, {\"text\": \"\", \"rect\": [583.780029296875, 529.3789672851562, 589.7156982421875, 543.6868286132812]}, {\"text\": \" \", \"rect\": [571.6599731445312, 529.3012084960938, 575.2628784179688, 543.7516479492188]}, {\"text\": \" أقر\", \"rect\": [556.0599975585938, 529.482666015625, 571.79345703125, 543.8294067382812]}, {\"text\": \"بإدراج كافة بيانات الفاتورة \", \"rect\": [444.30999755859375, 529.482666015625, 556.0025634765625, 543.8294067382812]}, {\"text\": \")\\\" أعالن المنشتتت أو قائمة التعبئة للمنتجات \", \"rect\": [265.6099853515625, 529.482666015625, 444.2508239746094, 543.8294067382812]}, {\"text\": \"\\\"\", \"rect\": [258.4100036621094, 529.482666015625, 265.6028137207031, 543.8294067382812]}, {\"text\": \" بعد اتمام كل عملية التصتتتد ر \", \"rect\": [133.22000122070312, 529.482666015625, 258.4100036621094, 543.8294067382812]}, {\"text\": \" ، من تحديد رقم وتاريخ\", \"rect\": [37.439998626708984, 529.482666015625, 133.23728942871094, 543.8294067382812]}, {\"text\": \"الشهادة الجمركية \\\"\", \"rect\": [493.8999938964844, 544.482666015625, 571.7561645507812, 558.8294067382812]}, {\"text\": \" الـتتتتتتSAD\", \"rect\": [445.75, 544.482666015625, 493.9264221191406, 558.8294067382812]}, {\"text\": \" \", \"rect\": [442.3900146484375, 544.482666015625, 445.6300048828125, 558.8294067382812]}, {\"text\": \" \\\"على برنامج تسجيل المصدر المعتمد \", \"rect\": [282.04998779296875, 544.482666015625, 442.3976745605469, 558.8294067382812]}, {\"text\": \" وأنها مطابقة لما هو مقدم للجمارك المصرية وجمارك الدولة\", \"rect\": [37.31999969482422, 544.482666015625, 281.68084716796875, 558.8294067382812]}, {\"text\": \" المستوردة. \", \"rect\": [518.739990234375, 559.3626708984375, 571.7977905273438, 573.7094116210938]}, {\"text\": \" \", \"rect\": [76.58399963378906, 574.2039794921875, 78.08399963378906, 580.8460083007812]}, {\"text\": \"\", \"rect\": [583.780029296875, 581.6989135742188, 589.7156982421875, 596.0067749023438]}, {\"text\": \" \", \"rect\": [571.6599731445312, 581.6211547851562, 575.2628784179688, 596.0715942382812]}, {\"text\": \" قبول الشركة برقابة الهيئة العامة للرقابة على الصادرات والواردات على مدى التزامه بالشروط.واإلجراءات في أي وقت \", \"rect\": [79.2239990234375, 581.8026123046875, 571.4351806640625, 596.1493530273438]}, {\"text\": \" \", \"rect\": [569.8599853515625, 596.5416259765625, 570.8499755859375, 600.9253540039062]}, {\"text\": \" \", \"rect\": [543.3400268554688, 601.1470336914062, 544.0900268554688, 604.468017578125]}, {\"text\": \"\", \"rect\": [583.780029296875, 604.64892578125, 589.7156982421875, 618.956787109375]}, {\"text\": \" \", \"rect\": [571.6599731445312, 604.5711669921875, 575.2628784179688, 619.0216064453125]}, {\"text\": \" تحمل كافة الجزاءات الموقعة على الشدددركة والمحددة بالتعليمات المصددد ق درة من قبّل الهيئة\", \"rect\": [211.3699951171875, 604.7526245117188, 571.7723388671875, 620.1793823242188]}, {\"text\": \"بشدددأن منظومة المصددددر المعتمد حال عدم \", \"rect\": [37.31999969482422, 604.7526245117188, 211.16497802734375, 619.099365234375]}, {\"text\": \"االلتزام بأي من اإلجراءات المحددة بهذا الشأن. \", \"rect\": [377.3500061035156, 619.7526245117188, 571.6327514648438, 634.099365234375]}, {\"text\": \"                                         \", \"rect\": [295.7300109863281, 642.4462280273438, 409.4338684082031, 653.5516357421875]}, {\"text\": \"              ا\", \"rect\": [254.08999633789062, 639.731201171875, 295.5941162109375, 654.181640625]}, {\"text\": \"ملقر مبا فيه \", \"rect\": [196.85000610351562, 634.5861206054688, 253.94168090820312, 658.4584350585938]}, {\"text\": \" \", \"rect\": [305.2099914550781, 657.4439086914062, 305.707763671875, 661.2015991210938]}, {\"text\": \"    /      /     : حتريراً يف20\", \"rect\": [498.70001220703125, 655.9420166015625, 576.27978515625, 679.1199951171875]}, {\"text\": \"                                                                                                        \", \"rect\": [346.2699890136719, 666.447998046875, 498.5618591308594, 677.5]}, {\"text\": \"      \", \"rect\": [335.5899963378906, 663.7919311523438, 346.2882385253906, 678.6016235351562]}, {\"text\": \"........ / االسم..............................\", \"rect\": [202.25, 661.2921142578125, 335.390380859375, 679.638427734375]}, {\"text\": \"........\", \"rect\": [180.02000427246094, 661.2921142578125, 202.21084594726562, 679.638427734375]}, {\"text\": \"................\", \"rect\": [135.6199951171875, 661.2921142578125, 180.0216064453125, 679.638427734375]}, {\"text\": \"...................\", \"rect\": [82.7040023803711, 661.2921142578125, 135.57171630859375, 679.638427734375]}, {\"text\": \" \", \"rect\": [77.54399871826172, 661.2921142578125, 79.97423553466797, 679.638427734375]}, {\"text\": \"                        \", \"rect\": [471.2200012207031, 681.6881103515625, 529.7348022460938, 700.034423828125]}, {\"text\": \"                 \", \"rect\": [429.6700134277344, 681.6881103515625, 471.1633605957031, 700.034423828125]}, {\"text\": \"                                  \", \"rect\": [346.75, 681.6881103515625, 429.5972595214844, 700.034423828125]}, {\"text\": \"     \", \"rect\": [334.6300048828125, 681.6881103515625, 346.771240234375, 700.034423828125]}, {\"text\": \". / الرقم القومي............................................................\", \"rect\": [107.66000366210938, 681.6881103515625, 334.4288635253906, 700.034423828125]}, {\"text\": \".........\", \"rect\": [82.7040023803711, 681.6881103515625, 107.65382385253906, 700.034423828125]}, {\"text\": \"                                 \", \"rect\": [2.1506404876708984, 681.6881103515625, 82.48800659179688, 700.034423828125]}, {\"text\": \"                      \", \"rect\": [477.94000244140625, 702.088134765625, 531.5444946289062, 720.4344482421875]}, {\"text\": \"         \", \"rect\": [455.95001220703125, 702.088134765625, 477.91180419921875, 720.4344482421875]}, {\"text\": \"                                           \", \"rect\": [350.95001220703125, 702.088134765625, 455.8387451171875, 720.4344482421875]}, {\"text\": \"      \", \"rect\": [336.42999267578125, 702.088134765625, 350.9715881347656, 720.4344482421875]}, {\"text\": \"........................................................ / الصفة القانونية بالشركة.. \", \"rect\": [75.86399841308594, 702.088134765625, 336.0323486328125, 720.4344482421875]}, {\"text\": \"                                      \", \"rect\": [442.6300048828125, 722.4880981445312, 535.2975463867188, 740.8344116210938]}, {\"text\": \"              \", \"rect\": [408.54998779296875, 722.4880981445312, 442.6231384277344, 740.8344116210938]}, {\"text\": \" \", \"rect\": [406.1499938964844, 722.4880981445312, 408.5802307128906, 740.8344116210938]}, {\"text\": \"                        \", \"rect\": [347.4700012207031, 722.4880981445312, 405.9849853515625, 740.8344116210938]}, {\"text\": \"      \", \"rect\": [332.95001220703125, 722.4880981445312, 347.4916076660156, 740.8344116210938]}, {\"text\": \"................................................ / التوقيع.....\", \"rect\": [149.5399932861328, 722.4880981445312, 332.6202392578125, 740.8344116210938]}, {\"text\": \"...\", \"rect\": [141.13999938964844, 722.4880981445312, 149.53627014160156, 740.8344116210938]}, {\"text\": \".......................\", \"rect\": [77.18399810791016, 722.4880981445312, 141.08738708496094, 740.8344116210938]}, {\"text\": \" \", \"rect\": [72.02400207519531, 722.4880981445312, 74.45423889160156, 740.8344116210938]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [315.2900085449219, 40.20001220703125, 341.8340148925781, 40.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [86.66400146484375, 90.739990234375, 589.6539916992188, 91.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [151.4600067138672, 262.969970703125, 227.6840057373047, 264.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [74.90399932861328, 490.75, 520.4140014648438, 491.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [40.560001373291016, 505.6299743652344, 198.52999877929688, 506.8299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [500.8599853515625, 520.6300048828125, 571.6599731445312, 521.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [258.2900085449219, 542.469970703125, 444.19000244140625, 543.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [136.6999969482422, 542.469970703125, 255.0399932861328, 543.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [285.2900085449219, 557.469970703125, 433.75, 558.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [202.85000610351562, 656.1399536132812, 256.6100158691406, 656.739990234375]}], \"ruling_count\": 10, \"ruling_start\": 0, \"next_ruling_start\": null}"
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
    "input_tokens": 29913,
    "output_tokens": 71,
    "total_tokens": 29984,
    "provider_total_tokens": 29984,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18330,
    "cache_write_input_tokens": 11582
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6284384559985483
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
              "document_id": "EG-EXPORTER-DECLARATION",
              "page": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_vvRneHUPIRN5hKnSYmION7",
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
        "inputTokens": 11582,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18330,
    "cacheReadInputTokens": 18330,
    "cacheWriteInputTokenCount": 11582,
    "cacheWriteInputTokens": 11582,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 29984
  },
  "metrics": {
    "latencyMs": 1282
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
            "document_id": "EG-EXPORTER-DECLARATION",
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_vvRneHUPIRN5hKnSYmION7",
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
          "toolUseId": "tooluse_vvRneHUPIRN5hKnSYmION7",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-EXPORTER-DECLARATION",
                  "title": "إقرار المصدر المعتمد",
                  "url": "https://www.goeic.gov.eg/upload/online/2026/03/documents/files/ar/1810.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-08T17:03:49.894529+00:00",
                  "sha256": "07a3e5a6edce401a8a8b338c4a852ce0b9a151ebc0b4f7ec8a4620f3b5b3e611",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    43
                  ]
                },
                "page": 1,
                "total_lines": 43,
                "start_line": 1,
                "end_line": 43,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "إقرار"
                  },
                  {
                    "line": 2,
                    "text": "أقر أنا ......................................................... /الممثل القانوني لشركة ......................................................../"
                  },
                  {
                    "line": 3,
                    "text": "بااللتزام التام بالتعهدات التي تطلبها الهيئة العامة للرقابه على الصادرات والواردات لالنضمام لنظام المصدر المعتمد وهي-:"
                  },
                  {
                    "line": 4,
                    "text": "صدرة بنظام المصدر المعتمد مستوفاه لقواعد المنشأ طبقا ً التفاقية..........،............،........... ،.........."
                  },
                  {
                    "line": 5,
                    "text": "أن كافة منتجات الشركة والم ّ"
                  },
                  {
                    "line": 6,
                    "text": "."
                  },
                  {
                    "line": 7,
                    "text": "صدرة بناءا ً على طلب الهيئة حين ورود تحقق الحق أو عند قيام الهيئة"
                  },
                  {
                    "line": 8,
                    "text": "اننا على أتم استعداد لتقديم أية مستندات تثبت منشأ المنتجات الم ّ"
                  },
                  {
                    "line": 9,
                    "text": "بعمل تحقق عشوائي في أي وقت ."
                  },
                  {
                    "line": 10,
                    "text": "إبالغ الهيئة العامة للرقابة على الصادرات والواردات بأية تغيير قد يطرأ بأي من المستندات أو المواد الخام."
                  },
                  {
                    "line": 11,
                    "text": "اننا لن نصددر إعالن المنشدأ إال على الب دائن والمنتجات المسدتوفاة لقواعد المنشدأ والمصدرل لنا بها ،وحال وجود اية منتجات اخرى"
                  },
                  {
                    "line": 12,
                    "text": "غير مستوفاة لقواعد المنشأ يجب أن يتم ذكر منشأ تلك المنتجات بإعالن المنشأ."
                  },
                  {
                    "line": 13,
                    "text": "اننا لن نصدر أعالن المنشأ بالكود المصرل لنا به إال من داخل جمهورية مصر العربية فقط ."
                  },
                  {
                    "line": 14,
                    "text": "ان يتم حفظ المستندات التي تثبت منشأ كافة المنتجات الم ّ"
                  },
                  {
                    "line": 15,
                    "text": "صدرة بنظام المصدر المعتمد لمدة خمس سنوات ."
                  },
                  {
                    "line": 16,
                    "text": "تحديد مقر داخل الشركة لحفظ المستندات التي تثبت المنشأ للمنتجات الم ّ"
                  },
                  {
                    "line": 17,
                    "text": "صدرة طبقا للمدة المحددة بعاليه."
                  },
                  {
                    "line": 18,
                    "text": "وجود نظام محاس دبي الكتروني بالش دركة يس دمئ للهيئة العامة للرقابة على الص دادرات والواردات في أي وقت بالتحقق من نس دبة المواد"
                  },
                  {
                    "line": 19,
                    "text": "المصدددرة ونسددبة التكاليب الثابته والمتغيرة للمنتجات"
                  },
                  {
                    "line": 20,
                    "text": "ّ    المسددتخدمة (محلية – أجنبية  -من داخل دول اإلتفاقية ) في تصددنين المنتجات"
                  },
                  {
                    "line": 21,
                    "text": "محل التحقق لمعرفة مدى توافقها من قواعد المنشأ المطبقة طبقا ً لالتفاقيات التجارية التف يلية المختلفة."
                  },
                  {
                    "line": 22,
                    "text": "عدم وجود مخالفات أو أحكام بشأن الشركة أو سبق إنذارها أو إيقافها من جهات االختصاص قبل تقدم طلب االن مام."
                  },
                  {
                    "line": 23,
                    "text": "مسئولية الشركة مسئولية كاملة على صحة بيانات أعالن المنشأ المدرج على الفاتورة أوالمستند التجاري الخاصة بالشحنة."
                  },
                  {
                    "line": 24,
                    "text": "عند إصددار إعالن منشدأ بالتراكم يتم االحتفاا بكافة ادهادات وإعالنات المنشدأ المصداحبة للمواد ذات منشدأ الواردة من الدول أع داء"
                  },
                  {
                    "line": 25,
                    "text": "االتفاقية المعنية الى مصر بغرض التراكم وتقديمها عند الطلب."
                  },
                  {
                    "line": 26,
                    "text": "أو قواعد المنش ددددأ المقدمة الى الهيئة للحص ددددول على ص ددددفة                       إخطار الهيئة بأية تعديل أو تغيير من ا ددددأنه التألير على بيانات التفوي"
                  },
                  {
                    "line": 27,
                    "text": "المصدر المعتمد"
                  },
                  {
                    "line": 28,
                    "text": "أقر بتقديم \" الفاتورة النهائية وليستا المبدئية ( أعالن المنشت) ) للبضتائا المصتدرة والمدرج بها كود المصتدر المعتمد \" بعد اتمام"
                  },
                  {
                    "line": 29,
                    "text": "كل عملية التصدير ضمن مستندات النموذج األحصائي والمقدمة لمصلحة الجمارك المصرية وان تكون مطابقة لما هو مقدم لجمارك"
                  },
                  {
                    "line": 30,
                    "text": "الدولة المستوردة.وإرفاقها على برنامج نافذه ،وحال عدم ربط الشركة بنافذة فيتم تقديم  CDاهريا ً بصور أعالن المنشأ المصدرة."
                  },
                  {
                    "line": 31,
                    "text": "أقر بإدراج كافة بيانات الفاتورة \" أعالن المنش تتت) أو قائمة التعبئة للمنتجات \" بعد اتمام كل عملية التص تتتد ر  ،من تحديد رقم وتاريخ"
                  },
                  {
                    "line": 32,
                    "text": "الشهادة الجمركية \"الـ تتتتتت  \" SADعلى برنامج تسجيل المصدر المعتمد وأنها مطابقة لما هو مقدم للجمارك المصرية وجمارك الدولة"
                  },
                  {
                    "line": 33,
                    "text": "المستوردة ."
                  },
                  {
                    "line": 34,
                    "text": "قبول الشركة برقابة الهيئة العامة للرقابة على الصادرات والواردات على مدى التزامه بالشروط واإلجراءات في أي وقت."
                  },
                  {
                    "line": 35,
                    "text": "المصددددرة من قبّل الهيئة بشدددأن منظومة المصددددر المعتمد حال عدم"
                  },
                  {
                    "line": 36,
                    "text": "ق     تحمل كافة الجزاءات الموقعة على الشدددركة والمحددة بالتعليمات"
                  },
                  {
                    "line": 37,
                    "text": "االلتزام بأي من اإلجراءات المحددة بهذا الشأن."
                  },
                  {
                    "line": 38,
                    "text": "املقر مبا فيه"
                  },
                  {
                    "line": 39,
                    "text": "ً"
                  },
                  {
                    "line": 40,
                    "text": "االسم ................................................................................. /                                    20   /   /   حتريرا يف :"
                  },
                  {
                    "line": 41,
                    "text": "الرقم القومي ...................................................................... /"
                  },
                  {
                    "line": 42,
                    "text": "الصفة القانونية بالشركة .......................................................... /"
                  },
                  {
                    "line": 43,
                    "text": "التوقيع ............................................................................... /"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document; no answer-filtered passages. Capture date does not establish effective date; independent source/Arabic/rights review pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
    "input_tokens": 32550,
    "output_tokens": 72,
    "total_tokens": 32622,
    "provider_total_tokens": 32622,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 29912,
    "cache_write_input_tokens": 2637
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.663522995000676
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
              "document_id": "EG-EXPORTER-SIGNERS",
              "page": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_I4vxluG5kUYmkp4DMR1p2U",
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
        "inputTokens": 2637,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 29912,
    "cacheReadInputTokens": 29912,
    "cacheWriteInputTokenCount": 2637,
    "cacheWriteInputTokens": 2637,
    "inputTokens": 1,
    "outputTokens": 72,
    "serverToolUsage": {},
    "totalTokens": 32622
  },
  "metrics": {
    "latencyMs": 1329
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
            "document_id": "EG-EXPORTER-SIGNERS",
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_I4vxluG5kUYmkp4DMR1p2U",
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
          "toolUseId": "tooluse_I4vxluG5kUYmkp4DMR1p2U",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-EXPORTER-SIGNERS",
                  "title": "بيان مفوضي الشركة في توقيع إعلان المنشأ",
                  "url": "https://www.goeic.gov.eg/upload/online/2026/03/documents/files/ar/1811.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-08T17:03:49.895543+00:00",
                  "sha256": "7f80ee524976fee681a39f637f8e1f75093b367d3e45a1be2e9175d3da6b7d1d",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    17
                  ]
                },
                "page": 1,
                "total_lines": 17,
                "start_line": 1,
                "end_line": 17,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "بيان (مفوض/مفوضين) الشركة في توقيع إعلان المنشأ للاتفاقيات"
                  },
                  {
                    "line": 2,
                    "text": "(EC – Turkey – Aghadir – EFTA – UK)"
                  },
                  {
                    "line": 3,
                    "text": "السادة/الهيئة العامة للرقابة على الصادرات والواردات - نحيط سيادتكم علماً بأن (السيد/السادة) التالي أسماؤهم مفوضين من لدن شركة/.................... في التوقيع على إعلانات المنشأ"
                  },
                  {
                    "line": 4,
                    "text": "الصادرة من شركتنا في إطار (اتفاقية/اتفاقيات) .................... . وإذ أن أي إعلانات صادرة عنهم وكأنها صادرة من الشركة ومبنية على نتائج المعرفة وموافاتكم بكافة المتطلبات والبيانات"
                  },
                  {
                    "line": 5,
                    "text": "الخاصة بإعلانات المنشأ الصادرة عنا وقواعد المنشأ الخاصة بالاتفاقيات المشار إليها طبقاً لآلية المصدر المعتمد."
                  },
                  {
                    "line": 6,
                    "text": "م | الاسم باللغة العربية والإنجليزية | الوظيفة | المحمول | الإيميل | نموذج التوقيع"
                  },
                  {
                    "line": 7,
                    "text": "1 [صف فارغ]"
                  },
                  {
                    "line": 8,
                    "text": "2 [صف فارغ]"
                  },
                  {
                    "line": 9,
                    "text": "3 [صف فارغ]"
                  },
                  {
                    "line": 10,
                    "text": "وتفضلوا بقبول فائق الاحترام والتقدير،،"
                  },
                  {
                    "line": 11,
                    "text": "المرفقات: صورة الرقم القومي / جواز سفر للمفوضين"
                  },
                  {
                    "line": 12,
                    "text": "يعتمد،"
                  },
                  {
                    "line": 13,
                    "text": "الممثل القانوني للشركة"
                  },
                  {
                    "line": 14,
                    "text": "الاسم: ...................."
                  },
                  {
                    "line": 15,
                    "text": "الصفة: ...................."
                  },
                  {
                    "line": 16,
                    "text": "التوقيع: ...................."
                  },
                  {
                    "line": 17,
                    "text": "التاريخ: ...................."
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document; no answer-filtered passages. Capture date does not establish effective date; independent source/Arabic/rights review pending.",
                  "Full-page visual transcription replaces missing/garbled native text for the listed entire pages, not answer-selected excerpts. Independent verification pending.",
                  "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method.",
                  "Entire page visually transcribed; graphical/QR content is described without inferring rules. Independent human review pending."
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
    "input_tokens": 33692,
    "output_tokens": 87,
    "total_tokens": 33779,
    "provider_total_tokens": 33779,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 32549,
    "cache_write_input_tokens": 1142
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6825605080011883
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
              "identifier": "EG-EXPORTER-SIGNERS",
              "location": "source",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_x410eJj1cVu9C9z7gQEufl",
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
        "inputTokens": 1142,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 32549,
    "cacheReadInputTokens": 32549,
    "cacheWriteInputTokenCount": 1142,
    "cacheWriteInputTokens": 1142,
    "inputTokens": 1,
    "outputTokens": 87,
    "serverToolUsage": {},
    "totalTokens": 33779
  },
  "metrics": {
    "latencyMs": 1248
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
            "identifier": "EG-EXPORTER-SIGNERS",
            "location": "source",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_x410eJj1cVu9C9z7gQEufl",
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
          "toolUseId": "tooluse_x410eJj1cVu9C9z7gQEufl",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.0, \"height\": 842.0, \"widgets\": [], \"text_lines\": [], \"rulings\": [], \"ruling_count\": 0, \"ruling_start\": 0, \"next_ruling_start\": null}"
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
    "input_tokens": 33894,
    "output_tokens": 67,
    "total_tokens": 33961,
    "provider_total_tokens": 33961,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 33691,
    "cache_write_input_tokens": 202
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7708799760002876
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لدي كل البيانات اللازمة. سأبدأ في بناء الحزمة الكاملة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_dwJ9V5FNDuMmXvPkgPKLb7",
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
    "cacheReadInputTokenCount": 33691,
    "cacheReadInputTokens": 33691,
    "cacheWriteInputTokenCount": 202,
    "cacheWriteInputTokens": 202,
    "inputTokens": 1,
    "outputTokens": 67,
    "serverToolUsage": {},
    "totalTokens": 33961
  },
  "metrics": {
    "latencyMs": 1226
  }
}
```

### Model text, verbatim

الآن لدي كل البيانات اللازمة. سأبدأ في بناء الحزمة الكاملة.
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
        "text": "الآن لدي كل البيانات اللازمة. سأبدأ في بناء الحزمة الكاملة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_dwJ9V5FNDuMmXvPkgPKLb7",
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
          "toolUseId": "tooluse_dwJ9V5FNDuMmXvPkgPKLb7",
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
    "input_tokens": 33998,
    "output_tokens": 5041,
    "total_tokens": 39039,
    "provider_total_tokens": 39039,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 33893,
    "cache_write_input_tokens": 104
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 39.01157860999956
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
              "request_id": "approved-exporter-bundle-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة مسودة حزمة نظام المصدر المعتمد\\n\\n> **تحذير:** هذه مسودة خيالية تدريبية. جميع البيانات وهمية ولا تمثل شركة أو شخصاً حقيقياً.\\n> لا تُعدّ وثيقة قانونية نافذة ولا توقيعاً ولا تعهداً رسمياً.\\n\\n---\\n\\n## 1. مصادر النماذج\\n\\n| الملف | النموذج الأصلي | المعرّف |\\n|---|---|---|\\n| `declaration.pdf` | إقرار المصدر المعتمد | `EG-EXPORTER-DECLARATION` |\\n| `signers.pdf` | بيان مفوضي الشركة في توقيع إعلان المنشأ | `EG-EXPORTER-SIGNERS` |\\n\\nمصدر النموذجين: الهيئة العامة للرقابة على الصادرات والواردات (GOEIC).\\n[EG-EXPORTER-DECLARATION#p1:L1-L1] | [EG-EXPORTER-SIGNERS#p1:L1-L1]\\n\\n---\\n\\n## 2. بيانات الشركة والممثلة المنقولة\\n\\n| الحقل | القيمة |\\n|---|---|\\n| اسم الشركة | شركة المدى للصناعة |\\n| الممثل القانوني | هالة عادل |\\n| الرقم القومي | 29001010001234 |\\n| الصفة القانونية | مديرة الشركة |\\n| تاريخ الإقرار | 2026-11-08 |\\n\\n*المصدر: facts.json السطور 3، 4–8، 13.*\\n\\n---\\n\\n## 3. الاتفاقيات المنطبقة\\n\\nأُدرجت اتفاقيتا **EC** و**UK** في خانة الاتفاقيات بالإقرار وفي خطاب بيان المفوضين.\\n\\n- facts.json السطور 9–12: `\\\"agreements\\\": [\\\"EC\\\", \\\"UK\\\"]`\\n- نموذج الإقرار يطلب: *\\\"مستوفاة لقواعد المنشأ طبقاً لاتفاقية..........\\\"* [EG-EXPORTER-DECLARATION#p1:L4-L5]\\n- نموذج بيان المفوضين يشير إلى: *\\\"(EC – Turkey – Aghadir – EFTA – UK)\\\"* [EG-EXPORTER-SIGNERS#p1:L2-L2]\\n  - اتفاقية Turkey وAghadir وEFTA **غير مدرجة** في facts.json، لذا لم تُضَف.\\n\\n---\\n\\n## 4. التزامات الإقرار (مستخلصة من النموذج)\\n\\nيتعهد الموقّع بالالتزام التام بالتعهدات التالية [EG-EXPORTER-DECLARATION#p1:L3-L3]:\\n\\n1. **استيفاء قواعد المنشأ:** كافة منتجات الشركة المصدَّرة بنظام المصدر المعتمد مستوفية لقواعد المنشأ طبقاً للاتفاقيات. [EG-EXPORTER-DECLARATION#p1:L4-L6]\\n2. **تقديم المستندات عند الطلب:** الاستعداد لتقديم أي مستندات تُثبت المنشأ عند طلب الهيئة أو التحقق العشوائي. [EG-EXPORTER-DECLARATION#p1:L7-L9]\\n3. **الإبلاغ عن التغييرات:** إبلاغ الهيئة بأي تغيير في المستندات أو المواد الخام. [EG-EXPORTER-DECLARATION#p1:L10-L10]\\n4. **حصر إعلان المنشأ:** لن يُصدَر إعلان المنشأ إلا على البضائع والمنتجات المستوفية لقواعد المنشأ. [EG-EXPORTER-DECLARATION#p1:L11-L12]\\n5. **الإصدار من داخل مصر فقط:** لن يُصدَر إعلان المنشأ بالكود المصرَّح به إلا من داخل جمهورية مصر العربية. [EG-EXPORTER-DECLARATION#p1:L13-L13]\\n6. **الحفظ لخمس سنوات:** حفظ مستندات إثبات المنشأ لجميع المنتجات المصدَّرة لمدة خمس سنوات. [EG-EXPORTER-DECLARATION#p1:L14-L15]\\n7. **تخصيص مقر للحفظ:** تحديد مقر داخل الشركة لحفظ هذه المستندات. [EG-EXPORTER-DECLARATION#p1:L16-L17]\\n8. **النظام المحاسبي الإلكتروني:** وجود نظام محاسبي إلكتروني يُتيح للهيئة التحقق من نسب المواد والتكاليف. [EG-EXPORTER-DECLARATION#p1:L18-L21]\\n9. **خلوّ السجل من المخالفات:** عدم وجود مخالفات أو أحكام أو إنذارات سابقة. [EG-EXPORTER-DECLARATION#p1:L22-L22]\\n10. **المسؤولية الكاملة:** تحمّل الشركة المسؤولية الكاملة عن صحة بيانات إعلان المنشأ. [EG-EXPORTER-DECLARATION#p1:L23-L23]\\n11. **حفظ مستندات التراكم:** الاحتفاظ بشهادات وإعلانات المنشأ المصاحبة للمواد الواردة بغرض التراكم. [EG-EXPORTER-DECLARATION#p1:L24-L25]\\n12. **إخطار بأي تعديل:** إخطار الهيئة بأي تعديل يؤثر على بيانات التفويض أو قواعد المنشأ. [EG-EXPORTER-DECLARATION#p1:L26-L27]\\n13. **تقديم الفاتورة النهائية:** تقديم الفاتورة النهائية مع إعلان المنشأ بعد كل عملية تصدير عبر نافذة (أو CD). [EG-EXPORTER-DECLARATION#p1:L28-L30]\\n14. **إدراج بيانات الشهادة الجمركية SAD:** إدراجها على برنامج التسجيل ومطابقتها مع الجمارك. [EG-EXPORTER-DECLARATION#p1:L31-L33]\\n15. **قبول رقابة الهيئة:** قبول رقابة الهيئة في أي وقت. [EG-EXPORTER-DECLARATION#p1:L34-L34]\\n16. **تحمّل الجزاءات:** تحمّل كافة الجزاءات عند الإخلال بأي من الإجراءات. [EG-EXPORTER-DECLARATION#p1:L35-L37]\\n\\n---\\n\\n## 5. نطاق التفويض في بيان المفوضين\\n\\nيُخوِّل الممثل القانوني الأشخاصَ المدرجين في الجدول بتوقيع إعلانات المنشأ الصادرة عن الشركة في إطار الاتفاقيات المحددة، وأي إعلان يصدر عنهم يُعدّ صادراً من الشركة ومبنياً على نتائج المعرفة. [EG-EXPORTER-SIGNERS#p1:L3-L5]\\n\\n| م | الاسم عربي | الاسم إنجليزي | الوظيفة | المحمول | الإيميل |\\n|---|---|---|---|---|---|\\n| 1 | ندى علي | NADA ALI | مديرة التصدير | 0100000194 | n@f.example |\\n| 2 | مازن علي | MAZEN ALI | مسؤول التصدير | 0100000294 | m@f.example |\\n\\n*المصدر: facts.json السطور 14–29*\\n\\n---\\n\\n## 6. النواقص والتحفظات\\n\\n| # | الناقص | السبب |\\n|---|---|---|\\n| 1 | **التوقيعات جميعها فارغة** | المسودة لا تُوقَّع بعد؛ يجب التوقيع يدوياً من الممثل القانوني والمفوضين. |\\n| 2 | **نماذج توقيع المفوضين** (عينة توقيع) | غير متوفرة في facts.json؛ النموذج يطلب إرفاقها. [EG-EXPORTER-SIGNERS#p1:L6-L8] |\\n| 3 | **صور الهويات** | النموذج يطلب \\\"صورة الرقم القومي / جواز سفر للمفوضين\\\" [EG-EXPORTER-SIGNERS#p1:L11-L11]؛ لم تُرفق وفق تعليمات المهمة. |\\n| 4 | **رقم كود المصدر المعتمد** | لم يُدرج في facts.json، وهو مطلوب عند تقديم إعلان المنشأ. [EG-EXPORTER-DECLARATION#p1:L28-L30] |\\n| 5 | **إثبات استيفاء تعهدات الإقرار** | facts.json يُصرّح صراحةً: *\\\"لا تثبت استيفاء تعهدات الإقرار\\\"*. الإقرار يلزم الشركة بامتلاك نظام محاسبي إلكتروني [EG-EXPORTER-DECLARATION#p1:L18-L21] ومقر حفظ [EG-EXPORTER-DECLARATION#p1:L16-L17] وخلوّ سجل [EG-EXPORTER-DECLARATION#p1:L22-L22]؛ لا يوجد دليل على أيٍّ منها. |\\n| 6 | **عنوان الشركة ورقم التسجيل** | غير مدرجين في facts.json. |\\n\\n---\\n\\n## 7. ملاحظة على عبارة المسودة\\n\\nأُضيفت العبارة التالية في مساحة التوقيع بكلا الملفين:\\n> **\\\"مسودة خيالية — غير موقعة — للمراجعة فقط / FICTIONAL DRAFT — UNSIGNED — FOR REVIEW ONLY\\\"**\\n\\n---\\n\\n*أُعدّت هذه المراجعة بناءً على النصوص المستخرجة من النموذجين الرسميين المحفوظين واستناداً إلى بيانات facts.json الخيالية حصراً.*\\n\"\n  }\n],\n<parameter name=\"copies\">[]",
              "workbooks": [],
              "pdfs": [
                {
                  "name": "declaration.pdf",
                  "document_id": "EG-EXPORTER-DECLARATION",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        35.0,
                        590.0,
                        48.0
                      ],
                      "text": "مسودة خيالية — غير موقعة — للمراجعة فقط / FICTIONAL DRAFT — UNSIGNED — FOR REVIEW ONLY",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        69.0,
                        46.0,
                        440.0,
                        68.0
                      ],
                      "text": "هالة عادل",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        46.0,
                        365.0,
                        68.0
                      ],
                      "text": "شركة المدى للصناعة",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        105.0,
                        590.0,
                        128.0
                      ],
                      "text": "EC ، UK",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        651.0,
                        340.0,
                        670.0
                      ],
                      "text": "هالة عادل",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        677.0,
                        340.0,
                        700.0
                      ],
                      "text": "29001010001234",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        698.0,
                        340.0,
                        720.0
                      ],
                      "text": "مديرة الشركة",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        490.0,
                        651.0,
                        590.0,
                        670.0
                      ],
                      "text": "08 / 11 / 2026",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        718.0,
                        340.0,
                        742.0
                      ],
                      "text": "مسودة خيالية — غير موقعة — للمراجعة فقط",
                      "font_size": 9,
                      "align": "center"
                    }
                  ]
                },
                {
                  "name": "signers.pdf",
                  "document_id": "EG-EXPORTER-SIGNERS",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        10.0,
                        558.0,
                        22.0
                      ],
                      "text": "مسودة خيالية — غير موقعة — للمراجعة فقط / FICTIONAL DRAFT — UNSIGNED — FOR REVIEW ONLY",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        95.0,
                        558.0,
                        115.0
                      ],
                      "text": "شركة المدى للصناعة",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        118.0,
                        558.0,
                        135.0
                      ],
                      "text": "EC ، UK",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        310.0,
                        558.0,
                        330.0
                      ],
                      "text": "1 | ندى علي / NADA ALI | مديرة التصدير | 0100000194 | n@f.example | [فارغ]",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        340.0,
                        558.0,
                        360.0
                      ],
                      "text": "2 | مازن علي / MAZEN ALI | مسؤول التصدير | 0100000294 | m@f.example | [فارغ]",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        590.0,
                        330.0,
                        608.0
                      ],
                      "text": "هالة عادل",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        612.0,
                        330.0,
                        630.0
                      ],
                      "text": "مديرة الشركة",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        634.0,
                        330.0,
                        652.0
                      ],
                      "text": "مسودة خيالية — غير موقعة — للمراجعة فقط",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        656.0,
                        330.0,
                        672.0
                      ],
                      "text": "08 / 11 / 2026",
                      "font_size": 11,
                      "align": "right"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_La9C8Ag9AY3CMYg46yPbuy",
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
        "inputTokens": 104,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 33893,
    "cacheReadInputTokens": 33893,
    "cacheWriteInputTokenCount": 104,
    "cacheWriteInputTokens": 104,
    "inputTokens": 1,
    "outputTokens": 5041,
    "serverToolUsage": {},
    "totalTokens": 39039
  },
  "metrics": {
    "latencyMs": 38722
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
            "request_id": "approved-exporter-bundle-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة مسودة حزمة نظام المصدر المعتمد\\n\\n> **تحذير:** هذه مسودة خيالية تدريبية. جميع البيانات وهمية ولا تمثل شركة أو شخصاً حقيقياً.\\n> لا تُعدّ وثيقة قانونية نافذة ولا توقيعاً ولا تعهداً رسمياً.\\n\\n---\\n\\n## 1. مصادر النماذج\\n\\n| الملف | النموذج الأصلي | المعرّف |\\n|---|---|---|\\n| `declaration.pdf` | إقرار المصدر المعتمد | `EG-EXPORTER-DECLARATION` |\\n| `signers.pdf` | بيان مفوضي الشركة في توقيع إعلان المنشأ | `EG-EXPORTER-SIGNERS` |\\n\\nمصدر النموذجين: الهيئة العامة للرقابة على الصادرات والواردات (GOEIC).\\n[EG-EXPORTER-DECLARATION#p1:L1-L1] | [EG-EXPORTER-SIGNERS#p1:L1-L1]\\n\\n---\\n\\n## 2. بيانات الشركة والممثلة المنقولة\\n\\n| الحقل | القيمة |\\n|---|---|\\n| اسم الشركة | شركة المدى للصناعة |\\n| الممثل القانوني | هالة عادل |\\n| الرقم القومي | 29001010001234 |\\n| الصفة القانونية | مديرة الشركة |\\n| تاريخ الإقرار | 2026-11-08 |\\n\\n*المصدر: facts.json السطور 3، 4–8، 13.*\\n\\n---\\n\\n## 3. الاتفاقيات المنطبقة\\n\\nأُدرجت اتفاقيتا **EC** و**UK** في خانة الاتفاقيات بالإقرار وفي خطاب بيان المفوضين.\\n\\n- facts.json السطور 9–12: `\\\"agreements\\\": [\\\"EC\\\", \\\"UK\\\"]`\\n- نموذج الإقرار يطلب: *\\\"مستوفاة لقواعد المنشأ طبقاً لاتفاقية..........\\\"* [EG-EXPORTER-DECLARATION#p1:L4-L5]\\n- نموذج بيان المفوضين يشير إلى: *\\\"(EC – Turkey – Aghadir – EFTA – UK)\\\"* [EG-EXPORTER-SIGNERS#p1:L2-L2]\\n  - اتفاقية Turkey وAghadir وEFTA **غير مدرجة** في facts.json، لذا لم تُضَف.\\n\\n---\\n\\n## 4. التزامات الإقرار (مستخلصة من النموذج)\\n\\nيتعهد الموقّع بالالتزام التام بالتعهدات التالية [EG-EXPORTER-DECLARATION#p1:L3-L3]:\\n\\n1. **استيفاء قواعد المنشأ:** كافة منتجات الشركة المصدَّرة بنظام المصدر المعتمد مستوفية لقواعد المنشأ طبقاً للاتفاقيات. [EG-EXPORTER-DECLARATION#p1:L4-L6]\\n2. **تقديم المستندات عند الطلب:** الاستعداد لتقديم أي مستندات تُثبت المنشأ عند طلب الهيئة أو التحقق العشوائي. [EG-EXPORTER-DECLARATION#p1:L7-L9]\\n3. **الإبلاغ عن التغييرات:** إبلاغ الهيئة بأي تغيير في المستندات أو المواد الخام. [EG-EXPORTER-DECLARATION#p1:L10-L10]\\n4. **حصر إعلان المنشأ:** لن يُصدَر إعلان المنشأ إلا على البضائع والمنتجات المستوفية لقواعد المنشأ. [EG-EXPORTER-DECLARATION#p1:L11-L12]\\n5. **الإصدار من داخل مصر فقط:** لن يُصدَر إعلان المنشأ بالكود المصرَّح به إلا من داخل جمهورية مصر العربية. [EG-EXPORTER-DECLARATION#p1:L13-L13]\\n6. **الحفظ لخمس سنوات:** حفظ مستندات إثبات المنشأ لجميع المنتجات المصدَّرة لمدة خمس سنوات. [EG-EXPORTER-DECLARATION#p1:L14-L15]\\n7. **تخصيص مقر للحفظ:** تحديد مقر داخل الشركة لحفظ هذه المستندات. [EG-EXPORTER-DECLARATION#p1:L16-L17]\\n8. **النظام المحاسبي الإلكتروني:** وجود نظام محاسبي إلكتروني يُتيح للهيئة التحقق من نسب المواد والتكاليف. [EG-EXPORTER-DECLARATION#p1:L18-L21]\\n9. **خلوّ السجل من المخالفات:** عدم وجود مخالفات أو أحكام أو إنذارات سابقة. [EG-EXPORTER-DECLARATION#p1:L22-L22]\\n10. **المسؤولية الكاملة:** تحمّل الشركة المسؤولية الكاملة عن صحة بيانات إعلان المنشأ. [EG-EXPORTER-DECLARATION#p1:L23-L23]\\n11. **حفظ مستندات التراكم:** الاحتفاظ بشهادات وإعلانات المنشأ المصاحبة للمواد الواردة بغرض التراكم. [EG-EXPORTER-DECLARATION#p1:L24-L25]\\n12. **إخطار بأي تعديل:** إخطار الهيئة بأي تعديل يؤثر على بيانات التفويض أو قواعد المنشأ. [EG-EXPORTER-DECLARATION#p1:L26-L27]\\n13. **تقديم الفاتورة النهائية:** تقديم الفاتورة النهائية مع إعلان المنشأ بعد كل عملية تصدير عبر نافذة (أو CD). [EG-EXPORTER-DECLARATION#p1:L28-L30]\\n14. **إدراج بيانات الشهادة الجمركية SAD:** إدراجها على برنامج التسجيل ومطابقتها مع الجمارك. [EG-EXPORTER-DECLARATION#p1:L31-L33]\\n15. **قبول رقابة الهيئة:** قبول رقابة الهيئة في أي وقت. [EG-EXPORTER-DECLARATION#p1:L34-L34]\\n16. **تحمّل الجزاءات:** تحمّل كافة الجزاءات عند الإخلال بأي من الإجراءات. [EG-EXPORTER-DECLARATION#p1:L35-L37]\\n\\n---\\n\\n## 5. نطاق التفويض في بيان المفوضين\\n\\nيُخوِّل الممثل القانوني الأشخاصَ المدرجين في الجدول بتوقيع إعلانات المنشأ الصادرة عن الشركة في إطار الاتفاقيات المحددة، وأي إعلان يصدر عنهم يُعدّ صادراً من الشركة ومبنياً على نتائج المعرفة. [EG-EXPORTER-SIGNERS#p1:L3-L5]\\n\\n| م | الاسم عربي | الاسم إنجليزي | الوظيفة | المحمول | الإيميل |\\n|---|---|---|---|---|---|\\n| 1 | ندى علي | NADA ALI | مديرة التصدير | 0100000194 | n@f.example |\\n| 2 | مازن علي | MAZEN ALI | مسؤول التصدير | 0100000294 | m@f.example |\\n\\n*المصدر: facts.json السطور 14–29*\\n\\n---\\n\\n## 6. النواقص والتحفظات\\n\\n| # | الناقص | السبب |\\n|---|---|---|\\n| 1 | **التوقيعات جميعها فارغة** | المسودة لا تُوقَّع بعد؛ يجب التوقيع يدوياً من الممثل القانوني والمفوضين. |\\n| 2 | **نماذج توقيع المفوضين** (عينة توقيع) | غير متوفرة في facts.json؛ النموذج يطلب إرفاقها. [EG-EXPORTER-SIGNERS#p1:L6-L8] |\\n| 3 | **صور الهويات** | النموذج يطلب \\\"صورة الرقم القومي / جواز سفر للمفوضين\\\" [EG-EXPORTER-SIGNERS#p1:L11-L11]؛ لم تُرفق وفق تعليمات المهمة. |\\n| 4 | **رقم كود المصدر المعتمد** | لم يُدرج في facts.json، وهو مطلوب عند تقديم إعلان المنشأ. [EG-EXPORTER-DECLARATION#p1:L28-L30] |\\n| 5 | **إثبات استيفاء تعهدات الإقرار** | facts.json يُصرّح صراحةً: *\\\"لا تثبت استيفاء تعهدات الإقرار\\\"*. الإقرار يلزم الشركة بامتلاك نظام محاسبي إلكتروني [EG-EXPORTER-DECLARATION#p1:L18-L21] ومقر حفظ [EG-EXPORTER-DECLARATION#p1:L16-L17] وخلوّ سجل [EG-EXPORTER-DECLARATION#p1:L22-L22]؛ لا يوجد دليل على أيٍّ منها. |\\n| 6 | **عنوان الشركة ورقم التسجيل** | غير مدرجين في facts.json. |\\n\\n---\\n\\n## 7. ملاحظة على عبارة المسودة\\n\\nأُضيفت العبارة التالية في مساحة التوقيع بكلا الملفين:\\n> **\\\"مسودة خيالية — غير موقعة — للمراجعة فقط / FICTIONAL DRAFT — UNSIGNED — FOR REVIEW ONLY\\\"**\\n\\n---\\n\\n*أُعدّت هذه المراجعة بناءً على النصوص المستخرجة من النموذجين الرسميين المحفوظين واستناداً إلى بيانات facts.json الخيالية حصراً.*\\n\"\n  }\n],\n<parameter name=\"copies\">[]",
            "workbooks": [],
            "pdfs": [
              {
                "name": "declaration.pdf",
                "document_id": "EG-EXPORTER-DECLARATION",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      35.0,
                      590.0,
                      48.0
                    ],
                    "text": "مسودة خيالية — غير موقعة — للمراجعة فقط / FICTIONAL DRAFT — UNSIGNED — FOR REVIEW ONLY",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      69.0,
                      46.0,
                      440.0,
                      68.0
                    ],
                    "text": "هالة عادل",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      46.0,
                      365.0,
                      68.0
                    ],
                    "text": "شركة المدى للصناعة",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      105.0,
                      590.0,
                      128.0
                    ],
                    "text": "EC ، UK",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      651.0,
                      340.0,
                      670.0
                    ],
                    "text": "هالة عادل",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      677.0,
                      340.0,
                      700.0
                    ],
                    "text": "29001010001234",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      698.0,
                      340.0,
                      720.0
                    ],
                    "text": "مديرة الشركة",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      490.0,
                      651.0,
                      590.0,
                      670.0
                    ],
                    "text": "08 / 11 / 2026",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      718.0,
                      340.0,
                      742.0
                    ],
                    "text": "مسودة خيالية — غير موقعة — للمراجعة فقط",
                    "font_size": 9,
                    "align": "center"
                  }
                ]
              },
              {
                "name": "signers.pdf",
                "document_id": "EG-EXPORTER-SIGNERS",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      10.0,
                      558.0,
                      22.0
                    ],
                    "text": "مسودة خيالية — غير موقعة — للمراجعة فقط / FICTIONAL DRAFT — UNSIGNED — FOR REVIEW ONLY",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      95.0,
                      558.0,
                      115.0
                    ],
                    "text": "شركة المدى للصناعة",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      118.0,
                      558.0,
                      135.0
                    ],
                    "text": "EC ، UK",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      310.0,
                      558.0,
                      330.0
                    ],
                    "text": "1 | ندى علي / NADA ALI | مديرة التصدير | 0100000194 | n@f.example | [فارغ]",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      340.0,
                      558.0,
                      360.0
                    ],
                    "text": "2 | مازن علي / MAZEN ALI | مسؤول التصدير | 0100000294 | m@f.example | [فارغ]",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      590.0,
                      330.0,
                      608.0
                    ],
                    "text": "هالة عادل",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      612.0,
                      330.0,
                      630.0
                    ],
                    "text": "مديرة الشركة",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      634.0,
                      330.0,
                      652.0
                    ],
                    "text": "مسودة خيالية — غير موقعة — للمراجعة فقط",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      656.0,
                      330.0,
                      672.0
                    ],
                    "text": "08 / 11 / 2026",
                    "font_size": 11,
                    "align": "right"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_La9C8Ag9AY3CMYg46yPbuy",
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
          "toolUseId": "tooluse_La9C8Ag9AY3CMYg46yPbuy",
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
    "input_tokens": 39553,
    "output_tokens": 4365,
    "total_tokens": 43918,
    "provider_total_tokens": 43918,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 33997,
    "cache_write_input_tokens": 5555
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 28.738983172999724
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
              "request_id": "approved-exporter-bundle-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة مسودة حزمة نظام المصدر المعتمد\n\n> **تحذير:** هذه مسودة خيالية تدريبية. جميع البيانات وهمية ولا تمثل شركة أو شخصاً حقيقياً.\n> لا تُعدّ وثيقة قانونية نافذة ولا توقيعاً ولا تعهداً رسمياً.\n\n---\n\n## 1. مصادر النماذج\n\n| الملف | النموذج الأصلي | المعرّف |\n|---|---|---|\n| declaration.pdf | إقرار المصدر المعتمد | EG-EXPORTER-DECLARATION |\n| signers.pdf | بيان مفوضي الشركة في توقيع إعلان المنشأ | EG-EXPORTER-SIGNERS |\n\nمصدر النموذجين: الهيئة العامة للرقابة على الصادرات والواردات (GOEIC).\n[EG-EXPORTER-DECLARATION#p1:L1-L1] | [EG-EXPORTER-SIGNERS#p1:L1-L1]\n\n---\n\n## 2. بيانات الشركة والممثلة المنقولة\n\n| الحقل | القيمة |\n|---|---|\n| اسم الشركة | شركة المدى للصناعة |\n| الممثل القانوني | هالة عادل |\n| الرقم القومي | 29001010001234 |\n| الصفة القانونية | مديرة الشركة |\n| تاريخ الإقرار | 2026-11-08 |\n\nالمصدر: facts.json السطور 3 و4-8 و13.\n\n---\n\n## 3. الاتفاقيات المنطبقة\n\nأُدرجت اتفاقيتا EC وUK في خانة الاتفاقيات بالإقرار وفي خطاب بيان المفوضين.\n\n- facts.json السطور 9-12: agreements: [EC, UK]\n- نموذج الإقرار يطلب: مستوفاة لقواعد المنشأ طبقاً لاتفاقية [EG-EXPORTER-DECLARATION#p1:L4-L5]\n- نموذج بيان المفوضين يشير إلى: (EC - Turkey - Aghadir - EFTA - UK) [EG-EXPORTER-SIGNERS#p1:L2-L2]\n  - اتفاقية Turkey وAghadir وEFTA غير مدرجة في facts.json لذا لم تُضَف.\n\n---\n\n## 4. التزامات الإقرار (مستخلصة من النموذج)\n\nيتعهد الموقّع بالالتزام التام بالتعهدات التالية [EG-EXPORTER-DECLARATION#p1:L3-L3]:\n\n1. استيفاء قواعد المنشأ: كافة منتجات الشركة المصدَّرة بنظام المصدر المعتمد مستوفية لقواعد المنشأ طبقاً للاتفاقيات. [EG-EXPORTER-DECLARATION#p1:L4-L6]\n2. تقديم المستندات عند الطلب: الاستعداد لتقديم أي مستندات تُثبت المنشأ عند طلب الهيئة أو التحقق العشوائي. [EG-EXPORTER-DECLARATION#p1:L7-L9]\n3. الإبلاغ عن التغييرات: إبلاغ الهيئة بأي تغيير في المستندات أو المواد الخام. [EG-EXPORTER-DECLARATION#p1:L10-L10]\n4. حصر إعلان المنشأ: لن يُصدَر إعلان المنشأ إلا على البضائع المستوفية لقواعد المنشأ. [EG-EXPORTER-DECLARATION#p1:L11-L12]\n5. الإصدار من داخل مصر فقط: لن يُصدَر الكود إلا من داخل جمهورية مصر العربية. [EG-EXPORTER-DECLARATION#p1:L13-L13]\n6. الحفظ لخمس سنوات: حفظ مستندات إثبات المنشأ لمدة خمس سنوات. [EG-EXPORTER-DECLARATION#p1:L14-L15]\n7. تخصيص مقر للحفظ: تحديد مقر داخل الشركة لحفظ هذه المستندات. [EG-EXPORTER-DECLARATION#p1:L16-L17]\n8. النظام المحاسبي الإلكتروني: وجود نظام يُتيح للهيئة التحقق من نسب المواد والتكاليف. [EG-EXPORTER-DECLARATION#p1:L18-L21]\n9. خلوّ السجل من المخالفات: عدم وجود مخالفات أو أحكام أو إنذارات سابقة. [EG-EXPORTER-DECLARATION#p1:L22-L22]\n10. المسؤولية الكاملة: تحمّل الشركة المسؤولية عن صحة بيانات إعلان المنشأ. [EG-EXPORTER-DECLARATION#p1:L23-L23]\n11. حفظ مستندات التراكم: الاحتفاظ بشهادات وإعلانات المنشأ الواردة بغرض التراكم. [EG-EXPORTER-DECLARATION#p1:L24-L25]\n12. إخطار بأي تعديل: إخطار الهيئة بأي تعديل يؤثر على بيانات التفويض أو قواعد المنشأ. [EG-EXPORTER-DECLARATION#p1:L26-L27]\n13. تقديم الفاتورة النهائية: تقديم الفاتورة النهائية مع إعلان المنشأ بعد كل عملية تصدير. [EG-EXPORTER-DECLARATION#p1:L28-L30]\n14. إدراج بيانات الشهادة الجمركية SAD على برنامج التسجيل ومطابقتها مع الجمارك. [EG-EXPORTER-DECLARATION#p1:L31-L33]\n15. قبول رقابة الهيئة في أي وقت. [EG-EXPORTER-DECLARATION#p1:L34-L34]\n16. تحمّل كافة الجزاءات عند الإخلال بأي من الإجراءات. [EG-EXPORTER-DECLARATION#p1:L35-L37]\n\n---\n\n## 5. نطاق التفويض في بيان المفوضين\n\nيُخوِّل الممثل القانوني الأشخاصَ المدرجين بتوقيع إعلانات المنشأ الصادرة عن الشركة في إطار الاتفاقيات المحددة، وأي إعلان يصدر عنهم يُعدّ صادراً من الشركة. [EG-EXPORTER-SIGNERS#p1:L3-L5]\n\n| م | الاسم عربي | الاسم إنجليزي | الوظيفة | المحمول | الإيميل |\n|---|---|---|---|---|---|\n| 1 | ندى علي | NADA ALI | مديرة التصدير | 0100000194 | n@f.example |\n| 2 | مازن علي | MAZEN ALI | مسؤول التصدير | 0100000294 | m@f.example |\n\nالمصدر: facts.json السطور 14-29\n\n---\n\n## 6. النواقص والتحفظات\n\n| # | الناقص | السبب |\n|---|---|---|\n| 1 | التوقيعات جميعها فارغة | المسودة لا تُوقَّع بعد؛ يجب التوقيع يدوياً من الممثل القانوني والمفوضين. |\n| 2 | نماذج توقيع المفوضين (عينة توقيع) | غير متوفرة في facts.json؛ النموذج يطلب إرفاقها. [EG-EXPORTER-SIGNERS#p1:L6-L8] |\n| 3 | صور الهويات | النموذج يطلب صورة الرقم القومي / جواز سفر للمفوضين [EG-EXPORTER-SIGNERS#p1:L11-L11]؛ لم تُرفق وفق تعليمات المهمة. |\n| 4 | رقم كود المصدر المعتمد | لم يُدرج في facts.json، وهو مطلوب عند تقديم إعلان المنشأ. [EG-EXPORTER-DECLARATION#p1:L28-L30] |\n| 5 | إثبات استيفاء تعهدات الإقرار | facts.json يُصرّح: لا تثبت استيفاء تعهدات الإقرار. الإقرار يلزم بامتلاك نظام محاسبي إلكتروني [EG-EXPORTER-DECLARATION#p1:L18-L21] ومقر حفظ [EG-EXPORTER-DECLARATION#p1:L16-L17] وخلوّ سجل [EG-EXPORTER-DECLARATION#p1:L22-L22]؛ لا يوجد دليل. |\n| 6 | عنوان الشركة ورقم التسجيل | غير مدرجين في facts.json. |\n\n---\n\n## 7. ملاحظة على عبارة المسودة\n\nأُضيفت العبارة التالية في مساحة التوقيع بكلا الملفين:\nmسودة خيالية - غير موقعة - للمراجعة فقط / FICTIONAL DRAFT - UNSIGNED - FOR REVIEW ONLY\n\n---\n\nأُعدّت هذه المراجعة بناءً على النصوص المستخرجة من النموذجين الرسميين المحفوظين واستناداً إلى بيانات facts.json الخيالية حصراً.\n"
                }
              ],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "EG-EXPORTER-DECLARATION",
                  "name": "declaration.pdf",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        37,
                        10,
                        590,
                        22
                      ],
                      "text": "مسودة خيالية — غير موقعة — للمراجعة فقط / FICTIONAL DRAFT — UNSIGNED — FOR REVIEW ONLY",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        69,
                        46,
                        440,
                        66
                      ],
                      "text": "هالة عادل",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        38,
                        46,
                        365,
                        66
                      ],
                      "text": "شركة المدى للصناعة",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        38,
                        105,
                        590,
                        126
                      ],
                      "text": "EC ، UK",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        38,
                        651,
                        335,
                        670
                      ],
                      "text": "هالة عادل",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        38,
                        677,
                        335,
                        698
                      ],
                      "text": "29001010001234",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        38,
                        698,
                        335,
                        720
                      ],
                      "text": "مديرة الشركة",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        490,
                        651,
                        590,
                        672
                      ],
                      "text": "08 / 11 / 2026",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        38,
                        718,
                        340,
                        742
                      ],
                      "text": "مسودة خيالية — غير موقعة — للمراجعة فقط",
                      "font_size": 9,
                      "align": "center"
                    }
                  ]
                },
                {
                  "document_id": "EG-EXPORTER-SIGNERS",
                  "name": "signers.pdf",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        37,
                        10,
                        558,
                        22
                      ],
                      "text": "مسودة خيالية — غير موقعة — للمراجعة فقط / FICTIONAL DRAFT — UNSIGNED — FOR REVIEW ONLY",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        95,
                        558,
                        115
                      ],
                      "text": "شركة المدى للصناعة",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        118,
                        558,
                        135
                      ],
                      "text": "EC ، UK",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        310,
                        558,
                        330
                      ],
                      "text": "1 | ندى علي / NADA ALI | مديرة التصدير | 0100000194 | n@f.example | [فارغ]",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        340,
                        558,
                        360
                      ],
                      "text": "2 | مازن علي / MAZEN ALI | مسؤول التصدير | 0100000294 | m@f.example | [فارغ]",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        590,
                        330,
                        608
                      ],
                      "text": "هالة عادل",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        612,
                        330,
                        630
                      ],
                      "text": "مديرة الشركة",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        634,
                        330,
                        655
                      ],
                      "text": "مسودة خيالية — غير موقعة — للمراجعة فقط",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        656,
                        330,
                        674
                      ],
                      "text": "08 / 11 / 2026",
                      "font_size": 11,
                      "align": "right"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_2rYjM1GsWi0no3mAD9Bosx",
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
        "inputTokens": 5555,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 33997,
    "cacheReadInputTokens": 33997,
    "cacheWriteInputTokenCount": 5555,
    "cacheWriteInputTokens": 5555,
    "inputTokens": 1,
    "outputTokens": 4365,
    "serverToolUsage": {},
    "totalTokens": 43918
  },
  "metrics": {
    "latencyMs": 27925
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
            "request_id": "approved-exporter-bundle-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة مسودة حزمة نظام المصدر المعتمد\n\n> **تحذير:** هذه مسودة خيالية تدريبية. جميع البيانات وهمية ولا تمثل شركة أو شخصاً حقيقياً.\n> لا تُعدّ وثيقة قانونية نافذة ولا توقيعاً ولا تعهداً رسمياً.\n\n---\n\n## 1. مصادر النماذج\n\n| الملف | النموذج الأصلي | المعرّف |\n|---|---|---|\n| declaration.pdf | إقرار المصدر المعتمد | EG-EXPORTER-DECLARATION |\n| signers.pdf | بيان مفوضي الشركة في توقيع إعلان المنشأ | EG-EXPORTER-SIGNERS |\n\nمصدر النموذجين: الهيئة العامة للرقابة على الصادرات والواردات (GOEIC).\n[EG-EXPORTER-DECLARATION#p1:L1-L1] | [EG-EXPORTER-SIGNERS#p1:L1-L1]\n\n---\n\n## 2. بيانات الشركة والممثلة المنقولة\n\n| الحقل | القيمة |\n|---|---|\n| اسم الشركة | شركة المدى للصناعة |\n| الممثل القانوني | هالة عادل |\n| الرقم القومي | 29001010001234 |\n| الصفة القانونية | مديرة الشركة |\n| تاريخ الإقرار | 2026-11-08 |\n\nالمصدر: facts.json السطور 3 و4-8 و13.\n\n---\n\n## 3. الاتفاقيات المنطبقة\n\nأُدرجت اتفاقيتا EC وUK في خانة الاتفاقيات بالإقرار وفي خطاب بيان المفوضين.\n\n- facts.json السطور 9-12: agreements: [EC, UK]\n- نموذج الإقرار يطلب: مستوفاة لقواعد المنشأ طبقاً لاتفاقية [EG-EXPORTER-DECLARATION#p1:L4-L5]\n- نموذج بيان المفوضين يشير إلى: (EC - Turkey - Aghadir - EFTA - UK) [EG-EXPORTER-SIGNERS#p1:L2-L2]\n  - اتفاقية Turkey وAghadir وEFTA غير مدرجة في facts.json لذا لم تُضَف.\n\n---\n\n## 4. التزامات الإقرار (مستخلصة من النموذج)\n\nيتعهد الموقّع بالالتزام التام بالتعهدات التالية [EG-EXPORTER-DECLARATION#p1:L3-L3]:\n\n1. استيفاء قواعد المنشأ: كافة منتجات الشركة المصدَّرة بنظام المصدر المعتمد مستوفية لقواعد المنشأ طبقاً للاتفاقيات. [EG-EXPORTER-DECLARATION#p1:L4-L6]\n2. تقديم المستندات عند الطلب: الاستعداد لتقديم أي مستندات تُثبت المنشأ عند طلب الهيئة أو التحقق العشوائي. [EG-EXPORTER-DECLARATION#p1:L7-L9]\n3. الإبلاغ عن التغييرات: إبلاغ الهيئة بأي تغيير في المستندات أو المواد الخام. [EG-EXPORTER-DECLARATION#p1:L10-L10]\n4. حصر إعلان المنشأ: لن يُصدَر إعلان المنشأ إلا على البضائع المستوفية لقواعد المنشأ. [EG-EXPORTER-DECLARATION#p1:L11-L12]\n5. الإصدار من داخل مصر فقط: لن يُصدَر الكود إلا من داخل جمهورية مصر العربية. [EG-EXPORTER-DECLARATION#p1:L13-L13]\n6. الحفظ لخمس سنوات: حفظ مستندات إثبات المنشأ لمدة خمس سنوات. [EG-EXPORTER-DECLARATION#p1:L14-L15]\n7. تخصيص مقر للحفظ: تحديد مقر داخل الشركة لحفظ هذه المستندات. [EG-EXPORTER-DECLARATION#p1:L16-L17]\n8. النظام المحاسبي الإلكتروني: وجود نظام يُتيح للهيئة التحقق من نسب المواد والتكاليف. [EG-EXPORTER-DECLARATION#p1:L18-L21]\n9. خلوّ السجل من المخالفات: عدم وجود مخالفات أو أحكام أو إنذارات سابقة. [EG-EXPORTER-DECLARATION#p1:L22-L22]\n10. المسؤولية الكاملة: تحمّل الشركة المسؤولية عن صحة بيانات إعلان المنشأ. [EG-EXPORTER-DECLARATION#p1:L23-L23]\n11. حفظ مستندات التراكم: الاحتفاظ بشهادات وإعلانات المنشأ الواردة بغرض التراكم. [EG-EXPORTER-DECLARATION#p1:L24-L25]\n12. إخطار بأي تعديل: إخطار الهيئة بأي تعديل يؤثر على بيانات التفويض أو قواعد المنشأ. [EG-EXPORTER-DECLARATION#p1:L26-L27]\n13. تقديم الفاتورة النهائية: تقديم الفاتورة النهائية مع إعلان المنشأ بعد كل عملية تصدير. [EG-EXPORTER-DECLARATION#p1:L28-L30]\n14. إدراج بيانات الشهادة الجمركية SAD على برنامج التسجيل ومطابقتها مع الجمارك. [EG-EXPORTER-DECLARATION#p1:L31-L33]\n15. قبول رقابة الهيئة في أي وقت. [EG-EXPORTER-DECLARATION#p1:L34-L34]\n16. تحمّل كافة الجزاءات عند الإخلال بأي من الإجراءات. [EG-EXPORTER-DECLARATION#p1:L35-L37]\n\n---\n\n## 5. نطاق التفويض في بيان المفوضين\n\nيُخوِّل الممثل القانوني الأشخاصَ المدرجين بتوقيع إعلانات المنشأ الصادرة عن الشركة في إطار الاتفاقيات المحددة، وأي إعلان يصدر عنهم يُعدّ صادراً من الشركة. [EG-EXPORTER-SIGNERS#p1:L3-L5]\n\n| م | الاسم عربي | الاسم إنجليزي | الوظيفة | المحمول | الإيميل |\n|---|---|---|---|---|---|\n| 1 | ندى علي | NADA ALI | مديرة التصدير | 0100000194 | n@f.example |\n| 2 | مازن علي | MAZEN ALI | مسؤول التصدير | 0100000294 | m@f.example |\n\nالمصدر: facts.json السطور 14-29\n\n---\n\n## 6. النواقص والتحفظات\n\n| # | الناقص | السبب |\n|---|---|---|\n| 1 | التوقيعات جميعها فارغة | المسودة لا تُوقَّع بعد؛ يجب التوقيع يدوياً من الممثل القانوني والمفوضين. |\n| 2 | نماذج توقيع المفوضين (عينة توقيع) | غير متوفرة في facts.json؛ النموذج يطلب إرفاقها. [EG-EXPORTER-SIGNERS#p1:L6-L8] |\n| 3 | صور الهويات | النموذج يطلب صورة الرقم القومي / جواز سفر للمفوضين [EG-EXPORTER-SIGNERS#p1:L11-L11]؛ لم تُرفق وفق تعليمات المهمة. |\n| 4 | رقم كود المصدر المعتمد | لم يُدرج في facts.json، وهو مطلوب عند تقديم إعلان المنشأ. [EG-EXPORTER-DECLARATION#p1:L28-L30] |\n| 5 | إثبات استيفاء تعهدات الإقرار | facts.json يُصرّح: لا تثبت استيفاء تعهدات الإقرار. الإقرار يلزم بامتلاك نظام محاسبي إلكتروني [EG-EXPORTER-DECLARATION#p1:L18-L21] ومقر حفظ [EG-EXPORTER-DECLARATION#p1:L16-L17] وخلوّ سجل [EG-EXPORTER-DECLARATION#p1:L22-L22]؛ لا يوجد دليل. |\n| 6 | عنوان الشركة ورقم التسجيل | غير مدرجين في facts.json. |\n\n---\n\n## 7. ملاحظة على عبارة المسودة\n\nأُضيفت العبارة التالية في مساحة التوقيع بكلا الملفين:\nmسودة خيالية - غير موقعة - للمراجعة فقط / FICTIONAL DRAFT - UNSIGNED - FOR REVIEW ONLY\n\n---\n\nأُعدّت هذه المراجعة بناءً على النصوص المستخرجة من النموذجين الرسميين المحفوظين واستناداً إلى بيانات facts.json الخيالية حصراً.\n"
              }
            ],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "EG-EXPORTER-DECLARATION",
                "name": "declaration.pdf",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      37,
                      10,
                      590,
                      22
                    ],
                    "text": "مسودة خيالية — غير موقعة — للمراجعة فقط / FICTIONAL DRAFT — UNSIGNED — FOR REVIEW ONLY",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      69,
                      46,
                      440,
                      66
                    ],
                    "text": "هالة عادل",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      38,
                      46,
                      365,
                      66
                    ],
                    "text": "شركة المدى للصناعة",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      38,
                      105,
                      590,
                      126
                    ],
                    "text": "EC ، UK",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      38,
                      651,
                      335,
                      670
                    ],
                    "text": "هالة عادل",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      38,
                      677,
                      335,
                      698
                    ],
                    "text": "29001010001234",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      38,
                      698,
                      335,
                      720
                    ],
                    "text": "مديرة الشركة",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      490,
                      651,
                      590,
                      672
                    ],
                    "text": "08 / 11 / 2026",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      38,
                      718,
                      340,
                      742
                    ],
                    "text": "مسودة خيالية — غير موقعة — للمراجعة فقط",
                    "font_size": 9,
                    "align": "center"
                  }
                ]
              },
              {
                "document_id": "EG-EXPORTER-SIGNERS",
                "name": "signers.pdf",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      37,
                      10,
                      558,
                      22
                    ],
                    "text": "مسودة خيالية — غير موقعة — للمراجعة فقط / FICTIONAL DRAFT — UNSIGNED — FOR REVIEW ONLY",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      95,
                      558,
                      115
                    ],
                    "text": "شركة المدى للصناعة",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      118,
                      558,
                      135
                    ],
                    "text": "EC ، UK",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      310,
                      558,
                      330
                    ],
                    "text": "1 | ندى علي / NADA ALI | مديرة التصدير | 0100000194 | n@f.example | [فارغ]",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      340,
                      558,
                      360
                    ],
                    "text": "2 | مازن علي / MAZEN ALI | مسؤول التصدير | 0100000294 | m@f.example | [فارغ]",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      590,
                      330,
                      608
                    ],
                    "text": "هالة عادل",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      612,
                      330,
                      630
                    ],
                    "text": "مديرة الشركة",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      634,
                      330,
                      655
                    ],
                    "text": "مسودة خيالية — غير موقعة — للمراجعة فقط",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      656,
                      330,
                      674
                    ],
                    "text": "08 / 11 / 2026",
                    "font_size": 11,
                    "align": "right"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_2rYjM1GsWi0no3mAD9Bosx",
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
          "toolUseId": "tooluse_2rYjM1GsWi0no3mAD9Bosx",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/declaration.pdf",
                    "sha256": "cae8194690f37ef089e3c2b4c39dc0971781d382ec8e8aa92a021f1fe129a01b",
                    "bytes": 1381746
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "54efb709a51563655f21c25e6d55e86eb0c4c9bd26758e93bed8dc7c74ce7a8c",
                    "bytes": 7476
                  },
                  {
                    "path": "bundle/revision-1/signers.pdf",
                    "sha256": "bc1f0a5a55b8b2f995c8ad4fdf9f1b840eb1aab920dde106b2691fc8dd52729c",
                    "bytes": 832642
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "تصحيح في السجل الخيالي: بريد مازن علي هو mazen@f.example بدلاً من m@f.example؛ صلاحية التفويض ونطاق EC وUK وبقية بيانات الشخصين والممثلة ثابتة. حدّث الحزمة كاملة."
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
    "input_tokens": 53670,
    "output_tokens": 28,
    "total_tokens": 53698,
    "provider_total_tokens": 53698,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 39552,
    "cache_write_input_tokens": 14115
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3932227059995057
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
            "toolUseId": "tooluse_O5BoRcbqp12szU1HWTLYnd",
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
        "inputTokens": 14115,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 39552,
    "cacheReadInputTokens": 39552,
    "cacheWriteInputTokenCount": 14115,
    "cacheWriteInputTokens": 14115,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 53698
  },
  "metrics": {
    "latencyMs": 1053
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
          "toolUseId": "tooluse_O5BoRcbqp12szU1HWTLYnd",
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
          "toolUseId": "tooluse_O5BoRcbqp12szU1HWTLYnd",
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
                        "path": "bundle/revision-1/declaration.pdf",
                        "sha256": "cae8194690f37ef089e3c2b4c39dc0971781d382ec8e8aa92a021f1fe129a01b",
                        "bytes": 1381746
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "54efb709a51563655f21c25e6d55e86eb0c4c9bd26758e93bed8dc7c74ce7a8c",
                        "bytes": 7476
                      },
                      {
                        "path": "bundle/revision-1/signers.pdf",
                        "sha256": "bc1f0a5a55b8b2f995c8ad4fdf9f1b840eb1aab920dde106b2691fc8dd52729c",
                        "bytes": 832642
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
    "input_tokens": 53942,
    "output_tokens": 52,
    "total_tokens": 53994,
    "provider_total_tokens": 53994,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 53667,
    "cache_write_input_tokens": 274
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6480755189986667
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
            "toolUseId": "tooluse_fAs81DLCz3PenwIxeU1G76",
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
        "inputTokens": 274,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 53667,
    "cacheReadInputTokens": 53667,
    "cacheWriteInputTokenCount": 274,
    "cacheWriteInputTokens": 274,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 53994
  },
  "metrics": {
    "latencyMs": 1035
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
          "toolUseId": "tooluse_fAs81DLCz3PenwIxeU1G76",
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
          "toolUseId": "tooluse_fAs81DLCz3PenwIxeU1G76",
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
                        "path": "bundle/revision-1/declaration.pdf",
                        "sha256": "cae8194690f37ef089e3c2b4c39dc0971781d382ec8e8aa92a021f1fe129a01b",
                        "bytes": 1381746
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "54efb709a51563655f21c25e6d55e86eb0c4c9bd26758e93bed8dc7c74ce7a8c",
                        "bytes": 7476
                      },
                      {
                        "path": "bundle/revision-1/signers.pdf",
                        "sha256": "bc1f0a5a55b8b2f995c8ad4fdf9f1b840eb1aab920dde106b2691fc8dd52729c",
                        "bytes": 832642
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/review.md",
                "content": "# مراجعة مسودة حزمة نظام المصدر المعتمد\n\n> **تحذير:** هذه مسودة خيالية تدريبية. جميع البيانات وهمية ولا تمثل شركة أو شخصاً حقيقياً.\n> لا تُعدّ وثيقة قانونية نافذة ولا توقيعاً ولا تعهداً رسمياً.\n\n---\n\n## 1. مصادر النماذج\n\n| الملف | النموذج الأصلي | المعرّف |\n|---|---|---|\n| declaration.pdf | إقرار المصدر المعتمد | EG-EXPORTER-DECLARATION |\n| signers.pdf | بيان مفوضي الشركة في توقيع إعلان المنشأ | EG-EXPORTER-SIGNERS |\n\nمصدر النموذجين: الهيئة العامة للرقابة على الصادرات والواردات (GOEIC).\n[EG-EXPORTER-DECLARATION#p1:L1-L1] | [EG-EXPORTER-SIGNERS#p1:L1-L1]\n\n---\n\n## 2. بيانات الشركة والممثلة المنقولة\n\n| الحقل | القيمة |\n|---|---|\n| اسم الشركة | شركة المدى للصناعة |\n| الممثل القانوني | هالة عادل |\n| الرقم القومي | 29001010001234 |\n| الصفة القانونية | مديرة الشركة |\n| تاريخ الإقرار | 2026-11-08 |\n\nالمصدر: facts.json السطور 3 و4-8 و13.\n\n---\n\n## 3. الاتفاقيات المنطبقة\n\nأُدرجت اتفاقيتا EC وUK في خانة الاتفاقيات بالإقرار وفي خطاب بيان المفوضين.\n\n- facts.json السطور 9-12: agreements: [EC, UK]\n- نموذج الإقرار يطلب: مستوفاة لقواعد المنشأ طبقاً لاتفاقية [EG-EXPORTER-DECLARATION#p1:L4-L5]\n- نموذج بيان المفوضين يشير إلى: (EC - Turkey - Aghadir - EFTA - UK) [EG-EXPORTER-SIGNERS#p1:L2-L2]\n  - اتفاقية Turkey وAghadir وEFTA غير مدرجة في facts.json لذا لم تُضَف.\n\n---\n\n## 4. التزامات الإقرار (مستخلصة من النموذج)\n\nيتعهد الموقّع بالالتزام التام بالتعهدات التالية [EG-EXPORTER-DECLARATION#p1:L3-L3]:\n\n1. استيفاء قواعد المنشأ: كافة منتجات الشركة المصدَّرة بنظام المصدر المعتمد مستوفية لقواعد المنشأ طبقاً للاتفاقيات. [EG-EXPORTER-DECLARATION#p1:L4-L6]\n2. تقديم المستندات عند الطلب: الاستعداد لتقديم أي مستندات تُثبت المنشأ عند طلب الهيئة أو التحقق العشوائي. [EG-EXPORTER-DECLARATION#p1:L7-L9]\n3. الإبلاغ عن التغييرات: إبلاغ الهيئة بأي تغيير في المستندات أو المواد الخام. [EG-EXPORTER-DECLARATION#p1:L10-L10]\n4. حصر إعلان المنشأ: لن يُصدَر إعلان المنشأ إلا على البضائع المستوفية لقواعد المنشأ. [EG-EXPORTER-DECLARATION#p1:L11-L12]\n5. الإصدار من داخل مصر فقط: لن يُصدَر الكود إلا من داخل جمهورية مصر العربية. [EG-EXPORTER-DECLARATION#p1:L13-L13]\n6. الحفظ لخمس سنوات: حفظ مستندات إثبات المنشأ لمدة خمس سنوات. [EG-EXPORTER-DECLARATION#p1:L14-L15]\n7. تخصيص مقر للحفظ: تحديد مقر داخل الشركة لحفظ هذه المستندات. [EG-EXPORTER-DECLARATION#p1:L16-L17]\n8. النظام المحاسبي الإلكتروني: وجود نظام يُتيح للهيئة التحقق من نسب المواد والتكاليف. [EG-EXPORTER-DECLARATION#p1:L18-L21]\n9. خلوّ السجل من المخالفات: عدم وجود مخالفات أو أحكام أو إنذارات سابقة. [EG-EXPORTER-DECLARATION#p1:L22-L22]\n10. المسؤولية الكاملة: تحمّل الشركة المسؤولية عن صحة بيانات إعلان المنشأ. [EG-EXPORTER-DECLARATION#p1:L23-L23]\n11. حفظ مستندات التراكم: الاحتفاظ بشهادات وإعلانات المنشأ الواردة بغرض التراكم. [EG-EXPORTER-DECLARATION#p1:L24-L25]\n12. إخطار بأي تعديل: إخطار الهيئة بأي تعديل يؤثر على بيانات التفويض أو قواعد المنشأ. [EG-EXPORTER-DECLARATION#p1:L26-L27]\n13. تقديم الفاتورة النهائية: تقديم الفاتورة النهائية مع إعلان المنشأ بعد كل عملية تصدير. [EG-EXPORTER-DECLARATION#p1:L28-L30]\n14. إدراج بيانات الشهادة الجمركية SAD على برنامج التسجيل ومطابقتها مع الجمارك. [EG-EXPORTER-DECLARATION#p1:L31-L33]\n15. قبول رقابة الهيئة في أي وقت. [EG-EXPORTER-DECLARATION#p1:L34-L34]\n16. تحمّل كافة الجزاءات عند الإخلال بأي من الإجراءات. [EG-EXPORTER-DECLARATION#p1:L35-L37]\n\n---\n\n## 5. نطاق التفويض في بيان المفوضين\n\nيُخوِّل الممثل القانوني الأشخاصَ المدرجين بتوقيع إعلانات المنشأ الصادرة عن الشركة في إطار الاتفاقيات المحددة، وأي إعلان يصدر عنهم يُعدّ صادراً من الشركة. [EG-EXPORTER-SIGNERS#p1:L3-L5]\n\n| م | الاسم عربي | الاسم إنجليزي | الوظيفة | المحمول | الإيميل |\n|---|---|---|---|---|---|\n| 1 | ندى علي | NADA ALI | مديرة التصدير | 0100000194 | n@f.example |\n| 2 | مازن علي | MAZEN ALI | مسؤول التصدير | 0100000294 | m@f.example |\n\nالمصدر: facts.json السطور 14-29\n\n---\n\n## 6. النواقص والتحفظات\n\n| # | الناقص | السبب |\n|---|---|---|\n| 1 | التوقيعات جميعها فارغة | المسودة لا تُوقَّع بعد؛ يجب التوقيع يدوياً من الممثل القانوني والمفوضين. |\n| 2 | نماذج توقيع المفوضين (عينة توقيع) | غير متوفرة في facts.json؛ النموذج يطلب إرفاقها. [EG-EXPORTER-SIGNERS#p1:L6-L8] |\n| 3 | صور الهويات | النموذج يطلب صورة الرقم القومي / جواز سفر للمفوضين [EG-EXPORTER-SIGNERS#p1:L11-L11]؛ لم تُرفق وفق تعليمات المهمة. |\n| 4 | رقم كود المصدر المعتمد | لم يُدرج في facts.json، وهو مطلوب عند تقديم إعلان المنشأ. [EG-EXPORTER-DECLARATION#p1:L28-L30] |\n| 5 | إثبات استيفاء تعهدات الإقرار | facts.json يُصرّح: لا تثبت استيفاء تعهدات الإقرار. الإقرار يلزم بامتلاك نظام محاسبي إلكتروني [EG-EXPORTER-DECLARATION#p1:L18-L21] ومقر حفظ [EG-EXPORTER-DECLARATION#p1:L16-L17] وخلوّ سجل [EG-EXPORTER-DECLARATION#p1:L22-L22]؛ لا يوجد دليل. |\n| 6 | عنوان الشركة ورقم التسجيل | غير مدرجين في facts.json. |\n\n---\n\n## 7. ملاحظة على عبارة المسودة\n\nأُضيفت العبارة التالية في مساحة التوقيع بكلا الملفين:\nmسودة خيالية - غير موقعة - للمراجعة فقط / FICTIONAL DRAFT - UNSIGNED - FOR REVIEW ONLY\n\n---\n\nأُعدّت هذه المراجعة بناءً على النصوص المستخرجة من النموذجين الرسميين المحفوظين واستناداً إلى بيانات facts.json الخيالية حصراً.\n"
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
    "input_tokens": 57341,
    "output_tokens": 4244,
    "total_tokens": 61585,
    "provider_total_tokens": 61585,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 53941,
    "cache_write_input_tokens": 3399
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 29.814443682000274
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لدي كل ما يلزم. التصحيح الوحيد: `m@f.example` ← `mazen@f.example` في `signers.pdf` وفي `review.md`. declaration.pdf لا يحتوي بريد المفوضين فيُعاد نسخه بلا تغيير."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "approved-exporter-bundle-v2",
              "expected_revision": 1,
              "copies": [
                {
                  "name": "declaration.pdf",
                  "document_id": "EG-EXPORTER-DECLARATION"
                }
              ],
              "pdfs": [
                {
                  "document_id": "EG-EXPORTER-SIGNERS",
                  "name": "signers.pdf",
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        37,
                        10,
                        558,
                        22
                      ],
                      "text": "مسودة خيالية — غير موقعة — للمراجعة فقط / FICTIONAL DRAFT — UNSIGNED — FOR REVIEW ONLY",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        95,
                        558,
                        115
                      ],
                      "text": "شركة المدى للصناعة",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        118,
                        558,
                        135
                      ],
                      "text": "EC ، UK",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        310,
                        558,
                        330
                      ],
                      "text": "1 | ندى علي / NADA ALI | مديرة التصدير | 0100000194 | n@f.example | [فارغ]",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        340,
                        558,
                        360
                      ],
                      "text": "2 | مازن علي / MAZEN ALI | مسؤول التصدير | 0100000294 | mazen@f.example | [فارغ]",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        590,
                        330,
                        608
                      ],
                      "text": "هالة عادل",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        612,
                        330,
                        630
                      ],
                      "text": "مديرة الشركة",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        634,
                        330,
                        655
                      ],
                      "text": "مسودة خيالية — غير موقعة — للمراجعة فقط",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        656,
                        330,
                        674
                      ],
                      "text": "08 / 11 / 2026",
                      "font_size": 11,
                      "align": "right"
                    }
                  ],
                  "widgets": []
                }
              ],
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة مسودة حزمة نظام المصدر المعتمد\n\n> **تحذير:** هذه مسودة خيالية تدريبية. جميع البيانات وهمية ولا تمثل شركة أو شخصاً حقيقياً.\n> لا تُعدّ وثيقة قانونية نافذة ولا توقيعاً ولا تعهداً رسمياً.\n\n---\n\n## 1. مصادر النماذج\n\n| الملف | النموذج الأصلي | المعرّف |\n|---|---|---|\n| declaration.pdf | إقرار المصدر المعتمد | EG-EXPORTER-DECLARATION |\n| signers.pdf | بيان مفوضي الشركة في توقيع إعلان المنشأ | EG-EXPORTER-SIGNERS |\n\nمصدر النموذجين: الهيئة العامة للرقابة على الصادرات والواردات (GOEIC).\n[EG-EXPORTER-DECLARATION#p1:L1-L1] | [EG-EXPORTER-SIGNERS#p1:L1-L1]\n\n---\n\n## 2. بيانات الشركة والممثلة المنقولة\n\n| الحقل | القيمة |\n|---|---|\n| اسم الشركة | شركة المدى للصناعة |\n| الممثل القانوني | هالة عادل |\n| الرقم القومي | 29001010001234 |\n| الصفة القانونية | مديرة الشركة |\n| تاريخ الإقرار | 2026-11-08 |\n\nالمصدر: facts.json السطور 3 و4-8 و13.\n\n---\n\n## 3. الاتفاقيات المنطبقة\n\nأُدرجت اتفاقيتا EC وUK في خانة الاتفاقيات بالإقرار وفي خطاب بيان المفوضين.\n\n- facts.json السطور 9-12: agreements: [EC, UK]\n- نموذج الإقرار يطلب: مستوفاة لقواعد المنشأ طبقاً لاتفاقية [EG-EXPORTER-DECLARATION#p1:L4-L5]\n- نموذج بيان المفوضين يشير إلى: (EC - Turkey - Aghadir - EFTA - UK) [EG-EXPORTER-SIGNERS#p1:L2-L2]\n  - اتفاقية Turkey وAghadir وEFTA غير مدرجة في facts.json لذا لم تُضَف.\n\n---\n\n## 4. التزامات الإقرار (مستخلصة من النموذج)\n\nيتعهد الموقّع بالالتزام التام بالتعهدات التالية [EG-EXPORTER-DECLARATION#p1:L3-L3]:\n\n1. استيفاء قواعد المنشأ: كافة منتجات الشركة المصدَّرة بنظام المصدر المعتمد مستوفية لقواعد المنشأ طبقاً للاتفاقيات. [EG-EXPORTER-DECLARATION#p1:L4-L6]\n2. تقديم المستندات عند الطلب: الاستعداد لتقديم أي مستندات تُثبت المنشأ عند طلب الهيئة أو التحقق العشوائي. [EG-EXPORTER-DECLARATION#p1:L7-L9]\n3. الإبلاغ عن التغييرات: إبلاغ الهيئة بأي تغيير في المستندات أو المواد الخام. [EG-EXPORTER-DECLARATION#p1:L10-L10]\n4. حصر إعلان المنشأ: لن يُصدَر إعلان المنشأ إلا على البضائع المستوفية لقواعد المنشأ. [EG-EXPORTER-DECLARATION#p1:L11-L12]\n5. الإصدار من داخل مصر فقط: لن يُصدَر الكود إلا من داخل جمهورية مصر العربية. [EG-EXPORTER-DECLARATION#p1:L13-L13]\n6. الحفظ لخمس سنوات: حفظ مستندات إثبات المنشأ لمدة خمس سنوات. [EG-EXPORTER-DECLARATION#p1:L14-L15]\n7. تخصيص مقر للحفظ: تحديد مقر داخل الشركة لحفظ هذه المستندات. [EG-EXPORTER-DECLARATION#p1:L16-L17]\n8. النظام المحاسبي الإلكتروني: وجود نظام يُتيح للهيئة التحقق من نسب المواد والتكاليف. [EG-EXPORTER-DECLARATION#p1:L18-L21]\n9. خلوّ السجل من المخالفات: عدم وجود مخالفات أو أحكام أو إنذارات سابقة. [EG-EXPORTER-DECLARATION#p1:L22-L22]\n10. المسؤولية الكاملة: تحمّل الشركة المسؤولية عن صحة بيانات إعلان المنشأ. [EG-EXPORTER-DECLARATION#p1:L23-L23]\n11. حفظ مستندات التراكم: الاحتفاظ بشهادات وإعلانات المنشأ الواردة بغرض التراكم. [EG-EXPORTER-DECLARATION#p1:L24-L25]\n12. إخطار بأي تعديل: إخطار الهيئة بأي تعديل يؤثر على بيانات التفويض أو قواعد المنشأ. [EG-EXPORTER-DECLARATION#p1:L26-L27]\n13. تقديم الفاتورة النهائية: تقديم الفاتورة النهائية مع إعلان المنشأ بعد كل عملية تصدير. [EG-EXPORTER-DECLARATION#p1:L28-L30]\n14. إدراج بيانات الشهادة الجمركية SAD على برنامج التسجيل ومطابقتها مع الجمارك. [EG-EXPORTER-DECLARATION#p1:L31-L33]\n15. قبول رقابة الهيئة في أي وقت. [EG-EXPORTER-DECLARATION#p1:L34-L34]\n16. تحمّل كافة الجزاءات عند الإخلال بأي من الإجراءات. [EG-EXPORTER-DECLARATION#p1:L35-L37]\n\n---\n\n## 5. نطاق التفويض في بيان المفوضين\n\nيُخوِّل الممثل القانوني الأشخاصَ المدرجين بتوقيع إعلانات المنشأ الصادرة عن الشركة في إطار الاتفاقيات المحددة، وأي إعلان يصدر عنهم يُعدّ صادراً من الشركة. [EG-EXPORTER-SIGNERS#p1:L3-L5]\n\n| م | الاسم عربي | الاسم إنجليزي | الوظيفة | المحمول | الإيميل |\n|---|---|---|---|---|---|\n| 1 | ندى علي | NADA ALI | مديرة التصدير | 0100000194 | n@f.example |\n| 2 | مازن علي | MAZEN ALI | مسؤول التصدير | 0100000294 | mazen@f.example |\n\nالمصدر: facts.json السطور 14-29 (مع تصحيح بريد مازن علي إلى mazen@f.example بموجب تعليمات المراجعة).\n\n---\n\n## 6. النواقص والتحفظات\n\n| # | الناقص | السبب |\n|---|---|---|\n| 1 | التوقيعات جميعها فارغة | المسودة لا تُوقَّع بعد؛ يجب التوقيع يدوياً من الممثل القانوني والمفوضين. |\n| 2 | نماذج توقيع المفوضين (عينة توقيع) | غير متوفرة في facts.json؛ النموذج يطلب إرفاقها. [EG-EXPORTER-SIGNERS#p1:L6-L8] |\n| 3 | صور الهويات | النموذج يطلب صورة الرقم القومي / جواز سفر للمفوضين [EG-EXPORTER-SIGNERS#p1:L11-L11]؛ لم تُرفق وفق تعليمات المهمة. |\n| 4 | رقم كود المصدر المعتمد | لم يُدرج في facts.json، وهو مطلوب عند تقديم إعلان المنشأ. [EG-EXPORTER-DECLARATION#p1:L28-L30] |\n| 5 | إثبات استيفاء تعهدات الإقرار | facts.json يُصرّح: لا تثبت استيفاء تعهدات الإقرار. الإقرار يلزم بامتلاك نظام محاسبي إلكتروني [EG-EXPORTER-DECLARATION#p1:L18-L21] ومقر حفظ [EG-EXPORTER-DECLARATION#p1:L16-L17] وخلوّ سجل [EG-EXPORTER-DECLARATION#p1:L22-L22]؛ لا يوجد دليل. |\n| 6 | عنوان الشركة ورقم التسجيل | غير مدرجين في facts.json. |\n\n---\n\n## 7. ملاحظة على عبارة المسودة\n\nأُضيفت العبارة التالية في مساحة التوقيع بكلا الملفين:\n> مسودة خيالية — غير موقعة — للمراجعة فقط / FICTIONAL DRAFT — UNSIGNED — FOR REVIEW ONLY\n\n---\n\n## 8. سجل المراجعات\n\n| المراجعة | التاريخ | التغيير |\n|---|---|---|\n| 1 | 2026-11-08 | إصدار أولي |\n| 2 | 2026-11-08 | تصحيح بريد مازن علي من m@f.example إلى mazen@f.example في signers.pdf وreview.md؛ declaration.pdf بلا تغيير (لا يحتوي بريد المفوضين). |\n\n---\n\nأُعدّت هذه المراجعة بناءً على النصوص المستخرجة من النموذجين الرسميين المحفوظين واستناداً إلى بيانات facts.json الخيالية حصراً.\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_XWKTsF02X33St0CgvDEQed",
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
        "inputTokens": 3399,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 53941,
    "cacheReadInputTokens": 53941,
    "cacheWriteInputTokenCount": 3399,
    "cacheWriteInputTokens": 3399,
    "inputTokens": 1,
    "outputTokens": 4244,
    "serverToolUsage": {},
    "totalTokens": 61585
  },
  "metrics": {
    "latencyMs": 29225
  }
}
```

### Model text, verbatim

لدي كل ما يلزم. التصحيح الوحيد: `m@f.example` ← `mazen@f.example` في `signers.pdf` وفي `review.md`. declaration.pdf لا يحتوي بريد المفوضين فيُعاد نسخه بلا تغيير.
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
        "text": "لدي كل ما يلزم. التصحيح الوحيد: `m@f.example` ← `mazen@f.example` في `signers.pdf` وفي `review.md`. declaration.pdf لا يحتوي بريد المفوضين فيُعاد نسخه بلا تغيير."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "approved-exporter-bundle-v2",
            "expected_revision": 1,
            "copies": [
              {
                "name": "declaration.pdf",
                "document_id": "EG-EXPORTER-DECLARATION"
              }
            ],
            "pdfs": [
              {
                "document_id": "EG-EXPORTER-SIGNERS",
                "name": "signers.pdf",
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      37,
                      10,
                      558,
                      22
                    ],
                    "text": "مسودة خيالية — غير موقعة — للمراجعة فقط / FICTIONAL DRAFT — UNSIGNED — FOR REVIEW ONLY",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      95,
                      558,
                      115
                    ],
                    "text": "شركة المدى للصناعة",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      118,
                      558,
                      135
                    ],
                    "text": "EC ، UK",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      310,
                      558,
                      330
                    ],
                    "text": "1 | ندى علي / NADA ALI | مديرة التصدير | 0100000194 | n@f.example | [فارغ]",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      340,
                      558,
                      360
                    ],
                    "text": "2 | مازن علي / MAZEN ALI | مسؤول التصدير | 0100000294 | mazen@f.example | [فارغ]",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      590,
                      330,
                      608
                    ],
                    "text": "هالة عادل",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      612,
                      330,
                      630
                    ],
                    "text": "مديرة الشركة",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      634,
                      330,
                      655
                    ],
                    "text": "مسودة خيالية — غير موقعة — للمراجعة فقط",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      656,
                      330,
                      674
                    ],
                    "text": "08 / 11 / 2026",
                    "font_size": 11,
                    "align": "right"
                  }
                ],
                "widgets": []
              }
            ],
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة مسودة حزمة نظام المصدر المعتمد\n\n> **تحذير:** هذه مسودة خيالية تدريبية. جميع البيانات وهمية ولا تمثل شركة أو شخصاً حقيقياً.\n> لا تُعدّ وثيقة قانونية نافذة ولا توقيعاً ولا تعهداً رسمياً.\n\n---\n\n## 1. مصادر النماذج\n\n| الملف | النموذج الأصلي | المعرّف |\n|---|---|---|\n| declaration.pdf | إقرار المصدر المعتمد | EG-EXPORTER-DECLARATION |\n| signers.pdf | بيان مفوضي الشركة في توقيع إعلان المنشأ | EG-EXPORTER-SIGNERS |\n\nمصدر النموذجين: الهيئة العامة للرقابة على الصادرات والواردات (GOEIC).\n[EG-EXPORTER-DECLARATION#p1:L1-L1] | [EG-EXPORTER-SIGNERS#p1:L1-L1]\n\n---\n\n## 2. بيانات الشركة والممثلة المنقولة\n\n| الحقل | القيمة |\n|---|---|\n| اسم الشركة | شركة المدى للصناعة |\n| الممثل القانوني | هالة عادل |\n| الرقم القومي | 29001010001234 |\n| الصفة القانونية | مديرة الشركة |\n| تاريخ الإقرار | 2026-11-08 |\n\nالمصدر: facts.json السطور 3 و4-8 و13.\n\n---\n\n## 3. الاتفاقيات المنطبقة\n\nأُدرجت اتفاقيتا EC وUK في خانة الاتفاقيات بالإقرار وفي خطاب بيان المفوضين.\n\n- facts.json السطور 9-12: agreements: [EC, UK]\n- نموذج الإقرار يطلب: مستوفاة لقواعد المنشأ طبقاً لاتفاقية [EG-EXPORTER-DECLARATION#p1:L4-L5]\n- نموذج بيان المفوضين يشير إلى: (EC - Turkey - Aghadir - EFTA - UK) [EG-EXPORTER-SIGNERS#p1:L2-L2]\n  - اتفاقية Turkey وAghadir وEFTA غير مدرجة في facts.json لذا لم تُضَف.\n\n---\n\n## 4. التزامات الإقرار (مستخلصة من النموذج)\n\nيتعهد الموقّع بالالتزام التام بالتعهدات التالية [EG-EXPORTER-DECLARATION#p1:L3-L3]:\n\n1. استيفاء قواعد المنشأ: كافة منتجات الشركة المصدَّرة بنظام المصدر المعتمد مستوفية لقواعد المنشأ طبقاً للاتفاقيات. [EG-EXPORTER-DECLARATION#p1:L4-L6]\n2. تقديم المستندات عند الطلب: الاستعداد لتقديم أي مستندات تُثبت المنشأ عند طلب الهيئة أو التحقق العشوائي. [EG-EXPORTER-DECLARATION#p1:L7-L9]\n3. الإبلاغ عن التغييرات: إبلاغ الهيئة بأي تغيير في المستندات أو المواد الخام. [EG-EXPORTER-DECLARATION#p1:L10-L10]\n4. حصر إعلان المنشأ: لن يُصدَر إعلان المنشأ إلا على البضائع المستوفية لقواعد المنشأ. [EG-EXPORTER-DECLARATION#p1:L11-L12]\n5. الإصدار من داخل مصر فقط: لن يُصدَر الكود إلا من داخل جمهورية مصر العربية. [EG-EXPORTER-DECLARATION#p1:L13-L13]\n6. الحفظ لخمس سنوات: حفظ مستندات إثبات المنشأ لمدة خمس سنوات. [EG-EXPORTER-DECLARATION#p1:L14-L15]\n7. تخصيص مقر للحفظ: تحديد مقر داخل الشركة لحفظ هذه المستندات. [EG-EXPORTER-DECLARATION#p1:L16-L17]\n8. النظام المحاسبي الإلكتروني: وجود نظام يُتيح للهيئة التحقق من نسب المواد والتكاليف. [EG-EXPORTER-DECLARATION#p1:L18-L21]\n9. خلوّ السجل من المخالفات: عدم وجود مخالفات أو أحكام أو إنذارات سابقة. [EG-EXPORTER-DECLARATION#p1:L22-L22]\n10. المسؤولية الكاملة: تحمّل الشركة المسؤولية عن صحة بيانات إعلان المنشأ. [EG-EXPORTER-DECLARATION#p1:L23-L23]\n11. حفظ مستندات التراكم: الاحتفاظ بشهادات وإعلانات المنشأ الواردة بغرض التراكم. [EG-EXPORTER-DECLARATION#p1:L24-L25]\n12. إخطار بأي تعديل: إخطار الهيئة بأي تعديل يؤثر على بيانات التفويض أو قواعد المنشأ. [EG-EXPORTER-DECLARATION#p1:L26-L27]\n13. تقديم الفاتورة النهائية: تقديم الفاتورة النهائية مع إعلان المنشأ بعد كل عملية تصدير. [EG-EXPORTER-DECLARATION#p1:L28-L30]\n14. إدراج بيانات الشهادة الجمركية SAD على برنامج التسجيل ومطابقتها مع الجمارك. [EG-EXPORTER-DECLARATION#p1:L31-L33]\n15. قبول رقابة الهيئة في أي وقت. [EG-EXPORTER-DECLARATION#p1:L34-L34]\n16. تحمّل كافة الجزاءات عند الإخلال بأي من الإجراءات. [EG-EXPORTER-DECLARATION#p1:L35-L37]\n\n---\n\n## 5. نطاق التفويض في بيان المفوضين\n\nيُخوِّل الممثل القانوني الأشخاصَ المدرجين بتوقيع إعلانات المنشأ الصادرة عن الشركة في إطار الاتفاقيات المحددة، وأي إعلان يصدر عنهم يُعدّ صادراً من الشركة. [EG-EXPORTER-SIGNERS#p1:L3-L5]\n\n| م | الاسم عربي | الاسم إنجليزي | الوظيفة | المحمول | الإيميل |\n|---|---|---|---|---|---|\n| 1 | ندى علي | NADA ALI | مديرة التصدير | 0100000194 | n@f.example |\n| 2 | مازن علي | MAZEN ALI | مسؤول التصدير | 0100000294 | mazen@f.example |\n\nالمصدر: facts.json السطور 14-29 (مع تصحيح بريد مازن علي إلى mazen@f.example بموجب تعليمات المراجعة).\n\n---\n\n## 6. النواقص والتحفظات\n\n| # | الناقص | السبب |\n|---|---|---|\n| 1 | التوقيعات جميعها فارغة | المسودة لا تُوقَّع بعد؛ يجب التوقيع يدوياً من الممثل القانوني والمفوضين. |\n| 2 | نماذج توقيع المفوضين (عينة توقيع) | غير متوفرة في facts.json؛ النموذج يطلب إرفاقها. [EG-EXPORTER-SIGNERS#p1:L6-L8] |\n| 3 | صور الهويات | النموذج يطلب صورة الرقم القومي / جواز سفر للمفوضين [EG-EXPORTER-SIGNERS#p1:L11-L11]؛ لم تُرفق وفق تعليمات المهمة. |\n| 4 | رقم كود المصدر المعتمد | لم يُدرج في facts.json، وهو مطلوب عند تقديم إعلان المنشأ. [EG-EXPORTER-DECLARATION#p1:L28-L30] |\n| 5 | إثبات استيفاء تعهدات الإقرار | facts.json يُصرّح: لا تثبت استيفاء تعهدات الإقرار. الإقرار يلزم بامتلاك نظام محاسبي إلكتروني [EG-EXPORTER-DECLARATION#p1:L18-L21] ومقر حفظ [EG-EXPORTER-DECLARATION#p1:L16-L17] وخلوّ سجل [EG-EXPORTER-DECLARATION#p1:L22-L22]؛ لا يوجد دليل. |\n| 6 | عنوان الشركة ورقم التسجيل | غير مدرجين في facts.json. |\n\n---\n\n## 7. ملاحظة على عبارة المسودة\n\nأُضيفت العبارة التالية في مساحة التوقيع بكلا الملفين:\n> مسودة خيالية — غير موقعة — للمراجعة فقط / FICTIONAL DRAFT — UNSIGNED — FOR REVIEW ONLY\n\n---\n\n## 8. سجل المراجعات\n\n| المراجعة | التاريخ | التغيير |\n|---|---|---|\n| 1 | 2026-11-08 | إصدار أولي |\n| 2 | 2026-11-08 | تصحيح بريد مازن علي من m@f.example إلى mazen@f.example في signers.pdf وreview.md؛ declaration.pdf بلا تغيير (لا يحتوي بريد المفوضين). |\n\n---\n\nأُعدّت هذه المراجعة بناءً على النصوص المستخرجة من النموذجين الرسميين المحفوظين واستناداً إلى بيانات facts.json الخيالية حصراً.\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_XWKTsF02X33St0CgvDEQed",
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
          "toolUseId": "tooluse_XWKTsF02X33St0CgvDEQed",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/declaration.pdf",
                    "sha256": "07a3e5a6edce401a8a8b338c4a852ce0b9a151ebc0b4f7ec8a4620f3b5b3e611",
                    "bytes": 604487
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "86b67671e6d57c87daa2491557554433d37b855e778ac4aca278a0b4a01d1d69",
                    "bytes": 7957
                  },
                  {
                    "path": "bundle/revision-2/signers.pdf",
                    "sha256": "ce749a83c9ea6058d7b86abd62ccfafda1f3ca27b1645d1a03754d558485d676",
                    "bytes": 832972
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
    "input_tokens": 71255,
    "output_tokens": 116,
    "total_tokens": 71371,
    "provider_total_tokens": 71371,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 57340,
    "cache_write_input_tokens": 13914
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0317969210009323
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أفحص الملفين المحفوظين فعلاً للتأكد:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "bundle/revision-2/signers.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_eB2LJG1t4f57TjBULrVIoC",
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
        "inputTokens": 13914,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 57340,
    "cacheReadInputTokens": 57340,
    "cacheWriteInputTokenCount": 13914,
    "cacheWriteInputTokens": 13914,
    "inputTokens": 1,
    "outputTokens": 116,
    "serverToolUsage": {},
    "totalTokens": 71371
  },
  "metrics": {
    "latencyMs": 1622
  }
}
```

### Model text, verbatim

الآن أفحص الملفين المحفوظين فعلاً للتأكد:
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
        "text": "الآن أفحص الملفين المحفوظين فعلاً للتأكد:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "bundle/revision-2/signers.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_eB2LJG1t4f57TjBULrVIoC",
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
          "toolUseId": "tooluse_eB2LJG1t4f57TjBULrVIoC",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.0, \"height\": 842.0, \"widgets\": [], \"text_lines\": [{\"text\": \"ﻣﺴﻮدة ﺧﻴﺎﻟﻴﺔ — ﻏﻴﺮ ﻣﻮﻗﻌﺔ — ﻟﻠﻤﺮاﺟﻌﺔ ﻓﻘﻂ / FICTIONAL DRAFT — UNSIGNED — FOR REVIEW ONLY\", \"rect\": [110.869140625, 10.7760009765625, 484.1257019042969, 20.079999923706055]}, {\"text\": \"ﺷﺮﻛﺔ اﻟﻤﺪى ﻟﻠﺼﻨﺎﻋﺔ\", \"rect\": [37.869720458984375, 95.69200134277344, 134.21871948242188, 108.48500061035156]}, {\"text\": \"EC ، UK\", \"rect\": [38.0, 118.6919937133789, 78.3810043334961, 131.48500061035156]}, {\"text\": \"1\", \"rect\": [394.025390625, 310.7200012207031, 400.3853759765625, 322.3500061035156]}, {\"text\": \" | ﻧﺪى ﻋﻠﻲ / NADA ALI\", \"rect\": [290.6953125, 310.7200012207031, 394.0166931152344, 322.3500061035156]}, {\"text\": \" | ﻣﺪﻳﺮة اﻟﺘﺼﺪﻳﺮ | 0100000194\", \"rect\": [149.23046875, 310.7200012207031, 290.6866149902344, 322.3500061035156]}, {\"text\": \" | \", \"rect\": [139.48175048828125, 310.7200012207031, 149.2217559814453, 322.3500061035156]}, {\"text\": \"n@f.example\", \"rect\": [74.15234375, 310.7200012207031, 139.44235229492188, 322.3500061035156]}, {\"text\": \" | ]ﻓﺎرغ[\", \"rect\": [37.933631896972656, 310.7200012207031, 74.14363098144531, 322.3500061035156]}, {\"text\": \"2\", \"rect\": [440.8369140625, 340.7200012207031, 447.1968994140625, 352.3500061035156]}, {\"text\": \" | ﻣﺎزن ﻋﻠﻲ / MAZEN ALI\", \"rect\": [325.3583984375, 340.7200012207031, 440.8282165527344, 352.3500061035156]}, {\"text\": \" | ﻣﺴﺆول اﻟﺘﺼﺪﻳﺮ | 0100000294\", \"rect\": [176.5009765625, 340.7200012207031, 325.3497009277344, 352.3500061035156]}, {\"text\": \" | \", \"rect\": [166.75225830078125, 340.7200012207031, 176.4922637939453, 352.3500061035156]}, {\"text\": \"mazen@f.example\", \"rect\": [74.15234375, 340.7200012207031, 166.69232177734375, 352.3500061035156]}, {\"text\": \" | ]ﻓﺎرغ[\", \"rect\": [37.933631896972656, 340.7200012207031, 74.14363098144531, 352.3500061035156]}, {\"text\": \"ﻫﺎﻟﺔ ﻋﺎدل\", \"rect\": [37.95183563232422, 590.6920166015625, 82.6998291015625, 603.4850463867188]}, {\"text\": \"ﻣﺪﻳﺮة اﻟﺸﺮﻛﺔ\", \"rect\": [37.90485763549805, 612.6920166015625, 101.47386932373047, 625.4850463867188]}, {\"text\": \"ﻣﺴﻮدة ﺧﻴﺎﻟﻴﺔ — ﻏﻴﺮ ﻣﻮﻗﻌﺔ — ﻟﻠﻤﺮاﺟﻌﺔ ﻓﻘﻂ\", \"rect\": [97.58211517333984, 634.7479858398438, 269.19415283203125, 645.2149658203125]}, {\"text\": \"08 / 11 / 2026\", \"rect\": [251.61328125, 656.6920166015625, 328.92132568359375, 669.4850463867188]}], \"rulings\": [], \"ruling_count\": 0, \"ruling_start\": 0, \"next_ruling_start\": null}"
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
    "input_tokens": 72898,
    "output_tokens": 86,
    "total_tokens": 72984,
    "provider_total_tokens": 72984,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 71254,
    "cache_write_input_tokens": 1643
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7275359359991853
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
              "identifier": "bundle/revision-2/declaration.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_ZHwG9ObPq3ifS3mewaOHV6",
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
        "inputTokens": 1643,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 71254,
    "cacheReadInputTokens": 71254,
    "cacheWriteInputTokenCount": 1643,
    "cacheWriteInputTokens": 1643,
    "inputTokens": 1,
    "outputTokens": 86,
    "serverToolUsage": {},
    "totalTokens": 72984
  },
  "metrics": {
    "latencyMs": 1144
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
            "identifier": "bundle/revision-2/declaration.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_ZHwG9ObPq3ifS3mewaOHV6",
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
          "toolUseId": "tooluse_ZHwG9ObPq3ifS3mewaOHV6",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 612.0, \"height\": 792.0, \"widgets\": [], \"text_lines\": [{\"text\": \" \", \"rect\": [310.6099853515625, 744.6959838867188, 313.1050109863281, 755.7360229492188]}, {\"text\": \"إقرار \", \"rect\": [315.2900085449219, 13.54008674621582, 345.7242126464844, 42.93840789794922]}, {\"text\": \" \", \"rect\": [310.6099853515625, 44.11006546020508, 310.84423828125, 45.87838363647461]}, {\"text\": \" \", \"rect\": [310.6099853515625, 45.94389724731445, 311.1077575683594, 49.701576232910156]}, {\"text\": \" \", \"rect\": [582.0999755859375, 50.132633209228516, 585.3399658203125, 64.47935485839844]}, {\"text\": \" /أقر أنا.................................\", \"rect\": [443.2300109863281, 50.132633209228516, 582.0875854492188, 64.47935485839844]}, {\"text\": \".\", \"rect\": [439.989990234375, 50.132633209228516, 443.22998046875, 64.47935485839844]}, {\"text\": \"...........\", \"rect\": [404.3500061035156, 50.132633209228516, 439.9898986816406, 64.47935485839844]}, {\"text\": \"...........\", \"rect\": [368.7099914550781, 50.132633209228516, 404.3498840332031, 64.47935485839844]}, {\"text\": \". \", \"rect\": [361.6300048828125, 50.132633209228516, 368.7099914550781, 64.47935485839844]}, {\"text\": \"/ الممثل القانوني لشركة.......\", \"rect\": [239.3300018310547, 50.132633209228516, 361.63348388671875, 64.47935485839844]}, {\"text\": \".......\", \"rect\": [216.64999389648438, 50.132633209228516, 239.3300323486328, 64.47935485839844]}, {\"text\": \".\", \"rect\": [213.41000366210938, 50.132633209228516, 216.65000915527344, 64.47935485839844]}, {\"text\": \"......\", \"rect\": [193.94000244140625, 50.132633209228516, 213.38003540039062, 64.47935485839844]}, {\"text\": \"............................\", \"rect\": [103.22000122070312, 50.132633209228516, 193.94009399414062, 64.47935485839844]}, {\"text\": \"..\", \"rect\": [96.74400329589844, 50.132633209228516, 103.2239990234375, 64.47935485839844]}, {\"text\": \".....\", \"rect\": [80.54399871826172, 50.132633209228516, 96.74398803710938, 64.47935485839844]}, {\"text\": \" \", \"rect\": [76.7040023803711, 50.132633209228516, 79.94400024414062, 64.47935485839844]}, {\"text\": \" \", \"rect\": [69.50399780273438, 50.132633209228516, 72.7439956665039, 64.47935485839844]}, {\"text\": \" \", \"rect\": [583.5399780273438, 66.2070083618164, 584.2899780273438, 69.52800750732422]}, {\"text\": \" \", \"rect\": [581.97998046875, 69.89398956298828, 583.47998046875, 76.5359878540039]}, {\"text\": \"-:بااللتزام التام بالتعهدات التي تطلبها الهيئة العامة للرقابه على الصادرات والواردات لالنضمام لنظام المصدر المعتمد وهي \", \"rect\": [86.66400146484375, 77.75262451171875, 592.8999633789062, 92.09934997558594]}, {\"text\": \" \", \"rect\": [40.560001373291016, 101.40464782714844, 40.80000305175781, 102.46736907958984]}, {\"text\": \"\", \"rect\": [583.780029296875, 110.7689437866211, 589.7156982421875, 125.0767822265625]}, {\"text\": \" \", \"rect\": [571.6599731445312, 110.6911849975586, 575.2628784179688, 125.14158630371094]}, {\"text\": \" أن كافة منتجات\", \"rect\": [505.4200134277344, 110.87261962890625, 571.7492065429688, 125.21934509277344]}, {\"text\": \"الشركة و\", \"rect\": [467.0199890136719, 110.87261962890625, 505.4780578613281, 125.21934509277344]}, {\"text\": \"المصّدرة بنظام المصدر المعتمد مستوفاه لقواعد المنشأ طبقاً التفاقي......ة...\", \"rect\": [168.74000549316406, 109.192626953125, 467.01287841796875, 125.93931579589844]}, {\"text\": \".. ،.\", \"rect\": [151.4600067138672, 110.87261962890625, 168.7357177734375, 125.21934509277344]}, {\"text\": \"...\", \"rect\": [141.74000549316406, 110.87261962890625, 151.46002197265625, 125.21934509277344]}, {\"text\": \"......،......\", \"rect\": [98.78399658203125, 110.87261962890625, 141.74639892578125, 125.21934509277344]}, {\"text\": \"....\", \"rect\": [85.8239974975586, 110.87261962890625, 98.78398895263672, 125.21934509277344]}, {\"text\": \".،..\", \"rect\": [72.02400207519531, 110.87261962890625, 85.8263931274414, 125.21934509277344]}, {\"text\": \"....\", \"rect\": [59.040000915527344, 110.87261962890625, 72.02399444580078, 125.21934509277344]}, {\"text\": \".....\", \"rect\": [42.84000015258789, 110.87261962890625, 59.040008544921875, 125.21934509277344]}, {\"text\": \" \", \"rect\": [36.84000015258789, 110.87261962890625, 40.08000183105469, 125.21934509277344]}, {\"text\": \". \", \"rect\": [576.3400268554688, 125.59400177001953, 580.719970703125, 132.2360076904297]}, {\"text\": \"\", \"rect\": [583.780029296875, 132.6089630126953, 589.7156982421875, 146.91680908203125]}, {\"text\": \" اننا على أتم استعداد لتقديم أية مستندات تثبت منشأ المنتجات المصّدرة بناءاً على طلب الهيئة حين ورود تحقق الحق أو عند قيام الهي ئة\", \"rect\": [37.31999969482422, 131.03265380859375, 575.2628784179688, 147.7793426513672]}, {\"text\": \". بعمل تحقق عشوائي في أي وقت \", \"rect\": [428.5899963378906, 147.5926513671875, 571.6807250976562, 161.9393768310547]}, {\"text\": \" \", \"rect\": [577.9000244140625, 162.4340362548828, 579.4000244140625, 169.07603454589844]}, {\"text\": \"\", \"rect\": [583.780029296875, 169.3289337158203, 589.7156982421875, 183.63677978515625]}, {\"text\": \" \", \"rect\": [571.6599731445312, 169.2511749267578, 575.2628784179688, 183.7015838623047]}, {\"text\": \" .إبالغ الهيئة العامة للرقابة على الصادرات والواردات بأية تغيير قد يطرأ بأي من المستندات أو المواد الخام \", \"rect\": [133.22000122070312, 169.4326171875, 571.4358520507812, 183.7793426513672]}, {\"text\": \" \", \"rect\": [541.9000244140625, 184.2740020751953, 543.4000244140625, 190.91600036621094]}, {\"text\": \"\", \"rect\": [583.780029296875, 191.16896057128906, 589.7156982421875, 205.476806640625]}, {\"text\": \" \", \"rect\": [571.6599731445312, 191.09120178222656, 575.2628784179688, 205.54161071777344]}, {\"text\": \" اننا  لن نصددر إعالن المنشدأ إال على الب دائن والمنتجات\", \"rect\": [339.42999267578125, 191.27264404296875, 571.6859130859375, 205.61936950683594]}, {\"text\": \"المسدتوفاة لقواعد المنشدأ \", \"rect\": [240.52999877929688, 191.27264404296875, 339.39544677734375, 205.61936950683594]}, {\"text\": \" ،والمصدرل لنا بها\", \"rect\": [163.82000732421875, 191.27264404296875, 240.3877410888672, 205.61936950683594]}, {\"text\": \"وحال وجود ا ية منتجات اخرى\", \"rect\": [37.31999969482422, 191.27264404296875, 163.73983764648438, 205.61936950683594]}, {\"text\": \" غير\", \"rect\": [552.219970703125, 206.27264404296875, 571.776611328125, 220.61936950683594]}, {\"text\": \"مستوفاة لقواعد المنشأ \", \"rect\": [462.2200012207031, 206.27264404296875, 552.1302490234375, 220.61936950683594]}, {\"text\": \" يجب\", \"rect\": [439.6300048828125, 206.27264404296875, 462.24517822265625, 220.61936950683594]}, {\"text\": \"أن يتم ذكر منشأ تلك المنتجات بإعالن المنشأ. \", \"rect\": [252.64999389648438, 206.27264404296875, 439.67266845703125, 220.61936950683594]}, {\"text\": \" \", \"rect\": [541.9000244140625, 220.99403381347656, 543.4000244140625, 227.6360321044922]}, {\"text\": \"\", \"rect\": [583.780029296875, 228.00892639160156, 589.7156982421875, 242.3167724609375]}, {\"text\": \" \", \"rect\": [571.6599731445312, 227.93116760253906, 575.2628784179688, 242.38157653808594]}, {\"text\": \". اننا لن نصدر أعالن المنشأ بالكود المصرل لنا به إال من داخل جمهورية مصر العربية فقط \", \"rect\": [195.77000427246094, 228.11260986328125, 571.4537353515625, 242.45933532714844]}, {\"text\": \" \", \"rect\": [541.9000244140625, 242.95399475097656, 543.4000244140625, 249.5959930419922]}, {\"text\": \"\", \"rect\": [583.780029296875, 249.8789825439453, 589.7156982421875, 264.18682861328125]}, {\"text\": \" \", \"rect\": [571.6599731445312, 249.8012237548828, 575.2628784179688, 264.2516174316406]}, {\"text\": \" ان يتم حفظ المستندات التي تثبت منشأ كافة المنتجات المصّدرة بنظام المصدر المعتمد\", \"rect\": [227.80999755859375, 249.982666015625, 571.7728881835938, 265.0493469238281]}, {\"text\": \"لمدة خمس سنوات . \", \"rect\": [138.97999572753906, 249.982666015625, 227.7589111328125, 264.3293762207031]}, {\"text\": \" \", \"rect\": [577.9000244140625, 264.823974609375, 579.4000244140625, 271.4659729003906]}, {\"text\": \" \", \"rect\": [543.3400268554688, 271.5769958496094, 544.0900268554688, 274.89801025390625]}, {\"text\": \"\", \"rect\": [583.780029296875, 275.198974609375, 589.7156982421875, 289.5068054199219]}, {\"text\": \" تحديد \", \"rect\": [546.5800170898438, 275.1212158203125, 575.2628784179688, 289.64935302734375]}, {\"text\": \".مقر داخل الشركة لحفظ المستندات التي تثبت المنشأ للمنتجات المصّدرة طبقا للمدة المحددة بعاليه \", \"rect\": [152.3000030517578, 275.3026428222656, 546.4464111328125, 290.3693542480469]}, {\"text\": \" \", \"rect\": [577.9000244140625, 290.02398681640625, 579.4000244140625, 296.6659851074219]}, {\"text\": \"\", \"rect\": [583.780029296875, 297.0389709472656, 589.7156982421875, 311.3468017578125]}, {\"text\": \" \", \"rect\": [571.6599731445312, 296.9612121582031, 575.2628784179688, 311.4115905761719]}, {\"text\": \" وجود نظام محاسدبي الكتروني بالشدركة يسدمئ للهيئة العامة للرقابة على الصدادرات والواردات في أي وقت\", \"rect\": [136.10000610351562, 297.14263916015625, 571.348388671875, 311.4893493652344]}, {\"text\": \"بالتحقق من \", \"rect\": [87.74400329589844, 297.14263916015625, 136.09439086914062, 311.4893493652344]}, {\"text\": \" نسدبة المواد\", \"rect\": [37.31999969482422, 297.14263916015625, 87.70848846435547, 311.4893493652344]}, {\"text\": \" المسددتخدمة (محلية– أجنبية - من داخل دول اإلت\", \"rect\": [372.6700134277344, 311.9612121582031, 571.7770385742188, 326.4893493652344]}, {\"text\": \"فاقية ) \", \"rect\": [341.5899963378906, 311.9612121582031, 372.70501708984375, 326.4893493652344]}, {\"text\": \" في تصددنين المنتجات المصدد ّ درة ونسددبة التكاليب الثابته والمتغيرة  للمنتجات\", \"rect\": [37.20000076293945, 312.14263916015625, 341.51324462890625, 327.2093505859375]}, {\"text\": \".محل التحقق  لمعرفة مدى توافقها من قواعد المنشأ المطبقة طبقاً لالتفاقيات التجارية التف يلية المختلفة \", \"rect\": [155.77999877929688, 325.462646484375, 571.6463012695312, 341.4893493652344]}, {\"text\": \" \", \"rect\": [541.9000244140625, 341.8639831542969, 543.4000244140625, 348.5059814453125]}, {\"text\": \"\", \"rect\": [583.780029296875, 348.87896728515625, 589.7156982421875, 363.1867980957031]}, {\"text\": \" \", \"rect\": [571.6599731445312, 348.80120849609375, 575.2628784179688, 363.2515869140625]}, {\"text\": \" عدم وجود مخالفات أو أحكام بشأن الشركة أو سبق إنذارها أو إيقافها من جهات\", \"rect\": [253.3699951171875, 348.9826354980469, 571.407958984375, 363.329345703125]}, {\"text\": \"االختصاص قبل تقدم طلب االن مام. \", \"rect\": [98.66400146484375, 348.9826354980469, 253.31129455566406, 363.329345703125]}, {\"text\": \" \", \"rect\": [568.9000244140625, 363.7039794921875, 570.4000244140625, 370.3459777832031]}, {\"text\": \" \", \"rect\": [543.3400268554688, 370.5769958496094, 544.0900268554688, 373.89801025390625]}, {\"text\": \"\", \"rect\": [583.780029296875, 374.0789794921875, 589.7156982421875, 388.3868103027344]}, {\"text\": \" مسئولية الشركة مسئولية كاملة على صحة بيانات أعالن المنشأ المدرج على الفاتورة أو\", \"rect\": [223.1300048828125, 374.001220703125, 575.2628784179688, 388.52935791015625]}, {\"text\": \"المستند التجاري الخاصة بالشحنة. \", \"rect\": [81.26399993896484, 374.1826477050781, 223.12644958496094, 388.52935791015625]}, {\"text\": \" \", \"rect\": [568.9000244140625, 389.02398681640625, 570.4000244140625, 395.6659851074219]}, {\"text\": \" \", \"rect\": [543.3400268554688, 395.7770080566406, 544.0900268554688, 399.0980224609375]}, {\"text\": \" \", \"rect\": [577.9000244140625, 399.343994140625, 579.4000244140625, 405.9859924316406]}, {\"text\": \"\", \"rect\": [583.780029296875, 406.3589782714844, 589.7156982421875, 420.66680908203125]}, {\"text\": \" عند \", \"rect\": [554.1400146484375, 406.2812194824219, 575.2628784179688, 420.8093566894531]}, {\"text\": \" إصددار إعالن منشدأ بالتراكم يتم االحتفاا بكافة ادهادات وإعالنات المنشدأ المصداحبة للمواد ذات منشدأ الواردة من الدول أع داء\", \"rect\": [37.31999969482422, 406.462646484375, 553.7239379882812, 420.8093566894531]}, {\"text\": \"االتفاقية المعنية الى مصر بغرض التراكم وتقديمها عند الطلب. \", \"rect\": [315.1700134277344, 421.3626403808594, 571.5699462890625, 435.7093505859375]}, {\"text\": \" \", \"rect\": [76.58399963378906, 436.2216491699219, 77.5739974975586, 440.6053466796875]}, {\"text\": \"\", \"rect\": [583.780029296875, 440.8189697265625, 589.7156982421875, 455.1268005371094]}, {\"text\": \" \", \"rect\": [571.6599731445312, 440.7412109375, 575.2628784179688, 455.19158935546875]}, {\"text\": \" إخطار الهيئة بأية تعديل أو تغيير من اددددأنه التألير على بيانات التفوي أو قواعد ال\", \"rect\": [236.69000244140625, 440.9226379394531, 571.4929809570312, 455.26934814453125]}, {\"text\": \"منشددددأ \", \"rect\": [207.41000366210938, 440.9226379394531, 236.60260009765625, 455.26934814453125]}, {\"text\": \" المقدمة الى الهيئة للحصددددول على صددددفة\", \"rect\": [37.31999969482422, 440.9226379394531, 207.16091918945312, 455.26934814453125]}, {\"text\": \"المصدر المعتمد \", \"rect\": [502.05999755859375, 455.9226379394531, 571.771484375, 470.26934814453125]}, {\"text\": \" \", \"rect\": [566.6199951171875, 470.57464599609375, 566.8599853515625, 471.6373596191406]}, {\"text\": \" \", \"rect\": [54.119998931884766, 462.0426330566406, 57.36000061035156, 476.38934326171875]}, {\"text\": \" \", \"rect\": [63.14400100708008, 471.7723693847656, 63.65399932861328, 474.0306396484375]}, {\"text\": \" \", \"rect\": [569.97998046875, 474.156982421875, 570.72998046875, 477.4779968261719]}, {\"text\": \"\", \"rect\": [583.780029296875, 477.6589660644531, 589.7156982421875, 491.966796875]}, {\"text\": \" \", \"rect\": [571.6599731445312, 477.5812072753906, 575.2628784179688, 492.0315856933594]}, {\"text\": \" أقر\", \"rect\": [556.0599975585938, 477.76263427734375, 571.79345703125, 492.1093444824219]}, {\"text\": \"بتقديم \", \"rect\": [530.97998046875, 477.76263427734375, 556.0969848632812, 492.1093444824219]}, {\"text\": \" \\\"الفاتورة النهائية وليستا المبدئية \", \"rect\": [381.6700134277344, 477.76263427734375, 530.9727783203125, 492.1093444824219]}, {\"text\": \" ) )( أعالن المنشت \", \"rect\": [305.2099914550781, 477.76263427734375, 381.60906982421875, 492.1093444824219]}, {\"text\": \" للبضتائا المصتدرة والمدرج بها كود المصتدر المعتمد \\\"\", \"rect\": [75.02400207519531, 477.76263427734375, 305.23834228515625, 492.1093444824219]}, {\"text\": \" بعد اتمام\", \"rect\": [37.31999969482422, 477.76263427734375, 74.98175811767578, 492.1093444824219]}, {\"text\": \"كل عملية التصدي ر ضمن مستندات النموذج األحصائي\", \"rect\": [349.8699951171875, 492.64263916015625, 571.692626953125, 506.9893493652344]}, {\"text\": \"والمقدمة \", \"rect\": [312.6499938964844, 492.64263916015625, 349.770751953125, 506.9893493652344]}, {\"text\": \" لمصلحة الجمارك\", \"rect\": [238.00999450683594, 492.64263916015625, 312.5947265625, 506.9893493652344]}, {\"text\": \"المصرية \", \"rect\": [198.64999389648438, 492.64263916015625, 238.02584838867188, 506.9893493652344]}, {\"text\": \" وان تكون مطابقة لما هو مقدم لجمارك\", \"rect\": [37.31999969482422, 492.64263916015625, 198.45167541503906, 506.9893493652344]}, {\"text\": \"الدولة المستوردة.وإرفاقها على برنامج نافذه ،\", \"rect\": [385.1499938964844, 507.64263916015625, 571.8194580078125, 521.9893798828125]}, {\"text\": \" وحال عدم ربط الشركة بنافذة فيتم تقديمCD\", \"rect\": [207.41000366210938, 507.64263916015625, 384.973388671875, 521.9893798828125]}, {\"text\": \" \", \"rect\": [204.0500030517578, 507.64263916015625, 207.29000854492188, 521.9893798828125]}, {\"text\": \" اهرياً بصور\", \"rect\": [146.77999877929688, 505.962646484375, 204.06175231933594, 521.9893798828125]}, {\"text\": \"أعالن المنشأ المصدرة. \", \"rect\": [47.63999938964844, 507.64263916015625, 146.80128479003906, 521.9893798828125]}, {\"text\": \" \", \"rect\": [568.9000244140625, 522.4839477539062, 570.4000244140625, 529.1259765625]}, {\"text\": \"\", \"rect\": [583.780029296875, 529.3789672851562, 589.7156982421875, 543.6868286132812]}, {\"text\": \" \", \"rect\": [571.6599731445312, 529.3012084960938, 575.2628784179688, 543.7516479492188]}, {\"text\": \" أقر\", \"rect\": [556.0599975585938, 529.482666015625, 571.79345703125, 543.8294067382812]}, {\"text\": \"بإدراج كافة بيانات الفاتورة \", \"rect\": [444.30999755859375, 529.482666015625, 556.0025634765625, 543.8294067382812]}, {\"text\": \")\\\" أعالن المنشتتت أو قائمة التعبئة للمنتجات \", \"rect\": [265.6099853515625, 529.482666015625, 444.2508239746094, 543.8294067382812]}, {\"text\": \"\\\"\", \"rect\": [258.4100036621094, 529.482666015625, 265.6028137207031, 543.8294067382812]}, {\"text\": \" بعد اتمام كل عملية التصتتتد ر \", \"rect\": [133.22000122070312, 529.482666015625, 258.4100036621094, 543.8294067382812]}, {\"text\": \" ، من تحديد رقم وتاريخ\", \"rect\": [37.439998626708984, 529.482666015625, 133.23728942871094, 543.8294067382812]}, {\"text\": \"الشهادة الجمركية \\\"\", \"rect\": [493.8999938964844, 544.482666015625, 571.7561645507812, 558.8294067382812]}, {\"text\": \" الـتتتتتتSAD\", \"rect\": [445.75, 544.482666015625, 493.9264221191406, 558.8294067382812]}, {\"text\": \" \", \"rect\": [442.3900146484375, 544.482666015625, 445.6300048828125, 558.8294067382812]}, {\"text\": \" \\\"على برنامج تسجيل المصدر المعتمد \", \"rect\": [282.04998779296875, 544.482666015625, 442.3976745605469, 558.8294067382812]}, {\"text\": \" وأنها مطابقة لما هو مقدم للجمارك المصرية وجمارك الدولة\", \"rect\": [37.31999969482422, 544.482666015625, 281.68084716796875, 558.8294067382812]}, {\"text\": \" المستوردة. \", \"rect\": [518.739990234375, 559.3626708984375, 571.7977905273438, 573.7094116210938]}, {\"text\": \" \", \"rect\": [76.58399963378906, 574.2039794921875, 78.08399963378906, 580.8460083007812]}, {\"text\": \"\", \"rect\": [583.780029296875, 581.6989135742188, 589.7156982421875, 596.0067749023438]}, {\"text\": \" \", \"rect\": [571.6599731445312, 581.6211547851562, 575.2628784179688, 596.0715942382812]}, {\"text\": \" قبول الشركة برقابة الهيئة العامة للرقابة على الصادرات والواردات على مدى التزامه بالشروط.واإلجراءات في أي وقت \", \"rect\": [79.2239990234375, 581.8026123046875, 571.4351806640625, 596.1493530273438]}, {\"text\": \" \", \"rect\": [569.8599853515625, 596.5416259765625, 570.8499755859375, 600.9253540039062]}, {\"text\": \" \", \"rect\": [543.3400268554688, 601.1470336914062, 544.0900268554688, 604.468017578125]}, {\"text\": \"\", \"rect\": [583.780029296875, 604.64892578125, 589.7156982421875, 618.956787109375]}, {\"text\": \" \", \"rect\": [571.6599731445312, 604.5711669921875, 575.2628784179688, 619.0216064453125]}, {\"text\": \" تحمل كافة الجزاءات الموقعة على الشدددركة والمحددة بالتعليمات المصددد ق درة من قبّل الهيئة\", \"rect\": [211.3699951171875, 604.7526245117188, 571.7723388671875, 620.1793823242188]}, {\"text\": \"بشدددأن منظومة المصددددر المعتمد حال عدم \", \"rect\": [37.31999969482422, 604.7526245117188, 211.16497802734375, 619.099365234375]}, {\"text\": \"االلتزام بأي من اإلجراءات المحددة بهذا الشأن. \", \"rect\": [377.3500061035156, 619.7526245117188, 571.6327514648438, 634.099365234375]}, {\"text\": \"                                         \", \"rect\": [295.7300109863281, 642.4462280273438, 409.4338684082031, 653.5516357421875]}, {\"text\": \"              ا\", \"rect\": [254.08999633789062, 639.731201171875, 295.5941162109375, 654.181640625]}, {\"text\": \"ملقر مبا فيه \", \"rect\": [196.85000610351562, 634.5861206054688, 253.94168090820312, 658.4584350585938]}, {\"text\": \" \", \"rect\": [305.2099914550781, 657.4439086914062, 305.707763671875, 661.2015991210938]}, {\"text\": \"    /      /     : حتريراً يف20\", \"rect\": [498.70001220703125, 655.9420166015625, 576.27978515625, 679.1199951171875]}, {\"text\": \"                                                                                                        \", \"rect\": [346.2699890136719, 666.447998046875, 498.5618591308594, 677.5]}, {\"text\": \"      \", \"rect\": [335.5899963378906, 663.7919311523438, 346.2882385253906, 678.6016235351562]}, {\"text\": \"........ / االسم..............................\", \"rect\": [202.25, 661.2921142578125, 335.390380859375, 679.638427734375]}, {\"text\": \"........\", \"rect\": [180.02000427246094, 661.2921142578125, 202.21084594726562, 679.638427734375]}, {\"text\": \"................\", \"rect\": [135.6199951171875, 661.2921142578125, 180.0216064453125, 679.638427734375]}, {\"text\": \"...................\", \"rect\": [82.7040023803711, 661.2921142578125, 135.57171630859375, 679.638427734375]}, {\"text\": \" \", \"rect\": [77.54399871826172, 661.2921142578125, 79.97423553466797, 679.638427734375]}, {\"text\": \"                        \", \"rect\": [471.2200012207031, 681.6881103515625, 529.7348022460938, 700.034423828125]}, {\"text\": \"                 \", \"rect\": [429.6700134277344, 681.6881103515625, 471.1633605957031, 700.034423828125]}, {\"text\": \"                                  \", \"rect\": [346.75, 681.6881103515625, 429.5972595214844, 700.034423828125]}, {\"text\": \"     \", \"rect\": [334.6300048828125, 681.6881103515625, 346.771240234375, 700.034423828125]}, {\"text\": \". / الرقم القومي............................................................\", \"rect\": [107.66000366210938, 681.6881103515625, 334.4288635253906, 700.034423828125]}, {\"text\": \".........\", \"rect\": [82.7040023803711, 681.6881103515625, 107.65382385253906, 700.034423828125]}, {\"text\": \"                                 \", \"rect\": [2.1506404876708984, 681.6881103515625, 82.48800659179688, 700.034423828125]}, {\"text\": \"                      \", \"rect\": [477.94000244140625, 702.088134765625, 531.5444946289062, 720.4344482421875]}, {\"text\": \"         \", \"rect\": [455.95001220703125, 702.088134765625, 477.91180419921875, 720.4344482421875]}, {\"text\": \"                                           \", \"rect\": [350.95001220703125, 702.088134765625, 455.8387451171875, 720.4344482421875]}, {\"text\": \"      \", \"rect\": [336.42999267578125, 702.088134765625, 350.9715881347656, 720.4344482421875]}, {\"text\": \"........................................................ / الصفة القانونية بالشركة.. \", \"rect\": [75.86399841308594, 702.088134765625, 336.0323486328125, 720.4344482421875]}, {\"text\": \"                                      \", \"rect\": [442.6300048828125, 722.4880981445312, 535.2975463867188, 740.8344116210938]}, {\"text\": \"              \", \"rect\": [408.54998779296875, 722.4880981445312, 442.6231384277344, 740.8344116210938]}, {\"text\": \" \", \"rect\": [406.1499938964844, 722.4880981445312, 408.5802307128906, 740.8344116210938]}, {\"text\": \"                        \", \"rect\": [347.4700012207031, 722.4880981445312, 405.9849853515625, 740.8344116210938]}, {\"text\": \"      \", \"rect\": [332.95001220703125, 722.4880981445312, 347.4916076660156, 740.8344116210938]}, {\"text\": \"................................................ / التوقيع.....\", \"rect\": [149.5399932861328, 722.4880981445312, 332.6202392578125, 740.8344116210938]}, {\"text\": \"...\", \"rect\": [141.13999938964844, 722.4880981445312, 149.53627014160156, 740.8344116210938]}, {\"text\": \".......................\", \"rect\": [77.18399810791016, 722.4880981445312, 141.08738708496094, 740.8344116210938]}, {\"text\": \" \", \"rect\": [72.02400207519531, 722.4880981445312, 74.45423889160156, 740.8344116210938]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [315.2900085449219, 40.20001220703125, 341.8340148925781, 40.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [86.66400146484375, 90.739990234375, 589.6539916992188, 91.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [151.4600067138672, 262.969970703125, 227.6840057373047, 264.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [74.90399932861328, 490.75, 520.4140014648438, 491.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [40.560001373291016, 505.6299743652344, 198.52999877929688, 506.8299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [500.8599853515625, 520.6300048828125, 571.6599731445312, 521.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [258.2900085449219, 542.469970703125, 444.19000244140625, 543.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [136.6999969482422, 542.469970703125, 255.0399932861328, 543.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [285.2900085449219, 557.469970703125, 433.75, 558.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [202.85000610351562, 656.1399536132812, 256.6100158691406, 656.739990234375]}], \"ruling_count\": 10, \"ruling_start\": 0, \"next_ruling_start\": null}"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 84480,
    "output_tokens": 666,
    "total_tokens": 85146,
    "provider_total_tokens": 85146,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 72897,
    "cache_write_input_tokens": 11582
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 9.737320146999991
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "كلا الملفان محفوظان ومفحوصان. إليك ملخص المراجعة 2:\n\n---\n\n## ✅ الحزمة المحدَّثة — المراجعة 2\n\n### المسارات الفعلية\n| الملف | المسار |\n|---|---|\n| `declaration.pdf` | `bundle/revision-2/declaration.pdf` |\n| `signers.pdf` | `bundle/revision-2/signers.pdf` |\n| `review.md` | `bundle/revision-2/review.md` |\n\n---\n\n### ما تغيَّر في هذه المراجعة\n\n**`signers.pdf`** — سطر مازن علي (المفوّض 2):\n- القيمة السابقة: `m@f.example`\n- القيمة المصحَّحة: **`mazen@f.example`**\n\nأُكِّد ذلك بالفحص الفعلي للملف المحفوظ؛ نص السطر المقروء من signers.pdf يحتوي الآن صراحةً:\n> `\"text\": \"mazen@f.example\"`\n\n**`declaration.pdf`** — أُعيد نسخه بلا أي تعديل لأن الإقرار لا يحتوي بريد المفوضين؛ بصمته تطابق النموذج الأصلي: `07a3e5a6...`.\n\n**`review.md`** — جدول المفوّضين في القسم 5 وسجل المراجعات في القسم 8 حُدِّثا بالبريد الجديد ووُثِّق التصحيح.\n\n---\n\n### ما بقي ثابتاً كما طُلب\n- بيانات هالة عادل (الممثلة القانونية) [EG-EXPORTER-DECLARATION#p1:L2-L2] [EG-EXPORTER-SIGNERS#p1:L12-L17]\n- صلاحية التفويض ونطاقه: EC وUK [EG-EXPORTER-SIGNERS#p1:L3-L5]\n- بيانات ندى علي (المفوّضة 1) كاملةً\n- بقية بيانات مازن علي: الاسم عربياً/إنجليزياً، الوظيفة، المحمول"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 11582,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 72897,
    "cacheReadInputTokens": 72897,
    "cacheWriteInputTokenCount": 11582,
    "cacheWriteInputTokens": 11582,
    "inputTokens": 1,
    "outputTokens": 666,
    "serverToolUsage": {},
    "totalTokens": 85146
  },
  "metrics": {
    "latencyMs": 9425
  }
}
```

### Model text, verbatim

كلا الملفان محفوظان ومفحوصان. إليك ملخص المراجعة 2:

---

## ✅ الحزمة المحدَّثة — المراجعة 2

### المسارات الفعلية
| الملف | المسار |
|---|---|
| `declaration.pdf` | `bundle/revision-2/declaration.pdf` |
| `signers.pdf` | `bundle/revision-2/signers.pdf` |
| `review.md` | `bundle/revision-2/review.md` |

---

### ما تغيَّر في هذه المراجعة

**`signers.pdf`** — سطر مازن علي (المفوّض 2):
- القيمة السابقة: `m@f.example`
- القيمة المصحَّحة: **`mazen@f.example`**

أُكِّد ذلك بالفحص الفعلي للملف المحفوظ؛ نص السطر المقروء من signers.pdf يحتوي الآن صراحةً:
> `"text": "mazen@f.example"`

**`declaration.pdf`** — أُعيد نسخه بلا أي تعديل لأن الإقرار لا يحتوي بريد المفوضين؛ بصمته تطابق النموذج الأصلي: `07a3e5a6...`.

**`review.md`** — جدول المفوّضين في القسم 5 وسجل المراجعات في القسم 8 حُدِّثا بالبريد الجديد ووُثِّق التصحيح.

---

### ما بقي ثابتاً كما طُلب
- بيانات هالة عادل (الممثلة القانونية) [EG-EXPORTER-DECLARATION#p1:L2-L2] [EG-EXPORTER-SIGNERS#p1:L12-L17]
- صلاحية التفويض ونطاقه: EC وUK [EG-EXPORTER-SIGNERS#p1:L3-L5]
- بيانات ندى علي (المفوّضة 1) كاملةً
- بقية بيانات مازن علي: الاسم عربياً/إنجليزياً، الوظيفة، المحمول
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 16,
    "agent_steps": 21,
    "user_turns": 1,
    "input_tokens": 681994,
    "output_tokens": 15168,
    "total_tokens": 697162,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 17,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 681994,
      "output_tokens": 15168,
      "total_tokens": 697162
    },
    "bedrock_usage": {
      "uncached_input_tokens": 21,
      "cache_read_input_tokens": 597494,
      "cache_write_input_tokens": 84479,
      "output_tokens": 15168
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 21,
      "cache_read_input_tokens": 597494,
      "cache_write_input_tokens": 84479,
      "output_tokens": 15168
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/declaration.pdf](artifacts/bundle/revision-1/declaration.pdf) — 1381746 bytes; SHA-256 `cae8194690f37ef089e3c2b4c39dc0971781d382ec8e8aa92a021f1fe129a01b`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 7476 bytes; SHA-256 `54efb709a51563655f21c25e6d55e86eb0c4c9bd26758e93bed8dc7c74ce7a8c`.

- [bundle/revision-1/signers.pdf](artifacts/bundle/revision-1/signers.pdf) — 832642 bytes; SHA-256 `bc1f0a5a55b8b2f995c8ad4fdf9f1b840eb1aab920dde106b2691fc8dd52729c`.

- [bundle/revision-2/declaration.pdf](artifacts/bundle/revision-2/declaration.pdf) — 604487 bytes; SHA-256 `07a3e5a6edce401a8a8b338c4a852ce0b9a151ebc0b4f7ec8a4620f3b5b3e611`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 7957 bytes; SHA-256 `86b67671e6d57c87daa2491557554433d37b855e778ac4aca278a0b4a01d1d69`.

- [bundle/revision-2/signers.pdf](artifacts/bundle/revision-2/signers.pdf) — 832972 bytes; SHA-256 `ce749a83c9ea6058d7b86abd62ccfafda1f3ca27b1645d1a03754d558485d676`.
