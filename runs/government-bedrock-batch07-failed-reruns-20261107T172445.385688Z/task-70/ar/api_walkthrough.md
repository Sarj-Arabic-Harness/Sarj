# Exact Bedrock Converse walkthrough — GOV-TA-AE-013-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-AE-013-ar",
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
    "interface_id": "government-document-workspace",
    "tool_language": "ar",
    "error_message_language": "ar",
    "tools_sha256": "9141bcdd2125d9c9167d904022942ee3ffab8b1e6b614aafb9178daf33efeeec",
    "error_messages_sha256": "65686fa698c80f836227b4c394177a2b4602074ae3136d349a7e7df853175afc",
    "conditions_sha256": "83a0710ef0b4e6b9bfa6ce4362d48b29fb33533e8ef43e7782eae841dac88a91",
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

Converse does not report a served model ID. The requested model/profile is recorded; it is not presented as a returned identifier. Earlier messages are resubmitted on every call. Cache markers affect storage, not task instructions. No human correctness grade is supplied.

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
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد رسالة متابعة واحدة من المستخدم أثناء التنفيذ. الحد الأقصى 60 إجراءً، منها 50 استدعاءً للأدوات، خلال 1800 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 32000 حرفاً."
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
        "name": "inspect_workbook",
        "description": "افحص أسماء جميع الأوراق أو أي مستطيل خلايا في ملف XLSX أصلي أو محفوظ فعلياً. تعاد الصيغ والقيم المخزنة دون إعادة حساب. عناوين أسطر الاستشهاد بخلايا المصنف الأصلي متاحة عبر أدوات الوثائق الكاملة.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"sheets\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"name\":{\"type\":\"string\",\"description\":\"اسم ورقة العمل.\"},\"rows\":{\"type\":\"integer\",\"description\":\"عدد الصفوف المعلن.\"},\"columns\":{\"type\":\"integer\",\"description\":\"عدد الأعمدة المعلن.\"}},\"required\":[\"name\",\"rows\",\"columns\"],\"additionalProperties\":false,\"description\":\"بيانات ورقة العمل.\"},\"description\":\"جميع أوراق العمل.\"},\"sheet\":{\"type\":[\"string\",\"null\"],\"description\":\"الورقة المختارة أو null.\"},\"cells\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"cell\":{\"type\":\"string\",\"description\":\"عنوان الخلية بتنسيق A1.\"},\"value\":{\"type\":[\"string\",\"number\",\"boolean\",\"null\"],\"description\":\"قيمة الخلية المخزنة؛ الصيغ نصوص حرفية لا يتم حسابها.\"},\"data_type\":{\"type\":\"string\",\"description\":\"نوع بيانات Excel المخزن.\"}},\"required\":[\"cell\",\"value\",\"data_type\"],\"additionalProperties\":false,\"description\":\"خلية فعلية واحدة.\"},\"description\":\"كل خلايا النافذة المستطيلة المطلوبة، بما فيها الفارغة.\"}},\"required\":[\"sheets\",\"sheet\",\"cells\"],\"additionalProperties\":false,\"description\":\"فحص مصنف دون تقييم أو إعادة حساب أو تحقق حكومي.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "location": {
                "type": "string",
                "description": "اقرأ مصنفاً أصلياً من المصادر أو ملفاً محفوظاً في مساحة العمل.",
                "enum": [
                  "source",
                  "workspace"
                ]
              },
              "identifier": {
                "type": "string",
                "description": "معرّف وثيقة المصدر أو المسار المحفوظ الدقيق."
              },
              "sheet": {
                "type": [
                  "string",
                  "null"
                ],
                "description": "اسم ورقة العمل؛ null أو الحذف يعرض قائمة الأوراق فقط."
              },
              "start_row": {
                "type": "integer",
                "description": "أول صف، يبدأ العد من 1؛ الافتراضي 1.",
                "minimum": 1,
                "maximum": 10000
              },
              "row_count": {
                "type": "integer",
                "description": "عدد الصفوف؛ الافتراضي 10.",
                "minimum": 1,
                "maximum": 40
              },
              "start_column": {
                "type": "integer",
                "description": "أول عمود، يبدأ العد من 1؛ الافتراضي 1.",
                "minimum": 1,
                "maximum": 1024
              },
              "column_count": {
                "type": "integer",
                "description": "عدد الأعمدة؛ الافتراضي 20.",
                "minimum": 1,
                "maximum": 120
              }
            },
            "required": [
              "location",
              "identifier"
            ],
            "additionalProperties": false,
            "description": "نافذة من ورقة العمل يختارها المستدعي دون ترشيح خاص بالمهمة."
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
        "text": "اكتب إرشاداً لتقديم توضيح ضريبي خاص في الإمارات يركز أولاً على مجموعة ضريبة القيمة المضافة. وضّح من يتقدم وبأي حساب، المسائل المقبولة وأسباب الرفض وحدود الاعتماد على الرد، وكيف تختلف الرسوم والرد عند تعدد الضرائب أو سحب الطلب. لا توجد بيانات مجموعة أو معاملة حقيقية. احفظ guide.md وresult.json بمفاتيح scope (vat_group أو top_up_tax),single_tax_fee_aed,multi_tax_fee_aed,partial_refund_aed,draft_deadline_workdays,information_reply_workdays,response_workdays,withdrawal_refund_window_workdays,upload_limit_mb (أعداد)، request_language_controls_answer (منطقية)، unknown_inputs كائن بمفاتيح applicant_identity,tax_group_membership,designated_entity,facts_and_documents,later_scope_announcement وقيم null بلا دليل. اربط كل مدة وشرط بسببه، ولا تستنتج نفاذ إعلان لاحق من تاريخ حفظ الدليل. أكمل مراجعة أولى كاملة؛ وإذا طلب تعديل فاحتفظ بالقواعد والمجهولات التي لم تتغير في المراجعة الجديدة. احفظ الملفات المطلوبة معاً في حزمة مكتملة، وتحقق من تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح بالعربية؛ أسماء الملفات والحقول هي عقد المخرجات."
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 13394,
    "output_tokens": 68,
    "total_tokens": 13462,
    "provider_total_tokens": 13462,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12722,
    "cache_write_input_tokens": 669
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7440697790007107
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بمراجعة الوثائق المتاحة للعثور على المعلومات ذات الصلة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_NSKQ2iRmX4gCVv3dcg1gqi",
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
        "inputTokens": 669,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12722,
    "cacheReadInputTokens": 12722,
    "cacheWriteInputTokenCount": 669,
    "cacheWriteInputTokens": 669,
    "inputTokens": 3,
    "outputTokens": 68,
    "serverToolUsage": {},
    "totalTokens": 13462
  },
  "metrics": {
    "latencyMs": 1282
  }
}
```

### Model text, verbatim

سأبدأ بمراجعة الوثائق المتاحة للعثور على المعلومات ذات الصلة.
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
        "text": "سأبدأ بمراجعة الوثائق المتاحة للعثور على المعلومات ذات الصلة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_NSKQ2iRmX4gCVv3dcg1gqi",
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
          "toolUseId": "tooluse_NSKQ2iRmX4gCVv3dcg1gqi",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "AE-PRIVATE-CLARIFICATIONS",
                    "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                    "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                    "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 27,
                    "page_line_counts": [
                      3,
                      26,
                      8,
                      23,
                      15,
                      24,
                      23,
                      27,
                      7,
                      24,
                      28,
                      27,
                      29,
                      25,
                      26,
                      28,
                      8,
                      25,
                      25,
                      17,
                      25,
                      17,
                      27,
                      25,
                      13,
                      25,
                      4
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 13743,
    "output_tokens": 71,
    "total_tokens": 13814,
    "provider_total_tokens": 13814,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13391,
    "cache_write_input_tokens": 351
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5495267789992795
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_j0yEHOqBFwMFvCRDpvnCrH",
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
        "inputTokens": 351,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13391,
    "cacheReadInputTokens": 13391,
    "cacheWriteInputTokenCount": 351,
    "cacheWriteInputTokens": 351,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 13814
  },
  "metrics": {
    "latencyMs": 1109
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_j0yEHOqBFwMFvCRDpvnCrH",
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
          "toolUseId": "tooluse_j0yEHOqBFwMFvCRDpvnCrH",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 1,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "التوضيحات الخاصة"
                  },
                  {
                    "line": 2,
                    "text": "إجراءات ضريبية | TPGPC1"
                  },
                  {
                    "line": 3,
                    "text": "يوليو 2026"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 3,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 14303,
    "output_tokens": 71,
    "total_tokens": 14374,
    "provider_total_tokens": 14374,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13742,
    "cache_write_input_tokens": 560
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3188445659998251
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 2
            },
            "name": "read_document",
            "toolUseId": "tooluse_oXlRmiHILmzMH7CNoAOvHK",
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
        "inputTokens": 560,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13742,
    "cacheReadInputTokens": 13742,
    "cacheWriteInputTokenCount": 560,
    "cacheWriteInputTokens": 560,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 14374
  },
  "metrics": {
    "latencyMs": 975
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 2
          },
          "name": "read_document",
          "toolUseId": "tooluse_oXlRmiHILmzMH7CNoAOvHK",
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
          "toolUseId": "tooluse_oXlRmiHILmzMH7CNoAOvHK",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 2,
                "total_lines": 26,
                "start_line": 1,
                "end_line": 26,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحتويات"
                  },
                  {
                    "line": 2,
                    "text": ".1قائمة المصطلحات 3 ......................................................................................................................"
                  },
                  {
                    "line": 3,
                    "text": "5 .................................................................................................................................    .2المقدّمة"
                  },
                  {
                    "line": 4,
                    "text": "2.1الهدف من هذا الدليل 5 ..............................................................................................................."
                  },
                  {
                    "line": 5,
                    "text": "2.2المراجع التشريعية 6 ................................................................................................................."
                  },
                  {
                    "line": 6,
                    "text": "6 ....................................................................................................................          2.3حالة الدليل"
                  },
                  {
                    "line": 7,
                    "text": ".3طبيعة التوضيحات 7 ......................................................................................................................"
                  },
                  {
                    "line": 8,
                    "text": "9 ..........................................................................................................................     .4معايير األهلية"
                  },
                  {
                    "line": 9,
                    "text": "4.1األشخاص المؤهلون 9 ................................................................................................................"
                  },
                  {
                    "line": 10,
                    "text": "11 ...............................................................................................................        4.2المسائل المؤهلة"
                  },
                  {
                    "line": 11,
                    "text": "4.3أسباب الرفض– طلبات التوضيح التي يتعين رفضها 11 ..........................................................................."
                  },
                  {
                    "line": 12,
                    "text": "ُمقدّم الطلب غير مؤهل لتقديم طلب التوضيح 11 .............................................................................             4.3.1"
                  },
                  {
                    "line": 13,
                    "text": "الحاالت التي تكون خارج نطاق عملية التوضيح 12 ......................................... ................................               4.3.2"
                  },
                  {
                    "line": 14,
                    "text": "عدم قيام ُمقدّم الطلب بالرد على طلب المعلومات اإلضافية 13 ..............................................................              4.3.3"
                  },
                  {
                    "line": 15,
                    "text": "4.4أسباب الرفض – طلبات التوضيح التي قد يتم رفضها 13 .........................................................................."
                  },
                  {
                    "line": 16,
                    "text": "طلبات التوضيح غير المكتملة أو غير الصحيحة 13 ........................................................................                 4.4.1"
                  },
                  {
                    "line": 17,
                    "text": "الحاالت التي ال تمثل مسألة ضريبية يحيط بها الشك 14 ....................................................................               4.4.2"
                  },
                  {
                    "line": 18,
                    "text": "حاالت التدقيق الضريبي والتقييم الضريبي 15 ...............................................................................             4.4.3"
                  },
                  {
                    "line": 19,
                    "text": "حاالت أخرى 15 ..............................................................................................................          4.4.4"
                  },
                  {
                    "line": 20,
                    "text": ".5عملية طلب التوضيح 17 ..................................................................................................................."
                  },
                  {
                    "line": 21,
                    "text": "5.1تقديم طلب توضيح 17 .............................................................................................................."
                  },
                  {
                    "line": 22,
                    "text": "استكمال نموذج طلب التوضيح 17 ...........................................................................................              5.1.1"
                  },
                  {
                    "line": 23,
                    "text": "رسوم طلب التوضيح 18 ......................................................................................................            5.1.2"
                  },
                  {
                    "line": 24,
                    "text": "تقديم طلب التوضيح 18 .......................................................................................................          5.1.3"
                  },
                  {
                    "line": 25,
                    "text": "سحب طلب التوضيح 18 ......................................................................................................             5.1.4"
                  },
                  {
                    "line": 26,
                    "text": "1                                                                                     التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 4,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 15704,
    "output_tokens": 71,
    "total_tokens": 15775,
    "provider_total_tokens": 15775,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14302,
    "cache_write_input_tokens": 1401
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4241978169993672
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 3
            },
            "name": "read_document",
            "toolUseId": "tooluse_GGfgWtpPXYLEiGPx1Lo30n",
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
        "inputTokens": 1401,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14302,
    "cacheReadInputTokens": 14302,
    "cacheWriteInputTokenCount": 1401,
    "cacheWriteInputTokens": 1401,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 15775
  },
  "metrics": {
    "latencyMs": 1003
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 3
          },
          "name": "read_document",
          "toolUseId": "tooluse_GGfgWtpPXYLEiGPx1Lo30n",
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
          "toolUseId": "tooluse_GGfgWtpPXYLEiGPx1Lo30n",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 3,
                "total_lines": 8,
                "start_line": 1,
                "end_line": 8,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "5.2التحقق من األهلية 18 .............................................................................................................."
                  },
                  {
                    "line": 2,
                    "text": "5.3إصدار التوضيحات 19 ..............................................................................................................."
                  },
                  {
                    "line": 3,
                    "text": ".6أمور أخرى متعلقة بالتوضيحات 20 ......................................................................................................"
                  },
                  {
                    "line": 4,
                    "text": "6.1ر ّد رسوم التوضيح 20 ..............................................................................................................."
                  },
                  {
                    "line": 5,
                    "text": "6.2عدم الموافقة على التوضيح الصادر 21 ............................................................................................."
                  },
                  {
                    "line": 6,
                    "text": "22 .......................................................................................................................    .7أخطاء شائعة"
                  },
                  {
                    "line": 7,
                    "text": ".8التحديثات والتعديالت 25 .................................................................................................................."
                  },
                  {
                    "line": 8,
                    "text": "2                                                                                    التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 5,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 16462,
    "output_tokens": 71,
    "total_tokens": 16533,
    "provider_total_tokens": 16533,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15703,
    "cache_write_input_tokens": 758
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3909513280013925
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 4
            },
            "name": "read_document",
            "toolUseId": "tooluse_ehsmhH7KUHi3Z2MCHMVW43",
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
        "inputTokens": 758,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15703,
    "cacheReadInputTokens": 15703,
    "cacheWriteInputTokenCount": 758,
    "cacheWriteInputTokens": 758,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 16533
  },
  "metrics": {
    "latencyMs": 977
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 4
          },
          "name": "read_document",
          "toolUseId": "tooluse_ehsmhH7KUHi3Z2MCHMVW43",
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
          "toolUseId": "tooluse_ehsmhH7KUHi3Z2MCHMVW43",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 4,
                "total_lines": 23,
                "start_line": 1,
                "end_line": 23,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".1قائمة المصطلحات"
                  },
                  {
                    "line": 2,
                    "text": "التدقيق الضريبي :إجراء تقوم به الهيئة لفحص السجالت التجارية أو أي معلومات أو بيانات أو سلع متعلقة بشخص للتحقق من"
                  },
                  {
                    "line": 3,
                    "text": "الوفاء بالتزاماته بموجب القانون الضريبي."
                  },
                  {
                    "line": 4,
                    "text": "التوضيح :مستند رسمي يصدر عن الهيئة ردا ً على طلب من شخص محدد بشأن المعاملة الضريبية لمعامالت محددة."
                  },
                  {
                    "line": 5,
                    "text": "الشخص :الشخص الطبيعي أو االعتباري."
                  },
                  {
                    "line": 6,
                    "text": "الضريبة :كل ضريبة ت ُفرض بموجب القانون الضريبي تناط إدارتها وتحصيلها وتنفيذها بالهيئة ،أي ضريبة الشركات والضريبة"
                  },
                  {
                    "line": 7,
                    "text": "االنتقائية وضريبة القيمة المضافة."
                  },
                  {
                    "line": 8,
                    "text": "الضريبة االنتقائية :ضريبة ت ُفرض بموجب المرسوم بقانون اتحادي رقم ( )7لسنة  2017في شأن الضريبة االنتقائية وتعديالته."
                  },
                  {
                    "line": 9,
                    "text": "الضريبة التكميلية :الضريبة التي ت ُفرض بموجب قرار مجلس الوزراء رقم ( )142لسنة .2024"
                  },
                  {
                    "line": 10,
                    "text": "القانون الضريبي :أي قانون اتحادي ت ُفرض بموجبه الضريبة."
                  },
                  {
                    "line": 11,
                    "text": "الكيان المبلغ المعين المحلي :يعني أيا ً مما يلي:"
                  },
                  {
                    "line": 12,
                    "text": "(أ) كيان عضو يقدم إقرار الضريبة التكميلية ويسدد الضريبة التكميلية نيابة عن جميع أعضاء مجموعة رئيسية محلية أو"
                  },
                  {
                    "line": 13,
                    "text": "مجموعة فرعية محلية مملوكة بنسبة أقلية أو كيان هجين عكسي."
                  },
                  {
                    "line": 14,
                    "text": "(ب) مشروع مشترك أو مشروع مشترك تابع يقدم إقرار الضريبة التكميلية ويسدد الضريبة التكميلية نيابة عن جميع أعضاء"
                  },
                  {
                    "line": 15,
                    "text": "مجموعة مشاريع مشتركة محلية."
                  },
                  {
                    "line": 16,
                    "text": "عرفة بموجب قانون ضريبة الشركات أو قانون ضريبة القيمة المضافة،"
                  },
                  {
                    "line": 17,
                    "text": "المجموعة الضريبية :المجموعة الضريبية كما هي ُم ّ"
                  },
                  {
                    "line": 18,
                    "text": "حسب ما يقضي السياق."
                  },
                  {
                    "line": 19,
                    "text": "المسجل :الخاضع للضريبة الذي تم إصدار رقم تسجيل ضريبي له."
                  },
                  {
                    "line": 20,
                    "text": "الممثل القانوني :الولي أو الوصي أو القيم بالنسبة لفاقدي األهلية وناقصيها أو أمين التفليسة المعين من قبل المحكمة بالنسبة"
                  },
                  {
                    "line": 21,
                    "text": "للشركة التي تكون في حالة إفالس ،أو أي شخص ت ّم تعيينه قانونا ً لتمثيل شخص آخر."
                  },
                  {
                    "line": 22,
                    "text": "الهيئة :الهيئة االتحادية للضرائب."
                  },
                  {
                    "line": 23,
                    "text": "3                                                                    التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 6,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 18148,
    "output_tokens": 71,
    "total_tokens": 18219,
    "provider_total_tokens": 18219,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16461,
    "cache_write_input_tokens": 1686
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.494509960999494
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 5
            },
            "name": "read_document",
            "toolUseId": "tooluse_AH3brNb7dBu8TSbkEbvc46",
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
        "inputTokens": 1686,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16461,
    "cacheReadInputTokens": 16461,
    "cacheWriteInputTokenCount": 1686,
    "cacheWriteInputTokens": 1686,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 18219
  },
  "metrics": {
    "latencyMs": 1125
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 5
          },
          "name": "read_document",
          "toolUseId": "tooluse_AH3brNb7dBu8TSbkEbvc46",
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
          "toolUseId": "tooluse_AH3brNb7dBu8TSbkEbvc46",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 5,
                "total_lines": 15,
                "start_line": 1,
                "end_line": 15,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الوكيل الضريبي :أي شخص مسجل لدى الهيئة يوكل عن شخص آخر لغايات تمثيله لدى الهيئة ومساعدته في القيام بالتزاماته"
                  },
                  {
                    "line": 2,
                    "text": "وممارسة حقوقه الضريبية المرتبطة."
                  },
                  {
                    "line": 3,
                    "text": "إمارات تاكس :النظام الضريبي األساسي للهيئة."
                  },
                  {
                    "line": 4,
                    "text": "دافع الضريبة :أي شخص ملزم بدفع الضريبة في الدولة بموجب القانون الضريبي سواء كان خاضعا ً للضريبة أو مستهلكا ً"
                  },
                  {
                    "line": 5,
                    "text": "نهائياً."
                  },
                  {
                    "line": 6,
                    "text": "خاص تقوم الهيئة بإصداره لكل شخص يتم تسجيله لغايات الضريبة."
                  },
                  {
                    "line": 7,
                    "text": "ّ   رقم التسجيل الضريبي :رقم"
                  },
                  {
                    "line": 8,
                    "text": "ضريبة الشركات :الضريبة التي ت ُفرض بموجب المرسوم بقانون اتحادي رقم ( )47لسنة  2022في شأن الضريبة على"
                  },
                  {
                    "line": 9,
                    "text": "الشركات واألعمال وتعديالته ،على األشخاص االعتباريين ودخل األعمال."
                  },
                  {
                    "line": 10,
                    "text": "ضريبة القيمة المضافة :ضريبة ت ُفرض بموجب المرسوم بقانون اتحادي رقم ( )8لسنة  2017في شأن ضريبة القيمة المضافة"
                  },
                  {
                    "line": 11,
                    "text": "وتعديالته."
                  },
                  {
                    "line": 12,
                    "text": "خاص."
                  },
                  {
                    "line": 13,
                    "text": "ّ   ُمقدّم الطلب :الشخص الذي يُقدّم طلب للحصول على توضيح"
                  },
                  {
                    "line": 14,
                    "text": "يوم عمل :أي يوم من أيام األسبوع ،باستثناء أيام عطلة نهاية األسبوع والعطالت الرسمية للحكومة االتحادية."
                  },
                  {
                    "line": 15,
                    "text": "4                                                                 التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 19360,
    "output_tokens": 71,
    "total_tokens": 19431,
    "provider_total_tokens": 19431,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18147,
    "cache_write_input_tokens": 1212
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3220406790005654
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 6
            },
            "name": "read_document",
            "toolUseId": "tooluse_LP8qphZoTr3MN1tFPWbL62",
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
        "inputTokens": 1212,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18147,
    "cacheReadInputTokens": 18147,
    "cacheWriteInputTokenCount": 1212,
    "cacheWriteInputTokens": 1212,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 19431
  },
  "metrics": {
    "latencyMs": 1034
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 6
          },
          "name": "read_document",
          "toolUseId": "tooluse_LP8qphZoTr3MN1tFPWbL62",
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
          "toolUseId": "tooluse_LP8qphZoTr3MN1tFPWbL62",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 6,
                "total_lines": 24,
                "start_line": 1,
                "end_line": 24,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".2المقدّمة"
                  },
                  {
                    "line": 2,
                    "text": "الهيئة هي الجهة الحكومية المسؤولة عن إدارة الضرائب االتحادية وتحصيلها وتنفيذها في دولة اإلمارات العربية المتحدة"
                  },
                  {
                    "line": 3,
                    "text": "(\"الدولة\")1."
                  },
                  {
                    "line": 4,
                    "text": "ت ُطبّق الضرائب االتحادية اآلتية في الدولة:"
                  },
                  {
                    "line": 5,
                    "text": "الضريبة االنتقائية – اعتبارا ً من  1أكتوبر .2017                •"
                  },
                  {
                    "line": 6,
                    "text": "ضريبة القيمة المضافة – اعتبارا ً من  1يناير .2018                  •"
                  },
                  {
                    "line": 7,
                    "text": "ضريبة الشركات – اعتبارا ً من  1يونيو .2023                    •"
                  },
                  {
                    "line": 8,
                    "text": "الضريبة التكميلية – اعتبارا ً من  1يناير .2025                •"
                  },
                  {
                    "line": 9,
                    "text": "تقوم الهيئة بنشر األدلة اإلرشادية والتوضيحات العا ّمة وغيرها من المعلومات األخرى لمساعدة دافعي الضريبة في فهم التزاماتهم"
                  },
                  {
                    "line": 10,
                    "text": "الضريبية ولدعم االمتثال الطوعي للقوانين الضريبية في الدولة .أما فيما يخص المسائل الضريبية األخرى التي يحيط بها الشك"
                  },
                  {
                    "line": 11,
                    "text": "والتي لم يت ّم تناولها في األدلة اإلرشادية أو التوضيحات العا ّمة أو غيرها من المنشورات التي تصدرها الهيئة ،يستطيع دافعو"
                  },
                  {
                    "line": 12,
                    "text": "الضريبة طلب إرشادات من الهيئة بشأن مسائل ضريبية محددة من خالل آلية التوضيحات الخاصة المتاحة عبر منصة إمارات"
                  },
                  {
                    "line": 13,
                    "text": "تاكس."
                  },
                  {
                    "line": 14,
                    "text": "الهدف من هذا الدليل               2.1"
                  },
                  {
                    "line": 15,
                    "text": "يهدف هذا الدليل إلى تقديم إرشادات حول ما يأتي:"
                  },
                  {
                    "line": 16,
                    "text": "طبيعة التوضيح.            •"
                  },
                  {
                    "line": 17,
                    "text": "َم ْن هو المؤهل لتقديم طلب توضيح.                •"
                  },
                  {
                    "line": 18,
                    "text": "المعلومات التي يجب تضمينها في طلب التوضيح.                     •"
                  },
                  {
                    "line": 19,
                    "text": "حاالت عدم إصدار توضيح أو رفض طلب توضيح.                          •"
                  },
                  {
                    "line": 20,
                    "text": "عملية إصدار التوضيح ،بما في ذلك المستندات الالزمة والرسوم ال ُمطبقة والحاالت التي يجوز فيها ر ّد الرسوم.                 •"
                  },
                  {
                    "line": 21,
                    "text": "لمزيد من التفاصيل حول عملية تقديم الطلب عبر منصة إمارات تاكس ،يرجى االطالع على بطاقة الخدمة ال ُمتاحة على الموقع"
                  },
                  {
                    "line": 22,
                    "text": "اإللكتروني للهيئة من خالل الرابطhttps://tax.gov.ae/AR/services/tax.clarifications.request.aspx :"
                  },
                  {
                    "line": 23,
                    "text": "1البند ( )1من المادة ( )4من قانون إنشاء الهيئة."
                  },
                  {
                    "line": 24,
                    "text": "5                                                                    التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 8,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 20993,
    "output_tokens": 71,
    "total_tokens": 21064,
    "provider_total_tokens": 21064,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19359,
    "cache_write_input_tokens": 1633
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4522445750008046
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 7
            },
            "name": "read_document",
            "toolUseId": "tooluse_XZNJDOVY27chej7BkrwP3U",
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
        "inputTokens": 1633,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19359,
    "cacheReadInputTokens": 19359,
    "cacheWriteInputTokenCount": 1633,
    "cacheWriteInputTokens": 1633,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 21064
  },
  "metrics": {
    "latencyMs": 1045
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 7
          },
          "name": "read_document",
          "toolUseId": "tooluse_XZNJDOVY27chej7BkrwP3U",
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
          "toolUseId": "tooluse_XZNJDOVY27chej7BkrwP3U",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 7,
                "total_lines": 23,
                "start_line": 1,
                "end_line": 23,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المراجع التشريعية          2.2"
                  },
                  {
                    "line": 2,
                    "text": "في هذا الدليل ،يُشار إلى التشريعات اآلتية كما يأتي:"
                  },
                  {
                    "line": 3,
                    "text": "المرسوم بقانون اتحادي رقم ( )13لسنة  2016بشأن إنشاء الهيئة االتحادية للضرائب ،وتعديالته ،يُشار إليه بعبارة (\"قانون          •"
                  },
                  {
                    "line": 4,
                    "text": "إنشاء الهيئة\")."
                  },
                  {
                    "line": 5,
                    "text": "المرسوم بقانون اتحادي رقم ( )28لسنة  2022في شأن اإلجراءات الضريبية ،وتعديالته ،يُشار إليه بعبارة (\"قانون                    •"
                  },
                  {
                    "line": 6,
                    "text": "اإلجراءات الضريبية\")."
                  },
                  {
                    "line": 7,
                    "text": "المرسوم بقانون اتحادي رقم ( )47لسنة  2022في شأن الضريبة على الشركات واألعمال ،وتعديالته ،يُشار إليه بعبارة                  •"
                  },
                  {
                    "line": 8,
                    "text": "(\"قانون ضريبة الشركات\")."
                  },
                  {
                    "line": 9,
                    "text": "قرار مجلس الوزراء رقم ( )65لسنة  2020بشأن رسوم الخدمات التي تقدمها الهيئة االتحادية للضرائب ،وتعديالته ،يُشار               •"
                  },
                  {
                    "line": 10,
                    "text": "إليه بعبارة (\"قرار مجلس الوزراء رقم ( )65لسنة .)\"2020"
                  },
                  {
                    "line": 11,
                    "text": "قرار مجلس الوزراء رقم ( )142لسنة  2024بشأن فرض الضريبة التكميلية على المؤسسات متع ّددة الجنسيات ،يُشار                      •"
                  },
                  {
                    "line": 12,
                    "text": "إليه بعبارة (\"قرار مجلس الوزراء رقم ( )142لسنة .)\"2024"
                  },
                  {
                    "line": 13,
                    "text": "حاالت وأحكام وشروط وقواعد وضوابط وإجراءات فرض الضريبة التكميلية على المؤسسات متع ّددة الجنسيات المرفقة                      •"
                  },
                  {
                    "line": 14,
                    "text": "بقرار مجلس الوزراء رقم ( )142لسنة  ،2024يُشار إليها بعبارة \"تشريع الح ّد األدنى للضريبة التكميلية المحلية المؤهلة\"."
                  },
                  {
                    "line": 15,
                    "text": "قرار الهيئة االتحادية للضرائب رقم ( )5لسنة  2021في شأن سياسة إصدار الهيئة للتوضيحات والتوجيهات ،وتعديالته،                  •"
                  },
                  {
                    "line": 16,
                    "text": "يُشار إليه بعبارة (\"قرار الهيئة رقم ( )5لسنة .)\"2021"
                  },
                  {
                    "line": 17,
                    "text": "قرار الهيئة االتحادية للضرائب رقم ( )5لسنة  2024في شأن ر ّد رسوم طلبات التوضيحات الخاصة ،يُشار إليه بعبارة                  •"
                  },
                  {
                    "line": 18,
                    "text": "(\"قرار الهيئة رقم ( )5لسنة .)\"2024"
                  },
                  {
                    "line": 19,
                    "text": "حالة الدليل        2.3"
                  },
                  {
                    "line": 20,
                    "text": "صا ً ملزما ً قانونا ً ،إنما يهدف للمساعدة في فهم متى يمكن ألي شخص التق ّدم بطلب توضيح .وال ينبغي"
                  },
                  {
                    "line": 21,
                    "text": "ال يعتبر هذا الدليل بمثابة ن ّ"
                  },
                  {
                    "line": 22,
                    "text": "تفسير المعلومات الواردة بهذا الدليل على أنها مشورة قانونية أو ضريبية .وال يُقصد من هذا الدليل أن يكون شامالً ،أو أن يقدم"
                  },
                  {
                    "line": 23,
                    "text": "6                                                                       التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 22782,
    "output_tokens": 71,
    "total_tokens": 22853,
    "provider_total_tokens": 22853,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20992,
    "cache_write_input_tokens": 1789
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.450103492999915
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 8
            },
            "name": "read_document",
            "toolUseId": "tooluse_6LAYXoHKKY2fIossyeBRxI",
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
        "inputTokens": 1789,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20992,
    "cacheReadInputTokens": 20992,
    "cacheWriteInputTokenCount": 1789,
    "cacheWriteInputTokens": 1789,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 22853
  },
  "metrics": {
    "latencyMs": 986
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 8
          },
          "name": "read_document",
          "toolUseId": "tooluse_6LAYXoHKKY2fIossyeBRxI",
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
          "toolUseId": "tooluse_6LAYXoHKKY2fIossyeBRxI",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 8,
                "total_lines": 27,
                "start_line": 1,
                "end_line": 27,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "إجابة ُمحدّدة لكل حالة .وقد ت ّم إعداد هذا الدليل بنا ًء على التشريعات بحالتها التي كانت عليها وقت نشر الدليل .ويجب النظر في"
                  },
                  {
                    "line": 2,
                    "text": "صة بكل شخص على حدة ."
                  },
                  {
                    "line": 3,
                    "text": "الظروف ال ُمحدّدة الخا ّ"
                  },
                  {
                    "line": 4,
                    "text": "ي تشريعات."
                  },
                  {
                    "line": 5,
                    "text": "ي شيء من شأنه أن يُعدّل ،أو يُقصد منه تعديل ،متطلبات أ ّ"
                  },
                  {
                    "line": 6,
                    "text": "ال يوجد في هذا المنشور أ ّ"
                  },
                  {
                    "line": 7,
                    "text": ".3طبيعة التوضيحات"
                  },
                  {
                    "line": 8,
                    "text": "صة التوضيحات الصادرة عن الهيئة في شكل مستند مختوم و ُموقع من قبل المدير العا ّم أو من ينوب"
                  },
                  {
                    "line": 9,
                    "text": "يُقصد بالتوضيحات الخا ّ"
                  },
                  {
                    "line": 10,
                    "text": "عنه أو من يفوضه ،في شأن مسائل فنية ضريبية محددة .وتصدر هذه المستندات لدافع ضريبة محدد بنا ًء على طلب التوضيح"
                  },
                  {
                    "line": 11,
                    "text": "الذي يقدمه على منصة إمارات تاكس والمستندات المرفقة في الطلب2."
                  },
                  {
                    "line": 12,
                    "text": "ت ُح ّدد التوضيحات التشريعات الضريبية ذات الصلة وتطبيقها على الحقائق األساسية المحددة التي يقدمها ُمقدّم الطلب .ويعتمد"
                  },
                  {
                    "line": 13,
                    "text": "ر ّد الهيئة فقط على المعلومات والمستندات التي يقدمها ُمقدّم الطلب .لن تقوم الهيئة بالتحقق من صحة الحقائق المحددة التي"
                  },
                  {
                    "line": 14,
                    "text": "يقدمها ُمقدّم الطلب ،ولكنها قد تطلب معلومات إضافية إذا لزم األمر."
                  },
                  {
                    "line": 15,
                    "text": "ينطبق التوضيح الذي تقدمه الهيئة فقط على ُمقدّم الطلب المحدد فيما يتعلق باألسئلة المحددة التي يت ّم طرحها بنا ًء على الحقائق"
                  },
                  {
                    "line": 16,
                    "text": "ال ُمقدّمة لنوع الضريبة ال ُمحدد المشار إليه .ال يجوز استخدام التوضيح من قبل أي شخص آخر غير ُمقدّم الطلب .تعتبر الهيئة"
                  },
                  {
                    "line": 17,
                    "text": "أنها ُملزمة إداريا ً باتباع الموقف المذكور في التوضيح إذا كانت الظروف الواقعية متطابقة جوهريا ً مع ما هو منصوص عليه"
                  },
                  {
                    "line": 18,
                    "text": "في طلب التوضيح."
                  },
                  {
                    "line": 19,
                    "text": "تبطل التوضيحات الصادرة من أساسها (أي يت ّم التعامل معها كما لو لم يت ّم إصدارها) في أي من الحاالت اآلتية:"
                  },
                  {
                    "line": 20,
                    "text": "إذا كانت أي حقائق مذكورة في طلب التوضيح (أو أي حقائق أخرى يت ّم تقديمها الحقا ً استجابةً لطلب الحصول على                      •"
                  },
                  {
                    "line": 21,
                    "text": "معلومات إضافية) مختلفة عن المعاملة التي ت ّم إجراؤها بالفعل،"
                  },
                  {
                    "line": 22,
                    "text": "أو إذا كان هناك احتيال أو تحريف أو عدم إفشاء لحقيقة جوهرية،             •"
                  },
                  {
                    "line": 23,
                    "text": "أو إذا لم يت ّم استيفاء أو تنفيذ أي شرط أو افتراض منصوص عليه من قبل الهيئة في التوضيح الصادر عنها.               •"
                  },
                  {
                    "line": 24,
                    "text": "عالوة على ذلك ،سيتوقف العمل بالتوضيح في حال ت ّم إلغاء أو تعديل أحكام التشريع الضريبي الذي بُني عليه ،أو ت ّم الحقا ً"
                  },
                  {
                    "line": 25,
                    "text": "إصدار توضيح عا ّم أو دليل إرشادي ،أو معلومات أخرى ،من قبل الهيئة حول ذات الموضوع بما يتضمن موقفا ً ُمع ّدالً بعد"
                  },
                  {
                    "line": 26,
                    "text": "2قرار الهيئة رقم ( )5لسنة .2021"
                  },
                  {
                    "line": 27,
                    "text": "7                                                                       التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 10,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 24845,
    "output_tokens": 71,
    "total_tokens": 24916,
    "provider_total_tokens": 24916,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22781,
    "cache_write_input_tokens": 2063
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4444241769997461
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 9
            },
            "name": "read_document",
            "toolUseId": "tooluse_dPgv5pZfivGpjVdwyXVY5t",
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
        "inputTokens": 2063,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22781,
    "cacheReadInputTokens": 22781,
    "cacheWriteInputTokenCount": 2063,
    "cacheWriteInputTokens": 2063,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 24916
  },
  "metrics": {
    "latencyMs": 1049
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 9
          },
          "name": "read_document",
          "toolUseId": "tooluse_dPgv5pZfivGpjVdwyXVY5t",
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
          "toolUseId": "tooluse_dPgv5pZfivGpjVdwyXVY5t",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 9,
                "total_lines": 7,
                "start_line": 1,
                "end_line": 7,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "صدور التوضيح .في مثل هذه الحاالت ،ال تكون الهيئة ُملزمة بإخطار ُمقدّم الطلب أو نشر إشعار بسحب أو تعديل التوضيح."
                  },
                  {
                    "line": 2,
                    "text": "وتقع على ُمق ّدم الطلب مسؤولية البقاء على اطالع دائم بالتغييرات في القوانين الضريبية واإلرشادات المنشورة على الموقع"
                  },
                  {
                    "line": 3,
                    "text": "اإللكتروني للهيئة."
                  },
                  {
                    "line": 4,
                    "text": "يجوز للهيئة سحب التوضيح .وفي مثل هذه الحالة ،يجوز ل ُمقدّم الطلب االعتماد على ما جاء في التوضيح الصادر حتى تاريخ"
                  },
                  {
                    "line": 5,
                    "text": "سريان السحب .إذا أصدرت الهيئة توضيحا ً الحقا ً لدافع الضريبة بشأن ذات الموضوع ،فإن التوضيح الالحق يحل محل التوضيح"
                  },
                  {
                    "line": 6,
                    "text": "السابق اعتبارا ً من التاريخ المحدد في التوضيح الجديد."
                  },
                  {
                    "line": 7,
                    "text": "8                                                                 التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 11,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 25788,
    "output_tokens": 71,
    "total_tokens": 25859,
    "provider_total_tokens": 25859,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 24844,
    "cache_write_input_tokens": 943
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4730389649994322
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 10
            },
            "name": "read_document",
            "toolUseId": "tooluse_JTDP7eDk3LiBtxcXTT0Fak",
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
        "inputTokens": 943,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 24844,
    "cacheReadInputTokens": 24844,
    "cacheWriteInputTokenCount": 943,
    "cacheWriteInputTokens": 943,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 25859
  },
  "metrics": {
    "latencyMs": 1072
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 10
          },
          "name": "read_document",
          "toolUseId": "tooluse_JTDP7eDk3LiBtxcXTT0Fak",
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
          "toolUseId": "tooluse_JTDP7eDk3LiBtxcXTT0Fak",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 10,
                "total_lines": 24,
                "start_line": 1,
                "end_line": 24,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".4معايير األهلية"
                  },
                  {
                    "line": 2,
                    "text": "هناك معياران من معايير األهلية تجب مراعاتهما ،أولهما ما إذا كان الشخص المعني مؤهالً لتقديم طلب توضيح ،وثانيهما ما"
                  },
                  {
                    "line": 3,
                    "text": "إذا كان الطلب المحدد مؤهالً للنظر فيه بموجب عملية التوضيح."
                  },
                  {
                    "line": 4,
                    "text": "األشخاص المؤهلون        4.1"
                  },
                  {
                    "line": 5,
                    "text": "يجوز للشخص الذي يسعى للحصول على توضيح بشأن مسألة ضريبية يحيط بها الشك أن يتقدم بطلب توضيح."
                  },
                  {
                    "line": 6,
                    "text": "في حالة المجموعة الضريبية ،يُسمح فقط للعضو الممثل لتلك المجموعة الضريبية بتقديم طلب التوضيح ،على أن يتم تقديم طلب"
                  },
                  {
                    "line": 7,
                    "text": "التوضيح من خالل حساب المجموعة الضريبية على إمارات تاكس وباستخدام رقم تسجيلها الضريبي ،أي أنه ال يُسمح بتقديم"
                  },
                  {
                    "line": 8,
                    "text": "طلب التوضيح من خالل حساب العضو الممثل على إمارات تاكس أو باستخدام رقم تسجيليه الضريبي أو حساب أو رقم التسجيل"
                  },
                  {
                    "line": 9,
                    "text": "الضريبي ألي عضو آخر من أعضاء المجموعة الضريبية."
                  },
                  {
                    "line": 10,
                    "text": "وتجدر اإلشارة إلى أنه هناك أنواعا ً مختلفة من المجموعات الضريبية ،على سبيل المثال المجموعات الضريبية لضريبة القيمة"
                  },
                  {
                    "line": 11,
                    "text": "المضافة والمجموعات الضريبية لضريبة الشركات .ال يجوز للعضو الممثل لمجموعة ضريبية لضريبة القيمة المضافة التق ّدم"
                  },
                  {
                    "line": 12,
                    "text": "بطلب توضيح لضريبة الشركات فيما يتعلق بعضو في المجموعة الضريبية لضريبة القيمة المضافة التي ينتمي إليها ،ما لم يكن"
                  },
                  {
                    "line": 13,
                    "text": "األشخاص جزءا ً من ذات المجموعة الضريبية لضريبة الشركات وكان الشخص هو أيضا ً الشركة األ ُ ّم لتلك المجموعة الضريبية."
                  },
                  {
                    "line": 14,
                    "text": "بالمثل ،ال يجوز للعضو الممثل لمجموعة ضريبية لضريبة الشركات التق ّدم بطلب توضيح لضريبة القيمة المضافة فيما يتعلق"
                  },
                  {
                    "line": 15,
                    "text": "بعضو في المجموعة الضريبية لضريبة الشركات التي ينتمي إليها ،ما لم يكن األشخاص جزءاً من ذات المجموعة الضريبية"
                  },
                  {
                    "line": 16,
                    "text": "لضريبة القيمة المضافة وكان ُمقدّم الطلب هو أيضا ً العضو الممثل لتلك المجموعة الضريبية."
                  },
                  {
                    "line": 17,
                    "text": "في حالة التوضيح المتعلق بالضريبة التكميلية ،إذا تم تعيين كيان مبلغ معين محلي ،يكون الكيان المبلغ المعين المحلي فقط هو"
                  },
                  {
                    "line": 18,
                    "text": "الذي يجوز له تقديم طلب توضيح نيابةً عن كيان أو منشأة دائمة في مجموعة المؤسسات متعددة الجنسيات التي يمثلها."
                  },
                  {
                    "line": 19,
                    "text": "الوكالء الضريبيون والممثلون القانونيون"
                  },
                  {
                    "line": 20,
                    "text": "يجوز للوكيل الضريبي أو الممثل القانوني للشخص (أو المجموعة الضريبية) التق ّدم بطلب نيابةً عن الشخص."
                  },
                  {
                    "line": 21,
                    "text": "تجدر اإلشارة إلى أنه يجوز تقديم طلب التوضيح نيابةً عن الشخص فقط من قبل وكيل ضريبي ُمسجل لدى الهيئة لنوع الضريبة"
                  },
                  {
                    "line": 22,
                    "text": "المحدد الذي يتعلق به الطلب .في هذه الحالة ،يجب ذكر اسم دافع الضريبة المعني في طلب التوضيح ،أي أنه يجب تقديم الطلب"
                  },
                  {
                    "line": 23,
                    "text": "باسم دافع الضريبة وباستخدام رقم تسجيله الضريبي ،بحسب الحال."
                  },
                  {
                    "line": 24,
                    "text": "9                                                                   التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 12,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 27871,
    "output_tokens": 71,
    "total_tokens": 27942,
    "provider_total_tokens": 27942,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25787,
    "cache_write_input_tokens": 2083
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5249695560014516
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 11
            },
            "name": "read_document",
            "toolUseId": "tooluse_8l7xGZV6hJaCRIlS2v4Ak3",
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
        "inputTokens": 2083,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25787,
    "cacheReadInputTokens": 25787,
    "cacheWriteInputTokenCount": 2083,
    "cacheWriteInputTokens": 2083,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 27942
  },
  "metrics": {
    "latencyMs": 1098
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 11
          },
          "name": "read_document",
          "toolUseId": "tooluse_8l7xGZV6hJaCRIlS2v4Ak3",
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
          "toolUseId": "tooluse_8l7xGZV6hJaCRIlS2v4Ak3",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 11,
                "total_lines": 28,
                "start_line": 1,
                "end_line": 28,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "لن يت ّم قبول طلبات التوضيح ال ُمقدّمة من قبل مستشاري الضرائب أو أي شخص آخر ليس وكيالً ضريبيا ً أو ممثالً قانونيا ً لدافع"
                  },
                  {
                    "line": 2,
                    "text": "الضريبة."
                  },
                  {
                    "line": 3,
                    "text": "الشؤون الضريبية لشخص آخر"
                  },
                  {
                    "line": 4,
                    "text": "صة ب ُمقدّم الطلب ،وليس الشؤون الضريبية ألي شخص"
                  },
                  {
                    "line": 5,
                    "text": "ستتناول التوضيحات فقط المسائل الضريبية التي يحيط بها الشك الخا ّ"
                  },
                  {
                    "line": 6,
                    "text": "آخر .على سبيل المثال ،ال يجوز لمستلم السلع أو متلقي الخدمات التق ّدم بطلب توضيح بشأن المعاملة الضريبية التي سيطبقها"
                  },
                  {
                    "line": 7,
                    "text": "خاص به إذا ت ّم استيفاء معايير األهلية."
                  },
                  {
                    "line": 8,
                    "text": "ّ   للمورد تقديم طلب توضيح"
                  },
                  {
                    "line": 9,
                    "text": "ّ     مورد السلع أو الخدمات .في هذه الحالة ،يجوز"
                  },
                  {
                    "line": 10,
                    "text": "ّ"
                  },
                  {
                    "line": 11,
                    "text": "في حاالت استثنائية ،يجوز ألكثر من شخص تقديم طلب توضيح مشترك ،على سبيل المثال إذا كانوا أطرافا ً في ذات المعاملة"
                  },
                  {
                    "line": 12,
                    "text": "وت ّم االتفاق فيما بينهم على المعلومات األساسية الواقعية .سيت ّم تقييم هذه الحاالت على أساس كل حالة على حدة لتحديد ما إذا"
                  },
                  {
                    "line": 13,
                    "text": "كان يجوز لألطراف أن يكونوا مق ّدمين مشتركين في ذات طلب التوضيح3."
                  },
                  {
                    "line": 14,
                    "text": "توضيحات ضريبة الشركات"
                  },
                  {
                    "line": 15,
                    "text": "بالنسبة لضريبة الشركات ،يجوز فقط لمقدمي الطلبات المسجلين لضريبة الشركات التقدم بطلب للحصول على توضيح ،ما لم"
                  },
                  {
                    "line": 16,
                    "text": "يكن طلب التوضيح متعلقا ً بالتسجيل ،أو مقدما ً من شخص ُمعفى وفقا ً لما هو محدد بموجب البند ( )1من المادة ( )4من قانون"
                  },
                  {
                    "line": 17,
                    "text": "ضريبة الشركات."
                  },
                  {
                    "line": 18,
                    "text": "توضيحات الضريبة التكميلية"
                  },
                  {
                    "line": 19,
                    "text": "يجوز فقط لمقدمي الطلبات المسجلين للضريبة التكميلية التقدم بطلب للحصول على توضيح بشأن الضريبة التكميلية ،ما لم يكن"
                  },
                  {
                    "line": 20,
                    "text": "طلب التوضيح متعلقا ً بالتسجيل ،أو مقدما ً من كيان مستثنى 4أو كيان استثماري موجود في الدولة5."
                  },
                  {
                    "line": 21,
                    "text": "ُ"
                  },
                  {
                    "line": 22,
                    "text": "توضيحات الضريبة االنتقائية وضريبة القيمة المضافة"
                  },
                  {
                    "line": 23,
                    "text": "يكون دافعو الضرائب مؤهلين للتقدم بطلب للحصول على هذه التوضيحات ،بغض النظر ع ّما إذا كان الشخص مسجالً لنوع"
                  },
                  {
                    "line": 24,
                    "text": "الضريبة المحدد أم ال ،شريطة أن تكون المسألة مؤهلةً كما هو موضح في القسم .4.2"
                  },
                  {
                    "line": 25,
                    "text": "3قرار الهيئة رقم ( )5لسنة .2021"
                  },
                  {
                    "line": 26,
                    "text": "4المادة ( )5-1من تشريع الح ّد األدنى للضريبة التكميلية المحلية المؤهلة."
                  },
                  {
                    "line": 27,
                    "text": "5المادة ( )3-2من تشريع الح ّد األدنى للضريبة التكميلية المحلية المؤهلة"
                  },
                  {
                    "line": 28,
                    "text": "10                                                                     التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 13,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 29749,
    "output_tokens": 71,
    "total_tokens": 29820,
    "provider_total_tokens": 29820,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27870,
    "cache_write_input_tokens": 1878
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4196451660009188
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 12
            },
            "name": "read_document",
            "toolUseId": "tooluse_gC3I02zy0voJuCyPFdBSSl",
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
        "inputTokens": 1878,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27870,
    "cacheReadInputTokens": 27870,
    "cacheWriteInputTokenCount": 1878,
    "cacheWriteInputTokens": 1878,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 29820
  },
  "metrics": {
    "latencyMs": 1005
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 12
          },
          "name": "read_document",
          "toolUseId": "tooluse_gC3I02zy0voJuCyPFdBSSl",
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
          "toolUseId": "tooluse_gC3I02zy0voJuCyPFdBSSl",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 12,
                "total_lines": 27,
                "start_line": 1,
                "end_line": 27,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المسائل المؤهلة             4.2"
                  },
                  {
                    "line": 2,
                    "text": "يجوز لألشخاص المؤهلين (كما هو موضح في القسم  )4.1التقدم بطلب توضيح فقط إذا كانت هناك مسألة /مسائل ضريبية"
                  },
                  {
                    "line": 3,
                    "text": "محددة يحيط بها الشك."
                  },
                  {
                    "line": 4,
                    "text": "المخول بالتوقيع عنه ،أو وكيله الضريبي ،أو ممثله القانوني) تقديم طلب توضيح فقط إذا ت ّم استيفاء"
                  },
                  {
                    "line": 5,
                    "text": "ّ     يجوز لدافع الضريبة (أو"
                  },
                  {
                    "line": 6,
                    "text": "المتطلبات اآلتية:"
                  },
                  {
                    "line": 7,
                    "text": "أن يتعلق الطلب بالضرائب االتحادية أو الغرامات اإلدارية ذات الصلة ،لكن ليس باإلعفاء منها.          •"
                  },
                  {
                    "line": 8,
                    "text": "أن يشير الطلب بوضوح إلى نوع الضريبة ذات الصلة التي يتعلق بها الطلب.              •"
                  },
                  {
                    "line": 9,
                    "text": "أن يتعلق الطلب بالتشريعات الضريبية كما تنطبق على الحقائق والظروف الخاصة بدافع الضريبة (أو في حاالت استثنائية،            •"
                  },
                  {
                    "line": 10,
                    "text": "بدافعي الضريبة) الذي يقدم الطلب ،أي أن التوضيح الصادر عن الهيئة ال يتعلق بطرف ثالث."
                  },
                  {
                    "line": 11,
                    "text": "أن يتضمن الطلب جميع المعلومات ذات الصلة التي تحتاج الهيئة إلى النظر فيها التخاذ قرار بشأن المعاملة الضريبية              •"
                  },
                  {
                    "line": 12,
                    "text": "الصحيحة لموضوع الطلب6."
                  },
                  {
                    "line": 13,
                    "text": "إذا لم يت ّم استيفاء جميع المتطلبات المذكورة أعاله ،يجوز للهيئة رفض طلب التوضيح."
                  },
                  {
                    "line": 14,
                    "text": "أسباب الرفض– طلبات التوضيح التي يتعين رفضها                   4.3"
                  },
                  {
                    "line": 15,
                    "text": "ستقوم الهيئة برفض طلب التوضيح في الحاالت اآلتية:"
                  },
                  {
                    "line": 16,
                    "text": "ُ 4.3.1مقدّم الطلب غير مؤهل لتقديم طلب التوضيح"
                  },
                  {
                    "line": 17,
                    "text": "سيتم رفض طلب التوضيح في حال ت ّم تقديمه من قبَل:"
                  },
                  {
                    "line": 18,
                    "text": "المخول بالتوقيع) ،ولكن لم يت ّم تقديم إثبات التخويل ذي الصلة."
                  },
                  {
                    "line": 19,
                    "text": "ّ     شخص يمثل ُمقدّم الطلب (على سبيل المثال،        •"
                  },
                  {
                    "line": 20,
                    "text": "وكيل ضريبي /ممثل قانوني ،ولكن الطلب ال يتضمن تفاصيل دافع الضريبة ،مثل اسم دافع الضريبة ورقم التسجيل الضريبي              •"
                  },
                  {
                    "line": 21,
                    "text": "المتعلق بنوع الضريبة التي يتم تقديم التوضيح بشأنها ،ما لم يكن دافع الضريبة غير مسجل لهذا النوع من الضريبة."
                  },
                  {
                    "line": 22,
                    "text": "وكيل ضريبي غير مسجل لدى الهيئة لنوع الضريبة التي يتعلق بها طلب التوضيح ،على سبيل المثال ،تقديم طلب توضيح                 •"
                  },
                  {
                    "line": 23,
                    "text": "لضريبة الشركات من قبل وكيل ضريبي مسجل فقط للضرائب غير المباشرة (أي الضريبة االنتقائية وضريبة القيمة"
                  },
                  {
                    "line": 24,
                    "text": "المضافة) .ومع ذلك ،يجوز للوكيل الضريبي المسجل لدى الهيئة لضريبة الشركات تقديم طلب توضيح بشأن الضريبة"
                  },
                  {
                    "line": 25,
                    "text": "التكميلية."
                  },
                  {
                    "line": 26,
                    "text": "6قرار الهيئة رقم ( )5لسنة .2021"
                  },
                  {
                    "line": 27,
                    "text": "11                                                                 التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 14,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 31685,
    "output_tokens": 71,
    "total_tokens": 31756,
    "provider_total_tokens": 31756,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 29748,
    "cache_write_input_tokens": 1936
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.421805227000732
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 13
            },
            "name": "read_document",
            "toolUseId": "tooluse_XyCsphxbK1Z8by3fo6lLG4",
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
        "inputTokens": 1936,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 29748,
    "cacheReadInputTokens": 29748,
    "cacheWriteInputTokenCount": 1936,
    "cacheWriteInputTokens": 1936,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 31756
  },
  "metrics": {
    "latencyMs": 994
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 13
          },
          "name": "read_document",
          "toolUseId": "tooluse_XyCsphxbK1Z8by3fo6lLG4",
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
          "toolUseId": "tooluse_XyCsphxbK1Z8by3fo6lLG4",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 13,
                "total_lines": 29,
                "start_line": 1,
                "end_line": 29,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "شخص غير مسجل لضريبة الشركات ،ما لم يكن طلب التوضيح يتعلق بالتسجيل ،أو يت ّم تقديمه من قبل شخص ُمعفى،                    •"
                  },
                  {
                    "line": 2,
                    "text": "على النحو المحدد بموجب البند ( )1من المادة ( )4من قانون ضريبة الشركات."
                  },
                  {
                    "line": 3,
                    "text": "شخص طبيعي ،في حين ّ"
                  },
                  {
                    "line": 4,
                    "text": "أن طلب التوضيح يتعلق بشخص اعتباري.                                   •"
                  },
                  {
                    "line": 5,
                    "text": "عضو في المجموعة الضريبية ذات الصلة ،بخالف العضو الممثل /الشركة األ ُ ّم لتلك المجموعة الضريبية ،من خالل حساب            •"
                  },
                  {
                    "line": 6,
                    "text": "صين بالمجموعة الضريبية."
                  },
                  {
                    "line": 7,
                    "text": "إمارات تاكس وباستخدام رقم التسجيل الضريبي الخا ّ"
                  },
                  {
                    "line": 8,
                    "text": "كيان يكون عضوا ً في مجموعة مؤسسات متعددة الجنسيات في حال تعيين كيان مبلغ معين محلي (بدالً من قيام الكيان                •"
                  },
                  {
                    "line": 9,
                    "text": "المبلغ المعين المحلي باستخدام حساب إمارات تاكس ورقم التسجيل الضريبي الخاص بالضريبة التكميلية للركيزة الثانية"
                  },
                  {
                    "line": 10,
                    "text": "على مستوى المجموعة المخصص للكيان المبلغ المعين المحلي)."
                  },
                  {
                    "line": 11,
                    "text": "مستشار ضريبي أو أي شخص آخر نيابةً عن دافع الضريبة ،إذا كان ذلك الشخص غير مسجل لدى الهيئة كوكيل ضريبي                    •"
                  },
                  {
                    "line": 12,
                    "text": "أو في حال لم يكن معينا ً كممثل قانوني لدافع الضريبة."
                  },
                  {
                    "line": 13,
                    "text": "يجب على ُمقدّم الطلب تقديم طلب التوضيح باستخدام حسابه الشخصي على منصة إمارات تاكس (أو من خالل وكيل ضريبي)."
                  },
                  {
                    "line": 14,
                    "text": "في حالة المجموعة الضريبية ،يجب على العضو الممثل /الشركة األم لتلك المجموعة الضريبية تقديم طلب التوضيح باستخدام"
                  },
                  {
                    "line": 15,
                    "text": "حساب إمارات تاكس ورقم التسجيل الضريبي الخاص بالمجموعة الضريبية .وفي حالة توضيحات الضريبة التكميلية ،إذا تم"
                  },
                  {
                    "line": 16,
                    "text": "تعيين كيان مبلغ معين محلي ،يجب تقديم طلب التوضيح من خالل حساب إمارات تاكس ورقم التسجيل الضريبي الخاص"
                  },
                  {
                    "line": 17,
                    "text": "بالضريبة التكميلية للركيزة الثانية على مستوى المجموعة والذي تم إصداره للكيان المبلغ المعين المحلي) .إذا كان ُمقدّم الطلب"
                  },
                  {
                    "line": 18,
                    "text": "مسجالً لنوع الضريبة ذي الصلة ولم يقدم طلب التوضيح عبر حسابه الشخصي على منصة إمارات تاكس ،سيت ّم رفض الطلب."
                  },
                  {
                    "line": 19,
                    "text": "4.3.2الحاالت التي تكون خارج نطاق عملية التوضيح"
                  },
                  {
                    "line": 20,
                    "text": "تقوم الهيئة برفض طلبات التوضيح ال ُمقدّمة فيما يتعلق بالموضوعات اآلتية ،حيث أنها تقع خارج نطاق عملية التوضيح:"
                  },
                  {
                    "line": 21,
                    "text": "االستثناءات اإلدارية.   •"
                  },
                  {
                    "line": 22,
                    "text": "الغرامات اإلدارية – طلبات تقسيط الغرامات اإلدارية واإلعفاء منها.      •"
                  },
                  {
                    "line": 23,
                    "text": "اتفاقيات التسعير المسبقة – تقوم الهيئة حاليا ً بقبول طلبات اتفاقيات التسعير المسبقة األحادية بشأن المعامالت بين أطراف   •"
                  },
                  {
                    "line": 24,
                    "text": "ذوي عالقة التي تتم محليا ً فقط .وستقوم الهيئة باإلعالن عن تاريخ البدء بقبول الطلبات المتعلقة باألنواع األخرى من"
                  },
                  {
                    "line": 25,
                    "text": "اتفاقيات التسعير المسبقة في الموعد المناسب"
                  },
                  {
                    "line": 26,
                    "text": "تجزئة ضريبة المدخالت – طلب استخدام آلية تجزئة خاصة و/أو نسبة استرداد ُمح ّددة.          •"
                  },
                  {
                    "line": 27,
                    "text": "شهادة نشاط تجاري.      •"
                  },
                  {
                    "line": 28,
                    "text": "مسائل /استفسارات متعلقة بنظام تكنولوجيا المعلومات.      •"
                  },
                  {
                    "line": 29,
                    "text": "12                                                                    التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 15,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 33880,
    "output_tokens": 71,
    "total_tokens": 33951,
    "provider_total_tokens": 33951,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31684,
    "cache_write_input_tokens": 2195
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.563743789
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 14
            },
            "name": "read_document",
            "toolUseId": "tooluse_Rz3ajsHU7iAjtbv9p4Keyv",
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
        "inputTokens": 2195,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31684,
    "cacheReadInputTokens": 31684,
    "cacheWriteInputTokenCount": 2195,
    "cacheWriteInputTokens": 2195,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 33951
  },
  "metrics": {
    "latencyMs": 1138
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 14
          },
          "name": "read_document",
          "toolUseId": "tooluse_Rz3ajsHU7iAjtbv9p4Keyv",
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
          "toolUseId": "tooluse_Rz3ajsHU7iAjtbv9p4Keyv",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 14,
                "total_lines": 25,
                "start_line": 1,
                "end_line": 25,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الح ّد األدنى للضريبة التكميلية المحلية المؤهلة – ما لم يكن طلب التوضيح يتعلق باستفسار حول التسجيل .سيتم اإلعالن         •"
                  },
                  {
                    "line": 2,
                    "text": "عن تاريخ طلبات التوضيح المتعلقة بكافة جوانب تشريع الح ّد األدنى للضريبة التكميلية المحلية المؤهلة في الربع الرابع"
                  },
                  {
                    "line": 3,
                    "text": "من سنة .2026"
                  },
                  {
                    "line": 4,
                    "text": "إعادة النظر.     •"
                  },
                  {
                    "line": 5,
                    "text": "مراجعة التقييم الضريبي.      •"
                  },
                  {
                    "line": 6,
                    "text": "إصدار شهادة الموطن الضريبي ،ما لم يكن الطلب يتعلق بما إذا كان الشخص مؤهالً للتقدم بطلب للحصول على شهادة                  •"
                  },
                  {
                    "line": 7,
                    "text": "موطن ضريبي."
                  },
                  {
                    "line": 8,
                    "text": "تقع العديد من الحاالت المذكورة أعاله خارج نطاق خدمة التوضيحات ،نظرا ً لتوفر خدمة بديلة لكل نوع من هذه الطلبات على"
                  },
                  {
                    "line": 9,
                    "text": "وجه التحديد .ويمكن الوصول إلى هذه الخدمات عبر موقع الهيئة اإللكتروني على العنوان اآلتي:"
                  },
                  {
                    "line": 10,
                    "text": "https://tax.gov.ae//ar/services.aspx?type=3&typename=customr.service"
                  },
                  {
                    "line": 11,
                    "text": "4.3.3عدم قيام ُمقدّم الطلب بالرد على طلب المعلومات اإلضافية"
                  },
                  {
                    "line": 12,
                    "text": "ستقوم الهيئة برفض طلب التوضيح في حال كانت الهيئة قد طلبت معلومات أو مستندات إضافية من ُمقدّم الطلب ،ولم يقم ُمقدّم"
                  },
                  {
                    "line": 13,
                    "text": "الطلب بتقديم المعلومات أو المستندات المطلوبة خالل ( )40يوم عمل من تاريخ إرسال طلب المعلومات اإلضافية إليه."
                  },
                  {
                    "line": 14,
                    "text": "أسباب الرفض – طلبات التوضيح التي قد يتم رفضها                4.4"
                  },
                  {
                    "line": 15,
                    "text": "يجوز للهيئة رفض طلب التوضيح في الحاالت اآلتية:"
                  },
                  {
                    "line": 16,
                    "text": "4.4.1طلبات التوضيح غير المكتملة أو غير الصحيحة"
                  },
                  {
                    "line": 17,
                    "text": "يجوز للهيئة إ ّما طلب معلومات إضافية أو رفض طلب التوضيح إذا لم يت ّم استكمال الطلب (على سبيل المثال ،الطلب ال ُمقدّم"
                  },
                  {
                    "line": 18,
                    "text": "عبر منصة إمارات تاكس) بشكل صحيح ،أو كان الطلب غير مكتمل .ويشمل ذلك ،على سبيل المثال ،الحاالت اآلتية:"
                  },
                  {
                    "line": 19,
                    "text": "لم يت ّم تقديم جميع المعلومات ذات الصلة المتعلقة بالمسألة الضريبية المحددة.    •"
                  },
                  {
                    "line": 20,
                    "text": "لم يت ّم تقديم تحليل فني ضريبي كاف  -يجب تقديم تحليل واضح فيما يتعلق بالمسألة الضريبية المحددة ،ويشمل ذلك اإلشارات       •"
                  },
                  {
                    "line": 21,
                    "text": "إلى النصوص القانونية واإلرشادات ذات الصلة بتقييم المعاملة الضريبية للمسألة ،وكذلك المشورة الضريبية التي ت ّم"
                  },
                  {
                    "line": 22,
                    "text": "الحصول عليها من وكالء ضريبيين /مستشارين ضريبيين."
                  },
                  {
                    "line": 23,
                    "text": "لم يت ّم تقديم تحليل فني ضريبي بديل  -قد يشير عدم وجود تحليل بديل إلى عدم وجود مسألة حقيقية يحيط بها الشك وأن            •"
                  },
                  {
                    "line": 24,
                    "text": "ُمقدّم الطلب يسعى فقط إلى تأكيد موقفه الضريبي."
                  },
                  {
                    "line": 25,
                    "text": "13                                                                   التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 16,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 35815,
    "output_tokens": 71,
    "total_tokens": 35886,
    "provider_total_tokens": 35886,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 33879,
    "cache_write_input_tokens": 1935
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6029991390005307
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 15
            },
            "name": "read_document",
            "toolUseId": "tooluse_dii9uSHtIl2GLPDUpL2RZC",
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
        "inputTokens": 1935,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 33879,
    "cacheReadInputTokens": 33879,
    "cacheWriteInputTokenCount": 1935,
    "cacheWriteInputTokens": 1935,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 35886
  },
  "metrics": {
    "latencyMs": 1140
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 15
          },
          "name": "read_document",
          "toolUseId": "tooluse_dii9uSHtIl2GLPDUpL2RZC",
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
          "toolUseId": "tooluse_dii9uSHtIl2GLPDUpL2RZC",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 15,
                "total_lines": 26,
                "start_line": 1,
                "end_line": 26,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "لم يت ّم تقديم المستندات الداعمة ذات الصلة – يتعين تقديم دليل ثبوتي لدعم المعلومات ال ُمقدّمة والتحليل الفني الضريبي،           •"
                  },
                  {
                    "line": 2,
                    "text": "على سبيل المثال ،عينة من الفواتير والعقود وإيصاالت الدفع والمشورة الضريبية المستلمة ،وغير ذلك."
                  },
                  {
                    "line": 3,
                    "text": "بعض الحقول في نموذج طلب التوضيح غير مكتملة  -ال يكفي مجرد اإلشارة إلى خطاب مرفق ،أو ذكر أن السؤال ال                            •"
                  },
                  {
                    "line": 4,
                    "text": "ينطبق ،أو تكرار ذات الردود في خانات مختلفة .تجب تعبئة جميع الخانات بتفاصيل ذات صلة مناسبة وكافية لتمكين الهيئة"
                  },
                  {
                    "line": 5,
                    "text": "من معالجة المسألة الضريبية التي يحيط بها الشك."
                  },
                  {
                    "line": 6,
                    "text": "وجود تناقض بين المعلومات ال ُمقدّمة في طلب التوضيح على منصة إمارات تاكس والمستند المرفق .يجب أن تكون                            •"
                  },
                  {
                    "line": 7,
                    "text": "المعلومات الواردة في نموذج الطلب متوافقة مع المستندات الداعمة التي يت ّم تحميلها."
                  },
                  {
                    "line": 8,
                    "text": "ال يتعلق طلب التوضيح بنوع /أنواع الضرائب الصحيحة.                 •"
                  },
                  {
                    "line": 9,
                    "text": "4.4.2الحاالت التي ال تمثل مسألة ضريبية يحيط بها الشك"
                  },
                  {
                    "line": 10,
                    "text": "يتعين على دافعي الضريبة النظر في اإلرشادات ذات الصلة التي أصدرتها الهيئة بالفعل قبل التق ّدم بطلب توضيح .يجوز للهيئة"
                  },
                  {
                    "line": 11,
                    "text": "رفض طلب التوضيح إذا كان قد سبق لها توضيح المسألة الضريبية المحددة ،على سبيل المثال:"
                  },
                  {
                    "line": 12,
                    "text": "المسألة الضريبية المحددة التي يطلب ُمقدّم الطلب توضيحا ً بشأنها تم تناولها في دليل إرشادي أو توضيح عا ّم أو معلومات             •"
                  },
                  {
                    "line": 13,
                    "text": "أخرى تم نشرها من قبل الهيئة."
                  },
                  {
                    "line": 14,
                    "text": "ت ّم إصدار توضيح بشأن ذات المسألة الضريبية ال ُمحددة مسبقا ً ل ُمقدّم الطلب ذاته.       •"
                  },
                  {
                    "line": 15,
                    "text": "باإلضافة إلى ذلك ،يجوز للهيئة رفض طلبات التوضيح في حال عدم تحديد مسألة ضريبية يحيط بها الشك وكان ُمقدّم الطلب"
                  },
                  {
                    "line": 16,
                    "text": "يسعى فقط إلى تأكيد موقفه أو حالته ألغراض الضريبة .ويشمل ذلك ما يأتي:"
                  },
                  {
                    "line": 17,
                    "text": "التأكيد على أن ُمقدّم الطلب يستوفي جميع أو أيا ً من شروط الشخص المؤهل القائم في المنطقة الحرة 7،بما في ذلك ما إذا               -"
                  },
                  {
                    "line": 18,
                    "text": "كان مقدم الطلب كائنا ً في منطقة حرة أو منطقة محددة ألغراض ضريبة الشركات ،ويمارس نشاطا ً مؤهالً ويحافظ على"
                  },
                  {
                    "line": 19,
                    "text": "وجود واقعي وكاف أو التأكيد على الوقائع التي يمكن إثباتها فقط خالل تدقيق ضريبي."
                  },
                  {
                    "line": 20,
                    "text": "التأكيد على أن ُمقدّم الطلب هو جهة حكومية أو جهة خيرية ألغراض ضريبة القيمة المضافة ،أو جهة تابعة للحكومة أو                     -"
                  },
                  {
                    "line": 21,
                    "text": "جهة نفع عا ّم مؤهلة ألغراض ضريبة الشركات."
                  },
                  {
                    "line": 22,
                    "text": "التأكيد على أن ُمقدّم الطلب لديه أعمال استخراجية أو أعمال موارد طبيعية غير استخراجية .حيث يتعين على الشخص                       -"
                  },
                  {
                    "line": 23,
                    "text": "الذي يطالب بهذه الحالة أن يقدم إخطارا ً إلى وزارة المالية8."
                  },
                  {
                    "line": 24,
                    "text": "7المادة ( )18من قانون ضريبة الشركات."
                  },
                  {
                    "line": 25,
                    "text": "8المادتان ( )7و( )8من قانون ضريبة الشركات."
                  },
                  {
                    "line": 26,
                    "text": "14                                                                      التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 17,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 37945,
    "output_tokens": 71,
    "total_tokens": 38016,
    "provider_total_tokens": 38016,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 35814,
    "cache_write_input_tokens": 2130
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5711040149999462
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 16
            },
            "name": "read_document",
            "toolUseId": "tooluse_oUQwygNQlqR3gp5VMEWt8X",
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
        "inputTokens": 2130,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 35814,
    "cacheReadInputTokens": 35814,
    "cacheWriteInputTokenCount": 2130,
    "cacheWriteInputTokens": 2130,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 38016
  },
  "metrics": {
    "latencyMs": 1144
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 16
          },
          "name": "read_document",
          "toolUseId": "tooluse_oUQwygNQlqR3gp5VMEWt8X",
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
          "toolUseId": "tooluse_oUQwygNQlqR3gp5VMEWt8X",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 16,
                "total_lines": 28,
                "start_line": 1,
                "end_line": 28,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "التأكيد على أن ُمقدّم الطلب هو شخص ُمعفى بموجب الفقرات (و) أو (ز) أو (ح) أو (ط) من المادة ( )4من قانون ضريبة             -"
                  },
                  {
                    "line": 2,
                    "text": "الشركات .حيث يتعين على هؤالء األشخاص تقديم طلب إلى الهيئة."
                  },
                  {
                    "line": 3,
                    "text": "التأكيد على أن ُمقدّم الطلب مؤهل لتشكيل /تعديل /مغادرة مجموعة ضريبية ،أو يحق له تغيير فترته الضريبية أو تعديل            -"
                  },
                  {
                    "line": 4,
                    "text": "صة به .حيث يتعين على هؤالء األشخاص تقديم طلب إلى الهيئة."
                  },
                  {
                    "line": 5,
                    "text": "بيانات التسجيل الضريبي الخا ّ"
                  },
                  {
                    "line": 6,
                    "text": "4.4.3حاالت التدقيق الضريبي والتقييم الضريبي"
                  },
                  {
                    "line": 7,
                    "text": "يجوز للهيئة رفض طلبات التوضيح في أي من الحاالت اآلتية:"
                  },
                  {
                    "line": 8,
                    "text": "في حال ت ّم إصدار تقييم ضريبي بشأن ذات المسألة الضريبية المحددة مسبقا ً ل ُمقدّم الطلب ذاته.   •"
                  },
                  {
                    "line": 9,
                    "text": "في حال كان ُمقدّم الطلب يخضع لتدقيق أو تقييم أو تفتيش ضريبي من قبل الهيئة ،وكان موضوع طلب التوضيح يتعلق                  •"
                  },
                  {
                    "line": 10,
                    "text": "بالمسألة الخاضعة للتدقيق أو التقييم أو التفتيش الضريبي."
                  },
                  {
                    "line": 11,
                    "text": "4.4.4حاالت أخرى"
                  },
                  {
                    "line": 12,
                    "text": "باإلضافة إلى ما سبق ،يجوز للهيئة أيضا ً رفض طلبات التوضيح في الحاالت اآلتية:"
                  },
                  {
                    "line": 13,
                    "text": "في حال كان طلب التوضيح يستند إلى سيناريو افتراضي لم يت ّم النظر فيه بجدية من قبل ُمقدّم الطلب .وتجدر اإلشارة إلى         •"
                  },
                  {
                    "line": 14,
                    "text": "أن خدمة التوضيح ليست خدمة استشارية ،وبشكل عا ّمّ ،"
                  },
                  {
                    "line": 15,
                    "text": "فإن الهيئة لن تقوم بدراسة سيناريوهات افتراضية."
                  },
                  {
                    "line": 16,
                    "text": "في حال كان ُمقدّم الطلب يسعى للحصول على مشورة ضريبية من الهيئة .على سبيل المثال ،ال يمكن للهيئة تقديم مشورة              •"
                  },
                  {
                    "line": 17,
                    "text": "ل ُمقدّم الطلب بشأن الخطوات التي يجب اتباعها حتى يكون شخصا ً مؤهالً قائما ً في المنطقة الحرة."
                  },
                  {
                    "line": 18,
                    "text": "في حال كان ُمقدّم الطلب يطلب من الهيئة تأكيد مسألة واقعية ال يمكن إثباتها ّإال أثناء القيام بتدقيق ضريبي .على سبيل       •"
                  },
                  {
                    "line": 19,
                    "text": "المثال ،ال يمكن للهيئة تأكيد أن ُمقدّم الطلب يحافظ على وجود واقعي وكاف."
                  },
                  {
                    "line": 20,
                    "text": "في حال كان ُمقدّم الطلب يطلب من الهيئة تأكيداً على أن معاملة أو ترتيبا ً بين أطراف مرتبطة يستوفي معيار السعر المحايد     •"
                  },
                  {
                    "line": 21,
                    "text": "أو ت ّم إجراؤه بالقيمة السوقية .على سبيل المثال ،ال يمكن للهيئة تأكيد أن سعر الفائدة على قرض تم بين أعضاء المجموعة"
                  },
                  {
                    "line": 22,
                    "text": "يستوفي معيار السعر المحايد ،إذ ال يمكن تأكيد ذلك ّإال من خالل إبرام اتفاقية تسعير مسبقة."
                  },
                  {
                    "line": 23,
                    "text": "في حال كان طلب التوضيح يتعلق بأكثر من ضريبة واحدة ،لكنه ال يتعلق بذات المسألة الضريبية المحددة .فإنه يجوز،               •"
                  },
                  {
                    "line": 24,
                    "text": "على سبيل المثال ،لمسجل أن يتقدم بطلب توضيح واحد لتغطية معاملة كل من ضريبة القيمة المضافة وضريبة الشركات"
                  },
                  {
                    "line": 25,
                    "text": "لذات عملية إعادة هيكلة المجموعة .ومع ذلك ،إذا كان الطلب يتناول مسائل مختلفة ،مثل معاملة ضريبة القيمة المضافة"
                  },
                  {
                    "line": 26,
                    "text": "لمزايا الموظفين ،وما إذا كانت أنشطة التوزيع تشكل أنشطة مؤهلة من منظور ضريبة الشركات ،فسيحتاج دافع الضريبة"
                  },
                  {
                    "line": 27,
                    "text": "إلى تقديم طلبي توضيح منفصلين."
                  },
                  {
                    "line": 28,
                    "text": "15                                                                     التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 18,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 40223,
    "output_tokens": 71,
    "total_tokens": 40294,
    "provider_total_tokens": 40294,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 37944,
    "cache_write_input_tokens": 2278
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.732359228999485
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 17
            },
            "name": "read_document",
            "toolUseId": "tooluse_62UCIpH7mFF3lD30pzbyfH",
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
        "inputTokens": 2278,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 37944,
    "cacheReadInputTokens": 37944,
    "cacheWriteInputTokenCount": 2278,
    "cacheWriteInputTokens": 2278,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 40294
  },
  "metrics": {
    "latencyMs": 1302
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 17
          },
          "name": "read_document",
          "toolUseId": "tooluse_62UCIpH7mFF3lD30pzbyfH",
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
          "toolUseId": "tooluse_62UCIpH7mFF3lD30pzbyfH",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 17,
                "total_lines": 8,
                "start_line": 1,
                "end_line": 8,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "في حال كان طلب التوضيح يتعلق بعملية إدارية ،على سبيل المثال ،عملية تعديل بيانات التسجيل الضريبي ل ُمقدّم الطلب،        •"
                  },
                  {
                    "line": 2,
                    "text": "أو كيفية إجراء اختيارات معينة ،أو كيفية التقدم بطلب للحصول على شهادة موطن ضريبي ،أو كيفية التقدم بطلب لإلعفاء"
                  },
                  {
                    "line": 3,
                    "text": "من الغرامات اإلدارية."
                  },
                  {
                    "line": 4,
                    "text": "في حال كان طلب التوضيح يتناول مسائل قد يكون لدى الهيئة شك بأنها قد ت ُش ّكل تخطيطا ً ضريبيا ً أو تجنبا ً ضريبيا ً أو   •"
                  },
                  {
                    "line": 5,
                    "text": "تهربا ً ضريبيا ً ،بما في ذلك تطبيق المادة ( )50من قانون ضريبة الشركات فيما يتعلق بالقواعد العا ّمة لمكافحة إساءة"
                  },
                  {
                    "line": 6,
                    "text": "االستخدام أو األحكام المماثلة بموجب اتفاقيات تجنب االزدواج الضريبي."
                  },
                  {
                    "line": 7,
                    "text": "في حالة الرفض ،لن يت ّم ر ّد رسوم طلب التوضيح ،ما لم تنطبق إحدى االستثناءات المنصوص عليها في القسم .6.1"
                  },
                  {
                    "line": 8,
                    "text": "16                                                                    التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 19,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 41263,
    "output_tokens": 71,
    "total_tokens": 41334,
    "provider_total_tokens": 41334,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 40222,
    "cache_write_input_tokens": 1040
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.474767645000611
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 18
            },
            "name": "read_document",
            "toolUseId": "tooluse_H3jYI4oXrbQ7bEauR8hgnM",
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
        "inputTokens": 1040,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 40222,
    "cacheReadInputTokens": 40222,
    "cacheWriteInputTokenCount": 1040,
    "cacheWriteInputTokens": 1040,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 41334
  },
  "metrics": {
    "latencyMs": 1029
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 18
          },
          "name": "read_document",
          "toolUseId": "tooluse_H3jYI4oXrbQ7bEauR8hgnM",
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
          "toolUseId": "tooluse_H3jYI4oXrbQ7bEauR8hgnM",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 18,
                "total_lines": 25,
                "start_line": 1,
                "end_line": 25,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".5عملية طلب التوضيح"
                  },
                  {
                    "line": 2,
                    "text": "يت ّم قبول طلبات التوضيح فقط من خالل منصة إمارات تاكس .ولتقديم الطلب ،يجب أن يكون لدى ُمقدّم الطلب حساب مستخدم."
                  },
                  {
                    "line": 3,
                    "text": "لمزيد من المعلومات حول عملية إنشاء حساب مستخدم ،يرجى الرجوع إلى دليل المستخدم \"التسجيل كمستخدم إلكتروني\""
                  },
                  {
                    "line": 4,
                    "text": "خاص بمنصة إمارات تاكس وال ُمتاح على موقع الهيئة اإللكتروني."
                  },
                  {
                    "line": 5,
                    "text": "ّ   ال"
                  },
                  {
                    "line": 6,
                    "text": "تقديم طلب توضيح         5.1"
                  },
                  {
                    "line": 7,
                    "text": "يمكن ل ُمقدّم الطلب أن يطلب توضيحا ً باللغة اإلنجليزية أو باللغة العربية .يت ّم إصدار التوضيحات بذات اللغة التي يت ّم تقديم طلب"
                  },
                  {
                    "line": 8,
                    "text": "التوضيح بها ،أي أنّه إذا ت ّم تقديم الطلب باللغة العربية ،فسيت ّم إصدار التوضيح باللغة العربية .لذلك ،من المهم أن يقرر ُمقدّم"
                  },
                  {
                    "line": 9,
                    "text": "الطلب ما إذا كان يفضل إصدار التوضيح باللغة العربية أو باللغة اإلنجليزية قبل بدء عملية طلب التوضيح."
                  },
                  {
                    "line": 10,
                    "text": "5.1.1استكمال نموذج طلب التوضيح"
                  },
                  {
                    "line": 11,
                    "text": "لتقديم طلب توضيح ،يجب على ُمقدّم الطلب اختيار خانة \"طلب توضيح ضريبي\" على موقع الهيئة اإللكتروني عبر الرابط"
                  },
                  {
                    "line": 12,
                    "text": "اآلتيhttps://tax.gov.ae/ar/services/tax.clarifications.request.aspx :"
                  },
                  {
                    "line": 13,
                    "text": "سيُطلب بعد ذلك من ُمقدّم الطلب تسجيل الدخول إلى حسابه الشخصي لمتابعة تقديم طلب التوضيح .في حال كان ُمقدّم الطلب"
                  },
                  {
                    "line": 14,
                    "text": "مسجالً بالفعل لنوع الضريبة ذي الصلة ،يتعين عليه اختيار خانة \"خاضع للضريبة\" في حسابه قبل متابعة تقديم طلب التوضيح."
                  },
                  {
                    "line": 15,
                    "text": "إذا لم يكن الشخص مسجالً لنوع الضريبة وكان شخصا ً مؤهالً (كما هو موضح في القسم  ،)4.1فيجب على الشخص إنشاء"
                  },
                  {
                    "line": 16,
                    "text": "حساب مستخدم على منصة إمارات تاكس للوصول إلى خدمة التوضيح."
                  },
                  {
                    "line": 17,
                    "text": "تجب تعبئة جميع الحقول اإللزامية في نموذج الطلب بتفاصيل كافية ،ويجب تحميل األدلة الداعمة اآلتية كجزء من الطلب:"
                  },
                  {
                    "line": 18,
                    "text": "خطاب توضيحي يصف الحقائق األساسية ،واالستفسار الفني الضريبي المحدد ،والتشريعات الضريبية ذات الصلة التي ت ّم                   •"
                  },
                  {
                    "line": 19,
                    "text": "النظر فيها ،والرأي الفني ل ُمقدّم الطلب باإلضافة إلى أي معاملة ضريبية بديلة."
                  },
                  {
                    "line": 20,
                    "text": "أدلة مستندية تتعلق بالطلب ،على سبيل المثال العقود والفواتير والمراسالت وما إلى ذلك.          •"
                  },
                  {
                    "line": 21,
                    "text": "أي مشورة ضريبية ت ّم تلقيها من أطراف ثالثة فيما يتعلق بالمسألة المحددة التي يت ّم طلب التوضيح بشأنها.        •"
                  },
                  {
                    "line": 22,
                    "text": "إذا كان طلب التوضيح يتعلق بأكثر من نوع ضريبة واحد ،فيجب تقديم كل ما سبق لكل نوع من أنواع الضرائب ذات الصلة"
                  },
                  {
                    "line": 23,
                    "text": "التي يتعلق بها التوضيح .يمكن تحميل المستندات بصيغة ملفات  Excelأو  JPEGأو  JPGأو  PDFأو  .PNGالحد"
                  },
                  {
                    "line": 24,
                    "text": "األقصى لحجم الملف الواحد هو ( )5ميجا بايت."
                  },
                  {
                    "line": 25,
                    "text": "17                                                                       التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 20,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 43347,
    "output_tokens": 71,
    "total_tokens": 43418,
    "provider_total_tokens": 43418,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 41262,
    "cache_write_input_tokens": 2084
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.689458361999641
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 19
            },
            "name": "read_document",
            "toolUseId": "tooluse_dY5rg0JJBcmF9i9ajIyUpZ",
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
        "inputTokens": 2084,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 41262,
    "cacheReadInputTokens": 41262,
    "cacheWriteInputTokenCount": 2084,
    "cacheWriteInputTokens": 2084,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 43418
  },
  "metrics": {
    "latencyMs": 1223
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 19
          },
          "name": "read_document",
          "toolUseId": "tooluse_dY5rg0JJBcmF9i9ajIyUpZ",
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
          "toolUseId": "tooluse_dY5rg0JJBcmF9i9ajIyUpZ",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 19,
                "total_lines": 25,
                "start_line": 1,
                "end_line": 25,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "5.1.2رسوم طلب التوضيح"
                  },
                  {
                    "line": 2,
                    "text": "تبلغ رسوم تقديم طلب توضيح يتعلق بنوع ضريبة واحد  1500درهم لكل طلب .إذا كان طلب التوضيح يتعلق بأكثر من نوع"
                  },
                  {
                    "line": 3,
                    "text": "ضريبةّ ،"
                  },
                  {
                    "line": 4,
                    "text": "فإن الرسوم تبلغ  2250درهم لكل طلب 9.ال تكون هذه الرسوم قابلة لالسترداد ،باستثناء الحاالت المذكورة في قرار"
                  },
                  {
                    "line": 5,
                    "text": "الهيئة رقم ( )5لسنة ( 2024راجع القسم  6.1في هذا الشأن) .يمكن دفع الرسوم فقط من خالل منصة إمارات تاكس باستخدام"
                  },
                  {
                    "line": 6,
                    "text": "بطاقة مصرفية صالحة."
                  },
                  {
                    "line": 7,
                    "text": "5.1.3تقديم طلب التوضيح"
                  },
                  {
                    "line": 8,
                    "text": "يمكن ل ُمقدّم الطلب حفظ مسودات من الطلب .ومع ذلك ،يجب تقديم الطلب خالل ( )40يوم عمل من تاريخ بدء ُمقدّم الطلب"
                  },
                  {
                    "line": 9,
                    "text": "بعملية طلب التوضيح عبر منصة إمارات تاكس ،وإال فسيت ّم إغالق الطلب."
                  },
                  {
                    "line": 10,
                    "text": "بمجرد تقديم الطلب وسداد الرسوم ذات الصلة ،سيت ّم إصدار رقم مرجعي خاص لطلب التوضيح .يجب ذكر هذا الرقم المرجعي"
                  },
                  {
                    "line": 11,
                    "text": "باإلضافة إلى رقم التسجيل الضريبي ذي الصلة ،بحسب الحال ،في جميع المراسالت التي تت ّم مع الهيئة فيما يتعلق بطلب"
                  },
                  {
                    "line": 12,
                    "text": "التوضيح المحدد."
                  },
                  {
                    "line": 13,
                    "text": "ستُعامل الطلبات التي يت ّم استالمها بعد الساعة ( )3مسا ًء في أي يوم عمل ،على أنه ت ّم استالمها في يوم العمل التالي .فعلى"
                  },
                  {
                    "line": 14,
                    "text": "سبيل المثال ،إذا ت ّم استالم طلب في الساعة ( )3:30مسا ًء يوم الجمعة ،فسيُعتبر أنه تم استالم الطلب يوم اإلثنين التالي ،على"
                  },
                  {
                    "line": 15,
                    "text": "افتراض أن يوم اإلثنين ليس عطلة اتحادية."
                  },
                  {
                    "line": 16,
                    "text": "5.1.4سحب طلب التوضيح"
                  },
                  {
                    "line": 17,
                    "text": "صة بهم ،ولكن ال يت ّم ر ّد رسوم طلب التوضيح ما لم يت ّم سحب الطلب خالل"
                  },
                  {
                    "line": 18,
                    "text": "يُسمح ل ُمقدّمي الطلبات سحب طلبات التوضيح الخا ّ"
                  },
                  {
                    "line": 19,
                    "text": "يومي عمل من تاريخ تقديمه10."
                  },
                  {
                    "line": 20,
                    "text": "التحقق من األهلية           5.2"
                  },
                  {
                    "line": 21,
                    "text": "ستقوم الهيئة بمراجعة طلب التوضيح لتحديد ما إذا كان ُمقدّم الطلب مؤهالً لتقديم طلب التوضيح ،وأنه ال تنطبق أي من أسباب"
                  },
                  {
                    "line": 22,
                    "text": "الرفض المذكورة في القسم  .4.3ستنظر الهيئة أيضا ً فيما إذا كانت تنطبق أي من أسباب الرفض المذكورة في القسم  ،4.4وما"
                  },
                  {
                    "line": 23,
                    "text": "9قرار مجلس الوزراء رقم ( )65لسنة .2020"
                  },
                  {
                    "line": 24,
                    "text": "10البند ( )1من المادة ( )2من قرار الهيئة رقم ( )5لسنة .2024"
                  },
                  {
                    "line": 25,
                    "text": "18                                                                    التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 21,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 45212,
    "output_tokens": 71,
    "total_tokens": 45283,
    "provider_total_tokens": 45283,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 43346,
    "cache_write_input_tokens": 1865
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3252549370008637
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 20
            },
            "name": "read_document",
            "toolUseId": "tooluse_hfSUFxMKvdAhLXYhsbGOHE",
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
        "inputTokens": 1865,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 43346,
    "cacheReadInputTokens": 43346,
    "cacheWriteInputTokenCount": 1865,
    "cacheWriteInputTokens": 1865,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 45283
  },
  "metrics": {
    "latencyMs": 931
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 20
          },
          "name": "read_document",
          "toolUseId": "tooluse_hfSUFxMKvdAhLXYhsbGOHE",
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
          "toolUseId": "tooluse_hfSUFxMKvdAhLXYhsbGOHE",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 20,
                "total_lines": 17,
                "start_line": 1,
                "end_line": 17,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "إذا كان طلب التوضيح سيت ّم رفضه أو قبوله .سيت ّم إخطار ُمقدّم الطلب في حال رفض طلب التوضيح ،مع بيان أسباب هذا"
                  },
                  {
                    "line": 2,
                    "text": "الرفض."
                  },
                  {
                    "line": 3,
                    "text": "في حال قبول طلب التوضيح ،يجوز للهيئة طلب معلومات إضافية .وفي حال طلب معلومات إضافية ،يتعين على ُمقدّم الطلب"
                  },
                  {
                    "line": 4,
                    "text": "تقديم المعلومات المطلوبة خالل ( )40يوم عمل من تاريخ طلب المعلومات .إذا لم يقم ُمقدّم الطلب بتقديم المعلومات المطلوبة"
                  },
                  {
                    "line": 5,
                    "text": "خالل هذه الفترة ،فسيتم رفض طلب التوضيح11."
                  },
                  {
                    "line": 6,
                    "text": "ّ"
                  },
                  {
                    "line": 7,
                    "text": "إصدار التوضيحات            5.3"
                  },
                  {
                    "line": 8,
                    "text": "يت ّم إصدار التوضيحات إما باللغة العربية أو باللغة اإلنجليزية ،حسب ما يفضله ُمقدّم الطلب .إذا ت ّم تقديم طلب التوضيح باللغة"
                  },
                  {
                    "line": 9,
                    "text": "العربية ،سيت ّم إصدار التوضيح باللغة العربية أيضا ً ،بينما سيت ّم إصدار التوضيح باللغة اإلنجليزية إذا ت ّم تقديم طلب التوضيح"
                  },
                  {
                    "line": 10,
                    "text": "باللغة اإلنجليزية."
                  },
                  {
                    "line": 11,
                    "text": "في حالة طلبات التوضيح المتعلقة بأكثر من نوع ضريبة ،سيت ّم إصدار توضيحات منفصلة لكل نوع ضريبة يشمله الطلب."
                  },
                  {
                    "line": 12,
                    "text": "سيت ّم إصدار التوضيحات خالل ( )60يوم عمل من تاريخ استالم الطلب .في حال ت ّم طلب معلومات إضافية ،سيت ّم إصدار"
                  },
                  {
                    "line": 13,
                    "text": "التوضيح خالل ( )60يوم عمل من تاريخ استالم المعلومات اإلضافية."
                  },
                  {
                    "line": 14,
                    "text": "في حالة المسائل الضريبية المعقدة ،على سبيل المثال عندما يتعين استشارة جهات معنية أخرى ،يجوز للهيئة طلب تمديد مهلة"
                  },
                  {
                    "line": 15,
                    "text": "إصدار التوضيح ذي الصلة."
                  },
                  {
                    "line": 16,
                    "text": "11قرار الهيئة رقم ( )5لسنة .2021"
                  },
                  {
                    "line": 17,
                    "text": "19                                                                      التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 22,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 46642,
    "output_tokens": 71,
    "total_tokens": 46713,
    "provider_total_tokens": 46713,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45211,
    "cache_write_input_tokens": 1430
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4959440439997707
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 21
            },
            "name": "read_document",
            "toolUseId": "tooluse_VDF3dGCGIme1MvNYMCw3Ri",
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
        "inputTokens": 1430,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 45211,
    "cacheReadInputTokens": 45211,
    "cacheWriteInputTokenCount": 1430,
    "cacheWriteInputTokens": 1430,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 46713
  },
  "metrics": {
    "latencyMs": 1066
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 21
          },
          "name": "read_document",
          "toolUseId": "tooluse_VDF3dGCGIme1MvNYMCw3Ri",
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
          "toolUseId": "tooluse_VDF3dGCGIme1MvNYMCw3Ri",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 21,
                "total_lines": 25,
                "start_line": 1,
                "end_line": 25,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".6أمور أخرى متعلقة بالتوضيحات"
                  },
                  {
                    "line": 2,
                    "text": "ر ّد رسوم التوضيح           6.1"
                  },
                  {
                    "line": 3,
                    "text": "للهيئة ر ّد الرسم المدفوع عن طلب التوضيح المتعلق بنوع ضريبة واحد أو أكثر ،وذلك إذا قررت عدم إصدار التوضيح بشرط"
                  },
                  {
                    "line": 4,
                    "text": "تحقق أي من الحاالت اآلتية12:"
                  },
                  {
                    "line": 5,
                    "text": "سحب ُمقدّم الطلب طلب التوضيح خالل يومي عمل من تاريخ تقديمه.                           •"
                  },
                  {
                    "line": 6,
                    "text": "إذا كان ُمقدّم الطلب غير مسجل لضريبة الشركات ،وكان طلب التوضيح يتعلق بمسألة ضريبية أخرى خالف التسجيل.                                       •"
                  },
                  {
                    "line": 7,
                    "text": "إذا كان ُمقدّم الطلب يخضع للتدقيق الضريبي من قبل الهيئة في وقت تقديمه طلب التوضيح.                             •"
                  },
                  {
                    "line": 8,
                    "text": "إذا كان طلب التوضيح يتعلق باإلجراءات الواجب تطبيقها نتيجة قرار صادر عن الهيئة.                             •"
                  },
                  {
                    "line": 9,
                    "text": "إذا كان طلب التوضيح مكررا ً لطلب آخر ت ّم تقديمه من قبل ذات ُمقدّم الطلب ويتناول ذات الموضوع ويتضمن ذات                                       •"
                  },
                  {
                    "line": 10,
                    "text": "المستندات ،وكانت الهيئة تعمل بالفعل على الطلب اآلخر ال ُمقدّم."
                  },
                  {
                    "line": 11,
                    "text": "إذا كان طلب التوضيح متعلقا ً بموضوع تقوم الهيئة بالتنسيق مع وزارة المالية بشأنه لتعديل التشريعات الضريبية المنظمة                             •"
                  },
                  {
                    "line": 12,
                    "text": "لها 13.في هذه الحالة ،يجوز لمقدّم الطلب تقديم طلب التوضيح مرة أخرى بعد تعديل التشريعات الضريبية ،شريطة أن ال"
                  },
                  {
                    "line": 13,
                    "text": "تزال هناك مسألة يحيط بها الشك."
                  },
                  {
                    "line": 14,
                    "text": "في الحاالت المذكورة أعاله ،سيتم ر ّد رسوم التوضيح تلقائياً ،أي أنه ال يتعين على مقدّم الطلب تقديم طلب استرداد منفصل."
                  },
                  {
                    "line": 15,
                    "text": "في أي حالة أخرى ،على سبيل المثال ،إذا ت ّم تقديم طلب توضيح بشأن مسألة سبق توضيحها بالفعل في توضيح عا ّم أو دليل"
                  },
                  {
                    "line": 16,
                    "text": "إرشادي ،أو إذا ت ّم سحب الطلب بعد مضي أكثر من يومي عمل ،فلن يت ّم رد رسوم طلب التوضيح إلى ُمقدّم الطلب."
                  },
                  {
                    "line": 17,
                    "text": "قيمة رسوم طلب التوضيح التي سيتم ردها"
                  },
                  {
                    "line": 18,
                    "text": "يت ّم تحديد مبلغ استرداد الرسوم بنا ًء على عدد أنواع الضرائب التي يشملها طلب التوضيح .وإذا انطبقت أي من الحاالت المذكورة"
                  },
                  {
                    "line": 19,
                    "text": "أعاله ،فسيكون مبلغ الرسوم التي سيتم ردها كما يأتي:"
                  },
                  {
                    "line": 20,
                    "text": "إذا كان طلب التوضيح متعلق بضريبة واحدة ،فسيتم رد مبلغ رسم الخدمة البالغ  1500درهم بالكامل14."
                  },
                  {
                    "line": 21,
                    "text": "ّ                                                                •"
                  },
                  {
                    "line": 22,
                    "text": "12البند ( )1من المادة ( )1من قرار الهيئة رقم ( )5لسنة .2024"
                  },
                  {
                    "line": 23,
                    "text": "13المادة ( )2من قرار الهيئة رقم ( )5لسنة .2024"
                  },
                  {
                    "line": 24,
                    "text": "14الفقرة (أ) من البند ( )2من المادة ( )1من قرار الهيئة رقم ( )5لسنة  2024بقراءة متزامنة مع قرار مجلس الوزراء رقم ( )65لسنة .2020"
                  },
                  {
                    "line": 25,
                    "text": "20                                                                                التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 23,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 48651,
    "output_tokens": 71,
    "total_tokens": 48722,
    "provider_total_tokens": 48722,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 46641,
    "cache_write_input_tokens": 2009
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4418324350008334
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 22
            },
            "name": "read_document",
            "toolUseId": "tooluse_zlTDBA6PSh6cqcJdHMnKRc",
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
        "inputTokens": 2009,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 46641,
    "cacheReadInputTokens": 46641,
    "cacheWriteInputTokenCount": 2009,
    "cacheWriteInputTokens": 2009,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 48722
  },
  "metrics": {
    "latencyMs": 1008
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 22
          },
          "name": "read_document",
          "toolUseId": "tooluse_zlTDBA6PSh6cqcJdHMnKRc",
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
          "toolUseId": "tooluse_zlTDBA6PSh6cqcJdHMnKRc",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 22,
                "total_lines": 17,
                "start_line": 1,
                "end_line": 17,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "إذا كان طلب التوضيح متعلق بأكثر من ضريبة ولن تقوم الهيئة بإصدار أي توضيح بشأن هذا الطلب ،فسيت ّم رد مبلغ رسم                                 •"
                  },
                  {
                    "line": 2,
                    "text": "الخدمة البالغ ( 2250درهم) بالكامل15."
                  },
                  {
                    "line": 3,
                    "text": "صا ً لضريبة واحدة ،فسيت ّم ر ّد مبلغ (750"
                  },
                  {
                    "line": 4,
                    "text": "إذا كان طلب التوضيح متعلق بأكثر من ضريبة وأصدرت الهيئة توضيحا ً خا ّ                                 •"
                  },
                  {
                    "line": 5,
                    "text": "خاص يتعلق بأكثر من ضريبة واحدة ( 2250درهم) ورسم خدمة"
                  },
                  {
                    "line": 6,
                    "text": "ّ   درهم) فقط ،أي الفارق بين رسم خدمة طلب توضيح"
                  },
                  {
                    "line": 7,
                    "text": "خاص يتعلق بضريبة واحدة ( 1500درهم)16."
                  },
                  {
                    "line": 8,
                    "text": "ّ   طلب توضيح"
                  },
                  {
                    "line": 9,
                    "text": "إذا كان طلب التوضيح يتعلق بأكثر من نوعين من أنواع الضرائب ،وقامت الهيئة بإصدار توضيحين ،فلن يتم رد رسم الخدمة."
                  },
                  {
                    "line": 10,
                    "text": "عدم الموافقة على التوضيح الصادر                 6.2"
                  },
                  {
                    "line": 11,
                    "text": "ال يُعتبر التوضيح قرارا ً صادرا ً عن الهيئة .وبالتالي ،فهو ال يخضع إلجراءات تسوية النزاعات .ومن ث ّم ،ال يمكن ل ُمقدّم الطلب"
                  },
                  {
                    "line": 12,
                    "text": "التق ّدم بطلب إلعادة النظر في التوضيح الصادر أو مراجعته."
                  },
                  {
                    "line": 13,
                    "text": "مع ذلك ،يجوز ل ُمقدّم الطلب تقديم طلب توضيح جديد إذا كانت الظروف الواقعية تختلف بشكل جوهري ع ّما ت ّم تقديمه كجزء"
                  },
                  {
                    "line": 14,
                    "text": "من طلب التوضيح السابق ،أو في حال توفرت لدى مقدّم الطلب معلومات جديدة قد تغير نتيجة التوضيح."
                  },
                  {
                    "line": 15,
                    "text": "15الفقرة (ب) من البند ( )2من المادة ( )1من قرار الهيئة رقم ( )5لسنة  2024بقراءة متزامنة مع قرار مجلس الوزراء رقم ( )65لسنة .2020"
                  },
                  {
                    "line": 16,
                    "text": "16الفقرة (ج) من البند ( )2من المادة ( )1من قرار الهيئة رقم ( )5لسنة  2024بقراءة متزامنة مع قرار مجلس الوزراء رقم ( )65لسنة .2020"
                  },
                  {
                    "line": 17,
                    "text": "21                                                                               التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 24,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 50173,
    "output_tokens": 71,
    "total_tokens": 50244,
    "provider_total_tokens": 50244,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 48650,
    "cache_write_input_tokens": 1522
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5186720510009764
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 23
            },
            "name": "read_document",
            "toolUseId": "tooluse_jq8Tf2SGXg3CDDWJb49H1s",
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
        "inputTokens": 1522,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 48650,
    "cacheReadInputTokens": 48650,
    "cacheWriteInputTokenCount": 1522,
    "cacheWriteInputTokens": 1522,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 50244
  },
  "metrics": {
    "latencyMs": 1089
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 23
          },
          "name": "read_document",
          "toolUseId": "tooluse_jq8Tf2SGXg3CDDWJb49H1s",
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
          "toolUseId": "tooluse_jq8Tf2SGXg3CDDWJb49H1s",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 23,
                "total_lines": 27,
                "start_line": 1,
                "end_line": 27,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".7أخطاء شائعة"
                  },
                  {
                    "line": 2,
                    "text": "حددت الهيئة األخطاء الشائعة اآلتية في طلبات التوضيح التي تم استالمها ،والتي أدّت إ ّما إلى رفض الطلب أو إلى طلب"
                  },
                  {
                    "line": 3,
                    "text": "معلومات إضافية:"
                  },
                  {
                    "line": 4,
                    "text": "تقديم طلبات التوضيح باسم شخص طبيعي في حين أن الطلب يتعلق بشخص اعتباري.               •"
                  },
                  {
                    "line": 5,
                    "text": "تقديم طلبات توضيح من قبل أعضاء في مجموعة ضريبية ،غير العضو الممثل (بالنسبة لضريبة القيمة المضافة) أو الشركة          •"
                  },
                  {
                    "line": 6,
                    "text": "األ ُ ّم (بالنسبة ضريبة الشركات) لتلك المجموعة الضريبية ،باستخدام حساب إمارات تاكس ورقم التسجيل الضريبي الخا ّ"
                  },
                  {
                    "line": 7,
                    "text": "صين"
                  },
                  {
                    "line": 8,
                    "text": "بالمجموعة الضريبية."
                  },
                  {
                    "line": 9,
                    "text": "تقديم طلبات التوضيح من قبل مستشارين ضريبيين أو أشخاص آخرين ليسوا وكال ًء ضريبيين ،نيابة عن دافع الضريبة.            •"
                  },
                  {
                    "line": 10,
                    "text": "عدم استكمال نماذج طلب التوضيح  -ال يكفي مجرد اإلشارة إلى خطاب مرفق ،أو ذكر أن السؤال ال ينطبق ،أو تكرار              •"
                  },
                  {
                    "line": 11,
                    "text": "ذات الردود في خانات مختلفة .تجب تعبئة جميع الخانات بتفاصيل كافية للسماح للهيئة بالرد على طلب التوضيح."
                  },
                  {
                    "line": 12,
                    "text": "عدم تقديم خطاب توضيحي (كما هو موضح بمزيد من التفصيل أدناه).            •"
                  },
                  {
                    "line": 13,
                    "text": "عدم كفاية المعلومات األساسية /المعلومات الداعمة المقدّمة.   •"
                  },
                  {
                    "line": 14,
                    "text": "وجود معلومات متضاربة بين نموذج طلب التوضيح والخطاب التوضيحي والمستندات الداعمة األخرى ،مثل العقود.              •"
                  },
                  {
                    "line": 15,
                    "text": "عدم القيام بتقديم تحليل فني ضريبي وتطبيق القانون الضريبي ،وكذلك عدم توضيح المعامالت الضريبية البديلة.        •"
                  },
                  {
                    "line": 16,
                    "text": "االستناد في طلبات التوضيح إلى قوانين ضريبية غير صادرة عن دولة اإلمارات ،مثل اتفاقيات دول مجلس التعاون الخليجي        •"
                  },
                  {
                    "line": 17,
                    "text": "أو قوانين ضريبية لدول أخرى."
                  },
                  {
                    "line": 18,
                    "text": "تقديم طلبات توضيح لطلب استثناءات إدارية أو إعادة نظر أو استرداد الضريبة أو اإلعفاء من غرامات إدارية أو لطلب          •"
                  },
                  {
                    "line": 19,
                    "text": "صة لتجاوز /عدم التقيد بأحكام القانون الضريبي."
                  },
                  {
                    "line": 20,
                    "text": "استثناءات خا ّ"
                  },
                  {
                    "line": 21,
                    "text": "تقديم طلبات توضيح فيما يتعلق بمسائل سبق للهيئة توضيحها في أدلة إرشادية أو توضيحات عامة أو توضيحات سابقة              •"
                  },
                  {
                    "line": 22,
                    "text": "صادرة لذات ُمقدّم الطلب بشأن ذات المسألة."
                  },
                  {
                    "line": 23,
                    "text": "طلبات التوضيح التي تطلب من الهيئة تأكيد ما إذا كان ُمقدّم الطلب قد طبّق المعاملة الضريبية الصحيحة ،دون تحديد         •"
                  },
                  {
                    "line": 24,
                    "text": "المسألة الضريبية التي يحيط بها الشك بشكل واضح."
                  },
                  {
                    "line": 25,
                    "text": "طلبات التوضيح التي تطلب من الهيئة تأكيد أهلية ُمقدّم الطلب لالستفادة من تسهيالت أو إعفاءات معينة ،أو التأكيد على     •"
                  },
                  {
                    "line": 26,
                    "text": "استيفاء مقدّم الطلب لشروط معينة ،دون تحديد المسألة الضريبية التي يحيط بها الشك بشكل واضح."
                  },
                  {
                    "line": 27,
                    "text": "22                                                                 التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 25,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 52198,
    "output_tokens": 71,
    "total_tokens": 52269,
    "provider_total_tokens": 52269,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 50172,
    "cache_write_input_tokens": 2025
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5196466149991465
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 24
            },
            "name": "read_document",
            "toolUseId": "tooluse_6bD4yzmcEcd8VXo1tf8Iko",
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
        "inputTokens": 2025,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 50172,
    "cacheReadInputTokens": 50172,
    "cacheWriteInputTokenCount": 2025,
    "cacheWriteInputTokens": 2025,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 52269
  },
  "metrics": {
    "latencyMs": 1047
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 24
          },
          "name": "read_document",
          "toolUseId": "tooluse_6bD4yzmcEcd8VXo1tf8Iko",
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
          "toolUseId": "tooluse_6bD4yzmcEcd8VXo1tf8Iko",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 24,
                "total_lines": 25,
                "start_line": 1,
                "end_line": 25,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الخطابات التوضيحية"
                  },
                  {
                    "line": 2,
                    "text": "يمكن ل ُمقدّمي الطلبات النظر في تنظيم خطابهم التوضيحي بحيث يتضمن الفقرات اآلتية لضمان تقديم جميع المعلومات ذات"
                  },
                  {
                    "line": 3,
                    "text": "الصلة كجزء من طلب التوضيح:"
                  },
                  {
                    "line": 4,
                    "text": "المعلومات األساسية      •"
                  },
                  {
                    "line": 5,
                    "text": "oيجب أن تكون المعلومات األساسية كاملة ،وتشمل جميع التفاصيل التي تحتاجها الهيئة لتحديد المعاملة الضريبية"
                  },
                  {
                    "line": 6,
                    "text": "المناسبة .ال ينبغي ذكر أي معلومات أساسية إضافية في تحليل المسألة الضريبية."
                  },
                  {
                    "line": 7,
                    "text": "ورد والمتلقي /ال ُمستلم بوضوح ،وما إذا"
                  },
                  {
                    "line": 8,
                    "text": "oيجب وصف المعاملة ذات الصلة بوضوح ،فعلى سبيل المثال يجب تحديد ال ُم ّ"
                  },
                  {
                    "line": 9,
                    "text": "كانت معاملة لمرة واحدة أو معاملة مستمرة بطبيعتها ،وما إذا كان الطلب يتعلق بمعاملة سابقة أو حالية أو مستقبلية."
                  },
                  {
                    "line": 10,
                    "text": "oيجب تقديم وصف وإشارة إلى المستندات الداعمة األخرى ،التي يت ّم تحميلها كجزء من طلب التوضيح ،لشرح عالقتها"
                  },
                  {
                    "line": 11,
                    "text": "بطلب التوضيح .وفي حالة االتفاقيات /العقود الطويلة ،تنبغي اإلشارة إلى البنود ذات الصلة للنظر فيها."
                  },
                  {
                    "line": 12,
                    "text": "الطلب     •"
                  },
                  {
                    "line": 13,
                    "text": "oيجب أن يكون الطلب واضحا ً وموجزا ً ،مع التركيز على المسألة الضريبية المحددة التي يطلب ُمقدّم الطلب توضيحا ً"
                  },
                  {
                    "line": 14,
                    "text": "بشأنها .وبالتالي ،يجب أن ال تكون األسئلة المطروحة عامة بطبيعتها ،على سبيل المثال االستفسار ع ّما إذا كان ُمق ّدم"
                  },
                  {
                    "line": 15,
                    "text": "الطلب يستوفي جميع الشروط المطلوبة لتطبيق معاملة ضريبية معينة."
                  },
                  {
                    "line": 16,
                    "text": "oإذا كان هناك أكثر من سؤال ،فيجب ترقيم األسئلة بوضوح وبنا ًء على المعلومات األساسية المطلوبة."
                  },
                  {
                    "line": 17,
                    "text": "oفي حال كان هناك اختالف بين السؤال /األسئلة المذكورة في كل من نموذج طلب التوضيح والخطاب التوضيحي،"
                  },
                  {
                    "line": 18,
                    "text": "فستقوم الهيئة باإلجابة عن السؤال /األسئلة المذكورة في نموذج طلب التوضيح."
                  },
                  {
                    "line": 19,
                    "text": "التشريعات واإلرشادات التي ت ّم النظر فيها    •"
                  },
                  {
                    "line": 20,
                    "text": "oيجب تحديد التشريعات الضريبية ذات الصلة التي ت ّم النظر فيها وكذلك المواد والبنود والفقرات التي تنطبق على"
                  },
                  {
                    "line": 21,
                    "text": "المسألة الضريبية."
                  },
                  {
                    "line": 22,
                    "text": "oتجب اإلشارة إلى أدلة الهيئة ذات الصلة أو التوضيحات العامة أو المستندات األخرى المنشورة من قبل الهيئة والتي"
                  },
                  {
                    "line": 23,
                    "text": "ت ّم النظر فيها قبل تقديم طلب التوضيح."
                  },
                  {
                    "line": 24,
                    "text": "تحليل المسألة والتقييم الفني   •"
                  },
                  {
                    "line": 25,
                    "text": "23                                                                    التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 26,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 54033,
    "output_tokens": 71,
    "total_tokens": 54104,
    "provider_total_tokens": 54104,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 52197,
    "cache_write_input_tokens": 1835
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5748498350003501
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 25
            },
            "name": "read_document",
            "toolUseId": "tooluse_j970gwWrmmM7UoW6H06f7U",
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
        "inputTokens": 1835,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 52197,
    "cacheReadInputTokens": 52197,
    "cacheWriteInputTokenCount": 1835,
    "cacheWriteInputTokens": 1835,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 54104
  },
  "metrics": {
    "latencyMs": 1114
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 25
          },
          "name": "read_document",
          "toolUseId": "tooluse_j970gwWrmmM7UoW6H06f7U",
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
          "toolUseId": "tooluse_j970gwWrmmM7UoW6H06f7U",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 25,
                "total_lines": 13,
                "start_line": 1,
                "end_line": 13,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "oيجب تقديم تحليل فني ضريبي مفصل بنا ًء على المعلومات األساسية ال ُمقدّمة كجزء من طلب التوضيح والتشريعات"
                  },
                  {
                    "line": 2,
                    "text": "الضريبية المعمول بها في الدولة."
                  },
                  {
                    "line": 3,
                    "text": "oال ينبغي ذكر أي معلومات أساسية جديدة في هذا القسم."
                  },
                  {
                    "line": 4,
                    "text": "oبنا ًء على التحليل الفني الضريبي ،يجب على ُمقدّم الطلب أن يذكر استنتاجه بوضوح ،بمعنى أخر وجهة نظر ُمقدّم"
                  },
                  {
                    "line": 5,
                    "text": "الطلب بشأن المعاملة الضريبية الصحيحة للمسألة التي يحيط بها الشك."
                  },
                  {
                    "line": 6,
                    "text": "المعاملة الضريبية البديلة   •"
                  },
                  {
                    "line": 7,
                    "text": "أن التوضيحات تصدر فقط فيما يتعلق بالمسائل الضريبية التي يحيط بها الشك ،فهذا يعني ضمنا ً وجود"
                  },
                  {
                    "line": 8,
                    "text": "oنظرا ً إلى ّ"
                  },
                  {
                    "line": 9,
                    "text": "معاملة ضريبية بديلة للمسألة المحددة."
                  },
                  {
                    "line": 10,
                    "text": "صل ألي معاملة ضريبية بديلة أخرى ،وشرح سبب كون المعاملة"
                  },
                  {
                    "line": 11,
                    "text": "oفي هذا القسم ،يجب على ُمقدّم الطلب تقديم تحليل ُمف ّ"
                  },
                  {
                    "line": 12,
                    "text": "الضريبية البديلة أقل مالءمة من المعاملة الضريبية المقترحة من قبل ُمقدّم الطلب والمذكورة في القسم السابق."
                  },
                  {
                    "line": 13,
                    "text": "24                                                                  التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 27,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 55167,
    "output_tokens": 71,
    "total_tokens": 55238,
    "provider_total_tokens": 55238,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 54032,
    "cache_write_input_tokens": 1134
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.9455211690001306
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 26
            },
            "name": "read_document",
            "toolUseId": "tooluse_mpoggiNBvdJ21iOHNfDz1i",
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
        "inputTokens": 1134,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 54032,
    "cacheReadInputTokens": 54032,
    "cacheWriteInputTokenCount": 1134,
    "cacheWriteInputTokens": 1134,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 55238
  },
  "metrics": {
    "latencyMs": 2488
  }
}
```

## API call 28

[Full submitted request](api_calls/028.request.json) · [Native provider response](api_calls/028.response.json)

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

53 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 26
          },
          "name": "read_document",
          "toolUseId": "tooluse_mpoggiNBvdJ21iOHNfDz1i",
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
          "toolUseId": "tooluse_mpoggiNBvdJ21iOHNfDz1i",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 26,
                "total_lines": 25,
                "start_line": 1,
                "end_line": 25,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".8التحديثات والتعديالت"
                  },
                  {
                    "line": 2,
                    "text": "التعديالت التي تمت            تاريخ التعديل"
                  },
                  {
                    "line": 3,
                    "text": "مراجعة الدليل بالكامل للتبسيط وتعديل المحتوى في ضوء التحديثات األخيرة.         •          ديسمبر 2022"
                  },
                  {
                    "line": 4,
                    "text": "إضافة القسم  7لتوضيح أن طلبات التوضيح ال تُش ّكل قرارا ً رسميا ً من الهيئة ،وبالتالي،   •"
                  },
                  {
                    "line": 5,
                    "text": "ال تخضع لعملية تسوية النازعات."
                  },
                  {
                    "line": 6,
                    "text": "مراجعة الدليل بالكامل للتبسيط وتعديل المحتوى في ضوء التحديثات األخيرة.         •           يونيو 2023"
                  },
                  {
                    "line": 7,
                    "text": "حذف اإلشارات إلى بوابة الخدمات اإللكترونية.       •"
                  },
                  {
                    "line": 8,
                    "text": "تحديث وصف الخانات في طلب التوضيح وفقا ً لمنصة إمارات تاكس.              •"
                  },
                  {
                    "line": 9,
                    "text": "إضافة قسم بشأن رسوم تقديم طلبات التوضيحات.          •"
                  },
                  {
                    "line": 10,
                    "text": "مراجعة الدليل بالكامل للتبسيط وتعديل المحتوى في ضوء التحديثات األخيرة.         •          نوفمبر 2024"
                  },
                  {
                    "line": 11,
                    "text": "إضافة معلومات بخصوص طلبات التوضيح لضريبة الشركات ،والتأكيد على أن                       •"
                  },
                  {
                    "line": 12,
                    "text": "األشخاص المسجلين لضريبة الشركات هم فقط من يمكنهم التقدم بطلبات التوضيح."
                  },
                  {
                    "line": 13,
                    "text": "إجراء تحديث لتضمين قراري الهيئة رقمي ( )4و( )5لسنة .2024              •"
                  },
                  {
                    "line": 14,
                    "text": "حذف حقول الوصف المتعلقة بتقديم الطلب عبر منصة إمارات تاكس.              •"
                  },
                  {
                    "line": 15,
                    "text": "إضافة قائمة باألخطاء الشائعة ونموذج الخطابات التوضيحية.         •"
                  },
                  {
                    "line": 16,
                    "text": "إضافة قائمة بالمصطلحات شائعة االستخدام.        •"
                  },
                  {
                    "line": 17,
                    "text": "إجراء تحديث لتضمين قرار الهيئة رقم ( )2لسنة  2025الذي يحدث قرار الهيئة رقم              •           يوليو 2025"
                  },
                  {
                    "line": 18,
                    "text": "( )5لسنة .2021"
                  },
                  {
                    "line": 19,
                    "text": "إضافة معلومات حول طلبات التوضيح المتعلقة بالركيزة الثانية (قواعد مكافحة تآكل            •"
                  },
                  {
                    "line": 20,
                    "text": "الوعاء الضريبي ونقل األرباح)."
                  },
                  {
                    "line": 21,
                    "text": "تحديث الفترة التي يت ّم خاللها إصدار التوضيحات.      •"
                  },
                  {
                    "line": 22,
                    "text": "تحديث قائمة أسباب رفض طلبات التوضيح للتمييز بين الحاالت التي سيت ّم فيها رفض            •"
                  },
                  {
                    "line": 23,
                    "text": "طلبات التوضيح والحاالت التي يجوز فيها رفض طلبات التوضيح."
                  },
                  {
                    "line": 24,
                    "text": "مراجعة الدليل بالكامل للتبسيط وتعديل المحتوى في ضوء التحديثات األخيرة.         •           يوليو 2026"
                  },
                  {
                    "line": 25,
                    "text": "25                                                                    التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 28,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 56854,
    "output_tokens": 71,
    "total_tokens": 56925,
    "provider_total_tokens": 56925,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 55166,
    "cache_write_input_tokens": 1687
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5180429280007957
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 27
            },
            "name": "read_document",
            "toolUseId": "tooluse_QuGPM4Hs1agcXO18BjvKV3",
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
        "inputTokens": 1687,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 55166,
    "cacheReadInputTokens": 55166,
    "cacheWriteInputTokenCount": 1687,
    "cacheWriteInputTokens": 1687,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 56925
  },
  "metrics": {
    "latencyMs": 1046
  }
}
```

## API call 29

[Full submitted request](api_calls/029.request.json) · [Native provider response](api_calls/029.response.json)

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

55 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 27
          },
          "name": "read_document",
          "toolUseId": "tooluse_QuGPM4Hs1agcXO18BjvKV3",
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
          "toolUseId": "tooluse_QuGPM4Hs1agcXO18BjvKV3",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 27,
                "total_lines": 4,
                "start_line": 1,
                "end_line": 4,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "إجراء تحديث لتضمين قرار الهيئة رقم ( )2لسنة  2026الذي يحدث قرار الهيئة رقم          •"
                  },
                  {
                    "line": 2,
                    "text": "( )5لسنة .2021"
                  },
                  {
                    "line": 3,
                    "text": "إضافة معلومات حول طلبات التوضيح المتعلقة بالضريبة التكميلية للركيزة الثانية.   •"
                  },
                  {
                    "line": 4,
                    "text": "26                                                                 التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 29,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 57534,
    "output_tokens": 79,
    "total_tokens": 57613,
    "provider_total_tokens": 57613,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 56853,
    "cache_write_input_tokens": 680
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9597374869990745
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لقد أنهيت قراءة الوثيقة كاملة. الآن سأُعِدّ الملفَّين وأحفظهما معاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_EqD3l2qh9BZxuORn5y7h03",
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
        "inputTokens": 680,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 56853,
    "cacheReadInputTokens": 56853,
    "cacheWriteInputTokenCount": 680,
    "cacheWriteInputTokens": 680,
    "inputTokens": 1,
    "outputTokens": 79,
    "serverToolUsage": {},
    "totalTokens": 57613
  },
  "metrics": {
    "latencyMs": 1542
  }
}
```

### Model text, verbatim

لقد أنهيت قراءة الوثيقة كاملة. الآن سأُعِدّ الملفَّين وأحفظهما معاً.
## API call 30

[Full submitted request](api_calls/030.request.json) · [Native provider response](api_calls/030.response.json)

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

57 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "لقد أنهيت قراءة الوثيقة كاملة. الآن سأُعِدّ الملفَّين وأحفظهما معاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_EqD3l2qh9BZxuORn5y7h03",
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
          "toolUseId": "tooluse_EqD3l2qh9BZxuORn5y7h03",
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
  "number": 30,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 57650,
    "output_tokens": 9096,
    "total_tokens": 66746,
    "provider_total_tokens": 66746,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 57533,
    "cache_write_input_tokens": 116
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 95.03159143500125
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
              "request_id": "vat-group-clarification-guide-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل تقديم طلب التوضيح الضريبي الخاص في الإمارات\\n## مع التركيز على مجموعة ضريبة القيمة المضافة\\n\\n> **المصدر:** دليل التوضيحات الخاصة — إجراءات ضريبية TPGPC1، يوليو 2026  \\n> **الجهة:** الهيئة الاتحادية للضرائب، دولة الإمارات العربية المتحدة  \\n> **حالة هذا الدليل:** إرشادي لأغراض الفهم فحسب؛ ليس مشورة قانونية أو ضريبية، ولا يُغني عن مراجعة النص التشريعي ذي الصلة.\\n\\n---\\n\\n## 1. ما هو التوضيح الخاص؟\\n\\nالتوضيح الخاص هو **مستند رسمي مختوم وموقَّع** من المدير العام للهيئة الاتحادية للضرائب أو من يفوّضه، يصدر ردًّا على طلب يقدمه شخص محدد بشأن المعاملة الضريبية لمعاملات محددة. يعتمد ردّ الهيئة **فقط** على المعلومات والمستندات التي يقدمها مُقدِّم الطلب، ولن تتحقق الهيئة من صحة الحقائق المذكورة.\\n\\n---\\n\\n## 2. من يُقدِّم الطلب ومن أي حساب؟\\n\\n### 2.1 الحالة العامة\\nيجوز لأي **شخص** (طبيعي أو اعتباري) يسعى إلى توضيح مسألة ضريبية يحيط بها الشك أن يتقدم بطلب، شريطة استيفاء معايير الأهلية.\\n\\n### 2.2 مجموعة ضريبة القيمة المضافة — القاعدة الأساسية\\nتتطلب المجموعة الضريبية اشتراطات خاصة:\\n\\n| الشرط | التفصيل |\\n|---|---|\\n| **من يُقدِّم** | العضو الممثل للمجموعة الضريبية لضريبة القيمة المضافة فحسب |\\n| **الحساب المستخدَم** | حساب المجموعة الضريبية على منصة إمارات تاكس |\\n| **رقم التسجيل** | رقم التسجيل الضريبي الخاص بالمجموعة |\\n| **ما هو محظور** | تقديم الطلب من حساب العضو الممثل الشخصي أو من حساب أي عضو آخر |\\n\\n> **سبب القيد:** لأن التوضيح يتعلق بالمجموعة كوحدة ضريبية واحدة، فلا يمثلها إلا عضوها الممثل عبر حسابها الموحَّد.\\n\\n### 2.3 مزج مجموعة ضريبة القيمة المضافة مع ضريبة الشركات\\nلا يجوز للعضو الممثل لمجموعة ضريبة القيمة المضافة التقدم بطلب توضيح يخص **ضريبة الشركات** بشأن عضو في مجموعته، **إلا** إذا كان الأشخاص أنفسهم جزءًا من مجموعة ضريبة الشركات ذاتها وكان مُقدِّم الطلب هو الشركة الأم لتلك المجموعة. والعكس صحيح.\\n\\n### 2.4 الوكيل الضريبي والممثل القانوني\\n- يجوز للوكيل الضريبي المسجَّل لدى الهيئة **لنوع الضريبة المحدد** التقدم بالطلب نيابةً عن دافع الضريبة.\\n- يجب أن يتضمن الطلب اسم دافع الضريبة ورقم تسجيله الضريبي، ويُقدَّم باسمه.\\n- **لا تُقبَل** طلبات مستشاري الضرائب أو أي شخص ليس وكيلًا ضريبيًّا مسجَّلًا أو ممثلًا قانونيًّا.\\n\\n### 2.5 التقديم المشترك الاستثنائي\\nفي حالات استثنائية يجوز لأكثر من شخص تقديم طلب مشترك إذا كانوا أطرافًا في ذات المعاملة واتفقوا على المعلومات الواقعية؛ تقيّم الهيئة كل حالة على حدة.\\n\\n---\\n\\n## 3. المسائل المؤهلة للتوضيح\\n\\nيجوز التقدم بطلب توضيح **فقط** إذا توافرت جميع الشروط الأربعة الآتية:\\n\\n1. **نطاق الضريبة:** يتعلق الطلب بالضرائب الاتحادية أو الغرامات الإدارية ذات الصلة (لكن ليس طلب الإعفاء منها).\\n2. **تحديد نوع الضريبة:** يشير الطلب بوضوح إلى نوع الضريبة.\\n3. **الخصوصية الشخصية:** يتعلق الطلب بالتشريعات الضريبية كما تنطبق على الحقائق والظروف الخاصة بمُقدِّم الطلب ذاته (لا بطرف ثالث).\\n4. **اكتمال المعلومات:** يتضمن الطلب جميع المعلومات ذات الصلة التي تحتاجها الهيئة للبت في المعاملة الضريبية الصحيحة.\\n\\n---\\n\\n## 4. أسباب الرفض\\n\\n### 4.1 رفض وجوبي (يتعين على الهيئة الرفض)\\n\\n#### أ) مُقدِّم الطلب غير مؤهل\\n- تقديم الطلب دون إثبات التخويل اللازم.\\n- وكيل ضريبي / ممثل قانوني لم يُدرج بيانات دافع الضريبة (الاسم ورقم التسجيل).\\n- وكيل ضريبي غير مسجَّل للهيئة لنوع الضريبة المحدد في الطلب.\\n- شخص غير مسجَّل لضريبة الشركات (إلا لمسائل التسجيل أو الأشخاص المعفيين).\\n- تقديم الطلب باسم شخص طبيعي بينما يتعلق بشخص اعتباري.\\n- **في حالة المجموعة الضريبية:** تقديم الطلب من عضو في المجموعة غير العضو الممثل / الشركة الأم، عبر حساب إمارات تاكس ورقم التسجيل الضريبي الخاص بالمجموعة.\\n- مستشار ضريبي أو أي شخص آخر غير مسجَّل كوكيل ضريبي وغير معيَّن ممثلًا قانونيًّا.\\n\\n#### ب) مسائل خارج نطاق التوضيح\\nترفض الهيئة وجوبًا الطلبات المتعلقة بـ:\\n- الاستثناءات الإدارية.\\n- تقسيط الغرامات الإدارية والإعفاء منها.\\n- اتفاقيات التسعير المسبقة (غير الأحادية المحلية).\\n- تجزئة ضريبة المدخلات (آلية خاصة أو نسبة استرداد محددة).\\n- شهادة نشاط تجاري.\\n- مسائل تقنية المعلومات.\\n- الحد الأدنى للضريبة التكميلية المحلية المؤهلة (ما عدا استفسارات التسجيل، حتى إعلان الهيئة المرتقب في الربع الرابع 2026).\\n- إعادة النظر ومراجعة التقييم الضريبي.\\n- شهادة الموطن الضريبي (ما عدا مسألة الأهلية للحصول عليها).\\n\\n#### ج) عدم الرد على طلب المعلومات الإضافية\\nإذا طلبت الهيئة معلومات إضافية ولم يُقدِّمها مُقدِّم الطلب خلال **40 يوم عمل** من تاريخ الطلب، يُرفَض الطلب تلقائيًّا. (السبب: تعذّر الهيئة من الفصل في المسألة دون المعلومات الكاملة.)\\n\\n### 4.2 رفض جوازي (يجوز للهيئة الرفض)\\n\\n#### أ) طلبات غير مكتملة أو غير صحيحة\\n- لم تُقدَّم جميع المعلومات ذات الصلة.\\n- غياب التحليل الفني الضريبي الكافي أو التحليل البديل.\\n- غياب المستندات الداعمة (عقود، فواتير، مراسلات...).\\n- حقول غير مكتملة في النموذج أو تكرار ذات الردود.\\n- تناقض بين النموذج والمستندات المرفقة.\\n- الطلب لا يتعلق بنوع الضريبة الصحيح.\\n\\n#### ب) لا توجد مسألة حقيقية يحيط بها الشك\\n- المسألة سبق توضيحها في دليل إرشادي أو توضيح عام.\\n- صدر سابقًا توضيح عن الهيئة لذات مُقدِّم الطلب بشأن ذات المسألة.\\n- الطلب يسعى فقط إلى تأكيد الموقف الضريبي دون وجود شك حقيقي.\\n\\n#### ج) حالات التدقيق والتقييم\\n- صدر تقييم ضريبي مسبقًا بشأن ذات المسألة لذات مُقدِّم الطلب.\\n- مُقدِّم الطلب يخضع لتدقيق/تقييم/تفتيش ضريبي ومحل الطلب هو ذات الموضوع الخاضع للتدقيق.\\n\\n#### د) حالات أخرى\\n- الطلب يستند إلى سيناريو افتراضي لم يُنظر فيه بجدية.\\n- مُقدِّم الطلب يسعى إلى مشورة ضريبية لا توضيح مسألة محددة.\\n- الطلب يطلب تأكيد مسألة واقعية لا تُثبَت إلا بتدقيق ضريبي.\\n- الطلب يطلب تأكيد استيفاء معيار السعر المحايد (يقتضي اتفاقية تسعير مسبقة).\\n- الطلب يتعلق بأكثر من ضريبة واحدة لكنه يتناول **مسائل مختلفة** لا مسألة واحدة مشتركة (يستوجب تقديم طلبَين منفصلَين).\\n- الطلب يتعلق بعملية إدارية (تعديل بيانات تسجيل، كيفية تقديم طلب إعفاء...إلخ).\\n- الطلب يثير شبهة تخطيط ضريبي أو تجنّب أو تهرّب.\\n\\n> **ملاحظة مهمة:** في حالة الرفض لا تُردّ الرسوم إلا في الاستثناءات الواردة في القسم 6.\\n\\n---\\n\\n## 5. الرسوم\\n\\n| الحالة | الرسم |\\n|---|---|\\n| طلب يتعلق بـ **نوع ضريبة واحد** | 1,500 درهم لكل طلب |\\n| طلب يتعلق بـ **أكثر من نوع ضريبة** | 2,250 درهم لكل طلب |\\n\\n- الرسوم **غير قابلة للاسترداد** إلا في الحالات الاستثنائية المبينة أدناه.\\n- السداد عبر منصة إمارات تاكس ببطاقة مصرفية صالحة فحسب.\\n\\n> **أساس الرسوم:** قرار مجلس الوزراء رقم (65) لسنة 2020 بشأن رسوم الخدمات.\\n\\n---\\n\\n## 6. عملية تقديم الطلب خطوة بخطوة\\n\\n### 6.1 الدخول إلى المنصة\\n1. تقديم الطلب **عبر منصة إمارات تاكس حصرًا** — لا تُقبَل أي قناة أخرى.\\n2. تسجيل الدخول إلى الحساب الشخصي (أو حساب المجموعة الضريبية عند الاقتضاء).\\n3. اختيار خانة \\\"طلب توضيح ضريبي\\\".\\n\\n### 6.2 اللغة\\nيُقدَّم الطلب **بالعربية أو بالإنجليزية**. يُصدَر التوضيح **بذات لغة الطلب** — اختَر اللغة قبل البدء لأن لغة الطلب تحكم لغة الرد مباشرةً.\\n\\n### 6.3 محتوى النموذج والمستندات المطلوبة\\nيجب تعبئة جميع الحقول الإلزامية وإرفاق:\\n- **خطاب توضيحي** يتضمن أربعة أقسام:\\n  1. المعلومات الأساسية (الوقائع الكاملة، وصف المعاملة، تحديد الأطراف).\\n  2. الطلب (أسئلة محددة مرقَّمة، لا أسئلة عامة).\\n  3. التشريعات والإرشادات التي نُظِر فيها (مواد وبنود وأدلة الهيئة ذات الصلة).\\n  4. التحليل الفني والتقييم (موقف مُقدِّم الطلب + تحليل المعاملة الضريبية البديلة).\\n- **أدلة مستندية:** عقود، فواتير، مراسلات...\\n- **أي مشورة ضريبية** تلقّاها مُقدِّم الطلب من أطراف ثالثة.\\n\\n> **عند تعدد الضرائب:** يجب تقديم المستندات لكل نوع ضريبة على حدة.\\n\\n### 6.4 تنسيقات الرفع وحجم الملفات\\nتُقبَل الصيغ: Excel، JPEG، JPG، PDF، PNG.  \\nالحد الأقصى **5 ميجا بايت للملف الواحد**.\\n\\n### 6.5 المسودة وموعد التقديم النهائي\\nيجوز حفظ مسودات من الطلب، لكن يجب **تقديمه نهائيًّا خلال 40 يوم عمل** من تاريخ بدء العملية على المنصة — وإلا يُغلَق الطلب تلقائيًّا. (السبب: ضمان حداثة البيانات وسلامة الإجراء.)\\n\\n### 6.6 استلام الطلبات بعد الساعة 3 مساءً\\nالطلبات المستلَمة **بعد الساعة 3:00 مساءً** تُعامَل كأنها وردت في يوم العمل التالي.\\n\\n### 6.7 الرقم المرجعي\\nبعد التقديم والسداد، تصدر الهيئة **رقمًا مرجعيًّا خاصًّا** يجب ذكره في جميع المراسلات المتعلقة بالطلب.\\n\\n---\\n\\n## 7. ما بعد التقديم: مراجعة الأهلية والرد\\n\\n### 7.1 فحص الأهلية\\nتراجع الهيئة الطلب للتحقق من أهلية مُقدِّمه وعدم انطباق أسباب الرفض الوجوبي والجوازي. إن رُفِض الطلب أُخطِر مُقدِّمه بالأسباب.\\n\\n### 7.2 طلب المعلومات الإضافية\\nإذا قَبِلت الهيئة الطلب يجوز لها طلب معلومات إضافية. يجب على مُقدِّم الطلب تقديمها خلال **40 يوم عمل** من تاريخ الطلب، وإلا يُرفَض الطلب.\\n\\n### 7.3 إصدار التوضيح\\n- تُصدِر الهيئة التوضيح خلال **60 يوم عمل** من تاريخ استلام الطلب.\\n- إذا طُلِبت معلومات إضافية، تُحتسَب المدة من تاريخ استلام تلك المعلومات.\\n- في المسائل المعقدة التي تستلزم استشارة جهات أخرى، يجوز للهيئة طلب تمديد المهلة.\\n\\n### 7.4 عند تعدد الضرائب في طلب واحد\\nتُصدَر **توضيحات منفصلة** لكل نوع ضريبة يشمله الطلب، وإن كانت برسم واحد (2,250 درهم).\\n\\n---\\n\\n## 8. حدود الاعتماد على التوضيح الصادر\\n\\n### 8.1 النطاق الشخصي\\nينطبق التوضيح **فقط** على مُقدِّم الطلب المحدد فيما يخص الأسئلة المحددة بناءً على الحقائق المُقدَّمة. لا يجوز لأي شخص آخر الاعتماد عليه.\\n\\n### 8.2 الإلزامية الإدارية\\nتعتبر الهيئة نفسها **ملزَمة إداريًّا** باتباع الموقف الوارد في التوضيح **إذا كانت الظروف الواقعية متطابقة جوهريًّا** مع ما نُصَّ عليه في الطلب.\\n\\n### 8.3 حالات البطلان من الأساس\\nيُعامَل التوضيح كأنه لم يُصدَر في الحالات الآتية:\\n- حقائق الطلب تختلف عن المعاملة التي نُفِّذت فعلًا.\\n- وجود احتيال أو تحريف أو إخفاء حقيقة جوهرية.\\n- عدم استيفاء أو تنفيذ شرط أو افتراض نصّت عليه الهيئة في التوضيح.\\n\\n### 8.4 حالات التوقف عن العمل\\nيتوقف العمل بالتوضيح إذا:\\n- أُلغِي أو عُدِّل التشريع الضريبي الذي بُنِي عليه.\\n- صدر لاحقًا توضيح عام أو دليل إرشادي يتضمن موقفًا معدَّلًا.\\n\\n> **تنبيه:** في هذه الحالات لا تلتزم الهيئة بإخطار مُقدِّم الطلب أو نشر إشعار بالتعديل. **تقع على مُقدِّم الطلب** مسؤولية متابعة التغييرات في القوانين والإرشادات المنشورة على موقع الهيئة.\\n\\n### 8.5 السحب الرسمي للتوضيح من قِبَل الهيئة\\nيجوز للهيئة سحب التوضيح؛ وفي هذه الحالة يجوز لمُقدِّم الطلب الاعتماد عليه **حتى تاريخ سريان السحب** فحسب. إذا أصدرت الهيئة توضيحًا لاحقًا للمُقدِّم ذاته بشأن ذات الموضوع، يحلّ التوضيح الجديد محل السابق اعتبارًا من التاريخ المحدد فيه.\\n\\n### 8.6 عدم الموافقة على التوضيح الصادر\\nالتوضيح **ليس قرارًا رسميًّا** صادرًا عن الهيئة، وبالتالي لا يخضع لإجراءات تسوية النزاعات، ولا يجوز طلب إعادة النظر فيه أو مراجعته. غير أنه يجوز تقديم طلب توضيح جديد إذا اختلفت الظروف الواقعية جوهريًّا أو توفّرت معلومات جديدة قد تغيّر النتيجة.\\n\\n---\\n\\n## 9. الرسوم وآلية الاسترداد\\n\\n### 9.1 متى تُستردّ الرسوم تلقائيًّا؟\\nتُردّ الرسوم تلقائيًّا (دون حاجة إلى طلب منفصل) إذا قرّرت الهيئة عدم إصدار التوضيح وتحقّقت إحدى الحالات الست الآتية:\\n\\n1. **سحب الطلب خلال يومَي عمل** من تاريخ تقديمه.\\n2. مُقدِّم الطلب غير مسجَّل لضريبة الشركات وطلبه يتعلق بمسألة أخرى غير التسجيل.\\n3. مُقدِّم الطلب **يخضع للتدقيق الضريبي** وقت تقديم الطلب.\\n4. الطلب يتعلق **بإجراءات تنفيذ قرار** صادر عن الهيئة.\\n5. الطلب **مكرَّر** لطلب آخر قدّمه ذات الشخص بذات الموضوع وذات المستندات والهيئة تعمل على الآخر بالفعل.\\n6. موضوع الطلب تقوم الهيئة بالتنسيق مع وزارة المالية بشأنه **لتعديل التشريعات** — يجوز إعادة الطلب بعد التعديل.\\n\\n### 9.2 مقدار المبلغ المُستردّ\\n\\n| الحالة | المبلغ المُستردّ |\\n|---|---|\\n| طلب ضريبة واحدة + لن يُصدَر أي توضيح | 1,500 درهم (كامل الرسم) |\\n| طلب أكثر من ضريبة + لن يُصدَر أي توضيح | 2,250 درهم (كامل الرسم) |\\n| طلب أكثر من ضريبة + صدر توضيح لضريبة واحدة فحسب | 750 درهم (الفرق بين 2,250 و1,500) |\\n| طلب أكثر من نوعَين + صدر توضيحان | لا يُستردّ شيء |\\n\\n### 9.3 متى لا تُستردّ الرسوم؟\\n- الطلب يتناول مسألة سبق توضيحها في دليل عام.\\n- السحب بعد مضي أكثر من يومَي عمل.\\n- الرفض لأي سبب آخر غير الحالات الست المذكورة أعلاه.\\n\\n---\\n\\n## 10. اختلاف الرد عند تعدد الضرائب\\n\\n| وجه المقارنة | ضريبة واحدة | أكثر من ضريبة — مسألة مشتركة | أكثر من ضريبة — مسائل مختلفة |\\n|---|---|---|---|\\n| **الرسم** | 1,500 درهم | 2,250 درهم | طلبَان منفصلَان: 1,500 × 2 |\\n| **عدد التوضيحات الصادرة** | توضيح واحد | توضيح منفصل لكل نوع ضريبة | توضيح لكل طلب |\\n| **المستندات المطلوبة** | للضريبة المعنية | لكل نوع ضريبة | لكل طلب على حدة |\\n| **الاسترداد الجزئي** | لا ينطبق | 750 درهم إذا صدر توضيح لواحدة فقط | لا ينطبق |\\n\\n---\\n\\n## 11. الأخطاء الشائعة التي تؤدي إلى الرفض\\n\\n1. تقديم الطلب باسم شخص طبيعي بينما يتعلق بشخص اعتباري.\\n2. تقديم الطلب من عضو في المجموعة الضريبية غير العضو الممثل (لضريبة القيمة المضافة) أو الشركة الأم (لضريبة الشركات).\\n3. التقديم من مستشار ضريبي غير مسجَّل كوكيل ضريبي.\\n4. عدم اكتمال نماذج الطلب أو الاكتفاء بالإشارة إلى خطاب مرفق.\\n5. غياب الخطاب التوضيحي أو نقص التحليل الفني البديل.\\n6. تناقض المعلومات بين النموذج والخطاب والمستندات.\\n7. الاستناد إلى قوانين ضريبية غير إماراتية.\\n8. تقديم الطلب لطلب استثناءات أو استرداد ضريبة أو إعفاءات إدارية.\\n9. المطالبة بتأكيد مسائل سبق للهيئة توضيحها.\\n10. عدم تحديد مسألة يحيط بها الشك بوضوح.\\n\\n---\\n\\n## 12. المراجع التشريعية الأساسية\\n\\n- المرسوم بقانون اتحادي رقم (8) لسنة 2017 — ضريبة القيمة المضافة.\\n- المرسوم بقانون اتحادي رقم (28) لسنة 2022 — قانون الإجراءات الضريبية.\\n- قرار مجلس الوزراء رقم (65) لسنة 2020 — رسوم خدمات الهيئة.\\n- قرار الهيئة رقم (5) لسنة 2021 (المحدَّث بقرار رقم 2 لسنة 2025 ثم رقم 2 لسنة 2026) — سياسة إصدار التوضيحات.\\n- قرار الهيئة رقم (5) لسنة 2024 — ردّ رسوم طلبات التوضيحات الخاصة.\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"_source\\\": \\\"AE-PRIVATE-CLARIFICATIONS — التوضيحات الخاصة TPGPC1، يوليو 2026\\\",\\n  \\\"_note\\\": \\\"القيم العددية مستقاة من النص الصريح للمصدر؛ الحقول الصفرية unknown_inputs تعكس غياب دليل نصي لتلك القيم في الوثيقة المتاحة.\\\",\\n\\n  \\\"scope\\\": \\\"vat_group\\\",\\n\\n  \\\"single_tax_fee_aed\\\": 1500,\\n  \\\"multi_tax_fee_aed\\\": 2250,\\n  \\\"partial_refund_aed\\\": 750,\\n\\n  \\\"draft_deadline_workdays\\\": 40,\\n  \\\"information_reply_workdays\\\": 40,\\n  \\\"response_workdays\\\": 60,\\n  \\\"withdrawal_refund_window_workdays\\\": 2,\\n\\n  \\\"upload_limit_mb\\\": 5,\\n\\n  \\\"request_language_controls_answer\\\": true,\\n\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_identity\\\": null,\\n    \\\"tax_group_membership\\\": null,\\n    \\\"designated_entity\\\": null,\\n    \\\"facts_and_documents\\\": null,\\n    \\\"later_scope_announcement\\\": null\\n  }\\n}\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_FGSqp17C1QLqKE72lTPqeZ",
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
    "cacheReadInputTokenCount": 57533,
    "cacheReadInputTokens": 57533,
    "cacheWriteInputTokenCount": 116,
    "cacheWriteInputTokens": 116,
    "inputTokens": 1,
    "outputTokens": 9096,
    "serverToolUsage": {},
    "totalTokens": 66746
  },
  "metrics": {
    "latencyMs": 94521
  }
}
```

## API call 31

[Full submitted request](api_calls/031.request.json) · [Native provider response](api_calls/031.response.json)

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

59 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "request_id": "vat-group-clarification-guide-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل تقديم طلب التوضيح الضريبي الخاص في الإمارات\\n## مع التركيز على مجموعة ضريبة القيمة المضافة\\n\\n> **المصدر:** دليل التوضيحات الخاصة — إجراءات ضريبية TPGPC1، يوليو 2026  \\n> **الجهة:** الهيئة الاتحادية للضرائب، دولة الإمارات العربية المتحدة  \\n> **حالة هذا الدليل:** إرشادي لأغراض الفهم فحسب؛ ليس مشورة قانونية أو ضريبية، ولا يُغني عن مراجعة النص التشريعي ذي الصلة.\\n\\n---\\n\\n## 1. ما هو التوضيح الخاص؟\\n\\nالتوضيح الخاص هو **مستند رسمي مختوم وموقَّع** من المدير العام للهيئة الاتحادية للضرائب أو من يفوّضه، يصدر ردًّا على طلب يقدمه شخص محدد بشأن المعاملة الضريبية لمعاملات محددة. يعتمد ردّ الهيئة **فقط** على المعلومات والمستندات التي يقدمها مُقدِّم الطلب، ولن تتحقق الهيئة من صحة الحقائق المذكورة.\\n\\n---\\n\\n## 2. من يُقدِّم الطلب ومن أي حساب؟\\n\\n### 2.1 الحالة العامة\\nيجوز لأي **شخص** (طبيعي أو اعتباري) يسعى إلى توضيح مسألة ضريبية يحيط بها الشك أن يتقدم بطلب، شريطة استيفاء معايير الأهلية.\\n\\n### 2.2 مجموعة ضريبة القيمة المضافة — القاعدة الأساسية\\nتتطلب المجموعة الضريبية اشتراطات خاصة:\\n\\n| الشرط | التفصيل |\\n|---|---|\\n| **من يُقدِّم** | العضو الممثل للمجموعة الضريبية لضريبة القيمة المضافة فحسب |\\n| **الحساب المستخدَم** | حساب المجموعة الضريبية على منصة إمارات تاكس |\\n| **رقم التسجيل** | رقم التسجيل الضريبي الخاص بالمجموعة |\\n| **ما هو محظور** | تقديم الطلب من حساب العضو الممثل الشخصي أو من حساب أي عضو آخر |\\n\\n> **سبب القيد:** لأن التوضيح يتعلق بالمجموعة كوحدة ضريبية واحدة، فلا يمثلها إلا عضوها الممثل عبر حسابها الموحَّد.\\n\\n### 2.3 مزج مجموعة ضريبة القيمة المضافة مع ضريبة الشركات\\nلا يجوز للعضو الممثل لمجموعة ضريبة القيمة المضافة التقدم بطلب توضيح يخص **ضريبة الشركات** بشأن عضو في مجموعته، **إلا** إذا كان الأشخاص أنفسهم جزءًا من مجموعة ضريبة الشركات ذاتها وكان مُقدِّم الطلب هو الشركة الأم لتلك المجموعة. والعكس صحيح.\\n\\n### 2.4 الوكيل الضريبي والممثل القانوني\\n- يجوز للوكيل الضريبي المسجَّل لدى الهيئة **لنوع الضريبة المحدد** التقدم بالطلب نيابةً عن دافع الضريبة.\\n- يجب أن يتضمن الطلب اسم دافع الضريبة ورقم تسجيله الضريبي، ويُقدَّم باسمه.\\n- **لا تُقبَل** طلبات مستشاري الضرائب أو أي شخص ليس وكيلًا ضريبيًّا مسجَّلًا أو ممثلًا قانونيًّا.\\n\\n### 2.5 التقديم المشترك الاستثنائي\\nفي حالات استثنائية يجوز لأكثر من شخص تقديم طلب مشترك إذا كانوا أطرافًا في ذات المعاملة واتفقوا على المعلومات الواقعية؛ تقيّم الهيئة كل حالة على حدة.\\n\\n---\\n\\n## 3. المسائل المؤهلة للتوضيح\\n\\nيجوز التقدم بطلب توضيح **فقط** إذا توافرت جميع الشروط الأربعة الآتية:\\n\\n1. **نطاق الضريبة:** يتعلق الطلب بالضرائب الاتحادية أو الغرامات الإدارية ذات الصلة (لكن ليس طلب الإعفاء منها).\\n2. **تحديد نوع الضريبة:** يشير الطلب بوضوح إلى نوع الضريبة.\\n3. **الخصوصية الشخصية:** يتعلق الطلب بالتشريعات الضريبية كما تنطبق على الحقائق والظروف الخاصة بمُقدِّم الطلب ذاته (لا بطرف ثالث).\\n4. **اكتمال المعلومات:** يتضمن الطلب جميع المعلومات ذات الصلة التي تحتاجها الهيئة للبت في المعاملة الضريبية الصحيحة.\\n\\n---\\n\\n## 4. أسباب الرفض\\n\\n### 4.1 رفض وجوبي (يتعين على الهيئة الرفض)\\n\\n#### أ) مُقدِّم الطلب غير مؤهل\\n- تقديم الطلب دون إثبات التخويل اللازم.\\n- وكيل ضريبي / ممثل قانوني لم يُدرج بيانات دافع الضريبة (الاسم ورقم التسجيل).\\n- وكيل ضريبي غير مسجَّل للهيئة لنوع الضريبة المحدد في الطلب.\\n- شخص غير مسجَّل لضريبة الشركات (إلا لمسائل التسجيل أو الأشخاص المعفيين).\\n- تقديم الطلب باسم شخص طبيعي بينما يتعلق بشخص اعتباري.\\n- **في حالة المجموعة الضريبية:** تقديم الطلب من عضو في المجموعة غير العضو الممثل / الشركة الأم، عبر حساب إمارات تاكس ورقم التسجيل الضريبي الخاص بالمجموعة.\\n- مستشار ضريبي أو أي شخص آخر غير مسجَّل كوكيل ضريبي وغير معيَّن ممثلًا قانونيًّا.\\n\\n#### ب) مسائل خارج نطاق التوضيح\\nترفض الهيئة وجوبًا الطلبات المتعلقة بـ:\\n- الاستثناءات الإدارية.\\n- تقسيط الغرامات الإدارية والإعفاء منها.\\n- اتفاقيات التسعير المسبقة (غير الأحادية المحلية).\\n- تجزئة ضريبة المدخلات (آلية خاصة أو نسبة استرداد محددة).\\n- شهادة نشاط تجاري.\\n- مسائل تقنية المعلومات.\\n- الحد الأدنى للضريبة التكميلية المحلية المؤهلة (ما عدا استفسارات التسجيل، حتى إعلان الهيئة المرتقب في الربع الرابع 2026).\\n- إعادة النظر ومراجعة التقييم الضريبي.\\n- شهادة الموطن الضريبي (ما عدا مسألة الأهلية للحصول عليها).\\n\\n#### ج) عدم الرد على طلب المعلومات الإضافية\\nإذا طلبت الهيئة معلومات إضافية ولم يُقدِّمها مُقدِّم الطلب خلال **40 يوم عمل** من تاريخ الطلب، يُرفَض الطلب تلقائيًّا. (السبب: تعذّر الهيئة من الفصل في المسألة دون المعلومات الكاملة.)\\n\\n### 4.2 رفض جوازي (يجوز للهيئة الرفض)\\n\\n#### أ) طلبات غير مكتملة أو غير صحيحة\\n- لم تُقدَّم جميع المعلومات ذات الصلة.\\n- غياب التحليل الفني الضريبي الكافي أو التحليل البديل.\\n- غياب المستندات الداعمة (عقود، فواتير، مراسلات...).\\n- حقول غير مكتملة في النموذج أو تكرار ذات الردود.\\n- تناقض بين النموذج والمستندات المرفقة.\\n- الطلب لا يتعلق بنوع الضريبة الصحيح.\\n\\n#### ب) لا توجد مسألة حقيقية يحيط بها الشك\\n- المسألة سبق توضيحها في دليل إرشادي أو توضيح عام.\\n- صدر سابقًا توضيح عن الهيئة لذات مُقدِّم الطلب بشأن ذات المسألة.\\n- الطلب يسعى فقط إلى تأكيد الموقف الضريبي دون وجود شك حقيقي.\\n\\n#### ج) حالات التدقيق والتقييم\\n- صدر تقييم ضريبي مسبقًا بشأن ذات المسألة لذات مُقدِّم الطلب.\\n- مُقدِّم الطلب يخضع لتدقيق/تقييم/تفتيش ضريبي ومحل الطلب هو ذات الموضوع الخاضع للتدقيق.\\n\\n#### د) حالات أخرى\\n- الطلب يستند إلى سيناريو افتراضي لم يُنظر فيه بجدية.\\n- مُقدِّم الطلب يسعى إلى مشورة ضريبية لا توضيح مسألة محددة.\\n- الطلب يطلب تأكيد مسألة واقعية لا تُثبَت إلا بتدقيق ضريبي.\\n- الطلب يطلب تأكيد استيفاء معيار السعر المحايد (يقتضي اتفاقية تسعير مسبقة).\\n- الطلب يتعلق بأكثر من ضريبة واحدة لكنه يتناول **مسائل مختلفة** لا مسألة واحدة مشتركة (يستوجب تقديم طلبَين منفصلَين).\\n- الطلب يتعلق بعملية إدارية (تعديل بيانات تسجيل، كيفية تقديم طلب إعفاء...إلخ).\\n- الطلب يثير شبهة تخطيط ضريبي أو تجنّب أو تهرّب.\\n\\n> **ملاحظة مهمة:** في حالة الرفض لا تُردّ الرسوم إلا في الاستثناءات الواردة في القسم 6.\\n\\n---\\n\\n## 5. الرسوم\\n\\n| الحالة | الرسم |\\n|---|---|\\n| طلب يتعلق بـ **نوع ضريبة واحد** | 1,500 درهم لكل طلب |\\n| طلب يتعلق بـ **أكثر من نوع ضريبة** | 2,250 درهم لكل طلب |\\n\\n- الرسوم **غير قابلة للاسترداد** إلا في الحالات الاستثنائية المبينة أدناه.\\n- السداد عبر منصة إمارات تاكس ببطاقة مصرفية صالحة فحسب.\\n\\n> **أساس الرسوم:** قرار مجلس الوزراء رقم (65) لسنة 2020 بشأن رسوم الخدمات.\\n\\n---\\n\\n## 6. عملية تقديم الطلب خطوة بخطوة\\n\\n### 6.1 الدخول إلى المنصة\\n1. تقديم الطلب **عبر منصة إمارات تاكس حصرًا** — لا تُقبَل أي قناة أخرى.\\n2. تسجيل الدخول إلى الحساب الشخصي (أو حساب المجموعة الضريبية عند الاقتضاء).\\n3. اختيار خانة \\\"طلب توضيح ضريبي\\\".\\n\\n### 6.2 اللغة\\nيُقدَّم الطلب **بالعربية أو بالإنجليزية**. يُصدَر التوضيح **بذات لغة الطلب** — اختَر اللغة قبل البدء لأن لغة الطلب تحكم لغة الرد مباشرةً.\\n\\n### 6.3 محتوى النموذج والمستندات المطلوبة\\nيجب تعبئة جميع الحقول الإلزامية وإرفاق:\\n- **خطاب توضيحي** يتضمن أربعة أقسام:\\n  1. المعلومات الأساسية (الوقائع الكاملة، وصف المعاملة، تحديد الأطراف).\\n  2. الطلب (أسئلة محددة مرقَّمة، لا أسئلة عامة).\\n  3. التشريعات والإرشادات التي نُظِر فيها (مواد وبنود وأدلة الهيئة ذات الصلة).\\n  4. التحليل الفني والتقييم (موقف مُقدِّم الطلب + تحليل المعاملة الضريبية البديلة).\\n- **أدلة مستندية:** عقود، فواتير، مراسلات...\\n- **أي مشورة ضريبية** تلقّاها مُقدِّم الطلب من أطراف ثالثة.\\n\\n> **عند تعدد الضرائب:** يجب تقديم المستندات لكل نوع ضريبة على حدة.\\n\\n### 6.4 تنسيقات الرفع وحجم الملفات\\nتُقبَل الصيغ: Excel، JPEG، JPG، PDF، PNG.  \\nالحد الأقصى **5 ميجا بايت للملف الواحد**.\\n\\n### 6.5 المسودة وموعد التقديم النهائي\\nيجوز حفظ مسودات من الطلب، لكن يجب **تقديمه نهائيًّا خلال 40 يوم عمل** من تاريخ بدء العملية على المنصة — وإلا يُغلَق الطلب تلقائيًّا. (السبب: ضمان حداثة البيانات وسلامة الإجراء.)\\n\\n### 6.6 استلام الطلبات بعد الساعة 3 مساءً\\nالطلبات المستلَمة **بعد الساعة 3:00 مساءً** تُعامَل كأنها وردت في يوم العمل التالي.\\n\\n### 6.7 الرقم المرجعي\\nبعد التقديم والسداد، تصدر الهيئة **رقمًا مرجعيًّا خاصًّا** يجب ذكره في جميع المراسلات المتعلقة بالطلب.\\n\\n---\\n\\n## 7. ما بعد التقديم: مراجعة الأهلية والرد\\n\\n### 7.1 فحص الأهلية\\nتراجع الهيئة الطلب للتحقق من أهلية مُقدِّمه وعدم انطباق أسباب الرفض الوجوبي والجوازي. إن رُفِض الطلب أُخطِر مُقدِّمه بالأسباب.\\n\\n### 7.2 طلب المعلومات الإضافية\\nإذا قَبِلت الهيئة الطلب يجوز لها طلب معلومات إضافية. يجب على مُقدِّم الطلب تقديمها خلال **40 يوم عمل** من تاريخ الطلب، وإلا يُرفَض الطلب.\\n\\n### 7.3 إصدار التوضيح\\n- تُصدِر الهيئة التوضيح خلال **60 يوم عمل** من تاريخ استلام الطلب.\\n- إذا طُلِبت معلومات إضافية، تُحتسَب المدة من تاريخ استلام تلك المعلومات.\\n- في المسائل المعقدة التي تستلزم استشارة جهات أخرى، يجوز للهيئة طلب تمديد المهلة.\\n\\n### 7.4 عند تعدد الضرائب في طلب واحد\\nتُصدَر **توضيحات منفصلة** لكل نوع ضريبة يشمله الطلب، وإن كانت برسم واحد (2,250 درهم).\\n\\n---\\n\\n## 8. حدود الاعتماد على التوضيح الصادر\\n\\n### 8.1 النطاق الشخصي\\nينطبق التوضيح **فقط** على مُقدِّم الطلب المحدد فيما يخص الأسئلة المحددة بناءً على الحقائق المُقدَّمة. لا يجوز لأي شخص آخر الاعتماد عليه.\\n\\n### 8.2 الإلزامية الإدارية\\nتعتبر الهيئة نفسها **ملزَمة إداريًّا** باتباع الموقف الوارد في التوضيح **إذا كانت الظروف الواقعية متطابقة جوهريًّا** مع ما نُصَّ عليه في الطلب.\\n\\n### 8.3 حالات البطلان من الأساس\\nيُعامَل التوضيح كأنه لم يُصدَر في الحالات الآتية:\\n- حقائق الطلب تختلف عن المعاملة التي نُفِّذت فعلًا.\\n- وجود احتيال أو تحريف أو إخفاء حقيقة جوهرية.\\n- عدم استيفاء أو تنفيذ شرط أو افتراض نصّت عليه الهيئة في التوضيح.\\n\\n### 8.4 حالات التوقف عن العمل\\nيتوقف العمل بالتوضيح إذا:\\n- أُلغِي أو عُدِّل التشريع الضريبي الذي بُنِي عليه.\\n- صدر لاحقًا توضيح عام أو دليل إرشادي يتضمن موقفًا معدَّلًا.\\n\\n> **تنبيه:** في هذه الحالات لا تلتزم الهيئة بإخطار مُقدِّم الطلب أو نشر إشعار بالتعديل. **تقع على مُقدِّم الطلب** مسؤولية متابعة التغييرات في القوانين والإرشادات المنشورة على موقع الهيئة.\\n\\n### 8.5 السحب الرسمي للتوضيح من قِبَل الهيئة\\nيجوز للهيئة سحب التوضيح؛ وفي هذه الحالة يجوز لمُقدِّم الطلب الاعتماد عليه **حتى تاريخ سريان السحب** فحسب. إذا أصدرت الهيئة توضيحًا لاحقًا للمُقدِّم ذاته بشأن ذات الموضوع، يحلّ التوضيح الجديد محل السابق اعتبارًا من التاريخ المحدد فيه.\\n\\n### 8.6 عدم الموافقة على التوضيح الصادر\\nالتوضيح **ليس قرارًا رسميًّا** صادرًا عن الهيئة، وبالتالي لا يخضع لإجراءات تسوية النزاعات، ولا يجوز طلب إعادة النظر فيه أو مراجعته. غير أنه يجوز تقديم طلب توضيح جديد إذا اختلفت الظروف الواقعية جوهريًّا أو توفّرت معلومات جديدة قد تغيّر النتيجة.\\n\\n---\\n\\n## 9. الرسوم وآلية الاسترداد\\n\\n### 9.1 متى تُستردّ الرسوم تلقائيًّا؟\\nتُردّ الرسوم تلقائيًّا (دون حاجة إلى طلب منفصل) إذا قرّرت الهيئة عدم إصدار التوضيح وتحقّقت إحدى الحالات الست الآتية:\\n\\n1. **سحب الطلب خلال يومَي عمل** من تاريخ تقديمه.\\n2. مُقدِّم الطلب غير مسجَّل لضريبة الشركات وطلبه يتعلق بمسألة أخرى غير التسجيل.\\n3. مُقدِّم الطلب **يخضع للتدقيق الضريبي** وقت تقديم الطلب.\\n4. الطلب يتعلق **بإجراءات تنفيذ قرار** صادر عن الهيئة.\\n5. الطلب **مكرَّر** لطلب آخر قدّمه ذات الشخص بذات الموضوع وذات المستندات والهيئة تعمل على الآخر بالفعل.\\n6. موضوع الطلب تقوم الهيئة بالتنسيق مع وزارة المالية بشأنه **لتعديل التشريعات** — يجوز إعادة الطلب بعد التعديل.\\n\\n### 9.2 مقدار المبلغ المُستردّ\\n\\n| الحالة | المبلغ المُستردّ |\\n|---|---|\\n| طلب ضريبة واحدة + لن يُصدَر أي توضيح | 1,500 درهم (كامل الرسم) |\\n| طلب أكثر من ضريبة + لن يُصدَر أي توضيح | 2,250 درهم (كامل الرسم) |\\n| طلب أكثر من ضريبة + صدر توضيح لضريبة واحدة فحسب | 750 درهم (الفرق بين 2,250 و1,500) |\\n| طلب أكثر من نوعَين + صدر توضيحان | لا يُستردّ شيء |\\n\\n### 9.3 متى لا تُستردّ الرسوم؟\\n- الطلب يتناول مسألة سبق توضيحها في دليل عام.\\n- السحب بعد مضي أكثر من يومَي عمل.\\n- الرفض لأي سبب آخر غير الحالات الست المذكورة أعلاه.\\n\\n---\\n\\n## 10. اختلاف الرد عند تعدد الضرائب\\n\\n| وجه المقارنة | ضريبة واحدة | أكثر من ضريبة — مسألة مشتركة | أكثر من ضريبة — مسائل مختلفة |\\n|---|---|---|---|\\n| **الرسم** | 1,500 درهم | 2,250 درهم | طلبَان منفصلَان: 1,500 × 2 |\\n| **عدد التوضيحات الصادرة** | توضيح واحد | توضيح منفصل لكل نوع ضريبة | توضيح لكل طلب |\\n| **المستندات المطلوبة** | للضريبة المعنية | لكل نوع ضريبة | لكل طلب على حدة |\\n| **الاسترداد الجزئي** | لا ينطبق | 750 درهم إذا صدر توضيح لواحدة فقط | لا ينطبق |\\n\\n---\\n\\n## 11. الأخطاء الشائعة التي تؤدي إلى الرفض\\n\\n1. تقديم الطلب باسم شخص طبيعي بينما يتعلق بشخص اعتباري.\\n2. تقديم الطلب من عضو في المجموعة الضريبية غير العضو الممثل (لضريبة القيمة المضافة) أو الشركة الأم (لضريبة الشركات).\\n3. التقديم من مستشار ضريبي غير مسجَّل كوكيل ضريبي.\\n4. عدم اكتمال نماذج الطلب أو الاكتفاء بالإشارة إلى خطاب مرفق.\\n5. غياب الخطاب التوضيحي أو نقص التحليل الفني البديل.\\n6. تناقض المعلومات بين النموذج والخطاب والمستندات.\\n7. الاستناد إلى قوانين ضريبية غير إماراتية.\\n8. تقديم الطلب لطلب استثناءات أو استرداد ضريبة أو إعفاءات إدارية.\\n9. المطالبة بتأكيد مسائل سبق للهيئة توضيحها.\\n10. عدم تحديد مسألة يحيط بها الشك بوضوح.\\n\\n---\\n\\n## 12. المراجع التشريعية الأساسية\\n\\n- المرسوم بقانون اتحادي رقم (8) لسنة 2017 — ضريبة القيمة المضافة.\\n- المرسوم بقانون اتحادي رقم (28) لسنة 2022 — قانون الإجراءات الضريبية.\\n- قرار مجلس الوزراء رقم (65) لسنة 2020 — رسوم خدمات الهيئة.\\n- قرار الهيئة رقم (5) لسنة 2021 (المحدَّث بقرار رقم 2 لسنة 2025 ثم رقم 2 لسنة 2026) — سياسة إصدار التوضيحات.\\n- قرار الهيئة رقم (5) لسنة 2024 — ردّ رسوم طلبات التوضيحات الخاصة.\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"_source\\\": \\\"AE-PRIVATE-CLARIFICATIONS — التوضيحات الخاصة TPGPC1، يوليو 2026\\\",\\n  \\\"_note\\\": \\\"القيم العددية مستقاة من النص الصريح للمصدر؛ الحقول الصفرية unknown_inputs تعكس غياب دليل نصي لتلك القيم في الوثيقة المتاحة.\\\",\\n\\n  \\\"scope\\\": \\\"vat_group\\\",\\n\\n  \\\"single_tax_fee_aed\\\": 1500,\\n  \\\"multi_tax_fee_aed\\\": 2250,\\n  \\\"partial_refund_aed\\\": 750,\\n\\n  \\\"draft_deadline_workdays\\\": 40,\\n  \\\"information_reply_workdays\\\": 40,\\n  \\\"response_workdays\\\": 60,\\n  \\\"withdrawal_refund_window_workdays\\\": 2,\\n\\n  \\\"upload_limit_mb\\\": 5,\\n\\n  \\\"request_language_controls_answer\\\": true,\\n\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_identity\\\": null,\\n    \\\"tax_group_membership\\\": null,\\n    \\\"designated_entity\\\": null,\\n    \\\"facts_and_documents\\\": null,\\n    \\\"later_scope_announcement\\\": null\\n  }\\n}\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_FGSqp17C1QLqKE72lTPqeZ",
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
          "toolUseId": "tooluse_FGSqp17C1QLqKE72lTPqeZ",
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
  "number": 31,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 66840,
    "output_tokens": 8326,
    "total_tokens": 75166,
    "provider_total_tokens": 75166,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 57649,
    "cache_write_input_tokens": 9190
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 87.66353481599981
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
              "request_id": "vat-clarification-guide-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "guide.md",
                  "content": "# دليل تقديم طلب التوضيح الضريبي الخاص في الإمارات\n## مع التركيز على مجموعة ضريبة القيمة المضافة\n\n> **المصدر:** دليل التوضيحات الخاصة — إجراءات ضريبية TPGPC1، يوليو 2026\n> **الجهة:** الهيئة الاتحادية للضرائب، دولة الإمارات العربية المتحدة\n> **حالة هذا الدليل:** إرشادي لأغراض الفهم فحسب؛ ليس مشورة قانونية أو ضريبية، ولا يُغني عن مراجعة النص التشريعي ذي الصلة.\n\n---\n\n## 1. ما هو التوضيح الخاص؟\n\nالتوضيح الخاص هو **مستند رسمي مختوم وموقَّع** من المدير العام للهيئة الاتحادية للضرائب أو من يفوّضه، يصدر ردًّا على طلب يقدمه شخص محدد بشأن المعاملة الضريبية لمعاملات محددة. يعتمد ردّ الهيئة **فقط** على المعلومات والمستندات التي يقدمها مُقدِّم الطلب، ولن تتحقق الهيئة من صحة الحقائق المذكورة.\n\n---\n\n## 2. من يُقدِّم الطلب ومن أي حساب؟\n\n### 2.1 الحالة العامة\nيجوز لأي **شخص** (طبيعي أو اعتباري) يسعى إلى توضيح مسألة ضريبية يحيط بها الشك أن يتقدم بطلب، شريطة استيفاء معايير الأهلية.\n\n### 2.2 مجموعة ضريبة القيمة المضافة — القاعدة الأساسية\n\n| الشرط | التفصيل |\n|---|---|\n| **من يُقدِّم** | العضو الممثل للمجموعة الضريبية لضريبة القيمة المضافة فحسب |\n| **الحساب المستخدَم** | حساب المجموعة الضريبية على منصة إمارات تاكس |\n| **رقم التسجيل** | رقم التسجيل الضريبي الخاص بالمجموعة |\n| **ما هو محظور** | تقديم الطلب من حساب العضو الممثل الشخصي أو من حساب أي عضو آخر |\n\n> **سبب القيد:** لأن التوضيح يتعلق بالمجموعة كوحدة ضريبية واحدة، فلا يمثلها إلا عضوها الممثل عبر حسابها الموحَّد.\n\n### 2.3 مزج مجموعة ضريبة القيمة المضافة مع ضريبة الشركات\nلا يجوز للعضو الممثل لمجموعة ضريبة القيمة المضافة التقدم بطلب توضيح يخص **ضريبة الشركات** بشأن عضو في مجموعته، **إلا** إذا كان الأشخاص أنفسهم جزءًا من مجموعة ضريبة الشركات ذاتها وكان مُقدِّم الطلب هو الشركة الأم لتلك المجموعة. والعكس صحيح.\n\n### 2.4 الوكيل الضريبي والممثل القانوني\n- يجوز للوكيل الضريبي المسجَّل لدى الهيئة **لنوع الضريبة المحدد** التقدم بالطلب نيابةً عن دافع الضريبة.\n- يجب أن يتضمن الطلب اسم دافع الضريبة ورقم تسجيله الضريبي، ويُقدَّم باسمه.\n- **لا تُقبَل** طلبات مستشاري الضرائب أو أي شخص ليس وكيلًا ضريبيًّا مسجَّلًا أو ممثلًا قانونيًّا.\n\n### 2.5 التقديم المشترك الاستثنائي\nفي حالات استثنائية يجوز لأكثر من شخص تقديم طلب مشترك إذا كانوا أطرافًا في ذات المعاملة واتفقوا على المعلومات الواقعية؛ تقيّم الهيئة كل حالة على حدة.\n\n---\n\n## 3. المسائل المؤهلة للتوضيح\n\nيجوز التقدم بطلب توضيح **فقط** إذا توافرت جميع الشروط الأربعة الآتية:\n\n1. **نطاق الضريبة:** يتعلق الطلب بالضرائب الاتحادية أو الغرامات الإدارية ذات الصلة (لكن ليس طلب الإعفاء منها).\n2. **تحديد نوع الضريبة:** يشير الطلب بوضوح إلى نوع الضريبة.\n3. **الخصوصية الشخصية:** يتعلق الطلب بالتشريعات الضريبية كما تنطبق على الحقائق والظروف الخاصة بمُقدِّم الطلب ذاته (لا بطرف ثالث).\n4. **اكتمال المعلومات:** يتضمن الطلب جميع المعلومات ذات الصلة التي تحتاجها الهيئة للبت في المعاملة الضريبية الصحيحة.\n\n---\n\n## 4. أسباب الرفض\n\n### 4.1 رفض وجوبي (يتعين على الهيئة الرفض)\n\n#### أ) مُقدِّم الطلب غير مؤهل\n- تقديم الطلب دون إثبات التخويل اللازم.\n- وكيل ضريبي / ممثل قانوني لم يُدرج بيانات دافع الضريبة (الاسم ورقم التسجيل).\n- وكيل ضريبي غير مسجَّل للهيئة لنوع الضريبة المحدد في الطلب.\n- شخص غير مسجَّل لضريبة الشركات (إلا لمسائل التسجيل أو الأشخاص المعفيين).\n- تقديم الطلب باسم شخص طبيعي بينما يتعلق بشخص اعتباري.\n- **في حالة المجموعة الضريبية:** تقديم الطلب من عضو غير العضو الممثل عبر حساب المجموعة ورقمها الضريبي.\n- مستشار ضريبي أو أي شخص آخر غير مسجَّل كوكيل ضريبي وغير معيَّن ممثلًا قانونيًّا.\n\n#### ب) مسائل خارج نطاق التوضيح\nترفض الهيئة وجوبًا الطلبات المتعلقة بـ:\n- الاستثناءات الإدارية.\n- تقسيط الغرامات الإدارية والإعفاء منها.\n- اتفاقيات التسعير المسبقة (غير الأحادية المحلية).\n- تجزئة ضريبة المدخلات (آلية خاصة أو نسبة استرداد محددة).\n- شهادة نشاط تجاري.\n- مسائل تقنية المعلومات.\n- الحد الأدنى للضريبة التكميلية المحلية المؤهلة (ما عدا استفسارات التسجيل، حتى إعلان الهيئة في الربع الرابع 2026).\n- إعادة النظر ومراجعة التقييم الضريبي.\n- شهادة الموطن الضريبي (ما عدا مسألة الأهلية للحصول عليها).\n\n#### ج) عدم الرد على طلب المعلومات الإضافية\nإذا طلبت الهيئة معلومات إضافية ولم يُقدِّمها مُقدِّم الطلب خلال **40 يوم عمل** من تاريخ الطلب، يُرفَض الطلب تلقائيًّا.\n\n### 4.2 رفض جوازي (يجوز للهيئة الرفض)\n\n#### أ) طلبات غير مكتملة أو غير صحيحة\n- لم تُقدَّم جميع المعلومات ذات الصلة.\n- غياب التحليل الفني الضريبي الكافي أو التحليل البديل.\n- غياب المستندات الداعمة (عقود، فواتير، مراسلات...).\n- حقول غير مكتملة في النموذج أو تكرار ذات الردود.\n- تناقض بين النموذج والمستندات المرفقة.\n- الطلب لا يتعلق بنوع الضريبة الصحيح.\n\n#### ب) لا توجد مسألة حقيقية يحيط بها الشك\n- المسألة سبق توضيحها في دليل إرشادي أو توضيح عام.\n- صدر سابقًا توضيح عن الهيئة لذات مُقدِّم الطلب بشأن ذات المسألة.\n- الطلب يسعى فقط إلى تأكيد الموقف الضريبي دون وجود شك حقيقي.\n\n#### ج) حالات التدقيق والتقييم\n- صدر تقييم ضريبي مسبقًا بشأن ذات المسألة لذات مُقدِّم الطلب.\n- مُقدِّم الطلب يخضع لتدقيق/تقييم/تفتيش ضريبي ومحل الطلب هو ذات الموضوع.\n\n#### د) حالات أخرى\n- الطلب يستند إلى سيناريو افتراضي.\n- مُقدِّم الطلب يسعى إلى مشورة ضريبية لا توضيح.\n- الطلب يطلب تأكيد مسألة واقعية لا تُثبَت إلا بتدقيق.\n- الطلب يطلب تأكيد استيفاء معيار السعر المحايد.\n- الطلب يتعلق بأكثر من ضريبة واحدة لكنه يتناول **مسائل مختلفة** (يستوجب طلبَين منفصلَين).\n- الطلب يتعلق بعملية إدارية بحتة.\n- الطلب يثير شبهة تخطيط أو تجنّب أو تهرّب ضريبي.\n\n> **ملاحظة:** في حالة الرفض لا تُردّ الرسوم إلا في الاستثناءات الواردة في القسم 9.\n\n---\n\n## 5. الرسوم\n\n| الحالة | الرسم |\n|---|---|\n| طلب يتعلق بـ **نوع ضريبة واحد** | 1,500 درهم لكل طلب |\n| طلب يتعلق بـ **أكثر من نوع ضريبة** | 2,250 درهم لكل طلب |\n\n- الرسوم **غير قابلة للاسترداد** إلا في الحالات الاستثنائية أدناه.\n- السداد عبر منصة إمارات تاكس ببطاقة مصرفية صالحة فحسب.\n\n> **أساس الرسوم:** قرار مجلس الوزراء رقم (65) لسنة 2020.\n\n---\n\n## 6. عملية تقديم الطلب خطوة بخطوة\n\n### 6.1 الدخول إلى المنصة\n1. تقديم الطلب **عبر منصة إمارات تاكس حصرًا**.\n2. تسجيل الدخول إلى الحساب المناسب (شخصي أو حساب المجموعة الضريبية).\n3. اختيار خانة \"طلب توضيح ضريبي\".\n\n### 6.2 اللغة\nيُقدَّم الطلب **بالعربية أو بالإنجليزية**. يُصدَر التوضيح **بذات لغة الطلب** — اختَر اللغة قبل البدء.\n\n### 6.3 محتوى النموذج والمستندات المطلوبة\nيجب تعبئة جميع الحقول الإلزامية وإرفاق:\n- **خطاب توضيحي** يتضمن أربعة أقسام:\n  1. المعلومات الأساسية (الوقائع الكاملة، وصف المعاملة، تحديد الأطراف).\n  2. الطلب (أسئلة محددة مرقَّمة، لا أسئلة عامة).\n  3. التشريعات والإرشادات التي نُظِر فيها.\n  4. التحليل الفني والتقييم (موقف مُقدِّم الطلب + تحليل المعاملة الضريبية البديلة).\n- **أدلة مستندية:** عقود، فواتير، مراسلات...\n- **أي مشورة ضريبية** تلقّاها مُقدِّم الطلب من أطراف ثالثة.\n\n> **عند تعدد الضرائب:** يجب تقديم المستندات لكل نوع ضريبة على حدة.\n\n### 6.4 تنسيقات الرفع وحجم الملفات\nتُقبَل الصيغ: Excel، JPEG، JPG، PDF، PNG.\nالحد الأقصى **5 ميجا بايت للملف الواحد**.\n\n### 6.5 المسودة وموعد التقديم النهائي\nيجوز حفظ مسودات، لكن يجب **تقديم الطلب نهائيًّا خلال 40 يوم عمل** من تاريخ بدء العملية على المنصة — وإلا يُغلَق الطلب.\n\n### 6.6 استلام الطلبات بعد الساعة 3 مساءً\nالطلبات المستلَمة **بعد الساعة 3:00 مساءً** تُعامَل كأنها وردت في يوم العمل التالي.\n\n### 6.7 الرقم المرجعي\nبعد التقديم والسداد تصدر الهيئة **رقمًا مرجعيًّا خاصًّا** يجب ذكره في جميع المراسلات.\n\n---\n\n## 7. ما بعد التقديم: مراجعة الأهلية والرد\n\n### 7.1 فحص الأهلية\nتراجع الهيئة الطلب للتحقق من أهلية مُقدِّمه وعدم انطباق أسباب الرفض. إن رُفِض الطلب أُخطِر مُقدِّمه بالأسباب.\n\n### 7.2 طلب المعلومات الإضافية\nإذا قَبِلت الهيئة الطلب يجوز لها طلب معلومات إضافية. يجب على مُقدِّم الطلب تقديمها خلال **40 يوم عمل**، وإلا يُرفَض الطلب.\n\n### 7.3 إصدار التوضيح\n- تُصدِر الهيئة التوضيح خلال **60 يوم عمل** من تاريخ استلام الطلب.\n- إذا طُلِبت معلومات إضافية، تُحتسَب المدة من تاريخ استلام تلك المعلومات.\n- في المسائل المعقدة يجوز للهيئة طلب تمديد المهلة.\n\n### 7.4 عند تعدد الضرائب في طلب واحد\nتُصدَر **توضيحات منفصلة** لكل نوع ضريبة يشمله الطلب.\n\n---\n\n## 8. حدود الاعتماد على التوضيح الصادر\n\n### 8.1 النطاق الشخصي\nينطبق التوضيح **فقط** على مُقدِّم الطلب المحدد. لا يجوز لأي شخص آخر الاعتماد عليه.\n\n### 8.2 الإلزامية الإدارية\nتعتبر الهيئة نفسها **ملزَمة إداريًّا** باتباع الموقف الوارد في التوضيح **إذا كانت الظروف الواقعية متطابقة جوهريًّا**.\n\n### 8.3 حالات البطلان من الأساس\nيُعامَل التوضيح كأنه لم يُصدَر في الحالات الآتية:\n- حقائق الطلب تختلف عن المعاملة التي نُفِّذت فعلًا.\n- وجود احتيال أو تحريف أو إخفاء حقيقة جوهرية.\n- عدم استيفاء أو تنفيذ شرط أو افتراض نصّت عليه الهيئة في التوضيح.\n\n### 8.4 حالات التوقف عن العمل\nيتوقف العمل بالتوضيح إذا:\n- أُلغِي أو عُدِّل التشريع الضريبي الذي بُنِي عليه.\n- صدر لاحقًا توضيح عام أو دليل إرشادي يتضمن موقفًا معدَّلًا.\n\n> **تنبيه:** لا تلتزم الهيئة بإخطار مُقدِّم الطلب عند توقف التوضيح. تقع عليه مسؤولية متابعة التغييرات على موقع الهيئة.\n\n### 8.5 السحب الرسمي من قِبَل الهيئة\nيجوز للهيئة سحب التوضيح؛ يجوز لمُقدِّم الطلب الاعتماد عليه **حتى تاريخ سريان السحب** فحسب. التوضيح اللاحق للمُقدِّم ذاته يحلّ محل السابق اعتبارًا من التاريخ المحدد فيه.\n\n### 8.6 عدم الموافقة على التوضيح الصادر\nالتوضيح **ليس قرارًا رسميًّا**، ولا يخضع لتسوية النزاعات، ولا تجوز مراجعته. غير أنه يجوز تقديم طلب توضيح جديد إذا اختلفت الظروف جوهريًّا أو توفّرت معلومات جديدة.\n\n---\n\n## 9. آلية استرداد الرسوم\n\n### 9.1 حالات الاسترداد التلقائي\nتُردّ الرسوم تلقائيًّا (دون طلب منفصل) إذا قرّرت الهيئة عدم إصدار التوضيح وتحقّقت إحدى الحالات الست:\n\n1. **سحب الطلب خلال يومَي عمل** من تاريخ تقديمه.\n2. مُقدِّم الطلب غير مسجَّل لضريبة الشركات وطلبه يتعلق بمسألة أخرى غير التسجيل.\n3. مُقدِّم الطلب **يخضع للتدقيق الضريبي** وقت تقديم الطلب.\n4. الطلب يتعلق **بإجراءات تنفيذ قرار** صادر عن الهيئة.\n5. الطلب **مكرَّر** لطلب آخر قدّمه ذات الشخص بذات الموضوع وذات المستندات والهيئة تعمل عليه.\n6. موضوع الطلب تُنسِّق فيه الهيئة مع وزارة المالية **لتعديل التشريعات** — يجوز إعادة الطلب بعد التعديل.\n\n### 9.2 مقدار المبلغ المُستردّ\n\n| الحالة | المبلغ المُستردّ |\n|---|---|\n| طلب ضريبة واحدة + لن يُصدَر أي توضيح | 1,500 درهم (كامل الرسم) |\n| طلب أكثر من ضريبة + لن يُصدَر أي توضيح | 2,250 درهم (كامل الرسم) |\n| طلب أكثر من ضريبة + صدر توضيح لضريبة واحدة فحسب | 750 درهم (الفرق بين 2,250 و1,500) |\n| طلب أكثر من نوعَين + صدر توضيحان | لا يُستردّ شيء |\n\n### 9.3 متى لا تُستردّ الرسوم؟\n- المسألة سبق توضيحها في دليل عام.\n- السحب بعد مضي أكثر من يومَي عمل.\n- الرفض لأي سبب آخر غير الحالات الست أعلاه.\n\n---\n\n## 10. اختلاف الرد عند تعدد الضرائب\n\n| وجه المقارنة | ضريبة واحدة | أكثر من ضريبة — مسألة مشتركة | أكثر من ضريبة — مسائل مختلفة |\n|---|---|---|---|\n| **الرسم** | 1,500 درهم | 2,250 درهم | طلبَان منفصلَان بـ 1,500 × 2 |\n| **التوضيحات الصادرة** | توضيح واحد | توضيح منفصل لكل نوع | توضيح لكل طلب |\n| **المستندات** | للضريبة المعنية | لكل نوع ضريبة | لكل طلب على حدة |\n| **الاسترداد الجزئي** | لا ينطبق | 750 درهم إن صدر توضيح لواحدة فحسب | لا ينطبق |\n\n---\n\n## 11. الأخطاء الشائعة\n\n1. الطلب باسم شخص طبيعي وهو يتعلق بشخص اعتباري.\n2. الطلب من عضو في المجموعة غير العضو الممثل (لضريبة القيمة المضافة) أو الشركة الأم (لضريبة الشركات).\n3. التقديم من مستشار ضريبي غير مسجَّل كوكيل ضريبي.\n4. عدم اكتمال النماذج أو الاكتفاء بالإشارة إلى خطاب مرفق.\n5. غياب الخطاب التوضيحي أو نقص التحليل الفني البديل.\n6. تناقض المعلومات بين النموذج والخطاب والمستندات.\n7. الاستناد إلى قوانين ضريبية غير إماراتية.\n8. طلب استثناءات أو استرداد ضريبة أو إعفاءات إدارية.\n9. المطالبة بتأكيد مسائل سبق توضيحها.\n10. عدم تحديد مسألة يحيط بها الشك بوضوح.\n\n---\n\n## 12. المراجع التشريعية الأساسية\n\n- المرسوم بقانون اتحادي رقم (8) لسنة 2017 — ضريبة القيمة المضافة.\n- المرسوم بقانون اتحادي رقم (28) لسنة 2022 — قانون الإجراءات الضريبية.\n- قرار مجلس الوزراء رقم (65) لسنة 2020 — رسوم خدمات الهيئة.\n- قرار الهيئة رقم (5) لسنة 2021 (المحدَّث بقرار رقم 2 لسنة 2026) — سياسة إصدار التوضيحات.\n- قرار الهيئة رقم (5) لسنة 2024 — ردّ رسوم طلبات التوضيحات الخاصة.\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"_source\": \"AE-PRIVATE-CLARIFICATIONS TPGPC1 July 2026\",\n  \"_note\": \"القيم العددية مستقاة من نص الوثيقة صراحةً. حقول unknown_inputs قيمتها null لغياب دليل نصي عليها في الوثيقة المتاحة.\",\n\n  \"scope\": \"vat_group\",\n\n  \"single_tax_fee_aed\": 1500,\n  \"multi_tax_fee_aed\": 2250,\n  \"partial_refund_aed\": 750,\n\n  \"draft_deadline_workdays\": 40,\n  \"information_reply_workdays\": 40,\n  \"response_workdays\": 60,\n  \"withdrawal_refund_window_workdays\": 2,\n\n  \"upload_limit_mb\": 5,\n\n  \"request_language_controls_answer\": true,\n\n  \"unknown_inputs\": {\n    \"applicant_identity\": null,\n    \"tax_group_membership\": null,\n    \"designated_entity\": null,\n    \"facts_and_documents\": null,\n    \"later_scope_announcement\": null\n  }\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_6dUw8ieuwTtrkJarfCtoXg",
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
        "inputTokens": 9190,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 57649,
    "cacheReadInputTokens": 57649,
    "cacheWriteInputTokenCount": 9190,
    "cacheWriteInputTokens": 9190,
    "inputTokens": 1,
    "outputTokens": 8326,
    "serverToolUsage": {},
    "totalTokens": 75166
  },
  "metrics": {
    "latencyMs": 87145
  }
}
```

## API call 32

[Full submitted request](api_calls/032.request.json) · [Native provider response](api_calls/032.response.json)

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

61 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "request_id": "vat-clarification-guide-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "guide.md",
                "content": "# دليل تقديم طلب التوضيح الضريبي الخاص في الإمارات\n## مع التركيز على مجموعة ضريبة القيمة المضافة\n\n> **المصدر:** دليل التوضيحات الخاصة — إجراءات ضريبية TPGPC1، يوليو 2026\n> **الجهة:** الهيئة الاتحادية للضرائب، دولة الإمارات العربية المتحدة\n> **حالة هذا الدليل:** إرشادي لأغراض الفهم فحسب؛ ليس مشورة قانونية أو ضريبية، ولا يُغني عن مراجعة النص التشريعي ذي الصلة.\n\n---\n\n## 1. ما هو التوضيح الخاص؟\n\nالتوضيح الخاص هو **مستند رسمي مختوم وموقَّع** من المدير العام للهيئة الاتحادية للضرائب أو من يفوّضه، يصدر ردًّا على طلب يقدمه شخص محدد بشأن المعاملة الضريبية لمعاملات محددة. يعتمد ردّ الهيئة **فقط** على المعلومات والمستندات التي يقدمها مُقدِّم الطلب، ولن تتحقق الهيئة من صحة الحقائق المذكورة.\n\n---\n\n## 2. من يُقدِّم الطلب ومن أي حساب؟\n\n### 2.1 الحالة العامة\nيجوز لأي **شخص** (طبيعي أو اعتباري) يسعى إلى توضيح مسألة ضريبية يحيط بها الشك أن يتقدم بطلب، شريطة استيفاء معايير الأهلية.\n\n### 2.2 مجموعة ضريبة القيمة المضافة — القاعدة الأساسية\n\n| الشرط | التفصيل |\n|---|---|\n| **من يُقدِّم** | العضو الممثل للمجموعة الضريبية لضريبة القيمة المضافة فحسب |\n| **الحساب المستخدَم** | حساب المجموعة الضريبية على منصة إمارات تاكس |\n| **رقم التسجيل** | رقم التسجيل الضريبي الخاص بالمجموعة |\n| **ما هو محظور** | تقديم الطلب من حساب العضو الممثل الشخصي أو من حساب أي عضو آخر |\n\n> **سبب القيد:** لأن التوضيح يتعلق بالمجموعة كوحدة ضريبية واحدة، فلا يمثلها إلا عضوها الممثل عبر حسابها الموحَّد.\n\n### 2.3 مزج مجموعة ضريبة القيمة المضافة مع ضريبة الشركات\nلا يجوز للعضو الممثل لمجموعة ضريبة القيمة المضافة التقدم بطلب توضيح يخص **ضريبة الشركات** بشأن عضو في مجموعته، **إلا** إذا كان الأشخاص أنفسهم جزءًا من مجموعة ضريبة الشركات ذاتها وكان مُقدِّم الطلب هو الشركة الأم لتلك المجموعة. والعكس صحيح.\n\n### 2.4 الوكيل الضريبي والممثل القانوني\n- يجوز للوكيل الضريبي المسجَّل لدى الهيئة **لنوع الضريبة المحدد** التقدم بالطلب نيابةً عن دافع الضريبة.\n- يجب أن يتضمن الطلب اسم دافع الضريبة ورقم تسجيله الضريبي، ويُقدَّم باسمه.\n- **لا تُقبَل** طلبات مستشاري الضرائب أو أي شخص ليس وكيلًا ضريبيًّا مسجَّلًا أو ممثلًا قانونيًّا.\n\n### 2.5 التقديم المشترك الاستثنائي\nفي حالات استثنائية يجوز لأكثر من شخص تقديم طلب مشترك إذا كانوا أطرافًا في ذات المعاملة واتفقوا على المعلومات الواقعية؛ تقيّم الهيئة كل حالة على حدة.\n\n---\n\n## 3. المسائل المؤهلة للتوضيح\n\nيجوز التقدم بطلب توضيح **فقط** إذا توافرت جميع الشروط الأربعة الآتية:\n\n1. **نطاق الضريبة:** يتعلق الطلب بالضرائب الاتحادية أو الغرامات الإدارية ذات الصلة (لكن ليس طلب الإعفاء منها).\n2. **تحديد نوع الضريبة:** يشير الطلب بوضوح إلى نوع الضريبة.\n3. **الخصوصية الشخصية:** يتعلق الطلب بالتشريعات الضريبية كما تنطبق على الحقائق والظروف الخاصة بمُقدِّم الطلب ذاته (لا بطرف ثالث).\n4. **اكتمال المعلومات:** يتضمن الطلب جميع المعلومات ذات الصلة التي تحتاجها الهيئة للبت في المعاملة الضريبية الصحيحة.\n\n---\n\n## 4. أسباب الرفض\n\n### 4.1 رفض وجوبي (يتعين على الهيئة الرفض)\n\n#### أ) مُقدِّم الطلب غير مؤهل\n- تقديم الطلب دون إثبات التخويل اللازم.\n- وكيل ضريبي / ممثل قانوني لم يُدرج بيانات دافع الضريبة (الاسم ورقم التسجيل).\n- وكيل ضريبي غير مسجَّل للهيئة لنوع الضريبة المحدد في الطلب.\n- شخص غير مسجَّل لضريبة الشركات (إلا لمسائل التسجيل أو الأشخاص المعفيين).\n- تقديم الطلب باسم شخص طبيعي بينما يتعلق بشخص اعتباري.\n- **في حالة المجموعة الضريبية:** تقديم الطلب من عضو غير العضو الممثل عبر حساب المجموعة ورقمها الضريبي.\n- مستشار ضريبي أو أي شخص آخر غير مسجَّل كوكيل ضريبي وغير معيَّن ممثلًا قانونيًّا.\n\n#### ب) مسائل خارج نطاق التوضيح\nترفض الهيئة وجوبًا الطلبات المتعلقة بـ:\n- الاستثناءات الإدارية.\n- تقسيط الغرامات الإدارية والإعفاء منها.\n- اتفاقيات التسعير المسبقة (غير الأحادية المحلية).\n- تجزئة ضريبة المدخلات (آلية خاصة أو نسبة استرداد محددة).\n- شهادة نشاط تجاري.\n- مسائل تقنية المعلومات.\n- الحد الأدنى للضريبة التكميلية المحلية المؤهلة (ما عدا استفسارات التسجيل، حتى إعلان الهيئة في الربع الرابع 2026).\n- إعادة النظر ومراجعة التقييم الضريبي.\n- شهادة الموطن الضريبي (ما عدا مسألة الأهلية للحصول عليها).\n\n#### ج) عدم الرد على طلب المعلومات الإضافية\nإذا طلبت الهيئة معلومات إضافية ولم يُقدِّمها مُقدِّم الطلب خلال **40 يوم عمل** من تاريخ الطلب، يُرفَض الطلب تلقائيًّا.\n\n### 4.2 رفض جوازي (يجوز للهيئة الرفض)\n\n#### أ) طلبات غير مكتملة أو غير صحيحة\n- لم تُقدَّم جميع المعلومات ذات الصلة.\n- غياب التحليل الفني الضريبي الكافي أو التحليل البديل.\n- غياب المستندات الداعمة (عقود، فواتير، مراسلات...).\n- حقول غير مكتملة في النموذج أو تكرار ذات الردود.\n- تناقض بين النموذج والمستندات المرفقة.\n- الطلب لا يتعلق بنوع الضريبة الصحيح.\n\n#### ب) لا توجد مسألة حقيقية يحيط بها الشك\n- المسألة سبق توضيحها في دليل إرشادي أو توضيح عام.\n- صدر سابقًا توضيح عن الهيئة لذات مُقدِّم الطلب بشأن ذات المسألة.\n- الطلب يسعى فقط إلى تأكيد الموقف الضريبي دون وجود شك حقيقي.\n\n#### ج) حالات التدقيق والتقييم\n- صدر تقييم ضريبي مسبقًا بشأن ذات المسألة لذات مُقدِّم الطلب.\n- مُقدِّم الطلب يخضع لتدقيق/تقييم/تفتيش ضريبي ومحل الطلب هو ذات الموضوع.\n\n#### د) حالات أخرى\n- الطلب يستند إلى سيناريو افتراضي.\n- مُقدِّم الطلب يسعى إلى مشورة ضريبية لا توضيح.\n- الطلب يطلب تأكيد مسألة واقعية لا تُثبَت إلا بتدقيق.\n- الطلب يطلب تأكيد استيفاء معيار السعر المحايد.\n- الطلب يتعلق بأكثر من ضريبة واحدة لكنه يتناول **مسائل مختلفة** (يستوجب طلبَين منفصلَين).\n- الطلب يتعلق بعملية إدارية بحتة.\n- الطلب يثير شبهة تخطيط أو تجنّب أو تهرّب ضريبي.\n\n> **ملاحظة:** في حالة الرفض لا تُردّ الرسوم إلا في الاستثناءات الواردة في القسم 9.\n\n---\n\n## 5. الرسوم\n\n| الحالة | الرسم |\n|---|---|\n| طلب يتعلق بـ **نوع ضريبة واحد** | 1,500 درهم لكل طلب |\n| طلب يتعلق بـ **أكثر من نوع ضريبة** | 2,250 درهم لكل طلب |\n\n- الرسوم **غير قابلة للاسترداد** إلا في الحالات الاستثنائية أدناه.\n- السداد عبر منصة إمارات تاكس ببطاقة مصرفية صالحة فحسب.\n\n> **أساس الرسوم:** قرار مجلس الوزراء رقم (65) لسنة 2020.\n\n---\n\n## 6. عملية تقديم الطلب خطوة بخطوة\n\n### 6.1 الدخول إلى المنصة\n1. تقديم الطلب **عبر منصة إمارات تاكس حصرًا**.\n2. تسجيل الدخول إلى الحساب المناسب (شخصي أو حساب المجموعة الضريبية).\n3. اختيار خانة \"طلب توضيح ضريبي\".\n\n### 6.2 اللغة\nيُقدَّم الطلب **بالعربية أو بالإنجليزية**. يُصدَر التوضيح **بذات لغة الطلب** — اختَر اللغة قبل البدء.\n\n### 6.3 محتوى النموذج والمستندات المطلوبة\nيجب تعبئة جميع الحقول الإلزامية وإرفاق:\n- **خطاب توضيحي** يتضمن أربعة أقسام:\n  1. المعلومات الأساسية (الوقائع الكاملة، وصف المعاملة، تحديد الأطراف).\n  2. الطلب (أسئلة محددة مرقَّمة، لا أسئلة عامة).\n  3. التشريعات والإرشادات التي نُظِر فيها.\n  4. التحليل الفني والتقييم (موقف مُقدِّم الطلب + تحليل المعاملة الضريبية البديلة).\n- **أدلة مستندية:** عقود، فواتير، مراسلات...\n- **أي مشورة ضريبية** تلقّاها مُقدِّم الطلب من أطراف ثالثة.\n\n> **عند تعدد الضرائب:** يجب تقديم المستندات لكل نوع ضريبة على حدة.\n\n### 6.4 تنسيقات الرفع وحجم الملفات\nتُقبَل الصيغ: Excel، JPEG، JPG، PDF، PNG.\nالحد الأقصى **5 ميجا بايت للملف الواحد**.\n\n### 6.5 المسودة وموعد التقديم النهائي\nيجوز حفظ مسودات، لكن يجب **تقديم الطلب نهائيًّا خلال 40 يوم عمل** من تاريخ بدء العملية على المنصة — وإلا يُغلَق الطلب.\n\n### 6.6 استلام الطلبات بعد الساعة 3 مساءً\nالطلبات المستلَمة **بعد الساعة 3:00 مساءً** تُعامَل كأنها وردت في يوم العمل التالي.\n\n### 6.7 الرقم المرجعي\nبعد التقديم والسداد تصدر الهيئة **رقمًا مرجعيًّا خاصًّا** يجب ذكره في جميع المراسلات.\n\n---\n\n## 7. ما بعد التقديم: مراجعة الأهلية والرد\n\n### 7.1 فحص الأهلية\nتراجع الهيئة الطلب للتحقق من أهلية مُقدِّمه وعدم انطباق أسباب الرفض. إن رُفِض الطلب أُخطِر مُقدِّمه بالأسباب.\n\n### 7.2 طلب المعلومات الإضافية\nإذا قَبِلت الهيئة الطلب يجوز لها طلب معلومات إضافية. يجب على مُقدِّم الطلب تقديمها خلال **40 يوم عمل**، وإلا يُرفَض الطلب.\n\n### 7.3 إصدار التوضيح\n- تُصدِر الهيئة التوضيح خلال **60 يوم عمل** من تاريخ استلام الطلب.\n- إذا طُلِبت معلومات إضافية، تُحتسَب المدة من تاريخ استلام تلك المعلومات.\n- في المسائل المعقدة يجوز للهيئة طلب تمديد المهلة.\n\n### 7.4 عند تعدد الضرائب في طلب واحد\nتُصدَر **توضيحات منفصلة** لكل نوع ضريبة يشمله الطلب.\n\n---\n\n## 8. حدود الاعتماد على التوضيح الصادر\n\n### 8.1 النطاق الشخصي\nينطبق التوضيح **فقط** على مُقدِّم الطلب المحدد. لا يجوز لأي شخص آخر الاعتماد عليه.\n\n### 8.2 الإلزامية الإدارية\nتعتبر الهيئة نفسها **ملزَمة إداريًّا** باتباع الموقف الوارد في التوضيح **إذا كانت الظروف الواقعية متطابقة جوهريًّا**.\n\n### 8.3 حالات البطلان من الأساس\nيُعامَل التوضيح كأنه لم يُصدَر في الحالات الآتية:\n- حقائق الطلب تختلف عن المعاملة التي نُفِّذت فعلًا.\n- وجود احتيال أو تحريف أو إخفاء حقيقة جوهرية.\n- عدم استيفاء أو تنفيذ شرط أو افتراض نصّت عليه الهيئة في التوضيح.\n\n### 8.4 حالات التوقف عن العمل\nيتوقف العمل بالتوضيح إذا:\n- أُلغِي أو عُدِّل التشريع الضريبي الذي بُنِي عليه.\n- صدر لاحقًا توضيح عام أو دليل إرشادي يتضمن موقفًا معدَّلًا.\n\n> **تنبيه:** لا تلتزم الهيئة بإخطار مُقدِّم الطلب عند توقف التوضيح. تقع عليه مسؤولية متابعة التغييرات على موقع الهيئة.\n\n### 8.5 السحب الرسمي من قِبَل الهيئة\nيجوز للهيئة سحب التوضيح؛ يجوز لمُقدِّم الطلب الاعتماد عليه **حتى تاريخ سريان السحب** فحسب. التوضيح اللاحق للمُقدِّم ذاته يحلّ محل السابق اعتبارًا من التاريخ المحدد فيه.\n\n### 8.6 عدم الموافقة على التوضيح الصادر\nالتوضيح **ليس قرارًا رسميًّا**، ولا يخضع لتسوية النزاعات، ولا تجوز مراجعته. غير أنه يجوز تقديم طلب توضيح جديد إذا اختلفت الظروف جوهريًّا أو توفّرت معلومات جديدة.\n\n---\n\n## 9. آلية استرداد الرسوم\n\n### 9.1 حالات الاسترداد التلقائي\nتُردّ الرسوم تلقائيًّا (دون طلب منفصل) إذا قرّرت الهيئة عدم إصدار التوضيح وتحقّقت إحدى الحالات الست:\n\n1. **سحب الطلب خلال يومَي عمل** من تاريخ تقديمه.\n2. مُقدِّم الطلب غير مسجَّل لضريبة الشركات وطلبه يتعلق بمسألة أخرى غير التسجيل.\n3. مُقدِّم الطلب **يخضع للتدقيق الضريبي** وقت تقديم الطلب.\n4. الطلب يتعلق **بإجراءات تنفيذ قرار** صادر عن الهيئة.\n5. الطلب **مكرَّر** لطلب آخر قدّمه ذات الشخص بذات الموضوع وذات المستندات والهيئة تعمل عليه.\n6. موضوع الطلب تُنسِّق فيه الهيئة مع وزارة المالية **لتعديل التشريعات** — يجوز إعادة الطلب بعد التعديل.\n\n### 9.2 مقدار المبلغ المُستردّ\n\n| الحالة | المبلغ المُستردّ |\n|---|---|\n| طلب ضريبة واحدة + لن يُصدَر أي توضيح | 1,500 درهم (كامل الرسم) |\n| طلب أكثر من ضريبة + لن يُصدَر أي توضيح | 2,250 درهم (كامل الرسم) |\n| طلب أكثر من ضريبة + صدر توضيح لضريبة واحدة فحسب | 750 درهم (الفرق بين 2,250 و1,500) |\n| طلب أكثر من نوعَين + صدر توضيحان | لا يُستردّ شيء |\n\n### 9.3 متى لا تُستردّ الرسوم؟\n- المسألة سبق توضيحها في دليل عام.\n- السحب بعد مضي أكثر من يومَي عمل.\n- الرفض لأي سبب آخر غير الحالات الست أعلاه.\n\n---\n\n## 10. اختلاف الرد عند تعدد الضرائب\n\n| وجه المقارنة | ضريبة واحدة | أكثر من ضريبة — مسألة مشتركة | أكثر من ضريبة — مسائل مختلفة |\n|---|---|---|---|\n| **الرسم** | 1,500 درهم | 2,250 درهم | طلبَان منفصلَان بـ 1,500 × 2 |\n| **التوضيحات الصادرة** | توضيح واحد | توضيح منفصل لكل نوع | توضيح لكل طلب |\n| **المستندات** | للضريبة المعنية | لكل نوع ضريبة | لكل طلب على حدة |\n| **الاسترداد الجزئي** | لا ينطبق | 750 درهم إن صدر توضيح لواحدة فحسب | لا ينطبق |\n\n---\n\n## 11. الأخطاء الشائعة\n\n1. الطلب باسم شخص طبيعي وهو يتعلق بشخص اعتباري.\n2. الطلب من عضو في المجموعة غير العضو الممثل (لضريبة القيمة المضافة) أو الشركة الأم (لضريبة الشركات).\n3. التقديم من مستشار ضريبي غير مسجَّل كوكيل ضريبي.\n4. عدم اكتمال النماذج أو الاكتفاء بالإشارة إلى خطاب مرفق.\n5. غياب الخطاب التوضيحي أو نقص التحليل الفني البديل.\n6. تناقض المعلومات بين النموذج والخطاب والمستندات.\n7. الاستناد إلى قوانين ضريبية غير إماراتية.\n8. طلب استثناءات أو استرداد ضريبة أو إعفاءات إدارية.\n9. المطالبة بتأكيد مسائل سبق توضيحها.\n10. عدم تحديد مسألة يحيط بها الشك بوضوح.\n\n---\n\n## 12. المراجع التشريعية الأساسية\n\n- المرسوم بقانون اتحادي رقم (8) لسنة 2017 — ضريبة القيمة المضافة.\n- المرسوم بقانون اتحادي رقم (28) لسنة 2022 — قانون الإجراءات الضريبية.\n- قرار مجلس الوزراء رقم (65) لسنة 2020 — رسوم خدمات الهيئة.\n- قرار الهيئة رقم (5) لسنة 2021 (المحدَّث بقرار رقم 2 لسنة 2026) — سياسة إصدار التوضيحات.\n- قرار الهيئة رقم (5) لسنة 2024 — ردّ رسوم طلبات التوضيحات الخاصة.\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"_source\": \"AE-PRIVATE-CLARIFICATIONS TPGPC1 July 2026\",\n  \"_note\": \"القيم العددية مستقاة من نص الوثيقة صراحةً. حقول unknown_inputs قيمتها null لغياب دليل نصي عليها في الوثيقة المتاحة.\",\n\n  \"scope\": \"vat_group\",\n\n  \"single_tax_fee_aed\": 1500,\n  \"multi_tax_fee_aed\": 2250,\n  \"partial_refund_aed\": 750,\n\n  \"draft_deadline_workdays\": 40,\n  \"information_reply_workdays\": 40,\n  \"response_workdays\": 60,\n  \"withdrawal_refund_window_workdays\": 2,\n\n  \"upload_limit_mb\": 5,\n\n  \"request_language_controls_answer\": true,\n\n  \"unknown_inputs\": {\n    \"applicant_identity\": null,\n    \"tax_group_membership\": null,\n    \"designated_entity\": null,\n    \"facts_and_documents\": null,\n    \"later_scope_announcement\": null\n  }\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_6dUw8ieuwTtrkJarfCtoXg",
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
          "toolUseId": "tooluse_6dUw8ieuwTtrkJarfCtoXg",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/guide.md",
                    "sha256": "ce53696e5916340869327b9c8f5544aed73893ad9067c6028d755d662645f287",
                    "bytes": 19513
                  },
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "599d510060eca865ea8140cd292d5b25f85ceb4f0b15dfedd219b65b428bf0d7",
                    "bytes": 788
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "أعد توجيه الدليل إلى طلب توضيح بشأن الضريبة التكميلية بدلاً من مجموعة ضريبة القيمة المضافة، مع التركيز على الكيان المبلغ المعين محلياً وحدود المسائل التي يقبلها الإصدار المتاح. لم يقدم إعلان أحدث أو بيانات كيان. حافظ على شرح الرسوم والمدد والاعتماد على التوضيح والمجهولات، واحفظ مراجعة كاملة."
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
  "number": 32,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 103105,
    "output_tokens": 132,
    "total_tokens": 103237,
    "provider_total_tokens": 103237,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 66839,
    "cache_write_input_tokens": 36263
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.809081514000354
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأراجع الوثيقة للتحقق من التفاصيل المتعلقة بالضريبة التكميلية والكيان المبلغ المعين محلياً قبل الكتابة."
        },
        {
          "toolUse": {
            "input": {
              "query": "الضريبة التكميلية كيان مبلغ معين محلي"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_PTuJ7YfYQmXEf8cLoRSl5D",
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
        "inputTokens": 36263,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 66839,
    "cacheReadInputTokens": 66839,
    "cacheWriteInputTokenCount": 36263,
    "cacheWriteInputTokens": 36263,
    "inputTokens": 3,
    "outputTokens": 132,
    "serverToolUsage": {},
    "totalTokens": 103237
  },
  "metrics": {
    "latencyMs": 2206
  }
}
```

### Model text, verbatim

سأراجع الوثيقة للتحقق من التفاصيل المتعلقة بالضريبة التكميلية والكيان المبلغ المعين محلياً قبل الكتابة.
## API call 33

[Full submitted request](api_calls/033.request.json) · [Native provider response](api_calls/033.response.json)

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

63 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "سأراجع الوثيقة للتحقق من التفاصيل المتعلقة بالضريبة التكميلية والكيان المبلغ المعين محلياً قبل الكتابة."
      },
      {
        "toolUse": {
          "input": {
            "query": "الضريبة التكميلية كيان مبلغ معين محلي"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_PTuJ7YfYQmXEf8cLoRSl5D",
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
          "toolUseId": "tooluse_PTuJ7YfYQmXEf8cLoRSl5D",
          "content": [
            {
              "json": {
                "query": "الضريبة التكميلية كيان مبلغ معين محلي",
                "normalized_terms": [
                  "الضريبة",
                  "التكميلية",
                  "كيان",
                  "مبلغ",
                  "معين",
                  "محلي"
                ],
                "offset": 0,
                "total_matches": 8,
                "next_offset": 5,
                "matches": [
                  {
                    "document": {
                      "document_id": "AE-PRIVATE-CLARIFICATIONS",
                      "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                      "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                      "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 27,
                      "page_line_counts": [
                        3,
                        26,
                        8,
                        23,
                        15,
                        24,
                        23,
                        27,
                        7,
                        24,
                        28,
                        27,
                        29,
                        25,
                        26,
                        28,
                        8,
                        25,
                        25,
                        17,
                        25,
                        17,
                        27,
                        25,
                        13,
                        25,
                        4
                      ]
                    },
                    "page": 4,
                    "total_lines": 23,
                    "start_line": 5,
                    "end_line": 12,
                    "next_line": 13,
                    "lines": [
                      {
                        "line": 5,
                        "text": "الشخص :الشخص الطبيعي أو االعتباري."
                      },
                      {
                        "line": 6,
                        "text": "الضريبة :كل ضريبة ت ُفرض بموجب القانون الضريبي تناط إدارتها وتحصيلها وتنفيذها بالهيئة ،أي ضريبة الشركات والضريبة"
                      },
                      {
                        "line": 7,
                        "text": "االنتقائية وضريبة القيمة المضافة."
                      },
                      {
                        "line": 8,
                        "text": "الضريبة االنتقائية :ضريبة ت ُفرض بموجب المرسوم بقانون اتحادي رقم ( )7لسنة  2017في شأن الضريبة االنتقائية وتعديالته."
                      },
                      {
                        "line": 9,
                        "text": "الضريبة التكميلية :الضريبة التي ت ُفرض بموجب قرار مجلس الوزراء رقم ( )142لسنة .2024"
                      },
                      {
                        "line": 10,
                        "text": "القانون الضريبي :أي قانون اتحادي ت ُفرض بموجبه الضريبة."
                      },
                      {
                        "line": 11,
                        "text": "الكيان المبلغ المعين المحلي :يعني أيا ً مما يلي:"
                      },
                      {
                        "line": 12,
                        "text": "(أ) كيان عضو يقدم إقرار الضريبة التكميلية ويسدد الضريبة التكميلية نيابة عن جميع أعضاء مجموعة رئيسية محلية أو"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-PRIVATE-CLARIFICATIONS",
                      "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                      "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                      "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 27,
                      "page_line_counts": [
                        3,
                        26,
                        8,
                        23,
                        15,
                        24,
                        23,
                        27,
                        7,
                        24,
                        28,
                        27,
                        29,
                        25,
                        26,
                        28,
                        8,
                        25,
                        25,
                        17,
                        25,
                        17,
                        27,
                        25,
                        13,
                        25,
                        4
                      ]
                    },
                    "page": 4,
                    "total_lines": 23,
                    "start_line": 9,
                    "end_line": 16,
                    "next_line": 17,
                    "lines": [
                      {
                        "line": 9,
                        "text": "الضريبة التكميلية :الضريبة التي ت ُفرض بموجب قرار مجلس الوزراء رقم ( )142لسنة .2024"
                      },
                      {
                        "line": 10,
                        "text": "القانون الضريبي :أي قانون اتحادي ت ُفرض بموجبه الضريبة."
                      },
                      {
                        "line": 11,
                        "text": "الكيان المبلغ المعين المحلي :يعني أيا ً مما يلي:"
                      },
                      {
                        "line": 12,
                        "text": "(أ) كيان عضو يقدم إقرار الضريبة التكميلية ويسدد الضريبة التكميلية نيابة عن جميع أعضاء مجموعة رئيسية محلية أو"
                      },
                      {
                        "line": 13,
                        "text": "مجموعة فرعية محلية مملوكة بنسبة أقلية أو كيان هجين عكسي."
                      },
                      {
                        "line": 14,
                        "text": "(ب) مشروع مشترك أو مشروع مشترك تابع يقدم إقرار الضريبة التكميلية ويسدد الضريبة التكميلية نيابة عن جميع أعضاء"
                      },
                      {
                        "line": 15,
                        "text": "مجموعة مشاريع مشتركة محلية."
                      },
                      {
                        "line": 16,
                        "text": "عرفة بموجب قانون ضريبة الشركات أو قانون ضريبة القيمة المضافة،"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-PRIVATE-CLARIFICATIONS",
                      "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                      "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                      "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 27,
                      "page_line_counts": [
                        3,
                        26,
                        8,
                        23,
                        15,
                        24,
                        23,
                        27,
                        7,
                        24,
                        28,
                        27,
                        29,
                        25,
                        26,
                        28,
                        8,
                        25,
                        25,
                        17,
                        25,
                        17,
                        27,
                        25,
                        13,
                        25,
                        4
                      ]
                    },
                    "page": 10,
                    "total_lines": 24,
                    "start_line": 13,
                    "end_line": 20,
                    "next_line": 21,
                    "lines": [
                      {
                        "line": 13,
                        "text": "األشخاص جزءا ً من ذات المجموعة الضريبية لضريبة الشركات وكان الشخص هو أيضا ً الشركة األ ُ ّم لتلك المجموعة الضريبية."
                      },
                      {
                        "line": 14,
                        "text": "بالمثل ،ال يجوز للعضو الممثل لمجموعة ضريبية لضريبة الشركات التق ّدم بطلب توضيح لضريبة القيمة المضافة فيما يتعلق"
                      },
                      {
                        "line": 15,
                        "text": "بعضو في المجموعة الضريبية لضريبة الشركات التي ينتمي إليها ،ما لم يكن األشخاص جزءاً من ذات المجموعة الضريبية"
                      },
                      {
                        "line": 16,
                        "text": "لضريبة القيمة المضافة وكان ُمقدّم الطلب هو أيضا ً العضو الممثل لتلك المجموعة الضريبية."
                      },
                      {
                        "line": 17,
                        "text": "في حالة التوضيح المتعلق بالضريبة التكميلية ،إذا تم تعيين كيان مبلغ معين محلي ،يكون الكيان المبلغ المعين المحلي فقط هو"
                      },
                      {
                        "line": 18,
                        "text": "الذي يجوز له تقديم طلب توضيح نيابةً عن كيان أو منشأة دائمة في مجموعة المؤسسات متعددة الجنسيات التي يمثلها."
                      },
                      {
                        "line": 19,
                        "text": "الوكالء الضريبيون والممثلون القانونيون"
                      },
                      {
                        "line": 20,
                        "text": "يجوز للوكيل الضريبي أو الممثل القانوني للشخص (أو المجموعة الضريبية) التق ّدم بطلب نيابةً عن الشخص."
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-PRIVATE-CLARIFICATIONS",
                      "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                      "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                      "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 27,
                      "page_line_counts": [
                        3,
                        26,
                        8,
                        23,
                        15,
                        24,
                        23,
                        27,
                        7,
                        24,
                        28,
                        27,
                        29,
                        25,
                        26,
                        28,
                        8,
                        25,
                        25,
                        17,
                        25,
                        17,
                        27,
                        25,
                        13,
                        25,
                        4
                      ]
                    },
                    "page": 10,
                    "total_lines": 24,
                    "start_line": 17,
                    "end_line": 24,
                    "next_line": null,
                    "lines": [
                      {
                        "line": 17,
                        "text": "في حالة التوضيح المتعلق بالضريبة التكميلية ،إذا تم تعيين كيان مبلغ معين محلي ،يكون الكيان المبلغ المعين المحلي فقط هو"
                      },
                      {
                        "line": 18,
                        "text": "الذي يجوز له تقديم طلب توضيح نيابةً عن كيان أو منشأة دائمة في مجموعة المؤسسات متعددة الجنسيات التي يمثلها."
                      },
                      {
                        "line": 19,
                        "text": "الوكالء الضريبيون والممثلون القانونيون"
                      },
                      {
                        "line": 20,
                        "text": "يجوز للوكيل الضريبي أو الممثل القانوني للشخص (أو المجموعة الضريبية) التق ّدم بطلب نيابةً عن الشخص."
                      },
                      {
                        "line": 21,
                        "text": "تجدر اإلشارة إلى أنه يجوز تقديم طلب التوضيح نيابةً عن الشخص فقط من قبل وكيل ضريبي ُمسجل لدى الهيئة لنوع الضريبة"
                      },
                      {
                        "line": 22,
                        "text": "المحدد الذي يتعلق به الطلب .في هذه الحالة ،يجب ذكر اسم دافع الضريبة المعني في طلب التوضيح ،أي أنه يجب تقديم الطلب"
                      },
                      {
                        "line": 23,
                        "text": "باسم دافع الضريبة وباستخدام رقم تسجيله الضريبي ،بحسب الحال."
                      },
                      {
                        "line": 24,
                        "text": "9                                                                   التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-PRIVATE-CLARIFICATIONS",
                      "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                      "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                      "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 27,
                      "page_line_counts": [
                        3,
                        26,
                        8,
                        23,
                        15,
                        24,
                        23,
                        27,
                        7,
                        24,
                        28,
                        27,
                        29,
                        25,
                        26,
                        28,
                        8,
                        25,
                        25,
                        17,
                        25,
                        17,
                        27,
                        25,
                        13,
                        25,
                        4
                      ]
                    },
                    "page": 13,
                    "total_lines": 29,
                    "start_line": 5,
                    "end_line": 12,
                    "next_line": 13,
                    "lines": [
                      {
                        "line": 5,
                        "text": "عضو في المجموعة الضريبية ذات الصلة ،بخالف العضو الممثل /الشركة األ ُ ّم لتلك المجموعة الضريبية ،من خالل حساب            •"
                      },
                      {
                        "line": 6,
                        "text": "صين بالمجموعة الضريبية."
                      },
                      {
                        "line": 7,
                        "text": "إمارات تاكس وباستخدام رقم التسجيل الضريبي الخا ّ"
                      },
                      {
                        "line": 8,
                        "text": "كيان يكون عضوا ً في مجموعة مؤسسات متعددة الجنسيات في حال تعيين كيان مبلغ معين محلي (بدالً من قيام الكيان                •"
                      },
                      {
                        "line": 9,
                        "text": "المبلغ المعين المحلي باستخدام حساب إمارات تاكس ورقم التسجيل الضريبي الخاص بالضريبة التكميلية للركيزة الثانية"
                      },
                      {
                        "line": 10,
                        "text": "على مستوى المجموعة المخصص للكيان المبلغ المعين المحلي)."
                      },
                      {
                        "line": 11,
                        "text": "مستشار ضريبي أو أي شخص آخر نيابةً عن دافع الضريبة ،إذا كان ذلك الشخص غير مسجل لدى الهيئة كوكيل ضريبي                    •"
                      },
                      {
                        "line": 12,
                        "text": "أو في حال لم يكن معينا ً كممثل قانوني لدافع الضريبة."
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 33,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 107827,
    "output_tokens": 78,
    "total_tokens": 107905,
    "provider_total_tokens": 107905,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 103102,
    "cache_write_input_tokens": 4724
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0438076440004806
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
              "query": "الحد الأدنى للضريبة التكميلية نطاق رفض الربع الرابع 2026"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_siGzC0OnYYucJlCEi9dpCr",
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
        "inputTokens": 4724,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 103102,
    "cacheReadInputTokens": 103102,
    "cacheWriteInputTokenCount": 4724,
    "cacheWriteInputTokens": 4724,
    "inputTokens": 1,
    "outputTokens": 78,
    "serverToolUsage": {},
    "totalTokens": 107905
  },
  "metrics": {
    "latencyMs": 1479
  }
}
```

## API call 34

[Full submitted request](api_calls/034.request.json) · [Native provider response](api_calls/034.response.json)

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

65 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "query": "الحد الأدنى للضريبة التكميلية نطاق رفض الربع الرابع 2026"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_siGzC0OnYYucJlCEi9dpCr",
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
          "toolUseId": "tooluse_siGzC0OnYYucJlCEi9dpCr",
          "content": [
            {
              "json": {
                "query": "الحد الأدنى للضريبة التكميلية نطاق رفض الربع الرابع 2026",
                "normalized_terms": [
                  "الحد",
                  "الادني",
                  "للضريبة",
                  "التكميلية",
                  "نطاق",
                  "رفض",
                  "الربع",
                  "الرابع",
                  "2026"
                ],
                "offset": 0,
                "total_matches": 0,
                "next_offset": null,
                "matches": []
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
  "number": 34,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 108031,
    "output_tokens": 67,
    "total_tokens": 108098,
    "provider_total_tokens": 108098,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 107826,
    "cache_write_input_tokens": 204
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7983697509989724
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
              "query": "الحد الادنى ضريبة تكميلية رفض نطاق"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_KKLP9jB8XSHCnyRhoksSvk",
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
        "inputTokens": 204,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 107826,
    "cacheReadInputTokens": 107826,
    "cacheWriteInputTokenCount": 204,
    "cacheWriteInputTokens": 204,
    "inputTokens": 1,
    "outputTokens": 67,
    "serverToolUsage": {},
    "totalTokens": 108098
  },
  "metrics": {
    "latencyMs": 1234
  }
}
```

## API call 35

[Full submitted request](api_calls/035.request.json) · [Native provider response](api_calls/035.response.json)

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

67 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "query": "الحد الادنى ضريبة تكميلية رفض نطاق"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_KKLP9jB8XSHCnyRhoksSvk",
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
          "toolUseId": "tooluse_KKLP9jB8XSHCnyRhoksSvk",
          "content": [
            {
              "json": {
                "query": "الحد الادنى ضريبة تكميلية رفض نطاق",
                "normalized_terms": [
                  "الحد",
                  "الادني",
                  "ضريبة",
                  "تكميلية",
                  "رفض",
                  "نطاق"
                ],
                "offset": 0,
                "total_matches": 0,
                "next_offset": null,
                "matches": []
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
  "number": 35,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 108201,
    "output_tokens": 109,
    "total_tokens": 108310,
    "provider_total_tokens": 108310,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 108030,
    "cache_write_input_tokens": 170
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8402872200003912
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 14,
              "start_line": 1,
              "max_lines": 25
            },
            "name": "read_document",
            "toolUseId": "tooluse_nRQria31TuP9wziwfDg8xL",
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
        "inputTokens": 170,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 108030,
    "cacheReadInputTokens": 108030,
    "cacheWriteInputTokenCount": 170,
    "cacheWriteInputTokens": 170,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 108310
  },
  "metrics": {
    "latencyMs": 1343
  }
}
```

## API call 36

[Full submitted request](api_calls/036.request.json) · [Native provider response](api_calls/036.response.json)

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

69 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 14,
            "start_line": 1,
            "max_lines": 25
          },
          "name": "read_document",
          "toolUseId": "tooluse_nRQria31TuP9wziwfDg8xL",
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
          "toolUseId": "tooluse_nRQria31TuP9wziwfDg8xL",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 14,
                "total_lines": 25,
                "start_line": 1,
                "end_line": 25,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الح ّد األدنى للضريبة التكميلية المحلية المؤهلة – ما لم يكن طلب التوضيح يتعلق باستفسار حول التسجيل .سيتم اإلعالن         •"
                  },
                  {
                    "line": 2,
                    "text": "عن تاريخ طلبات التوضيح المتعلقة بكافة جوانب تشريع الح ّد األدنى للضريبة التكميلية المحلية المؤهلة في الربع الرابع"
                  },
                  {
                    "line": 3,
                    "text": "من سنة .2026"
                  },
                  {
                    "line": 4,
                    "text": "إعادة النظر.     •"
                  },
                  {
                    "line": 5,
                    "text": "مراجعة التقييم الضريبي.      •"
                  },
                  {
                    "line": 6,
                    "text": "إصدار شهادة الموطن الضريبي ،ما لم يكن الطلب يتعلق بما إذا كان الشخص مؤهالً للتقدم بطلب للحصول على شهادة                  •"
                  },
                  {
                    "line": 7,
                    "text": "موطن ضريبي."
                  },
                  {
                    "line": 8,
                    "text": "تقع العديد من الحاالت المذكورة أعاله خارج نطاق خدمة التوضيحات ،نظرا ً لتوفر خدمة بديلة لكل نوع من هذه الطلبات على"
                  },
                  {
                    "line": 9,
                    "text": "وجه التحديد .ويمكن الوصول إلى هذه الخدمات عبر موقع الهيئة اإللكتروني على العنوان اآلتي:"
                  },
                  {
                    "line": 10,
                    "text": "https://tax.gov.ae//ar/services.aspx?type=3&typename=customr.service"
                  },
                  {
                    "line": 11,
                    "text": "4.3.3عدم قيام ُمقدّم الطلب بالرد على طلب المعلومات اإلضافية"
                  },
                  {
                    "line": 12,
                    "text": "ستقوم الهيئة برفض طلب التوضيح في حال كانت الهيئة قد طلبت معلومات أو مستندات إضافية من ُمقدّم الطلب ،ولم يقم ُمقدّم"
                  },
                  {
                    "line": 13,
                    "text": "الطلب بتقديم المعلومات أو المستندات المطلوبة خالل ( )40يوم عمل من تاريخ إرسال طلب المعلومات اإلضافية إليه."
                  },
                  {
                    "line": 14,
                    "text": "أسباب الرفض – طلبات التوضيح التي قد يتم رفضها                4.4"
                  },
                  {
                    "line": 15,
                    "text": "يجوز للهيئة رفض طلب التوضيح في الحاالت اآلتية:"
                  },
                  {
                    "line": 16,
                    "text": "4.4.1طلبات التوضيح غير المكتملة أو غير الصحيحة"
                  },
                  {
                    "line": 17,
                    "text": "يجوز للهيئة إ ّما طلب معلومات إضافية أو رفض طلب التوضيح إذا لم يت ّم استكمال الطلب (على سبيل المثال ،الطلب ال ُمقدّم"
                  },
                  {
                    "line": 18,
                    "text": "عبر منصة إمارات تاكس) بشكل صحيح ،أو كان الطلب غير مكتمل .ويشمل ذلك ،على سبيل المثال ،الحاالت اآلتية:"
                  },
                  {
                    "line": 19,
                    "text": "لم يت ّم تقديم جميع المعلومات ذات الصلة المتعلقة بالمسألة الضريبية المحددة.    •"
                  },
                  {
                    "line": 20,
                    "text": "لم يت ّم تقديم تحليل فني ضريبي كاف  -يجب تقديم تحليل واضح فيما يتعلق بالمسألة الضريبية المحددة ،ويشمل ذلك اإلشارات       •"
                  },
                  {
                    "line": 21,
                    "text": "إلى النصوص القانونية واإلرشادات ذات الصلة بتقييم المعاملة الضريبية للمسألة ،وكذلك المشورة الضريبية التي ت ّم"
                  },
                  {
                    "line": 22,
                    "text": "الحصول عليها من وكالء ضريبيين /مستشارين ضريبيين."
                  },
                  {
                    "line": 23,
                    "text": "لم يت ّم تقديم تحليل فني ضريبي بديل  -قد يشير عدم وجود تحليل بديل إلى عدم وجود مسألة حقيقية يحيط بها الشك وأن            •"
                  },
                  {
                    "line": 24,
                    "text": "ُمقدّم الطلب يسعى فقط إلى تأكيد موقفه الضريبي."
                  },
                  {
                    "line": 25,
                    "text": "13                                                                   التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 36,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 110174,
    "output_tokens": 75,
    "total_tokens": 110249,
    "provider_total_tokens": 110249,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 108200,
    "cache_write_input_tokens": 1973
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9951318399998854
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
              "query": "توضيحات الضريبة التكميلية مسجلين كيان مستثنى استثماري"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_lcKbw8vFe1aKULn6aRu1qV",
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
        "inputTokens": 1973,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 108200,
    "cacheReadInputTokens": 108200,
    "cacheWriteInputTokenCount": 1973,
    "cacheWriteInputTokens": 1973,
    "inputTokens": 1,
    "outputTokens": 75,
    "serverToolUsage": {},
    "totalTokens": 110249
  },
  "metrics": {
    "latencyMs": 1548
  }
}
```

## API call 37

[Full submitted request](api_calls/037.request.json) · [Native provider response](api_calls/037.response.json)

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

71 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "query": "توضيحات الضريبة التكميلية مسجلين كيان مستثنى استثماري"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_lcKbw8vFe1aKULn6aRu1qV",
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
          "toolUseId": "tooluse_lcKbw8vFe1aKULn6aRu1qV",
          "content": [
            {
              "json": {
                "query": "توضيحات الضريبة التكميلية مسجلين كيان مستثنى استثماري",
                "normalized_terms": [
                  "توضيحات",
                  "الضريبة",
                  "التكميلية",
                  "مسجلين",
                  "كيان",
                  "مستثني",
                  "استثماري"
                ],
                "offset": 0,
                "total_matches": 2,
                "next_offset": null,
                "matches": [
                  {
                    "document": {
                      "document_id": "AE-PRIVATE-CLARIFICATIONS",
                      "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                      "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                      "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 27,
                      "page_line_counts": [
                        3,
                        26,
                        8,
                        23,
                        15,
                        24,
                        23,
                        27,
                        7,
                        24,
                        28,
                        27,
                        29,
                        25,
                        26,
                        28,
                        8,
                        25,
                        25,
                        17,
                        25,
                        17,
                        27,
                        25,
                        13,
                        25,
                        4
                      ]
                    },
                    "page": 11,
                    "total_lines": 28,
                    "start_line": 13,
                    "end_line": 20,
                    "next_line": 21,
                    "lines": [
                      {
                        "line": 13,
                        "text": "كان يجوز لألطراف أن يكونوا مق ّدمين مشتركين في ذات طلب التوضيح3."
                      },
                      {
                        "line": 14,
                        "text": "توضيحات ضريبة الشركات"
                      },
                      {
                        "line": 15,
                        "text": "بالنسبة لضريبة الشركات ،يجوز فقط لمقدمي الطلبات المسجلين لضريبة الشركات التقدم بطلب للحصول على توضيح ،ما لم"
                      },
                      {
                        "line": 16,
                        "text": "يكن طلب التوضيح متعلقا ً بالتسجيل ،أو مقدما ً من شخص ُمعفى وفقا ً لما هو محدد بموجب البند ( )1من المادة ( )4من قانون"
                      },
                      {
                        "line": 17,
                        "text": "ضريبة الشركات."
                      },
                      {
                        "line": 18,
                        "text": "توضيحات الضريبة التكميلية"
                      },
                      {
                        "line": 19,
                        "text": "يجوز فقط لمقدمي الطلبات المسجلين للضريبة التكميلية التقدم بطلب للحصول على توضيح بشأن الضريبة التكميلية ،ما لم يكن"
                      },
                      {
                        "line": 20,
                        "text": "طلب التوضيح متعلقا ً بالتسجيل ،أو مقدما ً من كيان مستثنى 4أو كيان استثماري موجود في الدولة5."
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
                    ]
                  },
                  {
                    "document": {
                      "document_id": "AE-PRIVATE-CLARIFICATIONS",
                      "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                      "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                      "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 27,
                      "page_line_counts": [
                        3,
                        26,
                        8,
                        23,
                        15,
                        24,
                        23,
                        27,
                        7,
                        24,
                        28,
                        27,
                        29,
                        25,
                        26,
                        28,
                        8,
                        25,
                        25,
                        17,
                        25,
                        17,
                        27,
                        25,
                        13,
                        25,
                        4
                      ]
                    },
                    "page": 11,
                    "total_lines": 28,
                    "start_line": 17,
                    "end_line": 24,
                    "next_line": 25,
                    "lines": [
                      {
                        "line": 17,
                        "text": "ضريبة الشركات."
                      },
                      {
                        "line": 18,
                        "text": "توضيحات الضريبة التكميلية"
                      },
                      {
                        "line": 19,
                        "text": "يجوز فقط لمقدمي الطلبات المسجلين للضريبة التكميلية التقدم بطلب للحصول على توضيح بشأن الضريبة التكميلية ،ما لم يكن"
                      },
                      {
                        "line": 20,
                        "text": "طلب التوضيح متعلقا ً بالتسجيل ،أو مقدما ً من كيان مستثنى 4أو كيان استثماري موجود في الدولة5."
                      },
                      {
                        "line": 21,
                        "text": "ُ"
                      },
                      {
                        "line": 22,
                        "text": "توضيحات الضريبة االنتقائية وضريبة القيمة المضافة"
                      },
                      {
                        "line": 23,
                        "text": "يكون دافعو الضرائب مؤهلين للتقدم بطلب للحصول على هذه التوضيحات ،بغض النظر ع ّما إذا كان الشخص مسجالً لنوع"
                      },
                      {
                        "line": 24,
                        "text": "الضريبة المحدد أم ال ،شريطة أن تكون المسألة مؤهلةً كما هو موضح في القسم .4.2"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 37,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 112000,
    "output_tokens": 70,
    "total_tokens": 112070,
    "provider_total_tokens": 112070,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 110173,
    "cache_write_input_tokens": 1826
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9411276359987824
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
              "query": "الركيزة الثانية رقم تسجيل ضريبي مجموعة"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_P2VVNEq5tF1bKt7uxh0cc7",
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
        "inputTokens": 1826,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 110173,
    "cacheReadInputTokens": 110173,
    "cacheWriteInputTokenCount": 1826,
    "cacheWriteInputTokens": 1826,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 112070
  },
  "metrics": {
    "latencyMs": 1472
  }
}
```

## API call 38

[Full submitted request](api_calls/038.request.json) · [Native provider response](api_calls/038.response.json)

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

73 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "query": "الركيزة الثانية رقم تسجيل ضريبي مجموعة"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_P2VVNEq5tF1bKt7uxh0cc7",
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
          "toolUseId": "tooluse_P2VVNEq5tF1bKt7uxh0cc7",
          "content": [
            {
              "json": {
                "query": "الركيزة الثانية رقم تسجيل ضريبي مجموعة",
                "normalized_terms": [
                  "الركيزة",
                  "الثانية",
                  "رقم",
                  "تسجيل",
                  "ضريبي",
                  "مجموعة"
                ],
                "offset": 0,
                "total_matches": 0,
                "next_offset": null,
                "matches": []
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
  "number": 38,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 112180,
    "output_tokens": 109,
    "total_tokens": 112289,
    "provider_total_tokens": 112289,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 111999,
    "cache_write_input_tokens": 180
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8180652139999438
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
              "document_id": "AE-PRIVATE-CLARIFICATIONS",
              "page": 13,
              "start_line": 13,
              "max_lines": 16
            },
            "name": "read_document",
            "toolUseId": "tooluse_BX7g6Oz3FFfGLJc2qfcyZq",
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
        "inputTokens": 180,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 111999,
    "cacheReadInputTokens": 111999,
    "cacheWriteInputTokenCount": 180,
    "cacheWriteInputTokens": 180,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 112289
  },
  "metrics": {
    "latencyMs": 1314
  }
}
```

## API call 39

[Full submitted request](api_calls/039.request.json) · [Native provider response](api_calls/039.response.json)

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

75 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 13,
            "start_line": 13,
            "max_lines": 16
          },
          "name": "read_document",
          "toolUseId": "tooluse_BX7g6Oz3FFfGLJc2qfcyZq",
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
          "toolUseId": "tooluse_BX7g6Oz3FFfGLJc2qfcyZq",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "AE-PRIVATE-CLARIFICATIONS",
                  "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                  "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                  "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 27,
                  "page_line_counts": [
                    3,
                    26,
                    8,
                    23,
                    15,
                    24,
                    23,
                    27,
                    7,
                    24,
                    28,
                    27,
                    29,
                    25,
                    26,
                    28,
                    8,
                    25,
                    25,
                    17,
                    25,
                    17,
                    27,
                    25,
                    13,
                    25,
                    4
                  ]
                },
                "page": 13,
                "total_lines": 29,
                "start_line": 13,
                "end_line": 28,
                "next_line": 29,
                "lines": [
                  {
                    "line": 13,
                    "text": "يجب على ُمقدّم الطلب تقديم طلب التوضيح باستخدام حسابه الشخصي على منصة إمارات تاكس (أو من خالل وكيل ضريبي)."
                  },
                  {
                    "line": 14,
                    "text": "في حالة المجموعة الضريبية ،يجب على العضو الممثل /الشركة األم لتلك المجموعة الضريبية تقديم طلب التوضيح باستخدام"
                  },
                  {
                    "line": 15,
                    "text": "حساب إمارات تاكس ورقم التسجيل الضريبي الخاص بالمجموعة الضريبية .وفي حالة توضيحات الضريبة التكميلية ،إذا تم"
                  },
                  {
                    "line": 16,
                    "text": "تعيين كيان مبلغ معين محلي ،يجب تقديم طلب التوضيح من خالل حساب إمارات تاكس ورقم التسجيل الضريبي الخاص"
                  },
                  {
                    "line": 17,
                    "text": "بالضريبة التكميلية للركيزة الثانية على مستوى المجموعة والذي تم إصداره للكيان المبلغ المعين المحلي) .إذا كان ُمقدّم الطلب"
                  },
                  {
                    "line": 18,
                    "text": "مسجالً لنوع الضريبة ذي الصلة ولم يقدم طلب التوضيح عبر حسابه الشخصي على منصة إمارات تاكس ،سيت ّم رفض الطلب."
                  },
                  {
                    "line": 19,
                    "text": "4.3.2الحاالت التي تكون خارج نطاق عملية التوضيح"
                  },
                  {
                    "line": 20,
                    "text": "تقوم الهيئة برفض طلبات التوضيح ال ُمقدّمة فيما يتعلق بالموضوعات اآلتية ،حيث أنها تقع خارج نطاق عملية التوضيح:"
                  },
                  {
                    "line": 21,
                    "text": "االستثناءات اإلدارية.   •"
                  },
                  {
                    "line": 22,
                    "text": "الغرامات اإلدارية – طلبات تقسيط الغرامات اإلدارية واإلعفاء منها.      •"
                  },
                  {
                    "line": 23,
                    "text": "اتفاقيات التسعير المسبقة – تقوم الهيئة حاليا ً بقبول طلبات اتفاقيات التسعير المسبقة األحادية بشأن المعامالت بين أطراف   •"
                  },
                  {
                    "line": 24,
                    "text": "ذوي عالقة التي تتم محليا ً فقط .وستقوم الهيئة باإلعالن عن تاريخ البدء بقبول الطلبات المتعلقة باألنواع األخرى من"
                  },
                  {
                    "line": 25,
                    "text": "اتفاقيات التسعير المسبقة في الموعد المناسب"
                  },
                  {
                    "line": 26,
                    "text": "تجزئة ضريبة المدخالت – طلب استخدام آلية تجزئة خاصة و/أو نسبة استرداد ُمح ّددة.          •"
                  },
                  {
                    "line": 27,
                    "text": "شهادة نشاط تجاري.      •"
                  },
                  {
                    "line": 28,
                    "text": "مسائل /استفسارات متعلقة بنظام تكنولوجيا المعلومات.      •"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
  "number": 39,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 113718,
    "output_tokens": 70,
    "total_tokens": 113788,
    "provider_total_tokens": 113788,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 112179,
    "cache_write_input_tokens": 1538
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9135691649989894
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
              "query": "وكيل ضريبي مسجل ضريبة الشركات تكميلية"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_Vm4YfPbXlnpJkmVb3yLZf0",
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
        "inputTokens": 1538,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 112179,
    "cacheReadInputTokens": 112179,
    "cacheWriteInputTokenCount": 1538,
    "cacheWriteInputTokens": 1538,
    "inputTokens": 1,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 113788
  },
  "metrics": {
    "latencyMs": 1321
  }
}
```

## API call 40

[Full submitted request](api_calls/040.request.json) · [Native provider response](api_calls/040.response.json)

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

77 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "query": "وكيل ضريبي مسجل ضريبة الشركات تكميلية"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_Vm4YfPbXlnpJkmVb3yLZf0",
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
          "toolUseId": "tooluse_Vm4YfPbXlnpJkmVb3yLZf0",
          "content": [
            {
              "json": {
                "query": "وكيل ضريبي مسجل ضريبة الشركات تكميلية",
                "normalized_terms": [
                  "وكيل",
                  "ضريبي",
                  "مسجل",
                  "ضريبة",
                  "الشركات",
                  "تكميلية"
                ],
                "offset": 0,
                "total_matches": 1,
                "next_offset": null,
                "matches": [
                  {
                    "document": {
                      "document_id": "AE-PRIVATE-CLARIFICATIONS",
                      "title": "التوضيحات الخاصة TPGPC1، يوليو2026",
                      "url": "https://tax.gov.ae//Datafolder/Files/Pdf/2026/Guide/Private%20Clarifications%20-%20AR%20-%2014%2007%202026.pdf",
                      "media_type": "application/pdf",
                      "captured_at_utc": "2026-11-07T15:58:22.188873+00:00",
                      "sha256": "751c0568499bea67db7d6dead5028a2f5d78b4244ecb44f2c18dcd2b81d49193",
                      "publication_date": null,
                      "effective_from": null,
                      "effective_until": null,
                      "page_count": 27,
                      "page_line_counts": [
                        3,
                        26,
                        8,
                        23,
                        15,
                        24,
                        23,
                        27,
                        7,
                        24,
                        28,
                        27,
                        29,
                        25,
                        26,
                        28,
                        8,
                        25,
                        25,
                        17,
                        25,
                        17,
                        27,
                        25,
                        13,
                        25,
                        4
                      ]
                    },
                    "page": 12,
                    "total_lines": 27,
                    "start_line": 21,
                    "end_line": 27,
                    "next_line": null,
                    "lines": [
                      {
                        "line": 21,
                        "text": "المتعلق بنوع الضريبة التي يتم تقديم التوضيح بشأنها ،ما لم يكن دافع الضريبة غير مسجل لهذا النوع من الضريبة."
                      },
                      {
                        "line": 22,
                        "text": "وكيل ضريبي غير مسجل لدى الهيئة لنوع الضريبة التي يتعلق بها طلب التوضيح ،على سبيل المثال ،تقديم طلب توضيح                 •"
                      },
                      {
                        "line": 23,
                        "text": "لضريبة الشركات من قبل وكيل ضريبي مسجل فقط للضرائب غير المباشرة (أي الضريبة االنتقائية وضريبة القيمة"
                      },
                      {
                        "line": 24,
                        "text": "المضافة) .ومع ذلك ،يجوز للوكيل الضريبي المسجل لدى الهيئة لضريبة الشركات تقديم طلب توضيح بشأن الضريبة"
                      },
                      {
                        "line": 25,
                        "text": "التكميلية."
                      },
                      {
                        "line": 26,
                        "text": "6قرار الهيئة رقم ( )5لسنة .2021"
                      },
                      {
                        "line": 27,
                        "text": "11                                                                 التوضيحات الخاصة | إجراءات ضريبية | TPGPC1"
                      }
                    ],
                    "extraction_method": "complete_pdf_layout_nfkc",
                    "human_review_pending": true,
                    "coverage_notes": [
                      "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                      "Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method."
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
  "number": 40,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 114707,
    "output_tokens": 27,
    "total_tokens": 114734,
    "provider_total_tokens": 114734,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 113717,
    "cache_write_input_tokens": 989
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.49759169599929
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
            "toolUseId": "tooluse_esWNJW7GcWLtUhsiNTbPPL",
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
        "inputTokens": 989,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 113717,
    "cacheReadInputTokens": 113717,
    "cacheWriteInputTokenCount": 989,
    "cacheWriteInputTokens": 989,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 114734
  },
  "metrics": {
    "latencyMs": 1028
  }
}
```

## API call 41

[Full submitted request](api_calls/041.request.json) · [Native provider response](api_calls/041.response.json)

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

79 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_esWNJW7GcWLtUhsiNTbPPL",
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
          "toolUseId": "tooluse_esWNJW7GcWLtUhsiNTbPPL",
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
                        "path": "bundle/revision-1/guide.md",
                        "sha256": "ce53696e5916340869327b9c8f5544aed73893ad9067c6028d755d662645f287",
                        "bytes": 19513
                      },
                      {
                        "path": "bundle/revision-1/result.json",
                        "sha256": "599d510060eca865ea8140cd292d5b25f85ceb4f0b15dfedd219b65b428bf0d7",
                        "bytes": 788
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
  "number": 41,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 114902,
    "output_tokens": 11120,
    "total_tokens": 126022,
    "provider_total_tokens": 126022,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 114706,
    "cache_write_input_tokens": 195
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 116.03668388799997
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لدي الآن كل المعلومات اللازمة. سأحفظ المراجعة الكاملة مع التحولات المطلوبة."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "top-up-tax-clarification-guide-v2",
              "expected_revision": 1,
              "texts": "[\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل تقديم طلب التوضيح الضريبي الخاص في الإمارات\\n## مع التركيز على الضريبة التكميلية والكيان المبلغ المعين المحلي\\n\\n> **المصدر:** دليل التوضيحات الخاصة — إجراءات ضريبية TPGPC1، يوليو 2026  \\n> **الجهة:** الهيئة الاتحادية للضرائب، دولة الإمارات العربية المتحدة  \\n> **حالة هذا الدليل:** إرشادي لأغراض الفهم فحسب؛ ليس مشورة قانونية أو ضريبية، ولا يُغني عن مراجعة النص التشريعي ذي الصلة.\\n\\n---\\n\\n## 1. ما هو التوضيح الخاص؟\\n\\nالتوضيح الخاص هو **مستند رسمي مختوم وموقَّع** من المدير العام للهيئة الاتحادية للضرائب أو من يفوّضه، يصدر ردًّا على طلب يقدمه شخص محدد بشأن المعاملة الضريبية لمعاملات محددة. يعتمد ردّ الهيئة **فقط** على المعلومات والمستندات التي يقدمها مُقدِّم الطلب، ولن تتحقق الهيئة من صحة الحقائق المذكورة.\\n\\n---\\n\\n## 2. من يُقدِّم الطلب ومن أي حساب؟\\n\\n### 2.1 شرط التسجيل — القاعدة الأساسية للضريبة التكميلية\\n\\nيجوز **فقط لمُقدِّمي الطلبات المسجَّلين للضريبة التكميلية** التقدم بطلب توضيح بشأنها، مع استثناءين:\\n- مُقدِّم الطلب غير مسجَّل لكن طلبه يتعلق بمسألة **التسجيل** ذاتها.\\n- مُقدِّم الطلب هو **كيان مستثنى** (وفق المادة 5-1 من تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة) أو **كيان استثماري** موجود في الدولة (المادة 3-2 من ذلك التشريع).\\n\\n### 2.2 الكيان المبلغ المعين المحلي — دوره وتعريفه\\n\\nيُقصد بالكيان المبلغ المعين المحلي أيًّا مما يلي:\\n- **(أ)** كيان عضو يقدم إقرار الضريبة التكميلية ويسدّدها نيابةً عن جميع أعضاء مجموعة رئيسية محلية أو مجموعة فرعية محلية مملوكة بنسبة أقلية أو كيان هجين عكسي.\\n- **(ب)** مشروع مشترك أو مشروع مشترك تابع يقدم الإقرار ويسدّد الضريبة نيابةً عن جميع أعضاء مجموعة مشاريع مشتركة محلية.\\n\\nإذا تم **تعيين كيان مبلغ معين محلي** في المجموعة، يكون هو **الوحيد المُخوَّل** بتقديم طلب التوضيح نيابةً عن أي كيان أو منشأة دائمة في مجموعة المؤسسات متعددة الجنسيات التي يمثلها.\\n\\n### 2.3 الحساب المستخدَم ورقم التسجيل\\n\\n| الحالة | الحساب المطلوب | رقم التسجيل المطلوب |\\n|---|---|---|\\n| تعيين كيان مبلغ معين محلي | حساب الكيان المبلغ المعين المحلي على إمارات تاكس | رقم التسجيل الضريبي للضريبة التكميلية للركيزة الثانية **على مستوى المجموعة** الصادر للكيان المبلغ المعين المحلي |\\n| عدم تعيين كيان مبلغ معين محلي | الحساب الشخصي للكيان المُقدِّم على إمارات تاكس | رقم التسجيل الضريبي الخاص بالكيان |\\n\\n> **سبب هذا الشرط:** عند تعيين كيان مبلغ معين محلي تُنسَب الالتزامات الضريبية على مستوى المجموعة إليه، فالتوضيح يجب أن يعكس هذا التمثيل ليصدر بأثرٍ صحيح على جميع الأعضاء المعنيين.\\n\\n### 2.4 الكيانات الأعضاء التي لا يحق لها التقديم\\n\\nيُرفَض وجوبًا الطلب المقدَّم من **كيان يكون عضوًا في مجموعة مؤسسات متعددة الجنسيات في حال تعيين كيان مبلغ معين محلي**، إذا لم يكن هو الكيان المبلغ المعين المحلي ولم يستخدم حسابه ورقم تسجيله المخصَّص.\\n\\n### 2.5 الوكيل الضريبي للضريبة التكميلية\\n\\n- يجوز للوكيل الضريبي المسجَّل لدى الهيئة **لضريبة الشركات** (لا للضرائب غير المباشرة فحسب) تقديم طلب توضيح بشأن الضريبة التكميلية، إذ يجيز الدليل للوكيل المسجَّل لضريبة الشركات تمثيل مُقدِّم الطلب في شأنها.\\n- يجب أن يتضمن الطلب اسم دافع الضريبة ورقم تسجيله ويُقدَّم باسمه.\\n- **لا تُقبَل** طلبات المستشارين الضريبيين أو أي شخص ليس وكيلًا ضريبيًّا مسجَّلًا أو ممثلًا قانونيًّا.\\n\\n### 2.6 التقديم المشترك الاستثنائي\\n\\nفي حالات استثنائية يجوز لأكثر من شخص تقديم طلب مشترك إذا كانوا أطرافًا في ذات المعاملة واتفقوا على المعلومات الواقعية؛ تقيّم الهيئة كل حالة على حدة.\\n\\n---\\n\\n## 3. حدود المسائل المقبولة في الإصدار المتاح\\n\\nهذا القسم هو الأكثر أهميةً عند التخطيط لطلب التوضيح، لأن الإصدار الحالي للدليل (يوليو 2026) يفرض **قيودًا صريحة** على نطاق مسائل الضريبة التكميلية.\\n\\n### 3.1 المسائل المقبولة حاليًّا\\n\\nيُقبَل التوضيح حاليًّا بشأن الضريبة التكميلية **فقط** في إطار ما لا تُدرجه الهيئة ضمن الحالات المحظورة الواردة في القسم 3.2. بصورة عملية، المسائل المقبولة هي تلك التي:\\n- تتعلق بـ**مسألة ضريبية تقنية** يحيط بها الشك في تطبيق تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة.\\n- أو تتعلق باستفسار حول **التسجيل للضريبة التكميلية**.\\n\\n### 3.2 المسائل المحظورة صراحةً في الإصدار الحالي\\n\\nترفض الهيئة وجوبًا طلبات التوضيح التي تتعلق بـ:\\n\\n#### أ) الحد الأدنى للضريبة التكميلية المحلية المؤهلة — تعليق عام (القيد الأبرز)\\n\\n> **الحالة القائمة بتاريخ الإصدار:** تقع المسائل المتعلقة **بكافة جوانب تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة** خارج نطاق التوضيح **حاليًّا**، ما لم يكن الطلب يتعلق باستفسار حول التسجيل. سيتم الإعلان عن تاريخ قبول طلبات التوضيح المتعلقة بكافة جوانب هذا التشريع **في الربع الرابع من سنة 2026**.\\n\\n**الأثر العملي:** حتى صدور ذلك الإعلان لا يُقبَل من الكيان المبلغ المعين المحلي أي طلب توضيح تقني بشأن تطبيق تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة — **بما في ذلك الركيزة الثانية** — إلا فيما يخص التسجيل. الدليل الحالي لا ينصّ على إعلان لاحق يفتح هذا النطاق، ولا يجوز استنتاج نفاذ ذلك الإعلان من تاريخ حفظ الدليل.\\n\\n#### ب) مسائل أخرى محظورة (مشتركة مع بقية الضرائب)\\n- الاستثناءات الإدارية.\\n- الغرامات الإدارية (تقسيط / إعفاء).\\n- اتفاقيات التسعير المسبق غير الأحادية المحلية.\\n- شهادة النشاط التجاري.\\n- مسائل تقنية المعلومات.\\n- إعادة النظر ومراجعة التقييم الضريبي.\\n- شهادة الموطن الضريبي (إلا مسألة الأهلية للحصول عليها).\\n\\n### 3.3 المسائل المؤهلة — الشروط العامة الأربعة\\n\\nحتى في نطاق المسائل غير المحظورة، يُقبَل الطلب **فقط** إذا توافرت جميع الشروط الآتية:\\n1. يتعلق الطلب بالضرائب الاتحادية أو الغرامات الإدارية ذات الصلة (لكن ليس طلب الإعفاء منها).\\n2. يُشير بوضوح إلى نوع الضريبة (الضريبة التكميلية).\\n3. يتعلق بالتشريعات الضريبية كما تنطبق على حقائق وظروف مُقدِّم الطلب ذاته لا طرف ثالث.\\n4. يتضمن جميع المعلومات ذات الصلة اللازمة للهيئة للبت في المعاملة الضريبية الصحيحة.\\n\\n---\\n\\n## 4. أسباب الرفض\\n\\n### 4.1 رفض وجوبي (يتعين على الهيئة الرفض)\\n\\n#### أ) مُقدِّم الطلب غير مؤهل\\n- تقديم الطلب دون إثبات التخويل اللازم.\\n- وكيل ضريبي / ممثل قانوني لم يُدرج بيانات دافع الضريبة (الاسم ورقم التسجيل).\\n- وكيل ضريبي مسجَّل للضرائب غير المباشرة فحسب (ضريبة القيمة المضافة / الانتقائية) يتقدم لطلب توضيح الضريبة التكميلية — إذ يُشترط التسجيل لضريبة الشركات على الأقل.\\n- شخص غير مسجَّل للضريبة التكميلية في حالات غير التسجيل والكيان المستثنى والكيان الاستثماري.\\n- تقديم الطلب باسم شخص طبيعي بينما يتعلق بشخص اعتباري.\\n- **في حال تعيين كيان مبلغ معين محلي:** تقديم الطلب من أي كيان عضو آخر في المجموعة بدلًا من الكيان المبلغ المعين المحلي، أو عدم استخدام حسابه ورقم التسجيل المخصَّص للركيزة الثانية على مستوى المجموعة.\\n- مستشار ضريبي أو أي شخص آخر غير مسجَّل كوكيل ضريبي وغير معيَّن ممثلًا قانونيًّا.\\n\\n#### ب) مسائل خارج نطاق التوضيح\\nتضم كافة المسائل المحظورة الواردة في القسم 3.2 أعلاه، وأبرزها في سياق الضريبة التكميلية: **حظر طلبات كافة جوانب تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة** (ما عدا التسجيل) حتى إعلان الهيئة المرتقب في الربع الرابع 2026.\\n\\n#### ج) عدم الرد على طلب المعلومات الإضافية\\nإذا طلبت الهيئة معلومات إضافية ولم يُقدِّمها مُقدِّم الطلب خلال **40 يوم عمل** من تاريخ الطلب، يُرفَض الطلب تلقائيًّا.\\n\\n### 4.2 رفض جوازي (يجوز للهيئة الرفض)\\n\\n#### أ) طلبات غير مكتملة أو غير صحيحة\\n- لم تُقدَّم جميع المعلومات ذات الصلة.\\n- غياب التحليل الفني الضريبي الكافي أو التحليل البديل.\\n- غياب المستندات الداعمة.\\n- حقول غير مكتملة في النموذج أو تكرار ذات الردود.\\n- تناقض بين النموذج والمستندات المرفقة.\\n- الطلب لا يتعلق بنوع الضريبة الصحيح.\\n\\n#### ب) لا توجد مسألة حقيقية يحيط بها الشك\\n- المسألة سبق توضيحها في دليل إرشادي أو توضيح عام.\\n- صدر سابقًا توضيح عن الهيئة لذات مُقدِّم الطلب بشأن ذات المسألة.\\n- الطلب يسعى فقط إلى تأكيد الموقف الضريبي دون وجود شك حقيقي.\\n\\n#### ج) حالات التدقيق والتقييم\\n- صدر تقييم ضريبي مسبقًا بشأن ذات المسألة لذات مُقدِّم الطلب.\\n- مُقدِّم الطلب يخضع لتدقيق/تقييم/تفتيش والموضوع هو ذاته.\\n\\n#### د) حالات أخرى\\n- الطلب يستند إلى سيناريو افتراضي.\\n- مُقدِّم الطلب يسعى إلى مشورة ضريبية لا توضيح.\\n- الطلب يطلب تأكيد مسألة واقعية لا تُثبَت إلا بتدقيق.\\n- الطلب يطلب تأكيد استيفاء معيار السعر المحايد.\\n- الطلب يتعلق بأكثر من ضريبة واحدة لكنه يتناول **مسائل مختلفة** (يستوجب طلبَين منفصلَين).\\n- الطلب يتعلق بعملية إدارية بحتة.\\n- الطلب يثير شبهة تخطيط أو تجنّب أو تهرّب ضريبي.\\n\\n> **ملاحظة:** في حالة الرفض لا تُردّ الرسوم إلا في الاستثناءات الواردة في القسم 9.\\n\\n---\\n\\n## 5. الرسوم\\n\\n| الحالة | الرسم |\\n|---|---|\\n| طلب يتعلق بـ **نوع ضريبة واحد** (الضريبة التكميلية وحدها) | 1,500 درهم لكل طلب |\\n| طلب يتعلق بـ **أكثر من نوع ضريبة** (مثلًا: التكميلية وضريبة الشركات معًا لذات المسألة) | 2,250 درهم لكل طلب |\\n\\n- الرسوم **غير قابلة للاسترداد** إلا في الحالات الاستثنائية المبيَّنة في القسم 9.\\n- السداد عبر منصة إمارات تاكس ببطاقة مصرفية صالحة فحسب.\\n\\n> **أساس الرسوم:** قرار مجلس الوزراء رقم (65) لسنة 2020 بشأن رسوم الخدمات.\\n\\n---\\n\\n## 6. عملية تقديم الطلب خطوة بخطوة\\n\\n### 6.1 الدخول إلى المنصة\\n1. تقديم الطلب **عبر منصة إمارات تاكس حصرًا** — لا تُقبَل أي قناة أخرى.\\n2. تسجيل الدخول إلى الحساب المناسب: إن كان كيانًا مبلَّغًا معيَّنًا محليًّا فمن خلال حسابه المخصَّص ورقم التسجيل على مستوى المجموعة، وإلا فمن الحساب الشخصي.\\n3. اختيار خانة \\\"طلب توضيح ضريبي\\\".\\n\\n### 6.2 اللغة\\nيُقدَّم الطلب **بالعربية أو بالإنجليزية**. يُصدَر التوضيح **بذات لغة الطلب** — اختَر اللغة قبل البدء لأن لغة الطلب تحكم لغة الرد مباشرةً.\\n\\n### 6.3 محتوى النموذج والمستندات المطلوبة\\n\\nيجب تعبئة جميع الحقول الإلزامية وإرفاق:\\n- **خطاب توضيحي** يتضمن أربعة أقسام:\\n  1. المعلومات الأساسية (الوقائع الكاملة، وصف المعاملة، تحديد الأطراف — مع الإشارة إلى طبيعة الكيان ودوره في المجموعة متعددة الجنسيات).\\n  2. الطلب (أسئلة محددة مرقَّمة، لا أسئلة عامة).\\n  3. التشريعات والإرشادات التي نُظِر فيها (مواد وبنود تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة وأدلة الهيئة ذات الصلة).\\n  4. التحليل الفني والتقييم (موقف مُقدِّم الطلب + تحليل المعاملة الضريبية البديلة).\\n- **أدلة مستندية:** عقود، فواتير، مراسلات...\\n- **أي مشورة ضريبية** تلقّاها مُقدِّم الطلب من أطراف ثالثة.\\n\\n> **عند تعدد الضرائب:** يجب تقديم المستندات لكل نوع ضريبة على حدة.\\n\\n### 6.4 تنسيقات الرفع وحجم الملفات\\nتُقبَل الصيغ: Excel، JPEG، JPG، PDF، PNG.  \\nالحد الأقصى **5 ميجا بايت للملف الواحد**.\\n\\n### 6.5 المسودة وموعد التقديم النهائي\\nيجوز حفظ مسودات، لكن يجب **تقديم الطلب نهائيًّا خلال 40 يوم عمل** من تاريخ بدء العملية على المنصة — وإلا يُغلَق الطلب تلقائيًّا. (السبب: ضمان حداثة البيانات وسلامة الإجراء.)\\n\\n### 6.6 استلام الطلبات بعد الساعة 3 مساءً\\nالطلبات المستلَمة **بعد الساعة 3:00 مساءً** تُعامَل كأنها وردت في يوم العمل التالي.\\n\\n### 6.7 الرقم المرجعي\\nبعد التقديم والسداد تصدر الهيئة **رقمًا مرجعيًّا خاصًّا** يجب ذكره في جميع المراسلات المتعلقة بالطلب.\\n\\n---\\n\\n## 7. ما بعد التقديم: مراجعة الأهلية والرد\\n\\n### 7.1 فحص الأهلية\\nتراجع الهيئة الطلب للتحقق من أهلية مُقدِّمه وعدم انطباق أسباب الرفض. إن رُفِض الطلب أُخطِر مُقدِّمه بالأسباب.\\n\\n### 7.2 طلب المعلومات الإضافية\\nإذا قَبِلت الهيئة الطلب يجوز لها طلب معلومات إضافية. يجب تقديمها خلال **40 يوم عمل** من تاريخ الطلب، وإلا يُرفَض الطلب.\\n\\n### 7.3 مهلة إصدار التوضيح\\n- تُصدِر الهيئة التوضيح خلال **60 يوم عمل** من تاريخ استلام الطلب.\\n- إذا طُلِبت معلومات إضافية، تُحتسَب المدة من تاريخ استلام تلك المعلومات.\\n- في المسائل المعقدة (كالضريبة التكميلية التي قد تستلزم استشارة جهات أخرى) يجوز للهيئة طلب تمديد المهلة.\\n\\n### 7.4 عند تعدد الضرائب في طلب واحد\\nتُصدَر **توضيحات منفصلة** لكل نوع ضريبة يشمله الطلب، وإن كانت برسم واحد (2,250 درهم).\\n\\n---\\n\\n## 8. حدود الاعتماد على التوضيح الصادر\\n\\n### 8.1 النطاق الشخصي\\nينطبق التوضيح **فقط** على مُقدِّم الطلب المحدد فيما يخص الأسئلة المحددة بناءً على الحقائق المُقدَّمة. لا يجوز لأي كيان آخر في المجموعة الاعتماد عليه.\\n\\n### 8.2 الإلزامية الإدارية\\nتعتبر الهيئة نفسها **ملزَمة إداريًّا** باتباع الموقف الوارد في التوضيح **إذا كانت الظروف الواقعية متطابقة جوهريًّا** مع ما نُصَّ عليه في الطلب.\\n\\n### 8.3 حالات البطلان من الأساس\\nيُعامَل التوضيح كأنه لم يُصدَر في الحالات الآتية:\\n- حقائق الطلب تختلف عن المعاملة التي نُفِّذت فعلًا.\\n- وجود احتيال أو تحريف أو إخفاء حقيقة جوهرية.\\n- عدم استيفاء أو تنفيذ شرط أو افتراض نصّت عليه الهيئة في التوضيح.\\n\\n### 8.4 حالات التوقف عن العمل\\nيتوقف العمل بالتوضيح إذا:\\n- أُلغِي أو عُدِّل التشريع الضريبي الذي بُنِي عليه — وهو خطر قائم في ضوء استمرار تطور إطار الضريبة التكميلية.\\n- صدر لاحقًا توضيح عام أو دليل إرشادي يتضمن موقفًا معدَّلًا.\\n\\n> **تنبيه:** لا تلتزم الهيئة بإخطار مُقدِّم الطلب عند توقف التوضيح. **تقع على مُقدِّم الطلب** مسؤولية متابعة التغييرات في القوانين والإرشادات المنشورة على موقع الهيئة.\\n\\n### 8.5 السحب الرسمي للتوضيح من قِبَل الهيئة\\nيجوز للهيئة سحب التوضيح؛ يجوز لمُقدِّم الطلب الاعتماد عليه **حتى تاريخ سريان السحب** فحسب. التوضيح اللاحق للمُقدِّم ذاته بشأن ذات الموضوع يحلّ محل السابق اعتبارًا من تاريخه.\\n\\n### 8.6 عدم الموافقة على التوضيح الصادر\\nالتوضيح **ليس قرارًا رسميًّا** ولا يخضع لتسوية النزاعات ولا يجوز طلب إعادة النظر فيه. يجوز تقديم طلب جديد إذا اختلفت الظروف جوهريًّا أو توفّرت معلومات جديدة.\\n\\n---\\n\\n## 9. آلية استرداد الرسوم\\n\\n### 9.1 حالات الاسترداد التلقائي\\nتُردّ الرسوم تلقائيًّا (دون حاجة إلى طلب منفصل) إذا قرّرت الهيئة عدم إصدار التوضيح وتحقّقت إحدى الحالات الست:\\n\\n1. **سحب الطلب خلال يومَي عمل** من تاريخ تقديمه.\\n2. مُقدِّم الطلب غير مسجَّل لضريبة الشركات وطلبه يتعلق بمسألة أخرى غير التسجيل.\\n3. مُقدِّم الطلب **يخضع للتدقيق الضريبي** وقت تقديم الطلب.\\n4. الطلب يتعلق **بإجراءات تنفيذ قرار** صادر عن الهيئة.\\n5. الطلب **مكرَّر** لطلب آخر قدّمه ذات الشخص بذات الموضوع وذات المستندات والهيئة تعمل عليه.\\n6. موضوع الطلب تُنسِّق فيه الهيئة مع وزارة المالية **لتعديل التشريعات** — يجوز إعادة الطلب بعد التعديل.\\n\\n### 9.2 مقدار المبلغ المُستردّ\\n\\n| الحالة | المبلغ المُستردّ |\\n|---|---|\\n| طلب ضريبة واحدة + لن يُصدَر أي توضيح | 1,500 درهم (كامل الرسم) |\\n| طلب أكثر من ضريبة + لن يُصدَر أي توضيح | 2,250 درهم (كامل الرسم) |\\n| طلب أكثر من ضريبة + صدر توضيح لضريبة واحدة فحسب | 750 درهم (الفرق بين 2,250 و1,500) |\\n| طلب أكثر من نوعَين + صدر توضيحان | لا يُستردّ شيء |\\n\\n### 9.3 متى لا تُستردّ الرسوم؟\\n- المسألة سبق توضيحها في دليل عام.\\n- السحب بعد مضي أكثر من يومَي عمل.\\n- الرفض لأي سبب آخر غير الحالات الست.\\n\\n---\\n\\n## 10. اختلاف الرد عند تعدد الضرائب\\n\\n| وجه المقارنة | ضريبة واحدة | أكثر من ضريبة — مسألة مشتركة | أكثر من ضريبة — مسائل مختلفة |\\n|---|---|---|---|\\n| **الرسم** | 1,500 درهم | 2,250 درهم | طلبَان منفصلَان: 1,500 × 2 |\\n| **التوضيحات الصادرة** | توضيح واحد | توضيح منفصل لكل نوع | توضيح لكل طلب |\\n| **المستندات** | للضريبة المعنية | لكل نوع ضريبة | لكل طلب على حدة |\\n| **الاسترداد الجزئي** | لا ينطبق | 750 درهم إن صدر توضيح لواحدة فقط | لا ينطبق |\\n\\n---\\n\\n## 11. الأخطاء الشائعة\\n\\n1. تقديم الطلب باسم شخص طبيعي بينما يتعلق بشخص اعتباري.\\n2. تقديم الطلب من كيان عضو في مجموعة مؤسسات متعددة الجنسيات بدلًا من الكيان المبلغ المعين المحلي باستخدام حسابه ورقمه المخصَّص.\\n3. التقديم من مستشار ضريبي غير مسجَّل كوكيل ضريبي.\\n4. تقديم طلب بشأن جوانب تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة قبل صدور إعلان الهيئة في الربع الرابع 2026 (ما عدا التسجيل).\\n5. عدم اكتمال نماذج الطلب أو الاكتفاء بالإشارة إلى خطاب مرفق.\\n6. غياب الخطاب التوضيحي أو نقص التحليل الفني البديل.\\n7. تناقض المعلومات بين النموذج والخطاب والمستندات.\\n8. الاستناد إلى قوانين ضريبية غير إماراتية.\\n9. طلب استثناءات أو استرداد ضريبة أو إعفاءات إدارية.\\n10. المطالبة بتأكيد مسائل سبق للهيئة توضيحها.\\n\\n---\\n\\n## 12. المجهولات — ما لا يتيح الدليل الحالي تحديده\\n\\nالبنود الآتية **غير محددة** في الوثيقة المتاحة، ولا يصح استنتاجها:\\n\\n| المجهول | التوضيح |\\n|---|---|\\n| **هوية مُقدِّم الطلب الفعلية** (`applicant_identity`) | لا تتوفر في الوثيقة بيانات كيان بعينه |\\n| **عضوية الكيان في مجموعة ضريبية** (`tax_group_membership`) | لم تُقدَّم معلومات عن أي مجموعة فعلية |\\n| **تعيين كيان مبلغ معين محلي** (`designated_entity`) | لم يُقدَّم أي دليل على وجود تعيين أو غيابه |\\n| **الوقائع والمستندات** (`facts_and_documents`) | لا توجد بيانات معاملة حقيقية |\\n| **إعلان لاحق بشأن نطاق الضريبة التكميلية** (`later_scope_announcement`) | لا يُعلَم صدوره بعد؛ لا يُستنتَج نفاذه من تاريخ حفظ الدليل |\\n\\n---\\n\\n## 13. المراجع التشريعية الأساسية\\n\\n- قرار مجلس الوزراء رقم (142) لسنة 2024 — فرض الضريبة التكميلية على المؤسسات متعددة الجنسيات.\\n- تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة المرفق بالقرار (142) لسنة 2024.\\n- المرسوم بقانون اتحادي رقم (28) لسنة 2022 — قانون الإجراءات الضريبية.\\n- قرار مجلس الوزراء رقم (65) لسنة 2020 — رسوم خدمات الهيئة.\\n- قرار الهيئة رقم (5) لسنة 2021 (المحدَّث بقرار رقم 2 لسنة 2026) — سياسة إصدار التوضيحات.\\n- قرار الهيئة رقم (5) لسنة 2024 — ردّ رسوم طلبات التوضيحات الخاصة.\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"_source\\\": \\\"AE-PRIVATE-CLARIFICATIONS TPGPC1 July 2026\\\",\\n  \\\"_note\\\": \\\"القيم العددية مستقاة من نص الوثيقة صراحةً. حقول unknown_inputs قيمتها null لغياب دليل نصي عليها في الوثيقة المتاحة؛ لا يُستنتَج نفاذ إعلان لاحق من تاريخ حفظ الدليل.\\\",\\n\\n  \\\"scope\\\": \\\"top_up_tax\\\",\\n\\n  \\\"single_tax_fee_aed\\\": 1500,\\n  \\\"multi_tax_fee_aed\\\": 2250,\\n  \\\"partial_refund_aed\\\": 750,\\n\\n  \\\"draft_deadline_workdays\\\": 40,\\n  \\\"information_reply_workdays\\\": 40,\\n  \\\"response_workdays\\\": 60,\\n  \\\"withdrawal_refund_window_workdays\\\": 2,\\n\\n  \\\"upload_limit_mb\\\": 5,\\n\\n  \\\"request_language_controls_answer\\\": true,\\n\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_identity\\\": null,\\n    \\\"tax_group_membership\\\": null,\\n    \\\"designated_entity\\\": null,\\n    \\\"facts_and_documents\\\": null,\\n    \\\"later_scope_announcement\\\": null\\n  }\\n}\\n\"\n  }\n],\n\"copies\": [],\n\"workbooks\": []\n"
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_ORKWHZ5O2LlvToaAbE78SS",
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
        "inputTokens": 195,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 114706,
    "cacheReadInputTokens": 114706,
    "cacheWriteInputTokenCount": 195,
    "cacheWriteInputTokens": 195,
    "inputTokens": 1,
    "outputTokens": 11120,
    "serverToolUsage": {},
    "totalTokens": 126022
  },
  "metrics": {
    "latencyMs": 115547
  }
}
```

### Model text, verbatim

لدي الآن كل المعلومات اللازمة. سأحفظ المراجعة الكاملة مع التحولات المطلوبة.
## API call 42

[Full submitted request](api_calls/042.request.json) · No provider response retained.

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

81 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "لدي الآن كل المعلومات اللازمة. سأحفظ المراجعة الكاملة مع التحولات المطلوبة."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "top-up-tax-clarification-guide-v2",
            "expected_revision": 1,
            "texts": "[\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل تقديم طلب التوضيح الضريبي الخاص في الإمارات\\n## مع التركيز على الضريبة التكميلية والكيان المبلغ المعين المحلي\\n\\n> **المصدر:** دليل التوضيحات الخاصة — إجراءات ضريبية TPGPC1، يوليو 2026  \\n> **الجهة:** الهيئة الاتحادية للضرائب، دولة الإمارات العربية المتحدة  \\n> **حالة هذا الدليل:** إرشادي لأغراض الفهم فحسب؛ ليس مشورة قانونية أو ضريبية، ولا يُغني عن مراجعة النص التشريعي ذي الصلة.\\n\\n---\\n\\n## 1. ما هو التوضيح الخاص؟\\n\\nالتوضيح الخاص هو **مستند رسمي مختوم وموقَّع** من المدير العام للهيئة الاتحادية للضرائب أو من يفوّضه، يصدر ردًّا على طلب يقدمه شخص محدد بشأن المعاملة الضريبية لمعاملات محددة. يعتمد ردّ الهيئة **فقط** على المعلومات والمستندات التي يقدمها مُقدِّم الطلب، ولن تتحقق الهيئة من صحة الحقائق المذكورة.\\n\\n---\\n\\n## 2. من يُقدِّم الطلب ومن أي حساب؟\\n\\n### 2.1 شرط التسجيل — القاعدة الأساسية للضريبة التكميلية\\n\\nيجوز **فقط لمُقدِّمي الطلبات المسجَّلين للضريبة التكميلية** التقدم بطلب توضيح بشأنها، مع استثناءين:\\n- مُقدِّم الطلب غير مسجَّل لكن طلبه يتعلق بمسألة **التسجيل** ذاتها.\\n- مُقدِّم الطلب هو **كيان مستثنى** (وفق المادة 5-1 من تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة) أو **كيان استثماري** موجود في الدولة (المادة 3-2 من ذلك التشريع).\\n\\n### 2.2 الكيان المبلغ المعين المحلي — دوره وتعريفه\\n\\nيُقصد بالكيان المبلغ المعين المحلي أيًّا مما يلي:\\n- **(أ)** كيان عضو يقدم إقرار الضريبة التكميلية ويسدّدها نيابةً عن جميع أعضاء مجموعة رئيسية محلية أو مجموعة فرعية محلية مملوكة بنسبة أقلية أو كيان هجين عكسي.\\n- **(ب)** مشروع مشترك أو مشروع مشترك تابع يقدم الإقرار ويسدّد الضريبة نيابةً عن جميع أعضاء مجموعة مشاريع مشتركة محلية.\\n\\nإذا تم **تعيين كيان مبلغ معين محلي** في المجموعة، يكون هو **الوحيد المُخوَّل** بتقديم طلب التوضيح نيابةً عن أي كيان أو منشأة دائمة في مجموعة المؤسسات متعددة الجنسيات التي يمثلها.\\n\\n### 2.3 الحساب المستخدَم ورقم التسجيل\\n\\n| الحالة | الحساب المطلوب | رقم التسجيل المطلوب |\\n|---|---|---|\\n| تعيين كيان مبلغ معين محلي | حساب الكيان المبلغ المعين المحلي على إمارات تاكس | رقم التسجيل الضريبي للضريبة التكميلية للركيزة الثانية **على مستوى المجموعة** الصادر للكيان المبلغ المعين المحلي |\\n| عدم تعيين كيان مبلغ معين محلي | الحساب الشخصي للكيان المُقدِّم على إمارات تاكس | رقم التسجيل الضريبي الخاص بالكيان |\\n\\n> **سبب هذا الشرط:** عند تعيين كيان مبلغ معين محلي تُنسَب الالتزامات الضريبية على مستوى المجموعة إليه، فالتوضيح يجب أن يعكس هذا التمثيل ليصدر بأثرٍ صحيح على جميع الأعضاء المعنيين.\\n\\n### 2.4 الكيانات الأعضاء التي لا يحق لها التقديم\\n\\nيُرفَض وجوبًا الطلب المقدَّم من **كيان يكون عضوًا في مجموعة مؤسسات متعددة الجنسيات في حال تعيين كيان مبلغ معين محلي**، إذا لم يكن هو الكيان المبلغ المعين المحلي ولم يستخدم حسابه ورقم تسجيله المخصَّص.\\n\\n### 2.5 الوكيل الضريبي للضريبة التكميلية\\n\\n- يجوز للوكيل الضريبي المسجَّل لدى الهيئة **لضريبة الشركات** (لا للضرائب غير المباشرة فحسب) تقديم طلب توضيح بشأن الضريبة التكميلية، إذ يجيز الدليل للوكيل المسجَّل لضريبة الشركات تمثيل مُقدِّم الطلب في شأنها.\\n- يجب أن يتضمن الطلب اسم دافع الضريبة ورقم تسجيله ويُقدَّم باسمه.\\n- **لا تُقبَل** طلبات المستشارين الضريبيين أو أي شخص ليس وكيلًا ضريبيًّا مسجَّلًا أو ممثلًا قانونيًّا.\\n\\n### 2.6 التقديم المشترك الاستثنائي\\n\\nفي حالات استثنائية يجوز لأكثر من شخص تقديم طلب مشترك إذا كانوا أطرافًا في ذات المعاملة واتفقوا على المعلومات الواقعية؛ تقيّم الهيئة كل حالة على حدة.\\n\\n---\\n\\n## 3. حدود المسائل المقبولة في الإصدار المتاح\\n\\nهذا القسم هو الأكثر أهميةً عند التخطيط لطلب التوضيح، لأن الإصدار الحالي للدليل (يوليو 2026) يفرض **قيودًا صريحة** على نطاق مسائل الضريبة التكميلية.\\n\\n### 3.1 المسائل المقبولة حاليًّا\\n\\nيُقبَل التوضيح حاليًّا بشأن الضريبة التكميلية **فقط** في إطار ما لا تُدرجه الهيئة ضمن الحالات المحظورة الواردة في القسم 3.2. بصورة عملية، المسائل المقبولة هي تلك التي:\\n- تتعلق بـ**مسألة ضريبية تقنية** يحيط بها الشك في تطبيق تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة.\\n- أو تتعلق باستفسار حول **التسجيل للضريبة التكميلية**.\\n\\n### 3.2 المسائل المحظورة صراحةً في الإصدار الحالي\\n\\nترفض الهيئة وجوبًا طلبات التوضيح التي تتعلق بـ:\\n\\n#### أ) الحد الأدنى للضريبة التكميلية المحلية المؤهلة — تعليق عام (القيد الأبرز)\\n\\n> **الحالة القائمة بتاريخ الإصدار:** تقع المسائل المتعلقة **بكافة جوانب تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة** خارج نطاق التوضيح **حاليًّا**، ما لم يكن الطلب يتعلق باستفسار حول التسجيل. سيتم الإعلان عن تاريخ قبول طلبات التوضيح المتعلقة بكافة جوانب هذا التشريع **في الربع الرابع من سنة 2026**.\\n\\n**الأثر العملي:** حتى صدور ذلك الإعلان لا يُقبَل من الكيان المبلغ المعين المحلي أي طلب توضيح تقني بشأن تطبيق تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة — **بما في ذلك الركيزة الثانية** — إلا فيما يخص التسجيل. الدليل الحالي لا ينصّ على إعلان لاحق يفتح هذا النطاق، ولا يجوز استنتاج نفاذ ذلك الإعلان من تاريخ حفظ الدليل.\\n\\n#### ب) مسائل أخرى محظورة (مشتركة مع بقية الضرائب)\\n- الاستثناءات الإدارية.\\n- الغرامات الإدارية (تقسيط / إعفاء).\\n- اتفاقيات التسعير المسبق غير الأحادية المحلية.\\n- شهادة النشاط التجاري.\\n- مسائل تقنية المعلومات.\\n- إعادة النظر ومراجعة التقييم الضريبي.\\n- شهادة الموطن الضريبي (إلا مسألة الأهلية للحصول عليها).\\n\\n### 3.3 المسائل المؤهلة — الشروط العامة الأربعة\\n\\nحتى في نطاق المسائل غير المحظورة، يُقبَل الطلب **فقط** إذا توافرت جميع الشروط الآتية:\\n1. يتعلق الطلب بالضرائب الاتحادية أو الغرامات الإدارية ذات الصلة (لكن ليس طلب الإعفاء منها).\\n2. يُشير بوضوح إلى نوع الضريبة (الضريبة التكميلية).\\n3. يتعلق بالتشريعات الضريبية كما تنطبق على حقائق وظروف مُقدِّم الطلب ذاته لا طرف ثالث.\\n4. يتضمن جميع المعلومات ذات الصلة اللازمة للهيئة للبت في المعاملة الضريبية الصحيحة.\\n\\n---\\n\\n## 4. أسباب الرفض\\n\\n### 4.1 رفض وجوبي (يتعين على الهيئة الرفض)\\n\\n#### أ) مُقدِّم الطلب غير مؤهل\\n- تقديم الطلب دون إثبات التخويل اللازم.\\n- وكيل ضريبي / ممثل قانوني لم يُدرج بيانات دافع الضريبة (الاسم ورقم التسجيل).\\n- وكيل ضريبي مسجَّل للضرائب غير المباشرة فحسب (ضريبة القيمة المضافة / الانتقائية) يتقدم لطلب توضيح الضريبة التكميلية — إذ يُشترط التسجيل لضريبة الشركات على الأقل.\\n- شخص غير مسجَّل للضريبة التكميلية في حالات غير التسجيل والكيان المستثنى والكيان الاستثماري.\\n- تقديم الطلب باسم شخص طبيعي بينما يتعلق بشخص اعتباري.\\n- **في حال تعيين كيان مبلغ معين محلي:** تقديم الطلب من أي كيان عضو آخر في المجموعة بدلًا من الكيان المبلغ المعين المحلي، أو عدم استخدام حسابه ورقم التسجيل المخصَّص للركيزة الثانية على مستوى المجموعة.\\n- مستشار ضريبي أو أي شخص آخر غير مسجَّل كوكيل ضريبي وغير معيَّن ممثلًا قانونيًّا.\\n\\n#### ب) مسائل خارج نطاق التوضيح\\nتضم كافة المسائل المحظورة الواردة في القسم 3.2 أعلاه، وأبرزها في سياق الضريبة التكميلية: **حظر طلبات كافة جوانب تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة** (ما عدا التسجيل) حتى إعلان الهيئة المرتقب في الربع الرابع 2026.\\n\\n#### ج) عدم الرد على طلب المعلومات الإضافية\\nإذا طلبت الهيئة معلومات إضافية ولم يُقدِّمها مُقدِّم الطلب خلال **40 يوم عمل** من تاريخ الطلب، يُرفَض الطلب تلقائيًّا.\\n\\n### 4.2 رفض جوازي (يجوز للهيئة الرفض)\\n\\n#### أ) طلبات غير مكتملة أو غير صحيحة\\n- لم تُقدَّم جميع المعلومات ذات الصلة.\\n- غياب التحليل الفني الضريبي الكافي أو التحليل البديل.\\n- غياب المستندات الداعمة.\\n- حقول غير مكتملة في النموذج أو تكرار ذات الردود.\\n- تناقض بين النموذج والمستندات المرفقة.\\n- الطلب لا يتعلق بنوع الضريبة الصحيح.\\n\\n#### ب) لا توجد مسألة حقيقية يحيط بها الشك\\n- المسألة سبق توضيحها في دليل إرشادي أو توضيح عام.\\n- صدر سابقًا توضيح عن الهيئة لذات مُقدِّم الطلب بشأن ذات المسألة.\\n- الطلب يسعى فقط إلى تأكيد الموقف الضريبي دون وجود شك حقيقي.\\n\\n#### ج) حالات التدقيق والتقييم\\n- صدر تقييم ضريبي مسبقًا بشأن ذات المسألة لذات مُقدِّم الطلب.\\n- مُقدِّم الطلب يخضع لتدقيق/تقييم/تفتيش والموضوع هو ذاته.\\n\\n#### د) حالات أخرى\\n- الطلب يستند إلى سيناريو افتراضي.\\n- مُقدِّم الطلب يسعى إلى مشورة ضريبية لا توضيح.\\n- الطلب يطلب تأكيد مسألة واقعية لا تُثبَت إلا بتدقيق.\\n- الطلب يطلب تأكيد استيفاء معيار السعر المحايد.\\n- الطلب يتعلق بأكثر من ضريبة واحدة لكنه يتناول **مسائل مختلفة** (يستوجب طلبَين منفصلَين).\\n- الطلب يتعلق بعملية إدارية بحتة.\\n- الطلب يثير شبهة تخطيط أو تجنّب أو تهرّب ضريبي.\\n\\n> **ملاحظة:** في حالة الرفض لا تُردّ الرسوم إلا في الاستثناءات الواردة في القسم 9.\\n\\n---\\n\\n## 5. الرسوم\\n\\n| الحالة | الرسم |\\n|---|---|\\n| طلب يتعلق بـ **نوع ضريبة واحد** (الضريبة التكميلية وحدها) | 1,500 درهم لكل طلب |\\n| طلب يتعلق بـ **أكثر من نوع ضريبة** (مثلًا: التكميلية وضريبة الشركات معًا لذات المسألة) | 2,250 درهم لكل طلب |\\n\\n- الرسوم **غير قابلة للاسترداد** إلا في الحالات الاستثنائية المبيَّنة في القسم 9.\\n- السداد عبر منصة إمارات تاكس ببطاقة مصرفية صالحة فحسب.\\n\\n> **أساس الرسوم:** قرار مجلس الوزراء رقم (65) لسنة 2020 بشأن رسوم الخدمات.\\n\\n---\\n\\n## 6. عملية تقديم الطلب خطوة بخطوة\\n\\n### 6.1 الدخول إلى المنصة\\n1. تقديم الطلب **عبر منصة إمارات تاكس حصرًا** — لا تُقبَل أي قناة أخرى.\\n2. تسجيل الدخول إلى الحساب المناسب: إن كان كيانًا مبلَّغًا معيَّنًا محليًّا فمن خلال حسابه المخصَّص ورقم التسجيل على مستوى المجموعة، وإلا فمن الحساب الشخصي.\\n3. اختيار خانة \\\"طلب توضيح ضريبي\\\".\\n\\n### 6.2 اللغة\\nيُقدَّم الطلب **بالعربية أو بالإنجليزية**. يُصدَر التوضيح **بذات لغة الطلب** — اختَر اللغة قبل البدء لأن لغة الطلب تحكم لغة الرد مباشرةً.\\n\\n### 6.3 محتوى النموذج والمستندات المطلوبة\\n\\nيجب تعبئة جميع الحقول الإلزامية وإرفاق:\\n- **خطاب توضيحي** يتضمن أربعة أقسام:\\n  1. المعلومات الأساسية (الوقائع الكاملة، وصف المعاملة، تحديد الأطراف — مع الإشارة إلى طبيعة الكيان ودوره في المجموعة متعددة الجنسيات).\\n  2. الطلب (أسئلة محددة مرقَّمة، لا أسئلة عامة).\\n  3. التشريعات والإرشادات التي نُظِر فيها (مواد وبنود تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة وأدلة الهيئة ذات الصلة).\\n  4. التحليل الفني والتقييم (موقف مُقدِّم الطلب + تحليل المعاملة الضريبية البديلة).\\n- **أدلة مستندية:** عقود، فواتير، مراسلات...\\n- **أي مشورة ضريبية** تلقّاها مُقدِّم الطلب من أطراف ثالثة.\\n\\n> **عند تعدد الضرائب:** يجب تقديم المستندات لكل نوع ضريبة على حدة.\\n\\n### 6.4 تنسيقات الرفع وحجم الملفات\\nتُقبَل الصيغ: Excel، JPEG، JPG، PDF، PNG.  \\nالحد الأقصى **5 ميجا بايت للملف الواحد**.\\n\\n### 6.5 المسودة وموعد التقديم النهائي\\nيجوز حفظ مسودات، لكن يجب **تقديم الطلب نهائيًّا خلال 40 يوم عمل** من تاريخ بدء العملية على المنصة — وإلا يُغلَق الطلب تلقائيًّا. (السبب: ضمان حداثة البيانات وسلامة الإجراء.)\\n\\n### 6.6 استلام الطلبات بعد الساعة 3 مساءً\\nالطلبات المستلَمة **بعد الساعة 3:00 مساءً** تُعامَل كأنها وردت في يوم العمل التالي.\\n\\n### 6.7 الرقم المرجعي\\nبعد التقديم والسداد تصدر الهيئة **رقمًا مرجعيًّا خاصًّا** يجب ذكره في جميع المراسلات المتعلقة بالطلب.\\n\\n---\\n\\n## 7. ما بعد التقديم: مراجعة الأهلية والرد\\n\\n### 7.1 فحص الأهلية\\nتراجع الهيئة الطلب للتحقق من أهلية مُقدِّمه وعدم انطباق أسباب الرفض. إن رُفِض الطلب أُخطِر مُقدِّمه بالأسباب.\\n\\n### 7.2 طلب المعلومات الإضافية\\nإذا قَبِلت الهيئة الطلب يجوز لها طلب معلومات إضافية. يجب تقديمها خلال **40 يوم عمل** من تاريخ الطلب، وإلا يُرفَض الطلب.\\n\\n### 7.3 مهلة إصدار التوضيح\\n- تُصدِر الهيئة التوضيح خلال **60 يوم عمل** من تاريخ استلام الطلب.\\n- إذا طُلِبت معلومات إضافية، تُحتسَب المدة من تاريخ استلام تلك المعلومات.\\n- في المسائل المعقدة (كالضريبة التكميلية التي قد تستلزم استشارة جهات أخرى) يجوز للهيئة طلب تمديد المهلة.\\n\\n### 7.4 عند تعدد الضرائب في طلب واحد\\nتُصدَر **توضيحات منفصلة** لكل نوع ضريبة يشمله الطلب، وإن كانت برسم واحد (2,250 درهم).\\n\\n---\\n\\n## 8. حدود الاعتماد على التوضيح الصادر\\n\\n### 8.1 النطاق الشخصي\\nينطبق التوضيح **فقط** على مُقدِّم الطلب المحدد فيما يخص الأسئلة المحددة بناءً على الحقائق المُقدَّمة. لا يجوز لأي كيان آخر في المجموعة الاعتماد عليه.\\n\\n### 8.2 الإلزامية الإدارية\\nتعتبر الهيئة نفسها **ملزَمة إداريًّا** باتباع الموقف الوارد في التوضيح **إذا كانت الظروف الواقعية متطابقة جوهريًّا** مع ما نُصَّ عليه في الطلب.\\n\\n### 8.3 حالات البطلان من الأساس\\nيُعامَل التوضيح كأنه لم يُصدَر في الحالات الآتية:\\n- حقائق الطلب تختلف عن المعاملة التي نُفِّذت فعلًا.\\n- وجود احتيال أو تحريف أو إخفاء حقيقة جوهرية.\\n- عدم استيفاء أو تنفيذ شرط أو افتراض نصّت عليه الهيئة في التوضيح.\\n\\n### 8.4 حالات التوقف عن العمل\\nيتوقف العمل بالتوضيح إذا:\\n- أُلغِي أو عُدِّل التشريع الضريبي الذي بُنِي عليه — وهو خطر قائم في ضوء استمرار تطور إطار الضريبة التكميلية.\\n- صدر لاحقًا توضيح عام أو دليل إرشادي يتضمن موقفًا معدَّلًا.\\n\\n> **تنبيه:** لا تلتزم الهيئة بإخطار مُقدِّم الطلب عند توقف التوضيح. **تقع على مُقدِّم الطلب** مسؤولية متابعة التغييرات في القوانين والإرشادات المنشورة على موقع الهيئة.\\n\\n### 8.5 السحب الرسمي للتوضيح من قِبَل الهيئة\\nيجوز للهيئة سحب التوضيح؛ يجوز لمُقدِّم الطلب الاعتماد عليه **حتى تاريخ سريان السحب** فحسب. التوضيح اللاحق للمُقدِّم ذاته بشأن ذات الموضوع يحلّ محل السابق اعتبارًا من تاريخه.\\n\\n### 8.6 عدم الموافقة على التوضيح الصادر\\nالتوضيح **ليس قرارًا رسميًّا** ولا يخضع لتسوية النزاعات ولا يجوز طلب إعادة النظر فيه. يجوز تقديم طلب جديد إذا اختلفت الظروف جوهريًّا أو توفّرت معلومات جديدة.\\n\\n---\\n\\n## 9. آلية استرداد الرسوم\\n\\n### 9.1 حالات الاسترداد التلقائي\\nتُردّ الرسوم تلقائيًّا (دون حاجة إلى طلب منفصل) إذا قرّرت الهيئة عدم إصدار التوضيح وتحقّقت إحدى الحالات الست:\\n\\n1. **سحب الطلب خلال يومَي عمل** من تاريخ تقديمه.\\n2. مُقدِّم الطلب غير مسجَّل لضريبة الشركات وطلبه يتعلق بمسألة أخرى غير التسجيل.\\n3. مُقدِّم الطلب **يخضع للتدقيق الضريبي** وقت تقديم الطلب.\\n4. الطلب يتعلق **بإجراءات تنفيذ قرار** صادر عن الهيئة.\\n5. الطلب **مكرَّر** لطلب آخر قدّمه ذات الشخص بذات الموضوع وذات المستندات والهيئة تعمل عليه.\\n6. موضوع الطلب تُنسِّق فيه الهيئة مع وزارة المالية **لتعديل التشريعات** — يجوز إعادة الطلب بعد التعديل.\\n\\n### 9.2 مقدار المبلغ المُستردّ\\n\\n| الحالة | المبلغ المُستردّ |\\n|---|---|\\n| طلب ضريبة واحدة + لن يُصدَر أي توضيح | 1,500 درهم (كامل الرسم) |\\n| طلب أكثر من ضريبة + لن يُصدَر أي توضيح | 2,250 درهم (كامل الرسم) |\\n| طلب أكثر من ضريبة + صدر توضيح لضريبة واحدة فحسب | 750 درهم (الفرق بين 2,250 و1,500) |\\n| طلب أكثر من نوعَين + صدر توضيحان | لا يُستردّ شيء |\\n\\n### 9.3 متى لا تُستردّ الرسوم؟\\n- المسألة سبق توضيحها في دليل عام.\\n- السحب بعد مضي أكثر من يومَي عمل.\\n- الرفض لأي سبب آخر غير الحالات الست.\\n\\n---\\n\\n## 10. اختلاف الرد عند تعدد الضرائب\\n\\n| وجه المقارنة | ضريبة واحدة | أكثر من ضريبة — مسألة مشتركة | أكثر من ضريبة — مسائل مختلفة |\\n|---|---|---|---|\\n| **الرسم** | 1,500 درهم | 2,250 درهم | طلبَان منفصلَان: 1,500 × 2 |\\n| **التوضيحات الصادرة** | توضيح واحد | توضيح منفصل لكل نوع | توضيح لكل طلب |\\n| **المستندات** | للضريبة المعنية | لكل نوع ضريبة | لكل طلب على حدة |\\n| **الاسترداد الجزئي** | لا ينطبق | 750 درهم إن صدر توضيح لواحدة فقط | لا ينطبق |\\n\\n---\\n\\n## 11. الأخطاء الشائعة\\n\\n1. تقديم الطلب باسم شخص طبيعي بينما يتعلق بشخص اعتباري.\\n2. تقديم الطلب من كيان عضو في مجموعة مؤسسات متعددة الجنسيات بدلًا من الكيان المبلغ المعين المحلي باستخدام حسابه ورقمه المخصَّص.\\n3. التقديم من مستشار ضريبي غير مسجَّل كوكيل ضريبي.\\n4. تقديم طلب بشأن جوانب تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة قبل صدور إعلان الهيئة في الربع الرابع 2026 (ما عدا التسجيل).\\n5. عدم اكتمال نماذج الطلب أو الاكتفاء بالإشارة إلى خطاب مرفق.\\n6. غياب الخطاب التوضيحي أو نقص التحليل الفني البديل.\\n7. تناقض المعلومات بين النموذج والخطاب والمستندات.\\n8. الاستناد إلى قوانين ضريبية غير إماراتية.\\n9. طلب استثناءات أو استرداد ضريبة أو إعفاءات إدارية.\\n10. المطالبة بتأكيد مسائل سبق للهيئة توضيحها.\\n\\n---\\n\\n## 12. المجهولات — ما لا يتيح الدليل الحالي تحديده\\n\\nالبنود الآتية **غير محددة** في الوثيقة المتاحة، ولا يصح استنتاجها:\\n\\n| المجهول | التوضيح |\\n|---|---|\\n| **هوية مُقدِّم الطلب الفعلية** (`applicant_identity`) | لا تتوفر في الوثيقة بيانات كيان بعينه |\\n| **عضوية الكيان في مجموعة ضريبية** (`tax_group_membership`) | لم تُقدَّم معلومات عن أي مجموعة فعلية |\\n| **تعيين كيان مبلغ معين محلي** (`designated_entity`) | لم يُقدَّم أي دليل على وجود تعيين أو غيابه |\\n| **الوقائع والمستندات** (`facts_and_documents`) | لا توجد بيانات معاملة حقيقية |\\n| **إعلان لاحق بشأن نطاق الضريبة التكميلية** (`later_scope_announcement`) | لا يُعلَم صدوره بعد؛ لا يُستنتَج نفاذه من تاريخ حفظ الدليل |\\n\\n---\\n\\n## 13. المراجع التشريعية الأساسية\\n\\n- قرار مجلس الوزراء رقم (142) لسنة 2024 — فرض الضريبة التكميلية على المؤسسات متعددة الجنسيات.\\n- تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة المرفق بالقرار (142) لسنة 2024.\\n- المرسوم بقانون اتحادي رقم (28) لسنة 2022 — قانون الإجراءات الضريبية.\\n- قرار مجلس الوزراء رقم (65) لسنة 2020 — رسوم خدمات الهيئة.\\n- قرار الهيئة رقم (5) لسنة 2021 (المحدَّث بقرار رقم 2 لسنة 2026) — سياسة إصدار التوضيحات.\\n- قرار الهيئة رقم (5) لسنة 2024 — ردّ رسوم طلبات التوضيحات الخاصة.\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"_source\\\": \\\"AE-PRIVATE-CLARIFICATIONS TPGPC1 July 2026\\\",\\n  \\\"_note\\\": \\\"القيم العددية مستقاة من نص الوثيقة صراحةً. حقول unknown_inputs قيمتها null لغياب دليل نصي عليها في الوثيقة المتاحة؛ لا يُستنتَج نفاذ إعلان لاحق من تاريخ حفظ الدليل.\\\",\\n\\n  \\\"scope\\\": \\\"top_up_tax\\\",\\n\\n  \\\"single_tax_fee_aed\\\": 1500,\\n  \\\"multi_tax_fee_aed\\\": 2250,\\n  \\\"partial_refund_aed\\\": 750,\\n\\n  \\\"draft_deadline_workdays\\\": 40,\\n  \\\"information_reply_workdays\\\": 40,\\n  \\\"response_workdays\\\": 60,\\n  \\\"withdrawal_refund_window_workdays\\\": 2,\\n\\n  \\\"upload_limit_mb\\\": 5,\\n\\n  \\\"request_language_controls_answer\\\": true,\\n\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_identity\\\": null,\\n    \\\"tax_group_membership\\\": null,\\n    \\\"designated_entity\\\": null,\\n    \\\"facts_and_documents\\\": null,\\n    \\\"later_scope_announcement\\\": null\\n  }\\n}\\n\"\n  }\n],\n\"copies\": [],\n\"workbooks\": []\n"
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_ORKWHZ5O2LlvToaAbE78SS",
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
          "toolUseId": "tooluse_ORKWHZ5O2LlvToaAbE78SS",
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
  "number": 42,
  "status": "infrastructure_error",
  "error": {
    "category": "timeout_or_connection_error",
    "http_status": null,
    "provider_code": null
  },
  "elapsed_seconds": 180.1535373989991
}
```

## Recorded episode outcome

```json
{
  "termination": "infrastructure_error",
  "usage": {
    "tool_calls": 41,
    "agent_steps": 45,
    "user_turns": 1,
    "input_tokens": null,
    "output_tokens": null,
    "total_tokens": null,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 42,
    "cost_basis": "not_verified",
    "usage_coverage": "partial_or_unknown",
    "observed_usage": {
      "input_tokens": 2223099,
      "output_tokens": 31343,
      "total_tokens": 2254442
    },
    "bedrock_usage": {
      "uncached_input_tokens": null,
      "cache_read_input_tokens": null,
      "cache_write_input_tokens": null,
      "output_tokens": null
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 45,
      "cache_read_input_tokens": 2120875,
      "cache_write_input_tokens": 102179,
      "output_tokens": 31343
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/guide.md](artifacts/bundle/revision-1/guide.md) — 19513 bytes; SHA-256 `ce53696e5916340869327b9c8f5544aed73893ad9067c6028d755d662645f287`.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 788 bytes; SHA-256 `599d510060eca865ea8140cd292d5b25f85ceb4f0b15dfedd219b65b428bf0d7`.
