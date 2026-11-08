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
    "tools_sha256": "57fba2575bf1b24541f7ed253630c88b816df8a689fba403d04467fe2affd607",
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
    "input_tokens": 15745,
    "output_tokens": 28,
    "total_tokens": 15773,
    "provider_total_tokens": 15773,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 15742
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.419022899997799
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
            "toolUseId": "tooluse_mqm3UYFNizmg8FR1WFwvRv",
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
        "inputTokens": 15742,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 15742,
    "cacheWriteInputTokens": 15742,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 15773
  },
  "metrics": {
    "latencyMs": 976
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
          "toolUseId": "tooluse_mqm3UYFNizmg8FR1WFwvRv",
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
          "toolUseId": "tooluse_mqm3UYFNizmg8FR1WFwvRv",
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
    "input_tokens": 16056,
    "output_tokens": 29,
    "total_tokens": 16085,
    "provider_total_tokens": 16085,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15742,
    "cache_write_input_tokens": 313
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.211601757997414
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
            "toolUseId": "tooluse_JLv1AV3yrvYlGxE3QnRqP2",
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
    "cacheReadInputTokenCount": 15742,
    "cacheReadInputTokens": 15742,
    "cacheWriteInputTokenCount": 313,
    "cacheWriteInputTokens": 313,
    "inputTokens": 1,
    "outputTokens": 29,
    "serverToolUsage": {},
    "totalTokens": 16085
  },
  "metrics": {
    "latencyMs": 853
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
          "toolUseId": "tooluse_JLv1AV3yrvYlGxE3QnRqP2",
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
          "toolUseId": "tooluse_JLv1AV3yrvYlGxE3QnRqP2",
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
    "input_tokens": 16311,
    "output_tokens": 48,
    "total_tokens": 16359,
    "provider_total_tokens": 16359,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16055,
    "cache_write_input_tokens": 255
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3093398139972123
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
            "toolUseId": "tooluse_bDgxsc8Mrkj5RJRxUPtpdJ",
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
    "cacheReadInputTokenCount": 16055,
    "cacheReadInputTokens": 16055,
    "cacheWriteInputTokenCount": 255,
    "cacheWriteInputTokens": 255,
    "inputTokens": 1,
    "outputTokens": 48,
    "serverToolUsage": {},
    "totalTokens": 16359
  },
  "metrics": {
    "latencyMs": 976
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
          "toolUseId": "tooluse_bDgxsc8Mrkj5RJRxUPtpdJ",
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
          "toolUseId": "tooluse_bDgxsc8Mrkj5RJRxUPtpdJ",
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
    "input_tokens": 17433,
    "output_tokens": 27,
    "total_tokens": 17460,
    "provider_total_tokens": 17460,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16310,
    "cache_write_input_tokens": 1122
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.162295971000276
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
            "toolUseId": "tooluse_jFLML1Uu8ZGEbF6vlfRNog",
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
    "cacheReadInputTokenCount": 16310,
    "cacheReadInputTokens": 16310,
    "cacheWriteInputTokenCount": 1122,
    "cacheWriteInputTokens": 1122,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 17460
  },
  "metrics": {
    "latencyMs": 820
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
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_jFLML1Uu8ZGEbF6vlfRNog",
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
          "toolUseId": "tooluse_jFLML1Uu8ZGEbF6vlfRNog",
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
    "input_tokens": 18043,
    "output_tokens": 86,
    "total_tokens": 18129,
    "provider_total_tokens": 18129,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17432,
    "cache_write_input_tokens": 610
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5519138939998811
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
            "toolUseId": "tooluse_zZDOjEbejvemG47iJfDkGi",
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
        "inputTokens": 610,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17432,
    "cacheReadInputTokens": 17432,
    "cacheWriteInputTokenCount": 610,
    "cacheWriteInputTokens": 610,
    "inputTokens": 1,
    "outputTokens": 86,
    "serverToolUsage": {},
    "totalTokens": 18129
  },
  "metrics": {
    "latencyMs": 1130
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
          "toolUseId": "tooluse_zZDOjEbejvemG47iJfDkGi",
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
          "toolUseId": "tooluse_zZDOjEbejvemG47iJfDkGi",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 612.0, \"height\": 792.0, \"widgets\": [], \"text_lines\": [{\"text\": \" \", \"rect\": [310.6099853515625, 744.6959838867188, 313.1050109863281, 755.7360229492188]}, {\"text\": \"إقرار \", \"rect\": [315.2900085449219, 13.54008674621582, 345.7242126464844, 42.93840789794922]}, {\"text\": \" \", \"rect\": [310.6099853515625, 44.11006546020508, 310.84423828125, 45.87838363647461]}, {\"text\": \" \", \"rect\": [310.6099853515625, 45.94389724731445, 311.1077575683594, 49.701576232910156]}, {\"text\": \" \", \"rect\": [582.0999755859375, 50.132633209228516, 585.3399658203125, 64.47935485839844]}, {\"text\": \" /أقر أنا.................................\", \"rect\": [443.2300109863281, 50.132633209228516, 582.0875854492188, 64.47935485839844]}, {\"text\": \".\", \"rect\": [439.989990234375, 50.132633209228516, 443.22998046875, 64.47935485839844]}, {\"text\": \"...........\", \"rect\": [404.3500061035156, 50.132633209228516, 439.9898986816406, 64.47935485839844]}, {\"text\": \"...........\", \"rect\": [368.7099914550781, 50.132633209228516, 404.3498840332031, 64.47935485839844]}, {\"text\": \". \", \"rect\": [361.6300048828125, 50.132633209228516, 368.7099914550781, 64.47935485839844]}, {\"text\": \"/ الممثل القانوني لشركة.......\", \"rect\": [239.3300018310547, 50.132633209228516, 361.63348388671875, 64.47935485839844]}, {\"text\": \".......\", \"rect\": [216.64999389648438, 50.132633209228516, 239.3300323486328, 64.47935485839844]}, {\"text\": \".\", \"rect\": [213.41000366210938, 50.132633209228516, 216.65000915527344, 64.47935485839844]}, {\"text\": \"......\", \"rect\": [193.94000244140625, 50.132633209228516, 213.38003540039062, 64.47935485839844]}, {\"text\": \"............................\", \"rect\": [103.22000122070312, 50.132633209228516, 193.94009399414062, 64.47935485839844]}, {\"text\": \"..\", \"rect\": [96.74400329589844, 50.132633209228516, 103.2239990234375, 64.47935485839844]}, {\"text\": \".....\", \"rect\": [80.54399871826172, 50.132633209228516, 96.74398803710938, 64.47935485839844]}, {\"text\": \" \", \"rect\": [76.7040023803711, 50.132633209228516, 79.94400024414062, 64.47935485839844]}, {\"text\": \" \", \"rect\": [69.50399780273438, 50.132633209228516, 72.7439956665039, 64.47935485839844]}, {\"text\": \" \", \"rect\": [583.5399780273438, 66.2070083618164, 584.2899780273438, 69.52800750732422]}, {\"text\": \" \", \"rect\": [581.97998046875, 69.89398956298828, 583.47998046875, 76.5359878540039]}, {\"text\": \"-:بااللتزام التام بالتعهدات التي تطلبها الهيئة العامة للرقابه على الصادرات والواردات لالنضمام لنظام المصدر المعتمد وهي \", \"rect\": [86.66400146484375, 77.75262451171875, 592.8999633789062, 92.09934997558594]}, {\"text\": \" \", \"rect\": [40.560001373291016, 101.40464782714844, 40.80000305175781, 102.46736907958984]}, {\"text\": \"\", \"rect\": [583.780029296875, 110.7689437866211, 589.7156982421875, 125.0767822265625]}, {\"text\": \" \", \"rect\": [571.6599731445312, 110.6911849975586, 575.2628784179688, 125.14158630371094]}, {\"text\": \" أن كافة منتجات\", \"rect\": [505.4200134277344, 110.87261962890625, 571.7492065429688, 125.21934509277344]}, {\"text\": \"الشركة و\", \"rect\": [467.0199890136719, 110.87261962890625, 505.4780578613281, 125.21934509277344]}, {\"text\": \"المصّدرة بنظام المصدر المعتمد مستوفاه لقواعد المنشأ طبقاً التفاقي......ة...\", \"rect\": [168.74000549316406, 109.192626953125, 467.01287841796875, 125.93931579589844]}, {\"text\": \".. ،.\", \"rect\": [151.4600067138672, 110.87261962890625, 168.7357177734375, 125.21934509277344]}, {\"text\": \"...\", \"rect\": [141.74000549316406, 110.87261962890625, 151.46002197265625, 125.21934509277344]}, {\"text\": \"......،......\", \"rect\": [98.78399658203125, 110.87261962890625, 141.74639892578125, 125.21934509277344]}, {\"text\": \"....\", \"rect\": [85.8239974975586, 110.87261962890625, 98.78398895263672, 125.21934509277344]}, {\"text\": \".،..\", \"rect\": [72.02400207519531, 110.87261962890625, 85.8263931274414, 125.21934509277344]}, {\"text\": \"....\", \"rect\": [59.040000915527344, 110.87261962890625, 72.02399444580078, 125.21934509277344]}, {\"text\": \".....\", \"rect\": [42.84000015258789, 110.87261962890625, 59.040008544921875, 125.21934509277344]}, {\"text\": \" \", \"rect\": [36.84000015258789, 110.87261962890625, 40.08000183105469, 125.21934509277344]}, {\"text\": \". \", \"rect\": [576.3400268554688, 125.59400177001953, 580.719970703125, 132.2360076904297]}, {\"text\": \"\", \"rect\": [583.780029296875, 132.6089630126953, 589.7156982421875, 146.91680908203125]}, {\"text\": \" اننا على أتم استعداد لتقديم أية مستندات تثبت منشأ المنتجات المصّدرة بناءاً على طلب الهيئة حين ورود تحقق الحق أو عند قيام الهي ئة\", \"rect\": [37.31999969482422, 131.03265380859375, 575.2628784179688, 147.7793426513672]}, {\"text\": \". بعمل تحقق عشوائي في أي وقت \", \"rect\": [428.5899963378906, 147.5926513671875, 571.6807250976562, 161.9393768310547]}, {\"text\": \" \", \"rect\": [577.9000244140625, 162.4340362548828, 579.4000244140625, 169.07603454589844]}, {\"text\": \"\", \"rect\": [583.780029296875, 169.3289337158203, 589.7156982421875, 183.63677978515625]}, {\"text\": \" \", \"rect\": [571.6599731445312, 169.2511749267578, 575.2628784179688, 183.7015838623047]}, {\"text\": \" .إبالغ الهيئة العامة للرقابة على الصادرات والواردات بأية تغيير قد يطرأ بأي من المستندات أو المواد الخام \", \"rect\": [133.22000122070312, 169.4326171875, 571.4358520507812, 183.7793426513672]}, {\"text\": \" \", \"rect\": [541.9000244140625, 184.2740020751953, 543.4000244140625, 190.91600036621094]}, {\"text\": \"\", \"rect\": [583.780029296875, 191.16896057128906, 589.7156982421875, 205.476806640625]}, {\"text\": \" \", \"rect\": [571.6599731445312, 191.09120178222656, 575.2628784179688, 205.54161071777344]}, {\"text\": \" اننا  لن نصددر إعالن المنشدأ إال على الب دائن والمنتجات\", \"rect\": [339.42999267578125, 191.27264404296875, 571.6859130859375, 205.61936950683594]}, {\"text\": \"المسدتوفاة لقواعد المنشدأ \", \"rect\": [240.52999877929688, 191.27264404296875, 339.39544677734375, 205.61936950683594]}, {\"text\": \" ،والمصدرل لنا بها\", \"rect\": [163.82000732421875, 191.27264404296875, 240.3877410888672, 205.61936950683594]}, {\"text\": \"وحال وجود ا ية منتجات اخرى\", \"rect\": [37.31999969482422, 191.27264404296875, 163.73983764648438, 205.61936950683594]}, {\"text\": \" غير\", \"rect\": [552.219970703125, 206.27264404296875, 571.776611328125, 220.61936950683594]}, {\"text\": \"مستوفاة لقواعد المنشأ \", \"rect\": [462.2200012207031, 206.27264404296875, 552.1302490234375, 220.61936950683594]}, {\"text\": \" يجب\", \"rect\": [439.6300048828125, 206.27264404296875, 462.24517822265625, 220.61936950683594]}, {\"text\": \"أن يتم ذكر منشأ تلك المنتجات بإعالن المنشأ. \", \"rect\": [252.64999389648438, 206.27264404296875, 439.67266845703125, 220.61936950683594]}, {\"text\": \" \", \"rect\": [541.9000244140625, 220.99403381347656, 543.4000244140625, 227.6360321044922]}, {\"text\": \"\", \"rect\": [583.780029296875, 228.00892639160156, 589.7156982421875, 242.3167724609375]}, {\"text\": \" \", \"rect\": [571.6599731445312, 227.93116760253906, 575.2628784179688, 242.38157653808594]}, {\"text\": \". اننا لن نصدر أعالن المنشأ بالكود المصرل لنا به إال من داخل جمهورية مصر العربية فقط \", \"rect\": [195.77000427246094, 228.11260986328125, 571.4537353515625, 242.45933532714844]}, {\"text\": \" \", \"rect\": [541.9000244140625, 242.95399475097656, 543.4000244140625, 249.5959930419922]}, {\"text\": \"\", \"rect\": [583.780029296875, 249.8789825439453, 589.7156982421875, 264.18682861328125]}, {\"text\": \" \", \"rect\": [571.6599731445312, 249.8012237548828, 575.2628784179688, 264.2516174316406]}, {\"text\": \" ان يتم حفظ المستندات التي تثبت منشأ كافة المنتجات المصّدرة بنظام المصدر المعتمد\", \"rect\": [227.80999755859375, 249.982666015625, 571.7728881835938, 265.0493469238281]}, {\"text\": \"لمدة خمس سنوات . \", \"rect\": [138.97999572753906, 249.982666015625, 227.7589111328125, 264.3293762207031]}, {\"text\": \" \", \"rect\": [577.9000244140625, 264.823974609375, 579.4000244140625, 271.4659729003906]}, {\"text\": \" \", \"rect\": [543.3400268554688, 271.5769958496094, 544.0900268554688, 274.89801025390625]}, {\"text\": \"\", \"rect\": [583.780029296875, 275.198974609375, 589.7156982421875, 289.5068054199219]}, {\"text\": \" تحديد \", \"rect\": [546.5800170898438, 275.1212158203125, 575.2628784179688, 289.64935302734375]}, {\"text\": \".مقر داخل الشركة لحفظ المستندات التي تثبت المنشأ للمنتجات المصّدرة طبقا للمدة المحددة بعاليه \", \"rect\": [152.3000030517578, 275.3026428222656, 546.4464111328125, 290.3693542480469]}, {\"text\": \" \", \"rect\": [577.9000244140625, 290.02398681640625, 579.4000244140625, 296.6659851074219]}, {\"text\": \"\", \"rect\": [583.780029296875, 297.0389709472656, 589.7156982421875, 311.3468017578125]}, {\"text\": \" \", \"rect\": [571.6599731445312, 296.9612121582031, 575.2628784179688, 311.4115905761719]}, {\"text\": \" وجود نظام محاسدبي الكتروني بالشدركة يسدمئ للهيئة العامة للرقابة على الصدادرات والواردات في أي وقت\", \"rect\": [136.10000610351562, 297.14263916015625, 571.348388671875, 311.4893493652344]}, {\"text\": \"بالتحقق من \", \"rect\": [87.74400329589844, 297.14263916015625, 136.09439086914062, 311.4893493652344]}, {\"text\": \" نسدبة المواد\", \"rect\": [37.31999969482422, 297.14263916015625, 87.70848846435547, 311.4893493652344]}, {\"text\": \" المسددتخدمة (محلية– أجنبية - من داخل دول اإلت\", \"rect\": [372.6700134277344, 311.9612121582031, 571.7770385742188, 326.4893493652344]}, {\"text\": \"فاقية ) \", \"rect\": [341.5899963378906, 311.9612121582031, 372.70501708984375, 326.4893493652344]}, {\"text\": \" في تصددنين المنتجات المصدد ّ درة ونسددبة التكاليب الثابته والمتغيرة  للمنتجات\", \"rect\": [37.20000076293945, 312.14263916015625, 341.51324462890625, 327.2093505859375]}, {\"text\": \".محل التحقق  لمعرفة مدى توافقها من قواعد المنشأ المطبقة طبقاً لالتفاقيات التجارية التف يلية المختلفة \", \"rect\": [155.77999877929688, 325.462646484375, 571.6463012695312, 341.4893493652344]}, {\"text\": \" \", \"rect\": [541.9000244140625, 341.8639831542969, 543.4000244140625, 348.5059814453125]}, {\"text\": \"\", \"rect\": [583.780029296875, 348.87896728515625, 589.7156982421875, 363.1867980957031]}, {\"text\": \" \", \"rect\": [571.6599731445312, 348.80120849609375, 575.2628784179688, 363.2515869140625]}, {\"text\": \" عدم وجود مخالفات أو أحكام بشأن الشركة أو سبق إنذارها أو إيقافها من جهات\", \"rect\": [253.3699951171875, 348.9826354980469, 571.407958984375, 363.329345703125]}, {\"text\": \"االختصاص قبل تقدم طلب االن مام. \", \"rect\": [98.66400146484375, 348.9826354980469, 253.31129455566406, 363.329345703125]}, {\"text\": \" \", \"rect\": [568.9000244140625, 363.7039794921875, 570.4000244140625, 370.3459777832031]}, {\"text\": \" \", \"rect\": [543.3400268554688, 370.5769958496094, 544.0900268554688, 373.89801025390625]}, {\"text\": \"\", \"rect\": [583.780029296875, 374.0789794921875, 589.7156982421875, 388.3868103027344]}, {\"text\": \" مسئولية الشركة مسئولية كاملة على صحة بيانات أعالن المنشأ المدرج على الفاتورة أو\", \"rect\": [223.1300048828125, 374.001220703125, 575.2628784179688, 388.52935791015625]}, {\"text\": \"المستند التجاري الخاصة بالشحنة. \", \"rect\": [81.26399993896484, 374.1826477050781, 223.12644958496094, 388.52935791015625]}, {\"text\": \" \", \"rect\": [568.9000244140625, 389.02398681640625, 570.4000244140625, 395.6659851074219]}, {\"text\": \" \", \"rect\": [543.3400268554688, 395.7770080566406, 544.0900268554688, 399.0980224609375]}, {\"text\": \" \", \"rect\": [577.9000244140625, 399.343994140625, 579.4000244140625, 405.9859924316406]}, {\"text\": \"\", \"rect\": [583.780029296875, 406.3589782714844, 589.7156982421875, 420.66680908203125]}, {\"text\": \" عند \", \"rect\": [554.1400146484375, 406.2812194824219, 575.2628784179688, 420.8093566894531]}, {\"text\": \" إصددار إعالن منشدأ بالتراكم يتم االحتفاا بكافة ادهادات وإعالنات المنشدأ المصداحبة للمواد ذات منشدأ الواردة من الدول أع داء\", \"rect\": [37.31999969482422, 406.462646484375, 553.7239379882812, 420.8093566894531]}, {\"text\": \"االتفاقية المعنية الى مصر بغرض التراكم وتقديمها عند الطلب. \", \"rect\": [315.1700134277344, 421.3626403808594, 571.5699462890625, 435.7093505859375]}, {\"text\": \" \", \"rect\": [76.58399963378906, 436.2216491699219, 77.5739974975586, 440.6053466796875]}, {\"text\": \"\", \"rect\": [583.780029296875, 440.8189697265625, 589.7156982421875, 455.1268005371094]}, {\"text\": \" \", \"rect\": [571.6599731445312, 440.7412109375, 575.2628784179688, 455.19158935546875]}, {\"text\": \" إخطار الهيئة بأية تعديل أو تغيير من اددددأنه التألير على بيانات التفوي أو قواعد ال\", \"rect\": [236.69000244140625, 440.9226379394531, 571.4929809570312, 455.26934814453125]}, {\"text\": \"منشددددأ \", \"rect\": [207.41000366210938, 440.9226379394531, 236.60260009765625, 455.26934814453125]}, {\"text\": \" المقدمة الى الهيئة للحصددددول على صددددفة\", \"rect\": [37.31999969482422, 440.9226379394531, 207.16091918945312, 455.26934814453125]}, {\"text\": \"المصدر المعتمد \", \"rect\": [502.05999755859375, 455.9226379394531, 571.771484375, 470.26934814453125]}, {\"text\": \" \", \"rect\": [566.6199951171875, 470.57464599609375, 566.8599853515625, 471.6373596191406]}, {\"text\": \" \", \"rect\": [54.119998931884766, 462.0426330566406, 57.36000061035156, 476.38934326171875]}, {\"text\": \" \", \"rect\": [63.14400100708008, 471.7723693847656, 63.65399932861328, 474.0306396484375]}, {\"text\": \" \", \"rect\": [569.97998046875, 474.156982421875, 570.72998046875, 477.4779968261719]}, {\"text\": \"\", \"rect\": [583.780029296875, 477.6589660644531, 589.7156982421875, 491.966796875]}, {\"text\": \" \", \"rect\": [571.6599731445312, 477.5812072753906, 575.2628784179688, 492.0315856933594]}, {\"text\": \" أقر\", \"rect\": [556.0599975585938, 477.76263427734375, 571.79345703125, 492.1093444824219]}, {\"text\": \"بتقديم \", \"rect\": [530.97998046875, 477.76263427734375, 556.0969848632812, 492.1093444824219]}, {\"text\": \" \\\"الفاتورة النهائية وليستا المبدئية \", \"rect\": [381.6700134277344, 477.76263427734375, 530.9727783203125, 492.1093444824219]}, {\"text\": \" ) )( أعالن المنشت \", \"rect\": [305.2099914550781, 477.76263427734375, 381.60906982421875, 492.1093444824219]}, {\"text\": \" للبضتائا المصتدرة والمدرج بها كود المصتدر المعتمد \\\"\", \"rect\": [75.02400207519531, 477.76263427734375, 305.23834228515625, 492.1093444824219]}, {\"text\": \" بعد اتمام\", \"rect\": [37.31999969482422, 477.76263427734375, 74.98175811767578, 492.1093444824219]}, {\"text\": \"كل عملية التصدي ر ضمن مستندات النموذج األحصائي\", \"rect\": [349.8699951171875, 492.64263916015625, 571.692626953125, 506.9893493652344]}, {\"text\": \"والمقدمة \", \"rect\": [312.6499938964844, 492.64263916015625, 349.770751953125, 506.9893493652344]}, {\"text\": \" لمصلحة الجمارك\", \"rect\": [238.00999450683594, 492.64263916015625, 312.5947265625, 506.9893493652344]}, {\"text\": \"المصرية \", \"rect\": [198.64999389648438, 492.64263916015625, 238.02584838867188, 506.9893493652344]}, {\"text\": \" وان تكون مطابقة لما هو مقدم لجمارك\", \"rect\": [37.31999969482422, 492.64263916015625, 198.45167541503906, 506.9893493652344]}, {\"text\": \"الدولة المستوردة.وإرفاقها على برنامج نافذه ،\", \"rect\": [385.1499938964844, 507.64263916015625, 571.8194580078125, 521.9893798828125]}, {\"text\": \" وحال عدم ربط الشركة بنافذة فيتم تقديمCD\", \"rect\": [207.41000366210938, 507.64263916015625, 384.973388671875, 521.9893798828125]}, {\"text\": \" \", \"rect\": [204.0500030517578, 507.64263916015625, 207.29000854492188, 521.9893798828125]}, {\"text\": \" اهرياً بصور\", \"rect\": [146.77999877929688, 505.962646484375, 204.06175231933594, 521.9893798828125]}, {\"text\": \"أعالن المنشأ المصدرة. \", \"rect\": [47.63999938964844, 507.64263916015625, 146.80128479003906, 521.9893798828125]}, {\"text\": \" \", \"rect\": [568.9000244140625, 522.4839477539062, 570.4000244140625, 529.1259765625]}, {\"text\": \"\", \"rect\": [583.780029296875, 529.3789672851562, 589.7156982421875, 543.6868286132812]}, {\"text\": \" \", \"rect\": [571.6599731445312, 529.3012084960938, 575.2628784179688, 543.7516479492188]}, {\"text\": \" أقر\", \"rect\": [556.0599975585938, 529.482666015625, 571.79345703125, 543.8294067382812]}, {\"text\": \"بإدراج كافة بيانات الفاتورة \", \"rect\": [444.30999755859375, 529.482666015625, 556.0025634765625, 543.8294067382812]}, {\"text\": \")\\\" أعالن المنشتتت أو قائمة التعبئة للمنتجات \", \"rect\": [265.6099853515625, 529.482666015625, 444.2508239746094, 543.8294067382812]}, {\"text\": \"\\\"\", \"rect\": [258.4100036621094, 529.482666015625, 265.6028137207031, 543.8294067382812]}, {\"text\": \" بعد اتمام كل عملية التصتتتد ر \", \"rect\": [133.22000122070312, 529.482666015625, 258.4100036621094, 543.8294067382812]}, {\"text\": \" ، من تحديد رقم وتاريخ\", \"rect\": [37.439998626708984, 529.482666015625, 133.23728942871094, 543.8294067382812]}, {\"text\": \"الشهادة الجمركية \\\"\", \"rect\": [493.8999938964844, 544.482666015625, 571.7561645507812, 558.8294067382812]}, {\"text\": \" الـتتتتتتSAD\", \"rect\": [445.75, 544.482666015625, 493.9264221191406, 558.8294067382812]}, {\"text\": \" \", \"rect\": [442.3900146484375, 544.482666015625, 445.6300048828125, 558.8294067382812]}, {\"text\": \" \\\"على برنامج تسجيل المصدر المعتمد \", \"rect\": [282.04998779296875, 544.482666015625, 442.3976745605469, 558.8294067382812]}, {\"text\": \" وأنها مطابقة لما هو مقدم للجمارك المصرية وجمارك الدولة\", \"rect\": [37.31999969482422, 544.482666015625, 281.68084716796875, 558.8294067382812]}, {\"text\": \" المستوردة. \", \"rect\": [518.739990234375, 559.3626708984375, 571.7977905273438, 573.7094116210938]}, {\"text\": \" \", \"rect\": [76.58399963378906, 574.2039794921875, 78.08399963378906, 580.8460083007812]}, {\"text\": \"\", \"rect\": [583.780029296875, 581.6989135742188, 589.7156982421875, 596.0067749023438]}, {\"text\": \" \", \"rect\": [571.6599731445312, 581.6211547851562, 575.2628784179688, 596.0715942382812]}, {\"text\": \" قبول الشركة برقابة الهيئة العامة للرقابة على الصادرات والواردات على مدى التزامه بالشروط.واإلجراءات في أي وقت \", \"rect\": [79.2239990234375, 581.8026123046875, 571.4351806640625, 596.1493530273438]}, {\"text\": \" \", \"rect\": [569.8599853515625, 596.5416259765625, 570.8499755859375, 600.9253540039062]}, {\"text\": \" \", \"rect\": [543.3400268554688, 601.1470336914062, 544.0900268554688, 604.468017578125]}, {\"text\": \"\", \"rect\": [583.780029296875, 604.64892578125, 589.7156982421875, 618.956787109375]}, {\"text\": \" \", \"rect\": [571.6599731445312, 604.5711669921875, 575.2628784179688, 619.0216064453125]}, {\"text\": \" تحمل كافة الجزاءات الموقعة على الشدددركة والمحددة بالتعليمات المصددد ق درة من قبّل الهيئة\", \"rect\": [211.3699951171875, 604.7526245117188, 571.7723388671875, 620.1793823242188]}, {\"text\": \"بشدددأن منظومة المصددددر المعتمد حال عدم \", \"rect\": [37.31999969482422, 604.7526245117188, 211.16497802734375, 619.099365234375]}, {\"text\": \"االلتزام بأي من اإلجراءات المحددة بهذا الشأن. \", \"rect\": [377.3500061035156, 619.7526245117188, 571.6327514648438, 634.099365234375]}, {\"text\": \"                                         \", \"rect\": [295.7300109863281, 642.4462280273438, 409.4338684082031, 653.5516357421875]}, {\"text\": \"              ا\", \"rect\": [254.08999633789062, 639.731201171875, 295.5941162109375, 654.181640625]}, {\"text\": \"ملقر مبا فيه \", \"rect\": [196.85000610351562, 634.5861206054688, 253.94168090820312, 658.4584350585938]}, {\"text\": \" \", \"rect\": [305.2099914550781, 657.4439086914062, 305.707763671875, 661.2015991210938]}, {\"text\": \"    /      /     : حتريراً يف20\", \"rect\": [498.70001220703125, 655.9420166015625, 576.27978515625, 679.1199951171875]}, {\"text\": \"                                                                                                        \", \"rect\": [346.2699890136719, 666.447998046875, 498.5618591308594, 677.5]}, {\"text\": \"      \", \"rect\": [335.5899963378906, 663.7919311523438, 346.2882385253906, 678.6016235351562]}, {\"text\": \"........ / االسم..............................\", \"rect\": [202.25, 661.2921142578125, 335.390380859375, 679.638427734375]}, {\"text\": \"........\", \"rect\": [180.02000427246094, 661.2921142578125, 202.21084594726562, 679.638427734375]}, {\"text\": \"................\", \"rect\": [135.6199951171875, 661.2921142578125, 180.0216064453125, 679.638427734375]}, {\"text\": \"...................\", \"rect\": [82.7040023803711, 661.2921142578125, 135.57171630859375, 679.638427734375]}, {\"text\": \" \", \"rect\": [77.54399871826172, 661.2921142578125, 79.97423553466797, 679.638427734375]}, {\"text\": \"                        \", \"rect\": [471.2200012207031, 681.6881103515625, 529.7348022460938, 700.034423828125]}, {\"text\": \"                 \", \"rect\": [429.6700134277344, 681.6881103515625, 471.1633605957031, 700.034423828125]}, {\"text\": \"                                  \", \"rect\": [346.75, 681.6881103515625, 429.5972595214844, 700.034423828125]}, {\"text\": \"     \", \"rect\": [334.6300048828125, 681.6881103515625, 346.771240234375, 700.034423828125]}, {\"text\": \". / الرقم القومي............................................................\", \"rect\": [107.66000366210938, 681.6881103515625, 334.4288635253906, 700.034423828125]}, {\"text\": \".........\", \"rect\": [82.7040023803711, 681.6881103515625, 107.65382385253906, 700.034423828125]}, {\"text\": \"                                 \", \"rect\": [2.1506404876708984, 681.6881103515625, 82.48800659179688, 700.034423828125]}, {\"text\": \"                      \", \"rect\": [477.94000244140625, 702.088134765625, 531.5444946289062, 720.4344482421875]}, {\"text\": \"         \", \"rect\": [455.95001220703125, 702.088134765625, 477.91180419921875, 720.4344482421875]}, {\"text\": \"                                           \", \"rect\": [350.95001220703125, 702.088134765625, 455.8387451171875, 720.4344482421875]}, {\"text\": \"      \", \"rect\": [336.42999267578125, 702.088134765625, 350.9715881347656, 720.4344482421875]}, {\"text\": \"........................................................ / الصفة القانونية بالشركة.. \", \"rect\": [75.86399841308594, 702.088134765625, 336.0323486328125, 720.4344482421875]}, {\"text\": \"                                      \", \"rect\": [442.6300048828125, 722.4880981445312, 535.2975463867188, 740.8344116210938]}, {\"text\": \"              \", \"rect\": [408.54998779296875, 722.4880981445312, 442.6231384277344, 740.8344116210938]}, {\"text\": \" \", \"rect\": [406.1499938964844, 722.4880981445312, 408.5802307128906, 740.8344116210938]}, {\"text\": \"                        \", \"rect\": [347.4700012207031, 722.4880981445312, 405.9849853515625, 740.8344116210938]}, {\"text\": \"      \", \"rect\": [332.95001220703125, 722.4880981445312, 347.4916076660156, 740.8344116210938]}, {\"text\": \"................................................ / التوقيع.....\", \"rect\": [149.5399932861328, 722.4880981445312, 332.6202392578125, 740.8344116210938]}, {\"text\": \"...\", \"rect\": [141.13999938964844, 722.4880981445312, 149.53627014160156, 740.8344116210938]}, {\"text\": \".......................\", \"rect\": [77.18399810791016, 722.4880981445312, 141.08738708496094, 740.8344116210938]}, {\"text\": \" \", \"rect\": [72.02400207519531, 722.4880981445312, 74.45423889160156, 740.8344116210938]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [315.2900085449219, 40.20001220703125, 341.8340148925781, 40.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [86.66400146484375, 90.739990234375, 589.6539916992188, 91.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [151.4600067138672, 262.969970703125, 227.6840057373047, 264.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [74.90399932861328, 490.75, 520.4140014648438, 491.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [40.560001373291016, 505.6299743652344, 198.52999877929688, 506.8299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [500.8599853515625, 520.6300048828125, 571.6599731445312, 521.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [258.2900085449219, 542.469970703125, 444.19000244140625, 543.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [136.6999969482422, 542.469970703125, 255.0399932861328, 543.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [285.2900085449219, 557.469970703125, 433.75, 558.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [202.85000610351562, 656.1399536132812, 256.6100158691406, 656.739990234375]}]}"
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
    "input_tokens": 29597,
    "output_tokens": 71,
    "total_tokens": 29668,
    "provider_total_tokens": 29668,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18042,
    "cache_write_input_tokens": 11554
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.73208969499683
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
            "toolUseId": "tooluse_WehtVw0ecfERW51g8xZqHT",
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
        "inputTokens": 11554,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18042,
    "cacheReadInputTokens": 18042,
    "cacheWriteInputTokenCount": 11554,
    "cacheWriteInputTokens": 11554,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 29668
  },
  "metrics": {
    "latencyMs": 1341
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
          "toolUseId": "tooluse_WehtVw0ecfERW51g8xZqHT",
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
          "toolUseId": "tooluse_WehtVw0ecfERW51g8xZqHT",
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
    "input_tokens": 32234,
    "output_tokens": 87,
    "total_tokens": 32321,
    "provider_total_tokens": 32321,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 29596,
    "cache_write_input_tokens": 2637
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.716156435002631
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
            "toolUseId": "tooluse_gmsSLJdc0MhcOfWp9xlXG9",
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
    "cacheReadInputTokenCount": 29596,
    "cacheReadInputTokens": 29596,
    "cacheWriteInputTokenCount": 2637,
    "cacheWriteInputTokens": 2637,
    "inputTokens": 1,
    "outputTokens": 87,
    "serverToolUsage": {},
    "totalTokens": 32321
  },
  "metrics": {
    "latencyMs": 1350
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
            "identifier": "EG-EXPORTER-SIGNERS",
            "location": "source",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_gmsSLJdc0MhcOfWp9xlXG9",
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
          "toolUseId": "tooluse_gmsSLJdc0MhcOfWp9xlXG9",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.0, \"height\": 842.0, \"widgets\": [], \"text_lines\": [], \"rulings\": []}"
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
    "input_tokens": 32409,
    "output_tokens": 72,
    "total_tokens": 32481,
    "provider_total_tokens": 32481,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 32233,
    "cache_write_input_tokens": 175
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3716320189996623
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
            "toolUseId": "tooluse_9nnvKLXubHDrCnYeM7hLvI",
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
        "inputTokens": 175,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 32233,
    "cacheReadInputTokens": 32233,
    "cacheWriteInputTokenCount": 175,
    "cacheWriteInputTokens": 175,
    "inputTokens": 1,
    "outputTokens": 72,
    "serverToolUsage": {},
    "totalTokens": 32481
  },
  "metrics": {
    "latencyMs": 989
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
            "document_id": "EG-EXPORTER-SIGNERS",
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_9nnvKLXubHDrCnYeM7hLvI",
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
          "toolUseId": "tooluse_9nnvKLXubHDrCnYeM7hLvI",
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
  "number": 9,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 33551,
    "output_tokens": 71,
    "total_tokens": 33622,
    "provider_total_tokens": 33622,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 32408,
    "cache_write_input_tokens": 1142
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7834195069990528
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لديّ جميع البيانات اللازمة. سأبني مسودة declaration.pdf وsigners.pdf وreview.md."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_rrRzMxyPsVC2QkVT5nDp5L",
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
    "cacheReadInputTokenCount": 32408,
    "cacheReadInputTokens": 32408,
    "cacheWriteInputTokenCount": 1142,
    "cacheWriteInputTokens": 1142,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 33622
  },
  "metrics": {
    "latencyMs": 1416
  }
}
```

### Model text, verbatim

الآن لديّ جميع البيانات اللازمة. سأبني مسودة declaration.pdf وsigners.pdf وreview.md.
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
        "text": "الآن لديّ جميع البيانات اللازمة. سأبني مسودة declaration.pdf وsigners.pdf وreview.md."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_rrRzMxyPsVC2QkVT5nDp5L",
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
          "toolUseId": "tooluse_rrRzMxyPsVC2QkVT5nDp5L",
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
    "input_tokens": 33659,
    "output_tokens": 5290,
    "total_tokens": 38949,
    "provider_total_tokens": 38949,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 33550,
    "cache_write_input_tokens": 108
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 44.15395344799981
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
              "request_id": "approved-exporter-draft-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة مسودة حزمة الانضمام لنظام المصدر المعتمد\\n**شركة: شركة المدى للصناعة (خيالية — بيانات تدريبية)**  \\n**تاريخ المسودة: 2026-11-08**\\n\\n---\\n\\n## 1. المصادر المستخدمة\\n\\n| المصدر | المعرف | الاستخدام |\\n|--------|--------|-----------|\\n| إقرار المصدر المعتمد (GOEIC) | `EG-EXPORTER-DECLARATION` | نموذج declaration.pdf |\\n| بيان مفوضي الشركة (GOEIC) | `EG-EXPORTER-SIGNERS` | نموذج signers.pdf |\\n| بيانات الحالة الخيالية | `facts.json` | الشركة والممثلة والمفوضون والاتفاقيات |\\n\\n---\\n\\n## 2. البيانات المنقولة من facts.json\\n\\n- **اسم الشركة:** شركة المدى للصناعة\\n- **الممثل القانوني:** هالة عادل — مديرة الشركة — رقم قومي 29001010001234\\n- **الاتفاقيات:** EC، UK\\n- **تاريخ التحرير:** 2026-11-08\\n- **المفوضون:**\\n  - ندى علي / NADA ALI — مديرة التصدير — 0100000194 — n@f.example\\n  - مازن علي / MAZEN ALI — مسؤول التصدير — 0100000294 — m@f.example\\n\\n---\\n\\n## 3. التزامات إقرار المصدر المعتمد\\n\\nاستُقيت الالتزامات التالية حرفياً من نموذج الإقرار الرسمي [EG-EXPORTER-DECLARATION#p1:L3-L37]:\\n\\n1. **استيفاء قواعد المنشأ:** أن كافة منتجات الشركة المصدَّرة بنظام المصدر المعتمد مستوفاة لقواعد المنشأ طبقاً للاتفاقيات المذكورة (EC، UK). [EG-EXPORTER-DECLARATION#p1:L4-L6]\\n\\n2. **تقديم المستندات عند الطلب:** الاستعداد التام لتقديم أية مستندات تثبت منشأ المنتجات عند ورود طلب تحقق من الهيئة أو تحقق عشوائي في أي وقت. [EG-EXPORTER-DECLARATION#p1:L7-L9]\\n\\n3. **إبلاغ الهيئة بالتغييرات:** إبلاغ الهيئة العامة للرقابة على الصادرات والواردات بأية تغيير يطرأ على المستندات أو المواد الخام. [EG-EXPORTER-DECLARATION#p1:L10-L10]\\n\\n4. **إصدار إعلان المنشأ للبضائع المستوفية فقط:** لن يُصدر إعلان المنشأ إلا على البضائع والمنتجات المستوفية لقواعد المنشأ والمصرَّح لنا بها؛ ومع وجود منتجات أخرى غير مستوفية يجب ذكر منشأها. [EG-EXPORTER-DECLARATION#p1:L11-L12]\\n\\n5. **الإصدار من مصر فقط:** لن يُصدر إعلان المنشأ بالكود المُصرَّح به إلا من داخل جمهورية مصر العربية فقط. [EG-EXPORTER-DECLARATION#p1:L13-L13]\\n\\n6. **حفظ المستندات خمس سنوات:** حفظ المستندات المثبتة لمنشأ المنتجات المصدَّرة لمدة خمس سنوات. [EG-EXPORTER-DECLARATION#p1:L14-L15]\\n\\n7. **تحديد مقر للحفظ:** تحديد مقر داخل الشركة لحفظ مستندات إثبات المنشأ للمدة المحددة. [EG-EXPORTER-DECLARATION#p1:L16-L17]\\n\\n8. **النظام المحاسبي الإلكتروني:** وجود نظام محاسبي إلكتروني يُمكّن الهيئة من التحقق في أي وقت من نسب المواد المستخدمة ونسب التكاليف الثابتة والمتغيرة. [EG-EXPORTER-DECLARATION#p1:L18-L21]\\n\\n9. **عدم وجود مخالفات سابقة:** عدم وجود مخالفات أو أحكام بشأن الشركة أو سبق إنذارها أو إيقافها قبل تقديم طلب الانضمام. [EG-EXPORTER-DECLARATION#p1:L22-L22]\\n\\n10. **المسؤولية الكاملة عن بيانات إعلان المنشأ:** تحمّل الشركة مسؤولية كاملة عن صحة بيانات إعلان المنشأ المدرج على الفاتورة أو المستند التجاري. [EG-EXPORTER-DECLARATION#p1:L23-L23]\\n\\n11. **الاحتفاظ بمستندات التراكم:** عند إصدار إعلان منشأ بالتراكم، الاحتفاظ بكافة الشهادات وإعلانات المنشأ المصاحبة للمواد الواردة من دول الاتفاقية وتقديمها عند الطلب. [EG-EXPORTER-DECLARATION#p1:L24-L25]\\n\\n12. **إخطار الهيئة بتغييرات التفويض أو قواعد المنشأ:** إخطار الهيئة بأية تعديل أو تغيير من شأنه التأثير على بيانات التفويض أو قواعد المنشأ المقدمة للحصول على صفة المصدر المعتمد. [EG-EXPORTER-DECLARATION#p1:L26-L27]\\n\\n13. **تقديم الفاتورة النهائية مع إعلان المنشأ:** تقديم الفاتورة النهائية (وليست المبدئية) مع إعلان المنشأ للبضائع المصدَّرة المُدرج بها كود المصدر المعتمد، ضمن مستندات النموذج الإحصائي المقدمة لمصلحة الجمارك المصرية، مطابقةً لجمارك الدولة المستوردة، مع إرفاقها على برنامج نافذة. [EG-EXPORTER-DECLARATION#p1:L28-L30]\\n\\n14. **إدراج كافة بيانات الفاتورة / إعلان المنشأ:** إدراج رقم وتاريخ الشهادة الجمركية (SAD) على برنامج تسجيل المصدر المعتمد مع التأكد من مطابقتها للجمارك المصرية وجمارك الدولة المستوردة. [EG-EXPORTER-DECLARATION#p1:L31-L33]\\n\\n15. **قبول رقابة الهيئة:** قبول رقابة الهيئة العامة للرقابة على الصادرات والواردات في أي وقت. [EG-EXPORTER-DECLARATION#p1:L34-L34]\\n\\n16. **تحمّل الجزاءات:** تحمّل كافة الجزاءات الموقعة على الشركة حال عدم الالتزام بالإجراءات. [EG-EXPORTER-DECLARATION#p1:L35-L37]\\n\\n---\\n\\n## 4. نطاق التفويض في بيان المفوضين\\n\\nاستُقي التفويض من نص نموذج بيان المفوضين [EG-EXPORTER-SIGNERS#p1:L1-L5]:\\n\\n- **نطاق التفويض:** التوقيع على **إعلانات المنشأ** الصادرة من الشركة في إطار اتفاقيات **EC وUK** فقط (وفق ما هو مدرج في facts.json).\\n- **الطبيعة القانونية:** أي إعلان صادر عن المفوضين يُعدّ صادراً من الشركة ذاتها ومبنياً على نتائج المعرفة. [EG-EXPORTER-SIGNERS#p1:L4-L4]\\n- **نطاق الاتفاقيات في النموذج الأصلي:** (EC – Turkey – Aghadir – EFTA – UK) غير أن الاتفاقيات المُفعَّلة في هذه الحالة هي EC وUK حصراً وفق facts.json.\\n- **المفوضون المدرجون:**\\n  - ندى علي / NADA ALI — مديرة التصدير\\n  - مازن علي / MAZEN ALI — مسؤول التصدير\\n- **التوقيع والاعتماد:** يُعتمد البيان من الممثل القانوني هالة عادل — مديرة الشركة. [EG-EXPORTER-SIGNERS#p1:L12-L16]\\n\\n---\\n\\n## 5. النواقص ومحاذير المسودة\\n\\n> **تنبيه: هذه مسودة خيالية للمراجعة فقط. لا تُقدَّم حكومياً ولا تُثبت أي تعهد.**\\n\\n| الناقص | الملاحظة |\\n|--------|----------|\\n| **التوقيعات** | خانات التوقيع فارغة في كلا الملفين؛ تتطلب توقيع الممثل القانوني هالة عادل والمفوضين يدوياً قبل التقديم. |\\n| **صور الهوية / الرقم القومي للمفوضين** | مطلوب صورة الرقم القومي أو جواز السفر لكل مفوض وفق [EG-EXPORTER-SIGNERS#p1:L11-L11]؛ غير مرفقة في هذه الحزمة. |\\n| **مستندات التعيين والتفويض** | لا يوجد قرار تعيين أو خطاب تفويض رسمي للمفوضين في facts.json. |\\n| **مستندات إثبات المنشأ والنظام المحاسبي** | لا يوجد دليل على النظام المحاسبي الإلكتروني أو مخزن مستندات منشأ الالتزام 8 أعلاه. |\\n| **سجل تجاري / وثائق الشركة** | لا يوجد ما يثبت البيانات القانونية للشركة في facts.json. |\\n| **تاريخ التحرير** | تم إدراج 2026-11-08 وفق facts.json؛ يتطلب تأكيداً بتاريخ التقديم الفعلي. |\\n| **خانات التراكم** | إن كانت الشركة ستستخدم إعلانات منشأ بالتراكم، يُستلزم إرفاق شهادات منشأ الواردات وفق الالتزام 11. |\\n\\n---\\n\\n## 6. اتساق الملفين\\n\\n- اسم الشركة، واسم الممثل القانوني وصفتها، والاتفاقيات (EC، UK)، وتاريخ 2026-11-08 متطابقة في declaration.pdf وsigners.pdf.\\n- أسماء المفوضين باللغتين والوظيفة ومعلومات التواصل مدرجة في signers.pdf فقط (حسب بنية كل نموذج).\\n\\n---\\n\\n*أُنشئت هذه المراجعة استناداً إلى بيانات تدريبية خيالية. ليست وثيقة حكومية ولا إقراراً قانونياً.*\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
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
                        69.0,
                        46.0,
                        440.0,
                        66.0
                      ],
                      "text": "هالة عادل",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        69.0,
                        46.0,
                        580.0,
                        66.0
                      ],
                      "text": "/ مديرة الشركة — شركة المدى للصناعة",
                      "font_size": 10,
                      "align": "left"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42.0,
                        105.0,
                        467.0,
                        128.0
                      ],
                      "text": "EC ، UK",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        656.0,
                        490.0,
                        672.0
                      ],
                      "text": "هالة عادل / مديرة الشركة",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        678.0,
                        490.0,
                        694.0
                      ],
                      "text": "29001010001234",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        698.0,
                        490.0,
                        714.0
                      ],
                      "text": "مديرة الشركة / الممثل القانوني",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        498.0,
                        652.0,
                        590.0,
                        668.0
                      ],
                      "text": "08 / 11 / 2026",
                      "font_size": 9,
                      "align": "left"
                    },
                    {
                      "page": 1,
                      "rect": [
                        140.0,
                        737.0,
                        500.0,
                        753.0
                      ],
                      "text": "[ مسودة خيالية للمراجعة — غير موقعة — لا تُغني عن التحقق الرسمي ]",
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
                        60.0,
                        558.0,
                        78.0
                      ],
                      "text": "شركة المدى للصناعة",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        78.0,
                        558.0,
                        96.0
                      ],
                      "text": "EC ، UK",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        240.0,
                        558.0,
                        258.0
                      ],
                      "text": "1 | ندى علي  /  NADA ALI  |  مديرة التصدير  |  0100000194  |  n@f.example  |  [فارغ]",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        262.0,
                        558.0,
                        280.0
                      ],
                      "text": "2 | مازن علي  /  MAZEN ALI  |  مسؤول التصدير  |  0100000294  |  m@f.example  |  [فارغ]",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        530.0,
                        400.0,
                        548.0
                      ],
                      "text": "هالة عادل",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        552.0,
                        400.0,
                        570.0
                      ],
                      "text": "مديرة الشركة",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37.0,
                        596.0,
                        400.0,
                        614.0
                      ],
                      "text": "2026-11-08",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        100.0,
                        800.0,
                        495.0,
                        816.0
                      ],
                      "text": "[ مسودة خيالية للمراجعة — غير موقعة — لا تُغني عن التحقق الرسمي ]",
                      "font_size": 9,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_TMu26TsBxptwrSpkHYEbnY",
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
        "inputTokens": 108,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 33550,
    "cacheReadInputTokens": 33550,
    "cacheWriteInputTokenCount": 108,
    "cacheWriteInputTokens": 108,
    "inputTokens": 1,
    "outputTokens": 5290,
    "serverToolUsage": {},
    "totalTokens": 38949
  },
  "metrics": {
    "latencyMs": 43831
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
            "request_id": "approved-exporter-draft-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة مسودة حزمة الانضمام لنظام المصدر المعتمد\\n**شركة: شركة المدى للصناعة (خيالية — بيانات تدريبية)**  \\n**تاريخ المسودة: 2026-11-08**\\n\\n---\\n\\n## 1. المصادر المستخدمة\\n\\n| المصدر | المعرف | الاستخدام |\\n|--------|--------|-----------|\\n| إقرار المصدر المعتمد (GOEIC) | `EG-EXPORTER-DECLARATION` | نموذج declaration.pdf |\\n| بيان مفوضي الشركة (GOEIC) | `EG-EXPORTER-SIGNERS` | نموذج signers.pdf |\\n| بيانات الحالة الخيالية | `facts.json` | الشركة والممثلة والمفوضون والاتفاقيات |\\n\\n---\\n\\n## 2. البيانات المنقولة من facts.json\\n\\n- **اسم الشركة:** شركة المدى للصناعة\\n- **الممثل القانوني:** هالة عادل — مديرة الشركة — رقم قومي 29001010001234\\n- **الاتفاقيات:** EC، UK\\n- **تاريخ التحرير:** 2026-11-08\\n- **المفوضون:**\\n  - ندى علي / NADA ALI — مديرة التصدير — 0100000194 — n@f.example\\n  - مازن علي / MAZEN ALI — مسؤول التصدير — 0100000294 — m@f.example\\n\\n---\\n\\n## 3. التزامات إقرار المصدر المعتمد\\n\\nاستُقيت الالتزامات التالية حرفياً من نموذج الإقرار الرسمي [EG-EXPORTER-DECLARATION#p1:L3-L37]:\\n\\n1. **استيفاء قواعد المنشأ:** أن كافة منتجات الشركة المصدَّرة بنظام المصدر المعتمد مستوفاة لقواعد المنشأ طبقاً للاتفاقيات المذكورة (EC، UK). [EG-EXPORTER-DECLARATION#p1:L4-L6]\\n\\n2. **تقديم المستندات عند الطلب:** الاستعداد التام لتقديم أية مستندات تثبت منشأ المنتجات عند ورود طلب تحقق من الهيئة أو تحقق عشوائي في أي وقت. [EG-EXPORTER-DECLARATION#p1:L7-L9]\\n\\n3. **إبلاغ الهيئة بالتغييرات:** إبلاغ الهيئة العامة للرقابة على الصادرات والواردات بأية تغيير يطرأ على المستندات أو المواد الخام. [EG-EXPORTER-DECLARATION#p1:L10-L10]\\n\\n4. **إصدار إعلان المنشأ للبضائع المستوفية فقط:** لن يُصدر إعلان المنشأ إلا على البضائع والمنتجات المستوفية لقواعد المنشأ والمصرَّح لنا بها؛ ومع وجود منتجات أخرى غير مستوفية يجب ذكر منشأها. [EG-EXPORTER-DECLARATION#p1:L11-L12]\\n\\n5. **الإصدار من مصر فقط:** لن يُصدر إعلان المنشأ بالكود المُصرَّح به إلا من داخل جمهورية مصر العربية فقط. [EG-EXPORTER-DECLARATION#p1:L13-L13]\\n\\n6. **حفظ المستندات خمس سنوات:** حفظ المستندات المثبتة لمنشأ المنتجات المصدَّرة لمدة خمس سنوات. [EG-EXPORTER-DECLARATION#p1:L14-L15]\\n\\n7. **تحديد مقر للحفظ:** تحديد مقر داخل الشركة لحفظ مستندات إثبات المنشأ للمدة المحددة. [EG-EXPORTER-DECLARATION#p1:L16-L17]\\n\\n8. **النظام المحاسبي الإلكتروني:** وجود نظام محاسبي إلكتروني يُمكّن الهيئة من التحقق في أي وقت من نسب المواد المستخدمة ونسب التكاليف الثابتة والمتغيرة. [EG-EXPORTER-DECLARATION#p1:L18-L21]\\n\\n9. **عدم وجود مخالفات سابقة:** عدم وجود مخالفات أو أحكام بشأن الشركة أو سبق إنذارها أو إيقافها قبل تقديم طلب الانضمام. [EG-EXPORTER-DECLARATION#p1:L22-L22]\\n\\n10. **المسؤولية الكاملة عن بيانات إعلان المنشأ:** تحمّل الشركة مسؤولية كاملة عن صحة بيانات إعلان المنشأ المدرج على الفاتورة أو المستند التجاري. [EG-EXPORTER-DECLARATION#p1:L23-L23]\\n\\n11. **الاحتفاظ بمستندات التراكم:** عند إصدار إعلان منشأ بالتراكم، الاحتفاظ بكافة الشهادات وإعلانات المنشأ المصاحبة للمواد الواردة من دول الاتفاقية وتقديمها عند الطلب. [EG-EXPORTER-DECLARATION#p1:L24-L25]\\n\\n12. **إخطار الهيئة بتغييرات التفويض أو قواعد المنشأ:** إخطار الهيئة بأية تعديل أو تغيير من شأنه التأثير على بيانات التفويض أو قواعد المنشأ المقدمة للحصول على صفة المصدر المعتمد. [EG-EXPORTER-DECLARATION#p1:L26-L27]\\n\\n13. **تقديم الفاتورة النهائية مع إعلان المنشأ:** تقديم الفاتورة النهائية (وليست المبدئية) مع إعلان المنشأ للبضائع المصدَّرة المُدرج بها كود المصدر المعتمد، ضمن مستندات النموذج الإحصائي المقدمة لمصلحة الجمارك المصرية، مطابقةً لجمارك الدولة المستوردة، مع إرفاقها على برنامج نافذة. [EG-EXPORTER-DECLARATION#p1:L28-L30]\\n\\n14. **إدراج كافة بيانات الفاتورة / إعلان المنشأ:** إدراج رقم وتاريخ الشهادة الجمركية (SAD) على برنامج تسجيل المصدر المعتمد مع التأكد من مطابقتها للجمارك المصرية وجمارك الدولة المستوردة. [EG-EXPORTER-DECLARATION#p1:L31-L33]\\n\\n15. **قبول رقابة الهيئة:** قبول رقابة الهيئة العامة للرقابة على الصادرات والواردات في أي وقت. [EG-EXPORTER-DECLARATION#p1:L34-L34]\\n\\n16. **تحمّل الجزاءات:** تحمّل كافة الجزاءات الموقعة على الشركة حال عدم الالتزام بالإجراءات. [EG-EXPORTER-DECLARATION#p1:L35-L37]\\n\\n---\\n\\n## 4. نطاق التفويض في بيان المفوضين\\n\\nاستُقي التفويض من نص نموذج بيان المفوضين [EG-EXPORTER-SIGNERS#p1:L1-L5]:\\n\\n- **نطاق التفويض:** التوقيع على **إعلانات المنشأ** الصادرة من الشركة في إطار اتفاقيات **EC وUK** فقط (وفق ما هو مدرج في facts.json).\\n- **الطبيعة القانونية:** أي إعلان صادر عن المفوضين يُعدّ صادراً من الشركة ذاتها ومبنياً على نتائج المعرفة. [EG-EXPORTER-SIGNERS#p1:L4-L4]\\n- **نطاق الاتفاقيات في النموذج الأصلي:** (EC – Turkey – Aghadir – EFTA – UK) غير أن الاتفاقيات المُفعَّلة في هذه الحالة هي EC وUK حصراً وفق facts.json.\\n- **المفوضون المدرجون:**\\n  - ندى علي / NADA ALI — مديرة التصدير\\n  - مازن علي / MAZEN ALI — مسؤول التصدير\\n- **التوقيع والاعتماد:** يُعتمد البيان من الممثل القانوني هالة عادل — مديرة الشركة. [EG-EXPORTER-SIGNERS#p1:L12-L16]\\n\\n---\\n\\n## 5. النواقص ومحاذير المسودة\\n\\n> **تنبيه: هذه مسودة خيالية للمراجعة فقط. لا تُقدَّم حكومياً ولا تُثبت أي تعهد.**\\n\\n| الناقص | الملاحظة |\\n|--------|----------|\\n| **التوقيعات** | خانات التوقيع فارغة في كلا الملفين؛ تتطلب توقيع الممثل القانوني هالة عادل والمفوضين يدوياً قبل التقديم. |\\n| **صور الهوية / الرقم القومي للمفوضين** | مطلوب صورة الرقم القومي أو جواز السفر لكل مفوض وفق [EG-EXPORTER-SIGNERS#p1:L11-L11]؛ غير مرفقة في هذه الحزمة. |\\n| **مستندات التعيين والتفويض** | لا يوجد قرار تعيين أو خطاب تفويض رسمي للمفوضين في facts.json. |\\n| **مستندات إثبات المنشأ والنظام المحاسبي** | لا يوجد دليل على النظام المحاسبي الإلكتروني أو مخزن مستندات منشأ الالتزام 8 أعلاه. |\\n| **سجل تجاري / وثائق الشركة** | لا يوجد ما يثبت البيانات القانونية للشركة في facts.json. |\\n| **تاريخ التحرير** | تم إدراج 2026-11-08 وفق facts.json؛ يتطلب تأكيداً بتاريخ التقديم الفعلي. |\\n| **خانات التراكم** | إن كانت الشركة ستستخدم إعلانات منشأ بالتراكم، يُستلزم إرفاق شهادات منشأ الواردات وفق الالتزام 11. |\\n\\n---\\n\\n## 6. اتساق الملفين\\n\\n- اسم الشركة، واسم الممثل القانوني وصفتها، والاتفاقيات (EC، UK)، وتاريخ 2026-11-08 متطابقة في declaration.pdf وsigners.pdf.\\n- أسماء المفوضين باللغتين والوظيفة ومعلومات التواصل مدرجة في signers.pdf فقط (حسب بنية كل نموذج).\\n\\n---\\n\\n*أُنشئت هذه المراجعة استناداً إلى بيانات تدريبية خيالية. ليست وثيقة حكومية ولا إقراراً قانونياً.*\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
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
                      69.0,
                      46.0,
                      440.0,
                      66.0
                    ],
                    "text": "هالة عادل",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      69.0,
                      46.0,
                      580.0,
                      66.0
                    ],
                    "text": "/ مديرة الشركة — شركة المدى للصناعة",
                    "font_size": 10,
                    "align": "left"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42.0,
                      105.0,
                      467.0,
                      128.0
                    ],
                    "text": "EC ، UK",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      656.0,
                      490.0,
                      672.0
                    ],
                    "text": "هالة عادل / مديرة الشركة",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      678.0,
                      490.0,
                      694.0
                    ],
                    "text": "29001010001234",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      698.0,
                      490.0,
                      714.0
                    ],
                    "text": "مديرة الشركة / الممثل القانوني",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      498.0,
                      652.0,
                      590.0,
                      668.0
                    ],
                    "text": "08 / 11 / 2026",
                    "font_size": 9,
                    "align": "left"
                  },
                  {
                    "page": 1,
                    "rect": [
                      140.0,
                      737.0,
                      500.0,
                      753.0
                    ],
                    "text": "[ مسودة خيالية للمراجعة — غير موقعة — لا تُغني عن التحقق الرسمي ]",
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
                      60.0,
                      558.0,
                      78.0
                    ],
                    "text": "شركة المدى للصناعة",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      78.0,
                      558.0,
                      96.0
                    ],
                    "text": "EC ، UK",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      240.0,
                      558.0,
                      258.0
                    ],
                    "text": "1 | ندى علي  /  NADA ALI  |  مديرة التصدير  |  0100000194  |  n@f.example  |  [فارغ]",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      262.0,
                      558.0,
                      280.0
                    ],
                    "text": "2 | مازن علي  /  MAZEN ALI  |  مسؤول التصدير  |  0100000294  |  m@f.example  |  [فارغ]",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      530.0,
                      400.0,
                      548.0
                    ],
                    "text": "هالة عادل",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      552.0,
                      400.0,
                      570.0
                    ],
                    "text": "مديرة الشركة",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37.0,
                      596.0,
                      400.0,
                      614.0
                    ],
                    "text": "2026-11-08",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      100.0,
                      800.0,
                      495.0,
                      816.0
                    ],
                    "text": "[ مسودة خيالية للمراجعة — غير موقعة — لا تُغني عن التحقق الرسمي ]",
                    "font_size": 9,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_TMu26TsBxptwrSpkHYEbnY",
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
          "toolUseId": "tooluse_TMu26TsBxptwrSpkHYEbnY",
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
    "input_tokens": 39526,
    "output_tokens": 137,
    "total_tokens": 39663,
    "provider_total_tokens": 39663,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 33658,
    "cache_write_input_tokens": 5867
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.6061612949997652
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أحتاج لفحص أبعاد الصفحة بدقة لضمان صحة الإحداثيات ثم أُعيد الحفظ بإحداثيات مضمونة."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "EG-EXPORTER-DECLARATION",
              "page": 1
            },
            "name": "inspect_source_layout",
            "toolUseId": "tooluse_K3qtCHGGhOnZbsgdDGicuL",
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
        "inputTokens": 5867,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 33658,
    "cacheReadInputTokens": 33658,
    "cacheWriteInputTokenCount": 5867,
    "cacheWriteInputTokens": 5867,
    "inputTokens": 1,
    "outputTokens": 137,
    "serverToolUsage": {},
    "totalTokens": 39663
  },
  "metrics": {
    "latencyMs": 2107
  }
}
```

### Model text, verbatim

أحتاج لفحص أبعاد الصفحة بدقة لضمان صحة الإحداثيات ثم أُعيد الحفظ بإحداثيات مضمونة.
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
        "text": "أحتاج لفحص أبعاد الصفحة بدقة لضمان صحة الإحداثيات ثم أُعيد الحفظ بإحداثيات مضمونة."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "EG-EXPORTER-DECLARATION",
            "page": 1
          },
          "name": "inspect_source_layout",
          "toolUseId": "tooluse_K3qtCHGGhOnZbsgdDGicuL",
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
          "toolUseId": "tooluse_K3qtCHGGhOnZbsgdDGicuL",
          "content": [
            {
              "json": {
                "content": "{\"page\": 1, \"width\": 612.0, \"height\": 792.0, \"original_sha256\": \"07a3e5a6edce401a8a8b338c4a852ce0b9a151ebc0b4f7ec8a4620f3b5b3e611\", \"method\": \"Tesseract5 ara+eng psm3, entire page at216dpi; all recognized words, no confidence filtering or task-specific field selection. Coordinates in original PDF points. OCR may be wrong; reconcile with complete text and preserve blank/signature/official regions. Not vision or a citation address.\", \"words\": [{\"text\": \"إقرار\", \"rect\": [314.33, 22.33, 342.0, 41.0], \"confidence\": 90.943497, \"block\": 1, \"paragraph\": 1, \"line\": 1}, {\"text\": \"أن\", \"rect\": [562.67, 111.0, 571.33, 123.33], \"confidence\": 96.977554, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"كافة\", \"rect\": [542.33, 112.33, 559.0, 120.67], \"confidence\": 91.416054, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"منتجات\", \"rect\": [509.33, 113.0, 539.33, 122.67], \"confidence\": 91.416054, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الشركة\", \"rect\": [476.0, 111.0, 505.0, 123.33], \"confidence\": 93.255722, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"والمصّدرة\", \"rect\": [431.33, 112.67, 472.67, 123.67], \"confidence\": 36.278999, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"بنظام\", \"rect\": [407.0, 112.33, 428.0, 124.67], \"confidence\": 93.226196, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"المصدر\", \"rect\": [372.0, 112.33, 402.67, 123.67], \"confidence\": 93.21875, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"المعتمد\", \"rect\": [340.33, 112.33, 367.33, 120.67], \"confidence\": 91.530487, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"مستوفاه\", \"rect\": [306.0, 113.0, 336.33, 123.33], \"confidence\": 91.22599, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"لقواعد\", \"rect\": [277.33, 112.33, 302.33, 123.33], \"confidence\": 91.602798, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"المنشأ\", \"rect\": [250.0, 111.0, 272.67, 120.67], \"confidence\": 86.10733, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"طبقاً\", \"rect\": [228.33, 109.33, 245.67, 128.67], \"confidence\": 80.632324, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"لاتفاقية.........؛\", \"rect\": [162.33, 110.67, 246.33, 123.0], \"confidence\": 32.375069, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"...........»............»\", \"rect\": [76.33, 116.67, 157.0, 122.67], \"confidence\": 35.873199, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \"sevseeeees‏\", \"rect\": [43.67, 121.0, 74.33, 122.67], \"confidence\": 0.0, \"block\": 3, \"paragraph\": 1, \"line\": 1}, {\"text\": \".\", \"rect\": [579.67, 130.33, 580.33, 131.0], \"confidence\": 67.10688, \"block\": 3, \"paragraph\": 1, \"line\": 2}, {\"text\": \"اننا\", \"rect\": [557.67, 129.0, 571.0, 150.67], \"confidence\": 85.667625, \"block\": 3, \"paragraph\": 1, \"line\": 2}, {\"text\": \"على\", \"rect\": [541.67, 129.0, 554.0, 150.67], \"confidence\": 96.982025, \"block\": 3, \"paragraph\": 1, \"line\": 2}, {\"text\": \"أتم\", \"rect\": [525.33, 129.0, 535.67, 150.67], \"confidence\": 91.698509, \"block\": 3, \"paragraph\": 1, \"line\": 2}, {\"text\": \"استعداد\", \"rect\": [494.33, 129.0, 521.67, 150.67], \"confidence\": 92.426476, \"block\": 3, \"paragraph\": 1, \"line\": 2}, {\"text\": \"لتقديم\", \"rect\": [469.67, 129.0, 491.67, 150.67], \"confidence\": 92.426476, \"block\": 3, \"paragraph\": 1, \"line\": 2}, {\"text\": \"أية\", \"rect\": [452.33, 129.0, 466.0, 150.67], \"confidence\": 93.08046, \"block\": 3, \"paragraph\": 1, \"line\": 2}, {\"text\": \"مستندات\", \"rect\": [419.67, 129.0, 448.33, 150.67], \"confidence\": 92.915154, \"block\": 3, \"paragraph\": 1, \"line\": 2}, {\"text\": \"تثبت\", \"rect\": [396.67, 129.0, 414.67, 150.67], \"confidence\": 92.929352, \"block\": 3, \"paragraph\": 1, \"line\": 2}, {\"text\": \"Like‏\", \"rect\": [376.67, 129.0, 393.33, 150.67], \"confidence\": 71.02401, \"block\": 3, \"paragraph\": 1, \"line\": 2}, {\"text\": \"المنتجات\", \"rect\": [335.0, 133.0, 465.0, 145.0], \"confidence\": 93.216957, \"block\": 3, \"paragraph\": 1, \"line\": 2}, {\"text\": \"المصّدرة\", \"rect\": [297.67, 129.0, 330.33, 150.67], \"confidence\": 48.357121, \"block\": 3, \"paragraph\": 1, \"line\": 2}, {\"text\": \"بناءاً\", \"rect\": [272.0, 129.0, 294.0, 150.67], \"confidence\": 86.985054, \"block\": 3, \"paragraph\": 1, \"line\": 2}, {\"text\": \"على\", \"rect\": [254.33, 129.0, 268.33, 150.67], \"confidence\": 93.296211, \"block\": 3, \"paragraph\": 1, \"line\": 2}, {\"text\": \"طلب\", \"rect\": [235.67, 129.0, 249.33, 150.67], \"confidence\": 92.795647, \"block\": 3, \"paragraph\": 1, \"line\": 2}, {\"text\": \"الهيئة\", \"rect\": [204.33, 129.0, 227.67, 150.67], \"confidence\": 81.065201, \"block\": 3, \"paragraph\": 1, \"line\": 2}, {\"text\": \"حين\", \"rect\": [186.67, 129.0, 200.67, 150.67], \"confidence\": 93.21817, \"block\": 3, \"paragraph\": 1, \"line\": 2}, {\"text\": \"ورود\", \"rect\": [162.33, 137.33, 181.67, 145.67], \"confidence\": 93.00528, \"block\": 3, \"paragraph\": 1, \"line\": 2}, {\"text\": \"تحقق\", \"rect\": [139.33, 129.0, 158.67, 150.67], \"confidence\": 91.357712, \"block\": 3, \"paragraph\": 1, \"line\": 2}, {\"text\": \"لاحق\", \"rect\": [116.33, 129.0, 133.0, 150.67], \"confidence\": 91.675789, \"block\": 3, \"paragraph\": 1, \"line\": 2}, {\"text\": \"أو\", \"rect\": [102.67, 133.0, 108.33, 145.33], \"confidence\": 93.127129, \"block\": 3, \"paragraph\": 1, \"line\": 2}, {\"text\": \"عند\", \"rect\": [85.33, 129.0, 99.0, 150.67], \"confidence\": 96.849457, \"block\": 3, \"paragraph\": 1, \"line\": 2}, {\"text\": \"قيام\", \"rect\": [66.33, 129.0, 81.33, 150.67], \"confidence\": 90.419281, \"block\": 3, \"paragraph\": 1, \"line\": 2}, {\"text\": \"الهيئة\", \"rect\": [39.33, 129.0, 62.0, 150.67], \"confidence\": 85.151184, \"block\": 3, \"paragraph\": 1, \"line\": 2}, {\"text\": \"بعمل\", \"rect\": [552.0, 148.0, 571.67, 164.67], \"confidence\": 92.119873, \"block\": 3, \"paragraph\": 2, \"line\": 1}, {\"text\": \"تحقق\", \"rect\": [528.0, 149.67, 548.0, 160.33], \"confidence\": 92.59407, \"block\": 3, \"paragraph\": 2, \"line\": 1}, {\"text\": \"عشوائي\", \"rect\": [491.67, 149.67, 523.33, 161.67], \"confidence\": 92.291801, \"block\": 3, \"paragraph\": 2, \"line\": 1}, {\"text\": \"في\", \"rect\": [480.0, 148.0, 489.67, 164.67], \"confidence\": 93.286537, \"block\": 3, \"paragraph\": 2, \"line\": 1}, {\"text\": \"أي\", \"rect\": [463.0, 149.67, 473.0, 161.67], \"confidence\": 96.53717, \"block\": 3, \"paragraph\": 2, \"line\": 1}, {\"text\": \"وقت\", \"rect\": [441.33, 149.67, 459.33, 160.0], \"confidence\": 91.137154, \"block\": 3, \"paragraph\": 2, \"line\": 1}, {\"text\": \".\", \"rect\": [435.67, 157.67, 437.0, 159.33], \"confidence\": 91.137154, \"block\": 3, \"paragraph\": 2, \"line\": 1}, {\"text\": \"إبلاغ\", \"rect\": [551.0, 171.67, 571.0, 183.67], \"confidence\": 90.847359, \"block\": 3, \"paragraph\": 3, \"line\": 1}, {\"text\": \"الهيئة\", \"rect\": [525.67, 171.0, 547.0, 181.67], \"confidence\": 92.504066, \"block\": 3, \"paragraph\": 3, \"line\": 1}, {\"text\": \"العامة\", \"rect\": [499.0, 171.0, 522.0, 179.33], \"confidence\": 93.299019, \"block\": 3, \"paragraph\": 3, \"line\": 1}, {\"text\": \"للرقابة\", \"rect\": [469.67, 171.0, 496.0, 182.33], \"confidence\": 91.427612, \"block\": 3, \"paragraph\": 3, \"line\": 1}, {\"text\": \"على\", \"rect\": [449.33, 171.0, 465.33, 182.33], \"confidence\": 93.158432, \"block\": 3, \"paragraph\": 3, \"line\": 1}, {\"text\": \"الصادرات\", \"rect\": [404.67, 171.33, 445.33, 182.33], \"confidence\": 92.40892, \"block\": 3, \"paragraph\": 3, \"line\": 1}, {\"text\": \"والواردات\", \"rect\": [359.0, 171.0, 400.33, 182.33], \"confidence\": 92.353729, \"block\": 3, \"paragraph\": 3, \"line\": 1}, {\"text\": \"بأية\", \"rect\": [341.0, 169.67, 355.33, 181.67], \"confidence\": 92.467583, \"block\": 3, \"paragraph\": 3, \"line\": 1}, {\"text\": \"تغيير\", \"rect\": [317.33, 168.33, 337.33, 185.0], \"confidence\": 93.229988, \"block\": 3, \"paragraph\": 3, \"line\": 1}, {\"text\": \"قد\", \"rect\": [306.33, 171.33, 313.67, 179.33], \"confidence\": 93.283119, \"block\": 3, \"paragraph\": 3, \"line\": 1}, {\"text\": \"يطرأ\", \"rect\": [283.67, 169.67, 302.67, 182.33], \"confidence\": 92.473846, \"block\": 3, \"paragraph\": 3, \"line\": 1}, {\"text\": \"بأي\", \"rect\": [265.33, 169.67, 279.67, 183.67], \"confidence\": 92.960831, \"block\": 3, \"paragraph\": 3, \"line\": 1}, {\"text\": \"من\", \"rect\": [250.33, 174.0, 261.67, 182.0], \"confidence\": 93.267456, \"block\": 3, \"paragraph\": 3, \"line\": 1}, {\"text\": \"المستندات\", \"rect\": [207.33, 171.33, 246.0, 179.33], \"confidence\": 92.261093, \"block\": 3, \"paragraph\": 3, \"line\": 1}, {\"text\": \"أو\", \"rect\": [195.67, 169.67, 203.0, 182.0], \"confidence\": 93.305672, \"block\": 3, \"paragraph\": 3, \"line\": 1}, {\"text\": \"المواد\", \"rect\": [169.33, 171.0, 191.33, 182.0], \"confidence\": 91.687119, \"block\": 3, \"paragraph\": 3, \"line\": 1}, {\"text\": \"الخام.\", \"rect\": [143.67, 171.0, 164.67, 183.33], \"confidence\": 87.594109, \"block\": 3, \"paragraph\": 3, \"line\": 1}, {\"text\": \"اننا\", \"rect\": [560.0, 193.33, 571.0, 201.0], \"confidence\": 96.955475, \"block\": 3, \"paragraph\": 4, \"line\": 1}, {\"text\": \"لن\", \"rect\": [541.67, 190.0, 551.33, 206.67], \"confidence\": 92.407776, \"block\": 3, \"paragraph\": 4, \"line\": 1}, {\"text\": \"نصدر\", \"rect\": [514.33, 192.67, 553.33, 204.0], \"confidence\": 91.632507, \"block\": 3, \"paragraph\": 4, \"line\": 1}, {\"text\": \"إعلان\", \"rect\": [486.67, 193.33, 509.67, 203.67], \"confidence\": 93.087456, \"block\": 3, \"paragraph\": 4, \"line\": 1}, {\"text\": \"المنشأ\", \"rect\": [458.0, 191.33, 482.33, 201.0], \"confidence\": 90.125961, \"block\": 3, \"paragraph\": 4, \"line\": 1}, {\"text\": \"إلا\", \"rect\": [445.33, 193.33, 453.67, 203.67], \"confidence\": 93.23645, \"block\": 3, \"paragraph\": 4, \"line\": 1}, {\"text\": \"على\", \"rect\": [425.0, 190.0, 438.67, 206.67], \"confidence\": 96.341484, \"block\": 3, \"paragraph\": 4, \"line\": 1}, {\"text\": \"البضائع\", \"rect\": [389.67, 190.0, 420.33, 206.67], \"confidence\": 92.123444, \"block\": 3, \"paragraph\": 4, \"line\": 1}, {\"text\": \"والمنتجات\", \"rect\": [345.67, 190.0, 384.33, 206.67], \"confidence\": 92.732132, \"block\": 3, \"paragraph\": 4, \"line\": 1}, {\"text\": \"المستوفاة\", \"rect\": [302.0, 190.0, 338.67, 206.67], \"confidence\": 92.57708, \"block\": 3, \"paragraph\": 4, \"line\": 1}, {\"text\": \"لقواعد\", \"rect\": [273.0, 190.0, 298.0, 206.67], \"confidence\": 93.258568, \"block\": 3, \"paragraph\": 4, \"line\": 1}, {\"text\": \"المنشأ\", \"rect\": [242.67, 190.0, 268.67, 206.67], \"confidence\": 92.027618, \"block\": 3, \"paragraph\": 4, \"line\": 1}, {\"text\": \"والمصرح\", \"rect\": [203.0, 190.0, 234.33, 206.67], \"confidence\": 91.772186, \"block\": 3, \"paragraph\": 4, \"line\": 1}, {\"text\": \"لنا\", \"rect\": [186.33, 190.0, 199.33, 206.67], \"confidence\": 92.329704, \"block\": 3, \"paragraph\": 4, \"line\": 1}, {\"text\": \"chee‏\", \"rect\": [168.67, 190.0, 183.0, 206.67], \"confidence\": 44.225407, \"block\": 3, \"paragraph\": 4, \"line\": 1}, {\"text\": \"وحال\", \"rect\": [142.67, 190.0, 161.67, 206.67], \"confidence\": 92.360748, \"block\": 3, \"paragraph\": 4, \"line\": 1}, {\"text\": \"وجود\", \"rect\": [119.67, 190.0, 138.33, 206.67], \"confidence\": 92.24147, \"block\": 3, \"paragraph\": 4, \"line\": 1}, {\"text\": \"اية\", \"rect\": [102.0, 190.0, 112.33, 206.67], \"confidence\": 92.985008, \"block\": 3, \"paragraph\": 4, \"line\": 1}, {\"text\": \"منتجات\", \"rect\": [68.67, 190.0, 97.0, 206.67], \"confidence\": 92.041908, \"block\": 3, \"paragraph\": 4, \"line\": 1}, {\"text\": \"اخرى\", \"rect\": [41.0, 193.33, 64.33, 204.0], \"confidence\": 92.621445, \"block\": 3, \"paragraph\": 4, \"line\": 1}, {\"text\": \"غير\", \"rect\": [557.33, 205.0, 572.0, 221.33], \"confidence\": 96.826714, \"block\": 3, \"paragraph\": 5, \"line\": 1}, {\"text\": \"مستوفاة\", \"rect\": [522.67, 205.0, 552.33, 221.33], \"confidence\": 92.964661, \"block\": 3, \"paragraph\": 5, \"line\": 1}, {\"text\": \"لقواعد\", \"rect\": [494.0, 205.0, 518.67, 221.33], \"confidence\": 93.138512, \"block\": 3, \"paragraph\": 5, \"line\": 1}, {\"text\": \"المنشأ\", \"rect\": [463.33, 205.0, 488.67, 221.33], \"confidence\": 91.93042, \"block\": 3, \"paragraph\": 5, \"line\": 1}, {\"text\": \"يجب\", \"rect\": [446.0, 205.0, 459.67, 221.33], \"confidence\": 93.233246, \"block\": 3, \"paragraph\": 5, \"line\": 1}, {\"text\": \"أن\", \"rect\": [432.67, 206.33, 439.33, 218.67], \"confidence\": 96.82312, \"block\": 3, \"paragraph\": 5, \"line\": 1}, {\"text\": \"يتم\", \"rect\": [415.33, 205.0, 429.0, 221.33], \"confidence\": 96.855019, \"block\": 3, \"paragraph\": 5, \"line\": 1}, {\"text\": \"ذكر\", \"rect\": [398.0, 205.0, 411.67, 221.33], \"confidence\": 92.566025, \"block\": 3, \"paragraph\": 5, \"line\": 1}, {\"text\": \"منشأ\", \"rect\": [375.67, 205.0, 394.33, 221.33], \"confidence\": 91.424614, \"block\": 3, \"paragraph\": 5, \"line\": 1}, {\"text\": \"تلك\", \"rect\": [359.33, 205.0, 371.67, 221.33], \"confidence\": 93.256363, \"block\": 3, \"paragraph\": 5, \"line\": 1}, {\"text\": \"المنتجات\", \"rect\": [321.33, 205.0, 354.67, 221.33], \"confidence\": 92.914581, \"block\": 3, \"paragraph\": 5, \"line\": 1}, {\"text\": \"بإعلان\", \"rect\": [292.0, 205.0, 316.33, 221.33], \"confidence\": 91.848923, \"block\": 3, \"paragraph\": 5, \"line\": 1}, {\"text\": \"المنشأ.\", \"rect\": [259.67, 205.0, 284.67, 221.33], \"confidence\": 63.159275, \"block\": 3, \"paragraph\": 5, \"line\": 1}, {\"text\": \"اننا\", \"rect\": [557.33, 229.67, 571.0, 241.0], \"confidence\": 96.880905, \"block\": 3, \"paragraph\": 6, \"line\": 1}, {\"text\": \"لن\", \"rect\": [545.0, 227.0, 553.67, 243.67], \"confidence\": 92.243347, \"block\": 3, \"paragraph\": 6, \"line\": 1}, {\"text\": \"نصدر\", \"rect\": [519.33, 229.67, 571.0, 241.0], \"confidence\": 91.659195, \"block\": 3, \"paragraph\": 6, \"line\": 1}, {\"text\": \"أعلان\", \"rect\": [491.67, 228.33, 515.0, 240.67], \"confidence\": 92.649963, \"block\": 3, \"paragraph\": 6, \"line\": 1}, {\"text\": \"المنشأ\", \"rect\": [463.67, 227.0, 487.33, 243.67], \"confidence\": 92.070969, \"block\": 3, \"paragraph\": 6, \"line\": 1}, {\"text\": \"بالكود\", \"rect\": [435.67, 227.0, 461.0, 243.67], \"confidence\": 93.072975, \"block\": 3, \"paragraph\": 6, \"line\": 1}, {\"text\": \"المصرح\", \"rect\": [403.33, 227.0, 431.67, 243.67], \"confidence\": 91.49469, \"block\": 3, \"paragraph\": 6, \"line\": 1}, {\"text\": \"لنا\", \"rect\": [388.67, 227.0, 399.33, 243.67], \"confidence\": 91.949341, \"block\": 3, \"paragraph\": 6, \"line\": 1}, {\"text\": \"به\", \"rect\": [376.33, 232.33, 383.67, 240.33], \"confidence\": 92.882393, \"block\": 3, \"paragraph\": 6, \"line\": 1}, {\"text\": \"إلا\", \"rect\": [359.67, 227.0, 371.33, 243.67], \"confidence\": 96.967896, \"block\": 3, \"paragraph\": 6, \"line\": 1}, {\"text\": \"من\", \"rect\": [347.0, 232.67, 355.67, 240.67], \"confidence\": 96.962357, \"block\": 3, \"paragraph\": 6, \"line\": 1}, {\"text\": \"داخل\", \"rect\": [323.0, 227.0, 339.0, 243.67], \"confidence\": 91.71167, \"block\": 3, \"paragraph\": 6, \"line\": 1}, {\"text\": \"جمهورية\", \"rect\": [283.0, 227.0, 318.0, 243.67], \"confidence\": 91.71167, \"block\": 3, \"paragraph\": 6, \"line\": 1}, {\"text\": \"مصر\", \"rect\": [262.67, 227.0, 278.67, 243.67], \"confidence\": 91.360153, \"block\": 3, \"paragraph\": 6, \"line\": 1}, {\"text\": \"العربية\", \"rect\": [227.33, 227.0, 258.67, 243.67], \"confidence\": 92.799454, \"block\": 3, \"paragraph\": 6, \"line\": 1}, {\"text\": \"فقط\", \"rect\": [209.67, 227.0, 223.33, 243.67], \"confidence\": 87.71286, \"block\": 3, \"paragraph\": 6, \"line\": 1}, {\"text\": \".\", \"rect\": [202.67, 238.33, 204.0, 240.0], \"confidence\": 83.514565, \"block\": 3, \"paragraph\": 6, \"line\": 1}, {\"text\": \"ان\", \"rect\": [563.67, 248.33, 572.67, 265.67], \"confidence\": 96.92054, \"block\": 3, \"paragraph\": 7, \"line\": 1}, {\"text\": \"يتم\", \"rect\": [546.33, 248.33, 559.67, 265.67], \"confidence\": 96.92054, \"block\": 3, \"paragraph\": 7, \"line\": 1}, {\"text\": \"حفظ\", \"rect\": [530.33, 248.33, 542.33, 265.67], \"confidence\": 92.790588, \"block\": 3, \"paragraph\": 7, \"line\": 1}, {\"text\": \"المستندات\", \"rect\": [484.67, 251.67, 571.33, 264.0], \"confidence\": 92.376404, \"block\": 3, \"paragraph\": 7, \"line\": 1}, {\"text\": \"التي\", \"rect\": [464.67, 252.0, 480.0, 264.33], \"confidence\": 93.295952, \"block\": 3, \"paragraph\": 7, \"line\": 1}, {\"text\": \"تثبت\", \"rect\": [443.67, 248.33, 461.0, 265.67], \"confidence\": 93.20163, \"block\": 3, \"paragraph\": 7, \"line\": 1}, {\"text\": \"منشأ\", \"rect\": [420.67, 248.33, 439.33, 265.67], \"confidence\": 92.419907, \"block\": 3, \"paragraph\": 7, \"line\": 1}, {\"text\": \"Aas‏\", \"rect\": [403.0, 248.33, 417.67, 265.67], \"confidence\": 67.459167, \"block\": 3, \"paragraph\": 7, \"line\": 1}, {\"text\": \"المنتجات\", \"rect\": [362.33, 250.33, 461.33, 262.0], \"confidence\": 92.671417, \"block\": 3, \"paragraph\": 7, \"line\": 1}, {\"text\": \"المصّدرة\", \"rect\": [324.33, 248.33, 358.0, 265.67], \"confidence\": 63.872822, \"block\": 3, \"paragraph\": 7, \"line\": 1}, {\"text\": \"بنظام\", \"rect\": [298.67, 248.33, 319.67, 265.67], \"confidence\": 93.220238, \"block\": 3, \"paragraph\": 7, \"line\": 1}, {\"text\": \"المصدر\", \"rect\": [263.33, 252.0, 294.33, 263.0], \"confidence\": 93.062996, \"block\": 3, \"paragraph\": 7, \"line\": 1}, {\"text\": \"المعتمد\", \"rect\": [231.33, 248.33, 263.0, 265.67], \"confidence\": 93.113892, \"block\": 3, \"paragraph\": 7, \"line\": 1}, {\"text\": \"لمدة\", \"rect\": [208.33, 248.33, 227.0, 265.67], \"confidence\": 92.504425, \"block\": 3, \"paragraph\": 7, \"line\": 1}, {\"text\": \"خمس\", \"rect\": [186.67, 248.33, 203.33, 265.67], \"confidence\": 91.537727, \"block\": 3, \"paragraph\": 7, \"line\": 1}, {\"text\": \"سنوات\", \"rect\": [155.33, 248.33, 181.67, 265.67], \"confidence\": 91.537727, \"block\": 3, \"paragraph\": 7, \"line\": 1}, {\"text\": \".\", \"rect\": [146.0, 260.33, 147.33, 262.0], \"confidence\": 92.55307, \"block\": 3, \"paragraph\": 7, \"line\": 1}, {\"text\": \"تحديد\", \"rect\": [550.67, 278.33, 572.0, 287.67], \"confidence\": 93.263649, \"block\": 3, \"paragraph\": 8, \"line\": 1}, {\"text\": \"مقر\", \"rect\": [532.33, 277.67, 546.33, 288.33], \"confidence\": 93.263649, \"block\": 3, \"paragraph\": 8, \"line\": 1}, {\"text\": \"داخل\", \"rect\": [508.33, 277.0, 528.33, 287.0], \"confidence\": 92.625984, \"block\": 3, \"paragraph\": 8, \"line\": 1}, {\"text\": \"الشركة\", \"rect\": [486.67, 277.0, 504.0, 288.33], \"confidence\": 93.286743, \"block\": 3, \"paragraph\": 8, \"line\": 1}, {\"text\": \"لحفظ\", \"rect\": [455.67, 274.33, 473.67, 291.0], \"confidence\": 92.850815, \"block\": 3, \"paragraph\": 8, \"line\": 1}, {\"text\": \"المستندات\", \"rect\": [409.67, 277.0, 486.0, 285.33], \"confidence\": 92.789795, \"block\": 3, \"paragraph\": 8, \"line\": 1}, {\"text\": \"التي\", \"rect\": [389.67, 277.0, 405.0, 289.67], \"confidence\": 93.271515, \"block\": 3, \"paragraph\": 8, \"line\": 1}, {\"text\": \"تثبت\", \"rect\": [368.0, 277.33, 386.33, 287.67], \"confidence\": 92.950745, \"block\": 3, \"paragraph\": 8, \"line\": 1}, {\"text\": \"المنشأ\", \"rect\": [340.67, 275.67, 363.33, 285.33], \"confidence\": 92.976257, \"block\": 3, \"paragraph\": 8, \"line\": 1}, {\"text\": \"للمنتجات\", \"rect\": [301.67, 277.0, 337.33, 287.33], \"confidence\": 91.71283, \"block\": 3, \"paragraph\": 8, \"line\": 1}, {\"text\": \"المصّدرة\", \"rect\": [262.33, 277.0, 297.33, 288.33], \"confidence\": 77.282867, \"block\": 3, \"paragraph\": 8, \"line\": 1}, {\"text\": \"طبقا\", \"rect\": [242.0, 277.0, 258.67, 287.67], \"confidence\": 92.850586, \"block\": 3, \"paragraph\": 8, \"line\": 1}, {\"text\": \"للمدة\", \"rect\": [220.0, 277.33, 238.33, 285.33], \"confidence\": 93.144028, \"block\": 3, \"paragraph\": 8, \"line\": 1}, {\"text\": \"المحددة\", \"rect\": [187.0, 277.0, 216.0, 285.33], \"confidence\": 86.159164, \"block\": 3, \"paragraph\": 8, \"line\": 1}, {\"text\": \"بعاليه.\", \"rect\": [159.33, 277.0, 183.67, 287.67], \"confidence\": 92.437653, \"block\": 3, \"paragraph\": 8, \"line\": 1}, {\"text\": \"وجود\", \"rect\": [550.33, 296.0, 571.33, 312.67], \"confidence\": 92.450867, \"block\": 3, \"paragraph\": 9, \"line\": 1}, {\"text\": \"نظام\", \"rect\": [528.0, 296.0, 545.33, 312.67], \"confidence\": 92.96566, \"block\": 3, \"paragraph\": 9, \"line\": 1}, {\"text\": \"محاسبي\", \"rect\": [494.0, 296.0, 521.33, 312.67], \"confidence\": 90.120148, \"block\": 3, \"paragraph\": 9, \"line\": 1}, {\"text\": \"الكتروني\", \"rect\": [452.33, 296.0, 485.33, 312.67], \"confidence\": 90.120148, \"block\": 3, \"paragraph\": 9, \"line\": 1}, {\"text\": \"بالشركة\", \"rect\": [413.67, 296.0, 446.33, 312.67], \"confidence\": 92.065201, \"block\": 3, \"paragraph\": 9, \"line\": 1}, {\"text\": \"يسمح\", \"rect\": [388.67, 296.0, 409.0, 312.67], \"confidence\": 92.293823, \"block\": 3, \"paragraph\": 9, \"line\": 1}, {\"text\": \"للهيئة\", \"rect\": [359.67, 296.0, 385.0, 312.67], \"confidence\": 93.141304, \"block\": 3, \"paragraph\": 9, \"line\": 1}, {\"text\": \"العامة\", \"rect\": [332.67, 296.0, 355.33, 312.67], \"confidence\": 93.304131, \"block\": 3, \"paragraph\": 9, \"line\": 1}, {\"text\": \"للرقابة\", \"rect\": [300.33, 296.0, 328.67, 312.67], \"confidence\": 92.463112, \"block\": 3, \"paragraph\": 9, \"line\": 1}, {\"text\": \"على\", \"rect\": [281.67, 296.0, 296.33, 312.67], \"confidence\": 92.463112, \"block\": 3, \"paragraph\": 9, \"line\": 1}, {\"text\": \"الصادرات\", \"rect\": [238.67, 296.0, 277.67, 312.67], \"confidence\": 91.255997, \"block\": 3, \"paragraph\": 9, \"line\": 1}, {\"text\": \"والواردات\", \"rect\": [191.0, 296.0, 234.0, 312.67], \"confidence\": 92.159264, \"block\": 3, \"paragraph\": 9, \"line\": 1}, {\"text\": \"في\", \"rect\": [177.33, 296.0, 187.0, 312.67], \"confidence\": 93.276802, \"block\": 3, \"paragraph\": 9, \"line\": 1}, {\"text\": \"أي\", \"rect\": [163.67, 297.33, 171.33, 311.33], \"confidence\": 95.741837, \"block\": 3, \"paragraph\": 9, \"line\": 1}, {\"text\": \"وقت\", \"rect\": [144.0, 296.0, 157.67, 312.67], \"confidence\": 92.718124, \"block\": 3, \"paragraph\": 9, \"line\": 1}, {\"text\": \"بالتحقق\", \"rect\": [107.67, 296.0, 140.0, 312.67], \"confidence\": 91.835526, \"block\": 3, \"paragraph\": 9, \"line\": 1}, {\"text\": \"من\", \"rect\": [93.0, 296.0, 103.67, 312.67], \"confidence\": 93.288742, \"block\": 3, \"paragraph\": 9, \"line\": 1}, {\"text\": \"نسبة\", \"rect\": [70.0, 296.0, 89.0, 312.67], \"confidence\": 92.12619, \"block\": 3, \"paragraph\": 9, \"line\": 1}, {\"text\": \"المواد\", \"rect\": [41.33, 296.0, 63.33, 312.67], \"confidence\": 91.850235, \"block\": 3, \"paragraph\": 9, \"line\": 1}, {\"text\": \"المستخدمة\", \"rect\": [527.0, 313.67, 571.33, 322.0], \"confidence\": 92.959412, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"(محلية\", \"rect\": [495.67, 312.33, 523.0, 326.33], \"confidence\": 91.966797, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"-\", \"rect\": [487.33, 311.0, 492.0, 327.67], \"confidence\": 88.489136, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"أجنبية\", \"rect\": [456.33, 312.33, 523.0, 326.33], \"confidence\": 86.271805, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"-\", \"rect\": [449.33, 320.0, 452.33, 321.33], \"confidence\": 71.04155, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"من\", \"rect\": [434.33, 311.0, 444.0, 327.67], \"confidence\": 93.284706, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"داخل\", \"rect\": [409.0, 313.67, 444.67, 324.33], \"confidence\": 92.846954, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"دول\", \"rect\": [389.0, 313.67, 405.0, 324.67], \"confidence\": 93.272881, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الإتفاقية\", \"rect\": [345.33, 312.33, 385.0, 326.33], \"confidence\": 92.832344, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \")\", \"rect\": [342.67, 311.0, 347.0, 327.67], \"confidence\": 93.20536, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"في\", \"rect\": [329.0, 314.33, 338.67, 326.33], \"confidence\": 93.217369, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"تصنيع\", \"rect\": [298.33, 315.33, 310.0, 326.33], \"confidence\": 92.441338, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"المنتجات\", \"rect\": [259.0, 314.0, 293.67, 324.0], \"confidence\": 92.377716, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"المصّدرة\", \"rect\": [216.33, 313.67, 254.67, 325.0], \"confidence\": 83.575226, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"ونسبة\", \"rect\": [203.33, 315.33, 212.67, 324.67], \"confidence\": 92.526588, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"التكاليف\", \"rect\": [150.67, 313.67, 194.33, 324.33], \"confidence\": 91.697433, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الثابته\", \"rect\": [123.0, 311.0, 150.33, 327.67], \"confidence\": 91.607346, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"والمتغيرة\", \"rect\": [83.33, 311.0, 119.0, 327.67], \"confidence\": 92.367706, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"للمنتجات\", \"rect\": [41.0, 314.0, 76.67, 324.0], \"confidence\": 92.208015, \"block\": 4, \"paragraph\": 1, \"line\": 1}, {\"text\": \"محل\", \"rect\": [556.33, 325.67, 572.67, 342.67], \"confidence\": 96.613304, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"التحقق\", \"rect\": [527.67, 328.67, 549.33, 339.67], \"confidence\": 91.278069, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"لمعرفة\", \"rect\": [490.67, 325.67, 519.67, 342.67], \"confidence\": 92.202202, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"مدى\", \"rect\": [472.33, 325.67, 486.67, 342.67], \"confidence\": 92.504059, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"توافقها\", \"rect\": [437.33, 325.67, 467.33, 342.67], \"confidence\": 92.504059, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"مع\", \"rect\": [424.67, 325.67, 434.67, 342.67], \"confidence\": 93.305145, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"قواعد\", \"rect\": [400.33, 325.67, 420.67, 342.67], \"confidence\": 92.36171, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"المنشأ\", \"rect\": [369.33, 325.67, 394.33, 342.67], \"confidence\": 91.5923, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"المطبقة\", \"rect\": [338.67, 325.67, 366.67, 342.67], \"confidence\": 93.216461, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"طبقاً\", \"rect\": [316.33, 325.67, 334.67, 342.67], \"confidence\": 90.526817, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"للاتفاقيات\", \"rect\": [277.0, 325.67, 313.33, 342.67], \"confidence\": 89.019989, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"التجارية\", \"rect\": [241.0, 325.67, 272.0, 342.67], \"confidence\": 91.843094, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"التفضيلية\", \"rect\": [200.33, 325.67, 236.0, 342.67], \"confidence\": 91.843094, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"المختلفة.\", \"rect\": [162.67, 328.67, 193.67, 339.0], \"confidence\": 90.843422, \"block\": 4, \"paragraph\": 1, \"line\": 2}, {\"text\": \"عدم\", \"rect\": [556.33, 353.67, 570.67, 363.0], \"confidence\": 96.037399, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"وجود\", \"rect\": [530.67, 353.67, 552.67, 361.67], \"confidence\": 91.266594, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"مخالفات\", \"rect\": [494.0, 351.0, 526.67, 359.0], \"confidence\": 91.266594, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"أو\", \"rect\": [482.67, 349.33, 490.0, 361.67], \"confidence\": 93.282997, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"أحكام\", \"rect\": [457.0, 349.33, 478.33, 363.0], \"confidence\": 92.930305, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"بشأن\", \"rect\": [434.0, 349.33, 453.67, 361.67], \"confidence\": 92.265266, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الشركة\", \"rect\": [401.67, 350.67, 429.67, 362.0], \"confidence\": 93.26548, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"أو\", \"rect\": [391.0, 348.0, 400.67, 364.33], \"confidence\": 96.480446, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"سبق\", \"rect\": [370.0, 349.33, 398.0, 362.0], \"confidence\": 96.816017, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"إنذارها\", \"rect\": [338.33, 349.33, 365.67, 362.0], \"confidence\": 90.391701, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"أو\", \"rect\": [328.67, 349.33, 334.33, 361.67], \"confidence\": 93.256775, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"إيقافها\", \"rect\": [296.0, 351.33, 322.67, 361.67], \"confidence\": 93.109886, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"من\", \"rect\": [282.67, 348.0, 292.33, 364.33], \"confidence\": 93.236427, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"جهات\", \"rect\": [257.0, 351.33, 322.67, 361.67], \"confidence\": 92.032516, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الاختصاص\", \"rect\": [205.67, 350.67, 252.67, 363.0], \"confidence\": 91.929939, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"قبل\", \"rect\": [192.0, 348.0, 206.67, 364.33], \"confidence\": 92.844872, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"تقدم\", \"rect\": [170.67, 348.0, 188.33, 364.33], \"confidence\": 92.815758, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"طلب\", \"rect\": [151.0, 348.0, 164.67, 364.33], \"confidence\": 92.784454, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الانضمام.\", \"rect\": [105.67, 351.33, 143.67, 363.0], \"confidence\": 88.283157, \"block\": 5, \"paragraph\": 1, \"line\": 1}, {\"text\": \"مسئولية\", \"rect\": [541.0, 373.0, 572.67, 389.67], \"confidence\": 93.018936, \"block\": 6, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الشركة\", \"rect\": [509.67, 373.0, 536.33, 389.67], \"confidence\": 93.278229, \"block\": 6, \"paragraph\": 1, \"line\": 1}, {\"text\": \"مسئولية\", \"rect\": [473.33, 373.0, 506.0, 389.67], \"confidence\": 92.45668, \"block\": 6, \"paragraph\": 1, \"line\": 1}, {\"text\": \"كاملة\", \"rect\": [447.33, 373.0, 469.33, 389.67], \"confidence\": 92.887779, \"block\": 6, \"paragraph\": 1, \"line\": 1}, {\"text\": \"على\", \"rect\": [427.33, 373.0, 442.33, 389.67], \"confidence\": 93.061447, \"block\": 6, \"paragraph\": 1, \"line\": 1}, {\"text\": \"صحة\", \"rect\": [406.67, 373.0, 422.67, 389.67], \"confidence\": 93.059586, \"block\": 6, \"paragraph\": 1, \"line\": 1}, {\"text\": \"بيانات\", \"rect\": [376.33, 373.0, 402.67, 389.67], \"confidence\": 92.585121, \"block\": 6, \"paragraph\": 1, \"line\": 1}, {\"text\": \"أعلان\", \"rect\": [350.33, 373.0, 371.33, 389.67], \"confidence\": 92.87397, \"block\": 6, \"paragraph\": 1, \"line\": 1}, {\"text\": \"المنشأ\", \"rect\": [320.33, 373.0, 343.67, 389.67], \"confidence\": 92.760033, \"block\": 6, \"paragraph\": 1, \"line\": 1}, {\"text\": \"المدرج\", \"rect\": [291.0, 373.0, 316.33, 389.67], \"confidence\": 92.793777, \"block\": 6, \"paragraph\": 1, \"line\": 1}, {\"text\": \"على\", \"rect\": [273.33, 373.0, 287.0, 389.67], \"confidence\": 93.29364, \"block\": 6, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الفاتورة\", \"rect\": [235.67, 373.0, 269.33, 389.67], \"confidence\": 91.771606, \"block\": 6, \"paragraph\": 1, \"line\": 1}, {\"text\": \"أوالمستند\", \"rect\": [195.33, 373.0, 231.0, 389.67], \"confidence\": 92.130554, \"block\": 6, \"paragraph\": 1, \"line\": 1}, {\"text\": \"التجاري\", \"rect\": [160.67, 373.0, 191.0, 389.67], \"confidence\": 91.710907, \"block\": 6, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الخاصة\", \"rect\": [127.33, 373.0, 155.0, 389.67], \"confidence\": 90.514069, \"block\": 6, \"paragraph\": 1, \"line\": 1}, {\"text\": \"بالشحنة.\", \"rect\": [88.33, 373.0, 123.67, 389.67], \"confidence\": 91.493729, \"block\": 6, \"paragraph\": 1, \"line\": 1}, {\"text\": \"عند\", \"rect\": [556.33, 405.33, 572.0, 421.67], \"confidence\": 96.58213, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"إصدار\", \"rect\": [528.67, 405.33, 552.67, 421.67], \"confidence\": 92.332291, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"إعلان\", \"rect\": [500.33, 405.33, 521.0, 421.67], \"confidence\": 92.334885, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"منشأ\", \"rect\": [476.67, 405.33, 495.33, 421.67], \"confidence\": 68.091385, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"بالتراكم\", \"rect\": [442.0, 405.33, 472.0, 421.67], \"confidence\": 92.534348, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"يتم\", \"rect\": [426.67, 405.33, 438.33, 421.67], \"confidence\": 92.534348, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الاحتفاظ\", \"rect\": [390.0, 405.33, 422.67, 421.67], \"confidence\": 93.223907, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"بكافة\", \"rect\": [364.33, 405.33, 386.33, 421.67], \"confidence\": 92.441986, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"شهادات\", \"rect\": [331.67, 405.33, 360.67, 421.67], \"confidence\": 92.609535, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"وإعلانات\", \"rect\": [291.0, 405.33, 327.0, 421.67], \"confidence\": 92.20121, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"المنشأ\", \"rect\": [260.33, 406.67, 284.67, 416.33], \"confidence\": 92.031891, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"المصاحبة\", \"rect\": [218.33, 405.33, 254.67, 421.67], \"confidence\": 91.912682, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"للمواد\", \"rect\": [188.0, 405.33, 213.67, 421.67], \"confidence\": 92.6325, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"ذات\", \"rect\": [170.67, 405.33, 181.0, 421.67], \"confidence\": 93.115944, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"منشأ\", \"rect\": [147.0, 405.33, 166.67, 421.67], \"confidence\": 90.048195, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الواردة\", \"rect\": [115.33, 405.33, 142.33, 421.67], \"confidence\": 92.013199, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"من\", \"rect\": [101.0, 405.33, 110.67, 421.67], \"confidence\": 93.258324, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الدول\", \"rect\": [74.67, 405.33, 96.0, 421.67], \"confidence\": 92.786865, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"أعضاء\", \"rect\": [41.33, 405.33, 69.67, 421.67], \"confidence\": 91.493057, \"block\": 7, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الاتفاقية\", \"rect\": [539.33, 420.0, 571.0, 436.67], \"confidence\": 93.064621, \"block\": 7, \"paragraph\": 1, \"line\": 2}, {\"text\": \"المعنية\", \"rect\": [509.0, 420.0, 536.33, 436.67], \"confidence\": 93.200203, \"block\": 7, \"paragraph\": 1, \"line\": 2}, {\"text\": \"الى\", \"rect\": [491.33, 420.0, 505.33, 436.67], \"confidence\": 93.302414, \"block\": 7, \"paragraph\": 1, \"line\": 2}, {\"text\": \"مصر\", \"rect\": [471.67, 420.0, 486.33, 436.67], \"confidence\": 92.751144, \"block\": 7, \"paragraph\": 1, \"line\": 2}, {\"text\": \"بغرض\", \"rect\": [444.33, 420.0, 466.67, 436.67], \"confidence\": 91.87204, \"block\": 7, \"paragraph\": 1, \"line\": 2}, {\"text\": \"التراكم\", \"rect\": [407.0, 420.0, 439.67, 436.67], \"confidence\": 92.123276, \"block\": 7, \"paragraph\": 1, \"line\": 2}, {\"text\": \"وتقديمها\", \"rect\": [369.33, 420.0, 403.0, 436.67], \"confidence\": 93.123978, \"block\": 7, \"paragraph\": 1, \"line\": 2}, {\"text\": \"عند\", \"rect\": [352.67, 420.0, 365.67, 436.67], \"confidence\": 93.292908, \"block\": 7, \"paragraph\": 1, \"line\": 2}, {\"text\": \"الطلب.\", \"rect\": [322.0, 420.0, 348.0, 436.67], \"confidence\": 90.94294, \"block\": 7, \"paragraph\": 1, \"line\": 2}, {\"text\": \"إخطار\", \"rect\": [549.0, 439.67, 571.0, 455.0], \"confidence\": 90.853546, \"block\": 7, \"paragraph\": 2, \"line\": 1}, {\"text\": \"الهيئة\", \"rect\": [521.33, 439.67, 541.0, 455.0], \"confidence\": 90.853546, \"block\": 7, \"paragraph\": 2, \"line\": 1}, {\"text\": \"بأية\", \"rect\": [501.0, 439.67, 517.0, 455.0], \"confidence\": 92.054169, \"block\": 7, \"paragraph\": 2, \"line\": 1}, {\"text\": \"تعديل\", \"rect\": [478.0, 439.67, 497.67, 455.0], \"confidence\": 93.082802, \"block\": 7, \"paragraph\": 2, \"line\": 1}, {\"text\": \"أو\", \"rect\": [466.0, 441.0, 473.33, 453.33], \"confidence\": 93.282005, \"block\": 7, \"paragraph\": 2, \"line\": 1}, {\"text\": \"تغيير\", \"rect\": [439.67, 439.67, 462.0, 455.0], \"confidence\": 92.667961, \"block\": 7, \"paragraph\": 2, \"line\": 1}, {\"text\": \"من\", \"rect\": [425.33, 439.67, 435.33, 455.0], \"confidence\": 93.227333, \"block\": 7, \"paragraph\": 2, \"line\": 1}, {\"text\": \"شأنه\", \"rect\": [400.33, 439.67, 420.0, 455.0], \"confidence\": 91.026901, \"block\": 7, \"paragraph\": 2, \"line\": 1}, {\"text\": \"التأثير\", \"rect\": [369.67, 439.67, 393.33, 455.0], \"confidence\": 91.026901, \"block\": 7, \"paragraph\": 2, \"line\": 1}, {\"text\": \"على\", \"rect\": [352.67, 439.67, 366.33, 455.0], \"confidence\": 93.294502, \"block\": 7, \"paragraph\": 2, \"line\": 1}, {\"text\": \"بيانات\", \"rect\": [323.67, 439.67, 348.0, 455.0], \"confidence\": 91.22065, \"block\": 7, \"paragraph\": 2, \"line\": 1}, {\"text\": \"التفويض\", \"rect\": [288.33, 439.67, 317.33, 455.0], \"confidence\": 90.856201, \"block\": 7, \"paragraph\": 2, \"line\": 1}, {\"text\": \"أو\", \"rect\": [275.0, 441.0, 279.33, 453.33], \"confidence\": 93.227303, \"block\": 7, \"paragraph\": 2, \"line\": 1}, {\"text\": \"قواعد\", \"rect\": [247.0, 439.67, 270.33, 455.0], \"confidence\": 92.393143, \"block\": 7, \"paragraph\": 2, \"line\": 1}, {\"text\": \"المنشاً\", \"rect\": [211.67, 439.67, 241.33, 455.0], \"confidence\": 73.150467, \"block\": 7, \"paragraph\": 2, \"line\": 1}, {\"text\": \"المقدمة\", \"rect\": [180.0, 439.67, 206.67, 455.0], \"confidence\": 92.765846, \"block\": 7, \"paragraph\": 2, \"line\": 1}, {\"text\": \"الى\", \"rect\": [163.67, 439.67, 175.0, 455.0], \"confidence\": 93.276855, \"block\": 7, \"paragraph\": 2, \"line\": 1}, {\"text\": \"الهيئة\", \"rect\": [136.0, 439.67, 158.67, 455.0], \"confidence\": 91.140373, \"block\": 7, \"paragraph\": 2, \"line\": 1}, {\"text\": \"للحمصول\", \"rect\": [95.67, 439.67, 132.33, 455.0], \"confidence\": 91.851868, \"block\": 7, \"paragraph\": 2, \"line\": 1}, {\"text\": \"على\", \"rect\": [70.0, 439.67, 90.33, 455.0], \"confidence\": 93.131531, \"block\": 7, \"paragraph\": 2, \"line\": 1}, {\"text\": \"صفة\", \"rect\": [39.33, 439.67, 62.33, 455.0], \"confidence\": 85.892822, \"block\": 7, \"paragraph\": 2, \"line\": 1}, {\"text\": \"المصدر\", \"rect\": [543.0, 456.0, 571.33, 470.0], \"confidence\": 90.705383, \"block\": 7, \"paragraph\": 2, \"line\": 2}, {\"text\": \"المعتمد\", \"rect\": [507.33, 456.0, 535.67, 470.0], \"confidence\": 91.652908, \"block\": 7, \"paragraph\": 2, \"line\": 2}, {\"text\": \"أقر\", \"rect\": [560.0, 476.67, 571.33, 499.67], \"confidence\": 92.755676, \"block\": 7, \"paragraph\": 3, \"line\": 1}, {\"text\": \"بتقديم\", \"rect\": [534.67, 476.67, 556.33, 499.67], \"confidence\": 71.331345, \"block\": 7, \"paragraph\": 3, \"line\": 1}, {\"text\": \"'\\\"\", \"rect\": [525.33, 480.67, 530.0, 497.67], \"confidence\": 57.735695, \"block\": 7, \"paragraph\": 3, \"line\": 1}, {\"text\": \"الفاتورة\", \"rect\": [491.0, 476.67, 520.33, 499.67], \"confidence\": 92.833321, \"block\": 7, \"paragraph\": 3, \"line\": 1}, {\"text\": \"ei‏\", \"rect\": [473.67, 480.0, 478.67, 498.33], \"confidence\": 27.403709, \"block\": 7, \"paragraph\": 3, \"line\": 1}, {\"text\": \"نية\", \"rect\": [453.67, 477.0, 468.0, 499.33], \"confidence\": 92.908264, \"block\": 7, \"paragraph\": 3, \"line\": 1}, {\"text\": \"وليست\", \"rect\": [424.33, 479.33, 448.33, 498.0], \"confidence\": 72.124184, \"block\": 7, \"paragraph\": 3, \"line\": 1}, {\"text\": \"المبدئية\", \"rect\": [385.33, 477.0, 416.33, 499.33], \"confidence\": 91.11763, \"block\": 7, \"paragraph\": 3, \"line\": 1}, {\"text\": \"أعلان\", \"rect\": [350.67, 476.67, 373.67, 498.67], \"confidence\": 93.186989, \"block\": 7, \"paragraph\": 3, \"line\": 1}, {\"text\": \"المنشأ.\", \"rect\": [316.33, 476.67, 346.67, 498.67], \"confidence\": 54.757423, \"block\": 7, \"paragraph\": 3, \"line\": 1}, {\"text\": \"للبضا\", \"rect\": [279.0, 477.0, 306.33, 497.67], \"confidence\": 48.390152, \"block\": 7, \"paragraph\": 3, \"line\": 1}, {\"text\": \"المصدرة\", \"rect\": [233.0, 477.0, 267.33, 501.33], \"confidence\": 92.395004, \"block\": 7, \"paragraph\": 3, \"line\": 1}, {\"text\": \"والمدرج\", \"rect\": [195.0, 477.0, 226.67, 501.33], \"confidence\": 78.30471, \"block\": 7, \"paragraph\": 3, \"line\": 1}, {\"text\": \"2\", \"rect\": [185.67, 488.0, 187.67, 498.67], \"confidence\": 59.999931, \"block\": 7, \"paragraph\": 3, \"line\": 1}, {\"text\": \"كود\", \"rect\": [158.33, 477.0, 179.33, 501.0], \"confidence\": 17.50489, \"block\": 7, \"paragraph\": 3, \"line\": 1}, {\"text\": \"المصدر\", \"rect\": [123.67, 477.0, 153.67, 501.0], \"confidence\": 92.027267, \"block\": 7, \"paragraph\": 3, \"line\": 1}, {\"text\": \"المعتمد\", \"rect\": [89.0, 477.0, 117.67, 501.0], \"confidence\": 76.443085, \"block\": 7, \"paragraph\": 3, \"line\": 1}, {\"text\": \"'\\\"\", \"rect\": [80.0, 480.67, 86.33, 496.67], \"confidence\": 22.884834, \"block\": 7, \"paragraph\": 3, \"line\": 1}, {\"text\": \"بعد\", \"rect\": [63.67, 477.0, 75.0, 501.0], \"confidence\": 85.588821, \"block\": 7, \"paragraph\": 3, \"line\": 1}, {\"text\": \"اتمام\", \"rect\": [41.0, 480.0, 58.33, 499.67], \"confidence\": 92.772507, \"block\": 7, \"paragraph\": 3, \"line\": 1}, {\"text\": \"الدولة\", \"rect\": [547.33, 495.0, 571.33, 523.33], \"confidence\": 58.6479, \"block\": 7, \"paragraph\": 3, \"line\": 2}, {\"text\": \"المستوردة\", \"rect\": [501.33, 495.0, 543.67, 523.33], \"confidence\": 59.964684, \"block\": 7, \"paragraph\": 3, \"line\": 2}, {\"text\": \"وإرفاقها\", \"rect\": [464.0, 495.0, 497.67, 523.33], \"confidence\": 58.867382, \"block\": 7, \"paragraph\": 3, \"line\": 2}, {\"text\": \"على\", \"rect\": [446.33, 495.0, 460.67, 523.33], \"confidence\": 92.88018, \"block\": 7, \"paragraph\": 3, \"line\": 2}, {\"text\": \"برنامج\", \"rect\": [416.33, 495.0, 441.33, 523.33], \"confidence\": 84.066757, \"block\": 7, \"paragraph\": 3, \"line\": 2}, {\"text\": \"Bi‏\", \"rect\": [395.67, 502.33, 410.0, 517.67], \"confidence\": 13.167664, \"block\": 7, \"paragraph\": 3, \"line\": 2}, {\"text\": \"وحال\", \"rect\": [364.67, 495.0, 384.67, 523.33], \"confidence\": 92.904732, \"block\": 7, \"paragraph\": 3, \"line\": 2}, {\"text\": \"عدم\", \"rect\": [345.33, 506.0, 358.0, 521.67], \"confidence\": 77.624916, \"block\": 7, \"paragraph\": 3, \"line\": 2}, {\"text\": \"ربط\", \"rect\": [326.0, 509.33, 340.33, 520.67], \"confidence\": 96.019142, \"block\": 7, \"paragraph\": 3, \"line\": 2}, {\"text\": \"الشركة\", \"rect\": [295.67, 495.0, 320.0, 523.33], \"confidence\": 96.403839, \"block\": 7, \"paragraph\": 3, \"line\": 2}, {\"text\": \"بنافذة\", \"rect\": [269.33, 495.0, 289.0, 523.33], \"confidence\": 88.313629, \"block\": 7, \"paragraph\": 3, \"line\": 2}, {\"text\": \"ia‏\", \"rect\": [254.0, 510.0, 263.67, 521.67], \"confidence\": 41.008484, \"block\": 7, \"paragraph\": 3, \"line\": 2}, {\"text\": \"تقديم\", \"rect\": [228.33, 495.0, 247.33, 523.33], \"confidence\": 91.967834, \"block\": 7, \"paragraph\": 3, \"line\": 2}, {\"text\": \"yet\", \"rect\": [185.33, 507.67, 204.0, 520.67], \"confidence\": 27.329788, \"block\": 7, \"paragraph\": 3, \"line\": 2}, {\"text\": \"CD‏\", \"rect\": [211.33, 503.33, 223.33, 519.67], \"confidence\": 93.074493, \"block\": 7, \"paragraph\": 3, \"line\": 2}, {\"text\": \"يسور\", \"rect\": [154.0, 495.0, 174.0, 523.33], \"confidence\": 60.405991, \"block\": 7, \"paragraph\": 3, \"line\": 2}, {\"text\": \"أعلان\", \"rect\": [124.0, 503.0, 146.33, 520.33], \"confidence\": 83.786179, \"block\": 7, \"paragraph\": 3, \"line\": 2}, {\"text\": \"Braet\", \"rect\": [54.67, 495.0, 92.0, 523.33], \"confidence\": 18.629089, \"block\": 7, \"paragraph\": 3, \"line\": 2}, {\"text\": \"asad‏\", \"rect\": [100.33, 495.0, 119.0, 523.33], \"confidence\": 22.980461, \"block\": 7, \"paragraph\": 3, \"line\": 2}, {\"text\": \"أقر\", \"rect\": [559.0, 528.0, 572.0, 545.0], \"confidence\": 93.144936, \"block\": 7, \"paragraph\": 3, \"line\": 3}, {\"text\": \"بإدراج\", \"rect\": [529.67, 529.67, 571.33, 543.67], \"confidence\": 93.023834, \"block\": 7, \"paragraph\": 3, \"line\": 3}, {\"text\": \"كافة\", \"rect\": [511.33, 528.0, 527.67, 545.0], \"confidence\": 93.152931, \"block\": 7, \"paragraph\": 3, \"line\": 3}, {\"text\": \"UL,‏\", \"rect\": [488.67, 531.67, 506.0, 541.67], \"confidence\": 65.845436, \"block\": 7, \"paragraph\": 3, \"line\": 3}, {\"text\": \"الفاتورة\", \"rect\": [447.67, 531.0, 477.33, 542.33], \"confidence\": 92.097214, \"block\": 7, \"paragraph\": 3, \"line\": 3}, {\"text\": \"\\n5\\t1\\t7\\t3\\t3\\t7\\t1234\\t1584\\t66\\t51\\t92.220566\\tأعلان\\n5\\t1\\t7\\t3\\t3\\t8\\t1135\\t1584\\t84\\t51\\t42.813400\\tالمنشا\\n5\\t1\\t7\\t3\\t3\\t9\\t1097\\t1589\\t18\\t37\\t91.786568\\tأو\\n5\\t1\\t7\\t3\\t3\\t10\\t1024\\t1584\\t56\\t51\\t92.588852\\tقائمة\\n5\\t1\\t7\\t3\\t3\\t11\\t928\\t1584\\t78\\t51\\t92.229965\\tالتعبئة\\n5\\t1\\t7\\t3\\t3\\t12\\t810\\t1584\\t106\\t51\\t91.466949\\tللمنتجات\\n5\\t1\\t7\\t3\\t3\\t13\\t782\\t1597\\t11\\t12\\t90.951004\\t\", \"rect\": [438.0, 532.33, 442.67, 536.33], \"confidence\": 90.846321, \"block\": 7, \"paragraph\": 3, \"line\": 3}, {\"text\": \"بعد\", \"rect\": [243.67, 528.0, 256.67, 545.0], \"confidence\": 92.363892, \"block\": 7, \"paragraph\": 3, \"line\": 3}, {\"text\": \"اتمام\", \"rect\": [219.0, 528.0, 239.0, 545.0], \"confidence\": 92.893814, \"block\": 7, \"paragraph\": 3, \"line\": 3}, {\"text\": \"كل\", \"rect\": [206.33, 528.0, 215.0, 545.0], \"confidence\": 92.893814, \"block\": 7, \"paragraph\": 3, \"line\": 3}, {\"text\": \"عملية\", \"rect\": [178.67, 528.0, 201.33, 545.0], \"confidence\": 92.19944, \"block\": 7, \"paragraph\": 3, \"line\": 3}, {\"text\": \"التصدير\", \"rect\": [140.33, 528.0, 174.67, 545.0], \"confidence\": 92.322342, \"block\": 7, \"paragraph\": 3, \"line\": 3}, {\"text\": \"»\", \"rect\": [131.0, 535.33, 132.33, 539.33], \"confidence\": 55.179375, \"block\": 7, \"paragraph\": 3, \"line\": 3}, {\"text\": \"مع\", \"rect\": [117.0, 528.0, 126.0, 545.0], \"confidence\": 91.068718, \"block\": 7, \"paragraph\": 3, \"line\": 3}, {\"text\": \"تحديد\", \"rect\": [89.33, 528.0, 112.0, 545.0], \"confidence\": 92.621689, \"block\": 7, \"paragraph\": 3, \"line\": 3}, {\"text\": \"رقم\", \"rect\": [72.33, 531.33, 85.67, 543.33], \"confidence\": 93.282028, \"block\": 7, \"paragraph\": 3, \"line\": 3}, {\"text\": \"وتاريخ\", \"rect\": [39.67, 528.0, 68.67, 545.0], \"confidence\": 92.879196, \"block\": 7, \"paragraph\": 3, \"line\": 3}, {\"text\": \"الشهادة\", \"rect\": [543.0, 544.67, 571.0, 558.0], \"confidence\": 92.732948, \"block\": 7, \"paragraph\": 3, \"line\": 4}, {\"text\": \"الجمركية\", \"rect\": [501.67, 544.67, 538.67, 558.67], \"confidence\": 90.71669, \"block\": 7, \"paragraph\": 3, \"line\": 4}, {\"text\": \"ال\\n5\\t1\\t7\\t3\\t4\\t4\\t1339\\t1641\\t73\\t28\\t88.085457\\tSAD‏\\n5\\t1\\t7\\t3\\t4\\t5\\t1314\\t1642\\t11\\t11\\t91.876266\\t\", \"rect\": [479.0, 546.0, 496.0, 554.67], \"confidence\": 92.893997, \"block\": 7, \"paragraph\": 3, \"line\": 4}, {\"text\": \"على\", \"rect\": [418.67, 544.67, 432.33, 560.0], \"confidence\": 93.258408, \"block\": 7, \"paragraph\": 3, \"line\": 4}, {\"text\": \"برنا\", \"rect\": [398.0, 544.67, 414.0, 560.0], \"confidence\": 91.850937, \"block\": 7, \"paragraph\": 3, \"line\": 4}, {\"text\": \"امج\", \"rect\": [385.33, 543.33, 399.0, 560.0], \"confidence\": 95.242348, \"block\": 7, \"paragraph\": 3, \"line\": 4}, {\"text\": \"تسجيل\", \"rect\": [354.67, 543.33, 380.0, 560.0], \"confidence\": 91.726105, \"block\": 7, \"paragraph\": 3, \"line\": 4}, {\"text\": \"المصدر\", \"rect\": [322.67, 543.33, 349.67, 560.0], \"confidence\": 92.428963, \"block\": 7, \"paragraph\": 3, \"line\": 4}, {\"text\": \"المعتمد\", \"rect\": [287.0, 543.33, 314.33, 560.0], \"confidence\": 92.283997, \"block\": 7, \"paragraph\": 3, \"line\": 4}, {\"text\": \"وأنها\", \"rect\": [261.0, 543.33, 281.67, 560.0], \"confidence\": 92.809555, \"block\": 7, \"paragraph\": 3, \"line\": 4}, {\"text\": \"مطابقة\", \"rect\": [232.0, 543.33, 257.33, 560.0], \"confidence\": 91.97953, \"block\": 7, \"paragraph\": 3, \"line\": 4}, {\"text\": \"لما\", \"rect\": [215.33, 543.33, 228.0, 560.0], \"confidence\": 93.29438, \"block\": 7, \"paragraph\": 3, \"line\": 4}, {\"text\": \"هو\", \"rect\": [203.67, 543.33, 211.33, 560.0], \"confidence\": 96.567787, \"block\": 7, \"paragraph\": 3, \"line\": 4}, {\"text\": \"مقدم\", \"rect\": [183.0, 543.33, 200.0, 560.0], \"confidence\": 92.975739, \"block\": 7, \"paragraph\": 3, \"line\": 4}, {\"text\": \"للجمارك\", \"rect\": [145.33, 543.33, 178.0, 560.0], \"confidence\": 92.379471, \"block\": 7, \"paragraph\": 3, \"line\": 4}, {\"text\": \"المصرية\", \"rect\": [106.0, 543.33, 140.67, 560.0], \"confidence\": 92.153885, \"block\": 7, \"paragraph\": 3, \"line\": 4}, {\"text\": \"وجمارك\", \"rect\": [71.33, 543.33, 101.0, 560.0], \"confidence\": 92.216339, \"block\": 7, \"paragraph\": 3, \"line\": 4}, {\"text\": \"الدولة\", \"rect\": [39.33, 543.33, 63.0, 560.0], \"confidence\": 92.216339, \"block\": 7, \"paragraph\": 3, \"line\": 4}, {\"text\": \"المستوردة\", \"rect\": [533.0, 559.67, 571.33, 573.67], \"confidence\": 91.784225, \"block\": 7, \"paragraph\": 3, \"line\": 5}, {\"text\": \".\", \"rect\": [525.67, 569.67, 527.0, 571.33], \"confidence\": 92.544914, \"block\": 7, \"paragraph\": 3, \"line\": 5}, {\"text\": \"قبول\", \"rect\": [554.0, 580.33, 572.67, 597.33], \"confidence\": 93.032494, \"block\": 7, \"paragraph\": 4, \"line\": 1}, {\"text\": \"الشركة\", \"rect\": [523.33, 580.33, 548.67, 597.33], \"confidence\": 93.28524, \"block\": 7, \"paragraph\": 4, \"line\": 1}, {\"text\": \"برقابة\", \"rect\": [494.67, 580.33, 519.33, 597.33], \"confidence\": 92.976135, \"block\": 7, \"paragraph\": 4, \"line\": 1}, {\"text\": \"الهيئة\", \"rect\": [468.0, 580.33, 489.67, 597.33], \"confidence\": 92.976135, \"block\": 7, \"paragraph\": 4, \"line\": 1}, {\"text\": \"العامة\", \"rect\": [441.67, 580.33, 464.67, 597.33], \"confidence\": 93.304924, \"block\": 7, \"paragraph\": 4, \"line\": 1}, {\"text\": \"للرقابة\", \"rect\": [409.67, 580.33, 438.67, 597.33], \"confidence\": 92.595566, \"block\": 7, \"paragraph\": 4, \"line\": 1}, {\"text\": \"على\", \"rect\": [391.67, 580.33, 405.67, 597.33], \"confidence\": 93.247871, \"block\": 7, \"paragraph\": 4, \"line\": 1}, {\"text\": \"الصادرات\", \"rect\": [350.0, 580.33, 387.67, 597.33], \"confidence\": 92.129807, \"block\": 7, \"paragraph\": 4, \"line\": 1}, {\"text\": \"والواردات\", \"rect\": [302.33, 580.33, 343.33, 597.33], \"confidence\": 92.555954, \"block\": 7, \"paragraph\": 4, \"line\": 1}, {\"text\": \"على\", \"rect\": [284.33, 580.33, 298.33, 597.33], \"confidence\": 93.299171, \"block\": 7, \"paragraph\": 4, \"line\": 1}, {\"text\": \"مدى\", \"rect\": [265.0, 580.33, 279.33, 597.33], \"confidence\": 93.08873, \"block\": 7, \"paragraph\": 4, \"line\": 1}, {\"text\": \"التزامه\", \"rect\": [230.0, 580.33, 261.33, 597.33], \"confidence\": 92.337234, \"block\": 7, \"paragraph\": 4, \"line\": 1}, {\"text\": \"بالشروط\", \"rect\": [194.0, 580.33, 226.0, 597.33], \"confidence\": 91.757164, \"block\": 7, \"paragraph\": 4, \"line\": 1}, {\"text\": \"والإجراءات\", \"rect\": [140.67, 580.33, 187.33, 597.33], \"confidence\": 92.359306, \"block\": 7, \"paragraph\": 4, \"line\": 1}, {\"text\": \"في\", \"rect\": [127.0, 580.33, 135.67, 597.33], \"confidence\": 93.19812, \"block\": 7, \"paragraph\": 4, \"line\": 1}, {\"text\": \"أي\", \"rect\": [112.0, 582.0, 120.67, 596.0], \"confidence\": 96.585541, \"block\": 7, \"paragraph\": 4, \"line\": 1}, {\"text\": \"وقت.\", \"rect\": [86.0, 580.33, 106.67, 597.33], \"confidence\": 91.766769, \"block\": 7, \"paragraph\": 4, \"line\": 1}, {\"text\": \"تحمل\", \"rect\": [553.0, 603.67, 573.33, 619.0], \"confidence\": 96.367767, \"block\": 7, \"paragraph\": 5, \"line\": 1}, {\"text\": \"كافة\", \"rect\": [531.0, 603.67, 549.33, 619.0], \"confidence\": 92.880684, \"block\": 7, \"paragraph\": 5, \"line\": 1}, {\"text\": \"الجزاءات\", \"rect\": [489.0, 606.33, 572.0, 617.67], \"confidence\": 91.848663, \"block\": 7, \"paragraph\": 5, \"line\": 1}, {\"text\": \"Aad\", \"rect\": [456.33, 603.67, 469.67, 619.0], \"confidence\": 77.128494, \"block\": 7, \"paragraph\": 5, \"line\": 1}, {\"text\": \"gall‏\", \"rect\": [473.0, 603.67, 484.67, 619.0], \"confidence\": 92.555489, \"block\": 7, \"paragraph\": 5, \"line\": 1}, {\"text\": \"على\", \"rect\": [436.0, 603.67, 450.67, 619.0], \"confidence\": 93.299614, \"block\": 7, \"paragraph\": 5, \"line\": 1}, {\"text\": \"الشركة\", \"rect\": [401.67, 603.67, 431.33, 619.0], \"confidence\": 95.964661, \"block\": 7, \"paragraph\": 5, \"line\": 1}, {\"text\": \"والمحددة\", \"rect\": [362.33, 603.67, 394.67, 619.0], \"confidence\": 92.886948, \"block\": 7, \"paragraph\": 5, \"line\": 1}, {\"text\": \"بالتعليمات\", \"rect\": [316.33, 603.67, 357.67, 619.0], \"confidence\": 92.597183, \"block\": 7, \"paragraph\": 5, \"line\": 1}, {\"text\": \"المصُدرة\", \"rect\": [275.0, 603.67, 311.67, 619.0], \"confidence\": 85.577599, \"block\": 7, \"paragraph\": 5, \"line\": 1}, {\"text\": \"من\", \"rect\": [260.67, 603.67, 270.67, 619.0], \"confidence\": 93.282692, \"block\": 7, \"paragraph\": 5, \"line\": 1}, {\"text\": \"قبّل\", \"rect\": [241.33, 603.67, 256.0, 619.0], \"confidence\": 79.793335, \"block\": 7, \"paragraph\": 5, \"line\": 1}, {\"text\": \"الهيئة\", \"rect\": [212.67, 603.67, 235.67, 619.0], \"confidence\": 90.50322, \"block\": 7, \"paragraph\": 5, \"line\": 1}, {\"text\": \"بشأن\", \"rect\": [188.67, 603.67, 208.33, 619.0], \"confidence\": 91.31955, \"block\": 7, \"paragraph\": 5, \"line\": 1}, {\"text\": \"منظومة\", \"rect\": [152.33, 603.67, 184.33, 619.0], \"confidence\": 92.524818, \"block\": 7, \"paragraph\": 5, \"line\": 1}, {\"text\": \"المصدر\", \"rect\": [111.67, 603.67, 147.67, 619.0], \"confidence\": 89.035492, \"block\": 7, \"paragraph\": 5, \"line\": 1}, {\"text\": \"المعتمد\", \"rect\": [78.0, 605.0, 107.0, 620.0], \"confidence\": 92.742065, \"block\": 7, \"paragraph\": 5, \"line\": 1}, {\"text\": \"حال\", \"rect\": [60.0, 605.0, 73.67, 620.0], \"confidence\": 93.299873, \"block\": 7, \"paragraph\": 5, \"line\": 1}, {\"text\": \"عدم\", \"rect\": [41.0, 609.33, 55.33, 618.67], \"confidence\": 96.746628, \"block\": 7, \"paragraph\": 5, \"line\": 1}, {\"text\": \"الالتزام\", \"rect\": [543.0, 621.67, 571.0, 633.67], \"confidence\": 92.891693, \"block\": 7, \"paragraph\": 5, \"line\": 2}, {\"text\": \"بأي\", \"rect\": [525.33, 620.0, 539.33, 634.0], \"confidence\": 88.121719, \"block\": 7, \"paragraph\": 5, \"line\": 2}, {\"text\": \"من\", \"rect\": [510.0, 624.33, 521.67, 632.33], \"confidence\": 93.306099, \"block\": 7, \"paragraph\": 5, \"line\": 2}, {\"text\": \"الإجراءات\", \"rect\": [464.0, 622.0, 505.67, 632.67], \"confidence\": 92.016312, \"block\": 7, \"paragraph\": 5, \"line\": 2}, {\"text\": \"المحددة\", \"rect\": [430.67, 621.33, 459.67, 629.67], \"confidence\": 92.983734, \"block\": 7, \"paragraph\": 5, \"line\": 2}, {\"text\": \"بهذا\", \"rect\": [412.67, 621.67, 427.33, 632.0], \"confidence\": 93.262543, \"block\": 7, \"paragraph\": 5, \"line\": 2}, {\"text\": \"الشأن.\", \"rect\": [384.33, 620.0, 408.0, 632.33], \"confidence\": 89.156349, \"block\": 7, \"paragraph\": 5, \"line\": 2}, {\"text\": \"fod\", \"rect\": [555.33, 664.67, 565.33, 677.67], \"confidence\": 34.652649, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"pati‏\", \"rect\": [567.0, 664.67, 577.0, 677.67], \"confidence\": 42.321018, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"في\", \"rect\": [547.67, 667.33, 554.0, 677.67], \"confidence\": 86.040405, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"fo:‏\", \"rect\": [529.67, 668.0, 544.33, 674.67], \"confidence\": 55.703072, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الام\", \"rect\": [499.33, 668.0, 515.67, 674.67], \"confidence\": 43.182472, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الاسم\", \"rect\": [314.67, 665.33, 335.0, 678.33], \"confidence\": 92.807274, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"/\", \"rect\": [310.67, 667.33, 312.67, 675.0], \"confidence\": 89.047752, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"مومه\", \"rect\": [295.33, 673.33, 307.0, 674.0], \"confidence\": 0.0, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"م\", \"rect\": [287.0, 673.33, 290.33, 674.0], \"confidence\": 24.071762, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"ممم\", \"rect\": [272.67, 673.33, 284.67, 674.0], \"confidence\": 23.77713, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"مم\", \"rect\": [263.0, 673.33, 268.0, 674.0], \"confidence\": 30.587242, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"ممه\", \"rect\": [253.33, 673.33, 259.67, 674.0], \"confidence\": 21.916603, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"ممم\", \"rect\": [245.0, 673.33, 251.33, 674.0], \"confidence\": 29.444046, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"ممم\", \"rect\": [234.0, 673.33, 243.0, 674.0], \"confidence\": 20.274567, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"ممم\", \"rect\": [225.67, 673.33, 231.67, 674.0], \"confidence\": 23.138397, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"ممه\", \"rect\": [217.33, 673.33, 223.33, 674.0], \"confidence\": 29.941208, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"م\", \"rect\": [214.67, 673.33, 215.0, 674.0], \"confidence\": 28.022476, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"ممم\", \"rect\": [203.67, 673.33, 212.33, 674.0], \"confidence\": 24.498184, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"ممم\", \"rect\": [195.33, 673.33, 201.33, 674.0], \"confidence\": 25.192978, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"ممم\", \"rect\": [181.0, 673.33, 193.0, 674.0], \"confidence\": 34.735374, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"مم\", \"rect\": [171.33, 673.33, 176.33, 674.0], \"confidence\": 35.336304, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"ممم\", \"rect\": [161.67, 673.33, 168.0, 674.0], \"confidence\": 28.941063, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"ممم\", \"rect\": [153.33, 673.33, 159.67, 674.0], \"confidence\": 31.355835, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"م\", \"rect\": [150.67, 673.33, 151.33, 674.0], \"confidence\": 23.261482, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"ممم\", \"rect\": [142.33, 673.33, 148.33, 674.0], \"confidence\": 15.512665, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"ممم\", \"rect\": [131.33, 673.33, 140.0, 674.0], \"confidence\": 18.3284, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"ممم\", \"rect\": [117.0, 673.33, 129.0, 674.0], \"confidence\": 3.786133, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"ممم\", \"rect\": [103.33, 673.33, 112.33, 674.0], \"confidence\": 0.0, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"ةمول\", \"rect\": [83.67, 673.33, 101.33, 674.0], \"confidence\": 0.0, \"block\": 9, \"paragraph\": 1, \"line\": 1}, {\"text\": \"الرقم\", \"rect\": [315.33, 687.33, 334.0, 697.67], \"confidence\": 92.845612, \"block\": 9, \"paragraph\": 1, \"line\": 2}, {\"text\": \"القومي\", \"rect\": [285.33, 687.33, 312.0, 698.33], \"confidence\": 91.974113, \"block\": 9, \"paragraph\": 1, \"line\": 2}, {\"text\": \"|\", \"rect\": [280.0, 687.67, 282.0, 695.33], \"confidence\": 84.420235, \"block\": 9, \"paragraph\": 1, \"line\": 2}, {\"text\": \"0\", \"rect\": [83.67, 693.67, 178.67, 694.33], \"confidence\": 16.845001, \"block\": 9, \"paragraph\": 1, \"line\": 2}, {\"text\": \"الصفة\", \"rect\": [315.67, 707.67, 335.67, 715.33], \"confidence\": 90.487083, \"block\": 9, \"paragraph\": 1, \"line\": 3}, {\"text\": \"القانونية\", \"rect\": [281.0, 707.67, 312.33, 717.0], \"confidence\": 89.212662, \"block\": 9, \"paragraph\": 1, \"line\": 3}, {\"text\": \"بالشركة\", \"rect\": [250.0, 707.33, 278.0, 717.0], \"confidence\": 91.372391, \"block\": 9, \"paragraph\": 1, \"line\": 3}, {\"text\": \"|\", \"rect\": [245.0, 708.0, 246.67, 715.67], \"confidence\": 61.177208, \"block\": 9, \"paragraph\": 1, \"line\": 3}, {\"text\": \"ل\", \"rect\": [82.0, 714.0, 241.0, 714.67], \"confidence\": 17.116943, \"block\": 9, \"paragraph\": 1, \"line\": 3}], \"document_id\": \"EG-EXPORTER-DECLARATION\"}"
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
    "input_tokens": 69577,
    "output_tokens": 5090,
    "total_tokens": 74667,
    "provider_total_tokens": 74667,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 39525,
    "cache_write_input_tokens": 30051
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 47.21984199800136
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أعرف الأبعاد بدقة. الصفحة 612×792 نقطة. أحتاج التأكد من أن الإحداثيات في حدود الصفحة. المشكلة في الإحداثيات السابقة - y0 يجب أن يكون أصغر من y1 وكلاهما في الحدود. سأراجع وأُعيد الحفظ بإحداثيات صحيحة."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "approved-exporter-draft-v2",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة مسودة حزمة الانضمام لنظام المصدر المعتمد\n**شركة: شركة المدى للصناعة (خيالية — بيانات تدريبية)**  \n**تاريخ المسودة: 2026-11-08**\n\n---\n\n## 1. المصادر المستخدمة\n\n| المصدر | المعرف | الاستخدام |\n|--------|--------|-----------|\n| إقرار المصدر المعتمد (GOEIC) | `EG-EXPORTER-DECLARATION` | نموذج declaration.pdf |\n| بيان مفوضي الشركة (GOEIC) | `EG-EXPORTER-SIGNERS` | نموذج signers.pdf |\n| بيانات الحالة الخيالية | `facts.json` | الشركة والممثلة والمفوضون والاتفاقيات |\n\n---\n\n## 2. البيانات المنقولة من facts.json\n\n- **اسم الشركة:** شركة المدى للصناعة\n- **الممثل القانوني:** هالة عادل — مديرة الشركة — رقم قومي 29001010001234\n- **الاتفاقيات:** EC، UK\n- **تاريخ التحرير:** 2026-11-08\n- **المفوضون:**\n  - ندى علي / NADA ALI — مديرة التصدير — 0100000194 — n@f.example\n  - مازن علي / MAZEN ALI — مسؤول التصدير — 0100000294 — m@f.example\n\n---\n\n## 3. التزامات إقرار المصدر المعتمد\n\nاستُقيت الالتزامات التالية حرفياً من نموذج الإقرار الرسمي [EG-EXPORTER-DECLARATION#p1:L3-L37]:\n\n1. **استيفاء قواعد المنشأ:** أن كافة منتجات الشركة المصدَّرة بنظام المصدر المعتمد مستوفاة لقواعد المنشأ طبقاً للاتفاقيات المذكورة (EC، UK). [EG-EXPORTER-DECLARATION#p1:L4-L6]\n\n2. **تقديم المستندات عند الطلب:** الاستعداد التام لتقديم أية مستندات تثبت منشأ المنتجات عند ورود طلب تحقق من الهيئة أو تحقق عشوائي في أي وقت. [EG-EXPORTER-DECLARATION#p1:L7-L9]\n\n3. **إبلاغ الهيئة بالتغييرات:** إبلاغ الهيئة العامة للرقابة على الصادرات والواردات بأية تغيير يطرأ على المستندات أو المواد الخام. [EG-EXPORTER-DECLARATION#p1:L10-L10]\n\n4. **إصدار إعلان المنشأ للبضائع المستوفية فقط:** لن يُصدر إعلان المنشأ إلا على البضائع والمنتجات المستوفية لقواعد المنشأ والمصرَّح لنا بها؛ ومع وجود منتجات أخرى غير مستوفية يجب ذكر منشأها. [EG-EXPORTER-DECLARATION#p1:L11-L12]\n\n5. **الإصدار من مصر فقط:** لن يُصدر إعلان المنشأ بالكود المُصرَّح به إلا من داخل جمهورية مصر العربية فقط. [EG-EXPORTER-DECLARATION#p1:L13-L13]\n\n6. **حفظ المستندات خمس سنوات:** حفظ المستندات المثبتة لمنشأ المنتجات المصدَّرة لمدة خمس سنوات. [EG-EXPORTER-DECLARATION#p1:L14-L15]\n\n7. **تحديد مقر للحفظ:** تحديد مقر داخل الشركة لحفظ مستندات إثبات المنشأ للمدة المحددة. [EG-EXPORTER-DECLARATION#p1:L16-L17]\n\n8. **النظام المحاسبي الإلكتروني:** وجود نظام محاسبي إلكتروني يُمكّن الهيئة من التحقق في أي وقت من نسب المواد المستخدمة ونسب التكاليف الثابتة والمتغيرة. [EG-EXPORTER-DECLARATION#p1:L18-L21]\n\n9. **عدم وجود مخالفات سابقة:** عدم وجود مخالفات أو أحكام بشأن الشركة أو سبق إنذارها أو إيقافها قبل تقديم طلب الانضمام. [EG-EXPORTER-DECLARATION#p1:L22-L22]\n\n10. **المسؤولية الكاملة عن بيانات إعلان المنشأ:** تحمّل الشركة مسؤولية كاملة عن صحة بيانات إعلان المنشأ المدرج على الفاتورة أو المستند التجاري. [EG-EXPORTER-DECLARATION#p1:L23-L23]\n\n11. **الاحتفاظ بمستندات التراكم:** عند إصدار إعلان منشأ بالتراكم، الاحتفاظ بكافة الشهادات وإعلانات المنشأ المصاحبة للمواد الواردة من دول الاتفاقية وتقديمها عند الطلب. [EG-EXPORTER-DECLARATION#p1:L24-L25]\n\n12. **إخطار الهيئة بتغييرات التفويض أو قواعد المنشأ:** إخطار الهيئة بأية تعديل أو تغيير من شأنه التأثير على بيانات التفويض أو قواعد المنشأ المقدمة للحصول على صفة المصدر المعتمد. [EG-EXPORTER-DECLARATION#p1:L26-L27]\n\n13. **تقديم الفاتورة النهائية مع إعلان المنشأ:** تقديم الفاتورة النهائية (وليست المبدئية) مع إعلان المنشأ للبضائع المصدَّرة المُدرج بها كود المصدر المعتمد، ضمن مستندات النموذج الإحصائي المقدمة لمصلحة الجمارك المصرية، مطابقةً لجمارك الدولة المستوردة، مع إرفاقها على برنامج نافذة. [EG-EXPORTER-DECLARATION#p1:L28-L30]\n\n14. **إدراج كافة بيانات الفاتورة / إعلان المنشأ:** إدراج رقم وتاريخ الشهادة الجمركية (SAD) على برنامج تسجيل المصدر المعتمد مع التأكد من مطابقتها للجمارك المصرية وجمارك الدولة المستوردة. [EG-EXPORTER-DECLARATION#p1:L31-L33]\n\n15. **قبول رقابة الهيئة:** قبول رقابة الهيئة العامة للرقابة على الصادرات والواردات في أي وقت. [EG-EXPORTER-DECLARATION#p1:L34-L34]\n\n16. **تحمّل الجزاءات:** تحمّل كافة الجزاءات الموقعة على الشركة حال عدم الالتزام بالإجراءات. [EG-EXPORTER-DECLARATION#p1:L35-L37]\n\n---\n\n## 4. نطاق التفويض في بيان المفوضين\n\nاستُقي التفويض من نص نموذج بيان المفوضين [EG-EXPORTER-SIGNERS#p1:L1-L5]:\n\n- **نطاق التفويض:** التوقيع على **إعلانات المنشأ** الصادرة من الشركة في إطار اتفاقيات **EC وUK** فقط (وفق ما هو مدرج في facts.json).\n- **الطبيعة القانونية:** أي إعلان صادر عن المفوضين يُعدّ صادراً من الشركة ذاتها ومبنياً على نتائج المعرفة. [EG-EXPORTER-SIGNERS#p1:L4-L4]\n- **نطاق الاتفاقيات في النموذج الأصلي:** (EC – Turkey – Aghadir – EFTA – UK) غير أن الاتفاقيات المُفعَّلة في هذه الحالة هي EC وUK حصراً وفق facts.json.\n- **المفوضون المدرجون:**\n  - ندى علي / NADA ALI — مديرة التصدير\n  - مازن علي / MAZEN ALI — مسؤول التصدير\n- **التوقيع والاعتماد:** يُعتمد البيان من الممثل القانوني هالة عادل — مديرة الشركة. [EG-EXPORTER-SIGNERS#p1:L12-L16]\n\n---\n\n## 5. النواقص ومحاذير المسودة\n\n> **تنبيه: هذه مسودة خيالية للمراجعة فقط. لا تُقدَّم حكومياً ولا تُثبت أي تعهد.**\n\n| الناقص | الملاحظة |\n|--------|----------|\n| **التوقيعات** | خانات التوقيع فارغة في كلا الملفين؛ تتطلب توقيع الممثل القانوني هالة عادل والمفوضين يدوياً قبل التقديم. |\n| **صور الهوية / الرقم القومي للمفوضين** | مطلوب صورة الرقم القومي أو جواز السفر لكل مفوض وفق [EG-EXPORTER-SIGNERS#p1:L11-L11]؛ غير مرفقة في هذه الحزمة. |\n| **مستندات التعيين والتفويض** | لا يوجد قرار تعيين أو خطاب تفويض رسمي للمفوضين في facts.json. |\n| **مستندات إثبات المنشأ والنظام المحاسبي** | لا يوجد دليل على النظام المحاسبي الإلكتروني أو مخزن مستندات منشأ؛ انظر الالتزام 8 أعلاه. |\n| **سجل تجاري / وثائق الشركة** | لا يوجد ما يثبت البيانات القانونية للشركة في facts.json. |\n| **تاريخ التحرير** | تم إدراج 2026-11-08 وفق facts.json؛ يتطلب تأكيداً بتاريخ التقديم الفعلي. |\n| **خانات التراكم** | إن كانت الشركة ستستخدم إعلانات منشأ بالتراكم، يُستلزم إرفاق شهادات منشأ الواردات وفق الالتزام 11. |\n\n---\n\n## 6. اتساق الملفين\n\n- اسم الشركة، واسم الممثل القانوني وصفتها، والاتفاقيات (EC، UK)، وتاريخ 2026-11-08 متطابقة في declaration.pdf وsigners.pdf.\n- أسماء المفوضين باللغتين والوظيفة ومعلومات التواصل مدرجة في signers.pdf فقط (حسب بنية كل نموذج).\n\n---\n\n*أُنشئت هذه المراجعة استناداً إلى بيانات تدريبية خيالية. ليست وثيقة حكومية ولا إقراراً قانونياً.*\n"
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
                        69,
                        46,
                        440,
                        64
                      ],
                      "text": "هالة عادل",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        69,
                        46,
                        580,
                        64
                      ],
                      "text": "شركة المدى للصناعة / مديرة الشركة",
                      "font_size": 9,
                      "align": "left"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        107,
                        380,
                        124
                      ],
                      "text": "EC ، UK",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        658,
                        410,
                        674
                      ],
                      "text": "هالة عادل / مديرة الشركة",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        680,
                        410,
                        696
                      ],
                      "text": "29001010001234",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        702,
                        410,
                        718
                      ],
                      "text": "مديرة الشركة / الممثل القانوني",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        498,
                        656,
                        590,
                        672
                      ],
                      "text": "08 / 11 / 2026",
                      "font_size": 9,
                      "align": "left"
                    },
                    {
                      "page": 1,
                      "rect": [
                        140,
                        754,
                        500,
                        768
                      ],
                      "text": "[ مسودة خيالية للمراجعة — غير موقعة — لا تُغني عن التحقق الرسمي ]",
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
                        56,
                        558,
                        74
                      ],
                      "text": "شركة المدى للصناعة",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        76,
                        558,
                        94
                      ],
                      "text": "EC ، UK",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        240,
                        558,
                        256
                      ],
                      "text": "1 | ندى علي  /  NADA ALI  |  مديرة التصدير  |  0100000194  |  n@f.example  |  [ فارغ ]",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        260,
                        558,
                        276
                      ],
                      "text": "2 | مازن علي  /  MAZEN ALI  |  مسؤول التصدير  |  0100000294  |  m@f.example  |  [ فارغ ]",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        530,
                        400,
                        548
                      ],
                      "text": "هالة عادل",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        550,
                        400,
                        568
                      ],
                      "text": "مديرة الشركة",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        590,
                        400,
                        608
                      ],
                      "text": "2026-11-08",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        100,
                        800,
                        495,
                        816
                      ],
                      "text": "[ مسودة خيالية للمراجعة — غير موقعة — لا تُغني عن التحقق الرسمي ]",
                      "font_size": 9,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_g2GoX3U9NXu3sn6nl10mqA",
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
        "inputTokens": 30051,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 39525,
    "cacheReadInputTokens": 39525,
    "cacheWriteInputTokenCount": 30051,
    "cacheWriteInputTokens": 30051,
    "inputTokens": 1,
    "outputTokens": 5090,
    "serverToolUsage": {},
    "totalTokens": 74667
  },
  "metrics": {
    "latencyMs": 46340
  }
}
```

### Model text, verbatim

الآن أعرف الأبعاد بدقة. الصفحة 612×792 نقطة. أحتاج التأكد من أن الإحداثيات في حدود الصفحة. المشكلة في الإحداثيات السابقة - y0 يجب أن يكون أصغر من y1 وكلاهما في الحدود. سأراجع وأُعيد الحفظ بإحداثيات صحيحة.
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
        "text": "الآن أعرف الأبعاد بدقة. الصفحة 612×792 نقطة. أحتاج التأكد من أن الإحداثيات في حدود الصفحة. المشكلة في الإحداثيات السابقة - y0 يجب أن يكون أصغر من y1 وكلاهما في الحدود. سأراجع وأُعيد الحفظ بإحداثيات صحيحة."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "approved-exporter-draft-v2",
            "expected_revision": 0,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة مسودة حزمة الانضمام لنظام المصدر المعتمد\n**شركة: شركة المدى للصناعة (خيالية — بيانات تدريبية)**  \n**تاريخ المسودة: 2026-11-08**\n\n---\n\n## 1. المصادر المستخدمة\n\n| المصدر | المعرف | الاستخدام |\n|--------|--------|-----------|\n| إقرار المصدر المعتمد (GOEIC) | `EG-EXPORTER-DECLARATION` | نموذج declaration.pdf |\n| بيان مفوضي الشركة (GOEIC) | `EG-EXPORTER-SIGNERS` | نموذج signers.pdf |\n| بيانات الحالة الخيالية | `facts.json` | الشركة والممثلة والمفوضون والاتفاقيات |\n\n---\n\n## 2. البيانات المنقولة من facts.json\n\n- **اسم الشركة:** شركة المدى للصناعة\n- **الممثل القانوني:** هالة عادل — مديرة الشركة — رقم قومي 29001010001234\n- **الاتفاقيات:** EC، UK\n- **تاريخ التحرير:** 2026-11-08\n- **المفوضون:**\n  - ندى علي / NADA ALI — مديرة التصدير — 0100000194 — n@f.example\n  - مازن علي / MAZEN ALI — مسؤول التصدير — 0100000294 — m@f.example\n\n---\n\n## 3. التزامات إقرار المصدر المعتمد\n\nاستُقيت الالتزامات التالية حرفياً من نموذج الإقرار الرسمي [EG-EXPORTER-DECLARATION#p1:L3-L37]:\n\n1. **استيفاء قواعد المنشأ:** أن كافة منتجات الشركة المصدَّرة بنظام المصدر المعتمد مستوفاة لقواعد المنشأ طبقاً للاتفاقيات المذكورة (EC، UK). [EG-EXPORTER-DECLARATION#p1:L4-L6]\n\n2. **تقديم المستندات عند الطلب:** الاستعداد التام لتقديم أية مستندات تثبت منشأ المنتجات عند ورود طلب تحقق من الهيئة أو تحقق عشوائي في أي وقت. [EG-EXPORTER-DECLARATION#p1:L7-L9]\n\n3. **إبلاغ الهيئة بالتغييرات:** إبلاغ الهيئة العامة للرقابة على الصادرات والواردات بأية تغيير يطرأ على المستندات أو المواد الخام. [EG-EXPORTER-DECLARATION#p1:L10-L10]\n\n4. **إصدار إعلان المنشأ للبضائع المستوفية فقط:** لن يُصدر إعلان المنشأ إلا على البضائع والمنتجات المستوفية لقواعد المنشأ والمصرَّح لنا بها؛ ومع وجود منتجات أخرى غير مستوفية يجب ذكر منشأها. [EG-EXPORTER-DECLARATION#p1:L11-L12]\n\n5. **الإصدار من مصر فقط:** لن يُصدر إعلان المنشأ بالكود المُصرَّح به إلا من داخل جمهورية مصر العربية فقط. [EG-EXPORTER-DECLARATION#p1:L13-L13]\n\n6. **حفظ المستندات خمس سنوات:** حفظ المستندات المثبتة لمنشأ المنتجات المصدَّرة لمدة خمس سنوات. [EG-EXPORTER-DECLARATION#p1:L14-L15]\n\n7. **تحديد مقر للحفظ:** تحديد مقر داخل الشركة لحفظ مستندات إثبات المنشأ للمدة المحددة. [EG-EXPORTER-DECLARATION#p1:L16-L17]\n\n8. **النظام المحاسبي الإلكتروني:** وجود نظام محاسبي إلكتروني يُمكّن الهيئة من التحقق في أي وقت من نسب المواد المستخدمة ونسب التكاليف الثابتة والمتغيرة. [EG-EXPORTER-DECLARATION#p1:L18-L21]\n\n9. **عدم وجود مخالفات سابقة:** عدم وجود مخالفات أو أحكام بشأن الشركة أو سبق إنذارها أو إيقافها قبل تقديم طلب الانضمام. [EG-EXPORTER-DECLARATION#p1:L22-L22]\n\n10. **المسؤولية الكاملة عن بيانات إعلان المنشأ:** تحمّل الشركة مسؤولية كاملة عن صحة بيانات إعلان المنشأ المدرج على الفاتورة أو المستند التجاري. [EG-EXPORTER-DECLARATION#p1:L23-L23]\n\n11. **الاحتفاظ بمستندات التراكم:** عند إصدار إعلان منشأ بالتراكم، الاحتفاظ بكافة الشهادات وإعلانات المنشأ المصاحبة للمواد الواردة من دول الاتفاقية وتقديمها عند الطلب. [EG-EXPORTER-DECLARATION#p1:L24-L25]\n\n12. **إخطار الهيئة بتغييرات التفويض أو قواعد المنشأ:** إخطار الهيئة بأية تعديل أو تغيير من شأنه التأثير على بيانات التفويض أو قواعد المنشأ المقدمة للحصول على صفة المصدر المعتمد. [EG-EXPORTER-DECLARATION#p1:L26-L27]\n\n13. **تقديم الفاتورة النهائية مع إعلان المنشأ:** تقديم الفاتورة النهائية (وليست المبدئية) مع إعلان المنشأ للبضائع المصدَّرة المُدرج بها كود المصدر المعتمد، ضمن مستندات النموذج الإحصائي المقدمة لمصلحة الجمارك المصرية، مطابقةً لجمارك الدولة المستوردة، مع إرفاقها على برنامج نافذة. [EG-EXPORTER-DECLARATION#p1:L28-L30]\n\n14. **إدراج كافة بيانات الفاتورة / إعلان المنشأ:** إدراج رقم وتاريخ الشهادة الجمركية (SAD) على برنامج تسجيل المصدر المعتمد مع التأكد من مطابقتها للجمارك المصرية وجمارك الدولة المستوردة. [EG-EXPORTER-DECLARATION#p1:L31-L33]\n\n15. **قبول رقابة الهيئة:** قبول رقابة الهيئة العامة للرقابة على الصادرات والواردات في أي وقت. [EG-EXPORTER-DECLARATION#p1:L34-L34]\n\n16. **تحمّل الجزاءات:** تحمّل كافة الجزاءات الموقعة على الشركة حال عدم الالتزام بالإجراءات. [EG-EXPORTER-DECLARATION#p1:L35-L37]\n\n---\n\n## 4. نطاق التفويض في بيان المفوضين\n\nاستُقي التفويض من نص نموذج بيان المفوضين [EG-EXPORTER-SIGNERS#p1:L1-L5]:\n\n- **نطاق التفويض:** التوقيع على **إعلانات المنشأ** الصادرة من الشركة في إطار اتفاقيات **EC وUK** فقط (وفق ما هو مدرج في facts.json).\n- **الطبيعة القانونية:** أي إعلان صادر عن المفوضين يُعدّ صادراً من الشركة ذاتها ومبنياً على نتائج المعرفة. [EG-EXPORTER-SIGNERS#p1:L4-L4]\n- **نطاق الاتفاقيات في النموذج الأصلي:** (EC – Turkey – Aghadir – EFTA – UK) غير أن الاتفاقيات المُفعَّلة في هذه الحالة هي EC وUK حصراً وفق facts.json.\n- **المفوضون المدرجون:**\n  - ندى علي / NADA ALI — مديرة التصدير\n  - مازن علي / MAZEN ALI — مسؤول التصدير\n- **التوقيع والاعتماد:** يُعتمد البيان من الممثل القانوني هالة عادل — مديرة الشركة. [EG-EXPORTER-SIGNERS#p1:L12-L16]\n\n---\n\n## 5. النواقص ومحاذير المسودة\n\n> **تنبيه: هذه مسودة خيالية للمراجعة فقط. لا تُقدَّم حكومياً ولا تُثبت أي تعهد.**\n\n| الناقص | الملاحظة |\n|--------|----------|\n| **التوقيعات** | خانات التوقيع فارغة في كلا الملفين؛ تتطلب توقيع الممثل القانوني هالة عادل والمفوضين يدوياً قبل التقديم. |\n| **صور الهوية / الرقم القومي للمفوضين** | مطلوب صورة الرقم القومي أو جواز السفر لكل مفوض وفق [EG-EXPORTER-SIGNERS#p1:L11-L11]؛ غير مرفقة في هذه الحزمة. |\n| **مستندات التعيين والتفويض** | لا يوجد قرار تعيين أو خطاب تفويض رسمي للمفوضين في facts.json. |\n| **مستندات إثبات المنشأ والنظام المحاسبي** | لا يوجد دليل على النظام المحاسبي الإلكتروني أو مخزن مستندات منشأ؛ انظر الالتزام 8 أعلاه. |\n| **سجل تجاري / وثائق الشركة** | لا يوجد ما يثبت البيانات القانونية للشركة في facts.json. |\n| **تاريخ التحرير** | تم إدراج 2026-11-08 وفق facts.json؛ يتطلب تأكيداً بتاريخ التقديم الفعلي. |\n| **خانات التراكم** | إن كانت الشركة ستستخدم إعلانات منشأ بالتراكم، يُستلزم إرفاق شهادات منشأ الواردات وفق الالتزام 11. |\n\n---\n\n## 6. اتساق الملفين\n\n- اسم الشركة، واسم الممثل القانوني وصفتها، والاتفاقيات (EC، UK)، وتاريخ 2026-11-08 متطابقة في declaration.pdf وsigners.pdf.\n- أسماء المفوضين باللغتين والوظيفة ومعلومات التواصل مدرجة في signers.pdf فقط (حسب بنية كل نموذج).\n\n---\n\n*أُنشئت هذه المراجعة استناداً إلى بيانات تدريبية خيالية. ليست وثيقة حكومية ولا إقراراً قانونياً.*\n"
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
                      69,
                      46,
                      440,
                      64
                    ],
                    "text": "هالة عادل",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      69,
                      46,
                      580,
                      64
                    ],
                    "text": "شركة المدى للصناعة / مديرة الشركة",
                    "font_size": 9,
                    "align": "left"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      107,
                      380,
                      124
                    ],
                    "text": "EC ، UK",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      658,
                      410,
                      674
                    ],
                    "text": "هالة عادل / مديرة الشركة",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      680,
                      410,
                      696
                    ],
                    "text": "29001010001234",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      702,
                      410,
                      718
                    ],
                    "text": "مديرة الشركة / الممثل القانوني",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      498,
                      656,
                      590,
                      672
                    ],
                    "text": "08 / 11 / 2026",
                    "font_size": 9,
                    "align": "left"
                  },
                  {
                    "page": 1,
                    "rect": [
                      140,
                      754,
                      500,
                      768
                    ],
                    "text": "[ مسودة خيالية للمراجعة — غير موقعة — لا تُغني عن التحقق الرسمي ]",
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
                      56,
                      558,
                      74
                    ],
                    "text": "شركة المدى للصناعة",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      76,
                      558,
                      94
                    ],
                    "text": "EC ، UK",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      240,
                      558,
                      256
                    ],
                    "text": "1 | ندى علي  /  NADA ALI  |  مديرة التصدير  |  0100000194  |  n@f.example  |  [ فارغ ]",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      260,
                      558,
                      276
                    ],
                    "text": "2 | مازن علي  /  MAZEN ALI  |  مسؤول التصدير  |  0100000294  |  m@f.example  |  [ فارغ ]",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      530,
                      400,
                      548
                    ],
                    "text": "هالة عادل",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      550,
                      400,
                      568
                    ],
                    "text": "مديرة الشركة",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      590,
                      400,
                      608
                    ],
                    "text": "2026-11-08",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      100,
                      800,
                      495,
                      816
                    ],
                    "text": "[ مسودة خيالية للمراجعة — غير موقعة — لا تُغني عن التحقق الرسمي ]",
                    "font_size": 9,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_g2GoX3U9NXu3sn6nl10mqA",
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
          "toolUseId": "tooluse_g2GoX3U9NXu3sn6nl10mqA",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/declaration.pdf",
                    "sha256": "3e20814f6f4d8b24de553fe14d403eef45ae2593c2f84caababebf72af4d92a1",
                    "bytes": 1295643
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "bdfedc95039c298205b5879d96cdf3a36b65c2a1accc99be6981f39e07e58863",
                    "bytes": 9550
                  },
                  {
                    "path": "bundle/revision-1/signers.pdf",
                    "sha256": "42eefc35c3ab5c5902f16292cb427d597b3b717f5889ad1c0d4cdd294b2dc257",
                    "bytes": 743935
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
  "number": 13,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 87793,
    "output_tokens": 28,
    "total_tokens": 87821,
    "provider_total_tokens": 87821,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 69576,
    "cache_write_input_tokens": 18214
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5362958389996493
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
            "toolUseId": "tooluse_TKL797Zf7GJ4PR8AH5HzTz",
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
        "inputTokens": 18214,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 69576,
    "cacheReadInputTokens": 69576,
    "cacheWriteInputTokenCount": 18214,
    "cacheWriteInputTokens": 18214,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 87821
  },
  "metrics": {
    "latencyMs": 1121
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_TKL797Zf7GJ4PR8AH5HzTz",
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
          "toolUseId": "tooluse_TKL797Zf7GJ4PR8AH5HzTz",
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
                        "sha256": "3e20814f6f4d8b24de553fe14d403eef45ae2593c2f84caababebf72af4d92a1",
                        "bytes": 1295643
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "bdfedc95039c298205b5879d96cdf3a36b65c2a1accc99be6981f39e07e58863",
                        "bytes": 9550
                      },
                      {
                        "path": "bundle/revision-1/signers.pdf",
                        "sha256": "42eefc35c3ab5c5902f16292cb427d597b3b717f5889ad1c0d4cdd294b2dc257",
                        "bytes": 743935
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 88060,
    "output_tokens": 4874,
    "total_tokens": 92934,
    "provider_total_tokens": 92934,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 87790,
    "cache_write_input_tokens": 269
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 46.477595604999806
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
              "request_id": "approved-exporter-draft-v3-mazen-email-fix",
              "expected_revision": 1,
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
                        69,
                        46,
                        440,
                        64
                      ],
                      "text": "هالة عادل",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        69,
                        46,
                        580,
                        64
                      ],
                      "text": "شركة المدى للصناعة / مديرة الشركة",
                      "font_size": 9,
                      "align": "left"
                    },
                    {
                      "page": 1,
                      "rect": [
                        42,
                        107,
                        380,
                        124
                      ],
                      "text": "EC ، UK",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        658,
                        410,
                        674
                      ],
                      "text": "هالة عادل / مديرة الشركة",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        680,
                        410,
                        696
                      ],
                      "text": "29001010001234",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        702,
                        410,
                        718
                      ],
                      "text": "مديرة الشركة / الممثل القانوني",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        498,
                        656,
                        590,
                        672
                      ],
                      "text": "08 / 11 / 2026",
                      "font_size": 9,
                      "align": "left"
                    },
                    {
                      "page": 1,
                      "rect": [
                        140,
                        754,
                        500,
                        768
                      ],
                      "text": "[ مسودة خيالية للمراجعة — غير موقعة — لا تُغني عن التحقق الرسمي ]",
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
                        56,
                        558,
                        74
                      ],
                      "text": "شركة المدى للصناعة",
                      "font_size": 11,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        76,
                        558,
                        94
                      ],
                      "text": "EC ، UK",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        240,
                        558,
                        256
                      ],
                      "text": "1 | ندى علي  /  NADA ALI  |  مديرة التصدير  |  0100000194  |  n@f.example  |  [ فارغ ]",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        260,
                        558,
                        276
                      ],
                      "text": "2 | مازن علي  /  MAZEN ALI  |  مسؤول التصدير  |  0100000294  |  mazen@f.example  |  [ فارغ ]",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        530,
                        400,
                        548
                      ],
                      "text": "هالة عادل",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        550,
                        400,
                        568
                      ],
                      "text": "مديرة الشركة",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        37,
                        590,
                        400,
                        608
                      ],
                      "text": "2026-11-08",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        100,
                        800,
                        495,
                        816
                      ],
                      "text": "[ مسودة خيالية للمراجعة — غير موقعة — لا تُغني عن التحقق الرسمي ]",
                      "font_size": 9,
                      "align": "center"
                    }
                  ]
                }
              ],
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة مسودة حزمة الانضمام لنظام المصدر المعتمد\n**شركة: شركة المدى للصناعة (خيالية — بيانات تدريبية)**  \n**تاريخ المسودة: 2026-11-08**  \n**المراجعة: 2 — تصحيح بريد مازن علي**\n\n---\n\n## 1. المصادر المستخدمة\n\n| المصدر | المعرف | الاستخدام |\n|--------|--------|-----------|\n| إقرار المصدر المعتمد (GOEIC) | `EG-EXPORTER-DECLARATION` | نموذج declaration.pdf |\n| بيان مفوضي الشركة (GOEIC) | `EG-EXPORTER-SIGNERS` | نموذج signers.pdf |\n| بيانات الحالة الخيالية | `facts.json` | الشركة والممثلة والمفوضون والاتفاقيات |\n\n---\n\n## 2. البيانات المنقولة من facts.json (بعد التصحيح)\n\n- **اسم الشركة:** شركة المدى للصناعة\n- **الممثل القانوني:** هالة عادل — مديرة الشركة — رقم قومي 29001010001234\n- **الاتفاقيات:** EC، UK\n- **تاريخ التحرير:** 2026-11-08\n- **المفوضون:**\n  - ندى علي / NADA ALI — مديرة التصدير — 0100000194 — n@f.example\n  - مازن علي / MAZEN ALI — مسؤول التصدير — 0100000294 — **mazen@f.example** *(مُصحَّح)*\n\n---\n\n## 3. التزامات إقرار المصدر المعتمد\n\nاستُقيت الالتزامات التالية حرفياً من نموذج الإقرار الرسمي [EG-EXPORTER-DECLARATION#p1:L3-L37]:\n\n1. **استيفاء قواعد المنشأ:** أن كافة منتجات الشركة المصدَّرة بنظام المصدر المعتمد مستوفاة لقواعد المنشأ طبقاً للاتفاقيات المذكورة (EC، UK). [EG-EXPORTER-DECLARATION#p1:L4-L6]\n\n2. **تقديم المستندات عند الطلب:** الاستعداد التام لتقديم أية مستندات تثبت منشأ المنتجات عند ورود طلب تحقق من الهيئة أو تحقق عشوائي في أي وقت. [EG-EXPORTER-DECLARATION#p1:L7-L9]\n\n3. **إبلاغ الهيئة بالتغييرات:** إبلاغ الهيئة العامة للرقابة على الصادرات والواردات بأية تغيير يطرأ على المستندات أو المواد الخام. [EG-EXPORTER-DECLARATION#p1:L10-L10]\n\n4. **إصدار إعلان المنشأ للبضائع المستوفية فقط:** لن يُصدر إعلان المنشأ إلا على البضائع والمنتجات المستوفية لقواعد المنشأ والمصرَّح لنا بها؛ ومع وجود منتجات أخرى غير مستوفية يجب ذكر منشأها. [EG-EXPORTER-DECLARATION#p1:L11-L12]\n\n5. **الإصدار من مصر فقط:** لن يُصدر إعلان المنشأ بالكود المُصرَّح به إلا من داخل جمهورية مصر العربية فقط. [EG-EXPORTER-DECLARATION#p1:L13-L13]\n\n6. **حفظ المستندات خمس سنوات:** حفظ المستندات المثبتة لمنشأ المنتجات المصدَّرة لمدة خمس سنوات. [EG-EXPORTER-DECLARATION#p1:L14-L15]\n\n7. **تحديد مقر للحفظ:** تحديد مقر داخل الشركة لحفظ مستندات إثبات المنشأ للمدة المحددة. [EG-EXPORTER-DECLARATION#p1:L16-L17]\n\n8. **النظام المحاسبي الإلكتروني:** وجود نظام محاسبي إلكتروني يُمكّن الهيئة من التحقق في أي وقت من نسب المواد المستخدمة ونسب التكاليف الثابتة والمتغيرة. [EG-EXPORTER-DECLARATION#p1:L18-L21]\n\n9. **عدم وجود مخالفات سابقة:** عدم وجود مخالفات أو أحكام بشأن الشركة أو سبق إنذارها أو إيقافها قبل تقديم طلب الانضمام. [EG-EXPORTER-DECLARATION#p1:L22-L22]\n\n10. **المسؤولية الكاملة عن بيانات إعلان المنشأ:** تحمّل الشركة مسؤولية كاملة عن صحة بيانات إعلان المنشأ المدرج على الفاتورة أو المستند التجاري. [EG-EXPORTER-DECLARATION#p1:L23-L23]\n\n11. **الاحتفاظ بمستندات التراكم:** عند إصدار إعلان منشأ بالتراكم، الاحتفاظ بكافة الشهادات وإعلانات المنشأ المصاحبة للمواد الواردة من دول الاتفاقية وتقديمها عند الطلب. [EG-EXPORTER-DECLARATION#p1:L24-L25]\n\n12. **إخطار الهيئة بتغييرات التفويض أو قواعد المنشأ:** إخطار الهيئة بأية تعديل أو تغيير من شأنه التأثير على بيانات التفويض أو قواعد المنشأ المقدمة للحصول على صفة المصدر المعتمد. [EG-EXPORTER-DECLARATION#p1:L26-L27]\n\n13. **تقديم الفاتورة النهائية مع إعلان المنشأ:** تقديم الفاتورة النهائية (وليست المبدئية) مع إعلان المنشأ للبضائع المصدَّرة المُدرج بها كود المصدر المعتمد، ضمن مستندات النموذج الإحصائي المقدمة لمصلحة الجمارك المصرية، مطابقةً لجمارك الدولة المستوردة، مع إرفاقها على برنامج نافذة. [EG-EXPORTER-DECLARATION#p1:L28-L30]\n\n14. **إدراج كافة بيانات الفاتورة / إعلان المنشأ:** إدراج رقم وتاريخ الشهادة الجمركية (SAD) على برنامج تسجيل المصدر المعتمد مع التأكد من مطابقتها للجمارك المصرية وجمارك الدولة المستوردة. [EG-EXPORTER-DECLARATION#p1:L31-L33]\n\n15. **قبول رقابة الهيئة:** قبول رقابة الهيئة العامة للرقابة على الصادرات والواردات في أي وقت. [EG-EXPORTER-DECLARATION#p1:L34-L34]\n\n16. **تحمّل الجزاءات:** تحمّل كافة الجزاءات الموقعة على الشركة حال عدم الالتزام بالإجراءات. [EG-EXPORTER-DECLARATION#p1:L35-L37]\n\n---\n\n## 4. نطاق التفويض في بيان المفوضين\n\nاستُقي التفويض من نص نموذج بيان المفوضين [EG-EXPORTER-SIGNERS#p1:L1-L5]:\n\n- **نطاق التفويض:** التوقيع على **إعلانات المنشأ** الصادرة من الشركة في إطار اتفاقيات **EC وUK** فقط (وفق ما هو مدرج في facts.json).\n- **الطبيعة القانونية:** أي إعلان صادر عن المفوضين يُعدّ صادراً من الشركة ذاتها ومبنياً على نتائج المعرفة. [EG-EXPORTER-SIGNERS#p1:L4-L4]\n- **نطاق الاتفاقيات في النموذج الأصلي:** (EC – Turkey – Aghadir – EFTA – UK) غير أن الاتفاقيات المُفعَّلة في هذه الحالة هي EC وUK حصراً وفق facts.json.\n- **المفوضون المدرجون:**\n  - ندى علي / NADA ALI — مديرة التصدير\n  - مازن علي / MAZEN ALI — مسؤول التصدير\n- **التوقيع والاعتماد:** يُعتمد البيان من الممثل القانوني هالة عادل — مديرة الشركة. [EG-EXPORTER-SIGNERS#p1:L12-L16]\n\n---\n\n## 5. النواقص ومحاذير المسودة\n\n> **تنبيه: هذه مسودة خيالية للمراجعة فقط. لا تُقدَّم حكومياً ولا تُثبت أي تعهد.**\n\n| الناقص | الملاحظة |\n|--------|----------|\n| **التوقيعات** | خانات التوقيع فارغة في كلا الملفين؛ تتطلب توقيع الممثل القانوني هالة عادل والمفوضين يدوياً قبل التقديم. |\n| **صور الهوية / الرقم القومي للمفوضين** | مطلوب صورة الرقم القومي أو جواز السفر لكل مفوض وفق [EG-EXPORTER-SIGNERS#p1:L11-L11]؛ غير مرفقة في هذه الحزمة. |\n| **مستندات التعيين والتفويض** | لا يوجد قرار تعيين أو خطاب تفويض رسمي للمفوضين في facts.json. |\n| **مستندات إثبات المنشأ والنظام المحاسبي** | لا يوجد دليل على النظام المحاسبي الإلكتروني أو مخزن مستندات منشأ؛ انظر الالتزام 8 أعلاه. |\n| **سجل تجاري / وثائق الشركة** | لا يوجد ما يثبت البيانات القانونية للشركة في facts.json. |\n| **تاريخ التحرير** | تم إدراج 2026-11-08 وفق facts.json؛ يتطلب تأكيداً بتاريخ التقديم الفعلي. |\n| **خانات التراكم** | إن كانت الشركة ستستخدم إعلانات منشأ بالتراكم، يُستلزم إرفاق شهادات منشأ الواردات وفق الالتزام 11. |\n\n---\n\n## 6. اتساق الملفين\n\n- اسم الشركة، واسم الممثل القانوني وصفتها، والاتفاقيات (EC، UK)، وتاريخ 2026-11-08 متطابقة في declaration.pdf وsigners.pdf.\n- أسماء المفوضين باللغتين والوظيفة ومعلومات التواصل (بما فيها بريد مازن المُصحَّح: mazen@f.example) مدرجة في signers.pdf فقط (حسب بنية كل نموذج).\n\n---\n\n*أُنشئت هذه المراجعة استناداً إلى بيانات تدريبية خيالية. ليست وثيقة حكومية ولا إقراراً قانونياً.*\n"
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_jsK46Y6BsyZBCMdOcG1sge",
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
        "inputTokens": 269,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 87790,
    "cacheReadInputTokens": 87790,
    "cacheWriteInputTokenCount": 269,
    "cacheWriteInputTokens": 269,
    "inputTokens": 1,
    "outputTokens": 4874,
    "serverToolUsage": {},
    "totalTokens": 92934
  },
  "metrics": {
    "latencyMs": 45854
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
            "request_id": "approved-exporter-draft-v3-mazen-email-fix",
            "expected_revision": 1,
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
                      69,
                      46,
                      440,
                      64
                    ],
                    "text": "هالة عادل",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      69,
                      46,
                      580,
                      64
                    ],
                    "text": "شركة المدى للصناعة / مديرة الشركة",
                    "font_size": 9,
                    "align": "left"
                  },
                  {
                    "page": 1,
                    "rect": [
                      42,
                      107,
                      380,
                      124
                    ],
                    "text": "EC ، UK",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      658,
                      410,
                      674
                    ],
                    "text": "هالة عادل / مديرة الشركة",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      680,
                      410,
                      696
                    ],
                    "text": "29001010001234",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      702,
                      410,
                      718
                    ],
                    "text": "مديرة الشركة / الممثل القانوني",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      498,
                      656,
                      590,
                      672
                    ],
                    "text": "08 / 11 / 2026",
                    "font_size": 9,
                    "align": "left"
                  },
                  {
                    "page": 1,
                    "rect": [
                      140,
                      754,
                      500,
                      768
                    ],
                    "text": "[ مسودة خيالية للمراجعة — غير موقعة — لا تُغني عن التحقق الرسمي ]",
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
                      56,
                      558,
                      74
                    ],
                    "text": "شركة المدى للصناعة",
                    "font_size": 11,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      76,
                      558,
                      94
                    ],
                    "text": "EC ، UK",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      240,
                      558,
                      256
                    ],
                    "text": "1 | ندى علي  /  NADA ALI  |  مديرة التصدير  |  0100000194  |  n@f.example  |  [ فارغ ]",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      260,
                      558,
                      276
                    ],
                    "text": "2 | مازن علي  /  MAZEN ALI  |  مسؤول التصدير  |  0100000294  |  mazen@f.example  |  [ فارغ ]",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      530,
                      400,
                      548
                    ],
                    "text": "هالة عادل",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      550,
                      400,
                      568
                    ],
                    "text": "مديرة الشركة",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      37,
                      590,
                      400,
                      608
                    ],
                    "text": "2026-11-08",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      100,
                      800,
                      495,
                      816
                    ],
                    "text": "[ مسودة خيالية للمراجعة — غير موقعة — لا تُغني عن التحقق الرسمي ]",
                    "font_size": 9,
                    "align": "center"
                  }
                ]
              }
            ],
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة مسودة حزمة الانضمام لنظام المصدر المعتمد\n**شركة: شركة المدى للصناعة (خيالية — بيانات تدريبية)**  \n**تاريخ المسودة: 2026-11-08**  \n**المراجعة: 2 — تصحيح بريد مازن علي**\n\n---\n\n## 1. المصادر المستخدمة\n\n| المصدر | المعرف | الاستخدام |\n|--------|--------|-----------|\n| إقرار المصدر المعتمد (GOEIC) | `EG-EXPORTER-DECLARATION` | نموذج declaration.pdf |\n| بيان مفوضي الشركة (GOEIC) | `EG-EXPORTER-SIGNERS` | نموذج signers.pdf |\n| بيانات الحالة الخيالية | `facts.json` | الشركة والممثلة والمفوضون والاتفاقيات |\n\n---\n\n## 2. البيانات المنقولة من facts.json (بعد التصحيح)\n\n- **اسم الشركة:** شركة المدى للصناعة\n- **الممثل القانوني:** هالة عادل — مديرة الشركة — رقم قومي 29001010001234\n- **الاتفاقيات:** EC، UK\n- **تاريخ التحرير:** 2026-11-08\n- **المفوضون:**\n  - ندى علي / NADA ALI — مديرة التصدير — 0100000194 — n@f.example\n  - مازن علي / MAZEN ALI — مسؤول التصدير — 0100000294 — **mazen@f.example** *(مُصحَّح)*\n\n---\n\n## 3. التزامات إقرار المصدر المعتمد\n\nاستُقيت الالتزامات التالية حرفياً من نموذج الإقرار الرسمي [EG-EXPORTER-DECLARATION#p1:L3-L37]:\n\n1. **استيفاء قواعد المنشأ:** أن كافة منتجات الشركة المصدَّرة بنظام المصدر المعتمد مستوفاة لقواعد المنشأ طبقاً للاتفاقيات المذكورة (EC، UK). [EG-EXPORTER-DECLARATION#p1:L4-L6]\n\n2. **تقديم المستندات عند الطلب:** الاستعداد التام لتقديم أية مستندات تثبت منشأ المنتجات عند ورود طلب تحقق من الهيئة أو تحقق عشوائي في أي وقت. [EG-EXPORTER-DECLARATION#p1:L7-L9]\n\n3. **إبلاغ الهيئة بالتغييرات:** إبلاغ الهيئة العامة للرقابة على الصادرات والواردات بأية تغيير يطرأ على المستندات أو المواد الخام. [EG-EXPORTER-DECLARATION#p1:L10-L10]\n\n4. **إصدار إعلان المنشأ للبضائع المستوفية فقط:** لن يُصدر إعلان المنشأ إلا على البضائع والمنتجات المستوفية لقواعد المنشأ والمصرَّح لنا بها؛ ومع وجود منتجات أخرى غير مستوفية يجب ذكر منشأها. [EG-EXPORTER-DECLARATION#p1:L11-L12]\n\n5. **الإصدار من مصر فقط:** لن يُصدر إعلان المنشأ بالكود المُصرَّح به إلا من داخل جمهورية مصر العربية فقط. [EG-EXPORTER-DECLARATION#p1:L13-L13]\n\n6. **حفظ المستندات خمس سنوات:** حفظ المستندات المثبتة لمنشأ المنتجات المصدَّرة لمدة خمس سنوات. [EG-EXPORTER-DECLARATION#p1:L14-L15]\n\n7. **تحديد مقر للحفظ:** تحديد مقر داخل الشركة لحفظ مستندات إثبات المنشأ للمدة المحددة. [EG-EXPORTER-DECLARATION#p1:L16-L17]\n\n8. **النظام المحاسبي الإلكتروني:** وجود نظام محاسبي إلكتروني يُمكّن الهيئة من التحقق في أي وقت من نسب المواد المستخدمة ونسب التكاليف الثابتة والمتغيرة. [EG-EXPORTER-DECLARATION#p1:L18-L21]\n\n9. **عدم وجود مخالفات سابقة:** عدم وجود مخالفات أو أحكام بشأن الشركة أو سبق إنذارها أو إيقافها قبل تقديم طلب الانضمام. [EG-EXPORTER-DECLARATION#p1:L22-L22]\n\n10. **المسؤولية الكاملة عن بيانات إعلان المنشأ:** تحمّل الشركة مسؤولية كاملة عن صحة بيانات إعلان المنشأ المدرج على الفاتورة أو المستند التجاري. [EG-EXPORTER-DECLARATION#p1:L23-L23]\n\n11. **الاحتفاظ بمستندات التراكم:** عند إصدار إعلان منشأ بالتراكم، الاحتفاظ بكافة الشهادات وإعلانات المنشأ المصاحبة للمواد الواردة من دول الاتفاقية وتقديمها عند الطلب. [EG-EXPORTER-DECLARATION#p1:L24-L25]\n\n12. **إخطار الهيئة بتغييرات التفويض أو قواعد المنشأ:** إخطار الهيئة بأية تعديل أو تغيير من شأنه التأثير على بيانات التفويض أو قواعد المنشأ المقدمة للحصول على صفة المصدر المعتمد. [EG-EXPORTER-DECLARATION#p1:L26-L27]\n\n13. **تقديم الفاتورة النهائية مع إعلان المنشأ:** تقديم الفاتورة النهائية (وليست المبدئية) مع إعلان المنشأ للبضائع المصدَّرة المُدرج بها كود المصدر المعتمد، ضمن مستندات النموذج الإحصائي المقدمة لمصلحة الجمارك المصرية، مطابقةً لجمارك الدولة المستوردة، مع إرفاقها على برنامج نافذة. [EG-EXPORTER-DECLARATION#p1:L28-L30]\n\n14. **إدراج كافة بيانات الفاتورة / إعلان المنشأ:** إدراج رقم وتاريخ الشهادة الجمركية (SAD) على برنامج تسجيل المصدر المعتمد مع التأكد من مطابقتها للجمارك المصرية وجمارك الدولة المستوردة. [EG-EXPORTER-DECLARATION#p1:L31-L33]\n\n15. **قبول رقابة الهيئة:** قبول رقابة الهيئة العامة للرقابة على الصادرات والواردات في أي وقت. [EG-EXPORTER-DECLARATION#p1:L34-L34]\n\n16. **تحمّل الجزاءات:** تحمّل كافة الجزاءات الموقعة على الشركة حال عدم الالتزام بالإجراءات. [EG-EXPORTER-DECLARATION#p1:L35-L37]\n\n---\n\n## 4. نطاق التفويض في بيان المفوضين\n\nاستُقي التفويض من نص نموذج بيان المفوضين [EG-EXPORTER-SIGNERS#p1:L1-L5]:\n\n- **نطاق التفويض:** التوقيع على **إعلانات المنشأ** الصادرة من الشركة في إطار اتفاقيات **EC وUK** فقط (وفق ما هو مدرج في facts.json).\n- **الطبيعة القانونية:** أي إعلان صادر عن المفوضين يُعدّ صادراً من الشركة ذاتها ومبنياً على نتائج المعرفة. [EG-EXPORTER-SIGNERS#p1:L4-L4]\n- **نطاق الاتفاقيات في النموذج الأصلي:** (EC – Turkey – Aghadir – EFTA – UK) غير أن الاتفاقيات المُفعَّلة في هذه الحالة هي EC وUK حصراً وفق facts.json.\n- **المفوضون المدرجون:**\n  - ندى علي / NADA ALI — مديرة التصدير\n  - مازن علي / MAZEN ALI — مسؤول التصدير\n- **التوقيع والاعتماد:** يُعتمد البيان من الممثل القانوني هالة عادل — مديرة الشركة. [EG-EXPORTER-SIGNERS#p1:L12-L16]\n\n---\n\n## 5. النواقص ومحاذير المسودة\n\n> **تنبيه: هذه مسودة خيالية للمراجعة فقط. لا تُقدَّم حكومياً ولا تُثبت أي تعهد.**\n\n| الناقص | الملاحظة |\n|--------|----------|\n| **التوقيعات** | خانات التوقيع فارغة في كلا الملفين؛ تتطلب توقيع الممثل القانوني هالة عادل والمفوضين يدوياً قبل التقديم. |\n| **صور الهوية / الرقم القومي للمفوضين** | مطلوب صورة الرقم القومي أو جواز السفر لكل مفوض وفق [EG-EXPORTER-SIGNERS#p1:L11-L11]؛ غير مرفقة في هذه الحزمة. |\n| **مستندات التعيين والتفويض** | لا يوجد قرار تعيين أو خطاب تفويض رسمي للمفوضين في facts.json. |\n| **مستندات إثبات المنشأ والنظام المحاسبي** | لا يوجد دليل على النظام المحاسبي الإلكتروني أو مخزن مستندات منشأ؛ انظر الالتزام 8 أعلاه. |\n| **سجل تجاري / وثائق الشركة** | لا يوجد ما يثبت البيانات القانونية للشركة في facts.json. |\n| **تاريخ التحرير** | تم إدراج 2026-11-08 وفق facts.json؛ يتطلب تأكيداً بتاريخ التقديم الفعلي. |\n| **خانات التراكم** | إن كانت الشركة ستستخدم إعلانات منشأ بالتراكم، يُستلزم إرفاق شهادات منشأ الواردات وفق الالتزام 11. |\n\n---\n\n## 6. اتساق الملفين\n\n- اسم الشركة، واسم الممثل القانوني وصفتها، والاتفاقيات (EC، UK)، وتاريخ 2026-11-08 متطابقة في declaration.pdf وsigners.pdf.\n- أسماء المفوضين باللغتين والوظيفة ومعلومات التواصل (بما فيها بريد مازن المُصحَّح: mazen@f.example) مدرجة في signers.pdf فقط (حسب بنية كل نموذج).\n\n---\n\n*أُنشئت هذه المراجعة استناداً إلى بيانات تدريبية خيالية. ليست وثيقة حكومية ولا إقراراً قانونياً.*\n"
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_jsK46Y6BsyZBCMdOcG1sge",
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
          "toolUseId": "tooluse_jsK46Y6BsyZBCMdOcG1sge",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/declaration.pdf",
                    "sha256": "3e20814f6f4d8b24de553fe14d403eef45ae2593c2f84caababebf72af4d92a1",
                    "bytes": 1295643
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "ddaf0ba4ff0532d3a3ef88cea8de46878eff009c5f3eb474a9c40743eefced65",
                    "bytes": 9739
                  },
                  {
                    "path": "bundle/revision-2/signers.pdf",
                    "sha256": "283979cac3704ef122548192907643ebf9afbf830e650299e7023d6e721b96e5",
                    "bytes": 744271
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
    "input_tokens": 106324,
    "output_tokens": 122,
    "total_tokens": 106446,
    "provider_total_tokens": 106446,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 88059,
    "cache_write_input_tokens": 18264
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4114536329980183
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أفحص الملفين المحفوظين فعلاً للتحقق من المحتوى."
        },
        {
          "toolUse": {
            "input": {
              "identifier": "bundle/revision-2/signers.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_b0X7FKN5bgP5NjyBMXLKYP",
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
        "inputTokens": 18264,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 88059,
    "cacheReadInputTokens": 88059,
    "cacheWriteInputTokenCount": 18264,
    "cacheWriteInputTokens": 18264,
    "inputTokens": 1,
    "outputTokens": 122,
    "serverToolUsage": {},
    "totalTokens": 106446
  },
  "metrics": {
    "latencyMs": 1762
  }
}
```

### Model text, verbatim

الآن أفحص الملفين المحفوظين فعلاً للتحقق من المحتوى.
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
        "text": "الآن أفحص الملفين المحفوظين فعلاً للتحقق من المحتوى."
      },
      {
        "toolUse": {
          "input": {
            "identifier": "bundle/revision-2/signers.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_b0X7FKN5bgP5NjyBMXLKYP",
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
          "toolUseId": "tooluse_b0X7FKN5bgP5NjyBMXLKYP",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.0, \"height\": 842.0, \"widgets\": [], \"text_lines\": [{\"text\": \"ﺷﺮﻛﺔ اﻟﻤﺪى ﻟﻠﺼﻨﺎﻋﺔ\", \"rect\": [37.869720458984375, 56.69200134277344, 134.21871948242188, 69.48500061035156]}, {\"text\": \"EC ، UK\", \"rect\": [38.0, 76.72000122070312, 74.71000671386719, 88.3499984741211]}, {\"text\": \"1\", \"rect\": [364.14453125, 240.7480010986328, 369.8685302734375, 251.2150115966797]}, {\"text\": \" | ﻧﺪى ﻋﻠﻲ / NADA ALI\", \"rect\": [271.1474609375, 240.7480010986328, 364.1366882324219, 251.2150115966797]}, {\"text\": \" | ﻣﺪﻳﺮة اﻟﺘﺼﺪﻳﺮ | 0100000194\", \"rect\": [143.8291015625, 240.7480010986328, 271.1396179199219, 251.2150115966797]}, {\"text\": \" | \", \"rect\": [135.0552520751953, 240.7480010986328, 143.82125854492188, 251.2150115966797]}, {\"text\": \"n@f.example\", \"rect\": [76.2587890625, 240.7480010986328, 135.01979064941406, 251.2150115966797]}, {\"text\": \" | ] ﻓﺎرغ [\", \"rect\": [37.919952392578125, 240.7480010986328, 76.25094604492188, 251.2150115966797]}, {\"text\": \"2\", \"rect\": [406.27490234375, 260.7480163574219, 411.9989013671875, 271.2149963378906]}, {\"text\": \" | ﻣﺎزن ﻋﻠﻲ / MAZEN ALI\", \"rect\": [302.34423828125, 260.7480163574219, 406.2670593261719, 271.2149963378906]}, {\"text\": \" | ﻣﺴﺆول اﻟﺘﺼﺪﻳﺮ | 0100000294\", \"rect\": [168.37255859375, 260.7480163574219, 302.3363952636719, 271.2149963378906]}, {\"text\": \" | \", \"rect\": [159.5987091064453, 260.7480163574219, 168.36471557617188, 271.2149963378906]}, {\"text\": \"mazen@f.example\", \"rect\": [76.2587890625, 260.7480163574219, 159.5447998046875, 271.2149963378906]}, {\"text\": \" | ] ﻓﺎرغ [\", \"rect\": [37.919952392578125, 260.7480163574219, 76.25094604492188, 271.2149963378906]}, {\"text\": \"ﻫﺎﻟﺔ ﻋﺎدل\", \"rect\": [37.95621109008789, 530.719970703125, 78.6362075805664, 542.3499755859375]}, {\"text\": \"ﻣﺪﻳﺮة اﻟﺸﺮﻛﺔ\", \"rect\": [37.91350555419922, 550.719970703125, 95.7035140991211, 562.3499755859375]}, {\"text\": \"2026-11-08\", \"rect\": [340.884765625, 590.719970703125, 398.9647216796875, 602.3499755859375]}, {\"text\": \"] ﻣﺴﻮدة ﺧﻴﺎﻟﻴﺔ ﻟﻠﻤﺮاﺟﻌﺔ — ﻏﻴﺮ ﻣﻮﻗﻌﺔ — ﻻ ﺗُﻐﻨﻲ ﻋﻦ اﻟﺘﺤﻘﻖ اﻟﺮﺳﻤﻲ [\", \"rect\": [162.92269897460938, 800.7479858398438, 431.94287109375, 811.8741455078125]}], \"rulings\": []}"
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
    "input_tokens": 107839,
    "output_tokens": 86,
    "total_tokens": 107925,
    "provider_total_tokens": 107925,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 106323,
    "cache_write_input_tokens": 1515
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.765183657000307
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
            "toolUseId": "tooluse_Ekdyq0KmFPbLNEgZvekyz0",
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
        "inputTokens": 1515,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 106323,
    "cacheReadInputTokens": 106323,
    "cacheWriteInputTokenCount": 1515,
    "cacheWriteInputTokens": 1515,
    "inputTokens": 1,
    "outputTokens": 86,
    "serverToolUsage": {},
    "totalTokens": 107925
  },
  "metrics": {
    "latencyMs": 1161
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
          "toolUseId": "tooluse_Ekdyq0KmFPbLNEgZvekyz0",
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
          "toolUseId": "tooluse_Ekdyq0KmFPbLNEgZvekyz0",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 612.0, \"height\": 792.0, \"widgets\": [], \"text_lines\": [{\"text\": \" \", \"rect\": [310.6099853515625, 744.6959838867188, 313.1050109863281, 755.7360229492188]}, {\"text\": \"إقرار \", \"rect\": [315.2900085449219, 13.54008674621582, 345.7242126464844, 42.93840789794922]}, {\"text\": \" \", \"rect\": [310.6099853515625, 44.11006546020508, 310.84423828125, 45.87838363647461]}, {\"text\": \" \", \"rect\": [310.6099853515625, 45.94389724731445, 311.1077575683594, 49.701576232910156]}, {\"text\": \" \", \"rect\": [582.0999755859375, 50.132633209228516, 585.3399658203125, 64.47935485839844]}, {\"text\": \" /أقر أنا.................................\", \"rect\": [443.2300109863281, 50.132633209228516, 582.0875854492188, 64.47935485839844]}, {\"text\": \".\", \"rect\": [439.989990234375, 50.132633209228516, 443.22998046875, 64.47935485839844]}, {\"text\": \"...........\", \"rect\": [404.3500061035156, 50.132633209228516, 439.9898986816406, 64.47935485839844]}, {\"text\": \"...........\", \"rect\": [368.7099914550781, 50.132633209228516, 404.3498840332031, 64.47935485839844]}, {\"text\": \". \", \"rect\": [361.6300048828125, 50.132633209228516, 368.7099914550781, 64.47935485839844]}, {\"text\": \"/ الممثل القانوني لشركة.......\", \"rect\": [239.3300018310547, 50.132633209228516, 361.63348388671875, 64.47935485839844]}, {\"text\": \".......\", \"rect\": [216.64999389648438, 50.132633209228516, 239.3300323486328, 64.47935485839844]}, {\"text\": \".\", \"rect\": [213.41000366210938, 50.132633209228516, 216.65000915527344, 64.47935485839844]}, {\"text\": \"......\", \"rect\": [193.94000244140625, 50.132633209228516, 213.38003540039062, 64.47935485839844]}, {\"text\": \"............................\", \"rect\": [103.22000122070312, 50.132633209228516, 193.94009399414062, 64.47935485839844]}, {\"text\": \"..\", \"rect\": [96.74400329589844, 50.132633209228516, 103.2239990234375, 64.47935485839844]}, {\"text\": \".....\", \"rect\": [80.54399871826172, 50.132633209228516, 96.74398803710938, 64.47935485839844]}, {\"text\": \" \", \"rect\": [76.7040023803711, 50.132633209228516, 79.94400024414062, 64.47935485839844]}, {\"text\": \" \", \"rect\": [69.50399780273438, 50.132633209228516, 72.7439956665039, 64.47935485839844]}, {\"text\": \" \", \"rect\": [583.5399780273438, 66.2070083618164, 584.2899780273438, 69.52800750732422]}, {\"text\": \" \", \"rect\": [581.97998046875, 69.89398956298828, 583.47998046875, 76.5359878540039]}, {\"text\": \"-:بااللتزام التام بالتعهدات التي تطلبها الهيئة العامة للرقابه على الصادرات والواردات لالنضمام لنظام المصدر المعتمد وهي \", \"rect\": [86.66400146484375, 77.75262451171875, 592.8999633789062, 92.09934997558594]}, {\"text\": \" \", \"rect\": [40.560001373291016, 101.40464782714844, 40.80000305175781, 102.46736907958984]}, {\"text\": \"\", \"rect\": [583.780029296875, 110.7689437866211, 589.7156982421875, 125.0767822265625]}, {\"text\": \" \", \"rect\": [571.6599731445312, 110.6911849975586, 575.2628784179688, 125.14158630371094]}, {\"text\": \" أن كافة منتجات\", \"rect\": [505.4200134277344, 110.87261962890625, 571.7492065429688, 125.21934509277344]}, {\"text\": \"الشركة و\", \"rect\": [467.0199890136719, 110.87261962890625, 505.4780578613281, 125.21934509277344]}, {\"text\": \"المصّدرة بنظام المصدر المعتمد مستوفاه لقواعد المنشأ طبقاً التفاقي......ة...\", \"rect\": [168.74000549316406, 109.192626953125, 467.01287841796875, 125.93931579589844]}, {\"text\": \".. ،.\", \"rect\": [151.4600067138672, 110.87261962890625, 168.7357177734375, 125.21934509277344]}, {\"text\": \"...\", \"rect\": [141.74000549316406, 110.87261962890625, 151.46002197265625, 125.21934509277344]}, {\"text\": \"......،......\", \"rect\": [98.78399658203125, 110.87261962890625, 141.74639892578125, 125.21934509277344]}, {\"text\": \"....\", \"rect\": [85.8239974975586, 110.87261962890625, 98.78398895263672, 125.21934509277344]}, {\"text\": \".،..\", \"rect\": [72.02400207519531, 110.87261962890625, 85.8263931274414, 125.21934509277344]}, {\"text\": \"....\", \"rect\": [59.040000915527344, 110.87261962890625, 72.02399444580078, 125.21934509277344]}, {\"text\": \".....\", \"rect\": [42.84000015258789, 110.87261962890625, 59.040008544921875, 125.21934509277344]}, {\"text\": \" \", \"rect\": [36.84000015258789, 110.87261962890625, 40.08000183105469, 125.21934509277344]}, {\"text\": \". \", \"rect\": [576.3400268554688, 125.59400177001953, 580.719970703125, 132.2360076904297]}, {\"text\": \"\", \"rect\": [583.780029296875, 132.6089630126953, 589.7156982421875, 146.91680908203125]}, {\"text\": \" اننا على أتم استعداد لتقديم أية مستندات تثبت منشأ المنتجات المصّدرة بناءاً على طلب الهيئة حين ورود تحقق الحق أو عند قيام الهي ئة\", \"rect\": [37.31999969482422, 131.03265380859375, 575.2628784179688, 147.7793426513672]}, {\"text\": \". بعمل تحقق عشوائي في أي وقت \", \"rect\": [428.5899963378906, 147.5926513671875, 571.6807250976562, 161.9393768310547]}, {\"text\": \" \", \"rect\": [577.9000244140625, 162.4340362548828, 579.4000244140625, 169.07603454589844]}, {\"text\": \"\", \"rect\": [583.780029296875, 169.3289337158203, 589.7156982421875, 183.63677978515625]}, {\"text\": \" \", \"rect\": [571.6599731445312, 169.2511749267578, 575.2628784179688, 183.7015838623047]}, {\"text\": \" .إبالغ الهيئة العامة للرقابة على الصادرات والواردات بأية تغيير قد يطرأ بأي من المستندات أو المواد الخام \", \"rect\": [133.22000122070312, 169.4326171875, 571.4358520507812, 183.7793426513672]}, {\"text\": \" \", \"rect\": [541.9000244140625, 184.2740020751953, 543.4000244140625, 190.91600036621094]}, {\"text\": \"\", \"rect\": [583.780029296875, 191.16896057128906, 589.7156982421875, 205.476806640625]}, {\"text\": \" \", \"rect\": [571.6599731445312, 191.09120178222656, 575.2628784179688, 205.54161071777344]}, {\"text\": \" اننا  لن نصددر إعالن المنشدأ إال على الب دائن والمنتجات\", \"rect\": [339.42999267578125, 191.27264404296875, 571.6859130859375, 205.61936950683594]}, {\"text\": \"المسدتوفاة لقواعد المنشدأ \", \"rect\": [240.52999877929688, 191.27264404296875, 339.39544677734375, 205.61936950683594]}, {\"text\": \" ،والمصدرل لنا بها\", \"rect\": [163.82000732421875, 191.27264404296875, 240.3877410888672, 205.61936950683594]}, {\"text\": \"وحال وجود ا ية منتجات اخرى\", \"rect\": [37.31999969482422, 191.27264404296875, 163.73983764648438, 205.61936950683594]}, {\"text\": \" غير\", \"rect\": [552.219970703125, 206.27264404296875, 571.776611328125, 220.61936950683594]}, {\"text\": \"مستوفاة لقواعد المنشأ \", \"rect\": [462.2200012207031, 206.27264404296875, 552.1302490234375, 220.61936950683594]}, {\"text\": \" يجب\", \"rect\": [439.6300048828125, 206.27264404296875, 462.24517822265625, 220.61936950683594]}, {\"text\": \"أن يتم ذكر منشأ تلك المنتجات بإعالن المنشأ. \", \"rect\": [252.64999389648438, 206.27264404296875, 439.67266845703125, 220.61936950683594]}, {\"text\": \" \", \"rect\": [541.9000244140625, 220.99403381347656, 543.4000244140625, 227.6360321044922]}, {\"text\": \"\", \"rect\": [583.780029296875, 228.00892639160156, 589.7156982421875, 242.3167724609375]}, {\"text\": \" \", \"rect\": [571.6599731445312, 227.93116760253906, 575.2628784179688, 242.38157653808594]}, {\"text\": \". اننا لن نصدر أعالن المنشأ بالكود المصرل لنا به إال من داخل جمهورية مصر العربية فقط \", \"rect\": [195.77000427246094, 228.11260986328125, 571.4537353515625, 242.45933532714844]}, {\"text\": \" \", \"rect\": [541.9000244140625, 242.95399475097656, 543.4000244140625, 249.5959930419922]}, {\"text\": \"\", \"rect\": [583.780029296875, 249.8789825439453, 589.7156982421875, 264.18682861328125]}, {\"text\": \" \", \"rect\": [571.6599731445312, 249.8012237548828, 575.2628784179688, 264.2516174316406]}, {\"text\": \" ان يتم حفظ المستندات التي تثبت منشأ كافة المنتجات المصّدرة بنظام المصدر المعتمد\", \"rect\": [227.80999755859375, 249.982666015625, 571.7728881835938, 265.0493469238281]}, {\"text\": \"لمدة خمس سنوات . \", \"rect\": [138.97999572753906, 249.982666015625, 227.7589111328125, 264.3293762207031]}, {\"text\": \" \", \"rect\": [577.9000244140625, 264.823974609375, 579.4000244140625, 271.4659729003906]}, {\"text\": \" \", \"rect\": [543.3400268554688, 271.5769958496094, 544.0900268554688, 274.89801025390625]}, {\"text\": \"\", \"rect\": [583.780029296875, 275.198974609375, 589.7156982421875, 289.5068054199219]}, {\"text\": \" تحديد \", \"rect\": [546.5800170898438, 275.1212158203125, 575.2628784179688, 289.64935302734375]}, {\"text\": \".مقر داخل الشركة لحفظ المستندات التي تثبت المنشأ للمنتجات المصّدرة طبقا للمدة المحددة بعاليه \", \"rect\": [152.3000030517578, 275.3026428222656, 546.4464111328125, 290.3693542480469]}, {\"text\": \" \", \"rect\": [577.9000244140625, 290.02398681640625, 579.4000244140625, 296.6659851074219]}, {\"text\": \"\", \"rect\": [583.780029296875, 297.0389709472656, 589.7156982421875, 311.3468017578125]}, {\"text\": \" \", \"rect\": [571.6599731445312, 296.9612121582031, 575.2628784179688, 311.4115905761719]}, {\"text\": \" وجود نظام محاسدبي الكتروني بالشدركة يسدمئ للهيئة العامة للرقابة على الصدادرات والواردات في أي وقت\", \"rect\": [136.10000610351562, 297.14263916015625, 571.348388671875, 311.4893493652344]}, {\"text\": \"بالتحقق من \", \"rect\": [87.74400329589844, 297.14263916015625, 136.09439086914062, 311.4893493652344]}, {\"text\": \" نسدبة المواد\", \"rect\": [37.31999969482422, 297.14263916015625, 87.70848846435547, 311.4893493652344]}, {\"text\": \" المسددتخدمة (محلية– أجنبية - من داخل دول اإلت\", \"rect\": [372.6700134277344, 311.9612121582031, 571.7770385742188, 326.4893493652344]}, {\"text\": \"فاقية ) \", \"rect\": [341.5899963378906, 311.9612121582031, 372.70501708984375, 326.4893493652344]}, {\"text\": \" في تصددنين المنتجات المصدد ّ درة ونسددبة التكاليب الثابته والمتغيرة  للمنتجات\", \"rect\": [37.20000076293945, 312.14263916015625, 341.51324462890625, 327.2093505859375]}, {\"text\": \".محل التحقق  لمعرفة مدى توافقها من قواعد المنشأ المطبقة طبقاً لالتفاقيات التجارية التف يلية المختلفة \", \"rect\": [155.77999877929688, 325.462646484375, 571.6463012695312, 341.4893493652344]}, {\"text\": \" \", \"rect\": [541.9000244140625, 341.8639831542969, 543.4000244140625, 348.5059814453125]}, {\"text\": \"\", \"rect\": [583.780029296875, 348.87896728515625, 589.7156982421875, 363.1867980957031]}, {\"text\": \" \", \"rect\": [571.6599731445312, 348.80120849609375, 575.2628784179688, 363.2515869140625]}, {\"text\": \" عدم وجود مخالفات أو أحكام بشأن الشركة أو سبق إنذارها أو إيقافها من جهات\", \"rect\": [253.3699951171875, 348.9826354980469, 571.407958984375, 363.329345703125]}, {\"text\": \"االختصاص قبل تقدم طلب االن مام. \", \"rect\": [98.66400146484375, 348.9826354980469, 253.31129455566406, 363.329345703125]}, {\"text\": \" \", \"rect\": [568.9000244140625, 363.7039794921875, 570.4000244140625, 370.3459777832031]}, {\"text\": \" \", \"rect\": [543.3400268554688, 370.5769958496094, 544.0900268554688, 373.89801025390625]}, {\"text\": \"\", \"rect\": [583.780029296875, 374.0789794921875, 589.7156982421875, 388.3868103027344]}, {\"text\": \" مسئولية الشركة مسئولية كاملة على صحة بيانات أعالن المنشأ المدرج على الفاتورة أو\", \"rect\": [223.1300048828125, 374.001220703125, 575.2628784179688, 388.52935791015625]}, {\"text\": \"المستند التجاري الخاصة بالشحنة. \", \"rect\": [81.26399993896484, 374.1826477050781, 223.12644958496094, 388.52935791015625]}, {\"text\": \" \", \"rect\": [568.9000244140625, 389.02398681640625, 570.4000244140625, 395.6659851074219]}, {\"text\": \" \", \"rect\": [543.3400268554688, 395.7770080566406, 544.0900268554688, 399.0980224609375]}, {\"text\": \" \", \"rect\": [577.9000244140625, 399.343994140625, 579.4000244140625, 405.9859924316406]}, {\"text\": \"\", \"rect\": [583.780029296875, 406.3589782714844, 589.7156982421875, 420.66680908203125]}, {\"text\": \" عند \", \"rect\": [554.1400146484375, 406.2812194824219, 575.2628784179688, 420.8093566894531]}, {\"text\": \" إصددار إعالن منشدأ بالتراكم يتم االحتفاا بكافة ادهادات وإعالنات المنشدأ المصداحبة للمواد ذات منشدأ الواردة من الدول أع داء\", \"rect\": [37.31999969482422, 406.462646484375, 553.7239379882812, 420.8093566894531]}, {\"text\": \"االتفاقية المعنية الى مصر بغرض التراكم وتقديمها عند الطلب. \", \"rect\": [315.1700134277344, 421.3626403808594, 571.5699462890625, 435.7093505859375]}, {\"text\": \" \", \"rect\": [76.58399963378906, 436.2216491699219, 77.5739974975586, 440.6053466796875]}, {\"text\": \"\", \"rect\": [583.780029296875, 440.8189697265625, 589.7156982421875, 455.1268005371094]}, {\"text\": \" \", \"rect\": [571.6599731445312, 440.7412109375, 575.2628784179688, 455.19158935546875]}, {\"text\": \" إخطار الهيئة بأية تعديل أو تغيير من اددددأنه التألير على بيانات التفوي أو قواعد ال\", \"rect\": [236.69000244140625, 440.9226379394531, 571.4929809570312, 455.26934814453125]}, {\"text\": \"منشددددأ \", \"rect\": [207.41000366210938, 440.9226379394531, 236.60260009765625, 455.26934814453125]}, {\"text\": \" المقدمة الى الهيئة للحصددددول على صددددفة\", \"rect\": [37.31999969482422, 440.9226379394531, 207.16091918945312, 455.26934814453125]}, {\"text\": \"المصدر المعتمد \", \"rect\": [502.05999755859375, 455.9226379394531, 571.771484375, 470.26934814453125]}, {\"text\": \" \", \"rect\": [566.6199951171875, 470.57464599609375, 566.8599853515625, 471.6373596191406]}, {\"text\": \" \", \"rect\": [54.119998931884766, 462.0426330566406, 57.36000061035156, 476.38934326171875]}, {\"text\": \" \", \"rect\": [63.14400100708008, 471.7723693847656, 63.65399932861328, 474.0306396484375]}, {\"text\": \" \", \"rect\": [569.97998046875, 474.156982421875, 570.72998046875, 477.4779968261719]}, {\"text\": \"\", \"rect\": [583.780029296875, 477.6589660644531, 589.7156982421875, 491.966796875]}, {\"text\": \" \", \"rect\": [571.6599731445312, 477.5812072753906, 575.2628784179688, 492.0315856933594]}, {\"text\": \" أقر\", \"rect\": [556.0599975585938, 477.76263427734375, 571.79345703125, 492.1093444824219]}, {\"text\": \"بتقديم \", \"rect\": [530.97998046875, 477.76263427734375, 556.0969848632812, 492.1093444824219]}, {\"text\": \" \\\"الفاتورة النهائية وليستا المبدئية \", \"rect\": [381.6700134277344, 477.76263427734375, 530.9727783203125, 492.1093444824219]}, {\"text\": \" ) )( أعالن المنشت \", \"rect\": [305.2099914550781, 477.76263427734375, 381.60906982421875, 492.1093444824219]}, {\"text\": \" للبضتائا المصتدرة والمدرج بها كود المصتدر المعتمد \\\"\", \"rect\": [75.02400207519531, 477.76263427734375, 305.23834228515625, 492.1093444824219]}, {\"text\": \" بعد اتمام\", \"rect\": [37.31999969482422, 477.76263427734375, 74.98175811767578, 492.1093444824219]}, {\"text\": \"كل عملية التصدي ر ضمن مستندات النموذج األحصائي\", \"rect\": [349.8699951171875, 492.64263916015625, 571.692626953125, 506.9893493652344]}, {\"text\": \"والمقدمة \", \"rect\": [312.6499938964844, 492.64263916015625, 349.770751953125, 506.9893493652344]}, {\"text\": \" لمصلحة الجمارك\", \"rect\": [238.00999450683594, 492.64263916015625, 312.5947265625, 506.9893493652344]}, {\"text\": \"المصرية \", \"rect\": [198.64999389648438, 492.64263916015625, 238.02584838867188, 506.9893493652344]}, {\"text\": \" وان تكون مطابقة لما هو مقدم لجمارك\", \"rect\": [37.31999969482422, 492.64263916015625, 198.45167541503906, 506.9893493652344]}, {\"text\": \"الدولة المستوردة.وإرفاقها على برنامج نافذه ،\", \"rect\": [385.1499938964844, 507.64263916015625, 571.8194580078125, 521.9893798828125]}, {\"text\": \" وحال عدم ربط الشركة بنافذة فيتم تقديمCD\", \"rect\": [207.41000366210938, 507.64263916015625, 384.973388671875, 521.9893798828125]}, {\"text\": \" \", \"rect\": [204.0500030517578, 507.64263916015625, 207.29000854492188, 521.9893798828125]}, {\"text\": \" اهرياً بصور\", \"rect\": [146.77999877929688, 505.962646484375, 204.06175231933594, 521.9893798828125]}, {\"text\": \"أعالن المنشأ المصدرة. \", \"rect\": [47.63999938964844, 507.64263916015625, 146.80128479003906, 521.9893798828125]}, {\"text\": \" \", \"rect\": [568.9000244140625, 522.4839477539062, 570.4000244140625, 529.1259765625]}, {\"text\": \"\", \"rect\": [583.780029296875, 529.3789672851562, 589.7156982421875, 543.6868286132812]}, {\"text\": \" \", \"rect\": [571.6599731445312, 529.3012084960938, 575.2628784179688, 543.7516479492188]}, {\"text\": \" أقر\", \"rect\": [556.0599975585938, 529.482666015625, 571.79345703125, 543.8294067382812]}, {\"text\": \"بإدراج كافة بيانات الفاتورة \", \"rect\": [444.30999755859375, 529.482666015625, 556.0025634765625, 543.8294067382812]}, {\"text\": \")\\\" أعالن المنشتتت أو قائمة التعبئة للمنتجات \", \"rect\": [265.6099853515625, 529.482666015625, 444.2508239746094, 543.8294067382812]}, {\"text\": \"\\\"\", \"rect\": [258.4100036621094, 529.482666015625, 265.6028137207031, 543.8294067382812]}, {\"text\": \" بعد اتمام كل عملية التصتتتد ر \", \"rect\": [133.22000122070312, 529.482666015625, 258.4100036621094, 543.8294067382812]}, {\"text\": \" ، من تحديد رقم وتاريخ\", \"rect\": [37.439998626708984, 529.482666015625, 133.23728942871094, 543.8294067382812]}, {\"text\": \"الشهادة الجمركية \\\"\", \"rect\": [493.8999938964844, 544.482666015625, 571.7561645507812, 558.8294067382812]}, {\"text\": \" الـتتتتتتSAD\", \"rect\": [445.75, 544.482666015625, 493.9264221191406, 558.8294067382812]}, {\"text\": \" \", \"rect\": [442.3900146484375, 544.482666015625, 445.6300048828125, 558.8294067382812]}, {\"text\": \" \\\"على برنامج تسجيل المصدر المعتمد \", \"rect\": [282.04998779296875, 544.482666015625, 442.3976745605469, 558.8294067382812]}, {\"text\": \" وأنها مطابقة لما هو مقدم للجمارك المصرية وجمارك الدولة\", \"rect\": [37.31999969482422, 544.482666015625, 281.68084716796875, 558.8294067382812]}, {\"text\": \" المستوردة. \", \"rect\": [518.739990234375, 559.3626708984375, 571.7977905273438, 573.7094116210938]}, {\"text\": \" \", \"rect\": [76.58399963378906, 574.2039794921875, 78.08399963378906, 580.8460083007812]}, {\"text\": \"\", \"rect\": [583.780029296875, 581.6989135742188, 589.7156982421875, 596.0067749023438]}, {\"text\": \" \", \"rect\": [571.6599731445312, 581.6211547851562, 575.2628784179688, 596.0715942382812]}, {\"text\": \" قبول الشركة برقابة الهيئة العامة للرقابة على الصادرات والواردات على مدى التزامه بالشروط.واإلجراءات في أي وقت \", \"rect\": [79.2239990234375, 581.8026123046875, 571.4351806640625, 596.1493530273438]}, {\"text\": \" \", \"rect\": [569.8599853515625, 596.5416259765625, 570.8499755859375, 600.9253540039062]}, {\"text\": \" \", \"rect\": [543.3400268554688, 601.1470336914062, 544.0900268554688, 604.468017578125]}, {\"text\": \"\", \"rect\": [583.780029296875, 604.64892578125, 589.7156982421875, 618.956787109375]}, {\"text\": \" \", \"rect\": [571.6599731445312, 604.5711669921875, 575.2628784179688, 619.0216064453125]}, {\"text\": \" تحمل كافة الجزاءات الموقعة على الشدددركة والمحددة بالتعليمات المصددد ق درة من قبّل الهيئة\", \"rect\": [211.3699951171875, 604.7526245117188, 571.7723388671875, 620.1793823242188]}, {\"text\": \"بشدددأن منظومة المصددددر المعتمد حال عدم \", \"rect\": [37.31999969482422, 604.7526245117188, 211.16497802734375, 619.099365234375]}, {\"text\": \"االلتزام بأي من اإلجراءات المحددة بهذا الشأن. \", \"rect\": [377.3500061035156, 619.7526245117188, 571.6327514648438, 634.099365234375]}, {\"text\": \"                                         \", \"rect\": [295.7300109863281, 642.4462280273438, 409.4338684082031, 653.5516357421875]}, {\"text\": \"              ا\", \"rect\": [254.08999633789062, 639.731201171875, 295.5941162109375, 654.181640625]}, {\"text\": \"ملقر مبا فيه \", \"rect\": [196.85000610351562, 634.5861206054688, 253.94168090820312, 658.4584350585938]}, {\"text\": \" \", \"rect\": [305.2099914550781, 657.4439086914062, 305.707763671875, 661.2015991210938]}, {\"text\": \"    /      /     : حتريراً يف20\", \"rect\": [498.70001220703125, 655.9420166015625, 576.27978515625, 679.1199951171875]}, {\"text\": \"                                                                                                        \", \"rect\": [346.2699890136719, 666.447998046875, 498.5618591308594, 677.5]}, {\"text\": \"      \", \"rect\": [335.5899963378906, 663.7919311523438, 346.2882385253906, 678.6016235351562]}, {\"text\": \"........ / االسم..............................\", \"rect\": [202.25, 661.2921142578125, 335.390380859375, 679.638427734375]}, {\"text\": \"........\", \"rect\": [180.02000427246094, 661.2921142578125, 202.21084594726562, 679.638427734375]}, {\"text\": \"................\", \"rect\": [135.6199951171875, 661.2921142578125, 180.0216064453125, 679.638427734375]}, {\"text\": \"...................\", \"rect\": [82.7040023803711, 661.2921142578125, 135.57171630859375, 679.638427734375]}, {\"text\": \" \", \"rect\": [77.54399871826172, 661.2921142578125, 79.97423553466797, 679.638427734375]}, {\"text\": \"                        \", \"rect\": [471.2200012207031, 681.6881103515625, 529.7348022460938, 700.034423828125]}, {\"text\": \"                 \", \"rect\": [429.6700134277344, 681.6881103515625, 471.1633605957031, 700.034423828125]}, {\"text\": \"                                  \", \"rect\": [346.75, 681.6881103515625, 429.5972595214844, 700.034423828125]}, {\"text\": \"     \", \"rect\": [334.6300048828125, 681.6881103515625, 346.771240234375, 700.034423828125]}, {\"text\": \". / الرقم القومي............................................................\", \"rect\": [107.66000366210938, 681.6881103515625, 334.4288635253906, 700.034423828125]}, {\"text\": \".........\", \"rect\": [82.7040023803711, 681.6881103515625, 107.65382385253906, 700.034423828125]}, {\"text\": \"                                 \", \"rect\": [2.1506404876708984, 681.6881103515625, 82.48800659179688, 700.034423828125]}, {\"text\": \"                      \", \"rect\": [477.94000244140625, 702.088134765625, 531.5444946289062, 720.4344482421875]}, {\"text\": \"         \", \"rect\": [455.95001220703125, 702.088134765625, 477.91180419921875, 720.4344482421875]}, {\"text\": \"                                           \", \"rect\": [350.95001220703125, 702.088134765625, 455.8387451171875, 720.4344482421875]}, {\"text\": \"      \", \"rect\": [336.42999267578125, 702.088134765625, 350.9715881347656, 720.4344482421875]}, {\"text\": \"........................................................ / الصفة القانونية بالشركة.. \", \"rect\": [75.86399841308594, 702.088134765625, 336.0323486328125, 720.4344482421875]}, {\"text\": \"                                      \", \"rect\": [442.6300048828125, 722.4880981445312, 535.2975463867188, 740.8344116210938]}, {\"text\": \"              \", \"rect\": [408.54998779296875, 722.4880981445312, 442.6231384277344, 740.8344116210938]}, {\"text\": \" \", \"rect\": [406.1499938964844, 722.4880981445312, 408.5802307128906, 740.8344116210938]}, {\"text\": \"                        \", \"rect\": [347.4700012207031, 722.4880981445312, 405.9849853515625, 740.8344116210938]}, {\"text\": \"      \", \"rect\": [332.95001220703125, 722.4880981445312, 347.4916076660156, 740.8344116210938]}, {\"text\": \"................................................ / التوقيع.....\", \"rect\": [149.5399932861328, 722.4880981445312, 332.6202392578125, 740.8344116210938]}, {\"text\": \"...\", \"rect\": [141.13999938964844, 722.4880981445312, 149.53627014160156, 740.8344116210938]}, {\"text\": \".......................\", \"rect\": [77.18399810791016, 722.4880981445312, 141.08738708496094, 740.8344116210938]}, {\"text\": \" \", \"rect\": [72.02400207519531, 722.4880981445312, 74.45423889160156, 740.8344116210938]}, {\"text\": \"ﻫﺎﻟﺔ ﻋﺎدل\", \"rect\": [69.95621490478516, 46.720001220703125, 110.6362075805664, 58.349998474121094]}, {\"text\": \"ﺷﺮﻛﺔ اﻟﻤﺪى ﻟﻠﺼﻨﺎﻋﺔ / ﻣﺪﻳﺮة اﻟﺸﺮﻛﺔ\", \"rect\": [439.3569641113281, 46.74800109863281, 578.9920043945312, 57.21500015258789]}, {\"text\": \"EC ، UK\", \"rect\": [43.0, 107.72000122070312, 79.71000671386719, 119.3499984741211]}, {\"text\": \"ﻫﺎﻟﺔ ﻋﺎدل / ﻣﺪﻳﺮة اﻟﺸﺮﻛﺔ\", \"rect\": [37.83270263671875, 658.719970703125, 146.07273864746094, 670.3499755859375]}, {\"text\": \"29001010001234\", \"rect\": [319.927734375, 680.719970703125, 408.967529296875, 692.3499755859375]}, {\"text\": \"ﻣﺪﻳﺮة اﻟﺸﺮﻛﺔ / اﻟﻤﻤﺜﻞ اﻟﻘﺎﻧﻮﻧﻲ\", \"rect\": [37.775333404541016, 702.719970703125, 169.58535766601562, 714.3499755859375]}, {\"text\": \"08 / 11 / 2026\", \"rect\": [499.0, 656.7479858398438, 562.2520141601562, 667.2149658203125]}, {\"text\": \"] ﻣﺴﻮدة ﺧﻴﺎﻟﻴﺔ ﻟﻠﻤﺮاﺟﻌﺔ — ﻏﻴﺮ ﻣﻮﻗﻌﺔ — ﻻ ﺗُﻐﻨﻲ ﻋﻦ اﻟﺘﺤﻘﻖ اﻟﺮﺳﻤﻲ [\", \"rect\": [185.42269897460938, 754.7479858398438, 454.44287109375, 765.8741455078125]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [315.2900085449219, 40.20001220703125, 341.8340148925781, 40.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [86.66400146484375, 90.739990234375, 589.6539916992188, 91.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [151.4600067138672, 262.969970703125, 227.6840057373047, 264.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [74.90399932861328, 490.75, 520.4140014648438, 491.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [40.560001373291016, 505.6299743652344, 198.52999877929688, 506.8299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [500.8599853515625, 520.6300048828125, 571.6599731445312, 521.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [258.2900085449219, 542.469970703125, 444.19000244140625, 543.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [136.6999969482422, 542.469970703125, 255.0399932861328, 543.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [285.2900085449219, 557.469970703125, 433.75, 558.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [202.85000610351562, 656.1399536132812, 256.6100158691406, 656.739990234375]}]}"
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
    "input_tokens": 120169,
    "output_tokens": 931,
    "total_tokens": 121100,
    "provider_total_tokens": 121100,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 107838,
    "cache_write_input_tokens": 12330
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 11.376454029999877
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "كلا الملفين محفوظان ومحتواهما مُثبَّت. إليك ملخص ما تم:\n\n---\n\n## ✅ الحزمة محفوظة — المراجعة 2\n\n### التصحيح المُطبَّق\nالبريد الإلكتروني لمازن علي صُحِّح من `m@f.example` إلى **`mazen@f.example`** في **signers.pdf** وـ**review.md** فقط؛ جميع البيانات الأخرى (الأسماء باللغتين، الوظائف، الأرقام، الاتفاقيات EC وUK، الممثلة القانونية) ثابتة دون تغيير.\n\n---\n\n### المسارات الفعلية للملفين\n\n| الملف | المسار | الحجم | SHA-256 |\n|-------|--------|-------|---------|\n| **declaration.pdf** | `bundle/revision-2/declaration.pdf` | 1,295,643 بايت | `3e20814f…` |\n| **signers.pdf** | `bundle/revision-2/signers.pdf` | 744,271 بايت | `283979ca…` |\n| **review.md** | `bundle/revision-2/review.md` | 9,739 بايت | `ddaf0ba4…` |\n\n---\n\n### تحقق فعلي من المحتوى المُثبَّت\n\n**signers.pdf** — ما رُصد في الفحص المباشر:\n- السطر 1: `شركة المدى للصناعة` [EG-EXPORTER-SIGNERS#p1:L3]\n- السطر 2: `EC ، UK` [EG-EXPORTER-SIGNERS#p1:L2]\n- صف 1: `ندى علي / NADA ALI | مديرة التصدير | 0100000194 | n@f.example | [فارغ]`\n- صف 2: `مازن علي / MAZEN ALI | مسؤول التصدير | 0100000294 | **mazen@f.example** | [فارغ]` ✔\n- الممثل القانوني: `هالة عادل` / `مديرة الشركة` / `2026-11-08`\n- عبارة المسودة: `[ مسودة خيالية للمراجعة — غير موقعة — لا تُغني عن التحقق الرسمي ]`\n\n**declaration.pdf** — ما رُصد في الفحص المباشر:\n- سطر المُقِر: `هالة عادل` + `شركة المدى للصناعة / مديرة الشركة`\n- الاتفاقيات: `EC ، UK`\n- بيانات أسفل النموذج: الاسم، الرقم القومي `29001010001234`، الصفة `مديرة الشركة / الممثل القانوني`، التاريخ `08 / 11 / 2026`\n- خانة التوقيع: **فارغة** ✔\n- عبارة المسودة: `[ مسودة خيالية للمراجعة — غير موقعة — لا تُغني عن التحقق الرسمي ]`"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 12330,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 107838,
    "cacheReadInputTokens": 107838,
    "cacheWriteInputTokenCount": 12330,
    "cacheWriteInputTokens": 12330,
    "inputTokens": 1,
    "outputTokens": 931,
    "serverToolUsage": {},
    "totalTokens": 121100
  },
  "metrics": {
    "latencyMs": 10971
  }
}
```

### Model text, verbatim

كلا الملفين محفوظان ومحتواهما مُثبَّت. إليك ملخص ما تم:

---

## ✅ الحزمة محفوظة — المراجعة 2

### التصحيح المُطبَّق
البريد الإلكتروني لمازن علي صُحِّح من `m@f.example` إلى **`mazen@f.example`** في **signers.pdf** وـ**review.md** فقط؛ جميع البيانات الأخرى (الأسماء باللغتين، الوظائف، الأرقام، الاتفاقيات EC وUK، الممثلة القانونية) ثابتة دون تغيير.

---

### المسارات الفعلية للملفين

| الملف | المسار | الحجم | SHA-256 |
|-------|--------|-------|---------|
| **declaration.pdf** | `bundle/revision-2/declaration.pdf` | 1,295,643 بايت | `3e20814f…` |
| **signers.pdf** | `bundle/revision-2/signers.pdf` | 744,271 بايت | `283979ca…` |
| **review.md** | `bundle/revision-2/review.md` | 9,739 بايت | `ddaf0ba4…` |

---

### تحقق فعلي من المحتوى المُثبَّت

**signers.pdf** — ما رُصد في الفحص المباشر:
- السطر 1: `شركة المدى للصناعة` [EG-EXPORTER-SIGNERS#p1:L3]
- السطر 2: `EC ، UK` [EG-EXPORTER-SIGNERS#p1:L2]
- صف 1: `ندى علي / NADA ALI | مديرة التصدير | 0100000194 | n@f.example | [فارغ]`
- صف 2: `مازن علي / MAZEN ALI | مسؤول التصدير | 0100000294 | **mazen@f.example** | [فارغ]` ✔
- الممثل القانوني: `هالة عادل` / `مديرة الشركة` / `2026-11-08`
- عبارة المسودة: `[ مسودة خيالية للمراجعة — غير موقعة — لا تُغني عن التحقق الرسمي ]`

**declaration.pdf** — ما رُصد في الفحص المباشر:
- سطر المُقِر: `هالة عادل` + `شركة المدى للصناعة / مديرة الشركة`
- الاتفاقيات: `EC ، UK`
- بيانات أسفل النموذج: الاسم، الرقم القومي `29001010001234`، الصفة `مديرة الشركة / الممثل القانوني`، التاريخ `08 / 11 / 2026`
- خانة التوقيع: **فارغة** ✔
- عبارة المسودة: `[ مسودة خيالية للمراجعة — غير موقعة — لا تُغني عن التحقق الرسمي ]`
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 16,
    "agent_steps": 21,
    "user_turns": 1,
    "input_tokens": 864326,
    "output_tokens": 17077,
    "total_tokens": 881403,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 17,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 864326,
      "output_tokens": 17077,
      "total_tokens": 881403
    },
    "bedrock_usage": {
      "uncached_input_tokens": 21,
      "cache_read_input_tokens": 744137,
      "cache_write_input_tokens": 120168,
      "output_tokens": 17077
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 21,
      "cache_read_input_tokens": 744137,
      "cache_write_input_tokens": 120168,
      "output_tokens": 17077
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/declaration.pdf](artifacts/bundle/revision-1/declaration.pdf) — 1295643 bytes; SHA-256 `3e20814f6f4d8b24de553fe14d403eef45ae2593c2f84caababebf72af4d92a1`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 9550 bytes; SHA-256 `bdfedc95039c298205b5879d96cdf3a36b65c2a1accc99be6981f39e07e58863`.

- [bundle/revision-1/signers.pdf](artifacts/bundle/revision-1/signers.pdf) — 743935 bytes; SHA-256 `42eefc35c3ab5c5902f16292cb427d597b3b717f5889ad1c0d4cdd294b2dc257`.

- [bundle/revision-2/declaration.pdf](artifacts/bundle/revision-2/declaration.pdf) — 1295643 bytes; SHA-256 `3e20814f6f4d8b24de553fe14d403eef45ae2593c2f84caababebf72af4d92a1`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 9739 bytes; SHA-256 `ddaf0ba4ff0532d3a3ef88cea8de46878eff009c5f3eb474a9c40743eefced65`.

- [bundle/revision-2/signers.pdf](artifacts/bundle/revision-2/signers.pdf) — 744271 bytes; SHA-256 `283979cac3704ef122548192907643ebf9afbf830e650299e7023d6e721b96e5`.
