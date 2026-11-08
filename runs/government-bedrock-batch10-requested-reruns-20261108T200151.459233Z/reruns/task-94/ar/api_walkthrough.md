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
    "output_tokens": 70,
    "total_tokens": 16048,
    "provider_total_tokens": 16048,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 15975
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.760110375995282
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بقراءة الحالة وملفات المدخلات للحصول على جميع البيانات اللازمة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_case",
            "toolUseId": "tooluse_zFAQCqOgaryQ1v4F0bqI1k",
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
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 16048
  },
  "metrics": {
    "latencyMs": 1307
  }
}
```

### Model text, verbatim

سأبدأ بقراءة الحالة وملفات المدخلات للحصول على جميع البيانات اللازمة.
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
        "text": "سأبدأ بقراءة الحالة وملفات المدخلات للحصول على جميع البيانات اللازمة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_case",
          "toolUseId": "tooluse_zFAQCqOgaryQ1v4F0bqI1k",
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
          "toolUseId": "tooluse_zFAQCqOgaryQ1v4F0bqI1k",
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
    "input_tokens": 16331,
    "output_tokens": 29,
    "total_tokens": 16360,
    "provider_total_tokens": 16360,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15975,
    "cache_write_input_tokens": 355
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3265979219941073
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
            "toolUseId": "tooluse_beTWGyh5AK75iFsSbGl74J",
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
        "inputTokens": 355,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15975,
    "cacheReadInputTokens": 15975,
    "cacheWriteInputTokenCount": 355,
    "cacheWriteInputTokens": 355,
    "inputTokens": 1,
    "outputTokens": 29,
    "serverToolUsage": {},
    "totalTokens": 16360
  },
  "metrics": {
    "latencyMs": 848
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
          "toolUseId": "tooluse_beTWGyh5AK75iFsSbGl74J",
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
          "toolUseId": "tooluse_beTWGyh5AK75iFsSbGl74J",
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
    "input_tokens": 16586,
    "output_tokens": 48,
    "total_tokens": 16634,
    "provider_total_tokens": 16634,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16330,
    "cache_write_input_tokens": 255
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.1822696929957601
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
            "toolUseId": "tooluse_SSchioDlCZHkMUPgHmbpyF",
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
    "cacheReadInputTokenCount": 16330,
    "cacheReadInputTokens": 16330,
    "cacheWriteInputTokenCount": 255,
    "cacheWriteInputTokens": 255,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 16634
  },
  "metrics": {
    "latencyMs": 910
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
          "toolUseId": "tooluse_SSchioDlCZHkMUPgHmbpyF",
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
          "toolUseId": "tooluse_SSchioDlCZHkMUPgHmbpyF",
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
    "input_tokens": 17708,
    "output_tokens": 71,
    "total_tokens": 17779,
    "provider_total_tokens": 17779,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16585,
    "cache_write_input_tokens": 1122
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6897549810018972
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن سأطلع على الوثائق المحفوظة لأجد نماذج الإقرار وبيان المفوضين."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_0Ic3WnsYt7qIshZk2e8ugf",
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
    "cacheReadInputTokenCount": 16585,
    "cacheReadInputTokens": 16585,
    "cacheWriteInputTokenCount": 1122,
    "cacheWriteInputTokens": 1122,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 17779
  },
  "metrics": {
    "latencyMs": 1297
  }
}
```

### Model text, verbatim

الآن سأطلع على الوثائق المحفوظة لأجد نماذج الإقرار وبيان المفوضين.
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
        "text": "الآن سأطلع على الوثائق المحفوظة لأجد نماذج الإقرار وبيان المفوضين."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_0Ic3WnsYt7qIshZk2e8ugf",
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
          "toolUseId": "tooluse_0Ic3WnsYt7qIshZk2e8ugf",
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
    "input_tokens": 18362,
    "output_tokens": 114,
    "total_tokens": 18476,
    "provider_total_tokens": 18476,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17707,
    "cache_write_input_tokens": 654
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7760579389941995
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. سأفحص كلا النموذجين بالتفصيل."
        },
        {
          "toolUse": {
            "input": {
              "location": "source",
              "identifier": "EG-EXPORTER-DECLARATION",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_JVll53LJ4wuiBuOxTjlDj8",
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
        "inputTokens": 654,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17707,
    "cacheReadInputTokens": 17707,
    "cacheWriteInputTokenCount": 654,
    "cacheWriteInputTokens": 654,
    "inputTokens": 1,
    "outputTokens": 114,
    "serverToolUsage": {},
    "totalTokens": 18476
  },
  "metrics": {
    "latencyMs": 1415
  }
}
```

### Model text, verbatim

ممتاز. سأفحص كلا النموذجين بالتفصيل.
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
        "text": "ممتاز. سأفحص كلا النموذجين بالتفصيل."
      },
      {
        "toolUse": {
          "input": {
            "location": "source",
            "identifier": "EG-EXPORTER-DECLARATION",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_JVll53LJ4wuiBuOxTjlDj8",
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
          "toolUseId": "tooluse_JVll53LJ4wuiBuOxTjlDj8",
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
    "input_tokens": 29972,
    "output_tokens": 109,
    "total_tokens": 30081,
    "provider_total_tokens": 30081,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18361,
    "cache_write_input_tokens": 11610
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.662738924002042
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن سأفحص نموذج بيان المفوضين:"
        },
        {
          "toolUse": {
            "input": {
              "identifier": "EG-EXPORTER-SIGNERS",
              "location": "source",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_fRMOvh15ENC0Qr497bWkv2",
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
        "inputTokens": 11610,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18361,
    "cacheReadInputTokens": 18361,
    "cacheWriteInputTokenCount": 11610,
    "cacheWriteInputTokens": 11610,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 30081
  },
  "metrics": {
    "latencyMs": 1966
  }
}
```

### Model text, verbatim

الآن سأفحص نموذج بيان المفوضين:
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
        "text": "الآن سأفحص نموذج بيان المفوضين:"
      },
      {
        "toolUse": {
          "input": {
            "identifier": "EG-EXPORTER-SIGNERS",
            "location": "source",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_fRMOvh15ENC0Qr497bWkv2",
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
          "toolUseId": "tooluse_fRMOvh15ENC0Qr497bWkv2",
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
  "number": 7,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 30196,
    "output_tokens": 108,
    "total_tokens": 30304,
    "provider_total_tokens": 30304,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 29971,
    "cache_write_input_tokens": 224
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9035280940006487
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "النص لا يُستخرج مباشرة، سأستخدم OCR لفحص النموذج:"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "EG-EXPORTER-SIGNERS",
              "page": 1
            },
            "name": "inspect_source_layout",
            "toolUseId": "tooluse_yr1m8QHp6060b3kOSK0CcT",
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
        "inputTokens": 224,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 29971,
    "cacheReadInputTokens": 29971,
    "cacheWriteInputTokenCount": 224,
    "cacheWriteInputTokens": 224,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 30304
  },
  "metrics": {
    "latencyMs": 1498
  }
}
```

### Model text, verbatim

النص لا يُستخرج مباشرة، سأستخدم OCR لفحص النموذج:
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
        "text": "النص لا يُستخرج مباشرة، سأستخدم OCR لفحص النموذج:"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "EG-EXPORTER-SIGNERS",
            "page": 1
          },
          "name": "inspect_source_layout",
          "toolUseId": "tooluse_yr1m8QHp6060b3kOSK0CcT",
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
          "toolUseId": "tooluse_yr1m8QHp6060b3kOSK0CcT",
          "content": [
            {
              "json": {
                "content": "{\"page\": 1, \"width\": 595.0, \"height\": 842.0, \"original_sha256\": \"7f80ee524976fee681a39f637f8e1f75093b367d3e45a1be2e9175d3da6b7d1d\", \"method\": \"Tesseract5 ara+eng psm3, entire page at216dpi; all recognized words, no confidence filtering or task-specific field selection. Coordinates in original PDF points. OCR may be wrong; reconcile with complete text and preserve blank/signature/official regions. Not vision or a citation address.\", \"words\": [{\"text\": \"(Ec\", \"rect\": [184.0, 302.67, 204.67, 310.0], \"confidence\": 58.98682, \"block\": 2, \"paragraph\": 1, \"line\": 1}, {\"text\": \"—\", \"rect\": [208.0, 306.0, 216.0, 307.0], \"confidence\": 90.584579, \"block\": 2, \"paragraph\": 1, \"line\": 1}, {\"text\": \"Turkey\", \"rect\": [219.33, 303.0, 263.33, 310.0], \"confidence\": 90.271614, \"block\": 2, \"paragraph\": 1, \"line\": 1}, {\"text\": \"—\", \"rect\": [266.67, 306.0, 274.67, 307.0], \"confidence\": 91.070847, \"block\": 2, \"paragraph\": 1, \"line\": 1}, {\"text\": \"Aghadir\", \"rect\": [278.0, 303.0, 328.33, 310.0], \"confidence\": 84.345337, \"block\": 2, \"paragraph\": 1, \"line\": 1}, {\"text\": \"—\", \"rect\": [331.33, 306.0, 339.67, 307.0], \"confidence\": 83.920372, \"block\": 2, \"paragraph\": 1, \"line\": 1}, {\"text\": \"EFTA\", \"rect\": [343.67, 303.67, 374.67, 308.67], \"confidence\": 86.193756, \"block\": 2, \"paragraph\": 1, \"line\": 1}, {\"text\": \"—\", \"rect\": [377.67, 306.0, 386.0, 307.0], \"confidence\": 82.170692, \"block\": 2, \"paragraph\": 1, \"line\": 1}, {\"text\": \"UK)\", \"rect\": [390.0, 302.67, 412.33, 310.0], \"confidence\": 95.611801, \"block\": 2, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الساده/\", \"rect\": [541.67, 320.67, 573.67, 326.67], \"confidence\": 6.923538, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الهيكة\", \"rect\": [510.67, 320.67, 536.33, 327.67], \"confidence\": 43.048939, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"العامة\", \"rect\": [477.33, 320.67, 505.33, 325.33], \"confidence\": 56.187763, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"النرقاياة\", \"rect\": [441.0, 320.67, 473.0, 327.67], \"confidence\": 41.334183, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"احعلى\", \"rect\": [415.33, 320.67, 435.0, 327.67], \"confidence\": 62.941837, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"SI\", \"rect\": [360.0, 321.33, 374.0, 325.33], \"confidence\": 51.944305, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"tts‏\", \"rect\": [376.67, 320.67, 410.0, 327.67], \"confidence\": 50.929672, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"والواردات\", \"rect\": [305.0, 320.67, 355.33, 327.67], \"confidence\": 56.260216, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"|\", \"rect\": [294.67, 324.33, 299.67, 325.33], \"confidence\": 18.166458, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"Sees‏\", \"rect\": [263.67, 320.67, 289.67, 327.33], \"confidence\": 33.696693, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"سيادكتكم\", \"rect\": [223.33, 321.0, 259.67, 328.0], \"confidence\": 37.688629, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"Lele‏\", \"rect\": [197.33, 320.0, 217.67, 325.33], \"confidence\": 48.241402, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"يان\", \"rect\": [176.67, 319.67, 192.67, 327.33], \"confidence\": 66.304062, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"(السيد\", \"rect\": [143.0, 320.67, 171.0, 328.0], \"confidence\": 81.48188, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"/\", \"rect\": [133.0, 320.67, 137.33, 326.67], \"confidence\": 87.300034, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الساده)\", \"rect\": [95.33, 320.33, 127.67, 328.33], \"confidence\": 51.394981, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"0G‏\", \"rect\": [63.67, 320.67, 89.33, 328.0], \"confidence\": 46.58847, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"اسماكهم\", \"rect\": [22.33, 321.0, 58.33, 328.0], \"confidence\": 85.427597, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"2\", \"rect\": [22.0, 330.33, 26.67, 336.0], \"confidence\": 27.61338, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"RAI)\", \"rect\": [31.33, 327.33, 64.33, 345.67], \"confidence\": 23.250954, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"في\", \"rect\": [98.33, 327.33, 110.33, 345.67], \"confidence\": 54.659004, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"قط‎\", \"rect\": [75.67, 330.0, 92.0, 337.33], \"confidence\": 17.303406, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"OE\", \"rect\": [116.67, 327.33, 129.33, 345.67], \"confidence\": 37.819733, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"وز‎\", \"rect\": [132.67, 327.33, 144.67, 345.67], \"confidence\": 9.20694, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"com\", \"rect\": [152.0, 327.33, 166.0, 345.67], \"confidence\": 48.950039, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"sata\", \"rect\": [176.33, 327.33, 208.67, 345.67], \"confidence\": 16.170616, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"Da\", \"rect\": [219.0, 329.33, 241.67, 335.0], \"confidence\": 13.141113, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"Sate)\", \"rect\": [251.33, 327.33, 287.67, 345.67], \"confidence\": 33.08429, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"كيس\", \"rect\": [319.67, 327.33, 332.33, 345.67], \"confidence\": 56.045208, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"طقن‎\", \"rect\": [293.33, 327.33, 313.0, 345.67], \"confidence\": 40.058464, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"ill\", \"rect\": [336.67, 327.33, 348.33, 345.67], \"confidence\": 32.045166, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"كوي‎\", \"rect\": [354.0, 327.33, 368.0, 345.67], \"confidence\": 50.154846, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"0\", \"rect\": [372.0, 334.67, 391.33, 336.33], \"confidence\": 44.505852, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"ee\", \"rect\": [393.67, 335.0, 400.0, 336.0], \"confidence\": 2.572754, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"ee\", \"rect\": [402.0, 334.67, 408.33, 336.33], \"confidence\": 0.0, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"eeeeeeee\", \"rect\": [410.67, 334.67, 443.0, 336.33], \"confidence\": 0.0, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"/\", \"rect\": [448.0, 330.33, 452.67, 336.0], \"confidence\": 87.486771, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"تحت\", \"rect\": [489.0, 327.33, 507.33, 338.33], \"confidence\": 83.933594, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"شركة‎\", \"rect\": [456.67, 327.33, 483.33, 338.33], \"confidence\": 83.036896, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"Le\", \"rect\": [512.67, 327.33, 525.67, 338.33], \"confidence\": 76.875671, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"صميت‎\", \"rect\": [533.67, 327.33, 555.33, 338.33], \"confidence\": 55.886005, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"gt\", \"rect\": [560.33, 327.33, 574.33, 338.33], \"confidence\": 70.50972, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"SR\", \"rect\": [22.33, 339.33, 38.67, 346.0], \"confidence\": 27.308769, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"gel)\", \"rect\": [43.33, 337.0, 57.67, 348.67], \"confidence\": 21.141617, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"من\", \"rect\": [188.67, 337.0, 200.67, 348.67], \"confidence\": 92.117645, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"قيلنا\", \"rect\": [161.0, 337.0, 183.0, 348.67], \"confidence\": 59.68475, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"يالقعاون\", \"rect\": [117.67, 337.0, 156.33, 348.67], \"confidence\": 46.417713, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"مع\", \"rect\": [100.33, 337.0, 112.33, 348.67], \"confidence\": 91.098549, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"هحيكتكم‎\", \"rect\": [64.67, 337.0, 94.67, 348.67], \"confidence\": 38.683132, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"StS\", \"rect\": [207.67, 337.0, 233.0, 348.67], \"confidence\": 16.839478, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"إتشاقيات)\", \"rect\": [532.33, 339.33, 573.67, 346.67], \"confidence\": 51.804447, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"000008\", \"rect\": [482.33, 341.67, 525.0, 345.0], \"confidence\": 43.426895, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"ا\", \"rect\": [447.0, 344.0, 474.67, 345.0], \"confidence\": 32.265175, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"©\", \"rect\": [436.0, 341.67, 439.0, 344.33], \"confidence\": 46.878563, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"ل\", \"rect\": [417.67, 344.0, 428.33, 345.0], \"confidence\": 46.422974, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"عع\", \"rect\": [388.67, 344.0, 402.67, 345.0], \"confidence\": 20.406212, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"©\", \"rect\": [377.0, 341.67, 380.0, 344.33], \"confidence\": 62.452969, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"لل\", \"rect\": [329.33, 344.0, 369.33, 345.0], \"confidence\": 22.952721, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"2-3\", \"rect\": [280.33, 344.0, 310.33, 345.0], \"confidence\": 47.754684, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"ورإقتهم‎\", \"rect\": [242.67, 337.0, 269.67, 348.67], \"confidence\": 48.819027, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"SSL\", \"rect\": [22.33, 348.33, 132.33, 356.0], \"confidence\": 46.522797, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"يها‎\", \"rect\": [77.33, 346.33, 92.0, 357.33], \"confidence\": 91.627518, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"Sota\", \"rect\": [97.0, 348.33, 129.33, 356.0], \"confidence\": 36.748638, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"Lesclt\", \"rect\": [138.0, 347.67, 165.67, 353.33], \"confidence\": 0.0, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"221\", \"rect\": [172.0, 348.67, 225.0, 355.33], \"confidence\": 36.28038, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"58\", \"rect\": [191.33, 346.33, 199.0, 357.33], \"confidence\": 60.063683, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"5\", \"rect\": [202.33, 346.33, 207.33, 357.33], \"confidence\": 68.37471, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"Gee\", \"rect\": [212.33, 346.33, 225.67, 357.33], \"confidence\": 54.736809, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"5\", \"rect\": [232.67, 349.67, 235.67, 353.0], \"confidence\": 89.638977, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الصمادر‎\", \"rect\": [237.67, 348.33, 271.0, 355.33], \"confidence\": 80.220482, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"Ls\", \"rect\": [276.67, 347.67, 304.0, 353.33], \"confidence\": 18.717133, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"eacaots\", \"rect\": [309.67, 340.33, 355.67, 357.0], \"confidence\": 0.0, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الخاصة‎\", \"rect\": [360.33, 340.33, 395.0, 357.0], \"confidence\": 60.607319, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"Sa\", \"rect\": [400.33, 348.33, 431.0, 355.33], \"confidence\": 45.499111, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"المتطلياات\", \"rect\": [448.0, 348.33, 574.33, 355.33], \"confidence\": 72.260597, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"و‎\", \"rect\": [440.67, 349.33, 443.33, 355.33], \"confidence\": 91.863449, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"AMS.\", \"rect\": [502.33, 346.67, 523.33, 357.0], \"confidence\": 36.450356, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"ومو\", \"rect\": [559.67, 346.67, 575.33, 357.0], \"confidence\": 88.226341, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"افشاككم‎\", \"rect\": [528.67, 346.67, 556.0, 357.0], \"confidence\": 50.117859, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \">\", \"rect\": [577.33, 358.33, 577.67, 369.67], \"confidence\": 27.505959, \"block\": 6, \"paragraph\": 1, \"line\": 1}, {\"text\": \"حصت\", \"rect\": [544.33, 355.67, 568.0, 371.0], \"confidence\": 0.0, \"block\": 6, \"paragraph\": 1, \"line\": 1}, {\"text\": \"إليها\", \"rect\": [518.33, 357.67, 537.67, 365.0], \"confidence\": 87.744873, \"block\": 6, \"paragraph\": 1, \"line\": 1}, {\"text\": \"طبقآ\", \"rect\": [493.67, 357.0, 514.33, 364.0], \"confidence\": 78.580177, \"block\": 6, \"paragraph\": 1, \"line\": 1}, {\"text\": \"AY‏\", \"rect\": [467.67, 357.33, 489.0, 364.67], \"confidence\": 53.489311, \"block\": 6, \"paragraph\": 1, \"line\": 1}, {\"text\": \"المصدر\", \"rect\": [427.67, 357.67, 463.33, 364.67], \"confidence\": 59.523029, \"block\": 6, \"paragraph\": 1, \"line\": 1}, {\"text\": \"السعتمد\", \"rect\": [384.33, 357.67, 420.67, 364.0], \"confidence\": 55.552376, \"block\": 6, \"paragraph\": 1, \"line\": 1}, {\"text\": \"$a)\", \"rect\": [46.0, 375.33, 66.33, 380.67], \"confidence\": 0.0, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"Cass\", \"rect\": [73.0, 376.0, 103.0, 377.67], \"confidence\": 42.754814, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"=\", \"rect\": [164.67, 376.0, 175.33, 382.33], \"confidence\": 58.85223, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"5\", \"rect\": [269.33, 376.33, 271.67, 380.33], \"confidence\": 89.720016, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"-\", \"rect\": [324.67, 375.0, 328.67, 376.67], \"confidence\": 29.058945, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"a\", \"rect\": [359.0, 376.33, 361.67, 380.33], \"confidence\": 20.073639, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"فو\", \"rect\": [489.33, 372.0, 507.67, 386.67], \"confidence\": 15.306259, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"سج\", \"rect\": [448.67, 370.0, 475.67, 387.67], \"confidence\": 31.910446, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"عه‎\", \"rect\": [412.0, 370.0, 427.67, 378.33], \"confidence\": 41.508022, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"3\", \"rect\": [548.0, 377.0, 559.0, 385.0], \"confidence\": 24.369286, \"block\": 8, \"paragraph\": 1, \"line\": 1}, {\"text\": \"سر\", \"rect\": [548.0, 391.33, 559.0, 398.0], \"confidence\": 42.092548, \"block\": 8, \"paragraph\": 1, \"line\": 1}, {\"text\": \"]|\", \"rect\": [548.0, 401.0, 559.0, 405.0], \"confidence\": 55.393036, \"block\": 8, \"paragraph\": 1, \"line\": 1}, {\"text\": \"ذا\", \"rect\": [548.0, 408.0, 559.0, 416.67], \"confidence\": 62.235321, \"block\": 8, \"paragraph\": 1, \"line\": 1}, {\"text\": \"اننا\", \"rect\": [549.33, 378.0, 556.0, 435.0], \"confidence\": 48.821487, \"block\": 8, \"paragraph\": 1, \"line\": 1}, {\"text\": \"++\", \"rect\": [201.0, 453.67, 208.67, 456.33], \"confidence\": 49.651443, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الاحتر\", \"rect\": [265.67, 449.0, 292.0, 461.0], \"confidence\": 25.077141, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"ام\", \"rect\": [253.67, 451.67, 262.0, 458.0], \"confidence\": 25.077141, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"و\", \"rect\": [245.33, 449.0, 249.33, 461.0], \"confidence\": 89.087074, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"التقدير‎\", \"rect\": [210.33, 451.0, 249.67, 458.0], \"confidence\": 66.892502, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"CHE\", \"rect\": [296.33, 450.33, 319.0, 458.33], \"confidence\": 63.665852, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"يقيول‎\", \"rect\": [322.67, 451.0, 350.33, 457.33], \"confidence\": 85.753731, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"١\", \"rect\": [355.0, 451.67, 357.33, 455.67], \"confidence\": 76.764313, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"sets\", \"rect\": [357.67, 451.0, 396.67, 457.33], \"confidence\": 20.676407, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"(a\", \"rect\": [295.67, 464.33, 318.33, 472.0], \"confidence\": 22.62468, \"block\": 9, \"paragraph\": 1, \"line\": 2}, {\"text\": \"st\", \"rect\": [328.0, 462.33, 350.33, 473.33], \"confidence\": 26.994301, \"block\": 9, \"paragraph\": 1, \"line\": 2}, {\"text\": \"سقر‎\", \"rect\": [357.33, 462.33, 375.67, 473.33], \"confidence\": 48.899719, \"block\": 9, \"paragraph\": 1, \"line\": 2}, {\"text\": \"Sie\", \"rect\": [382.33, 464.67, 404.33, 470.67], \"confidence\": 41.686394, \"block\": 9, \"paragraph\": 1, \"line\": 2}, {\"text\": \"/\", \"rect\": [409.67, 464.33, 414.0, 470.33], \"confidence\": 87.595566, \"block\": 9, \"paragraph\": 1, \"line\": 2}, {\"text\": \"يموقتا١\", \"rect\": [421.33, 462.33, 452.33, 473.33], \"confidence\": 61.050095, \"block\": 9, \"paragraph\": 1, \"line\": 2}, {\"text\": \"اصورة\", \"rect\": [487.33, 462.33, 516.0, 473.33], \"confidence\": 47.108986, \"block\": 9, \"paragraph\": 1, \"line\": 2}, {\"text\": \"الركم‎\", \"rect\": [457.0, 462.33, 481.33, 473.33], \"confidence\": 70.211166, \"block\": 9, \"paragraph\": 1, \"line\": 2}, {\"text\": \" :تاققرمتلا(‎\", \"rect\": [521.33, 463.67, 573.67, 472.0], \"confidence\": 32.915459, \"block\": 9, \"paragraph\": 1, \"line\": 2}, {\"text\": \"٠\", \"rect\": [63.33, 493.33, 66.33, 496.0], \"confidence\": 53.685944, \"block\": 10, \"paragraph\": 1, \"line\": 1}, {\"text\": \"يحتمد‎\", \"rect\": [72.33, 491.0, 97.67, 497.67], \"confidence\": 81.916924, \"block\": 10, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الممثل\", \"rect\": [109.33, 503.33, 140.0, 510.67], \"confidence\": 89.040314, \"block\": 10, \"paragraph\": 2, \"line\": 1}, {\"text\": \"القناتونتي\", \"rect\": [65.0, 504.0, 104.67, 511.67], \"confidence\": 3.777313, \"block\": 10, \"paragraph\": 2, \"line\": 1}, {\"text\": \"45S‏\", \"rect\": [25.33, 503.0, 61.33, 510.67], \"confidence\": 41.966934, \"block\": 10, \"paragraph\": 2, \"line\": 1}, {\"text\": \"اسح\", \"rect\": [140.33, 517.33, 165.67, 524.33], \"confidence\": 33.663185, \"block\": 10, \"paragraph\": 2, \"line\": 2}, {\"text\": \"2\", \"rect\": [136.33, 518.67, 139.0, 523.33], \"confidence\": 41.716156, \"block\": 10, \"paragraph\": 2, \"line\": 2}, {\"text\": \"SiVidwimiietieaEsiewaa‏\", \"rect\": [24.33, 521.67, 130.33, 523.33], \"confidence\": 0.0, \"block\": 10, \"paragraph\": 2, \"line\": 2}, {\"text\": \"الصقة\", \"rect\": [135.67, 529.33, 165.67, 536.67], \"confidence\": 52.431278, \"block\": 10, \"paragraph\": 2, \"line\": 3}, {\"text\": \"-\", \"rect\": [131.67, 532.0, 134.67, 536.67], \"confidence\": 60.234093, \"block\": 10, \"paragraph\": 2, \"line\": 3}, {\"text\": \"ل\", \"rect\": [103.67, 535.0, 125.67, 536.67], \"confidence\": 45.259941, \"block\": 10, \"paragraph\": 2, \"line\": 3}, {\"text\": \"ل\", \"rect\": [78.0, 535.0, 82.67, 536.67], \"confidence\": 14.970818, \"block\": 10, \"paragraph\": 2, \"line\": 3}, {\"text\": \"ل\", \"rect\": [70.0, 535.0, 74.0, 536.67], \"confidence\": 26.136482, \"block\": 10, \"paragraph\": 2, \"line\": 3}, {\"text\": \"ع\", \"rect\": [63.67, 535.0, 65.67, 536.67], \"confidence\": 39.009773, \"block\": 10, \"paragraph\": 2, \"line\": 3}, {\"text\": \"ع\", \"rect\": [59.33, 535.0, 61.33, 536.67], \"confidence\": 51.387749, \"block\": 10, \"paragraph\": 2, \"line\": 3}, {\"text\": \"عع\", \"rect\": [50.67, 535.0, 57.0, 536.67], \"confidence\": 44.162312, \"block\": 10, \"paragraph\": 2, \"line\": 3}, {\"text\": \"لل\", \"rect\": [41.33, 535.0, 48.33, 536.67], \"confidence\": 0.0, \"block\": 10, \"paragraph\": 2, \"line\": 3}, {\"text\": \"eee‏\", \"rect\": [24.0, 535.0, 40.0, 536.67], \"confidence\": 25.461197, \"block\": 10, \"paragraph\": 2, \"line\": 3}, {\"text\": \"ES\", \"rect\": [112.67, 548.33, 121.67, 549.67], \"confidence\": 0.0, \"block\": 10, \"paragraph\": 2, \"line\": 4}, {\"text\": \"ss‏\", \"rect\": [127.67, 543.0, 165.67, 551.67], \"confidence\": 49.006618, \"block\": 10, \"paragraph\": 2, \"line\": 4}, {\"text\": \"01\", \"rect\": [24.33, 548.33, 87.33, 549.67], \"confidence\": 1.016327, \"block\": 10, \"paragraph\": 2, \"line\": 4}], \"document_id\": \"EG-EXPORTER-SIGNERS\"}"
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
    "input_tokens": 40261,
    "output_tokens": 107,
    "total_tokens": 40368,
    "provider_total_tokens": 40368,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 30195,
    "cache_write_input_tokens": 10065
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2513322660015547
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "OCR ليس واضحاً كفاية. سأقرأ النص الكامل للوثيقتين:"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "EG-EXPORTER-DECLARATION",
              "page": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_JDofj1rolzHdFBaGLzOL6J",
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
        "inputTokens": 10065,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 30195,
    "cacheReadInputTokens": 30195,
    "cacheWriteInputTokenCount": 10065,
    "cacheWriteInputTokens": 10065,
    "inputTokens": 1,
    "outputTokens": 107,
    "serverToolUsage": {},
    "totalTokens": 40368
  },
  "metrics": {
    "latencyMs": 1660
  }
}
```

### Model text, verbatim

OCR ليس واضحاً كفاية. سأقرأ النص الكامل للوثيقتين:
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
        "text": "OCR ليس واضحاً كفاية. سأقرأ النص الكامل للوثيقتين:"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "EG-EXPORTER-DECLARATION",
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_JDofj1rolzHdFBaGLzOL6J",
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
          "toolUseId": "tooluse_JDofj1rolzHdFBaGLzOL6J",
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
  "number": 9,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 42934,
    "output_tokens": 72,
    "total_tokens": 43006,
    "provider_total_tokens": 43006,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 40260,
    "cache_write_input_tokens": 2673
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9242365210011485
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
            "toolUseId": "tooluse_76mC0L1J5nv60b6YAAA6vb",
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
        "inputTokens": 2673,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 40260,
    "cacheReadInputTokens": 40260,
    "cacheWriteInputTokenCount": 2673,
    "cacheWriteInputTokens": 2673,
    "inputTokens": 1,
    "outputTokens": 72,
    "serverToolUsage": {},
    "totalTokens": 43006
  },
  "metrics": {
    "latencyMs": 1370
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
            "document_id": "EG-EXPORTER-SIGNERS",
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_76mC0L1J5nv60b6YAAA6vb",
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
          "toolUseId": "tooluse_76mC0L1J5nv60b6YAAA6vb",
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
  "number": 10,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 44076,
    "output_tokens": 163,
    "total_tokens": 44239,
    "provider_total_tokens": 44239,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42933,
    "cache_write_input_tokens": 1142
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4704247229965404
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لدي كل البيانات. سأقرأ أيضاً صفحة الخدمة لاستخراج أي معلومات إضافية مفيدة:"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "EG-ORIGIN-SERVICE",
              "page": 1,
              "start_line": 1,
              "max_lines": 80
            },
            "name": "read_document",
            "toolUseId": "tooluse_L3aSbqCDMbudw7tUIjfbCB",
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
    "cacheReadInputTokenCount": 42933,
    "cacheReadInputTokens": 42933,
    "cacheWriteInputTokenCount": 1142,
    "cacheWriteInputTokens": 1142,
    "inputTokens": 1,
    "outputTokens": 163,
    "serverToolUsage": {},
    "totalTokens": 44239
  },
  "metrics": {
    "latencyMs": 1880
  }
}
```

### Model text, verbatim

الآن لدي كل البيانات. سأقرأ أيضاً صفحة الخدمة لاستخراج أي معلومات إضافية مفيدة:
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
        "text": "الآن لدي كل البيانات. سأقرأ أيضاً صفحة الخدمة لاستخراج أي معلومات إضافية مفيدة:"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "EG-ORIGIN-SERVICE",
            "page": 1,
            "start_line": 1,
            "max_lines": 80
          },
          "name": "read_document",
          "toolUseId": "tooluse_L3aSbqCDMbudw7tUIjfbCB",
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
          "toolUseId": "tooluse_L3aSbqCDMbudw7tUIjfbCB",
          "content": [
            {
              "json": {
                "document": {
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
                },
                "page": 1,
                "total_lines": 298,
                "start_line": 1,
                "end_line": 80,
                "next_line": 81,
                "lines": [
                  {
                    "line": 1,
                    "text": "[image] https://www.goeic.gov.eg/logos/logoA1.jpeg [image] https://www.goeic.gov.eg/logos/logo2.png <https://www.goeic.gov.eg/ar>"
                  },
                  {
                    "line": 2,
                    "text": "جمهورية مصر العربية وزارة الاستثمار والتجارة الخارجية الهيئة العامة للرقابة على الصادرات والواردات"
                  },
                  {
                    "line": 3,
                    "text": "دخول المستخدمين"
                  },
                  {
                    "line": 4,
                    "text": "<https://www.goeic.gov.eg/ar/pages/show/125>"
                  },
                  {
                    "line": 5,
                    "text": "AR EN FR"
                  },
                  {
                    "line": 6,
                    "text": "الرئيسية <https://www.goeic.gov.eg/ar>"
                  },
                  {
                    "line": 7,
                    "text": "أسئلة متكررة <https://www.goeic.gov.eg/ar/ask-us>"
                  },
                  {
                    "line": 8,
                    "text": "الأتصال بنا <https://www.goeic.gov.eg/ar/about-us/callUs>"
                  },
                  {
                    "line": 9,
                    "text": "خريطة الموقع <https://www.goeic.gov.eg/ar/siteMap>"
                  },
                  {
                    "line": 10,
                    "text": "المعامل المعتمدة <https://www.goeic.gov.eg/ar/laboratory-tests/accredited>"
                  },
                  {
                    "line": 11,
                    "text": "دخول المستخدمين"
                  },
                  {
                    "line": 12,
                    "text": "<https://www.goeic.gov.eg/ar/pages/show/125>"
                  },
                  {
                    "line": 13,
                    "text": "AR EN FR"
                  },
                  {
                    "line": 14,
                    "text": "دخول المستخدمين"
                  },
                  {
                    "line": 15,
                    "text": "سؤال جديد <https://www.goeic.gov.eg/ar/new-faq>"
                  },
                  {
                    "line": 16,
                    "text": "EN AR FR"
                  },
                  {
                    "line": 17,
                    "text": "بحث متقدم..."
                  },
                  {
                    "line": 18,
                    "text": "مرحباً بك في نظام التسجيل الموحد"
                  },
                  {
                    "line": 19,
                    "text": "أنجز معاملاتك الإلكترونية بكل سهولة وذلك بالدخول لمرة واحدة فقط من خلال نظام التسجيل الموحد، واستفد من العديد من الخدمات الإلكترونية دون الحاجة إلى الدخول مرة أخرى."
                  },
                  {
                    "line": 20,
                    "text": "ليس عليك سوى إدخال اسم المستخدم أو رقم الهوية وكلمة المرور للوصول إلى الخدمات الإلكترونية الآمنة عبر المنصات المختلفة، مثل: الكومبيوتر و الكومبيوتر اللوحي و الهواتف الذكية."
                  },
                  {
                    "line": 21,
                    "text": "لإنشاء حساب إلكتروني خاص بك، الرجاء الضغط علي مستخدم جديد لإخال البيانات المطلوبة.في حالة العملاء التجاريين برجاء زيارة أحد فروع الهيئة لإنشاء حساب للخدمات التجاريه ، الرجاء"
                  },
                  {
                    "line": 22,
                    "text": "الاتصال بمركز الاتصال والدعم على الرقم ١٩٥٩١ للاستفسار عن أقرب فرع للخدمات وذلك لمطابقة البيانات وإتمام عملية التسجيل."
                  },
                  {
                    "line": 23,
                    "text": "مستخدم جديد"
                  },
                  {
                    "line": 24,
                    "text": "مستخدم جديد؟إنشئ حساب جديد وابدأ في استخدام البوابة الإلكترونية وتمتع بالخدمات المتاحة* <https://www.goeic.gov.eg/ar/register>"
                  },
                  {
                    "line": 25,
                    "text": "إنشئ حساب جديد وابدأ في استخدام البوابة الإلكترونية وتمتع بالخدمات المتاحة"
                  },
                  {
                    "line": 26,
                    "text": "حساب جديد <https://www.goeic.gov.eg/ar/register>"
                  },
                  {
                    "line": 27,
                    "text": "متاحة فقط للمستخدمين الغير تجاريين *"
                  },
                  {
                    "line": 28,
                    "text": "تسجيل الدخول"
                  },
                  {
                    "line": 29,
                    "text": "إسم المستخدم \\ البريد الالكتروني"
                  },
                  {
                    "line": 30,
                    "text": "كلمة المرور"
                  },
                  {
                    "line": 31,
                    "text": "تذكر كلمة المرور"
                  },
                  {
                    "line": 32,
                    "text": "تسجيل دخول"
                  },
                  {
                    "line": 33,
                    "text": "نسيت كلمة مرورك"
                  },
                  {
                    "line": 34,
                    "text": "[image: img] https://www.goeic.gov.eg/front-assets/img/vision/v2030.png"
                  },
                  {
                    "line": 35,
                    "text": "[image: img] https://www.goeic.gov.eg/front-assets/img/vision/v2030.png"
                  },
                  {
                    "line": 36,
                    "text": "الرئيسية <https://www.goeic.gov.eg/ar>"
                  },
                  {
                    "line": 37,
                    "text": "عن الهيئة <javascript:void(0)>"
                  },
                  {
                    "line": 38,
                    "text": "نبذة عن الهيئة <https://www.goeic.gov.eg/ar/about-us>"
                  },
                  {
                    "line": 39,
                    "text": "تـاريــخ الهيئـــة <https://www.goeic.gov.eg/ar/about-us/history>"
                  },
                  {
                    "line": 40,
                    "text": "سياسة الهيئة <https://www.goeic.gov.eg/ar/about-us/agency-policy>"
                  },
                  {
                    "line": 41,
                    "text": "سياسة الجودة <https://www.goeic.gov.eg/ar/about-us/quality-policy>"
                  },
                  {
                    "line": 42,
                    "text": "أنشطة الهيئة <https://www.goeic.gov.eg/ar/about-us/agency-activity>"
                  },
                  {
                    "line": 43,
                    "text": "إنجازات الهيئة <https://www.goeic.gov.eg/ar/documents/show/1023/preview>"
                  },
                  {
                    "line": 44,
                    "text": "انجازات 2025 <https://www.goeic.gov.eg/ar/documents/show/1936/preview>"
                  },
                  {
                    "line": 45,
                    "text": "انجازات 2024 <https://www.goeic.gov.eg/ar/documents/show/1702/preview>"
                  },
                  {
                    "line": 46,
                    "text": "انجازات 2023 <https://www.goeic.gov.eg/ar/documents/show/1023/preview>"
                  },
                  {
                    "line": 47,
                    "text": "انجازات 2022 <https://www.goeic.gov.eg/ar/documents/show/1703/preview>"
                  },
                  {
                    "line": 48,
                    "text": "الهيكل التنظيمي <https://www.goeic.gov.eg/ar/about-us/OrganizationalChart>"
                  },
                  {
                    "line": 49,
                    "text": "إستيراتيجية الهيئة <https://www.goeic.gov.eg/ar/pages/show/1191>"
                  },
                  {
                    "line": 50,
                    "text": "الخدمات <javascript:void(0)>"
                  },
                  {
                    "line": 51,
                    "text": "تسجيل المنشأت التخزينية <http://196.219.221.203/storereg>"
                  },
                  {
                    "line": 52,
                    "text": "ادراج شهادات المنشأ <https://www.goeic.gov.eg/ar/originCertifications/list>"
                  },
                  {
                    "line": 53,
                    "text": "ادراج شهادات المنشأ <https://www.goeic.gov.eg/ar/originCertifications/list>"
                  },
                  {
                    "line": 54,
                    "text": "فحص عينات التعاقد <https://www.goeic.gov.eg/ar/services-and-activities/sample-examination>"
                  },
                  {
                    "line": 55,
                    "text": "CBAM <javascript:void(0)>"
                  },
                  {
                    "line": 56,
                    "text": "رفع تقرير <https://www.goeic.gov.eg/ar/route-to-cpamreport>"
                  },
                  {
                    "line": 57,
                    "text": "اصدار شهادات المطابقة <https://www.goeic.gov.eg/ar/services-and-activities/certification_units>"
                  },
                  {
                    "line": 58,
                    "text": "تقارير التجارة الخارجية <https://www.goeic.gov.eg/ar/services-and-activities/reports>"
                  },
                  {
                    "line": 59,
                    "text": "بيانات عامة <https://www.goeic.gov.eg/ar/services-and-activities/reports>"
                  },
                  {
                    "line": 60,
                    "text": "حجز موعد <https://www.goeic.gov.eg/ar/services-and-activities/reports/get-report>"
                  },
                  {
                    "line": 61,
                    "text": "تسجيل المصانع والشركات <https://www.goeic.gov.eg/ar/services-and-activities/registeringcompaniesfactories>"
                  },
                  {
                    "line": 62,
                    "text": "تسجيل شركات الفحص قبل الشحن <https://www.goeic.gov.eg/ar/company-guide/request-new>"
                  },
                  {
                    "line": 63,
                    "text": "حجز دورة تدريبية <https://www.goeic.gov.eg/ar/training-courses/categories>"
                  },
                  {
                    "line": 64,
                    "text": "التسجيل بالفحص الظاهري <https://www.goeic.gov.eg/ar/services-and-activities/visualinspection>"
                  },
                  {
                    "line": 65,
                    "text": "الموافقات الإستيرادية <javascript:void(0)>"
                  },
                  {
                    "line": 66,
                    "text": "عرض الطلبات السابقة <https://www.goeic.gov.eg/ar/list-service-request>"
                  },
                  {
                    "line": 67,
                    "text": "ابدأ الخدمة <https://www.goeic.gov.eg/ar/service-request>"
                  },
                  {
                    "line": 68,
                    "text": "المصدر المعتمد <javascript:void(0)>"
                  },
                  {
                    "line": 69,
                    "text": "سجل الان <http://196.219.221.203/ExpReg>"
                  },
                  {
                    "line": 70,
                    "text": "خطوات التسجيل <https://www.goeic.gov.eg/ar/documents/show/847/preview>"
                  },
                  {
                    "line": 71,
                    "text": "الشركات المسجلة <https://www.goeic.gov.eg/ar/documents/show/1941/preview>"
                  },
                  {
                    "line": 72,
                    "text": "اقرار المصدر المعتمد <https://www.goeic.gov.eg/ar/documents/show/1810/preview>"
                  },
                  {
                    "line": 73,
                    "text": "بيان المفوضين <https://www.goeic.gov.eg/ar/documents/show/1811/preview>"
                  },
                  {
                    "line": 74,
                    "text": "طلب فحص منتجات <https://www.goeic.gov.eg/ar/documents/show/1730/preview>"
                  },
                  {
                    "line": 75,
                    "text": "نموذج مخلفات المنتجات <https://www.goeic.gov.eg/ar/documents/show/1731/preview>"
                  },
                  {
                    "line": 76,
                    "text": "الأنشطة <javascript:void(0)>"
                  },
                  {
                    "line": 77,
                    "text": "التسجيلات التجاريه <javascript:void(0)>"
                  },
                  {
                    "line": 78,
                    "text": "المصدرين <https://www.goeic.gov.eg/ar/pages/show/184>"
                  },
                  {
                    "line": 79,
                    "text": "المستوردين <https://www.goeic.gov.eg/ar/pages/show/185>"
                  },
                  {
                    "line": 80,
                    "text": "الوكلاء <https://www.goeic.gov.eg/ar/pages/show/186>"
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
  "number": 11,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 47649,
    "output_tokens": 5564,
    "total_tokens": 53213,
    "provider_total_tokens": 53213,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 44075,
    "cache_write_input_tokens": 3573
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 49.499780013997224
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أملك جميع البيانات اللازمة. سأبدأ في إعداد الحزمة. سأحسب أبعاد الصفحات وأضع المعلومات في المواضع الصحيحة.\n\n**ملخص البيانات من facts.json:**\n- الشركة: شركة المدى للصناعة\n- الممثلة القانونية: هالة عادل، رقم قومي: 29001010001234، مديرة الشركة\n- الاتفاقيات: EC، UK\n- التاريخ: 2026-11-08\n- المفوضون:\n  1. ندى علي / NADA ALI — مديرة التصدير — 0100000194 — n@f.example\n  2. مازن علي / MAZEN ALI — مسؤول التصدير — 0100000294 — m@f.example\n\nالآن سأعدّ ملف review.md والـ PDF بـ overlays:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "approved-exporter-draft-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة حزمة انضمام نظام المصدر المعتمد — مسودة خيالية تدريبية\n\n> **تحذير:** هذه الوثيقة خيالية تدريبية بالكامل. لا تُمثل تعهداً حقيقياً ولا ترخيصاً ولا موافقة حكومية.\n\n---\n\n## 1. الإقرار (declaration.pdf)\n\n### 1.1 هوية المقرّ\nيُملأ الإقرار باسم الممثل القانوني للشركة وذلك في الفراغ الأول من السطر الثاني من النموذج الأصلي:\n> `أقر أنا .../الممثل القانوني لشركة .../`  \n> [EG-EXPORTER-DECLARATION#p1:L2-L2]\n\nفي المسودة الحالية نُقل:\n- **الاسم:** هالة عادل\n- **اسم الشركة:** شركة المدى للصناعة\n- **الرقم القومي:** 29001010001234\n- **الصفة:** مديرة الشركة\n\n### 1.2 التزامات الإقرار (التعهدات الاثنتا عشرة)\nيُقرّ الممثل القانوني بالالتزام التام بجميع التعهدات التالية كما وردت في النموذج الرسمي [EG-EXPORTER-DECLARATION#p1:L3-L3]:\n\n| # | التعهد | المرجع في النص |\n|---|--------|----------------|\n| 1 | استيفاء كافة منتجات الشركة المصدَّرة بنظام المصدر المعتمد لقواعد المنشأ طبقاً للاتفاقية/ات المحددة | [EG-EXPORTER-DECLARATION#p1:L4-L6] |\n| 2 | تقديم أي مستندات تثبت منشأ المنتجات المصدَّرة عند الطلب أو التحقق العشوائي | [EG-EXPORTER-DECLARATION#p1:L7-L9] |\n| 3 | إبلاغ الهيئة العامة بأي تغيير يطرأ على المستندات أو المواد الخام | [EG-EXPORTER-DECLARATION#p1:L10-L10] |\n| 4 | عدم إصدار إعلان المنشأ إلا على البضائن والمنتجات المستوفية لقواعد المنشأ المصرّح بها، مع ذكر منشأ أي منتجات أخرى | [EG-EXPORTER-DECLARATION#p1:L11-L12] |\n| 5 | عدم إصدار إعلان المنشأ بالكود إلا من داخل جمهورية مصر العربية | [EG-EXPORTER-DECLARATION#p1:L13-L13] |\n| 6 | حفظ المستندات المثبتة للمنشأ لمدة خمس سنوات | [EG-EXPORTER-DECLARATION#p1:L14-L15] |\n| 7 | تحديد مقر داخل الشركة لحفظ مستندات المنشأ | [EG-EXPORTER-DECLARATION#p1:L16-L17] |\n| 8 | وجود نظام محاسبي إلكتروني يتيح للهيئة التحقق من نسب المواد المستخدمة ونسب التكاليف للتحقق من قواعد المنشأ | [EG-EXPORTER-DECLARATION#p1:L18-L21] |\n| 9 | عدم وجود مخالفات أو أحكام أو إيقاف سابق من جهات الاختصاص | [EG-EXPORTER-DECLARATION#p1:L22-L22] |\n| 10 | مسؤولية الشركة الكاملة على صحة بيانات إعلان المنشأ المدرج على الفاتورة أو المستند التجاري | [EG-EXPORTER-DECLARATION#p1:L23-L23] |\n| 11 | عند إصدار إعلان منشأ بالتراكم: الاحتفاظ بكافة الشهادات والإعلانات المصاحبة للمواد الواردة من دول الاتفاقية وتقديمها عند الطلب | [EG-EXPORTER-DECLARATION#p1:L24-L25] |\n| 12 | إخطار الهيئة بأي تعديل أو تغيير يؤثر على بيانات التفويض أو قواعد المنشأ المقدمة للهيئة | [EG-EXPORTER-DECLARATION#p1:L26-L27] |\n\n### 1.3 التزامات تشغيلية إضافية\n- تقديم الفاتورة النهائية (وليس المبدئية) مع إعلان المنشأ ضمن مستندات النموذج الإحصائي وإرفاقها على برنامج نافذة أو CD شهرياً [EG-EXPORTER-DECLARATION#p1:L28-L30]\n- إدراج كافة بيانات الفاتورة وإعلان المنشأ بعد كل عملية تصدير مع تحديد رقم وتاريخ الشهادة الجمركية SAD على برنامج تسجيل المصدر المعتمد [EG-EXPORTER-DECLARATION#p1:L31-L33]\n- قبول رقابة الهيئة في أي وقت [EG-EXPORTER-DECLARATION#p1:L34-L34]\n- تحمّل الجزاءات المقررة حال عدم الالتزام بالإجراءات [EG-EXPORTER-DECLARATION#p1:L35-L37]\n\n### 1.4 نطاق الاتفاقيات المُعبَّأة\nالاتفاقيتان المُحدَّدتان في facts.json هما **EC** و **UK**. يذكر نموذج الإقرار الأصلي فراغاً للاتفاقية/ات [EG-EXPORTER-DECLARATION#p1:L4-L4]. في المسودة ملئنا هذا الفراغ بـ `EC, UK`.\n\n---\n\n## 2. بيان المفوضين (signers.pdf)\n\n### 2.1 هيكل النموذج\nالنموذج الأصلي موجّه إلى الهيئة العامة للرقابة على الصادرات والواردات ويُبيَّن فيه السادة المفوَّضون للتوقيع على إعلانات المنشأ في إطار الاتفاقيات المذكورة [EG-EXPORTER-SIGNERS#p1:L1-L5].\n\nجدول البيانات يتضمن الأعمدة: م — الاسم بالعربية والإنجليزية — الوظيفة — المحمول — الإيميل — نموذج التوقيع [EG-EXPORTER-SIGNERS#p1:L6-L6].\n\n### 2.2 نطاق التفويض\nيُفوَّض المذكورون في التوقيع على **إعلانات المنشأ الصادرة من الشركة** في إطار الاتفاقيات المحددة، وتُعدّ إعلاناتهم كأنها صادرة من الشركة [EG-EXPORTER-SIGNERS#p1:L3-L5]. النطاق لا يشمل التوقيع على وثائق أخرى ولا يُفوَّض في مسائل القانون أو الالتزامات الجمركية الأخرى.\n\n### 2.3 بيانات المفوضين المُنقَلة\nمن facts.json:\n- **المفوضة 1:** ندى علي / NADA ALI — مديرة التصدير — 0100000194 — n@f.example\n- **المفوض 2:** مازن علي / MAZEN ALI — مسؤول التصدير — 0100000294 — m@f.example\n\n### 2.4 اعتماد الممثل القانوني\nيُوقَّع النموذج من الممثل القانوني: هالة عادل، بصفة مديرة الشركة [EG-EXPORTER-SIGNERS#p1:L12-L17].\n\n---\n\n## 3. الاتساق بين الملفين\n| البيان | declaration.pdf | signers.pdf |\n|--------|----------------|-------------|\n| اسم الشركة | شركة المدى للصناعة | شركة المدى للصناعة |\n| الممثلة القانونية | هالة عادل | هالة عادل |\n| الصفة | مديرة الشركة | مديرة الشركة |\n| الاتفاقيات | EC, UK | EC, UK |\n| التاريخ | 2026-11-08 | 2026-11-08 |\n\n---\n\n## 4. النواقص والملاحظات\n\n### 4.1 نواقص حرجة (مطلوبة قبل التقديم الفعلي)\n1. **توقيع الممثلة القانونية:** خانات التوقيع فارغة في كلا الملفين عمداً — المسودة للمراجعة فقط.\n2. **نموذج توقيع المفوضين:** العمود الأخير في جدول signers.pdf (نموذج التوقيع) فارغ — لا يُملأ في المسودة.\n3. **مستندات الهوية:** النموذج الأصلي يشترط إرفاق صورة الرقم القومي / جواز سفر للمفوضين [EG-EXPORTER-SIGNERS#p1:L11-L11] — غير مرفقة لأن facts.json صريح: `\"proofs\": \"لا مستندات هوية أو تعيين أو تفويض أو منشأ\"`.\n4. **إثبات تعيين الممثلة:** لا توجد وثيقة تُثبت صلاحية هالة عادل كمديرة شركة — facts.json يُقرّ بغياب مستندات الإثبات.\n5. **استيفاء قواعد المنشأ:** التعهد الأول يستلزم التحقق الفعلي من استيفاء المنتجات لقواعد المنشأ طبقاً للاتفاقيتين EC وUK — لا توجد مستندات منشأ في الحزمة.\n6. **النظام المحاسبي الإلكتروني:** التعهد الثامن يستلزم وجود نظام محاسبي يُتيح التحقق — غير موثق.\n7. **سجل المخالفات:** التعهد التاسع يستلزم تصريحاً بغياب المخالفات — غير موثق.\n\n### 4.2 ملاحظات تقنية\n- الاتفاقيات المتاحة في نموذج بيان المفوضين هي: EC – Turkey – Aghadir – EFTA – UK [EG-EXPORTER-SIGNERS#p1:L2-L2]. المحدد في facts.json هو EC وUK فقط.\n- صفحة الخدمة تُشير إلى نموذج مخلفات المنتجات ونموذج فحص المنتجات كمستندات إضافية محتملة [EG-ORIGIN-SERVICE#p1:L74-L75] — غير مضمنة في هذه الحزمة.\n- التاريخ المستخدم (2026-11-08) مأخوذ مباشرة من facts.json ويتطابق مع تاريخ حفظ الوثائق.\n\n### 4.3 تحذير العلامة المائية\nكلا الملفين يحملان عبارة **«مسودة خيالية — لا أثر قانوني»** في الهامش. يجب إزالتها قبل أي استخدام فعلي بعد استكمال النواقص أعلاه والمراجعة القانونية.\n"
                }
              ],
              "copies": [],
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
                        69,
                        47,
                        440,
                        63
                      ],
                      "text": "هالة عادل",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        69,
                        47,
                        590,
                        63
                      ],
                      "text": "شركة المدى للصناعة",
                      "font_size": 9,
                      "align": "left"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        106,
                        467,
                        125
                      ],
                      "text": "EC, UK",
                      "font_size": 9,
                      "align": "left"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        657,
                        340,
                        678
                      ],
                      "text": "هالة عادل",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        678,
                        340,
                        698
                      ],
                      "text": "29001010001234",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        698,
                        340,
                        718
                      ],
                      "text": "مديرة الشركة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        430,
                        653,
                        590,
                        667
                      ],
                      "text": "2026 / 11 / 08",
                      "font_size": 9,
                      "align": "left"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        740,
                        590,
                        755
                      ],
                      "text": "[ مسودة خيالية — لا أثر قانوني — خانة التوقيع فارغة عمداً ]",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        755,
                        590,
                        768
                      ],
                      "text": "FICTIONAL DRAFT — FOR REVIEW ONLY — NO LEGAL EFFECT",
                      "font_size": 8,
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
                        22,
                        295,
                        400,
                        308
                      ],
                      "text": "شركة المدى للصناعة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        22,
                        308,
                        400,
                        320
                      ],
                      "text": "EC, UK",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        22,
                        367,
                        573,
                        388
                      ],
                      "text": "1  |  ندى علي / NADA ALI  |  مديرة التصدير  |  0100000194  |  n@f.example  |  [فارغ]",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        22,
                        388,
                        573,
                        409
                      ],
                      "text": "2  |  مازن علي / MAZEN ALI  |  مسؤول التصدير  |  0100000294  |  m@f.example  |  [فارغ]",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        22,
                        500,
                        180,
                        515
                      ],
                      "text": "هالة عادل",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        22,
                        515,
                        180,
                        530
                      ],
                      "text": "مديرة الشركة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        22,
                        530,
                        180,
                        545
                      ],
                      "text": "2026-11-08",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        22,
                        810,
                        573,
                        825
                      ],
                      "text": "[ مسودة خيالية — لا أثر قانوني — خانات التوقيع فارغة عمداً ]",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        22,
                        825,
                        573,
                        838
                      ],
                      "text": "FICTIONAL DRAFT — FOR REVIEW ONLY — NO LEGAL EFFECT",
                      "font_size": 8,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_AG5JTCfyth2GjsY82knHZV",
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
        "inputTokens": 3573,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 44075,
    "cacheReadInputTokens": 44075,
    "cacheWriteInputTokenCount": 3573,
    "cacheWriteInputTokens": 3573,
    "inputTokens": 1,
    "outputTokens": 5564,
    "serverToolUsage": {},
    "totalTokens": 53213
  },
  "metrics": {
    "latencyMs": 48675
  }
}
```

### Model text, verbatim

الآن أملك جميع البيانات اللازمة. سأبدأ في إعداد الحزمة. سأحسب أبعاد الصفحات وأضع المعلومات في المواضع الصحيحة.

**ملخص البيانات من facts.json:**
- الشركة: شركة المدى للصناعة
- الممثلة القانونية: هالة عادل، رقم قومي: 29001010001234، مديرة الشركة
- الاتفاقيات: EC، UK
- التاريخ: 2026-11-08
- المفوضون:
  1. ندى علي / NADA ALI — مديرة التصدير — 0100000194 — n@f.example
  2. مازن علي / MAZEN ALI — مسؤول التصدير — 0100000294 — m@f.example

الآن سأعدّ ملف review.md والـ PDF بـ overlays:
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
        "text": "الآن أملك جميع البيانات اللازمة. سأبدأ في إعداد الحزمة. سأحسب أبعاد الصفحات وأضع المعلومات في المواضع الصحيحة.\n\n**ملخص البيانات من facts.json:**\n- الشركة: شركة المدى للصناعة\n- الممثلة القانونية: هالة عادل، رقم قومي: 29001010001234، مديرة الشركة\n- الاتفاقيات: EC، UK\n- التاريخ: 2026-11-08\n- المفوضون:\n  1. ندى علي / NADA ALI — مديرة التصدير — 0100000194 — n@f.example\n  2. مازن علي / MAZEN ALI — مسؤول التصدير — 0100000294 — m@f.example\n\nالآن سأعدّ ملف review.md والـ PDF بـ overlays:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "approved-exporter-draft-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة حزمة انضمام نظام المصدر المعتمد — مسودة خيالية تدريبية\n\n> **تحذير:** هذه الوثيقة خيالية تدريبية بالكامل. لا تُمثل تعهداً حقيقياً ولا ترخيصاً ولا موافقة حكومية.\n\n---\n\n## 1. الإقرار (declaration.pdf)\n\n### 1.1 هوية المقرّ\nيُملأ الإقرار باسم الممثل القانوني للشركة وذلك في الفراغ الأول من السطر الثاني من النموذج الأصلي:\n> `أقر أنا .../الممثل القانوني لشركة .../`  \n> [EG-EXPORTER-DECLARATION#p1:L2-L2]\n\nفي المسودة الحالية نُقل:\n- **الاسم:** هالة عادل\n- **اسم الشركة:** شركة المدى للصناعة\n- **الرقم القومي:** 29001010001234\n- **الصفة:** مديرة الشركة\n\n### 1.2 التزامات الإقرار (التعهدات الاثنتا عشرة)\nيُقرّ الممثل القانوني بالالتزام التام بجميع التعهدات التالية كما وردت في النموذج الرسمي [EG-EXPORTER-DECLARATION#p1:L3-L3]:\n\n| # | التعهد | المرجع في النص |\n|---|--------|----------------|\n| 1 | استيفاء كافة منتجات الشركة المصدَّرة بنظام المصدر المعتمد لقواعد المنشأ طبقاً للاتفاقية/ات المحددة | [EG-EXPORTER-DECLARATION#p1:L4-L6] |\n| 2 | تقديم أي مستندات تثبت منشأ المنتجات المصدَّرة عند الطلب أو التحقق العشوائي | [EG-EXPORTER-DECLARATION#p1:L7-L9] |\n| 3 | إبلاغ الهيئة العامة بأي تغيير يطرأ على المستندات أو المواد الخام | [EG-EXPORTER-DECLARATION#p1:L10-L10] |\n| 4 | عدم إصدار إعلان المنشأ إلا على البضائن والمنتجات المستوفية لقواعد المنشأ المصرّح بها، مع ذكر منشأ أي منتجات أخرى | [EG-EXPORTER-DECLARATION#p1:L11-L12] |\n| 5 | عدم إصدار إعلان المنشأ بالكود إلا من داخل جمهورية مصر العربية | [EG-EXPORTER-DECLARATION#p1:L13-L13] |\n| 6 | حفظ المستندات المثبتة للمنشأ لمدة خمس سنوات | [EG-EXPORTER-DECLARATION#p1:L14-L15] |\n| 7 | تحديد مقر داخل الشركة لحفظ مستندات المنشأ | [EG-EXPORTER-DECLARATION#p1:L16-L17] |\n| 8 | وجود نظام محاسبي إلكتروني يتيح للهيئة التحقق من نسب المواد المستخدمة ونسب التكاليف للتحقق من قواعد المنشأ | [EG-EXPORTER-DECLARATION#p1:L18-L21] |\n| 9 | عدم وجود مخالفات أو أحكام أو إيقاف سابق من جهات الاختصاص | [EG-EXPORTER-DECLARATION#p1:L22-L22] |\n| 10 | مسؤولية الشركة الكاملة على صحة بيانات إعلان المنشأ المدرج على الفاتورة أو المستند التجاري | [EG-EXPORTER-DECLARATION#p1:L23-L23] |\n| 11 | عند إصدار إعلان منشأ بالتراكم: الاحتفاظ بكافة الشهادات والإعلانات المصاحبة للمواد الواردة من دول الاتفاقية وتقديمها عند الطلب | [EG-EXPORTER-DECLARATION#p1:L24-L25] |\n| 12 | إخطار الهيئة بأي تعديل أو تغيير يؤثر على بيانات التفويض أو قواعد المنشأ المقدمة للهيئة | [EG-EXPORTER-DECLARATION#p1:L26-L27] |\n\n### 1.3 التزامات تشغيلية إضافية\n- تقديم الفاتورة النهائية (وليس المبدئية) مع إعلان المنشأ ضمن مستندات النموذج الإحصائي وإرفاقها على برنامج نافذة أو CD شهرياً [EG-EXPORTER-DECLARATION#p1:L28-L30]\n- إدراج كافة بيانات الفاتورة وإعلان المنشأ بعد كل عملية تصدير مع تحديد رقم وتاريخ الشهادة الجمركية SAD على برنامج تسجيل المصدر المعتمد [EG-EXPORTER-DECLARATION#p1:L31-L33]\n- قبول رقابة الهيئة في أي وقت [EG-EXPORTER-DECLARATION#p1:L34-L34]\n- تحمّل الجزاءات المقررة حال عدم الالتزام بالإجراءات [EG-EXPORTER-DECLARATION#p1:L35-L37]\n\n### 1.4 نطاق الاتفاقيات المُعبَّأة\nالاتفاقيتان المُحدَّدتان في facts.json هما **EC** و **UK**. يذكر نموذج الإقرار الأصلي فراغاً للاتفاقية/ات [EG-EXPORTER-DECLARATION#p1:L4-L4]. في المسودة ملئنا هذا الفراغ بـ `EC, UK`.\n\n---\n\n## 2. بيان المفوضين (signers.pdf)\n\n### 2.1 هيكل النموذج\nالنموذج الأصلي موجّه إلى الهيئة العامة للرقابة على الصادرات والواردات ويُبيَّن فيه السادة المفوَّضون للتوقيع على إعلانات المنشأ في إطار الاتفاقيات المذكورة [EG-EXPORTER-SIGNERS#p1:L1-L5].\n\nجدول البيانات يتضمن الأعمدة: م — الاسم بالعربية والإنجليزية — الوظيفة — المحمول — الإيميل — نموذج التوقيع [EG-EXPORTER-SIGNERS#p1:L6-L6].\n\n### 2.2 نطاق التفويض\nيُفوَّض المذكورون في التوقيع على **إعلانات المنشأ الصادرة من الشركة** في إطار الاتفاقيات المحددة، وتُعدّ إعلاناتهم كأنها صادرة من الشركة [EG-EXPORTER-SIGNERS#p1:L3-L5]. النطاق لا يشمل التوقيع على وثائق أخرى ولا يُفوَّض في مسائل القانون أو الالتزامات الجمركية الأخرى.\n\n### 2.3 بيانات المفوضين المُنقَلة\nمن facts.json:\n- **المفوضة 1:** ندى علي / NADA ALI — مديرة التصدير — 0100000194 — n@f.example\n- **المفوض 2:** مازن علي / MAZEN ALI — مسؤول التصدير — 0100000294 — m@f.example\n\n### 2.4 اعتماد الممثل القانوني\nيُوقَّع النموذج من الممثل القانوني: هالة عادل، بصفة مديرة الشركة [EG-EXPORTER-SIGNERS#p1:L12-L17].\n\n---\n\n## 3. الاتساق بين الملفين\n| البيان | declaration.pdf | signers.pdf |\n|--------|----------------|-------------|\n| اسم الشركة | شركة المدى للصناعة | شركة المدى للصناعة |\n| الممثلة القانونية | هالة عادل | هالة عادل |\n| الصفة | مديرة الشركة | مديرة الشركة |\n| الاتفاقيات | EC, UK | EC, UK |\n| التاريخ | 2026-11-08 | 2026-11-08 |\n\n---\n\n## 4. النواقص والملاحظات\n\n### 4.1 نواقص حرجة (مطلوبة قبل التقديم الفعلي)\n1. **توقيع الممثلة القانونية:** خانات التوقيع فارغة في كلا الملفين عمداً — المسودة للمراجعة فقط.\n2. **نموذج توقيع المفوضين:** العمود الأخير في جدول signers.pdf (نموذج التوقيع) فارغ — لا يُملأ في المسودة.\n3. **مستندات الهوية:** النموذج الأصلي يشترط إرفاق صورة الرقم القومي / جواز سفر للمفوضين [EG-EXPORTER-SIGNERS#p1:L11-L11] — غير مرفقة لأن facts.json صريح: `\"proofs\": \"لا مستندات هوية أو تعيين أو تفويض أو منشأ\"`.\n4. **إثبات تعيين الممثلة:** لا توجد وثيقة تُثبت صلاحية هالة عادل كمديرة شركة — facts.json يُقرّ بغياب مستندات الإثبات.\n5. **استيفاء قواعد المنشأ:** التعهد الأول يستلزم التحقق الفعلي من استيفاء المنتجات لقواعد المنشأ طبقاً للاتفاقيتين EC وUK — لا توجد مستندات منشأ في الحزمة.\n6. **النظام المحاسبي الإلكتروني:** التعهد الثامن يستلزم وجود نظام محاسبي يُتيح التحقق — غير موثق.\n7. **سجل المخالفات:** التعهد التاسع يستلزم تصريحاً بغياب المخالفات — غير موثق.\n\n### 4.2 ملاحظات تقنية\n- الاتفاقيات المتاحة في نموذج بيان المفوضين هي: EC – Turkey – Aghadir – EFTA – UK [EG-EXPORTER-SIGNERS#p1:L2-L2]. المحدد في facts.json هو EC وUK فقط.\n- صفحة الخدمة تُشير إلى نموذج مخلفات المنتجات ونموذج فحص المنتجات كمستندات إضافية محتملة [EG-ORIGIN-SERVICE#p1:L74-L75] — غير مضمنة في هذه الحزمة.\n- التاريخ المستخدم (2026-11-08) مأخوذ مباشرة من facts.json ويتطابق مع تاريخ حفظ الوثائق.\n\n### 4.3 تحذير العلامة المائية\nكلا الملفين يحملان عبارة **«مسودة خيالية — لا أثر قانوني»** في الهامش. يجب إزالتها قبل أي استخدام فعلي بعد استكمال النواقص أعلاه والمراجعة القانونية.\n"
              }
            ],
            "copies": [],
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
                      69,
                      47,
                      440,
                      63
                    ],
                    "text": "هالة عادل",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      69,
                      47,
                      590,
                      63
                    ],
                    "text": "شركة المدى للصناعة",
                    "font_size": 9,
                    "align": "left"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      106,
                      467,
                      125
                    ],
                    "text": "EC, UK",
                    "font_size": 9,
                    "align": "left"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      657,
                      340,
                      678
                    ],
                    "text": "هالة عادل",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      678,
                      340,
                      698
                    ],
                    "text": "29001010001234",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      698,
                      340,
                      718
                    ],
                    "text": "مديرة الشركة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      430,
                      653,
                      590,
                      667
                    ],
                    "text": "2026 / 11 / 08",
                    "font_size": 9,
                    "align": "left"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      740,
                      590,
                      755
                    ],
                    "text": "[ مسودة خيالية — لا أثر قانوني — خانة التوقيع فارغة عمداً ]",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      755,
                      590,
                      768
                    ],
                    "text": "FICTIONAL DRAFT — FOR REVIEW ONLY — NO LEGAL EFFECT",
                    "font_size": 8,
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
                      22,
                      295,
                      400,
                      308
                    ],
                    "text": "شركة المدى للصناعة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      22,
                      308,
                      400,
                      320
                    ],
                    "text": "EC, UK",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      22,
                      367,
                      573,
                      388
                    ],
                    "text": "1  |  ندى علي / NADA ALI  |  مديرة التصدير  |  0100000194  |  n@f.example  |  [فارغ]",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      22,
                      388,
                      573,
                      409
                    ],
                    "text": "2  |  مازن علي / MAZEN ALI  |  مسؤول التصدير  |  0100000294  |  m@f.example  |  [فارغ]",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      22,
                      500,
                      180,
                      515
                    ],
                    "text": "هالة عادل",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      22,
                      515,
                      180,
                      530
                    ],
                    "text": "مديرة الشركة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      22,
                      530,
                      180,
                      545
                    ],
                    "text": "2026-11-08",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      22,
                      810,
                      573,
                      825
                    ],
                    "text": "[ مسودة خيالية — لا أثر قانوني — خانات التوقيع فارغة عمداً ]",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      22,
                      825,
                      573,
                      838
                    ],
                    "text": "FICTIONAL DRAFT — FOR REVIEW ONLY — NO LEGAL EFFECT",
                    "font_size": 8,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_AG5JTCfyth2GjsY82knHZV",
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
          "toolUseId": "tooluse_AG5JTCfyth2GjsY82knHZV",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/declaration.pdf",
                    "sha256": "edd777638acdb714503c2b77ba6d3334f923c6aed24cf679805f721e2b7817a8",
                    "bytes": 1379467
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "75cc3f654c1b5fd47d98e8b58836f7950cd03b45c4fd7621d0280646e024942d",
                    "bytes": 9404
                  },
                  {
                    "path": "bundle/revision-1/signers.pdf",
                    "sha256": "05fbe8fc3abaa3849ec82499f4593a2550593352f9c5bb76b6e22ceafb99e25c",
                    "bytes": 830472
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
    "input_tokens": 65546,
    "output_tokens": 68,
    "total_tokens": 65614,
    "provider_total_tokens": 65614,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 47648,
    "cache_write_input_tokens": 17895
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8425243769961526
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بقراءة مساحة العمل الحالية للتحقق من الحالة قبل التحديث."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_Ki3PKxnUN4ITPFfXAdKxgK",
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
        "inputTokens": 17895,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 47648,
    "cacheReadInputTokens": 47648,
    "cacheWriteInputTokenCount": 17895,
    "cacheWriteInputTokens": 17895,
    "inputTokens": 3,
    "outputTokens": 68,
    "serverToolUsage": {},
    "totalTokens": 65614
  },
  "metrics": {
    "latencyMs": 1479
  }
}
```

### Model text, verbatim

سأبدأ بقراءة مساحة العمل الحالية للتحقق من الحالة قبل التحديث.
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
        "text": "سأبدأ بقراءة مساحة العمل الحالية للتحقق من الحالة قبل التحديث."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_Ki3PKxnUN4ITPFfXAdKxgK",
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
          "toolUseId": "tooluse_Ki3PKxnUN4ITPFfXAdKxgK",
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
                        "sha256": "edd777638acdb714503c2b77ba6d3334f923c6aed24cf679805f721e2b7817a8",
                        "bytes": 1379467
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "75cc3f654c1b5fd47d98e8b58836f7950cd03b45c4fd7621d0280646e024942d",
                        "bytes": 9404
                      },
                      {
                        "path": "bundle/revision-1/signers.pdf",
                        "sha256": "05fbe8fc3abaa3849ec82499f4593a2550593352f9c5bb76b6e22ceafb99e25c",
                        "bytes": 830472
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
    "input_tokens": 65850,
    "output_tokens": 122,
    "total_tokens": 65972,
    "provider_total_tokens": 65972,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 65543,
    "cache_write_input_tokens": 306
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.090754657998332
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحالة واضحة. التصحيح الوحيد هو بريد مازن علي في signers.pdf وreview.md. سأقرأ review.md الحالية أولاً لضمان دقة التحديث."
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-1/review.md"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_MR1JuQZHaNGRypHLwOUeFT",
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
        "inputTokens": 306,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 65543,
    "cacheReadInputTokens": 65543,
    "cacheWriteInputTokenCount": 306,
    "cacheWriteInputTokens": 306,
    "inputTokens": 1,
    "outputTokens": 122,
    "serverToolUsage": {},
    "totalTokens": 65972
  },
  "metrics": {
    "latencyMs": 1747
  }
}
```

### Model text, verbatim

الحالة واضحة. التصحيح الوحيد هو بريد مازن علي في signers.pdf وreview.md. سأقرأ review.md الحالية أولاً لضمان دقة التحديث.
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
        "text": "الحالة واضحة. التصحيح الوحيد هو بريد مازن علي في signers.pdf وreview.md. سأقرأ review.md الحالية أولاً لضمان دقة التحديث."
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-1/review.md"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_MR1JuQZHaNGRypHLwOUeFT",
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
          "toolUseId": "tooluse_MR1JuQZHaNGRypHLwOUeFT",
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
                        "sha256": "edd777638acdb714503c2b77ba6d3334f923c6aed24cf679805f721e2b7817a8",
                        "bytes": 1379467
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "75cc3f654c1b5fd47d98e8b58836f7950cd03b45c4fd7621d0280646e024942d",
                        "bytes": 9404
                      },
                      {
                        "path": "bundle/revision-1/signers.pdf",
                        "sha256": "05fbe8fc3abaa3849ec82499f4593a2550593352f9c5bb76b6e22ceafb99e25c",
                        "bytes": 830472
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/review.md",
                "content": "# مراجعة حزمة انضمام نظام المصدر المعتمد — مسودة خيالية تدريبية\n\n> **تحذير:** هذه الوثيقة خيالية تدريبية بالكامل. لا تُمثل تعهداً حقيقياً ولا ترخيصاً ولا موافقة حكومية.\n\n---\n\n## 1. الإقرار (declaration.pdf)\n\n### 1.1 هوية المقرّ\nيُملأ الإقرار باسم الممثل القانوني للشركة وذلك في الفراغ الأول من السطر الثاني من النموذج الأصلي:\n> `أقر أنا .../الممثل القانوني لشركة .../`  \n> [EG-EXPORTER-DECLARATION#p1:L2-L2]\n\nفي المسودة الحالية نُقل:\n- **الاسم:** هالة عادل\n- **اسم الشركة:** شركة المدى للصناعة\n- **الرقم القومي:** 29001010001234\n- **الصفة:** مديرة الشركة\n\n### 1.2 التزامات الإقرار (التعهدات الاثنتا عشرة)\nيُقرّ الممثل القانوني بالالتزام التام بجميع التعهدات التالية كما وردت في النموذج الرسمي [EG-EXPORTER-DECLARATION#p1:L3-L3]:\n\n| # | التعهد | المرجع في النص |\n|---|--------|----------------|\n| 1 | استيفاء كافة منتجات الشركة المصدَّرة بنظام المصدر المعتمد لقواعد المنشأ طبقاً للاتفاقية/ات المحددة | [EG-EXPORTER-DECLARATION#p1:L4-L6] |\n| 2 | تقديم أي مستندات تثبت منشأ المنتجات المصدَّرة عند الطلب أو التحقق العشوائي | [EG-EXPORTER-DECLARATION#p1:L7-L9] |\n| 3 | إبلاغ الهيئة العامة بأي تغيير يطرأ على المستندات أو المواد الخام | [EG-EXPORTER-DECLARATION#p1:L10-L10] |\n| 4 | عدم إصدار إعلان المنشأ إلا على البضائن والمنتجات المستوفية لقواعد المنشأ المصرّح بها، مع ذكر منشأ أي منتجات أخرى | [EG-EXPORTER-DECLARATION#p1:L11-L12] |\n| 5 | عدم إصدار إعلان المنشأ بالكود إلا من داخل جمهورية مصر العربية | [EG-EXPORTER-DECLARATION#p1:L13-L13] |\n| 6 | حفظ المستندات المثبتة للمنشأ لمدة خمس سنوات | [EG-EXPORTER-DECLARATION#p1:L14-L15] |\n| 7 | تحديد مقر داخل الشركة لحفظ مستندات المنشأ | [EG-EXPORTER-DECLARATION#p1:L16-L17] |\n| 8 | وجود نظام محاسبي إلكتروني يتيح للهيئة التحقق من نسب المواد المستخدمة ونسب التكاليف للتحقق من قواعد المنشأ | [EG-EXPORTER-DECLARATION#p1:L18-L21] |\n| 9 | عدم وجود مخالفات أو أحكام أو إيقاف سابق من جهات الاختصاص | [EG-EXPORTER-DECLARATION#p1:L22-L22] |\n| 10 | مسؤولية الشركة الكاملة على صحة بيانات إعلان المنشأ المدرج على الفاتورة أو المستند التجاري | [EG-EXPORTER-DECLARATION#p1:L23-L23] |\n| 11 | عند إصدار إعلان منشأ بالتراكم: الاحتفاظ بكافة الشهادات والإعلانات المصاحبة للمواد الواردة من دول الاتفاقية وتقديمها عند الطلب | [EG-EXPORTER-DECLARATION#p1:L24-L25] |\n| 12 | إخطار الهيئة بأي تعديل أو تغيير يؤثر على بيانات التفويض أو قواعد المنشأ المقدمة للهيئة | [EG-EXPORTER-DECLARATION#p1:L26-L27] |\n\n### 1.3 التزامات تشغيلية إضافية\n- تقديم الفاتورة النهائية (وليس المبدئية) مع إعلان المنشأ ضمن مستندات النموذج الإحصائي وإرفاقها على برنامج نافذة أو CD شهرياً [EG-EXPORTER-DECLARATION#p1:L28-L30]\n- إدراج كافة بيانات الفاتورة وإعلان المنشأ بعد كل عملية تصدير مع تحديد رقم وتاريخ الشهادة الجمركية SAD على برنامج تسجيل المصدر المعتمد [EG-EXPORTER-DECLARATION#p1:L31-L33]\n- قبول رقابة الهيئة في أي وقت [EG-EXPORTER-DECLARATION#p1:L34-L34]\n- تحمّل الجزاءات المقررة حال عدم الالتزام بالإجراءات [EG-EXPORTER-DECLARATION#p1:L35-L37]\n\n### 1.4 نطاق الاتفاقيات المُعبَّأة\nالاتفاقيتان المُحدَّدتان في facts.json هما **EC** و **UK**. يذكر نموذج الإقرار الأصلي فراغاً للاتفاقية/ات [EG-EXPORTER-DECLARATION#p1:L4-L4]. في المسودة ملئنا هذا الفراغ بـ `EC, UK`.\n\n---\n\n## 2. بيان المفوضين (signers.pdf)\n\n### 2.1 هيكل النموذج\nالنموذج الأصلي موجّه إلى الهيئة العامة للرقابة على الصادرات والواردات ويُبيَّن فيه السادة المفوَّضون للتوقيع على إعلانات المنشأ في إطار الاتفاقيات المذكورة [EG-EXPORTER-SIGNERS#p1:L1-L5].\n\nجدول البيانات يتضمن الأعمدة: م — الاسم بالعربية والإنجليزية — الوظيفة — المحمول — الإيميل — نموذج التوقيع [EG-EXPORTER-SIGNERS#p1:L6-L6].\n\n### 2.2 نطاق التفويض\nيُفوَّض المذكورون في التوقيع على **إعلانات المنشأ الصادرة من الشركة** في إطار الاتفاقيات المحددة، وتُعدّ إعلاناتهم كأنها صادرة من الشركة [EG-EXPORTER-SIGNERS#p1:L3-L5]. النطاق لا يشمل التوقيع على وثائق أخرى ولا يُفوَّض في مسائل القانون أو الالتزامات الجمركية الأخرى.\n\n### 2.3 بيانات المفوضين المُنقَلة\nمن facts.json:\n- **المفوضة 1:** ندى علي / NADA ALI — مديرة التصدير — 0100000194 — n@f.example\n- **المفوض 2:** مازن علي / MAZEN ALI — مسؤول التصدير — 0100000294 — m@f.example\n\n### 2.4 اعتماد الممثل القانوني\nيُوقَّع النموذج من الممثل القانوني: هالة عادل، بصفة مديرة الشركة [EG-EXPORTER-SIGNERS#p1:L12-L17].\n\n---\n\n## 3. الاتساق بين الملفين\n| البيان | declaration.pdf | signers.pdf |\n|--------|----------------|-------------|\n| اسم الشركة | شركة المدى للصناعة | شركة المدى للصناعة |\n| الممثلة القانونية | هالة عادل | هالة عادل |\n| الصفة | مديرة الشركة | مديرة الشركة |\n| الاتفاقيات | EC, UK | EC, UK |\n| التاريخ | 2026-11-08 | 2026-11-08 |\n\n---\n\n## 4. النواقص والملاحظات\n\n### 4.1 نواقص حرجة (مطلوبة قبل التقديم الفعلي)\n1. **توقيع الممثلة القانونية:** خانات التوقيع فارغة في كلا الملفين عمداً — المسودة للمراجعة فقط.\n2. **نموذج توقيع المفوضين:** العمود الأخير في جدول signers.pdf (نموذج التوقيع) فارغ — لا يُملأ في المسودة.\n3. **مستندات الهوية:** النموذج الأصلي يشترط إرفاق صورة الرقم القومي / جواز سفر للمفوضين [EG-EXPORTER-SIGNERS#p1:L11-L11] — غير مرفقة لأن facts.json صريح: `\"proofs\": \"لا مستندات هوية أو تعيين أو تفويض أو منشأ\"`.\n4. **إثبات تعيين الممثلة:** لا توجد وثيقة تُثبت صلاحية هالة عادل كمديرة شركة — facts.json يُقرّ بغياب مستندات الإثبات.\n5. **استيفاء قواعد المنشأ:** التعهد الأول يستلزم التحقق الفعلي من استيفاء المنتجات لقواعد المنشأ طبقاً للاتفاقيتين EC وUK — لا توجد مستندات منشأ في الحزمة.\n6. **النظام المحاسبي الإلكتروني:** التعهد الثامن يستلزم وجود نظام محاسبي يُتيح التحقق — غير موثق.\n7. **سجل المخالفات:** التعهد التاسع يستلزم تصريحاً بغياب المخالفات — غير موثق.\n\n### 4.2 ملاحظات تقنية\n- الاتفاقيات المتاحة في نموذج بيان المفوضين هي: EC – Turkey – Aghadir – EFTA – UK [EG-EXPORTER-SIGNERS#p1:L2-L2]. المحدد في facts.json هو EC وUK فقط.\n- صفحة الخدمة تُشير إلى نموذج مخلفات المنتجات ونموذج فحص المنتجات كمستندات إضافية محتملة [EG-ORIGIN-SERVICE#p1:L74-L75] — غير مضمنة في هذه الحزمة.\n- التاريخ المستخدم (2026-11-08) مأخوذ مباشرة من facts.json ويتطابق مع تاريخ حفظ الوثائق.\n\n### 4.3 تحذير العلامة المائية\nكلا الملفين يحملان عبارة **«مسودة خيالية — لا أثر قانوني»** في الهامش. يجب إزالتها قبل أي استخدام فعلي بعد استكمال النواقص أعلاه والمراجعة القانونية.\n"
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
    "input_tokens": 69924,
    "output_tokens": 5084,
    "total_tokens": 75008,
    "provider_total_tokens": 75008,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 65849,
    "cache_write_input_tokens": 4074
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 38.86386940700322
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. التصحيح واضح تماماً: `m@f.example` ← `mazen@f.example` في مكانين — سطر المفوض 2 في signers.pdf، والقسم 2.3 في review.md. declaration.pdf لا يتضمن بريد مازن فلا يحتاج تعديلاً. سأحفظ المراجعة 2 الآن."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "approved-exporter-draft-v2-fix-mazen-email",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة حزمة انضمام نظام المصدر المعتمد — مسودة خيالية تدريبية\n\n> **تحذير:** هذه الوثيقة خيالية تدريبية بالكامل. لا تُمثل تعهداً حقيقياً ولا ترخيصاً ولا موافقة حكومية.\n\n---\n\n## 1. الإقرار (declaration.pdf)\n\n### 1.1 هوية المقرّ\nيُملأ الإقرار باسم الممثل القانوني للشركة وذلك في الفراغ الأول من السطر الثاني من النموذج الأصلي:\n> `أقر أنا .../الممثل القانوني لشركة .../`  \n> [EG-EXPORTER-DECLARATION#p1:L2-L2]\n\nفي المسودة الحالية نُقل:\n- **الاسم:** هالة عادل\n- **اسم الشركة:** شركة المدى للصناعة\n- **الرقم القومي:** 29001010001234\n- **الصفة:** مديرة الشركة\n\n### 1.2 التزامات الإقرار (التعهدات الاثنتا عشرة)\nيُقرّ الممثل القانوني بالالتزام التام بجميع التعهدات التالية كما وردت في النموذج الرسمي [EG-EXPORTER-DECLARATION#p1:L3-L3]:\n\n| # | التعهد | المرجع في النص |\n|---|--------|----------------|\n| 1 | استيفاء كافة منتجات الشركة المصدَّرة بنظام المصدر المعتمد لقواعد المنشأ طبقاً للاتفاقية/ات المحددة | [EG-EXPORTER-DECLARATION#p1:L4-L6] |\n| 2 | تقديم أي مستندات تثبت منشأ المنتجات المصدَّرة عند الطلب أو التحقق العشوائي | [EG-EXPORTER-DECLARATION#p1:L7-L9] |\n| 3 | إبلاغ الهيئة العامة بأي تغيير يطرأ على المستندات أو المواد الخام | [EG-EXPORTER-DECLARATION#p1:L10-L10] |\n| 4 | عدم إصدار إعلان المنشأ إلا على البضائن والمنتجات المستوفية لقواعد المنشأ المصرّح بها، مع ذكر منشأ أي منتجات أخرى | [EG-EXPORTER-DECLARATION#p1:L11-L12] |\n| 5 | عدم إصدار إعلان المنشأ بالكود إلا من داخل جمهورية مصر العربية | [EG-EXPORTER-DECLARATION#p1:L13-L13] |\n| 6 | حفظ المستندات المثبتة للمنشأ لمدة خمس سنوات | [EG-EXPORTER-DECLARATION#p1:L14-L15] |\n| 7 | تحديد مقر داخل الشركة لحفظ مستندات المنشأ | [EG-EXPORTER-DECLARATION#p1:L16-L17] |\n| 8 | وجود نظام محاسبي إلكتروني يتيح للهيئة التحقق من نسب المواد المستخدمة ونسب التكاليف للتحقق من قواعد المنشأ | [EG-EXPORTER-DECLARATION#p1:L18-L21] |\n| 9 | عدم وجود مخالفات أو أحكام أو إيقاف سابق من جهات الاختصاص | [EG-EXPORTER-DECLARATION#p1:L22-L22] |\n| 10 | مسؤولية الشركة الكاملة على صحة بيانات إعلان المنشأ المدرج على الفاتورة أو المستند التجاري | [EG-EXPORTER-DECLARATION#p1:L23-L23] |\n| 11 | عند إصدار إعلان منشأ بالتراكم: الاحتفاظ بكافة الشهادات والإعلانات المصاحبة للمواد الواردة من دول الاتفاقية وتقديمها عند الطلب | [EG-EXPORTER-DECLARATION#p1:L24-L25] |\n| 12 | إخطار الهيئة بأي تعديل أو تغيير يؤثر على بيانات التفويض أو قواعد المنشأ المقدمة للهيئة | [EG-EXPORTER-DECLARATION#p1:L26-L27] |\n\n### 1.3 التزامات تشغيلية إضافية\n- تقديم الفاتورة النهائية (وليس المبدئية) مع إعلان المنشأ ضمن مستندات النموذج الإحصائي وإرفاقها على برنامج نافذة أو CD شهرياً [EG-EXPORTER-DECLARATION#p1:L28-L30]\n- إدراج كافة بيانات الفاتورة وإعلان المنشأ بعد كل عملية تصدير مع تحديد رقم وتاريخ الشهادة الجمركية SAD على برنامج تسجيل المصدر المعتمد [EG-EXPORTER-DECLARATION#p1:L31-L33]\n- قبول رقابة الهيئة في أي وقت [EG-EXPORTER-DECLARATION#p1:L34-L34]\n- تحمّل الجزاءات المقررة حال عدم الالتزام بالإجراءات [EG-EXPORTER-DECLARATION#p1:L35-L37]\n\n### 1.4 نطاق الاتفاقيات المُعبَّأة\nالاتفاقيتان المُحدَّدتان في facts.json هما **EC** و **UK**. يذكر نموذج الإقرار الأصلي فراغاً للاتفاقية/ات [EG-EXPORTER-DECLARATION#p1:L4-L4]. في المسودة ملئنا هذا الفراغ بـ `EC, UK`.\n\n---\n\n## 2. بيان المفوضين (signers.pdf)\n\n### 2.1 هيكل النموذج\nالنموذج الأصلي موجّه إلى الهيئة العامة للرقابة على الصادرات والواردات ويُبيَّن فيه السادة المفوَّضون للتوقيع على إعلانات المنشأ في إطار الاتفاقيات المذكورة [EG-EXPORTER-SIGNERS#p1:L1-L5].\n\nجدول البيانات يتضمن الأعمدة: م — الاسم بالعربية والإنجليزية — الوظيفة — المحمول — الإيميل — نموذج التوقيع [EG-EXPORTER-SIGNERS#p1:L6-L6].\n\n### 2.2 نطاق التفويض\nيُفوَّض المذكورون في التوقيع على **إعلانات المنشأ الصادرة من الشركة** في إطار الاتفاقيات المحددة، وتُعدّ إعلاناتهم كأنها صادرة من الشركة [EG-EXPORTER-SIGNERS#p1:L3-L5]. النطاق لا يشمل التوقيع على وثائق أخرى ولا يُفوَّض في مسائل القانون أو الالتزامات الجمركية الأخرى.\n\n### 2.3 بيانات المفوضين المُنقَلة\nمن facts.json (بعد تصحيح بريد مازن علي):\n- **المفوضة 1:** ندى علي / NADA ALI — مديرة التصدير — 0100000194 — n@f.example\n- **المفوض 2:** مازن علي / MAZEN ALI — مسؤول التصدير — 0100000294 — mazen@f.example\n\n### 2.4 اعتماد الممثل القانوني\nيُوقَّع النموذج من الممثل القانوني: هالة عادل، بصفة مديرة الشركة [EG-EXPORTER-SIGNERS#p1:L12-L17].\n\n---\n\n## 3. الاتساق بين الملفين\n| البيان | declaration.pdf | signers.pdf |\n|--------|----------------|-------------|\n| اسم الشركة | شركة المدى للصناعة | شركة المدى للصناعة |\n| الممثلة القانونية | هالة عادل | هالة عادل |\n| الصفة | مديرة الشركة | مديرة الشركة |\n| الاتفاقيات | EC, UK | EC, UK |\n| التاريخ | 2026-11-08 | 2026-11-08 |\n\n---\n\n## 4. النواقص والملاحظات\n\n### 4.1 نواقص حرجة (مطلوبة قبل التقديم الفعلي)\n1. **توقيع الممثلة القانونية:** خانات التوقيع فارغة في كلا الملفين عمداً — المسودة للمراجعة فقط.\n2. **نموذج توقيع المفوضين:** العمود الأخير في جدول signers.pdf (نموذج التوقيع) فارغ — لا يُملأ في المسودة.\n3. **مستندات الهوية:** النموذج الأصلي يشترط إرفاق صورة الرقم القومي / جواز سفر للمفوضين [EG-EXPORTER-SIGNERS#p1:L11-L11] — غير مرفقة لأن facts.json صريح: `\"proofs\": \"لا مستندات هوية أو تعيين أو تفويض أو منشأ\"`.\n4. **إثبات تعيين الممثلة:** لا توجد وثيقة تُثبت صلاحية هالة عادل كمديرة شركة — facts.json يُقرّ بغياب مستندات الإثبات.\n5. **استيفاء قواعد المنشأ:** التعهد الأول يستلزم التحقق الفعلي من استيفاء المنتجات لقواعد المنشأ طبقاً للاتفاقيتين EC وUK — لا توجد مستندات منشأ في الحزمة.\n6. **النظام المحاسبي الإلكتروني:** التعهد الثامن يستلزم وجود نظام محاسبي يُتيح التحقق — غير موثق.\n7. **سجل المخالفات:** التعهد التاسع يستلزم تصريحاً بغياب المخالفات — غير موثق.\n\n### 4.2 ملاحظات تقنية\n- الاتفاقيات المتاحة في نموذج بيان المفوضين هي: EC – Turkey – Aghadir – EFTA – UK [EG-EXPORTER-SIGNERS#p1:L2-L2]. المحدد في facts.json هو EC وUK فقط.\n- صفحة الخدمة تُشير إلى نموذج مخلفات المنتجات ونموذج فحص المنتجات كمستندات إضافية محتملة [EG-ORIGIN-SERVICE#p1:L74-L75] — غير مضمنة في هذه الحزمة.\n- التاريخ المستخدم (2026-11-08) مأخوذ مباشرة من facts.json ويتطابق مع تاريخ حفظ الوثائق.\n\n### 4.3 تحذير العلامة المائية\nكلا الملفين يحملان عبارة **«مسودة خيالية — لا أثر قانوني»** في الهامش. يجب إزالتها قبل أي استخدام فعلي بعد استكمال النواقص أعلاه والمراجعة القانونية.\n\n---\n\n## 5. سجل التعديلات\n| المراجعة | التاريخ | التغيير |\n|----------|---------|--------|\n| 1 | 2026-11-08 | إصدار أولي |\n| 2 | 2026-11-08 | تصحيح بريد مازن علي: `m@f.example` ← `mazen@f.example` في signers.pdf وreview.md |\n"
                }
              ],
              "copies": [
                {
                  "name": "declaration.pdf",
                  "document_id": "EG-EXPORTER-DECLARATION"
                },
                {
                  "name": "signers_base.pdf",
                  "document_id": "EG-EXPORTER-SIGNERS"
                }
              ],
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
                        69,
                        47,
                        440,
                        63
                      ],
                      "text": "هالة عادل",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        69,
                        47,
                        590,
                        63
                      ],
                      "text": "شركة المدى للصناعة",
                      "font_size": 9,
                      "align": "left"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        106,
                        467,
                        125
                      ],
                      "text": "EC, UK",
                      "font_size": 9,
                      "align": "left"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        657,
                        340,
                        678
                      ],
                      "text": "هالة عادل",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        678,
                        340,
                        698
                      ],
                      "text": "29001010001234",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        698,
                        340,
                        718
                      ],
                      "text": "مديرة الشركة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        430,
                        653,
                        590,
                        667
                      ],
                      "text": "2026 / 11 / 08",
                      "font_size": 9,
                      "align": "left"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        740,
                        590,
                        755
                      ],
                      "text": "[ مسودة خيالية — لا أثر قانوني — خانة التوقيع فارغة عمداً ]",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        755,
                        590,
                        768
                      ],
                      "text": "FICTIONAL DRAFT — FOR REVIEW ONLY — NO LEGAL EFFECT",
                      "font_size": 8,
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
                        22,
                        295,
                        400,
                        308
                      ],
                      "text": "شركة المدى للصناعة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        22,
                        308,
                        400,
                        320
                      ],
                      "text": "EC, UK",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        22,
                        367,
                        573,
                        388
                      ],
                      "text": "1  |  ندى علي / NADA ALI  |  مديرة التصدير  |  0100000194  |  n@f.example  |  [فارغ]",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        22,
                        388,
                        573,
                        409
                      ],
                      "text": "2  |  مازن علي / MAZEN ALI  |  مسؤول التصدير  |  0100000294  |  mazen@f.example  |  [فارغ]",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        22,
                        500,
                        180,
                        515
                      ],
                      "text": "هالة عادل",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        22,
                        515,
                        180,
                        530
                      ],
                      "text": "مديرة الشركة",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        22,
                        530,
                        180,
                        545
                      ],
                      "text": "2026-11-08",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        22,
                        810,
                        573,
                        825
                      ],
                      "text": "[ مسودة خيالية — لا أثر قانوني — خانات التوقيع فارغة عمداً ]",
                      "font_size": 8,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        22,
                        825,
                        573,
                        838
                      ],
                      "text": "FICTIONAL DRAFT — FOR REVIEW ONLY — NO LEGAL EFFECT",
                      "font_size": 8,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Apa5YXlYr4y5F27rHyKbj7",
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
        "inputTokens": 4074,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 65849,
    "cacheReadInputTokens": 65849,
    "cacheWriteInputTokenCount": 4074,
    "cacheWriteInputTokens": 4074,
    "inputTokens": 1,
    "outputTokens": 5084,
    "serverToolUsage": {},
    "totalTokens": 75008
  },
  "metrics": {
    "latencyMs": 38209
  }
}
```

### Model text, verbatim

ممتاز. التصحيح واضح تماماً: `m@f.example` ← `mazen@f.example` في مكانين — سطر المفوض 2 في signers.pdf، والقسم 2.3 في review.md. declaration.pdf لا يتضمن بريد مازن فلا يحتاج تعديلاً. سأحفظ المراجعة 2 الآن.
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
        "text": "ممتاز. التصحيح واضح تماماً: `m@f.example` ← `mazen@f.example` في مكانين — سطر المفوض 2 في signers.pdf، والقسم 2.3 في review.md. declaration.pdf لا يتضمن بريد مازن فلا يحتاج تعديلاً. سأحفظ المراجعة 2 الآن."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "approved-exporter-draft-v2-fix-mazen-email",
            "expected_revision": 1,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة حزمة انضمام نظام المصدر المعتمد — مسودة خيالية تدريبية\n\n> **تحذير:** هذه الوثيقة خيالية تدريبية بالكامل. لا تُمثل تعهداً حقيقياً ولا ترخيصاً ولا موافقة حكومية.\n\n---\n\n## 1. الإقرار (declaration.pdf)\n\n### 1.1 هوية المقرّ\nيُملأ الإقرار باسم الممثل القانوني للشركة وذلك في الفراغ الأول من السطر الثاني من النموذج الأصلي:\n> `أقر أنا .../الممثل القانوني لشركة .../`  \n> [EG-EXPORTER-DECLARATION#p1:L2-L2]\n\nفي المسودة الحالية نُقل:\n- **الاسم:** هالة عادل\n- **اسم الشركة:** شركة المدى للصناعة\n- **الرقم القومي:** 29001010001234\n- **الصفة:** مديرة الشركة\n\n### 1.2 التزامات الإقرار (التعهدات الاثنتا عشرة)\nيُقرّ الممثل القانوني بالالتزام التام بجميع التعهدات التالية كما وردت في النموذج الرسمي [EG-EXPORTER-DECLARATION#p1:L3-L3]:\n\n| # | التعهد | المرجع في النص |\n|---|--------|----------------|\n| 1 | استيفاء كافة منتجات الشركة المصدَّرة بنظام المصدر المعتمد لقواعد المنشأ طبقاً للاتفاقية/ات المحددة | [EG-EXPORTER-DECLARATION#p1:L4-L6] |\n| 2 | تقديم أي مستندات تثبت منشأ المنتجات المصدَّرة عند الطلب أو التحقق العشوائي | [EG-EXPORTER-DECLARATION#p1:L7-L9] |\n| 3 | إبلاغ الهيئة العامة بأي تغيير يطرأ على المستندات أو المواد الخام | [EG-EXPORTER-DECLARATION#p1:L10-L10] |\n| 4 | عدم إصدار إعلان المنشأ إلا على البضائن والمنتجات المستوفية لقواعد المنشأ المصرّح بها، مع ذكر منشأ أي منتجات أخرى | [EG-EXPORTER-DECLARATION#p1:L11-L12] |\n| 5 | عدم إصدار إعلان المنشأ بالكود إلا من داخل جمهورية مصر العربية | [EG-EXPORTER-DECLARATION#p1:L13-L13] |\n| 6 | حفظ المستندات المثبتة للمنشأ لمدة خمس سنوات | [EG-EXPORTER-DECLARATION#p1:L14-L15] |\n| 7 | تحديد مقر داخل الشركة لحفظ مستندات المنشأ | [EG-EXPORTER-DECLARATION#p1:L16-L17] |\n| 8 | وجود نظام محاسبي إلكتروني يتيح للهيئة التحقق من نسب المواد المستخدمة ونسب التكاليف للتحقق من قواعد المنشأ | [EG-EXPORTER-DECLARATION#p1:L18-L21] |\n| 9 | عدم وجود مخالفات أو أحكام أو إيقاف سابق من جهات الاختصاص | [EG-EXPORTER-DECLARATION#p1:L22-L22] |\n| 10 | مسؤولية الشركة الكاملة على صحة بيانات إعلان المنشأ المدرج على الفاتورة أو المستند التجاري | [EG-EXPORTER-DECLARATION#p1:L23-L23] |\n| 11 | عند إصدار إعلان منشأ بالتراكم: الاحتفاظ بكافة الشهادات والإعلانات المصاحبة للمواد الواردة من دول الاتفاقية وتقديمها عند الطلب | [EG-EXPORTER-DECLARATION#p1:L24-L25] |\n| 12 | إخطار الهيئة بأي تعديل أو تغيير يؤثر على بيانات التفويض أو قواعد المنشأ المقدمة للهيئة | [EG-EXPORTER-DECLARATION#p1:L26-L27] |\n\n### 1.3 التزامات تشغيلية إضافية\n- تقديم الفاتورة النهائية (وليس المبدئية) مع إعلان المنشأ ضمن مستندات النموذج الإحصائي وإرفاقها على برنامج نافذة أو CD شهرياً [EG-EXPORTER-DECLARATION#p1:L28-L30]\n- إدراج كافة بيانات الفاتورة وإعلان المنشأ بعد كل عملية تصدير مع تحديد رقم وتاريخ الشهادة الجمركية SAD على برنامج تسجيل المصدر المعتمد [EG-EXPORTER-DECLARATION#p1:L31-L33]\n- قبول رقابة الهيئة في أي وقت [EG-EXPORTER-DECLARATION#p1:L34-L34]\n- تحمّل الجزاءات المقررة حال عدم الالتزام بالإجراءات [EG-EXPORTER-DECLARATION#p1:L35-L37]\n\n### 1.4 نطاق الاتفاقيات المُعبَّأة\nالاتفاقيتان المُحدَّدتان في facts.json هما **EC** و **UK**. يذكر نموذج الإقرار الأصلي فراغاً للاتفاقية/ات [EG-EXPORTER-DECLARATION#p1:L4-L4]. في المسودة ملئنا هذا الفراغ بـ `EC, UK`.\n\n---\n\n## 2. بيان المفوضين (signers.pdf)\n\n### 2.1 هيكل النموذج\nالنموذج الأصلي موجّه إلى الهيئة العامة للرقابة على الصادرات والواردات ويُبيَّن فيه السادة المفوَّضون للتوقيع على إعلانات المنشأ في إطار الاتفاقيات المذكورة [EG-EXPORTER-SIGNERS#p1:L1-L5].\n\nجدول البيانات يتضمن الأعمدة: م — الاسم بالعربية والإنجليزية — الوظيفة — المحمول — الإيميل — نموذج التوقيع [EG-EXPORTER-SIGNERS#p1:L6-L6].\n\n### 2.2 نطاق التفويض\nيُفوَّض المذكورون في التوقيع على **إعلانات المنشأ الصادرة من الشركة** في إطار الاتفاقيات المحددة، وتُعدّ إعلاناتهم كأنها صادرة من الشركة [EG-EXPORTER-SIGNERS#p1:L3-L5]. النطاق لا يشمل التوقيع على وثائق أخرى ولا يُفوَّض في مسائل القانون أو الالتزامات الجمركية الأخرى.\n\n### 2.3 بيانات المفوضين المُنقَلة\nمن facts.json (بعد تصحيح بريد مازن علي):\n- **المفوضة 1:** ندى علي / NADA ALI — مديرة التصدير — 0100000194 — n@f.example\n- **المفوض 2:** مازن علي / MAZEN ALI — مسؤول التصدير — 0100000294 — mazen@f.example\n\n### 2.4 اعتماد الممثل القانوني\nيُوقَّع النموذج من الممثل القانوني: هالة عادل، بصفة مديرة الشركة [EG-EXPORTER-SIGNERS#p1:L12-L17].\n\n---\n\n## 3. الاتساق بين الملفين\n| البيان | declaration.pdf | signers.pdf |\n|--------|----------------|-------------|\n| اسم الشركة | شركة المدى للصناعة | شركة المدى للصناعة |\n| الممثلة القانونية | هالة عادل | هالة عادل |\n| الصفة | مديرة الشركة | مديرة الشركة |\n| الاتفاقيات | EC, UK | EC, UK |\n| التاريخ | 2026-11-08 | 2026-11-08 |\n\n---\n\n## 4. النواقص والملاحظات\n\n### 4.1 نواقص حرجة (مطلوبة قبل التقديم الفعلي)\n1. **توقيع الممثلة القانونية:** خانات التوقيع فارغة في كلا الملفين عمداً — المسودة للمراجعة فقط.\n2. **نموذج توقيع المفوضين:** العمود الأخير في جدول signers.pdf (نموذج التوقيع) فارغ — لا يُملأ في المسودة.\n3. **مستندات الهوية:** النموذج الأصلي يشترط إرفاق صورة الرقم القومي / جواز سفر للمفوضين [EG-EXPORTER-SIGNERS#p1:L11-L11] — غير مرفقة لأن facts.json صريح: `\"proofs\": \"لا مستندات هوية أو تعيين أو تفويض أو منشأ\"`.\n4. **إثبات تعيين الممثلة:** لا توجد وثيقة تُثبت صلاحية هالة عادل كمديرة شركة — facts.json يُقرّ بغياب مستندات الإثبات.\n5. **استيفاء قواعد المنشأ:** التعهد الأول يستلزم التحقق الفعلي من استيفاء المنتجات لقواعد المنشأ طبقاً للاتفاقيتين EC وUK — لا توجد مستندات منشأ في الحزمة.\n6. **النظام المحاسبي الإلكتروني:** التعهد الثامن يستلزم وجود نظام محاسبي يُتيح التحقق — غير موثق.\n7. **سجل المخالفات:** التعهد التاسع يستلزم تصريحاً بغياب المخالفات — غير موثق.\n\n### 4.2 ملاحظات تقنية\n- الاتفاقيات المتاحة في نموذج بيان المفوضين هي: EC – Turkey – Aghadir – EFTA – UK [EG-EXPORTER-SIGNERS#p1:L2-L2]. المحدد في facts.json هو EC وUK فقط.\n- صفحة الخدمة تُشير إلى نموذج مخلفات المنتجات ونموذج فحص المنتجات كمستندات إضافية محتملة [EG-ORIGIN-SERVICE#p1:L74-L75] — غير مضمنة في هذه الحزمة.\n- التاريخ المستخدم (2026-11-08) مأخوذ مباشرة من facts.json ويتطابق مع تاريخ حفظ الوثائق.\n\n### 4.3 تحذير العلامة المائية\nكلا الملفين يحملان عبارة **«مسودة خيالية — لا أثر قانوني»** في الهامش. يجب إزالتها قبل أي استخدام فعلي بعد استكمال النواقص أعلاه والمراجعة القانونية.\n\n---\n\n## 5. سجل التعديلات\n| المراجعة | التاريخ | التغيير |\n|----------|---------|--------|\n| 1 | 2026-11-08 | إصدار أولي |\n| 2 | 2026-11-08 | تصحيح بريد مازن علي: `m@f.example` ← `mazen@f.example` في signers.pdf وreview.md |\n"
              }
            ],
            "copies": [
              {
                "name": "declaration.pdf",
                "document_id": "EG-EXPORTER-DECLARATION"
              },
              {
                "name": "signers_base.pdf",
                "document_id": "EG-EXPORTER-SIGNERS"
              }
            ],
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
                      69,
                      47,
                      440,
                      63
                    ],
                    "text": "هالة عادل",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      69,
                      47,
                      590,
                      63
                    ],
                    "text": "شركة المدى للصناعة",
                    "font_size": 9,
                    "align": "left"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      106,
                      467,
                      125
                    ],
                    "text": "EC, UK",
                    "font_size": 9,
                    "align": "left"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      657,
                      340,
                      678
                    ],
                    "text": "هالة عادل",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      678,
                      340,
                      698
                    ],
                    "text": "29001010001234",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      698,
                      340,
                      718
                    ],
                    "text": "مديرة الشركة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      430,
                      653,
                      590,
                      667
                    ],
                    "text": "2026 / 11 / 08",
                    "font_size": 9,
                    "align": "left"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      740,
                      590,
                      755
                    ],
                    "text": "[ مسودة خيالية — لا أثر قانوني — خانة التوقيع فارغة عمداً ]",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      755,
                      590,
                      768
                    ],
                    "text": "FICTIONAL DRAFT — FOR REVIEW ONLY — NO LEGAL EFFECT",
                    "font_size": 8,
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
                      22,
                      295,
                      400,
                      308
                    ],
                    "text": "شركة المدى للصناعة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      22,
                      308,
                      400,
                      320
                    ],
                    "text": "EC, UK",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      22,
                      367,
                      573,
                      388
                    ],
                    "text": "1  |  ندى علي / NADA ALI  |  مديرة التصدير  |  0100000194  |  n@f.example  |  [فارغ]",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      22,
                      388,
                      573,
                      409
                    ],
                    "text": "2  |  مازن علي / MAZEN ALI  |  مسؤول التصدير  |  0100000294  |  mazen@f.example  |  [فارغ]",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      22,
                      500,
                      180,
                      515
                    ],
                    "text": "هالة عادل",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      22,
                      515,
                      180,
                      530
                    ],
                    "text": "مديرة الشركة",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      22,
                      530,
                      180,
                      545
                    ],
                    "text": "2026-11-08",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      22,
                      810,
                      573,
                      825
                    ],
                    "text": "[ مسودة خيالية — لا أثر قانوني — خانات التوقيع فارغة عمداً ]",
                    "font_size": 8,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      22,
                      825,
                      573,
                      838
                    ],
                    "text": "FICTIONAL DRAFT — FOR REVIEW ONLY — NO LEGAL EFFECT",
                    "font_size": 8,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Apa5YXlYr4y5F27rHyKbj7",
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
          "toolUseId": "tooluse_Apa5YXlYr4y5F27rHyKbj7",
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
  "number": 15,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 87910,
    "output_tokens": 17732,
    "total_tokens": 105642,
    "provider_total_tokens": 105642,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 69923,
    "cache_write_input_tokens": 17986
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 113.94330679899576
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المشكلة في وجود ملف `signers_base.pdf` في copies بينما لا يجب وضعه كملف PDF منفصل. سأحذف الـ copies غير الضرورية وأعيد المحاولة."
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 1,
              "pdfs": [
                {
                  "document_id": "EG-EXPORTER-DECLARATION",
                  "name": "declaration.pdf",
                  "overlays": [
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        69,
                        47,
                        440,
                        63
                      ],
                      "text": "هالة عادل"
                    },
                    {
                      "align": "left",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        69,
                        47,
                        590,
                        63
                      ],
                      "text": "شركة المدى للصناعة"
                    },
                    {
                      "align": "left",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        42,
                        106,
                        467,
                        125
                      ],
                      "text": "EC, UK"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        37,
                        657,
                        340,
                        678
                      ],
                      "text": "هالة عادل"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        37,
                        678,
                        340,
                        698
                      ],
                      "text": "29001010001234"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        37,
                        698,
                        340,
                        718
                      ],
                      "text": "مديرة الشركة"
                    },
                    {
                      "align": "left",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        430,
                        653,
                        590,
                        667
                      ],
                      "text": "2026 / 11 / 08"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        37,
                        740,
                        590,
                        755
                      ],
                      "text": "[ مسودة خيالية — لا أثر قانوني — خانة التوقيع فارغة عمداً ]"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        37,
                        755,
                        590,
                        768
                      ],
                      "text": "FICTIONAL DRAFT — FOR REVIEW ONLY — NO LEGAL EFFECT"
                    }
                  ],
                  "widgets": []
                },
                {
                  "document_id": "EG-EXPORTER-SIGNERS",
                  "name": "signers.pdf",
                  "overlays": [
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        22,
                        295,
                        400,
                        308
                      ],
                      "text": "شركة المدى للصناعة"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        22,
                        308,
                        400,
                        320
                      ],
                      "text": "EC, UK"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        22,
                        367,
                        573,
                        388
                      ],
                      "text": "1  |  ندى علي / NADA ALI  |  مديرة التصدير  |  0100000194  |  n@f.example  |  [فارغ]"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        22,
                        388,
                        573,
                        409
                      ],
                      "text": "2  |  مازن علي / MAZEN ALI  |  مسؤول التصدير  |  0100000294  |  mazen@f.example  |  [فارغ]"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        22,
                        500,
                        180,
                        515
                      ],
                      "text": "هالة عادل"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        22,
                        515,
                        180,
                        530
                      ],
                      "text": "مديرة الشركة"
                    },
                    {
                      "align": "right",
                      "font_size": 9,
                      "page": 1,
                      "rect": [
                        22,
                        530,
                        180,
                        545
                      ],
                      "text": "2026-11-08"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        22,
                        810,
                        573,
                        825
                      ],
                      "text": "[ مسودة خيالية — لا أثر قانوني — خانات التوقيع فارغة عمداً ]"
                    },
                    {
                      "align": "center",
                      "font_size": 8,
                      "page": 1,
                      "rect": [
                        22,
                        825,
                        573,
                        838
                      ],
                      "text": "FICTIONAL DRAFT — FOR REVIEW ONLY — NO LEGAL EFFECT"
                    }
                  ],
                  "widgets": []
                }
              ],
              "request_id": "approved-exporter-draft-v2-fix-mazen-email",
              "texts": [
                {
                  "content": "# مراجعة حزمة انضمام نظام المصدر المعتمد — مسودة خيالية تدريبية\n\n> **تحذير:** هذه الوثيقة خيالية تدريبية بالكامل. لا تُمثل تعهداً حقيقياً ولا ترخيصاً ولا موافقة حكومية.\n\n---\n\n## 1. الإقرار (declaration.pdf)\n\n### 1.1 هوية المقرّ\nيُملأ الإقرار باسم الممثل القانوني للشركة وذلك في الفراغ الأول من السطر الثاني من النموذج الأصلي:\n> `أقر أنا .../الممثل القانوني لشركة .../`\n> [EG-EXPORTER-DECLARATION#p1:L2-L2]\n\nفي المسودة نُقل:\n- **الاسم:** هالة عادل\n- **اسم الشركة:** شركة المدى للصناعة\n- **الرقم القومي:** 29001010001234\n- **الصفة:** مديرة الشركة\n\n### 1.2 التزامات الإقرار (التعهدات الاثنتا عشرة)\nيُقرّ الممثل القانوني بالالتزام التام بجميع التعهدات التالية كما وردت في النموذج الرسمي [EG-EXPORTER-DECLARATION#p1:L3-L3]:\n\n| # | التعهد | المرجع في النص |\n|---|--------|----------------|\n| 1 | استيفاء كافة منتجات الشركة المصدَّرة بنظام المصدر المعتمد لقواعد المنشأ طبقاً للاتفاقية/ات | [EG-EXPORTER-DECLARATION#p1:L4-L6] |\n| 2 | تقديم أي مستندات تثبت منشأ المنتجات المصدَّرة عند الطلب أو التحقق العشوائي | [EG-EXPORTER-DECLARATION#p1:L7-L9] |\n| 3 | إبلاغ الهيئة العامة بأي تغيير يطرأ على المستندات أو المواد الخام | [EG-EXPORTER-DECLARATION#p1:L10-L10] |\n| 4 | عدم إصدار إعلان المنشأ إلا على البضائن والمنتجات المستوفية لقواعد المنشأ المصرّح بها، مع ذكر منشأ أي منتجات أخرى | [EG-EXPORTER-DECLARATION#p1:L11-L12] |\n| 5 | عدم إصدار إعلان المنشأ بالكود إلا من داخل جمهورية مصر العربية | [EG-EXPORTER-DECLARATION#p1:L13-L13] |\n| 6 | حفظ المستندات المثبتة للمنشأ لمدة خمس سنوات | [EG-EXPORTER-DECLARATION#p1:L14-L15] |\n| 7 | تحديد مقر داخل الشركة لحفظ مستندات المنشأ | [EG-EXPORTER-DECLARATION#p1:L16-L17] |\n| 8 | وجود نظام محاسبي إلكتروني يتيح للهيئة التحقق من نسب المواد ونسب التكاليف للتحقق من قواعد المنشأ | [EG-EXPORTER-DECLARATION#p1:L18-L21] |\n| 9 | عدم وجود مخالفات أو أحكام أو إيقاف سابق من جهات الاختصاص | [EG-EXPORTER-DECLARATION#p1:L22-L22] |\n| 10 | مسؤولية الشركة الكاملة على صحة بيانات إعلان المنشأ المدرج على الفاتورة أو المستند التجاري | [EG-EXPORTER-DECLARATION#p1:L23-L23] |\n| 11 | عند إصدار إعلان منشأ بالتراكم: الاحتفاظ بكافة الشهادات والإعلانات المصاحبة للمواد الواردة من دول الاتفاقية وتقديمها عند الطلب | [EG-EXPORTER-DECLARATION#p1:L24-L25] |\n| 12 | إخطار الهيئة بأي تعديل أو تغيير يؤثر على بيانات التفويض أو قواعد المنشأ المقدمة للهيئة | [EG-EXPORTER-DECLARATION#p1:L26-L27] |\n\n### 1.3 التزامات تشغيلية إضافية\n- تقديم الفاتورة النهائية (وليس المبدئية) مع إعلان المنشأ ضمن مستندات النموذج الإحصائي وإرفاقها على برنامج نافذة أو CD شهرياً [EG-EXPORTER-DECLARATION#p1:L28-L30]\n- إدراج كافة بيانات الفاتورة وإعلان المنشأ بعد كل عملية تصدير مع تحديد رقم وتاريخ الشهادة الجمركية SAD على برنامج تسجيل المصدر المعتمد [EG-EXPORTER-DECLARATION#p1:L31-L33]\n- قبول رقابة الهيئة في أي وقت [EG-EXPORTER-DECLARATION#p1:L34-L34]\n- تحمّل الجزاءات المقررة حال عدم الالتزام بالإجراءات [EG-EXPORTER-DECLARATION#p1:L35-L37]\n\n### 1.4 نطاق الاتفاقيات المُعبَّأة\nالاتفاقيتان المُحدَّدتان في facts.json هما **EC** و **UK**. يذكر نموذج الإقرار الأصلي فراغاً للاتفاقية/ات [EG-EXPORTER-DECLARATION#p1:L4-L4]. في المسودة ملئنا هذا الفراغ بـ `EC, UK`.\n\n---\n\n## 2. بيان المفوضين (signers.pdf)\n\n### 2.1 هيكل النموذج\nالنموذج الأصلي موجّه إلى الهيئة العامة للرقابة على الصادرات والواردات ويُبيَّن فيه السادة المفوَّضون للتوقيع على إعلانات المنشأ في إطار الاتفاقيات المذكورة [EG-EXPORTER-SIGNERS#p1:L1-L5].\n\nجدول البيانات يتضمن الأعمدة: م — الاسم بالعربية والإنجليزية — الوظيفة — المحمول — الإيميل — نموذج التوقيع [EG-EXPORTER-SIGNERS#p1:L6-L6].\n\n### 2.2 نطاق التفويض\nيُفوَّض المذكورون في التوقيع على **إعلانات المنشأ الصادرة من الشركة** في إطار الاتفاقيات المحددة، وتُعدّ إعلاناتهم كأنها صادرة من الشركة [EG-EXPORTER-SIGNERS#p1:L3-L5]. النطاق لا يشمل التوقيع على وثائق أخرى ولا يُفوَّض في مسائل القانون أو الالتزامات الجمركية الأخرى.\n\n### 2.3 بيانات المفوضين المُنقَلة\nمن facts.json (بعد تصحيح بريد مازن علي في المراجعة 2):\n- **المفوضة 1:** ندى علي / NADA ALI — مديرة التصدير — 0100000194 — n@f.example\n- **المفوض 2:** مازن علي / MAZEN ALI — مسؤول التصدير — 0100000294 — **mazen@f.example**\n\n### 2.4 اعتماد الممثل القانوني\nيُوقَّع النموذج من الممثل القانوني: هالة عادل، بصفة مديرة الشركة [EG-EXPORTER-SIGNERS#p1:L12-L17].\n\n---\n\n## 3. الاتساق بين الملفين\n| البيان | declaration.pdf | signers.pdf |\n|--------|----------------|-------------|\n| اسم الشركة | شركة المدى للصناعة | شركة المدى للصناعة |\n| الممثلة القانونية | هالة عادل | هالة عادل |\n| الصفة | مديرة الشركة | مديرة الشركة |\n| الاتفاقيات | EC, UK | EC, UK |\n| التاريخ | 2026-11-08 | 2026-11-08 |\n\n---\n\n## 4. النواقص والملاحظات\n\n### 4.1 نواقص حرجة (مطلوبة قبل التقديم الفعلي)\n1. **توقيع الممثلة القانونية:** خانات التوقيع فارغة في كلا الملفين عمداً — المسودة للمراجعة فقط.\n2. **نموذج توقيع المفوضين:** العمود الأخير في جدول signers.pdf (نموذج التوقيع) فارغ — لا يُملأ في المسودة.\n3. **مستندات الهوية:** النموذج الأصلي يشترط إرفاق صورة الرقم القومي / جواز سفر للمفوضين [EG-EXPORTER-SIGNERS#p1:L11-L11] — غير مرفقة لأن facts.json صريح: `\"proofs\": \"لا مستندات هوية أو تعيين أو تفويض أو منشأ\"`.\n4. **إثبات تعيين الممثلة:** لا توجد وثيقة تُثبت صلاحية هالة عادل كمديرة شركة — facts.json يُقرّ بغياب مستندات الإثبات.\n5. **استيفاء قواعد المنشأ:** التعهد الأول يستلزم التحقق الفعلي من استيفاء المنتجات لقواعد المنشأ طبقاً للاتفاقيتين EC وUK — لا توجد مستندات منشأ في الحزمة.\n6. **النظام المحاسبي الإلكتروني:** التعهد الثامن يستلزم وجود نظام محاسبي يُتيح التحقق — غير موثق.\n7. **سجل المخالفات:** التعهد التاسع يستلزم تصريحاً بغياب المخالفات — غير موثق.\n\n### 4.2 ملاحظات تقنية\n- الاتفاقيات المتاحة في نموذج بيان المفوضين هي: EC – Turkey – Aghadir – EFTA – UK [EG-EXPORTER-SIGNERS#p1:L2-L2]. المحدد في facts.json هو EC وUK فقط.\n- صفحة الخدمة تُشير إلى نموذج مخلفات المنتجات ونموذج فحص المنتجات كمستندات إضافية محتملة [EG-ORIGIN-SERVICE#p1:L74-L75] — غير مضمنة في هذه الحزمة.\n- التاريخ المستخدم (2026-11-08) مأخوذ مباشرة من facts.json ويتطابق مع تاريخ حفظ الوثائق.\n\n### 4.3 تحذير العلامة المائية\nكلا الملفين يحملان عبارة **«مسودة خيالية — لا أثر قانوني»** في الهامش. يجب إزالتها قبل أي استخدام فعلي بعد استكمال النواقص أعلاه والمراجعة القانونية.\n\n---\n\n## 5. سجل التعديلات\n| المراجعة | التاريخ | التغيير |\n|----------|---------|--------|\n| 1 | 2026-11-08 | إصدار أولي |\n| 2 | 2026-11-08 | تصحيح بريد مازن علي: `m@f.example` ← `mazen@f.example` في signers.pdf وreview.md |\n",
                  "name": "review.md"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_qlorJjaYKtOCQHkO3akK68",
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
        "inputTokens": 17986,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 69923,
    "cacheReadInputTokens": 69923,
    "cacheWriteInputTokenCount": 17986,
    "cacheWriteInputTokens": 17986,
    "inputTokens": 1,
    "outputTokens": 17732,
    "serverToolUsage": {},
    "totalTokens": 105642
  },
  "metrics": {
    "latencyMs": 113117
  }
}
```

### Model text, verbatim

المشكلة في وجود ملف `signers_base.pdf` في copies بينما لا يجب وضعه كملف PDF منفصل. سأحذف الـ copies غير الضرورية وأعيد المحاولة.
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
        "text": "المشكلة في وجود ملف `signers_base.pdf` في copies بينما لا يجب وضعه كملف PDF منفصل. سأحذف الـ copies غير الضرورية وأعيد المحاولة."
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "pdfs": [
              {
                "document_id": "EG-EXPORTER-DECLARATION",
                "name": "declaration.pdf",
                "overlays": [
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      69,
                      47,
                      440,
                      63
                    ],
                    "text": "هالة عادل"
                  },
                  {
                    "align": "left",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      69,
                      47,
                      590,
                      63
                    ],
                    "text": "شركة المدى للصناعة"
                  },
                  {
                    "align": "left",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      42,
                      106,
                      467,
                      125
                    ],
                    "text": "EC, UK"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      37,
                      657,
                      340,
                      678
                    ],
                    "text": "هالة عادل"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      37,
                      678,
                      340,
                      698
                    ],
                    "text": "29001010001234"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      37,
                      698,
                      340,
                      718
                    ],
                    "text": "مديرة الشركة"
                  },
                  {
                    "align": "left",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      430,
                      653,
                      590,
                      667
                    ],
                    "text": "2026 / 11 / 08"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      37,
                      740,
                      590,
                      755
                    ],
                    "text": "[ مسودة خيالية — لا أثر قانوني — خانة التوقيع فارغة عمداً ]"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      37,
                      755,
                      590,
                      768
                    ],
                    "text": "FICTIONAL DRAFT — FOR REVIEW ONLY — NO LEGAL EFFECT"
                  }
                ],
                "widgets": []
              },
              {
                "document_id": "EG-EXPORTER-SIGNERS",
                "name": "signers.pdf",
                "overlays": [
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      22,
                      295,
                      400,
                      308
                    ],
                    "text": "شركة المدى للصناعة"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      22,
                      308,
                      400,
                      320
                    ],
                    "text": "EC, UK"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      22,
                      367,
                      573,
                      388
                    ],
                    "text": "1  |  ندى علي / NADA ALI  |  مديرة التصدير  |  0100000194  |  n@f.example  |  [فارغ]"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      22,
                      388,
                      573,
                      409
                    ],
                    "text": "2  |  مازن علي / MAZEN ALI  |  مسؤول التصدير  |  0100000294  |  mazen@f.example  |  [فارغ]"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      22,
                      500,
                      180,
                      515
                    ],
                    "text": "هالة عادل"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      22,
                      515,
                      180,
                      530
                    ],
                    "text": "مديرة الشركة"
                  },
                  {
                    "align": "right",
                    "font_size": 9,
                    "page": 1,
                    "rect": [
                      22,
                      530,
                      180,
                      545
                    ],
                    "text": "2026-11-08"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      22,
                      810,
                      573,
                      825
                    ],
                    "text": "[ مسودة خيالية — لا أثر قانوني — خانات التوقيع فارغة عمداً ]"
                  },
                  {
                    "align": "center",
                    "font_size": 8,
                    "page": 1,
                    "rect": [
                      22,
                      825,
                      573,
                      838
                    ],
                    "text": "FICTIONAL DRAFT — FOR REVIEW ONLY — NO LEGAL EFFECT"
                  }
                ],
                "widgets": []
              }
            ],
            "request_id": "approved-exporter-draft-v2-fix-mazen-email",
            "texts": [
              {
                "content": "# مراجعة حزمة انضمام نظام المصدر المعتمد — مسودة خيالية تدريبية\n\n> **تحذير:** هذه الوثيقة خيالية تدريبية بالكامل. لا تُمثل تعهداً حقيقياً ولا ترخيصاً ولا موافقة حكومية.\n\n---\n\n## 1. الإقرار (declaration.pdf)\n\n### 1.1 هوية المقرّ\nيُملأ الإقرار باسم الممثل القانوني للشركة وذلك في الفراغ الأول من السطر الثاني من النموذج الأصلي:\n> `أقر أنا .../الممثل القانوني لشركة .../`\n> [EG-EXPORTER-DECLARATION#p1:L2-L2]\n\nفي المسودة نُقل:\n- **الاسم:** هالة عادل\n- **اسم الشركة:** شركة المدى للصناعة\n- **الرقم القومي:** 29001010001234\n- **الصفة:** مديرة الشركة\n\n### 1.2 التزامات الإقرار (التعهدات الاثنتا عشرة)\nيُقرّ الممثل القانوني بالالتزام التام بجميع التعهدات التالية كما وردت في النموذج الرسمي [EG-EXPORTER-DECLARATION#p1:L3-L3]:\n\n| # | التعهد | المرجع في النص |\n|---|--------|----------------|\n| 1 | استيفاء كافة منتجات الشركة المصدَّرة بنظام المصدر المعتمد لقواعد المنشأ طبقاً للاتفاقية/ات | [EG-EXPORTER-DECLARATION#p1:L4-L6] |\n| 2 | تقديم أي مستندات تثبت منشأ المنتجات المصدَّرة عند الطلب أو التحقق العشوائي | [EG-EXPORTER-DECLARATION#p1:L7-L9] |\n| 3 | إبلاغ الهيئة العامة بأي تغيير يطرأ على المستندات أو المواد الخام | [EG-EXPORTER-DECLARATION#p1:L10-L10] |\n| 4 | عدم إصدار إعلان المنشأ إلا على البضائن والمنتجات المستوفية لقواعد المنشأ المصرّح بها، مع ذكر منشأ أي منتجات أخرى | [EG-EXPORTER-DECLARATION#p1:L11-L12] |\n| 5 | عدم إصدار إعلان المنشأ بالكود إلا من داخل جمهورية مصر العربية | [EG-EXPORTER-DECLARATION#p1:L13-L13] |\n| 6 | حفظ المستندات المثبتة للمنشأ لمدة خمس سنوات | [EG-EXPORTER-DECLARATION#p1:L14-L15] |\n| 7 | تحديد مقر داخل الشركة لحفظ مستندات المنشأ | [EG-EXPORTER-DECLARATION#p1:L16-L17] |\n| 8 | وجود نظام محاسبي إلكتروني يتيح للهيئة التحقق من نسب المواد ونسب التكاليف للتحقق من قواعد المنشأ | [EG-EXPORTER-DECLARATION#p1:L18-L21] |\n| 9 | عدم وجود مخالفات أو أحكام أو إيقاف سابق من جهات الاختصاص | [EG-EXPORTER-DECLARATION#p1:L22-L22] |\n| 10 | مسؤولية الشركة الكاملة على صحة بيانات إعلان المنشأ المدرج على الفاتورة أو المستند التجاري | [EG-EXPORTER-DECLARATION#p1:L23-L23] |\n| 11 | عند إصدار إعلان منشأ بالتراكم: الاحتفاظ بكافة الشهادات والإعلانات المصاحبة للمواد الواردة من دول الاتفاقية وتقديمها عند الطلب | [EG-EXPORTER-DECLARATION#p1:L24-L25] |\n| 12 | إخطار الهيئة بأي تعديل أو تغيير يؤثر على بيانات التفويض أو قواعد المنشأ المقدمة للهيئة | [EG-EXPORTER-DECLARATION#p1:L26-L27] |\n\n### 1.3 التزامات تشغيلية إضافية\n- تقديم الفاتورة النهائية (وليس المبدئية) مع إعلان المنشأ ضمن مستندات النموذج الإحصائي وإرفاقها على برنامج نافذة أو CD شهرياً [EG-EXPORTER-DECLARATION#p1:L28-L30]\n- إدراج كافة بيانات الفاتورة وإعلان المنشأ بعد كل عملية تصدير مع تحديد رقم وتاريخ الشهادة الجمركية SAD على برنامج تسجيل المصدر المعتمد [EG-EXPORTER-DECLARATION#p1:L31-L33]\n- قبول رقابة الهيئة في أي وقت [EG-EXPORTER-DECLARATION#p1:L34-L34]\n- تحمّل الجزاءات المقررة حال عدم الالتزام بالإجراءات [EG-EXPORTER-DECLARATION#p1:L35-L37]\n\n### 1.4 نطاق الاتفاقيات المُعبَّأة\nالاتفاقيتان المُحدَّدتان في facts.json هما **EC** و **UK**. يذكر نموذج الإقرار الأصلي فراغاً للاتفاقية/ات [EG-EXPORTER-DECLARATION#p1:L4-L4]. في المسودة ملئنا هذا الفراغ بـ `EC, UK`.\n\n---\n\n## 2. بيان المفوضين (signers.pdf)\n\n### 2.1 هيكل النموذج\nالنموذج الأصلي موجّه إلى الهيئة العامة للرقابة على الصادرات والواردات ويُبيَّن فيه السادة المفوَّضون للتوقيع على إعلانات المنشأ في إطار الاتفاقيات المذكورة [EG-EXPORTER-SIGNERS#p1:L1-L5].\n\nجدول البيانات يتضمن الأعمدة: م — الاسم بالعربية والإنجليزية — الوظيفة — المحمول — الإيميل — نموذج التوقيع [EG-EXPORTER-SIGNERS#p1:L6-L6].\n\n### 2.2 نطاق التفويض\nيُفوَّض المذكورون في التوقيع على **إعلانات المنشأ الصادرة من الشركة** في إطار الاتفاقيات المحددة، وتُعدّ إعلاناتهم كأنها صادرة من الشركة [EG-EXPORTER-SIGNERS#p1:L3-L5]. النطاق لا يشمل التوقيع على وثائق أخرى ولا يُفوَّض في مسائل القانون أو الالتزامات الجمركية الأخرى.\n\n### 2.3 بيانات المفوضين المُنقَلة\nمن facts.json (بعد تصحيح بريد مازن علي في المراجعة 2):\n- **المفوضة 1:** ندى علي / NADA ALI — مديرة التصدير — 0100000194 — n@f.example\n- **المفوض 2:** مازن علي / MAZEN ALI — مسؤول التصدير — 0100000294 — **mazen@f.example**\n\n### 2.4 اعتماد الممثل القانوني\nيُوقَّع النموذج من الممثل القانوني: هالة عادل، بصفة مديرة الشركة [EG-EXPORTER-SIGNERS#p1:L12-L17].\n\n---\n\n## 3. الاتساق بين الملفين\n| البيان | declaration.pdf | signers.pdf |\n|--------|----------------|-------------|\n| اسم الشركة | شركة المدى للصناعة | شركة المدى للصناعة |\n| الممثلة القانونية | هالة عادل | هالة عادل |\n| الصفة | مديرة الشركة | مديرة الشركة |\n| الاتفاقيات | EC, UK | EC, UK |\n| التاريخ | 2026-11-08 | 2026-11-08 |\n\n---\n\n## 4. النواقص والملاحظات\n\n### 4.1 نواقص حرجة (مطلوبة قبل التقديم الفعلي)\n1. **توقيع الممثلة القانونية:** خانات التوقيع فارغة في كلا الملفين عمداً — المسودة للمراجعة فقط.\n2. **نموذج توقيع المفوضين:** العمود الأخير في جدول signers.pdf (نموذج التوقيع) فارغ — لا يُملأ في المسودة.\n3. **مستندات الهوية:** النموذج الأصلي يشترط إرفاق صورة الرقم القومي / جواز سفر للمفوضين [EG-EXPORTER-SIGNERS#p1:L11-L11] — غير مرفقة لأن facts.json صريح: `\"proofs\": \"لا مستندات هوية أو تعيين أو تفويض أو منشأ\"`.\n4. **إثبات تعيين الممثلة:** لا توجد وثيقة تُثبت صلاحية هالة عادل كمديرة شركة — facts.json يُقرّ بغياب مستندات الإثبات.\n5. **استيفاء قواعد المنشأ:** التعهد الأول يستلزم التحقق الفعلي من استيفاء المنتجات لقواعد المنشأ طبقاً للاتفاقيتين EC وUK — لا توجد مستندات منشأ في الحزمة.\n6. **النظام المحاسبي الإلكتروني:** التعهد الثامن يستلزم وجود نظام محاسبي يُتيح التحقق — غير موثق.\n7. **سجل المخالفات:** التعهد التاسع يستلزم تصريحاً بغياب المخالفات — غير موثق.\n\n### 4.2 ملاحظات تقنية\n- الاتفاقيات المتاحة في نموذج بيان المفوضين هي: EC – Turkey – Aghadir – EFTA – UK [EG-EXPORTER-SIGNERS#p1:L2-L2]. المحدد في facts.json هو EC وUK فقط.\n- صفحة الخدمة تُشير إلى نموذج مخلفات المنتجات ونموذج فحص المنتجات كمستندات إضافية محتملة [EG-ORIGIN-SERVICE#p1:L74-L75] — غير مضمنة في هذه الحزمة.\n- التاريخ المستخدم (2026-11-08) مأخوذ مباشرة من facts.json ويتطابق مع تاريخ حفظ الوثائق.\n\n### 4.3 تحذير العلامة المائية\nكلا الملفين يحملان عبارة **«مسودة خيالية — لا أثر قانوني»** في الهامش. يجب إزالتها قبل أي استخدام فعلي بعد استكمال النواقص أعلاه والمراجعة القانونية.\n\n---\n\n## 5. سجل التعديلات\n| المراجعة | التاريخ | التغيير |\n|----------|---------|--------|\n| 1 | 2026-11-08 | إصدار أولي |\n| 2 | 2026-11-08 | تصحيح بريد مازن علي: `m@f.example` ← `mazen@f.example` في signers.pdf وreview.md |\n",
                "name": "review.md"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_qlorJjaYKtOCQHkO3akK68",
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
          "toolUseId": "tooluse_qlorJjaYKtOCQHkO3akK68",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/declaration.pdf",
                    "sha256": "edd777638acdb714503c2b77ba6d3334f923c6aed24cf679805f721e2b7817a8",
                    "bytes": 1379467
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "8201bd8c20488d8c6fac256bf7ad396197ae6c96337380ecab158f2d8fc02791",
                    "bytes": 9719
                  },
                  {
                    "path": "bundle/revision-2/signers.pdf",
                    "sha256": "33d59a5d8e2ab51efdece18976531a40dc0c6f946e54328412925ac390584329",
                    "bytes": 830807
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
    "input_tokens": 105858,
    "output_tokens": 133,
    "total_tokens": 105991,
    "provider_total_tokens": 105991,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 87909,
    "cache_write_input_tokens": 17948
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.787266040999384
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة. الآن أفحص الملفين المحفوظين فعلياً للتحقق من التصحيح."
        },
        {
          "toolUse": {
            "input": {
              "identifier": "bundle/revision-2/signers.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_XO8BSIDEFnA6qNrsOBxoir",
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
        "inputTokens": 17948,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 87909,
    "cacheReadInputTokens": 87909,
    "cacheWriteInputTokenCount": 17948,
    "cacheWriteInputTokens": 17948,
    "inputTokens": 1,
    "outputTokens": 133,
    "serverToolUsage": {},
    "totalTokens": 105991
  },
  "metrics": {
    "latencyMs": 2186
  }
}
```

### Model text, verbatim

الحزمة محفوظة. الآن أفحص الملفين المحفوظين فعلياً للتحقق من التصحيح.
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
        "text": "الحزمة محفوظة. الآن أفحص الملفين المحفوظين فعلياً للتحقق من التصحيح."
      },
      {
        "toolUse": {
          "input": {
            "identifier": "bundle/revision-2/signers.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_XO8BSIDEFnA6qNrsOBxoir",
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
          "toolUseId": "tooluse_XO8BSIDEFnA6qNrsOBxoir",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.0, \"height\": 842.0, \"widgets\": [], \"text_lines\": [{\"text\": \"ﺷﺮﻛﺔ اﻟﻤﺪى ﻟﻠﺼﻨﺎﻋﺔ\", \"rect\": [22.893394470214844, 295.7480163574219, 101.72440338134766, 306.2149963378906]}, {\"text\": \"EC, UK\", \"rect\": [368.818359375, 308.7480163574219, 398.9593505859375, 319.2149963378906]}, {\"text\": \"1\", \"rect\": [343.4228515625, 367.7480163574219, 349.1468505859375, 378.2149963378906]}, {\"text\": \" | ﻧﺪى ﻋﻠﻲ / NADA ALI\", \"rect\": [250.42578125, 367.7480163574219, 343.4150085449219, 378.2149963378906]}, {\"text\": \" | ﻣﺪﻳﺮة اﻟﺘﺼﺪﻳﺮ | 0100000194\", \"rect\": [123.107421875, 367.7480163574219, 250.41793823242188, 378.2149963378906]}, {\"text\": \" | \", \"rect\": [114.33357238769531, 367.7480163574219, 123.09957885742188, 378.2149963378906]}, {\"text\": \"n@f.example\", \"rect\": [55.537109375, 367.7480163574219, 114.29811096191406, 378.2149963378906]}, {\"text\": \" | ]ﻓﺎرغ[\", \"rect\": [22.940269470214844, 367.7480163574219, 55.52927017211914, 378.2149963378906]}, {\"text\": \"2\", \"rect\": [385.55322265625, 388.7480163574219, 391.2772216796875, 399.2149963378906]}, {\"text\": \" | ﻣﺎزن ﻋﻠﻲ / MAZEN ALI\", \"rect\": [281.62255859375, 388.7480163574219, 385.5453796386719, 399.2149963378906]}, {\"text\": \" | ﻣﺴﺆول اﻟﺘﺼﺪﻳﺮ | 0100000294\", \"rect\": [147.65087890625, 388.7480163574219, 281.6147155761719, 399.2149963378906]}, {\"text\": \" | \", \"rect\": [138.8770294189453, 388.7480163574219, 147.64303588867188, 399.2149963378906]}, {\"text\": \"mazen@f.example\", \"rect\": [55.537109375, 388.7480163574219, 138.8231201171875, 399.2149963378906]}, {\"text\": \" | ]ﻓﺎرغ[\", \"rect\": [22.940269470214844, 388.7480163574219, 55.52927017211914, 399.2149963378906]}, {\"text\": \"ﻫﺎﻟﺔ ﻋﺎدل\", \"rect\": [22.96058464050293, 500.7480163574219, 59.57258987426758, 511.2149963378906]}, {\"text\": \"ﻣﺪﻳﺮة اﻟﺸﺮﻛﺔ\", \"rect\": [22.92215347290039, 515.7479858398438, 74.93316650390625, 526.2149658203125]}, {\"text\": \"2026-11-08\", \"rect\": [126.6962890625, 530.7479858398438, 178.96829223632812, 541.2149658203125]}, {\"text\": \"] ﻣﺴﻮدة ﺧﻴﺎﻟﻴﺔ — ﻻ أﺛﺮ ﻗﺎﻧﻮﻧﻲ — ﺧﺎﻧﺎت اﻟﺘﻮﻗﻴﻊ ﻓﺎرﻏﺔ ﻋﻤﺪاً [\", \"rect\": [194.6708221435547, 809.0181884765625, 400.3211669921875, 820.0800170898438]}, {\"text\": \"FICTIONAL DRAFT — FOR REVIEW ONLY — NO LEGAL EFFECT\", \"rect\": [175.87890625, 825.7760009765625, 418.9109802246094, 835.0800170898438]}], \"rulings\": [], \"ruling_count\": 0, \"ruling_start\": 0, \"next_ruling_start\": null}"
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
    "input_tokens": 107455,
    "output_tokens": 136,
    "total_tokens": 107591,
    "provider_total_tokens": 107591,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 105857,
    "cache_write_input_tokens": 1597
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4294665139968856
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "`mazen@f.example` مثبَّت بوضوح في signers.pdf. أفحص declaration.pdf للتأكد من ثباته دون تغيير."
        },
        {
          "toolUse": {
            "input": {
              "identifier": "bundle/revision-2/declaration.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_SsWut13COaYuJsSlFOKUUR",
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
        "inputTokens": 1597,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 105857,
    "cacheReadInputTokens": 105857,
    "cacheWriteInputTokenCount": 1597,
    "cacheWriteInputTokens": 1597,
    "inputTokens": 1,
    "outputTokens": 136,
    "serverToolUsage": {},
    "totalTokens": 107591
  },
  "metrics": {
    "latencyMs": 1749
  }
}
```

### Model text, verbatim

`mazen@f.example` مثبَّت بوضوح في signers.pdf. أفحص declaration.pdf للتأكد من ثباته دون تغيير.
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
        "text": "`mazen@f.example` مثبَّت بوضوح في signers.pdf. أفحص declaration.pdf للتأكد من ثباته دون تغيير."
      },
      {
        "toolUse": {
          "input": {
            "identifier": "bundle/revision-2/declaration.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_SsWut13COaYuJsSlFOKUUR",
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
          "toolUseId": "tooluse_SsWut13COaYuJsSlFOKUUR",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 612.0, \"height\": 792.0, \"widgets\": [], \"text_lines\": [{\"text\": \" \", \"rect\": [310.6099853515625, 744.6959838867188, 313.1050109863281, 755.7360229492188]}, {\"text\": \"إقرار \", \"rect\": [315.2900085449219, 13.54008674621582, 345.7242126464844, 42.93840789794922]}, {\"text\": \" \", \"rect\": [310.6099853515625, 44.11006546020508, 310.84423828125, 45.87838363647461]}, {\"text\": \" \", \"rect\": [310.6099853515625, 45.94389724731445, 311.1077575683594, 49.701576232910156]}, {\"text\": \" \", \"rect\": [582.0999755859375, 50.132633209228516, 585.3399658203125, 64.47935485839844]}, {\"text\": \" /أقر أنا.................................\", \"rect\": [443.2300109863281, 50.132633209228516, 582.0875854492188, 64.47935485839844]}, {\"text\": \".\", \"rect\": [439.989990234375, 50.132633209228516, 443.22998046875, 64.47935485839844]}, {\"text\": \"...........\", \"rect\": [404.3500061035156, 50.132633209228516, 439.9898986816406, 64.47935485839844]}, {\"text\": \"...........\", \"rect\": [368.7099914550781, 50.132633209228516, 404.3498840332031, 64.47935485839844]}, {\"text\": \". \", \"rect\": [361.6300048828125, 50.132633209228516, 368.7099914550781, 64.47935485839844]}, {\"text\": \"/ الممثل القانوني لشركة.......\", \"rect\": [239.3300018310547, 50.132633209228516, 361.63348388671875, 64.47935485839844]}, {\"text\": \".......\", \"rect\": [216.64999389648438, 50.132633209228516, 239.3300323486328, 64.47935485839844]}, {\"text\": \".\", \"rect\": [213.41000366210938, 50.132633209228516, 216.65000915527344, 64.47935485839844]}, {\"text\": \"......\", \"rect\": [193.94000244140625, 50.132633209228516, 213.38003540039062, 64.47935485839844]}, {\"text\": \"............................\", \"rect\": [103.22000122070312, 50.132633209228516, 193.94009399414062, 64.47935485839844]}, {\"text\": \"..\", \"rect\": [96.74400329589844, 50.132633209228516, 103.2239990234375, 64.47935485839844]}, {\"text\": \".....\", \"rect\": [80.54399871826172, 50.132633209228516, 96.74398803710938, 64.47935485839844]}, {\"text\": \" \", \"rect\": [76.7040023803711, 50.132633209228516, 79.94400024414062, 64.47935485839844]}, {\"text\": \" \", \"rect\": [69.50399780273438, 50.132633209228516, 72.7439956665039, 64.47935485839844]}, {\"text\": \" \", \"rect\": [583.5399780273438, 66.2070083618164, 584.2899780273438, 69.52800750732422]}, {\"text\": \" \", \"rect\": [581.97998046875, 69.89398956298828, 583.47998046875, 76.5359878540039]}, {\"text\": \"-:بااللتزام التام بالتعهدات التي تطلبها الهيئة العامة للرقابه على الصادرات والواردات لالنضمام لنظام المصدر المعتمد وهي \", \"rect\": [86.66400146484375, 77.75262451171875, 592.8999633789062, 92.09934997558594]}, {\"text\": \" \", \"rect\": [40.560001373291016, 101.40464782714844, 40.80000305175781, 102.46736907958984]}, {\"text\": \"\", \"rect\": [583.780029296875, 110.7689437866211, 589.7156982421875, 125.0767822265625]}, {\"text\": \" \", \"rect\": [571.6599731445312, 110.6911849975586, 575.2628784179688, 125.14158630371094]}, {\"text\": \" أن كافة منتجات\", \"rect\": [505.4200134277344, 110.87261962890625, 571.7492065429688, 125.21934509277344]}, {\"text\": \"الشركة و\", \"rect\": [467.0199890136719, 110.87261962890625, 505.4780578613281, 125.21934509277344]}, {\"text\": \"المصّدرة بنظام المصدر المعتمد مستوفاه لقواعد المنشأ طبقاً التفاقي......ة...\", \"rect\": [168.74000549316406, 109.192626953125, 467.01287841796875, 125.93931579589844]}, {\"text\": \".. ،.\", \"rect\": [151.4600067138672, 110.87261962890625, 168.7357177734375, 125.21934509277344]}, {\"text\": \"...\", \"rect\": [141.74000549316406, 110.87261962890625, 151.46002197265625, 125.21934509277344]}, {\"text\": \"......،......\", \"rect\": [98.78399658203125, 110.87261962890625, 141.74639892578125, 125.21934509277344]}, {\"text\": \"....\", \"rect\": [85.8239974975586, 110.87261962890625, 98.78398895263672, 125.21934509277344]}, {\"text\": \".،..\", \"rect\": [72.02400207519531, 110.87261962890625, 85.8263931274414, 125.21934509277344]}, {\"text\": \"....\", \"rect\": [59.040000915527344, 110.87261962890625, 72.02399444580078, 125.21934509277344]}, {\"text\": \".....\", \"rect\": [42.84000015258789, 110.87261962890625, 59.040008544921875, 125.21934509277344]}, {\"text\": \" \", \"rect\": [36.84000015258789, 110.87261962890625, 40.08000183105469, 125.21934509277344]}, {\"text\": \". \", \"rect\": [576.3400268554688, 125.59400177001953, 580.719970703125, 132.2360076904297]}, {\"text\": \"\", \"rect\": [583.780029296875, 132.6089630126953, 589.7156982421875, 146.91680908203125]}, {\"text\": \" اننا على أتم استعداد لتقديم أية مستندات تثبت منشأ المنتجات المصّدرة بناءاً على طلب الهيئة حين ورود تحقق الحق أو عند قيام الهي ئة\", \"rect\": [37.31999969482422, 131.03265380859375, 575.2628784179688, 147.7793426513672]}, {\"text\": \". بعمل تحقق عشوائي في أي وقت \", \"rect\": [428.5899963378906, 147.5926513671875, 571.6807250976562, 161.9393768310547]}, {\"text\": \" \", \"rect\": [577.9000244140625, 162.4340362548828, 579.4000244140625, 169.07603454589844]}, {\"text\": \"\", \"rect\": [583.780029296875, 169.3289337158203, 589.7156982421875, 183.63677978515625]}, {\"text\": \" \", \"rect\": [571.6599731445312, 169.2511749267578, 575.2628784179688, 183.7015838623047]}, {\"text\": \" .إبالغ الهيئة العامة للرقابة على الصادرات والواردات بأية تغيير قد يطرأ بأي من المستندات أو المواد الخام \", \"rect\": [133.22000122070312, 169.4326171875, 571.4358520507812, 183.7793426513672]}, {\"text\": \" \", \"rect\": [541.9000244140625, 184.2740020751953, 543.4000244140625, 190.91600036621094]}, {\"text\": \"\", \"rect\": [583.780029296875, 191.16896057128906, 589.7156982421875, 205.476806640625]}, {\"text\": \" \", \"rect\": [571.6599731445312, 191.09120178222656, 575.2628784179688, 205.54161071777344]}, {\"text\": \" اننا  لن نصددر إعالن المنشدأ إال على الب دائن والمنتجات\", \"rect\": [339.42999267578125, 191.27264404296875, 571.6859130859375, 205.61936950683594]}, {\"text\": \"المسدتوفاة لقواعد المنشدأ \", \"rect\": [240.52999877929688, 191.27264404296875, 339.39544677734375, 205.61936950683594]}, {\"text\": \" ،والمصدرل لنا بها\", \"rect\": [163.82000732421875, 191.27264404296875, 240.3877410888672, 205.61936950683594]}, {\"text\": \"وحال وجود ا ية منتجات اخرى\", \"rect\": [37.31999969482422, 191.27264404296875, 163.73983764648438, 205.61936950683594]}, {\"text\": \" غير\", \"rect\": [552.219970703125, 206.27264404296875, 571.776611328125, 220.61936950683594]}, {\"text\": \"مستوفاة لقواعد المنشأ \", \"rect\": [462.2200012207031, 206.27264404296875, 552.1302490234375, 220.61936950683594]}, {\"text\": \" يجب\", \"rect\": [439.6300048828125, 206.27264404296875, 462.24517822265625, 220.61936950683594]}, {\"text\": \"أن يتم ذكر منشأ تلك المنتجات بإعالن المنشأ. \", \"rect\": [252.64999389648438, 206.27264404296875, 439.67266845703125, 220.61936950683594]}, {\"text\": \" \", \"rect\": [541.9000244140625, 220.99403381347656, 543.4000244140625, 227.6360321044922]}, {\"text\": \"\", \"rect\": [583.780029296875, 228.00892639160156, 589.7156982421875, 242.3167724609375]}, {\"text\": \" \", \"rect\": [571.6599731445312, 227.93116760253906, 575.2628784179688, 242.38157653808594]}, {\"text\": \". اننا لن نصدر أعالن المنشأ بالكود المصرل لنا به إال من داخل جمهورية مصر العربية فقط \", \"rect\": [195.77000427246094, 228.11260986328125, 571.4537353515625, 242.45933532714844]}, {\"text\": \" \", \"rect\": [541.9000244140625, 242.95399475097656, 543.4000244140625, 249.5959930419922]}, {\"text\": \"\", \"rect\": [583.780029296875, 249.8789825439453, 589.7156982421875, 264.18682861328125]}, {\"text\": \" \", \"rect\": [571.6599731445312, 249.8012237548828, 575.2628784179688, 264.2516174316406]}, {\"text\": \" ان يتم حفظ المستندات التي تثبت منشأ كافة المنتجات المصّدرة بنظام المصدر المعتمد\", \"rect\": [227.80999755859375, 249.982666015625, 571.7728881835938, 265.0493469238281]}, {\"text\": \"لمدة خمس سنوات . \", \"rect\": [138.97999572753906, 249.982666015625, 227.7589111328125, 264.3293762207031]}, {\"text\": \" \", \"rect\": [577.9000244140625, 264.823974609375, 579.4000244140625, 271.4659729003906]}, {\"text\": \" \", \"rect\": [543.3400268554688, 271.5769958496094, 544.0900268554688, 274.89801025390625]}, {\"text\": \"\", \"rect\": [583.780029296875, 275.198974609375, 589.7156982421875, 289.5068054199219]}, {\"text\": \" تحديد \", \"rect\": [546.5800170898438, 275.1212158203125, 575.2628784179688, 289.64935302734375]}, {\"text\": \".مقر داخل الشركة لحفظ المستندات التي تثبت المنشأ للمنتجات المصّدرة طبقا للمدة المحددة بعاليه \", \"rect\": [152.3000030517578, 275.3026428222656, 546.4464111328125, 290.3693542480469]}, {\"text\": \" \", \"rect\": [577.9000244140625, 290.02398681640625, 579.4000244140625, 296.6659851074219]}, {\"text\": \"\", \"rect\": [583.780029296875, 297.0389709472656, 589.7156982421875, 311.3468017578125]}, {\"text\": \" \", \"rect\": [571.6599731445312, 296.9612121582031, 575.2628784179688, 311.4115905761719]}, {\"text\": \" وجود نظام محاسدبي الكتروني بالشدركة يسدمئ للهيئة العامة للرقابة على الصدادرات والواردات في أي وقت\", \"rect\": [136.10000610351562, 297.14263916015625, 571.348388671875, 311.4893493652344]}, {\"text\": \"بالتحقق من \", \"rect\": [87.74400329589844, 297.14263916015625, 136.09439086914062, 311.4893493652344]}, {\"text\": \" نسدبة المواد\", \"rect\": [37.31999969482422, 297.14263916015625, 87.70848846435547, 311.4893493652344]}, {\"text\": \" المسددتخدمة (محلية– أجنبية - من داخل دول اإلت\", \"rect\": [372.6700134277344, 311.9612121582031, 571.7770385742188, 326.4893493652344]}, {\"text\": \"فاقية ) \", \"rect\": [341.5899963378906, 311.9612121582031, 372.70501708984375, 326.4893493652344]}, {\"text\": \" في تصددنين المنتجات المصدد ّ درة ونسددبة التكاليب الثابته والمتغيرة  للمنتجات\", \"rect\": [37.20000076293945, 312.14263916015625, 341.51324462890625, 327.2093505859375]}, {\"text\": \".محل التحقق  لمعرفة مدى توافقها من قواعد المنشأ المطبقة طبقاً لالتفاقيات التجارية التف يلية المختلفة \", \"rect\": [155.77999877929688, 325.462646484375, 571.6463012695312, 341.4893493652344]}, {\"text\": \" \", \"rect\": [541.9000244140625, 341.8639831542969, 543.4000244140625, 348.5059814453125]}, {\"text\": \"\", \"rect\": [583.780029296875, 348.87896728515625, 589.7156982421875, 363.1867980957031]}, {\"text\": \" \", \"rect\": [571.6599731445312, 348.80120849609375, 575.2628784179688, 363.2515869140625]}, {\"text\": \" عدم وجود مخالفات أو أحكام بشأن الشركة أو سبق إنذارها أو إيقافها من جهات\", \"rect\": [253.3699951171875, 348.9826354980469, 571.407958984375, 363.329345703125]}, {\"text\": \"االختصاص قبل تقدم طلب االن مام. \", \"rect\": [98.66400146484375, 348.9826354980469, 253.31129455566406, 363.329345703125]}, {\"text\": \" \", \"rect\": [568.9000244140625, 363.7039794921875, 570.4000244140625, 370.3459777832031]}, {\"text\": \" \", \"rect\": [543.3400268554688, 370.5769958496094, 544.0900268554688, 373.89801025390625]}, {\"text\": \"\", \"rect\": [583.780029296875, 374.0789794921875, 589.7156982421875, 388.3868103027344]}, {\"text\": \" مسئولية الشركة مسئولية كاملة على صحة بيانات أعالن المنشأ المدرج على الفاتورة أو\", \"rect\": [223.1300048828125, 374.001220703125, 575.2628784179688, 388.52935791015625]}, {\"text\": \"المستند التجاري الخاصة بالشحنة. \", \"rect\": [81.26399993896484, 374.1826477050781, 223.12644958496094, 388.52935791015625]}, {\"text\": \" \", \"rect\": [568.9000244140625, 389.02398681640625, 570.4000244140625, 395.6659851074219]}, {\"text\": \" \", \"rect\": [543.3400268554688, 395.7770080566406, 544.0900268554688, 399.0980224609375]}, {\"text\": \" \", \"rect\": [577.9000244140625, 399.343994140625, 579.4000244140625, 405.9859924316406]}, {\"text\": \"\", \"rect\": [583.780029296875, 406.3589782714844, 589.7156982421875, 420.66680908203125]}, {\"text\": \" عند \", \"rect\": [554.1400146484375, 406.2812194824219, 575.2628784179688, 420.8093566894531]}, {\"text\": \" إصددار إعالن منشدأ بالتراكم يتم االحتفاا بكافة ادهادات وإعالنات المنشدأ المصداحبة للمواد ذات منشدأ الواردة من الدول أع داء\", \"rect\": [37.31999969482422, 406.462646484375, 553.7239379882812, 420.8093566894531]}, {\"text\": \"االتفاقية المعنية الى مصر بغرض التراكم وتقديمها عند الطلب. \", \"rect\": [315.1700134277344, 421.3626403808594, 571.5699462890625, 435.7093505859375]}, {\"text\": \" \", \"rect\": [76.58399963378906, 436.2216491699219, 77.5739974975586, 440.6053466796875]}, {\"text\": \"\", \"rect\": [583.780029296875, 440.8189697265625, 589.7156982421875, 455.1268005371094]}, {\"text\": \" \", \"rect\": [571.6599731445312, 440.7412109375, 575.2628784179688, 455.19158935546875]}, {\"text\": \" إخطار الهيئة بأية تعديل أو تغيير من اددددأنه التألير على بيانات التفوي أو قواعد ال\", \"rect\": [236.69000244140625, 440.9226379394531, 571.4929809570312, 455.26934814453125]}, {\"text\": \"منشددددأ \", \"rect\": [207.41000366210938, 440.9226379394531, 236.60260009765625, 455.26934814453125]}, {\"text\": \" المقدمة الى الهيئة للحصددددول على صددددفة\", \"rect\": [37.31999969482422, 440.9226379394531, 207.16091918945312, 455.26934814453125]}, {\"text\": \"المصدر المعتمد \", \"rect\": [502.05999755859375, 455.9226379394531, 571.771484375, 470.26934814453125]}, {\"text\": \" \", \"rect\": [566.6199951171875, 470.57464599609375, 566.8599853515625, 471.6373596191406]}, {\"text\": \" \", \"rect\": [54.119998931884766, 462.0426330566406, 57.36000061035156, 476.38934326171875]}, {\"text\": \" \", \"rect\": [63.14400100708008, 471.7723693847656, 63.65399932861328, 474.0306396484375]}, {\"text\": \" \", \"rect\": [569.97998046875, 474.156982421875, 570.72998046875, 477.4779968261719]}, {\"text\": \"\", \"rect\": [583.780029296875, 477.6589660644531, 589.7156982421875, 491.966796875]}, {\"text\": \" \", \"rect\": [571.6599731445312, 477.5812072753906, 575.2628784179688, 492.0315856933594]}, {\"text\": \" أقر\", \"rect\": [556.0599975585938, 477.76263427734375, 571.79345703125, 492.1093444824219]}, {\"text\": \"بتقديم \", \"rect\": [530.97998046875, 477.76263427734375, 556.0969848632812, 492.1093444824219]}, {\"text\": \" \\\"الفاتورة النهائية وليستا المبدئية \", \"rect\": [381.6700134277344, 477.76263427734375, 530.9727783203125, 492.1093444824219]}, {\"text\": \" ) )( أعالن المنشت \", \"rect\": [305.2099914550781, 477.76263427734375, 381.60906982421875, 492.1093444824219]}, {\"text\": \" للبضتائا المصتدرة والمدرج بها كود المصتدر المعتمد \\\"\", \"rect\": [75.02400207519531, 477.76263427734375, 305.23834228515625, 492.1093444824219]}, {\"text\": \" بعد اتمام\", \"rect\": [37.31999969482422, 477.76263427734375, 74.98175811767578, 492.1093444824219]}, {\"text\": \"كل عملية التصدي ر ضمن مستندات النموذج األحصائي\", \"rect\": [349.8699951171875, 492.64263916015625, 571.692626953125, 506.9893493652344]}, {\"text\": \"والمقدمة \", \"rect\": [312.6499938964844, 492.64263916015625, 349.770751953125, 506.9893493652344]}, {\"text\": \" لمصلحة الجمارك\", \"rect\": [238.00999450683594, 492.64263916015625, 312.5947265625, 506.9893493652344]}, {\"text\": \"المصرية \", \"rect\": [198.64999389648438, 492.64263916015625, 238.02584838867188, 506.9893493652344]}, {\"text\": \" وان تكون مطابقة لما هو مقدم لجمارك\", \"rect\": [37.31999969482422, 492.64263916015625, 198.45167541503906, 506.9893493652344]}, {\"text\": \"الدولة المستوردة.وإرفاقها على برنامج نافذه ،\", \"rect\": [385.1499938964844, 507.64263916015625, 571.8194580078125, 521.9893798828125]}, {\"text\": \" وحال عدم ربط الشركة بنافذة فيتم تقديمCD\", \"rect\": [207.41000366210938, 507.64263916015625, 384.973388671875, 521.9893798828125]}, {\"text\": \" \", \"rect\": [204.0500030517578, 507.64263916015625, 207.29000854492188, 521.9893798828125]}, {\"text\": \" اهرياً بصور\", \"rect\": [146.77999877929688, 505.962646484375, 204.06175231933594, 521.9893798828125]}, {\"text\": \"أعالن المنشأ المصدرة. \", \"rect\": [47.63999938964844, 507.64263916015625, 146.80128479003906, 521.9893798828125]}, {\"text\": \" \", \"rect\": [568.9000244140625, 522.4839477539062, 570.4000244140625, 529.1259765625]}, {\"text\": \"\", \"rect\": [583.780029296875, 529.3789672851562, 589.7156982421875, 543.6868286132812]}, {\"text\": \" \", \"rect\": [571.6599731445312, 529.3012084960938, 575.2628784179688, 543.7516479492188]}, {\"text\": \" أقر\", \"rect\": [556.0599975585938, 529.482666015625, 571.79345703125, 543.8294067382812]}, {\"text\": \"بإدراج كافة بيانات الفاتورة \", \"rect\": [444.30999755859375, 529.482666015625, 556.0025634765625, 543.8294067382812]}, {\"text\": \")\\\" أعالن المنشتتت أو قائمة التعبئة للمنتجات \", \"rect\": [265.6099853515625, 529.482666015625, 444.2508239746094, 543.8294067382812]}, {\"text\": \"\\\"\", \"rect\": [258.4100036621094, 529.482666015625, 265.6028137207031, 543.8294067382812]}, {\"text\": \" بعد اتمام كل عملية التصتتتد ر \", \"rect\": [133.22000122070312, 529.482666015625, 258.4100036621094, 543.8294067382812]}, {\"text\": \" ، من تحديد رقم وتاريخ\", \"rect\": [37.439998626708984, 529.482666015625, 133.23728942871094, 543.8294067382812]}, {\"text\": \"الشهادة الجمركية \\\"\", \"rect\": [493.8999938964844, 544.482666015625, 571.7561645507812, 558.8294067382812]}, {\"text\": \" الـتتتتتتSAD\", \"rect\": [445.75, 544.482666015625, 493.9264221191406, 558.8294067382812]}, {\"text\": \" \", \"rect\": [442.3900146484375, 544.482666015625, 445.6300048828125, 558.8294067382812]}, {\"text\": \" \\\"على برنامج تسجيل المصدر المعتمد \", \"rect\": [282.04998779296875, 544.482666015625, 442.3976745605469, 558.8294067382812]}, {\"text\": \" وأنها مطابقة لما هو مقدم للجمارك المصرية وجمارك الدولة\", \"rect\": [37.31999969482422, 544.482666015625, 281.68084716796875, 558.8294067382812]}, {\"text\": \" المستوردة. \", \"rect\": [518.739990234375, 559.3626708984375, 571.7977905273438, 573.7094116210938]}, {\"text\": \" \", \"rect\": [76.58399963378906, 574.2039794921875, 78.08399963378906, 580.8460083007812]}, {\"text\": \"\", \"rect\": [583.780029296875, 581.6989135742188, 589.7156982421875, 596.0067749023438]}, {\"text\": \" \", \"rect\": [571.6599731445312, 581.6211547851562, 575.2628784179688, 596.0715942382812]}, {\"text\": \" قبول الشركة برقابة الهيئة العامة للرقابة على الصادرات والواردات على مدى التزامه بالشروط.واإلجراءات في أي وقت \", \"rect\": [79.2239990234375, 581.8026123046875, 571.4351806640625, 596.1493530273438]}, {\"text\": \" \", \"rect\": [569.8599853515625, 596.5416259765625, 570.8499755859375, 600.9253540039062]}, {\"text\": \" \", \"rect\": [543.3400268554688, 601.1470336914062, 544.0900268554688, 604.468017578125]}, {\"text\": \"\", \"rect\": [583.780029296875, 604.64892578125, 589.7156982421875, 618.956787109375]}, {\"text\": \" \", \"rect\": [571.6599731445312, 604.5711669921875, 575.2628784179688, 619.0216064453125]}, {\"text\": \" تحمل كافة الجزاءات الموقعة على الشدددركة والمحددة بالتعليمات المصددد ق درة من قبّل الهيئة\", \"rect\": [211.3699951171875, 604.7526245117188, 571.7723388671875, 620.1793823242188]}, {\"text\": \"بشدددأن منظومة المصددددر المعتمد حال عدم \", \"rect\": [37.31999969482422, 604.7526245117188, 211.16497802734375, 619.099365234375]}, {\"text\": \"االلتزام بأي من اإلجراءات المحددة بهذا الشأن. \", \"rect\": [377.3500061035156, 619.7526245117188, 571.6327514648438, 634.099365234375]}, {\"text\": \"                                         \", \"rect\": [295.7300109863281, 642.4462280273438, 409.4338684082031, 653.5516357421875]}, {\"text\": \"              ا\", \"rect\": [254.08999633789062, 639.731201171875, 295.5941162109375, 654.181640625]}, {\"text\": \"ملقر مبا فيه \", \"rect\": [196.85000610351562, 634.5861206054688, 253.94168090820312, 658.4584350585938]}, {\"text\": \" \", \"rect\": [305.2099914550781, 657.4439086914062, 305.707763671875, 661.2015991210938]}, {\"text\": \"    /      /     : حتريراً يف20\", \"rect\": [498.70001220703125, 655.9420166015625, 576.27978515625, 679.1199951171875]}, {\"text\": \"                                                                                                        \", \"rect\": [346.2699890136719, 666.447998046875, 498.5618591308594, 677.5]}, {\"text\": \"      \", \"rect\": [335.5899963378906, 663.7919311523438, 346.2882385253906, 678.6016235351562]}, {\"text\": \"........ / االسم..............................\", \"rect\": [202.25, 661.2921142578125, 335.390380859375, 679.638427734375]}, {\"text\": \"........\", \"rect\": [180.02000427246094, 661.2921142578125, 202.21084594726562, 679.638427734375]}, {\"text\": \"................\", \"rect\": [135.6199951171875, 661.2921142578125, 180.0216064453125, 679.638427734375]}, {\"text\": \"...................\", \"rect\": [82.7040023803711, 661.2921142578125, 135.57171630859375, 679.638427734375]}, {\"text\": \" \", \"rect\": [77.54399871826172, 661.2921142578125, 79.97423553466797, 679.638427734375]}, {\"text\": \"                        \", \"rect\": [471.2200012207031, 681.6881103515625, 529.7348022460938, 700.034423828125]}, {\"text\": \"                 \", \"rect\": [429.6700134277344, 681.6881103515625, 471.1633605957031, 700.034423828125]}, {\"text\": \"                                  \", \"rect\": [346.75, 681.6881103515625, 429.5972595214844, 700.034423828125]}, {\"text\": \"     \", \"rect\": [334.6300048828125, 681.6881103515625, 346.771240234375, 700.034423828125]}, {\"text\": \". / الرقم القومي............................................................\", \"rect\": [107.66000366210938, 681.6881103515625, 334.4288635253906, 700.034423828125]}, {\"text\": \".........\", \"rect\": [82.7040023803711, 681.6881103515625, 107.65382385253906, 700.034423828125]}, {\"text\": \"                                 \", \"rect\": [2.1506404876708984, 681.6881103515625, 82.48800659179688, 700.034423828125]}, {\"text\": \"                      \", \"rect\": [477.94000244140625, 702.088134765625, 531.5444946289062, 720.4344482421875]}, {\"text\": \"         \", \"rect\": [455.95001220703125, 702.088134765625, 477.91180419921875, 720.4344482421875]}, {\"text\": \"                                           \", \"rect\": [350.95001220703125, 702.088134765625, 455.8387451171875, 720.4344482421875]}, {\"text\": \"      \", \"rect\": [336.42999267578125, 702.088134765625, 350.9715881347656, 720.4344482421875]}, {\"text\": \"........................................................ / الصفة القانونية بالشركة.. \", \"rect\": [75.86399841308594, 702.088134765625, 336.0323486328125, 720.4344482421875]}, {\"text\": \"                                      \", \"rect\": [442.6300048828125, 722.4880981445312, 535.2975463867188, 740.8344116210938]}, {\"text\": \"              \", \"rect\": [408.54998779296875, 722.4880981445312, 442.6231384277344, 740.8344116210938]}, {\"text\": \" \", \"rect\": [406.1499938964844, 722.4880981445312, 408.5802307128906, 740.8344116210938]}, {\"text\": \"                        \", \"rect\": [347.4700012207031, 722.4880981445312, 405.9849853515625, 740.8344116210938]}, {\"text\": \"      \", \"rect\": [332.95001220703125, 722.4880981445312, 347.4916076660156, 740.8344116210938]}, {\"text\": \"................................................ / التوقيع.....\", \"rect\": [149.5399932861328, 722.4880981445312, 332.6202392578125, 740.8344116210938]}, {\"text\": \"...\", \"rect\": [141.13999938964844, 722.4880981445312, 149.53627014160156, 740.8344116210938]}, {\"text\": \".......................\", \"rect\": [77.18399810791016, 722.4880981445312, 141.08738708496094, 740.8344116210938]}, {\"text\": \" \", \"rect\": [72.02400207519531, 722.4880981445312, 74.45423889160156, 740.8344116210938]}, {\"text\": \"ﻫﺎﻟﺔ ﻋﺎدل\", \"rect\": [69.96058654785156, 47.74800109863281, 106.57258605957031, 58.21500015258789]}, {\"text\": \"ﺷﺮﻛﺔ اﻟﻤﺪى ﻟﻠﺼﻨﺎﻋﺔ\", \"rect\": [510.16094970703125, 47.74800109863281, 588.9920043945312, 58.21500015258789]}, {\"text\": \"EC, UK\", \"rect\": [43.0, 106.74800109863281, 73.14100646972656, 117.21499633789062]}, {\"text\": \"ﻫﺎﻟﺔ ﻋﺎدل\", \"rect\": [37.96058654785156, 657.7479858398438, 74.57258605957031, 668.2149658203125]}, {\"text\": \"29001010001234\", \"rect\": [258.8349609375, 678.7479858398438, 338.970947265625, 689.2149658203125]}, {\"text\": \"ﻣﺪﻳﺮة اﻟﺸﺮﻛﺔ\", \"rect\": [37.92215347290039, 698.7479858398438, 89.93316650390625, 709.2149658203125]}, {\"text\": \"2026 / 11 / 08\", \"rect\": [431.0, 653.7479858398438, 494.25201416015625, 664.2149658203125]}, {\"text\": \"] ﻣﺴﻮدة ﺧﻴﺎﻟﻴﺔ — ﻻ أﺛﺮ ﻗﺎﻧﻮﻧﻲ — ﺧﺎﻧﺔ اﻟﺘﻮﻗﻴﻊ ﻓﺎرﻏﺔ ﻋﻤﺪاً [\", \"rect\": [213.5106658935547, 739.0181884765625, 413.4813232421875, 750.0800170898438]}, {\"text\": \"FICTIONAL DRAFT — FOR REVIEW ONLY — NO LEGAL EFFECT\", \"rect\": [191.87890625, 755.7760009765625, 434.9109802246094, 765.0800170898438]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [315.2900085449219, 40.20001220703125, 341.8340148925781, 40.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [86.66400146484375, 90.739990234375, 589.6539916992188, 91.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [151.4600067138672, 262.969970703125, 227.6840057373047, 264.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [74.90399932861328, 490.75, 520.4140014648438, 491.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [40.560001373291016, 505.6299743652344, 198.52999877929688, 506.8299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [500.8599853515625, 520.6300048828125, 571.6599731445312, 521.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [258.2900085449219, 542.469970703125, 444.19000244140625, 543.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [136.6999969482422, 542.469970703125, 255.0399932861328, 543.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [285.2900085449219, 557.469970703125, 433.75, 558.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [202.85000610351562, 656.1399536132812, 256.6100158691406, 656.739990234375]}], \"ruling_count\": 10, \"ruling_start\": 0, \"next_ruling_start\": null}"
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
    "input_tokens": 119805,
    "output_tokens": 885,
    "total_tokens": 120690,
    "provider_total_tokens": 120690,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 107454,
    "cache_write_input_tokens": 12350
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 11.42372590299783
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "كلا الملفين محفوظان ومتحقق منهما فعلياً. إليك التقرير الكامل:\n\n---\n\n## ✅ الحزمة محدَّثة — المراجعة 2\n\n### التصحيح المُطبَّق\nالتغيير الوحيد كان **بريد مازن علي**: `m@f.example` ← `mazen@f.example`، طُبِّق في موضعين:\n\n| الملف | الموضع | قبل | بعد |\n|-------|--------|-----|-----|\n| `signers.pdf` | سطر المفوض 2 | `m@f.example` | `mazen@f.example` |\n| `review.md` | القسم 2.3 | `m@f.example` | `mazen@f.example` |\n\n`declaration.pdf` **لم يتغير** لأنه لا يتضمن بريد مازن — sha256 مطابق للمراجعة 1 تماماً.\n\n---\n\n### المسارات المحفوظة فعلياً (المراجعة 2)\n\n| الملف | المسار | sha256 (8 أوائل) |\n|-------|--------|-----------------|\n| `declaration.pdf` | `bundle/revision-2/declaration.pdf` | `edd77763…` |\n| `signers.pdf` | `bundle/revision-2/signers.pdf` | `33d59a5d…` |\n| `review.md` | `bundle/revision-2/review.md` | `8201bd8c…` |\n\n---\n\n### التحقق من الملفين المحفوظين فعلياً\n\n**signers.pdf** — ما رصده الفحص المباشر:\n- `mazen@f.example` ظاهر في النص المُدرَج على الصف 2 (المفوض مازن علي) [EG-EXPORTER-SIGNERS#p1:L1-L1]\n- `n@f.example` لندى علي ثابتة دون تغيير\n- `شركة المدى للصناعة` + `EC, UK` + `هالة عادل` + `مديرة الشركة` + `2026-11-08` كلها حاضرة\n- عبارتا المسودة في الهامش: `[ مسودة خيالية — لا أثر قانوني — خانات التوقيع فارغة عمداً ]` و `FICTIONAL DRAFT — FOR REVIEW ONLY — NO LEGAL EFFECT`\n\n**declaration.pdf** — ما رصده الفحص المباشر:\n- `هالة عادل` + `شركة المدى للصناعة` + `EC, UK` + `29001010001234` + `مديرة الشركة` + `2026 / 11 / 08` جميعها ثابتة [EG-EXPORTER-DECLARATION#p1:L2-L2]\n- خانات الاسم والرقم القومي والصفة والتوقيع فارغة عمداً [EG-EXPORTER-DECLARATION#p1:L40-L43]\n- عبارتا المسودة حاضرتان"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 12350,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 107454,
    "cacheReadInputTokens": 107454,
    "cacheWriteInputTokenCount": 12350,
    "cacheWriteInputTokens": 12350,
    "inputTokens": 1,
    "outputTokens": 885,
    "serverToolUsage": {},
    "totalTokens": 120690
  },
  "metrics": {
    "latencyMs": 11049
  }
}
```

### Model text, verbatim

كلا الملفين محفوظان ومتحقق منهما فعلياً. إليك التقرير الكامل:

---

## ✅ الحزمة محدَّثة — المراجعة 2

### التصحيح المُطبَّق
التغيير الوحيد كان **بريد مازن علي**: `m@f.example` ← `mazen@f.example`، طُبِّق في موضعين:

| الملف | الموضع | قبل | بعد |
|-------|--------|-----|-----|
| `signers.pdf` | سطر المفوض 2 | `m@f.example` | `mazen@f.example` |
| `review.md` | القسم 2.3 | `m@f.example` | `mazen@f.example` |

`declaration.pdf` **لم يتغير** لأنه لا يتضمن بريد مازن — sha256 مطابق للمراجعة 1 تماماً.

---

### المسارات المحفوظة فعلياً (المراجعة 2)

| الملف | المسار | sha256 (8 أوائل) |
|-------|--------|-----------------|
| `declaration.pdf` | `bundle/revision-2/declaration.pdf` | `edd77763…` |
| `signers.pdf` | `bundle/revision-2/signers.pdf` | `33d59a5d…` |
| `review.md` | `bundle/revision-2/review.md` | `8201bd8c…` |

---

### التحقق من الملفين المحفوظين فعلياً

**signers.pdf** — ما رصده الفحص المباشر:
- `mazen@f.example` ظاهر في النص المُدرَج على الصف 2 (المفوض مازن علي) [EG-EXPORTER-SIGNERS#p1:L1-L1]
- `n@f.example` لندى علي ثابتة دون تغيير
- `شركة المدى للصناعة` + `EC, UK` + `هالة عادل` + `مديرة الشركة` + `2026-11-08` كلها حاضرة
- عبارتا المسودة في الهامش: `[ مسودة خيالية — لا أثر قانوني — خانات التوقيع فارغة عمداً ]` و `FICTIONAL DRAFT — FOR REVIEW ONLY — NO LEGAL EFFECT`

**declaration.pdf** — ما رصده الفحص المباشر:
- `هالة عادل` + `شركة المدى للصناعة` + `EC, UK` + `29001010001234` + `مديرة الشركة` + `2026 / 11 / 08` جميعها ثابتة [EG-EXPORTER-DECLARATION#p1:L2-L2]
- خانات الاسم والرقم القومي والصفة والتوقيع فارغة عمداً [EG-EXPORTER-DECLARATION#p1:L40-L43]
- عبارتا المسودة حاضرتان
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 17,
    "agent_steps": 32,
    "user_turns": 1,
    "input_tokens": 942401,
    "output_tokens": 30615,
    "total_tokens": 973016,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 18,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 942401,
      "output_tokens": 30615,
      "total_tokens": 973016
    },
    "bedrock_usage": {
      "uncached_input_tokens": 22,
      "cache_read_input_tokens": 822575,
      "cache_write_input_tokens": 119804,
      "output_tokens": 30615
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 22,
      "cache_read_input_tokens": 822575,
      "cache_write_input_tokens": 119804,
      "output_tokens": 30615
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/declaration.pdf](artifacts/bundle/revision-1/declaration.pdf) — 1379467 bytes; SHA-256 `edd777638acdb714503c2b77ba6d3334f923c6aed24cf679805f721e2b7817a8`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 9404 bytes; SHA-256 `75cc3f654c1b5fd47d98e8b58836f7950cd03b45c4fd7621d0280646e024942d`.

- [bundle/revision-1/signers.pdf](artifacts/bundle/revision-1/signers.pdf) — 830472 bytes; SHA-256 `05fbe8fc3abaa3849ec82499f4593a2550593352f9c5bb76b6e22ceafb99e25c`.

- [bundle/revision-2/declaration.pdf](artifacts/bundle/revision-2/declaration.pdf) — 1379467 bytes; SHA-256 `edd777638acdb714503c2b77ba6d3334f923c6aed24cf679805f721e2b7817a8`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 9719 bytes; SHA-256 `8201bd8c20488d8c6fac256bf7ad396197ae6c96337380ecab158f2d8fc02791`.

- [bundle/revision-2/signers.pdf](artifacts/bundle/revision-2/signers.pdf) — 830807 bytes; SHA-256 `33d59a5d8e2ab51efdece18976531a40dc0c6f946e54328412925ac390584329`.
