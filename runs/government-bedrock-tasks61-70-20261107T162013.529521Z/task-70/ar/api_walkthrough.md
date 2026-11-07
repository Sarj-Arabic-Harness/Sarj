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
    "output_tokens": 28,
    "total_tokens": 13422,
    "provider_total_tokens": 13422,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12722,
    "cache_write_input_tokens": 669
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.336654599999747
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
            "toolUseId": "tooluse_kdmvYr21USFSHUuYPvVVxY",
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
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 13422
  },
  "metrics": {
    "latencyMs": 909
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
          "toolUseId": "tooluse_kdmvYr21USFSHUuYPvVVxY",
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
          "toolUseId": "tooluse_kdmvYr21USFSHUuYPvVVxY",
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
    "input_tokens": 13703,
    "output_tokens": 71,
    "total_tokens": 13774,
    "provider_total_tokens": 13774,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13391,
    "cache_write_input_tokens": 311
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4886534679999386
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
            "toolUseId": "tooluse_qkLrGZVmUXyHaxwqssAIpd",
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
        "inputTokens": 311,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13391,
    "cacheReadInputTokens": 13391,
    "cacheWriteInputTokenCount": 311,
    "cacheWriteInputTokens": 311,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 13774
  },
  "metrics": {
    "latencyMs": 1099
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
          "toolUseId": "tooluse_qkLrGZVmUXyHaxwqssAIpd",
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
          "toolUseId": "tooluse_qkLrGZVmUXyHaxwqssAIpd",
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
    "input_tokens": 14263,
    "output_tokens": 71,
    "total_tokens": 14334,
    "provider_total_tokens": 14334,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13702,
    "cache_write_input_tokens": 560
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.305506615000013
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
            "toolUseId": "tooluse_dJwTBOVxKKUKB5qCppTKjy",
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
    "cacheReadInputTokenCount": 13702,
    "cacheReadInputTokens": 13702,
    "cacheWriteInputTokenCount": 560,
    "cacheWriteInputTokens": 560,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 14334
  },
  "metrics": {
    "latencyMs": 949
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
          "toolUseId": "tooluse_dJwTBOVxKKUKB5qCppTKjy",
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
          "toolUseId": "tooluse_dJwTBOVxKKUKB5qCppTKjy",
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
    "input_tokens": 15664,
    "output_tokens": 71,
    "total_tokens": 15735,
    "provider_total_tokens": 15735,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14262,
    "cache_write_input_tokens": 1401
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4215841499999442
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
            "toolUseId": "tooluse_nVJ3d44PSaXWe5tJ2mL8qm",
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
    "cacheReadInputTokenCount": 14262,
    "cacheReadInputTokens": 14262,
    "cacheWriteInputTokenCount": 1401,
    "cacheWriteInputTokens": 1401,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 15735
  },
  "metrics": {
    "latencyMs": 1052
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
          "toolUseId": "tooluse_nVJ3d44PSaXWe5tJ2mL8qm",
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
          "toolUseId": "tooluse_nVJ3d44PSaXWe5tJ2mL8qm",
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
    "input_tokens": 16422,
    "output_tokens": 71,
    "total_tokens": 16493,
    "provider_total_tokens": 16493,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15663,
    "cache_write_input_tokens": 758
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.386227154000153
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
            "toolUseId": "tooluse_lZ3um4Rmjw6ABErp7YZN7Z",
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
    "cacheReadInputTokenCount": 15663,
    "cacheReadInputTokens": 15663,
    "cacheWriteInputTokenCount": 758,
    "cacheWriteInputTokens": 758,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 16493
  },
  "metrics": {
    "latencyMs": 1001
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
          "toolUseId": "tooluse_lZ3um4Rmjw6ABErp7YZN7Z",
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
          "toolUseId": "tooluse_lZ3um4Rmjw6ABErp7YZN7Z",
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
    "input_tokens": 18108,
    "output_tokens": 71,
    "total_tokens": 18179,
    "provider_total_tokens": 18179,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16421,
    "cache_write_input_tokens": 1686
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4187124279997079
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
            "toolUseId": "tooluse_7l8wKUh2Syq3FblVGmPZvw",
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
    "cacheReadInputTokenCount": 16421,
    "cacheReadInputTokens": 16421,
    "cacheWriteInputTokenCount": 1686,
    "cacheWriteInputTokens": 1686,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 18179
  },
  "metrics": {
    "latencyMs": 1015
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
          "toolUseId": "tooluse_7l8wKUh2Syq3FblVGmPZvw",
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
          "toolUseId": "tooluse_7l8wKUh2Syq3FblVGmPZvw",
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
    "input_tokens": 19320,
    "output_tokens": 71,
    "total_tokens": 19391,
    "provider_total_tokens": 19391,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18107,
    "cache_write_input_tokens": 1212
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3948724950005271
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
            "toolUseId": "tooluse_sy6btYwHMvIsOlRQUhAku1",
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
    "cacheReadInputTokenCount": 18107,
    "cacheReadInputTokens": 18107,
    "cacheWriteInputTokenCount": 1212,
    "cacheWriteInputTokens": 1212,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 19391
  },
  "metrics": {
    "latencyMs": 1004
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
          "toolUseId": "tooluse_sy6btYwHMvIsOlRQUhAku1",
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
          "toolUseId": "tooluse_sy6btYwHMvIsOlRQUhAku1",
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
    "input_tokens": 20953,
    "output_tokens": 71,
    "total_tokens": 21024,
    "provider_total_tokens": 21024,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19319,
    "cache_write_input_tokens": 1633
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4646719689999372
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
            "toolUseId": "tooluse_zPXVPwl4mKFIwxBWQL1KB8",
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
    "cacheReadInputTokenCount": 19319,
    "cacheReadInputTokens": 19319,
    "cacheWriteInputTokenCount": 1633,
    "cacheWriteInputTokens": 1633,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 21024
  },
  "metrics": {
    "latencyMs": 1021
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
          "toolUseId": "tooluse_zPXVPwl4mKFIwxBWQL1KB8",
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
          "toolUseId": "tooluse_zPXVPwl4mKFIwxBWQL1KB8",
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
    "input_tokens": 22742,
    "output_tokens": 71,
    "total_tokens": 22813,
    "provider_total_tokens": 22813,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20952,
    "cache_write_input_tokens": 1789
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5439060409999001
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
            "toolUseId": "tooluse_duqR6fSEVFvqCsJB7QAnl5",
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
    "cacheReadInputTokenCount": 20952,
    "cacheReadInputTokens": 20952,
    "cacheWriteInputTokenCount": 1789,
    "cacheWriteInputTokens": 1789,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 22813
  },
  "metrics": {
    "latencyMs": 1087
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
          "toolUseId": "tooluse_duqR6fSEVFvqCsJB7QAnl5",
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
          "toolUseId": "tooluse_duqR6fSEVFvqCsJB7QAnl5",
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
    "input_tokens": 24805,
    "output_tokens": 71,
    "total_tokens": 24876,
    "provider_total_tokens": 24876,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22741,
    "cache_write_input_tokens": 2063
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.57270479699946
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
            "toolUseId": "tooluse_m8w5fjrXUckTVMCPyUQbWS",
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
    "cacheReadInputTokenCount": 22741,
    "cacheReadInputTokens": 22741,
    "cacheWriteInputTokenCount": 2063,
    "cacheWriteInputTokens": 2063,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 24876
  },
  "metrics": {
    "latencyMs": 1127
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
          "toolUseId": "tooluse_m8w5fjrXUckTVMCPyUQbWS",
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
          "toolUseId": "tooluse_m8w5fjrXUckTVMCPyUQbWS",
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
    "input_tokens": 25748,
    "output_tokens": 71,
    "total_tokens": 25819,
    "provider_total_tokens": 25819,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 24804,
    "cache_write_input_tokens": 943
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4218179560002682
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
            "toolUseId": "tooluse_PP4d6qnfycibhOjeqzJg2Z",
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
    "cacheReadInputTokenCount": 24804,
    "cacheReadInputTokens": 24804,
    "cacheWriteInputTokenCount": 943,
    "cacheWriteInputTokens": 943,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 25819
  },
  "metrics": {
    "latencyMs": 959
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
          "toolUseId": "tooluse_PP4d6qnfycibhOjeqzJg2Z",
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
          "toolUseId": "tooluse_PP4d6qnfycibhOjeqzJg2Z",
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
    "input_tokens": 27831,
    "output_tokens": 71,
    "total_tokens": 27902,
    "provider_total_tokens": 27902,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25747,
    "cache_write_input_tokens": 2083
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4900356739999552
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
            "toolUseId": "tooluse_Nkj8a7UAM6xdICI2c2PPrn",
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
    "cacheReadInputTokenCount": 25747,
    "cacheReadInputTokens": 25747,
    "cacheWriteInputTokenCount": 2083,
    "cacheWriteInputTokens": 2083,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 27902
  },
  "metrics": {
    "latencyMs": 1086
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
          "toolUseId": "tooluse_Nkj8a7UAM6xdICI2c2PPrn",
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
          "toolUseId": "tooluse_Nkj8a7UAM6xdICI2c2PPrn",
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
    "input_tokens": 29709,
    "output_tokens": 71,
    "total_tokens": 29780,
    "provider_total_tokens": 29780,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27830,
    "cache_write_input_tokens": 1878
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4471844730005614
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
            "toolUseId": "tooluse_hDOf7MNC3elSqHRZGT2yrs",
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
    "cacheReadInputTokenCount": 27830,
    "cacheReadInputTokens": 27830,
    "cacheWriteInputTokenCount": 1878,
    "cacheWriteInputTokens": 1878,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 29780
  },
  "metrics": {
    "latencyMs": 1026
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
          "toolUseId": "tooluse_hDOf7MNC3elSqHRZGT2yrs",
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
          "toolUseId": "tooluse_hDOf7MNC3elSqHRZGT2yrs",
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
    "input_tokens": 31645,
    "output_tokens": 71,
    "total_tokens": 31716,
    "provider_total_tokens": 31716,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 29708,
    "cache_write_input_tokens": 1936
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5047642609997638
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
            "toolUseId": "tooluse_rA6Ctuv9c7SiearHvg0S1i",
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
    "cacheReadInputTokenCount": 29708,
    "cacheReadInputTokens": 29708,
    "cacheWriteInputTokenCount": 1936,
    "cacheWriteInputTokens": 1936,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 31716
  },
  "metrics": {
    "latencyMs": 1083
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
          "toolUseId": "tooluse_rA6Ctuv9c7SiearHvg0S1i",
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
          "toolUseId": "tooluse_rA6Ctuv9c7SiearHvg0S1i",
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
    "input_tokens": 33840,
    "output_tokens": 71,
    "total_tokens": 33911,
    "provider_total_tokens": 33911,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31644,
    "cache_write_input_tokens": 2195
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6175716940006168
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
            "toolUseId": "tooluse_4MqpCOSGNHSFL68XPiLSk0",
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
    "cacheReadInputTokenCount": 31644,
    "cacheReadInputTokens": 31644,
    "cacheWriteInputTokenCount": 2195,
    "cacheWriteInputTokens": 2195,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 33911
  },
  "metrics": {
    "latencyMs": 1206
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
          "toolUseId": "tooluse_4MqpCOSGNHSFL68XPiLSk0",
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
          "toolUseId": "tooluse_4MqpCOSGNHSFL68XPiLSk0",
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
    "input_tokens": 35775,
    "output_tokens": 71,
    "total_tokens": 35846,
    "provider_total_tokens": 35846,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 33839,
    "cache_write_input_tokens": 1935
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4983588309996776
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
            "toolUseId": "tooluse_Svo1LSXG1EWOrwKpcoEeb3",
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
    "cacheReadInputTokenCount": 33839,
    "cacheReadInputTokens": 33839,
    "cacheWriteInputTokenCount": 1935,
    "cacheWriteInputTokens": 1935,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 35846
  },
  "metrics": {
    "latencyMs": 1019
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
          "toolUseId": "tooluse_Svo1LSXG1EWOrwKpcoEeb3",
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
          "toolUseId": "tooluse_Svo1LSXG1EWOrwKpcoEeb3",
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
    "input_tokens": 37905,
    "output_tokens": 71,
    "total_tokens": 37976,
    "provider_total_tokens": 37976,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 35774,
    "cache_write_input_tokens": 2130
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.632991516000402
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
            "toolUseId": "tooluse_uM9ryVg7KjmGZz2L7OBxJ5",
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
    "cacheReadInputTokenCount": 35774,
    "cacheReadInputTokens": 35774,
    "cacheWriteInputTokenCount": 2130,
    "cacheWriteInputTokens": 2130,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 37976
  },
  "metrics": {
    "latencyMs": 1199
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
          "toolUseId": "tooluse_uM9ryVg7KjmGZz2L7OBxJ5",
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
          "toolUseId": "tooluse_uM9ryVg7KjmGZz2L7OBxJ5",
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
    "input_tokens": 40183,
    "output_tokens": 71,
    "total_tokens": 40254,
    "provider_total_tokens": 40254,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 37904,
    "cache_write_input_tokens": 2278
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6535673480002515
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
            "toolUseId": "tooluse_UFZdOi0AUOPKOwb84mGb5N",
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
    "cacheReadInputTokenCount": 37904,
    "cacheReadInputTokens": 37904,
    "cacheWriteInputTokenCount": 2278,
    "cacheWriteInputTokens": 2278,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 40254
  },
  "metrics": {
    "latencyMs": 1205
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
          "toolUseId": "tooluse_UFZdOi0AUOPKOwb84mGb5N",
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
          "toolUseId": "tooluse_UFZdOi0AUOPKOwb84mGb5N",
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
    "input_tokens": 41223,
    "output_tokens": 71,
    "total_tokens": 41294,
    "provider_total_tokens": 41294,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 40182,
    "cache_write_input_tokens": 1040
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5233015450003222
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
            "toolUseId": "tooluse_6S5H3UxVoVcjHi1bJaCqbu",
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
    "cacheReadInputTokenCount": 40182,
    "cacheReadInputTokens": 40182,
    "cacheWriteInputTokenCount": 1040,
    "cacheWriteInputTokens": 1040,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 41294
  },
  "metrics": {
    "latencyMs": 1084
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
          "toolUseId": "tooluse_6S5H3UxVoVcjHi1bJaCqbu",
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
          "toolUseId": "tooluse_6S5H3UxVoVcjHi1bJaCqbu",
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
    "input_tokens": 43307,
    "output_tokens": 71,
    "total_tokens": 43378,
    "provider_total_tokens": 43378,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 41222,
    "cache_write_input_tokens": 2084
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6397900329993718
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
            "toolUseId": "tooluse_KnhmCydqMS8vgARqJjHPoP",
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
    "cacheReadInputTokenCount": 41222,
    "cacheReadInputTokens": 41222,
    "cacheWriteInputTokenCount": 2084,
    "cacheWriteInputTokens": 2084,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 43378
  },
  "metrics": {
    "latencyMs": 1200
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
          "toolUseId": "tooluse_KnhmCydqMS8vgARqJjHPoP",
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
          "toolUseId": "tooluse_KnhmCydqMS8vgARqJjHPoP",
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
    "input_tokens": 45172,
    "output_tokens": 71,
    "total_tokens": 45243,
    "provider_total_tokens": 45243,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 43306,
    "cache_write_input_tokens": 1865
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7545120880004106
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
            "toolUseId": "tooluse_j0ofDY5BKBob69gRzWjVWx",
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
    "cacheReadInputTokenCount": 43306,
    "cacheReadInputTokens": 43306,
    "cacheWriteInputTokenCount": 1865,
    "cacheWriteInputTokens": 1865,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 45243
  },
  "metrics": {
    "latencyMs": 1331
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
          "toolUseId": "tooluse_j0ofDY5BKBob69gRzWjVWx",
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
          "toolUseId": "tooluse_j0ofDY5BKBob69gRzWjVWx",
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
    "input_tokens": 46602,
    "output_tokens": 71,
    "total_tokens": 46673,
    "provider_total_tokens": 46673,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 45171,
    "cache_write_input_tokens": 1430
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5064389520002806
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
            "toolUseId": "tooluse_5frjcNwoRziNP9o0sxol0S",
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
    "cacheReadInputTokenCount": 45171,
    "cacheReadInputTokens": 45171,
    "cacheWriteInputTokenCount": 1430,
    "cacheWriteInputTokens": 1430,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 46673
  },
  "metrics": {
    "latencyMs": 1037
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
          "toolUseId": "tooluse_5frjcNwoRziNP9o0sxol0S",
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
          "toolUseId": "tooluse_5frjcNwoRziNP9o0sxol0S",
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
    "input_tokens": 48611,
    "output_tokens": 71,
    "total_tokens": 48682,
    "provider_total_tokens": 48682,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 46601,
    "cache_write_input_tokens": 2009
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.59092277200034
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
            "toolUseId": "tooluse_7fjaS33OWf9fKw00RzShRg",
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
    "cacheReadInputTokenCount": 46601,
    "cacheReadInputTokens": 46601,
    "cacheWriteInputTokenCount": 2009,
    "cacheWriteInputTokens": 2009,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 48682
  },
  "metrics": {
    "latencyMs": 1120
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
          "toolUseId": "tooluse_7fjaS33OWf9fKw00RzShRg",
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
          "toolUseId": "tooluse_7fjaS33OWf9fKw00RzShRg",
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
    "input_tokens": 50133,
    "output_tokens": 71,
    "total_tokens": 50204,
    "provider_total_tokens": 50204,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 48610,
    "cache_write_input_tokens": 1522
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5013011219998589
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
            "toolUseId": "tooluse_h43cIQhcrOkFkinRPptsRw",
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
    "cacheReadInputTokenCount": 48610,
    "cacheReadInputTokens": 48610,
    "cacheWriteInputTokenCount": 1522,
    "cacheWriteInputTokens": 1522,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 50204
  },
  "metrics": {
    "latencyMs": 1047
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
          "toolUseId": "tooluse_h43cIQhcrOkFkinRPptsRw",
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
          "toolUseId": "tooluse_h43cIQhcrOkFkinRPptsRw",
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
    "input_tokens": 52158,
    "output_tokens": 71,
    "total_tokens": 52229,
    "provider_total_tokens": 52229,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 50132,
    "cache_write_input_tokens": 2025
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5057277820005766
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
            "toolUseId": "tooluse_KctOGxeSlwqRnalNtUSMdL",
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
    "cacheReadInputTokenCount": 50132,
    "cacheReadInputTokens": 50132,
    "cacheWriteInputTokenCount": 2025,
    "cacheWriteInputTokens": 2025,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 52229
  },
  "metrics": {
    "latencyMs": 1065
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
          "toolUseId": "tooluse_KctOGxeSlwqRnalNtUSMdL",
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
          "toolUseId": "tooluse_KctOGxeSlwqRnalNtUSMdL",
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
    "input_tokens": 53993,
    "output_tokens": 71,
    "total_tokens": 54064,
    "provider_total_tokens": 54064,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 52157,
    "cache_write_input_tokens": 1835
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.554001091999453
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
            "toolUseId": "tooluse_F7POxIqc6eK5Kynkrwoezd",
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
    "cacheReadInputTokenCount": 52157,
    "cacheReadInputTokens": 52157,
    "cacheWriteInputTokenCount": 1835,
    "cacheWriteInputTokens": 1835,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 54064
  },
  "metrics": {
    "latencyMs": 1102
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
          "toolUseId": "tooluse_F7POxIqc6eK5Kynkrwoezd",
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
          "toolUseId": "tooluse_F7POxIqc6eK5Kynkrwoezd",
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
    "input_tokens": 55127,
    "output_tokens": 71,
    "total_tokens": 55198,
    "provider_total_tokens": 55198,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 53992,
    "cache_write_input_tokens": 1134
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4409410369999023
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
            "toolUseId": "tooluse_WWvLm827VcPA1ESGDyNwpC",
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
    "cacheReadInputTokenCount": 53992,
    "cacheReadInputTokens": 53992,
    "cacheWriteInputTokenCount": 1134,
    "cacheWriteInputTokens": 1134,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 55198
  },
  "metrics": {
    "latencyMs": 995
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
          "toolUseId": "tooluse_WWvLm827VcPA1ESGDyNwpC",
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
          "toolUseId": "tooluse_WWvLm827VcPA1ESGDyNwpC",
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
    "input_tokens": 56814,
    "output_tokens": 71,
    "total_tokens": 56885,
    "provider_total_tokens": 56885,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 55126,
    "cache_write_input_tokens": 1687
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5834101230002489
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
            "toolUseId": "tooluse_9Fiq40wZ4wgUsE3vg4MOmO",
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
    "cacheReadInputTokenCount": 55126,
    "cacheReadInputTokens": 55126,
    "cacheWriteInputTokenCount": 1687,
    "cacheWriteInputTokens": 1687,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 56885
  },
  "metrics": {
    "latencyMs": 1120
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
          "toolUseId": "tooluse_9Fiq40wZ4wgUsE3vg4MOmO",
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
          "toolUseId": "tooluse_9Fiq40wZ4wgUsE3vg4MOmO",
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
    "input_tokens": 57494,
    "output_tokens": 63,
    "total_tokens": 57557,
    "provider_total_tokens": 57557,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 56813,
    "cache_write_input_tokens": 680
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6746942569998282
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لقد قرأت الوثيقة كاملة. الآن سأحفظ الملفين معاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_U8qdimj1ga6u7XIr1zvkYM",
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
    "cacheReadInputTokenCount": 56813,
    "cacheReadInputTokens": 56813,
    "cacheWriteInputTokenCount": 680,
    "cacheWriteInputTokens": 680,
    "inputTokens": 1,
    "outputTokens": 63,
    "serverToolUsage": {},
    "totalTokens": 57557
  },
  "metrics": {
    "latencyMs": 1252
  }
}
```

### Model text, verbatim

لقد قرأت الوثيقة كاملة. الآن سأحفظ الملفين معاً.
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
        "text": "لقد قرأت الوثيقة كاملة. الآن سأحفظ الملفين معاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_U8qdimj1ga6u7XIr1zvkYM",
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
          "toolUseId": "tooluse_U8qdimj1ga6u7XIr1zvkYM",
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
    "input_tokens": 57594,
    "output_tokens": 10784,
    "total_tokens": 68378,
    "provider_total_tokens": 68378,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 57493,
    "cache_write_input_tokens": 100
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 104.85899199099913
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
              "request_id": "uae-private-clarification-guide-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل تقديم التوضيح الضريبي الخاص في الإمارات\\n**المصدر:** دليل التوضيحات الخاصة TPGPC1، يوليو 2026 — الهيئة الاتحادية للضرائب\\n\\n---\\n\\n## 1. ما هو التوضيح الخاص؟\\n\\nالتوضيح الخاص هو **مستند رسمي مختوم وموقّع** من المدير العام للهيئة الاتحادية للضرائب أو من ينوب عنه، يُصدَر لدافع ضريبة محدد بناءً على طلبه عبر منصة إمارات تاكس، ويُحدّد التشريع الضريبي المعمول به وتطبيقه على الحقائق المحددة التي قدّمها مقدّم الطلب. لا يُعدّ التوضيح قراراً رسمياً صادراً عن الهيئة، وبالتالي لا يخضع لإجراءات تسوية النزاعات.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p8:L8-L11]\\n\\n---\\n\\n## 2. نطاق هذا الإرشاد: مجموعة ضريبة القيمة المضافة\\n\\nيتمحور هذا الإرشاد حول **مجموعة ضريبة القيمة المضافة** (vat_group) تحديداً، وإن كانت قواعد الرسوم والمواعيد والمبادئ العامة تسري على جميع أنواع الضرائب الاتحادية الأربعة (الانتقائية، القيمة المضافة، الشركات، التكميلية).\\n\\nضريبة القيمة المضافة مُفرَضة اعتباراً من 1 يناير 2018، وفق المرسوم بقانون اتحادي رقم (8) لسنة 2017.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p6:L6-L7]\\n\\n---\\n\\n## 3. من يتقدّم بالطلب وبأيّ حساب؟\\n\\n### 3.1 الحالة العامة\\nيجوز لأي شخص (طبيعي أو اعتباري) يسعى للحصول على توضيح حول مسألة ضريبية يحيط بها الشك أن يتقدم بطلب، **بغض النظر عن كونه مسجلاً لضريبة القيمة المضافة أم لا**، شريطة أن تكون المسألة مؤهلة.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p11:L22-L24]\\n\\n### 3.2 مجموعة ضريبة القيمة المضافة — شرط العضو الممثل والحساب\\n\\nفي حالة المجموعة الضريبية لضريبة القيمة المضافة:\\n\\n1. **من يُقدّم الطلب:** لا يُسمح إلا **للعضو الممثل للمجموعة الضريبية** بتقديم طلب التوضيح. لا يجوز لأي عضو آخر في المجموعة تقديم الطلب.\\n2. **الحساب المستخدم:** يجب تقديم الطلب **من خلال حساب المجموعة الضريبية على منصة إمارات تاكس** وباستخدام **رقم التسجيل الضريبي الخاص بالمجموعة**، لا حساب العضو الممثل أو أي عضو آخر.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p10:L6-L9]\\n\\n#### قيد مهم: انعدام صلاحية التقاطع بين الضرائب\\n\\n- لا يجوز للعضو الممثل لمجموعة ضريبة القيمة المضافة تقديم طلب يتعلق بضريبة الشركات لأحد أعضاء تلك المجموعة، **إلا** إذا كان هؤلاء الأشخاص أيضاً جزءاً من ذات المجموعة الضريبية لضريبة الشركات وكان مقدّم الطلب هو الشركة الأم لتلك المجموعة.\\n- والعكس صحيح: العضو الممثل لمجموعة ضريبة الشركات لا يمكنه تقديم طلب لضريبة القيمة المضافة إلا بالشرط ذاته.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p10:L10-L16]\\n\\n### 3.3 الوكيل الضريبي والممثل القانوني\\n\\n- يجوز للوكيل الضريبي أو الممثل القانوني التقديم **نيابةً عن** دافع الضريبة أو المجموعة الضريبية.\\n- يُشترط أن يكون الوكيل **مسجلاً لدى الهيئة لنوع الضريبة المحدد** الذي يتعلق به الطلب.\\n- يجب ذكر **اسم دافع الضريبة ورقم تسجيله الضريبي** في الطلب، أي تقديمه باسم دافع الضريبة.\\n- **لن تُقبل** طلبات مستشاري الضرائب أو أي شخص آخر ليس وكيلاً ضريبياً أو ممثلاً قانونياً.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p10:L19-L23] و[AE-PRIVATE-CLARIFICATIONS#p11:L1-L2]\\n\\n### 3.4 الطلب المشترك (حالة استثنائية)\\n\\nفي حالات استثنائية يجوز لأكثر من شخص تقديم طلب مشترك إذا كانوا أطرافاً في ذات المعاملة واتفقوا على المعلومات الأساسية؛ يُقيَّم ذلك على أساس كل حالة.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p11:L11-L13]\\n\\n---\\n\\n## 4. المسائل المؤهلة للتوضيح\\n\\nيجوز تقديم طلب التوضيح **فقط** عند استيفاء جميع الشروط الآتية:\\n\\n| الشرط | التفصيل |\\n|---|---|\\n| النوع | يتعلق بالضرائب الاتحادية أو الغرامات ذات الصلة (لكن ليس طلب الإعفاء منها) |\\n| التحديد | يُشير بوضوح إلى نوع الضريبة ذات الصلة |\\n| الخصوصية | يتعلق بالحقائق والظروف الخاصة بدافع الضريبة مقدّم الطلب، لا بطرف ثالث |\\n| الاكتمال | يتضمن جميع المعلومات ذات الصلة اللازمة لاتخاذ قرار |\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p12:L2-L13]\\n\\n---\\n\\n## 5. أسباب الرفض\\n\\n### 5.1 أسباب الرفض الحتمي (يتعيّن رفضها)\\n\\n#### أ) مقدّم الطلب غير مؤهل\\n\\nيُرفض الطلب حتماً إذا كان مقدّماً من:\\n\\n- شخص يمثّل مقدّم الطلب دون تقديم إثبات تخويل.\\n- وكيل ضريبي/ممثل قانوني لكن الطلب لا يتضمن تفاصيل دافع الضريبة (الاسم ورقم التسجيل).\\n- وكيل ضريبي غير مسجل لدى الهيئة **لنوع الضريبة المعني** (مثال: وكيل مسجل للضرائب غير المباشرة فقط يقدّم طلباً لضريبة الشركات).\\n- شخص طبيعي في حين يتعلق الطلب بشخص اعتباري.\\n- عضو في المجموعة الضريبية غير العضو الممثل، عبر حساب وأرقام تسجيل المجموعة.\\n- مستشار ضريبي أو أي شخص غير مسجل كوكيل ضريبي أو ممثل قانوني.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p12:L16-L27] و[AE-PRIVATE-CLARIFICATIONS#p13:L1-L18]\\n\\n#### ب) الموضوعات الخارجة عن نطاق التوضيح\\n\\nتُرفض طلبات التوضيح المتعلقة بـ:\\n- الاستثناءات الإدارية.\\n- الغرامات الإدارية (تقسيط أو إعفاء).\\n- اتفاقيات التسعير المسبقة (غير الأحادية المحلية).\\n- تجزئة ضريبة المدخلات.\\n- شهادة نشاط تجاري.\\n- مسائل تكنولوجيا المعلومات.\\n- إعادة النظر، ومراجعة التقييم الضريبي.\\n- إصدار شهادة الموطن الضريبي (ما لم يكن السؤال عن الأهلية للحصول عليها).\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p13:L19-L28] و[AE-PRIVATE-CLARIFICATIONS#p14:L4-L10]\\n\\n#### ج) عدم الرد على طلب معلومات إضافية\\n\\nإذا طلبت الهيئة معلومات إضافية ولم يردّ مقدّم الطلب خلال **40 يوم عمل** من تاريخ الطلب، يُرفض الطلب. هذه المدة مقيّدة بعدم توفر المعلومات الكافية في الطلب الأصلي وتُتيح للهيئة إغلاق الطلب قانوناً.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\n\\n---\\n\\n### 5.2 أسباب الرفض الجوازي (يجوز رفضها)\\n\\n#### أ) الطلبات غير المكتملة أو غير الصحيحة\\n\\n- عدم تقديم جميع المعلومات ذات الصلة.\\n- غياب التحليل الفني الضريبي الكافي (مع الإشارة إلى النصوص القانونية).\\n- غياب تحليل المعاملة الضريبية البديلة (غيابه قد يدل على عدم وجود شك حقيقي).\\n- غياب المستندات الداعمة (عقود، فواتير، إيصالات).\\n- وجود تناقض بين نموذج الطلب والمستندات المرفقة.\\n- عدم تعبئة جميع الخانات بتفاصيل كافية.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p14:L16-L25] و[AE-PRIVATE-CLARIFICATIONS#p15:L1-L8]\\n\\n#### ب) غياب الشك الضريبي الحقيقي\\n\\nيجوز الرفض إذا كانت المسألة قد سبق للهيئة توضيحها في دليل إرشادي أو توضيح عام، أو إذا كان مقدّم الطلب يسعى فقط إلى تأكيد موقفه دون وجود شك فعلي.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p15:L10-L16]\\n\\n#### ج) حالات التدقيق والتقييم الضريبي\\n\\n- صدر تقييم ضريبي بشأن ذات المسألة مسبقاً لمقدّم الطلب.\\n- مقدّم الطلب يخضع حالياً لتدقيق أو تقييم أو تفتيش ضريبي وكان موضوع الطلب متعلقاً بالمسألة ذاتها.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]\\n\\n#### د) حالات أخرى\\n\\n- الطلب يستند إلى سيناريو افتراضي لم يُنظر فيه بجدية (التوضيح ليس خدمة استشارية).\\n- مقدّم الطلب يطلب مشورة ضريبية أو تأكيد مسألة واقعية لا تُثبت إلا بتدقيق.\\n- طلب تأكيد أن المعاملة بين أطراف مرتبطة تستوفي معيار السعر المحايد.\\n- الطلب يتعلق بإجراء إداري (تعديل بيانات التسجيل، آلية التقديم، الإعفاء من الغرامات).\\n- المسائل المشتبه في تشكيلها تخطيطاً أو تجنباً أو تهرباً ضريبياً.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p16:L12-L28] و[AE-PRIVATE-CLARIFICATIONS#p17:L1-L7]\\n\\n**في حالة الرفض:** لا يُردّ رسم الطلب إلا وفق الاستثناءات المحددة في القسم 6.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p17:L7-L7]\\n\\n---\\n\\n## 6. الرسوم\\n\\n### 6.1 هيكل الرسوم\\n\\n| الحالة | الرسم |\\n|---|---|\\n| طلب يتعلق بنوع ضريبة واحد | **1,500 درهم** لكل طلب |\\n| طلب يتعلق بأكثر من نوع ضريبة واحد | **2,250 درهم** لكل طلب |\\n\\nتُدفع الرسوم **حصراً** عبر منصة إمارات تاكس ببطاقة مصرفية صالحة.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p19:L1-L6]\\n\\nالمرجع التشريعي للرسوم: قرار مجلس الوزراء رقم (65) لسنة 2020.\\n\\n### 6.2 حالة تعدد الضرائب في الطلب الواحد\\n\\nإذا تضمّن الطلب أكثر من نوع ضريبة واحد:\\n- يجب تقديم جميع المستندات والتحليلات **لكل نوع ضريبة** على حدة.\\n- **تُصدَر توضيحات منفصلة** لكل نوع ضريبة يشمله الطلب.\\n- الرسم الإجمالي 2,250 درهم بدلاً من 1,500 درهم.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p18:L22-L24] و[AE-PRIVATE-CLARIFICATIONS#p20:L11-L11]\\n\\n**لكن تنبّه:** إذا كان الطلب يتعلق بضرائب مختلفة لكن حول مسائل **مختلفة** (لا ذات المسألة)، لا يُقبل دمجها في طلب واحد، بل يجب تقديم **طلبي توضيح منفصلين**.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p16:L23-L27]\\n\\n---\\n\\n## 7. عملية التقديم خطوة بخطوة\\n\\n### 7.1 لغة الطلب واللغة التي تُصدَر بها الإجابة\\n\\nيمكن تقديم الطلب **بالعربية أو الإنجليزية**. يُصدَر التوضيح **بذات لغة الطلب حصراً**؛ فإذا قُدّم الطلب بالعربية صدر التوضيح بالعربية، وإذا قُدّم بالإنجليزية صدر بالإنجليزية. لذا يجب الحسم مسبقاً.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9]\\n\\n**لغة الطلب تتحكم في لغة الرد** — هذا مبدأ مقيّد: لا يمكن تغيير اللغة بعد التقديم.\\n\\n### 7.2 المستندات المطلوبة في الطلب\\n\\nيجب تحميل الأدلة الآتية مع الطلب:\\n\\n1. **خطاب توضيحي** يتضمن الأقسام الأربعة:\\n   - **المعلومات الأساسية:** وصف كامل للمعاملة (المورد والمتلقي، مرة واحدة أو مستمرة، سابقة أو حالية أو مستقبلية).\\n   - **الطلب:** سؤال/أسئلة محددة ومرقّمة، غير عامة.\\n   - **التشريعات والإرشادات المدروسة:** المواد والبنود المحددة وأدلة الهيئة ذات الصلة.\\n   - **التحليل والمعاملة البديلة:** تحليل فني مفصّل مع استنتاج واضح، ثم تحليل للمعاملة الضريبية البديلة وسبب أقل ملاءمة منها.\\n2. **أدلة مستندية** (عقود، فواتير، مراسلات).\\n3. **أي مشورة ضريبية مستلمة** من أطراف ثالثة.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p18:L17-L21]\\n> المستند للخطاب التوضيحي: [AE-PRIVATE-CLARIFICATIONS#p24:L1-L25] و[AE-PRIVATE-CLARIFICATIONS#p25:L1-L13]\\n\\n**الحد الأقصى لحجم الملف الواحد: 5 ميجابايت.** الصيغ المقبولة: Excel، JPEG، JPG، PDF، PNG.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p18:L23-L24]\\n\\n### 7.3 مدة صلاحية المسودة\\n\\nيمكن حفظ مسودة من الطلب، لكن **يجب تقديم الطلب خلال 40 يوم عمل** من تاريخ البدء بعملية التوضيح عبر إمارات تاكس؛ وإلا يُغلق الطلب تلقائياً. هذه المدة مقيّدة بضرورة المنع من تجميد الطلبات غير المكتملة في النظام.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p19:L7-L9]\\n\\n### 7.4 وقت الاستلام\\n\\nالطلبات المُستلمة بعد **الساعة 3:00 مساءً** في أي يوم عمل تُعامَل على أنها استُلمت في يوم العمل التالي.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\\n\\n### 7.5 مواعيد إصدار التوضيح\\n\\n| الحالة | المدة |\\n|---|---|\\n| الطلب العادي | 60 يوم عمل من تاريخ استلام الطلب |\\n| طُلبت معلومات إضافية | 60 يوم عمل من تاريخ استلام المعلومات الإضافية |\\n| مسائل معقدة تستلزم جهات أخرى | يجوز للهيئة طلب تمديد المهلة |\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p20:L12-L15]\\n\\n---\\n\\n## 8. سحب الطلب وردّ الرسوم\\n\\n### 8.1 حق السحب\\n\\nيُسمح لمقدّم الطلب بسحب طلبه في أي وقت. غير أن **ردّ الرسوم مشروط** بالسحب **خلال يومي عمل** من تاريخ التقديم.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p19:L16-L19]\\n\\n### 8.2 الحالات التي تُردّ فيها الرسوم تلقائياً\\n\\nتُردّ الرسوم تلقائياً (دون حاجة لطلب استرداد منفصل) في الحالات الآتية إذا قررت الهيئة عدم الإصدار:\\n\\n1. سحب مقدّم الطلب طلبه **خلال يومي عمل** من التقديم.\\n2. مقدّم الطلب غير مسجل لضريبة الشركات وكان الطلب يتعلق بمسألة أخرى غير التسجيل.\\n3. مقدّم الطلب كان **يخضع للتدقيق الضريبي** وقت تقديم الطلب.\\n4. الطلب يتعلق بالإجراءات الواجب تطبيقها نتيجة **قرار صادر عن الهيئة**.\\n5. الطلب مكرّر لطلب آخر مقدّم من ذات مقدّم الطلب لذات الموضوع بذات المستندات والهيئة تعمل عليه بالفعل.\\n6. الطلب يتعلق بموضوع تنسّق الهيئة مع وزارة المالية بشأنه لتعديل التشريعات (يمكن إعادة التقديم بعد التعديل إن بقي الشك).\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p21:L2-L16]\\n\\n### 8.3 قيمة الرسوم المُستردّة عند تعدد الضرائب\\n\\n| الحالة | المبلغ المُستردّ |\\n|---|---|\\n| طلب ضريبة واحدة ولن تُصدر أي توضيحات | 1,500 درهم كاملاً |\\n| طلب أكثر من ضريبة ولن تُصدر أي توضيحات | 2,250 درهم كاملاً |\\n| طلب أكثر من ضريبة وصدر توضيح لضريبة واحدة فقط | 750 درهم (الفرق: 2,250 - 1,500) |\\n| طلب أكثر من نوعين وصدر توضيحان | لا يُستردّ شيء |\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p21:L17-L25] و[AE-PRIVATE-CLARIFICATIONS#p22:L1-L9]\\n\\n**في غير هذه الحالات** (مثل رفض الطلب لأسباب موضوعية، أو السحب بعد يومي عمل) **لا تُردّ الرسوم**.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n---\\n\\n## 9. حدود الاعتماد على الرد (التوضيح الصادر)\\n\\n### 9.1 نطاق الإلزام\\n\\nتعتبر الهيئة نفسها **ملزمة إدارياً** باتباع الموقف المذكور في التوضيح **فقط إذا كانت الظروف الواقعية متطابقة جوهرياً** مع ما نص عليه الطلب. التوضيح يسري **على مقدّم الطلب فقط** فيما يتعلق بالأسئلة المحددة وبنوع الضريبة المحدد؛ لا يجوز استخدامه من قِبل أي شخص آخر.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p8:L12-L18]\\n\\n### 9.2 حالات البطلان التلقائي للتوضيح\\n\\nيُبطَل التوضيح من أساسه (يُعامَل كأنه لم يُصدَر) في الحالات الآتية:\\n\\n- الحقائق المذكورة في الطلب تختلف عن المعاملة المُنفَّذة فعلياً.\\n- وجود **احتيال أو تحريف أو عدم إفشاء لحقيقة جوهرية**.\\n- عدم استيفاء أي شرط أو افتراض نصّت عليه الهيئة في التوضيح.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p8:L19-L23]\\n\\n### 9.3 توقف العمل بالتوضيح\\n\\nيتوقف العمل بالتوضيح (دون إبطال أثره الماضي) في الحالات الآتية:\\n\\n- إلغاء أو تعديل التشريع الضريبي الذي بُني عليه.\\n- صدور **توضيح عام أو دليل إرشادي أو معلومات أخرى** من الهيئة حول ذات الموضوع بموقف معدَّل.\\n\\n**لا تلتزم الهيئة بإخطار مقدّم الطلب أو نشر إشعار بالسحب أو التعديل.** وتقع على مقدّم الطلب **مسؤولية متابعة التغييرات** في القوانين والإرشادات بصفة دورية.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p8:L24-L26] و[AE-PRIVATE-CLARIFICATIONS#p9:L1-L3]\\n\\n### 9.4 الإعلان اللاحق عن نفاذ ضريبة جديدة\\n\\nلا يمكن الاستنتاج من تاريخ حفظ هذا الدليل أن أي إعلان لاحق عن نطاق ضريبة أو إجراء جديد قد صدر أو نفذ. وتقع على مقدّم الطلب مسؤولية الاطلاع على الموقع الإلكتروني للهيئة للتحقق من أي تطورات تشريعية.\\n\\n### 9.5 حق السحب من قِبل الهيئة\\n\\nيجوز للهيئة **سحب التوضيح** في أي وقت. عندها يجوز لمقدّم الطلب الاعتماد على ما جاء فيه **حتى تاريخ سريان السحب** فقط. إذا أصدرت الهيئة توضيحاً لاحقاً لذات الموضوع، فإنه يحل محل السابق اعتباراً من التاريخ المحدد في التوضيح الجديد.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\\n\\n### 9.6 عدم الموافقة على التوضيح الصادر\\n\\nالتوضيح **ليس قراراً رسمياً** من الهيئة، وبالتالي **لا يخضع لإجراءات تسوية النزاعات ولا يمكن إعادة النظر فيه أو مراجعته**. غير أنه يجوز تقديم طلب توضيح جديد إذا اختلفت الظروف الواقعية جوهرياً أو توفرت معلومات جديدة.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p22:L10-L14]\\n\\n---\\n\\n## 10. الأخطاء الشائعة التي تؤدي إلى الرفض أو طلب معلومات إضافية\\n\\n1. تقديم الطلب باسم شخص طبيعي بينما يتعلق بشخص اعتباري.\\n2. تقديم الطلب من عضو في المجموعة الضريبية لضريبة القيمة المضافة غير العضو الممثل بحساب المجموعة ورقمها.\\n3. التقديم من مستشار ضريبي غير مسجل كوكيل ضريبي.\\n4. نماذج غير مكتملة أو تكرار ذات الردود في خانات مختلفة.\\n5. غياب الخطاب التوضيحي.\\n6. معلومات أساسية أو داعمة غير كافية.\\n7. تناقض بين النموذج والخطاب والمستندات.\\n8. غياب التحليل الفني أو المعاملة البديلة.\\n9. الاستناد إلى قوانين ضريبية غير إماراتية.\\n10. طلبات الاستثناءات الإدارية أو الإعفاء من الغرامات أو استرداد الضريبة.\\n11. طلب التوضيح في مسائل سبق للهيئة توضيحها.\\n12. طلبات تأكيد المعاملة الصحيحة دون تحديد مسألة ضريبية يحيط بها الشك.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p23:L1-L27]\\n\\n---\\n\\n## 11. جدول المواعيد والأرقام الرئيسية\\n\\n| البند | القيمة | السبب/المستند |\\n|---|---|---|\\n| رسم ضريبة واحدة | 1,500 درهم | قرار مجلس الوزراء رقم (65) لسنة 2020 |\\n| رسم أكثر من ضريبة | 2,250 درهم | قرار مجلس الوزراء رقم (65) لسنة 2020 |\\n| استرداد جزئي (ضريبتان+، توضيح لضريبة واحدة) | 750 درهم | قرار الهيئة رقم (5) لسنة 2024 |\\n| مهلة تقديم المسودة | 40 يوم عمل | قرار الهيئة رقم (5) لسنة 2021 |\\n| مهلة الرد على طلب المعلومات الإضافية | 40 يوم عمل | قرار الهيئة رقم (5) لسنة 2021 |\\n| مدة إصدار التوضيح | 60 يوم عمل | تحديث يوليو 2025 |\\n| نافذة السحب مع ردّ الرسم | يومي عمل | قرار الهيئة رقم (5) لسنة 2024، المادة 2(1) |\\n| الحد الأقصى لحجم الملف | 5 ميجابايت | المستند [AE-PRIVATE-CLARIFICATIONS#p18:L23-L24] |\\n\\n---\\n\\n## 12. تحذيرات وقيود جوهرية\\n\\n- هذا الإرشاد ليس استشارة قانونية أو ضريبية ولا يُعدّل أي تشريع.\\n- بيانات المجموعة الضريبية والمعاملة الحقيقية: **لا تتوفر في هذا الإرشاد** — يجب الرجوع إلى بيانات فعلية عند التطبيق.\\n- بعض المعلومات المشار إليها بـ `null` في ملف النتائج تعكس غياب الدليل في الوثيقة، لا غياب الحكم الفعلي.\\n\\n---\\n*المصدر الوحيد: دليل التوضيحات الخاصة TPGPC1، يوليو 2026 — الهيئة الاتحادية للضرائب.*\\n*تاريخ حفظ الوثيقة: 7 نوفمبر 2026.*\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"_source\\\": \\\"AE-PRIVATE-CLARIFICATIONS — دليل التوضيحات الخاصة TPGPC1، يوليو 2026، الهيئة الاتحادية للضرائب\\\",\\n  \\\"_evidence_refs\\\": {\\n    \\\"scope\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p10:L6-L9]\\\",\\n    \\\"single_tax_fee_aed\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p19:L1-L6]\\\",\\n    \\\"multi_tax_fee_aed\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p19:L2-L4]\\\",\\n    \\\"partial_refund_aed\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p22:L3-L8]\\\",\\n    \\\"draft_deadline_workdays\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p19:L7-L9]\\\",\\n    \\\"information_reply_workdays\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\\",\\n    \\\"response_workdays\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p20:L12-L13]\\\",\\n    \\\"withdrawal_refund_window_workdays\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p19:L16-L19]\\\",\\n    \\\"upload_limit_mb\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p18:L23-L24]\\\",\\n    \\\"request_language_controls_answer\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p18:L7-L9]\\\",\\n    \\\"unknown_inputs\\\": \\\"no evidence in document for these fields\\\"\\n  },\\n  \\\"scope\\\": \\\"vat_group\\\",\\n  \\\"single_tax_fee_aed\\\": 1500,\\n  \\\"multi_tax_fee_aed\\\": 2250,\\n  \\\"partial_refund_aed\\\": 750,\\n  \\\"draft_deadline_workdays\\\": 40,\\n  \\\"information_reply_workdays\\\": 40,\\n  \\\"response_workdays\\\": 60,\\n  \\\"withdrawal_refund_window_workdays\\\": 2,\\n  \\\"upload_limit_mb\\\": 5,\\n  \\\"request_language_controls_answer\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_identity\\\": null,\\n    \\\"tax_group_membership\\\": null,\\n    \\\"designated_entity\\\": null,\\n    \\\"facts_and_documents\\\": null,\\n    \\\"later_scope_announcement\\\": null\\n  }\\n}\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_3svNO7fFzMcx7FYPf0S7pn",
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
        "inputTokens": 100,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 57493,
    "cacheReadInputTokens": 57493,
    "cacheWriteInputTokenCount": 100,
    "cacheWriteInputTokens": 100,
    "inputTokens": 1,
    "outputTokens": 10784,
    "serverToolUsage": {},
    "totalTokens": 68378
  },
  "metrics": {
    "latencyMs": 104347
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
            "request_id": "uae-private-clarification-guide-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل تقديم التوضيح الضريبي الخاص في الإمارات\\n**المصدر:** دليل التوضيحات الخاصة TPGPC1، يوليو 2026 — الهيئة الاتحادية للضرائب\\n\\n---\\n\\n## 1. ما هو التوضيح الخاص؟\\n\\nالتوضيح الخاص هو **مستند رسمي مختوم وموقّع** من المدير العام للهيئة الاتحادية للضرائب أو من ينوب عنه، يُصدَر لدافع ضريبة محدد بناءً على طلبه عبر منصة إمارات تاكس، ويُحدّد التشريع الضريبي المعمول به وتطبيقه على الحقائق المحددة التي قدّمها مقدّم الطلب. لا يُعدّ التوضيح قراراً رسمياً صادراً عن الهيئة، وبالتالي لا يخضع لإجراءات تسوية النزاعات.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p8:L8-L11]\\n\\n---\\n\\n## 2. نطاق هذا الإرشاد: مجموعة ضريبة القيمة المضافة\\n\\nيتمحور هذا الإرشاد حول **مجموعة ضريبة القيمة المضافة** (vat_group) تحديداً، وإن كانت قواعد الرسوم والمواعيد والمبادئ العامة تسري على جميع أنواع الضرائب الاتحادية الأربعة (الانتقائية، القيمة المضافة، الشركات، التكميلية).\\n\\nضريبة القيمة المضافة مُفرَضة اعتباراً من 1 يناير 2018، وفق المرسوم بقانون اتحادي رقم (8) لسنة 2017.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p6:L6-L7]\\n\\n---\\n\\n## 3. من يتقدّم بالطلب وبأيّ حساب؟\\n\\n### 3.1 الحالة العامة\\nيجوز لأي شخص (طبيعي أو اعتباري) يسعى للحصول على توضيح حول مسألة ضريبية يحيط بها الشك أن يتقدم بطلب، **بغض النظر عن كونه مسجلاً لضريبة القيمة المضافة أم لا**، شريطة أن تكون المسألة مؤهلة.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p11:L22-L24]\\n\\n### 3.2 مجموعة ضريبة القيمة المضافة — شرط العضو الممثل والحساب\\n\\nفي حالة المجموعة الضريبية لضريبة القيمة المضافة:\\n\\n1. **من يُقدّم الطلب:** لا يُسمح إلا **للعضو الممثل للمجموعة الضريبية** بتقديم طلب التوضيح. لا يجوز لأي عضو آخر في المجموعة تقديم الطلب.\\n2. **الحساب المستخدم:** يجب تقديم الطلب **من خلال حساب المجموعة الضريبية على منصة إمارات تاكس** وباستخدام **رقم التسجيل الضريبي الخاص بالمجموعة**، لا حساب العضو الممثل أو أي عضو آخر.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p10:L6-L9]\\n\\n#### قيد مهم: انعدام صلاحية التقاطع بين الضرائب\\n\\n- لا يجوز للعضو الممثل لمجموعة ضريبة القيمة المضافة تقديم طلب يتعلق بضريبة الشركات لأحد أعضاء تلك المجموعة، **إلا** إذا كان هؤلاء الأشخاص أيضاً جزءاً من ذات المجموعة الضريبية لضريبة الشركات وكان مقدّم الطلب هو الشركة الأم لتلك المجموعة.\\n- والعكس صحيح: العضو الممثل لمجموعة ضريبة الشركات لا يمكنه تقديم طلب لضريبة القيمة المضافة إلا بالشرط ذاته.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p10:L10-L16]\\n\\n### 3.3 الوكيل الضريبي والممثل القانوني\\n\\n- يجوز للوكيل الضريبي أو الممثل القانوني التقديم **نيابةً عن** دافع الضريبة أو المجموعة الضريبية.\\n- يُشترط أن يكون الوكيل **مسجلاً لدى الهيئة لنوع الضريبة المحدد** الذي يتعلق به الطلب.\\n- يجب ذكر **اسم دافع الضريبة ورقم تسجيله الضريبي** في الطلب، أي تقديمه باسم دافع الضريبة.\\n- **لن تُقبل** طلبات مستشاري الضرائب أو أي شخص آخر ليس وكيلاً ضريبياً أو ممثلاً قانونياً.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p10:L19-L23] و[AE-PRIVATE-CLARIFICATIONS#p11:L1-L2]\\n\\n### 3.4 الطلب المشترك (حالة استثنائية)\\n\\nفي حالات استثنائية يجوز لأكثر من شخص تقديم طلب مشترك إذا كانوا أطرافاً في ذات المعاملة واتفقوا على المعلومات الأساسية؛ يُقيَّم ذلك على أساس كل حالة.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p11:L11-L13]\\n\\n---\\n\\n## 4. المسائل المؤهلة للتوضيح\\n\\nيجوز تقديم طلب التوضيح **فقط** عند استيفاء جميع الشروط الآتية:\\n\\n| الشرط | التفصيل |\\n|---|---|\\n| النوع | يتعلق بالضرائب الاتحادية أو الغرامات ذات الصلة (لكن ليس طلب الإعفاء منها) |\\n| التحديد | يُشير بوضوح إلى نوع الضريبة ذات الصلة |\\n| الخصوصية | يتعلق بالحقائق والظروف الخاصة بدافع الضريبة مقدّم الطلب، لا بطرف ثالث |\\n| الاكتمال | يتضمن جميع المعلومات ذات الصلة اللازمة لاتخاذ قرار |\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p12:L2-L13]\\n\\n---\\n\\n## 5. أسباب الرفض\\n\\n### 5.1 أسباب الرفض الحتمي (يتعيّن رفضها)\\n\\n#### أ) مقدّم الطلب غير مؤهل\\n\\nيُرفض الطلب حتماً إذا كان مقدّماً من:\\n\\n- شخص يمثّل مقدّم الطلب دون تقديم إثبات تخويل.\\n- وكيل ضريبي/ممثل قانوني لكن الطلب لا يتضمن تفاصيل دافع الضريبة (الاسم ورقم التسجيل).\\n- وكيل ضريبي غير مسجل لدى الهيئة **لنوع الضريبة المعني** (مثال: وكيل مسجل للضرائب غير المباشرة فقط يقدّم طلباً لضريبة الشركات).\\n- شخص طبيعي في حين يتعلق الطلب بشخص اعتباري.\\n- عضو في المجموعة الضريبية غير العضو الممثل، عبر حساب وأرقام تسجيل المجموعة.\\n- مستشار ضريبي أو أي شخص غير مسجل كوكيل ضريبي أو ممثل قانوني.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p12:L16-L27] و[AE-PRIVATE-CLARIFICATIONS#p13:L1-L18]\\n\\n#### ب) الموضوعات الخارجة عن نطاق التوضيح\\n\\nتُرفض طلبات التوضيح المتعلقة بـ:\\n- الاستثناءات الإدارية.\\n- الغرامات الإدارية (تقسيط أو إعفاء).\\n- اتفاقيات التسعير المسبقة (غير الأحادية المحلية).\\n- تجزئة ضريبة المدخلات.\\n- شهادة نشاط تجاري.\\n- مسائل تكنولوجيا المعلومات.\\n- إعادة النظر، ومراجعة التقييم الضريبي.\\n- إصدار شهادة الموطن الضريبي (ما لم يكن السؤال عن الأهلية للحصول عليها).\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p13:L19-L28] و[AE-PRIVATE-CLARIFICATIONS#p14:L4-L10]\\n\\n#### ج) عدم الرد على طلب معلومات إضافية\\n\\nإذا طلبت الهيئة معلومات إضافية ولم يردّ مقدّم الطلب خلال **40 يوم عمل** من تاريخ الطلب، يُرفض الطلب. هذه المدة مقيّدة بعدم توفر المعلومات الكافية في الطلب الأصلي وتُتيح للهيئة إغلاق الطلب قانوناً.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\n\\n---\\n\\n### 5.2 أسباب الرفض الجوازي (يجوز رفضها)\\n\\n#### أ) الطلبات غير المكتملة أو غير الصحيحة\\n\\n- عدم تقديم جميع المعلومات ذات الصلة.\\n- غياب التحليل الفني الضريبي الكافي (مع الإشارة إلى النصوص القانونية).\\n- غياب تحليل المعاملة الضريبية البديلة (غيابه قد يدل على عدم وجود شك حقيقي).\\n- غياب المستندات الداعمة (عقود، فواتير، إيصالات).\\n- وجود تناقض بين نموذج الطلب والمستندات المرفقة.\\n- عدم تعبئة جميع الخانات بتفاصيل كافية.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p14:L16-L25] و[AE-PRIVATE-CLARIFICATIONS#p15:L1-L8]\\n\\n#### ب) غياب الشك الضريبي الحقيقي\\n\\nيجوز الرفض إذا كانت المسألة قد سبق للهيئة توضيحها في دليل إرشادي أو توضيح عام، أو إذا كان مقدّم الطلب يسعى فقط إلى تأكيد موقفه دون وجود شك فعلي.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p15:L10-L16]\\n\\n#### ج) حالات التدقيق والتقييم الضريبي\\n\\n- صدر تقييم ضريبي بشأن ذات المسألة مسبقاً لمقدّم الطلب.\\n- مقدّم الطلب يخضع حالياً لتدقيق أو تقييم أو تفتيش ضريبي وكان موضوع الطلب متعلقاً بالمسألة ذاتها.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]\\n\\n#### د) حالات أخرى\\n\\n- الطلب يستند إلى سيناريو افتراضي لم يُنظر فيه بجدية (التوضيح ليس خدمة استشارية).\\n- مقدّم الطلب يطلب مشورة ضريبية أو تأكيد مسألة واقعية لا تُثبت إلا بتدقيق.\\n- طلب تأكيد أن المعاملة بين أطراف مرتبطة تستوفي معيار السعر المحايد.\\n- الطلب يتعلق بإجراء إداري (تعديل بيانات التسجيل، آلية التقديم، الإعفاء من الغرامات).\\n- المسائل المشتبه في تشكيلها تخطيطاً أو تجنباً أو تهرباً ضريبياً.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p16:L12-L28] و[AE-PRIVATE-CLARIFICATIONS#p17:L1-L7]\\n\\n**في حالة الرفض:** لا يُردّ رسم الطلب إلا وفق الاستثناءات المحددة في القسم 6.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p17:L7-L7]\\n\\n---\\n\\n## 6. الرسوم\\n\\n### 6.1 هيكل الرسوم\\n\\n| الحالة | الرسم |\\n|---|---|\\n| طلب يتعلق بنوع ضريبة واحد | **1,500 درهم** لكل طلب |\\n| طلب يتعلق بأكثر من نوع ضريبة واحد | **2,250 درهم** لكل طلب |\\n\\nتُدفع الرسوم **حصراً** عبر منصة إمارات تاكس ببطاقة مصرفية صالحة.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p19:L1-L6]\\n\\nالمرجع التشريعي للرسوم: قرار مجلس الوزراء رقم (65) لسنة 2020.\\n\\n### 6.2 حالة تعدد الضرائب في الطلب الواحد\\n\\nإذا تضمّن الطلب أكثر من نوع ضريبة واحد:\\n- يجب تقديم جميع المستندات والتحليلات **لكل نوع ضريبة** على حدة.\\n- **تُصدَر توضيحات منفصلة** لكل نوع ضريبة يشمله الطلب.\\n- الرسم الإجمالي 2,250 درهم بدلاً من 1,500 درهم.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p18:L22-L24] و[AE-PRIVATE-CLARIFICATIONS#p20:L11-L11]\\n\\n**لكن تنبّه:** إذا كان الطلب يتعلق بضرائب مختلفة لكن حول مسائل **مختلفة** (لا ذات المسألة)، لا يُقبل دمجها في طلب واحد، بل يجب تقديم **طلبي توضيح منفصلين**.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p16:L23-L27]\\n\\n---\\n\\n## 7. عملية التقديم خطوة بخطوة\\n\\n### 7.1 لغة الطلب واللغة التي تُصدَر بها الإجابة\\n\\nيمكن تقديم الطلب **بالعربية أو الإنجليزية**. يُصدَر التوضيح **بذات لغة الطلب حصراً**؛ فإذا قُدّم الطلب بالعربية صدر التوضيح بالعربية، وإذا قُدّم بالإنجليزية صدر بالإنجليزية. لذا يجب الحسم مسبقاً.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9]\\n\\n**لغة الطلب تتحكم في لغة الرد** — هذا مبدأ مقيّد: لا يمكن تغيير اللغة بعد التقديم.\\n\\n### 7.2 المستندات المطلوبة في الطلب\\n\\nيجب تحميل الأدلة الآتية مع الطلب:\\n\\n1. **خطاب توضيحي** يتضمن الأقسام الأربعة:\\n   - **المعلومات الأساسية:** وصف كامل للمعاملة (المورد والمتلقي، مرة واحدة أو مستمرة، سابقة أو حالية أو مستقبلية).\\n   - **الطلب:** سؤال/أسئلة محددة ومرقّمة، غير عامة.\\n   - **التشريعات والإرشادات المدروسة:** المواد والبنود المحددة وأدلة الهيئة ذات الصلة.\\n   - **التحليل والمعاملة البديلة:** تحليل فني مفصّل مع استنتاج واضح، ثم تحليل للمعاملة الضريبية البديلة وسبب أقل ملاءمة منها.\\n2. **أدلة مستندية** (عقود، فواتير، مراسلات).\\n3. **أي مشورة ضريبية مستلمة** من أطراف ثالثة.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p18:L17-L21]\\n> المستند للخطاب التوضيحي: [AE-PRIVATE-CLARIFICATIONS#p24:L1-L25] و[AE-PRIVATE-CLARIFICATIONS#p25:L1-L13]\\n\\n**الحد الأقصى لحجم الملف الواحد: 5 ميجابايت.** الصيغ المقبولة: Excel، JPEG، JPG، PDF، PNG.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p18:L23-L24]\\n\\n### 7.3 مدة صلاحية المسودة\\n\\nيمكن حفظ مسودة من الطلب، لكن **يجب تقديم الطلب خلال 40 يوم عمل** من تاريخ البدء بعملية التوضيح عبر إمارات تاكس؛ وإلا يُغلق الطلب تلقائياً. هذه المدة مقيّدة بضرورة المنع من تجميد الطلبات غير المكتملة في النظام.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p19:L7-L9]\\n\\n### 7.4 وقت الاستلام\\n\\nالطلبات المُستلمة بعد **الساعة 3:00 مساءً** في أي يوم عمل تُعامَل على أنها استُلمت في يوم العمل التالي.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\\n\\n### 7.5 مواعيد إصدار التوضيح\\n\\n| الحالة | المدة |\\n|---|---|\\n| الطلب العادي | 60 يوم عمل من تاريخ استلام الطلب |\\n| طُلبت معلومات إضافية | 60 يوم عمل من تاريخ استلام المعلومات الإضافية |\\n| مسائل معقدة تستلزم جهات أخرى | يجوز للهيئة طلب تمديد المهلة |\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p20:L12-L15]\\n\\n---\\n\\n## 8. سحب الطلب وردّ الرسوم\\n\\n### 8.1 حق السحب\\n\\nيُسمح لمقدّم الطلب بسحب طلبه في أي وقت. غير أن **ردّ الرسوم مشروط** بالسحب **خلال يومي عمل** من تاريخ التقديم.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p19:L16-L19]\\n\\n### 8.2 الحالات التي تُردّ فيها الرسوم تلقائياً\\n\\nتُردّ الرسوم تلقائياً (دون حاجة لطلب استرداد منفصل) في الحالات الآتية إذا قررت الهيئة عدم الإصدار:\\n\\n1. سحب مقدّم الطلب طلبه **خلال يومي عمل** من التقديم.\\n2. مقدّم الطلب غير مسجل لضريبة الشركات وكان الطلب يتعلق بمسألة أخرى غير التسجيل.\\n3. مقدّم الطلب كان **يخضع للتدقيق الضريبي** وقت تقديم الطلب.\\n4. الطلب يتعلق بالإجراءات الواجب تطبيقها نتيجة **قرار صادر عن الهيئة**.\\n5. الطلب مكرّر لطلب آخر مقدّم من ذات مقدّم الطلب لذات الموضوع بذات المستندات والهيئة تعمل عليه بالفعل.\\n6. الطلب يتعلق بموضوع تنسّق الهيئة مع وزارة المالية بشأنه لتعديل التشريعات (يمكن إعادة التقديم بعد التعديل إن بقي الشك).\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p21:L2-L16]\\n\\n### 8.3 قيمة الرسوم المُستردّة عند تعدد الضرائب\\n\\n| الحالة | المبلغ المُستردّ |\\n|---|---|\\n| طلب ضريبة واحدة ولن تُصدر أي توضيحات | 1,500 درهم كاملاً |\\n| طلب أكثر من ضريبة ولن تُصدر أي توضيحات | 2,250 درهم كاملاً |\\n| طلب أكثر من ضريبة وصدر توضيح لضريبة واحدة فقط | 750 درهم (الفرق: 2,250 - 1,500) |\\n| طلب أكثر من نوعين وصدر توضيحان | لا يُستردّ شيء |\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p21:L17-L25] و[AE-PRIVATE-CLARIFICATIONS#p22:L1-L9]\\n\\n**في غير هذه الحالات** (مثل رفض الطلب لأسباب موضوعية، أو السحب بعد يومي عمل) **لا تُردّ الرسوم**.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n---\\n\\n## 9. حدود الاعتماد على الرد (التوضيح الصادر)\\n\\n### 9.1 نطاق الإلزام\\n\\nتعتبر الهيئة نفسها **ملزمة إدارياً** باتباع الموقف المذكور في التوضيح **فقط إذا كانت الظروف الواقعية متطابقة جوهرياً** مع ما نص عليه الطلب. التوضيح يسري **على مقدّم الطلب فقط** فيما يتعلق بالأسئلة المحددة وبنوع الضريبة المحدد؛ لا يجوز استخدامه من قِبل أي شخص آخر.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p8:L12-L18]\\n\\n### 9.2 حالات البطلان التلقائي للتوضيح\\n\\nيُبطَل التوضيح من أساسه (يُعامَل كأنه لم يُصدَر) في الحالات الآتية:\\n\\n- الحقائق المذكورة في الطلب تختلف عن المعاملة المُنفَّذة فعلياً.\\n- وجود **احتيال أو تحريف أو عدم إفشاء لحقيقة جوهرية**.\\n- عدم استيفاء أي شرط أو افتراض نصّت عليه الهيئة في التوضيح.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p8:L19-L23]\\n\\n### 9.3 توقف العمل بالتوضيح\\n\\nيتوقف العمل بالتوضيح (دون إبطال أثره الماضي) في الحالات الآتية:\\n\\n- إلغاء أو تعديل التشريع الضريبي الذي بُني عليه.\\n- صدور **توضيح عام أو دليل إرشادي أو معلومات أخرى** من الهيئة حول ذات الموضوع بموقف معدَّل.\\n\\n**لا تلتزم الهيئة بإخطار مقدّم الطلب أو نشر إشعار بالسحب أو التعديل.** وتقع على مقدّم الطلب **مسؤولية متابعة التغييرات** في القوانين والإرشادات بصفة دورية.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p8:L24-L26] و[AE-PRIVATE-CLARIFICATIONS#p9:L1-L3]\\n\\n### 9.4 الإعلان اللاحق عن نفاذ ضريبة جديدة\\n\\nلا يمكن الاستنتاج من تاريخ حفظ هذا الدليل أن أي إعلان لاحق عن نطاق ضريبة أو إجراء جديد قد صدر أو نفذ. وتقع على مقدّم الطلب مسؤولية الاطلاع على الموقع الإلكتروني للهيئة للتحقق من أي تطورات تشريعية.\\n\\n### 9.5 حق السحب من قِبل الهيئة\\n\\nيجوز للهيئة **سحب التوضيح** في أي وقت. عندها يجوز لمقدّم الطلب الاعتماد على ما جاء فيه **حتى تاريخ سريان السحب** فقط. إذا أصدرت الهيئة توضيحاً لاحقاً لذات الموضوع، فإنه يحل محل السابق اعتباراً من التاريخ المحدد في التوضيح الجديد.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\\n\\n### 9.6 عدم الموافقة على التوضيح الصادر\\n\\nالتوضيح **ليس قراراً رسمياً** من الهيئة، وبالتالي **لا يخضع لإجراءات تسوية النزاعات ولا يمكن إعادة النظر فيه أو مراجعته**. غير أنه يجوز تقديم طلب توضيح جديد إذا اختلفت الظروف الواقعية جوهرياً أو توفرت معلومات جديدة.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p22:L10-L14]\\n\\n---\\n\\n## 10. الأخطاء الشائعة التي تؤدي إلى الرفض أو طلب معلومات إضافية\\n\\n1. تقديم الطلب باسم شخص طبيعي بينما يتعلق بشخص اعتباري.\\n2. تقديم الطلب من عضو في المجموعة الضريبية لضريبة القيمة المضافة غير العضو الممثل بحساب المجموعة ورقمها.\\n3. التقديم من مستشار ضريبي غير مسجل كوكيل ضريبي.\\n4. نماذج غير مكتملة أو تكرار ذات الردود في خانات مختلفة.\\n5. غياب الخطاب التوضيحي.\\n6. معلومات أساسية أو داعمة غير كافية.\\n7. تناقض بين النموذج والخطاب والمستندات.\\n8. غياب التحليل الفني أو المعاملة البديلة.\\n9. الاستناد إلى قوانين ضريبية غير إماراتية.\\n10. طلبات الاستثناءات الإدارية أو الإعفاء من الغرامات أو استرداد الضريبة.\\n11. طلب التوضيح في مسائل سبق للهيئة توضيحها.\\n12. طلبات تأكيد المعاملة الصحيحة دون تحديد مسألة ضريبية يحيط بها الشك.\\n\\n> المستند: [AE-PRIVATE-CLARIFICATIONS#p23:L1-L27]\\n\\n---\\n\\n## 11. جدول المواعيد والأرقام الرئيسية\\n\\n| البند | القيمة | السبب/المستند |\\n|---|---|---|\\n| رسم ضريبة واحدة | 1,500 درهم | قرار مجلس الوزراء رقم (65) لسنة 2020 |\\n| رسم أكثر من ضريبة | 2,250 درهم | قرار مجلس الوزراء رقم (65) لسنة 2020 |\\n| استرداد جزئي (ضريبتان+، توضيح لضريبة واحدة) | 750 درهم | قرار الهيئة رقم (5) لسنة 2024 |\\n| مهلة تقديم المسودة | 40 يوم عمل | قرار الهيئة رقم (5) لسنة 2021 |\\n| مهلة الرد على طلب المعلومات الإضافية | 40 يوم عمل | قرار الهيئة رقم (5) لسنة 2021 |\\n| مدة إصدار التوضيح | 60 يوم عمل | تحديث يوليو 2025 |\\n| نافذة السحب مع ردّ الرسم | يومي عمل | قرار الهيئة رقم (5) لسنة 2024، المادة 2(1) |\\n| الحد الأقصى لحجم الملف | 5 ميجابايت | المستند [AE-PRIVATE-CLARIFICATIONS#p18:L23-L24] |\\n\\n---\\n\\n## 12. تحذيرات وقيود جوهرية\\n\\n- هذا الإرشاد ليس استشارة قانونية أو ضريبية ولا يُعدّل أي تشريع.\\n- بيانات المجموعة الضريبية والمعاملة الحقيقية: **لا تتوفر في هذا الإرشاد** — يجب الرجوع إلى بيانات فعلية عند التطبيق.\\n- بعض المعلومات المشار إليها بـ `null` في ملف النتائج تعكس غياب الدليل في الوثيقة، لا غياب الحكم الفعلي.\\n\\n---\\n*المصدر الوحيد: دليل التوضيحات الخاصة TPGPC1، يوليو 2026 — الهيئة الاتحادية للضرائب.*\\n*تاريخ حفظ الوثيقة: 7 نوفمبر 2026.*\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"_source\\\": \\\"AE-PRIVATE-CLARIFICATIONS — دليل التوضيحات الخاصة TPGPC1، يوليو 2026، الهيئة الاتحادية للضرائب\\\",\\n  \\\"_evidence_refs\\\": {\\n    \\\"scope\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p10:L6-L9]\\\",\\n    \\\"single_tax_fee_aed\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p19:L1-L6]\\\",\\n    \\\"multi_tax_fee_aed\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p19:L2-L4]\\\",\\n    \\\"partial_refund_aed\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p22:L3-L8]\\\",\\n    \\\"draft_deadline_workdays\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p19:L7-L9]\\\",\\n    \\\"information_reply_workdays\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\\",\\n    \\\"response_workdays\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p20:L12-L13]\\\",\\n    \\\"withdrawal_refund_window_workdays\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p19:L16-L19]\\\",\\n    \\\"upload_limit_mb\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p18:L23-L24]\\\",\\n    \\\"request_language_controls_answer\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p18:L7-L9]\\\",\\n    \\\"unknown_inputs\\\": \\\"no evidence in document for these fields\\\"\\n  },\\n  \\\"scope\\\": \\\"vat_group\\\",\\n  \\\"single_tax_fee_aed\\\": 1500,\\n  \\\"multi_tax_fee_aed\\\": 2250,\\n  \\\"partial_refund_aed\\\": 750,\\n  \\\"draft_deadline_workdays\\\": 40,\\n  \\\"information_reply_workdays\\\": 40,\\n  \\\"response_workdays\\\": 60,\\n  \\\"withdrawal_refund_window_workdays\\\": 2,\\n  \\\"upload_limit_mb\\\": 5,\\n  \\\"request_language_controls_answer\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_identity\\\": null,\\n    \\\"tax_group_membership\\\": null,\\n    \\\"designated_entity\\\": null,\\n    \\\"facts_and_documents\\\": null,\\n    \\\"later_scope_announcement\\\": null\\n  }\\n}\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_3svNO7fFzMcx7FYPf0S7pn",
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
          "toolUseId": "tooluse_3svNO7fFzMcx7FYPf0S7pn",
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
    "input_tokens": 68472,
    "output_tokens": 9886,
    "total_tokens": 78358,
    "provider_total_tokens": 78358,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 57593,
    "cache_write_input_tokens": 10878
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 96.3013821530003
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
              "request_id": "uae-private-clarification-guide-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل تقديم التوضيح الضريبي الخاص في الإمارات\\n\\n**المصدر:** دليل التوضيحات الخاصة TPGPC1، يوليو 2026 — الهيئة الاتحادية للضرائب\\n\\n---\\n\\n## 1. ما هو التوضيح الخاص؟\\n\\nالتوضيح الخاص هو **مستند رسمي مختوم وموقَّع** من المدير العام للهيئة أو من ينوب عنه، يُصدَر لدافع ضريبة بعينه بناءً على طلبه عبر منصة إمارات تاكس، ويُحدِّد التشريع الضريبي المعمول به وتطبيقه على الحقائق المقدَّمة. لا يُعدّ التوضيح **قراراً رسمياً** من الهيئة، ومن ثَمَّ لا يخضع لإجراءات تسوية النزاعات.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p8:L8-L11]\\n\\n---\\n\\n## 2. نطاق هذا الإرشاد: مجموعة ضريبة القيمة المضافة (vat_group)\\n\\nيتمحور هذا الإرشاد على **مجموعة ضريبة القيمة المضافة**. وقد فُرضت ضريبة القيمة المضافة اعتباراً من 1 يناير 2018 وفق المرسوم بقانون اتحادي رقم (8) لسنة 2017. تسري قواعد الرسوم والمواعيد والمبادئ العامة على جميع أنواع الضرائب الاتحادية الأربعة.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p6:L6-L7]\\n\\n---\\n\\n## 3. من يتقدم بالطلب وبأيّ حساب؟\\n\\n### 3.1 الحالة العامة\\n\\nيجوز لأي شخص (طبيعي أو اعتباري) يسعى للحصول على توضيح حول مسألة ضريبية يحيط بها الشك أن يتقدم، **بغض النظر** عن كونه مسجلاً لضريبة القيمة المضافة أم لا، شريطة أن تكون المسألة مؤهلة.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p11:L22-L24]\\n\\n### 3.2 مجموعة ضريبة القيمة المضافة — شرط العضو الممثل والحساب\\n\\nفي حالة المجموعة الضريبية لضريبة القيمة المضافة:\\n\\n1. **من يُقدِّم الطلب:** لا يُسمح إلا **للعضو الممثل للمجموعة الضريبية**. لا يجوز لأي عضو آخر التقديم.\\n2. **الحساب المستخدم:** يجب تقديم الطلب **عبر حساب المجموعة الضريبية على إمارات تاكس** وباستخدام **رقم التسجيل الضريبي الخاص بالمجموعة**؛ لا حساب العضو الممثل الفردي ولا حساب أي عضو آخر.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p10:L6-L9]\\n\\n#### قيد التقاطع بين الضرائب\\n\\n- لا يجوز للعضو الممثل لمجموعة ضريبة القيمة المضافة تقديم طلب لضريبة الشركات عن أحد أعضاء تلك المجموعة، **إلا** إذا كان الأشخاص أيضاً جزءاً من ذات المجموعة الضريبية لضريبة الشركات وكان مقدِّم الطلب هو الشركة الأم لتلك المجموعة.\\n- العكس صحيح بالمثل.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p10:L10-L16]\\n\\n### 3.3 الوكيل الضريبي والممثل القانوني\\n\\n- يجوز للوكيل الضريبي أو الممثل القانوني التقديم **نيابةً عن** دافع الضريبة أو المجموعة الضريبية.\\n- يُشترط أن يكون الوكيل **مسجلاً لدى الهيئة لنوع الضريبة المحدد** الذي يتعلق به الطلب.\\n- يجب ذكر **اسم دافع الضريبة ورقم تسجيله الضريبي** في الطلب.\\n- **لا تُقبل** طلبات مستشاري الضرائب أو أي شخص آخر ليس وكيلاً ضريبياً أو ممثلاً قانونياً.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p10:L19-L23]\\n> [AE-PRIVATE-CLARIFICATIONS#p11:L1-L2]\\n\\n### 3.4 الطلب المشترك (استثنائي)\\n\\nفي حالات استثنائية يجوز لأكثر من شخص تقديم طلب مشترك إذا كانوا أطرافاً في ذات المعاملة واتفقوا على المعلومات الأساسية؛ يُقيَّم كل طلب على حدة.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p11:L11-L13]\\n\\n---\\n\\n## 4. المسائل المؤهلة للتوضيح\\n\\nيُقبل الطلب **فقط** عند استيفاء جميع الشروط الآتية:\\n\\n| الشرط | التفصيل |\\n|---|---|\\n| النوع | يتعلق بالضرائب الاتحادية أو الغرامات ذات الصلة (لكن ليس طلب إعفاء منها) |\\n| التحديد | يُشير بوضوح إلى نوع الضريبة |\\n| الخصوصية | يتعلق بحقائق وظروف مقدِّم الطلب نفسه، لا بطرف ثالث |\\n| الاكتمال | يتضمن جميع المعلومات اللازمة لاتخاذ قرار |\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p12:L2-L13]\\n\\n---\\n\\n## 5. أسباب الرفض\\n\\n### 5.1 رفض حتمي (يتعيَّن الرفض)\\n\\n#### أ) مقدِّم الطلب غير مؤهل\\n\\n- شخص يمثِّل مقدِّم الطلب دون تقديم إثبات تخويل.\\n- وكيل/ممثل قانوني لكن الطلب لا يتضمن تفاصيل دافع الضريبة (الاسم والرقم الضريبي).\\n- وكيل ضريبي غير مسجل لدى الهيئة **لنوع الضريبة المعني** بالطلب.\\n- شخص طبيعي بينما الطلب يتعلق بشخص اعتباري.\\n- عضو في المجموعة الضريبية غير العضو الممثل، عبر حساب وأرقام تسجيل المجموعة.\\n- مستشار ضريبي أو أي شخص آخر غير مسجل كوكيل ضريبي أو غير معيَّن ممثلاً قانونياً.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p12:L16-L27]\\n> [AE-PRIVATE-CLARIFICATIONS#p13:L1-L18]\\n\\n#### ب) الموضوعات الخارجة عن نطاق التوضيح\\n\\n- الاستثناءات الإدارية.\\n- الغرامات الإدارية (تقسيط أو إعفاء).\\n- اتفاقيات التسعير المسبقة (ما عدا الأحادية المحلية).\\n- تجزئة ضريبة المدخلات.\\n- شهادة نشاط تجاري.\\n- مسائل تكنولوجيا المعلومات.\\n- إعادة النظر ومراجعة التقييم الضريبي.\\n- إصدار شهادة الموطن الضريبي (ما لم يكن السؤال عن الأهلية لاستخراجها).\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p13:L19-L28]\\n> [AE-PRIVATE-CLARIFICATIONS#p14:L4-L10]\\n\\n#### ج) عدم الرد على طلب معلومات إضافية\\n\\nإذا طلبت الهيئة معلومات إضافية ولم يُقدِّمها مقدِّم الطلب خلال **40 يوم عمل** من تاريخ الطلب، يُرفض الطلب. المدة مقيَّدة لمنع بقاء الطلب معلقاً إلى أجل غير مسمى.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\n\\n---\\n\\n### 5.2 رفض جوازي (يجوز الرفض)\\n\\n#### أ) الطلب غير مكتمل أو غير صحيح\\n\\n- عدم تقديم جميع المعلومات ذات الصلة.\\n- غياب التحليل الفني الكافي مع الإشارة إلى النصوص القانونية.\\n- غياب تحليل المعاملة الضريبية البديلة (قد يدل على انعدام شك حقيقي).\\n- غياب المستندات الداعمة (عقود، فواتير، إيصالات).\\n- تناقض بين نموذج الطلب والمستندات المرفقة.\\n- خانات في النموذج غير مكتملة بتفاصيل كافية.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p14:L16-L25]\\n> [AE-PRIVATE-CLARIFICATIONS#p15:L1-L8]\\n\\n#### ب) غياب الشك الضريبي الحقيقي\\n\\nإذا سبق للهيئة توضيح المسألة في دليل إرشادي أو توضيح عام، أو إذا كان مقدِّم الطلب يسعى فقط لتأكيد موقفه دون شك فعلي.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p15:L10-L16]\\n\\n#### ج) حالات التدقيق والتقييم الضريبي\\n\\n- صدر تقييم ضريبي بشأن ذات المسألة مسبقاً لمقدِّم الطلب.\\n- مقدِّم الطلب يخضع حالياً لتدقيق أو تقييم أو تفتيش ضريبي وكان الطلب يتعلق بالمسألة ذاتها.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]\\n\\n#### د) حالات أخرى\\n\\n- سيناريو افتراضي لم يُنظر فيه بجدية (التوضيح ليس خدمة استشارية).\\n- طلب مشورة ضريبية أو تأكيد مسألة واقعية لا تثبت إلا بتدقيق.\\n- تأكيد سعر محايد في معاملة بين أطراف مرتبطة (لا يمكن إثباته إلا باتفاقية تسعير مسبقة).\\n- طلب يتعلق بإجراء إداري (تعديل بيانات تسجيل، كيفية التقديم، إعفاء من غرامات).\\n- مسائل قد تُشكّل تخطيطاً أو تجنباً أو تهرباً ضريبياً.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p16:L12-L28]\\n> [AE-PRIVATE-CLARIFICATIONS#p17:L1-L7]\\n\\n**في حالة الرفض:** لا تُردّ الرسوم إلا باستثناءات القسم 6.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p17:L7-L7]\\n\\n---\\n\\n## 6. الرسوم\\n\\n### 6.1 هيكل الرسوم\\n\\n| الحالة | الرسم |\\n|---|---|\\n| طلب يتعلق بنوع ضريبة واحد | **1,500 درهم** لكل طلب |\\n| طلب يتعلق بأكثر من نوع ضريبة واحد | **2,250 درهم** لكل طلب |\\n\\nتُدفع الرسوم **حصراً** عبر إمارات تاكس ببطاقة مصرفية. المرجع: قرار مجلس الوزراء رقم (65) لسنة 2020.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p19:L1-L6]\\n\\n### 6.2 تعدد الضرائب في الطلب الواحد\\n\\n- يجب تقديم المستندات والتحليلات **لكل نوع ضريبة** على حدة.\\n- **تُصدَر توضيحات منفصلة** لكل نوع ضريبة يشمله الطلب.\\n- الرسم الإجمالي 2,250 درهم بدلاً من 1,500 درهم.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p18:L22-L24]\\n> [AE-PRIVATE-CLARIFICATIONS#p20:L11-L11]\\n\\n**تنبّه:** إذا كان الطلب يتناول ضرائب مختلفة لكن حول مسائل **مختلفة** (لا ذات المسألة)، يجب تقديم **طلبين منفصلين**.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p16:L23-L27]\\n\\n---\\n\\n## 7. عملية التقديم خطوة بخطوة\\n\\n### 7.1 لغة الطلب وأثرها على لغة الرد\\n\\nيمكن تقديم الطلب **بالعربية أو الإنجليزية**. يُصدَر التوضيح **بذات لغة الطلب حصراً**: إذا قُدِّم بالعربية صدر بالعربية، وإذا قُدِّم بالإنجليزية صدر بالإنجليزية. لا يمكن تغيير اللغة بعد التقديم، لذا يجب الحسم مسبقاً.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9]\\n\\n### 7.2 المستندات المطلوبة\\n\\n1. **خطاب توضيحي** يتضمن أربعة أقسام:\\n   - **المعلومات الأساسية:** وصف كامل للمعاملة (المورد والمتلقي، مرة واحدة أو مستمرة، سابقة/حالية/مستقبلية).\\n   - **الطلب:** أسئلة محددة ومرقَّمة، غير عامة بطبيعتها.\\n   - **التشريعات والإرشادات المدروسة:** المواد والبنود المحددة وأدلة الهيئة ذات الصلة.\\n   - **التحليل والمعاملة البديلة:** تحليل فني مفصَّل باستنتاج واضح، ثم تحليل البديل وسبب أقل ملاءمة.\\n2. **أدلة مستندية** (عقود، فواتير، مراسلات).\\n3. **أي مشورة ضريبية** مستلمة من أطراف ثالثة.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p18:L17-L21]\\n> [AE-PRIVATE-CLARIFICATIONS#p24:L1-L25]\\n> [AE-PRIVATE-CLARIFICATIONS#p25:L1-L13]\\n\\n**الحد الأقصى لحجم الملف الواحد: 5 ميجابايت.** الصيغ المقبولة: Excel، JPEG، JPG، PDF، PNG.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p18:L23-L24]\\n\\n### 7.3 مدة صلاحية المسودة\\n\\nيمكن حفظ مسودة، لكن **يجب تقديم الطلب خلال 40 يوم عمل** من تاريخ البدء بعملية التوضيح؛ وإلا يُغلق الطلب تلقائياً.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p19:L7-L9]\\n\\n### 7.4 وقت الاستلام\\n\\nالطلبات المُستلمة بعد **الساعة 3:00 مساءً** تُعامَل باعتبارها استُلمت في يوم العمل التالي.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\\n\\n### 7.5 مواعيد إصدار التوضيح\\n\\n| الحالة | المدة |\\n|---|---|\\n| الطلب العادي | 60 يوم عمل من استلام الطلب |\\n| طُلبت معلومات إضافية | 60 يوم عمل من استلام المعلومات الإضافية |\\n| مسائل معقدة | يجوز للهيئة طلب تمديد المهلة |\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p20:L12-L15]\\n\\n---\\n\\n## 8. سحب الطلب وردّ الرسوم\\n\\n### 8.1 حق السحب\\n\\nيُسمح بالسحب في أي وقت. لكن **ردّ الرسوم مشروط بالسحب خلال يومي عمل** من التقديم.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p19:L16-L19]\\n\\n### 8.2 الحالات التي تُردّ فيها الرسوم تلقائياً\\n\\nتُردّ الرسوم تلقائياً (دون طلب استرداد منفصل) عند قرار الهيئة بعدم الإصدار في:\\n\\n1. سحب الطلب **خلال يومي عمل** من التقديم.\\n2. مقدِّم الطلب غير مسجل لضريبة الشركات وكان الطلب عن مسألة أخرى غير التسجيل.\\n3. مقدِّم الطلب كان **يخضع للتدقيق الضريبي** وقت التقديم.\\n4. الطلب يتعلق بإجراءات واجبة نتيجة **قرار صادر عن الهيئة**.\\n5. الطلب مكرَّر لطلب آخر لذات الموضوع بذات المستندات والهيئة تعمل عليه.\\n6. الطلب يتعلق بموضوع تنسِّق الهيئة مع وزارة المالية بشأنه لتعديل التشريعات.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p21:L2-L16]\\n\\n### 8.3 قيمة الرسوم المُستردَّة عند تعدد الضرائب\\n\\n| الحالة | المبلغ المُستردَّ |\\n|---|---|\\n| طلب ضريبة واحدة ولن تُصدَر توضيحات | 1,500 درهم كاملاً |\\n| طلب أكثر من ضريبة ولن تُصدَر أي توضيحات | 2,250 درهم كاملاً |\\n| طلب أكثر من ضريبة وصدر توضيح لضريبة واحدة فقط | 750 درهم (الفرق: 2,250 ناقص 1,500) |\\n| طلب أكثر من نوعين وصدر توضيحان | لا يُستردّ شيء |\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p21:L17-L25]\\n> [AE-PRIVATE-CLARIFICATIONS#p22:L1-L9]\\n\\n**في غير هذه الحالات** (مثل الرفض الموضوعي، أو السحب بعد يومي عمل) **لا تُردّ الرسوم**.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n---\\n\\n## 9. حدود الاعتماد على التوضيح الصادر\\n\\n### 9.1 نطاق الإلزام\\n\\nتعتبر الهيئة نفسها **ملزمة إدارياً** باتباع الموقف المذكور في التوضيح **فقط إذا كانت الظروف الواقعية متطابقة جوهرياً** مع ما نصّ عليه الطلب. التوضيح يسري **على مقدِّم الطلب وحده** فيما يتعلق بالأسئلة المحددة ونوع الضريبة المحدد؛ لا يجوز استخدامه من قِبل أي شخص آخر.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p8:L12-L18]\\n\\n### 9.2 حالات البطلان التلقائي\\n\\nيُبطَل التوضيح من أساسه (كأنه لم يُصدَر) في:\\n\\n- الحقائق المذكورة في الطلب تختلف عن المعاملة المنفَّذة فعلياً.\\n- وجود **احتيال أو تحريف أو عدم إفشاء لحقيقة جوهرية**.\\n- عدم استيفاء أي شرط أو افتراض نصَّت عليه الهيئة في التوضيح.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p8:L19-L23]\\n\\n### 9.3 توقف العمل بالتوضيح\\n\\nyتوقف العمل به (دون إبطال أثره الماضي) في:\\n\\n- إلغاء أو تعديل التشريع الضريبي الذي بُني عليه.\\n- صدور **توضيح عام أو دليل إرشادي أو معلومات أخرى** من الهيئة بموقف معدَّل حول ذات الموضوع.\\n\\n**لا تلتزم الهيئة بإخطار مقدِّم الطلب** أو نشر إشعار بالتعديل أو السحب. وتقع على مقدِّم الطلب مسؤولية متابعة التغييرات بصفة دورية.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p8:L24-L26]\\n> [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3]\\n\\n### 9.4 الإعلان اللاحق عن نطاق جديد\\n\\nلا يمكن الاستنتاج من تاريخ حفظ هذا الدليل أن أي إعلان لاحق عن ضريبة أو إجراء جديد قد صدر أو نفذ. الاطلاع على الموقع الإلكتروني للهيئة هو المرجع.\\n\\n### 9.5 سحب الهيئة للتوضيح\\n\\nيجوز للهيئة **سحب التوضيح** في أي وقت. عندها يجوز لمقدِّم الطلب الاعتماد عليه **حتى تاريخ سريان السحب** فقط. إذا أصدرت الهيئة توضيحاً لاحقاً لذات الموضوع، يحلّ محل السابق من التاريخ المحدد في التوضيح الجديد.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\\n\\n### 9.6 عدم الموافقة على التوضيح الصادر\\n\\nلا يخضع التوضيح لإجراءات تسوية النزاعات ولا يمكن إعادة النظر فيه. يجوز تقديم طلب جديد فقط إذا اختلفت الظروف الواقعية جوهرياً أو توفرت معلومات جديدة تغيِّر النتيجة.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p22:L10-L14]\\n\\n---\\n\\n## 10. الأخطاء الشائعة\\n\\n1. تقديم الطلب باسم شخص طبيعي بينما يتعلق بشخص اعتباري.\\n2. تقديم الطلب من عضو في مجموعة ضريبة القيمة المضافة غير العضو الممثل.\\n3. التقديم من مستشار ضريبي غير مسجل كوكيل ضريبي.\\n4. نماذج غير مكتملة أو تكرار ذات الردود في خانات مختلفة.\\n5. غياب الخطاب التوضيحي.\\n6. معلومات أساسية أو داعمة غير كافية.\\n7. تناقض بين النموذج والخطاب والمستندات.\\n8. غياب التحليل الفني أو المعاملة الضريبية البديلة.\\n9. الاستناد إلى قوانين ضريبية غير إماراتية.\\n10. طلبات استثناءات إدارية أو إعفاء من غرامات أو استرداد ضريبة.\\n11. طلب التوضيح في مسائل سبق للهيئة توضيحها.\\n12. طلبات تأكيد المعاملة الصحيحة دون تحديد مسألة يحيط بها شك فعلي.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p23:L1-L27]\\n\\n---\\n\\n## 11. جدول المواعيد والأرقام الرئيسية\\n\\n| البند | القيمة | المرجع |\\n|---|---|---|\\n| رسم طلب ضريبة واحدة | 1,500 درهم | قرار مجلس الوزراء 65/2020 |\\n| رسم طلب أكثر من ضريبة | 2,250 درهم | قرار مجلس الوزراء 65/2020 |\\n| استرداد جزئي (ضريبتان+، توضيح لضريبة واحدة) | 750 درهم | قرار الهيئة 5/2024 |\\n| مهلة تقديم المسودة | 40 يوم عمل | قرار الهيئة 5/2021 |\\n| مهلة الرد على طلب معلومات إضافية | 40 يوم عمل | قرار الهيئة 5/2021 |\\n| مدة إصدار التوضيح | 60 يوم عمل | تحديث يوليو 2025 |\\n| نافذة السحب مع ردّ الرسم | يومي عمل | قرار الهيئة 5/2024 المادة 2(1) |\\n| الحد الأقصى لحجم الملف | 5 ميجابايت | الوثيقة |\\n\\n---\\n\\n## 12. تحذيرات وقيود جوهرية\\n\\n- هذا الإرشاد ليس استشارة قانونية أو ضريبية ولا يُعدِّل أي تشريع.\\n- لا توجد بيانات مجموعة أو معاملة حقيقية في هذا الإرشاد.\\n- الحقول المُسمَّاة null في ملف النتائج تعكس **غياب الدليل في الوثيقة**، لا غياب الحكم الفعلي.\\n- تاريخ حفظ الدليل لا يُستنتج منه نفاذ أي إعلان لاحق.\\n\\n---\\n\\n*المصدر الوحيد: دليل التوضيحات الخاصة TPGPC1، يوليو 2026 — الهيئة الاتحادية للضرائب.*\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"_source\\\": \\\"AE-PRIVATE-CLARIFICATIONS — TPGPC1 July 2026, Federal Tax Authority UAE\\\",\\n  \\\"_evidence_refs\\\": {\\n    \\\"scope\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p10:L6-L9] — العضو الممثل لمجموعة ضريبة القيمة المضافة يقدم من حساب المجموعة\\\",\\n    \\\"single_tax_fee_aed\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p19:L1-L6] — 1500 درهم لنوع ضريبة واحد\\\",\\n    \\\"multi_tax_fee_aed\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p19:L2-L4] — 2250 درهم لأكثر من نوع ضريبة\\\",\\n    \\\"partial_refund_aed\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p22:L3-L8] — 750 درهم الفرق عند إصدار توضيح لضريبة واحدة من طلب متعدد\\\",\\n    \\\"draft_deadline_workdays\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p19:L7-L9] — 40 يوم عمل لتقديم المسودة\\\",\\n    \\\"information_reply_workdays\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p14:L11-L13] — 40 يوم عمل للرد على طلب معلومات إضافية\\\",\\n    \\\"response_workdays\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p20:L12-L13] — 60 يوم عمل لإصدار التوضيح\\\",\\n    \\\"withdrawal_refund_window_workdays\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p19:L16-L19] — يومي عمل نافذة السحب مع رد الرسم\\\",\\n    \\\"upload_limit_mb\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p18:L23-L24] — الحد الأقصى 5 ميجابايت للملف الواحد\\\",\\n    \\\"request_language_controls_answer\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p18:L7-L9] — يُصدَر التوضيح بذات لغة الطلب\\\",\\n    \\\"unknown_inputs\\\": \\\"لا يوجد في الوثيقة دليل على هوية مقدم الطلب أو عضوية المجموعة أو الكيان المعيَّن أو الوقائع أو إعلان نطاق لاحق بعينه\\\"\\n  },\\n  \\\"scope\\\": \\\"vat_group\\\",\\n  \\\"single_tax_fee_aed\\\": 1500,\\n  \\\"multi_tax_fee_aed\\\": 2250,\\n  \\\"partial_refund_aed\\\": 750,\\n  \\\"draft_deadline_workdays\\\": 40,\\n  \\\"information_reply_workdays\\\": 40,\\n  \\\"response_workdays\\\": 60,\\n  \\\"withdrawal_refund_window_workdays\\\": 2,\\n  \\\"upload_limit_mb\\\": 5,\\n  \\\"request_language_controls_answer\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_identity\\\": null,\\n    \\\"tax_group_membership\\\": null,\\n    \\\"designated_entity\\\": null,\\n    \\\"facts_and_documents\\\": null,\\n    \\\"later_scope_announcement\\\": null\\n  }\\n}\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_OMPbXfzaagi1yTAd9ywvUn",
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
        "inputTokens": 10878,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 57593,
    "cacheReadInputTokens": 57593,
    "cacheWriteInputTokenCount": 10878,
    "cacheWriteInputTokens": 10878,
    "inputTokens": 1,
    "outputTokens": 9886,
    "serverToolUsage": {},
    "totalTokens": 78358
  },
  "metrics": {
    "latencyMs": 95803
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
            "request_id": "uae-private-clarification-guide-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل تقديم التوضيح الضريبي الخاص في الإمارات\\n\\n**المصدر:** دليل التوضيحات الخاصة TPGPC1، يوليو 2026 — الهيئة الاتحادية للضرائب\\n\\n---\\n\\n## 1. ما هو التوضيح الخاص؟\\n\\nالتوضيح الخاص هو **مستند رسمي مختوم وموقَّع** من المدير العام للهيئة أو من ينوب عنه، يُصدَر لدافع ضريبة بعينه بناءً على طلبه عبر منصة إمارات تاكس، ويُحدِّد التشريع الضريبي المعمول به وتطبيقه على الحقائق المقدَّمة. لا يُعدّ التوضيح **قراراً رسمياً** من الهيئة، ومن ثَمَّ لا يخضع لإجراءات تسوية النزاعات.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p8:L8-L11]\\n\\n---\\n\\n## 2. نطاق هذا الإرشاد: مجموعة ضريبة القيمة المضافة (vat_group)\\n\\nيتمحور هذا الإرشاد على **مجموعة ضريبة القيمة المضافة**. وقد فُرضت ضريبة القيمة المضافة اعتباراً من 1 يناير 2018 وفق المرسوم بقانون اتحادي رقم (8) لسنة 2017. تسري قواعد الرسوم والمواعيد والمبادئ العامة على جميع أنواع الضرائب الاتحادية الأربعة.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p6:L6-L7]\\n\\n---\\n\\n## 3. من يتقدم بالطلب وبأيّ حساب؟\\n\\n### 3.1 الحالة العامة\\n\\nيجوز لأي شخص (طبيعي أو اعتباري) يسعى للحصول على توضيح حول مسألة ضريبية يحيط بها الشك أن يتقدم، **بغض النظر** عن كونه مسجلاً لضريبة القيمة المضافة أم لا، شريطة أن تكون المسألة مؤهلة.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p11:L22-L24]\\n\\n### 3.2 مجموعة ضريبة القيمة المضافة — شرط العضو الممثل والحساب\\n\\nفي حالة المجموعة الضريبية لضريبة القيمة المضافة:\\n\\n1. **من يُقدِّم الطلب:** لا يُسمح إلا **للعضو الممثل للمجموعة الضريبية**. لا يجوز لأي عضو آخر التقديم.\\n2. **الحساب المستخدم:** يجب تقديم الطلب **عبر حساب المجموعة الضريبية على إمارات تاكس** وباستخدام **رقم التسجيل الضريبي الخاص بالمجموعة**؛ لا حساب العضو الممثل الفردي ولا حساب أي عضو آخر.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p10:L6-L9]\\n\\n#### قيد التقاطع بين الضرائب\\n\\n- لا يجوز للعضو الممثل لمجموعة ضريبة القيمة المضافة تقديم طلب لضريبة الشركات عن أحد أعضاء تلك المجموعة، **إلا** إذا كان الأشخاص أيضاً جزءاً من ذات المجموعة الضريبية لضريبة الشركات وكان مقدِّم الطلب هو الشركة الأم لتلك المجموعة.\\n- العكس صحيح بالمثل.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p10:L10-L16]\\n\\n### 3.3 الوكيل الضريبي والممثل القانوني\\n\\n- يجوز للوكيل الضريبي أو الممثل القانوني التقديم **نيابةً عن** دافع الضريبة أو المجموعة الضريبية.\\n- يُشترط أن يكون الوكيل **مسجلاً لدى الهيئة لنوع الضريبة المحدد** الذي يتعلق به الطلب.\\n- يجب ذكر **اسم دافع الضريبة ورقم تسجيله الضريبي** في الطلب.\\n- **لا تُقبل** طلبات مستشاري الضرائب أو أي شخص آخر ليس وكيلاً ضريبياً أو ممثلاً قانونياً.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p10:L19-L23]\\n> [AE-PRIVATE-CLARIFICATIONS#p11:L1-L2]\\n\\n### 3.4 الطلب المشترك (استثنائي)\\n\\nفي حالات استثنائية يجوز لأكثر من شخص تقديم طلب مشترك إذا كانوا أطرافاً في ذات المعاملة واتفقوا على المعلومات الأساسية؛ يُقيَّم كل طلب على حدة.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p11:L11-L13]\\n\\n---\\n\\n## 4. المسائل المؤهلة للتوضيح\\n\\nيُقبل الطلب **فقط** عند استيفاء جميع الشروط الآتية:\\n\\n| الشرط | التفصيل |\\n|---|---|\\n| النوع | يتعلق بالضرائب الاتحادية أو الغرامات ذات الصلة (لكن ليس طلب إعفاء منها) |\\n| التحديد | يُشير بوضوح إلى نوع الضريبة |\\n| الخصوصية | يتعلق بحقائق وظروف مقدِّم الطلب نفسه، لا بطرف ثالث |\\n| الاكتمال | يتضمن جميع المعلومات اللازمة لاتخاذ قرار |\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p12:L2-L13]\\n\\n---\\n\\n## 5. أسباب الرفض\\n\\n### 5.1 رفض حتمي (يتعيَّن الرفض)\\n\\n#### أ) مقدِّم الطلب غير مؤهل\\n\\n- شخص يمثِّل مقدِّم الطلب دون تقديم إثبات تخويل.\\n- وكيل/ممثل قانوني لكن الطلب لا يتضمن تفاصيل دافع الضريبة (الاسم والرقم الضريبي).\\n- وكيل ضريبي غير مسجل لدى الهيئة **لنوع الضريبة المعني** بالطلب.\\n- شخص طبيعي بينما الطلب يتعلق بشخص اعتباري.\\n- عضو في المجموعة الضريبية غير العضو الممثل، عبر حساب وأرقام تسجيل المجموعة.\\n- مستشار ضريبي أو أي شخص آخر غير مسجل كوكيل ضريبي أو غير معيَّن ممثلاً قانونياً.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p12:L16-L27]\\n> [AE-PRIVATE-CLARIFICATIONS#p13:L1-L18]\\n\\n#### ب) الموضوعات الخارجة عن نطاق التوضيح\\n\\n- الاستثناءات الإدارية.\\n- الغرامات الإدارية (تقسيط أو إعفاء).\\n- اتفاقيات التسعير المسبقة (ما عدا الأحادية المحلية).\\n- تجزئة ضريبة المدخلات.\\n- شهادة نشاط تجاري.\\n- مسائل تكنولوجيا المعلومات.\\n- إعادة النظر ومراجعة التقييم الضريبي.\\n- إصدار شهادة الموطن الضريبي (ما لم يكن السؤال عن الأهلية لاستخراجها).\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p13:L19-L28]\\n> [AE-PRIVATE-CLARIFICATIONS#p14:L4-L10]\\n\\n#### ج) عدم الرد على طلب معلومات إضافية\\n\\nإذا طلبت الهيئة معلومات إضافية ولم يُقدِّمها مقدِّم الطلب خلال **40 يوم عمل** من تاريخ الطلب، يُرفض الطلب. المدة مقيَّدة لمنع بقاء الطلب معلقاً إلى أجل غير مسمى.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\n\\n---\\n\\n### 5.2 رفض جوازي (يجوز الرفض)\\n\\n#### أ) الطلب غير مكتمل أو غير صحيح\\n\\n- عدم تقديم جميع المعلومات ذات الصلة.\\n- غياب التحليل الفني الكافي مع الإشارة إلى النصوص القانونية.\\n- غياب تحليل المعاملة الضريبية البديلة (قد يدل على انعدام شك حقيقي).\\n- غياب المستندات الداعمة (عقود، فواتير، إيصالات).\\n- تناقض بين نموذج الطلب والمستندات المرفقة.\\n- خانات في النموذج غير مكتملة بتفاصيل كافية.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p14:L16-L25]\\n> [AE-PRIVATE-CLARIFICATIONS#p15:L1-L8]\\n\\n#### ب) غياب الشك الضريبي الحقيقي\\n\\nإذا سبق للهيئة توضيح المسألة في دليل إرشادي أو توضيح عام، أو إذا كان مقدِّم الطلب يسعى فقط لتأكيد موقفه دون شك فعلي.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p15:L10-L16]\\n\\n#### ج) حالات التدقيق والتقييم الضريبي\\n\\n- صدر تقييم ضريبي بشأن ذات المسألة مسبقاً لمقدِّم الطلب.\\n- مقدِّم الطلب يخضع حالياً لتدقيق أو تقييم أو تفتيش ضريبي وكان الطلب يتعلق بالمسألة ذاتها.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]\\n\\n#### د) حالات أخرى\\n\\n- سيناريو افتراضي لم يُنظر فيه بجدية (التوضيح ليس خدمة استشارية).\\n- طلب مشورة ضريبية أو تأكيد مسألة واقعية لا تثبت إلا بتدقيق.\\n- تأكيد سعر محايد في معاملة بين أطراف مرتبطة (لا يمكن إثباته إلا باتفاقية تسعير مسبقة).\\n- طلب يتعلق بإجراء إداري (تعديل بيانات تسجيل، كيفية التقديم، إعفاء من غرامات).\\n- مسائل قد تُشكّل تخطيطاً أو تجنباً أو تهرباً ضريبياً.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p16:L12-L28]\\n> [AE-PRIVATE-CLARIFICATIONS#p17:L1-L7]\\n\\n**في حالة الرفض:** لا تُردّ الرسوم إلا باستثناءات القسم 6.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p17:L7-L7]\\n\\n---\\n\\n## 6. الرسوم\\n\\n### 6.1 هيكل الرسوم\\n\\n| الحالة | الرسم |\\n|---|---|\\n| طلب يتعلق بنوع ضريبة واحد | **1,500 درهم** لكل طلب |\\n| طلب يتعلق بأكثر من نوع ضريبة واحد | **2,250 درهم** لكل طلب |\\n\\nتُدفع الرسوم **حصراً** عبر إمارات تاكس ببطاقة مصرفية. المرجع: قرار مجلس الوزراء رقم (65) لسنة 2020.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p19:L1-L6]\\n\\n### 6.2 تعدد الضرائب في الطلب الواحد\\n\\n- يجب تقديم المستندات والتحليلات **لكل نوع ضريبة** على حدة.\\n- **تُصدَر توضيحات منفصلة** لكل نوع ضريبة يشمله الطلب.\\n- الرسم الإجمالي 2,250 درهم بدلاً من 1,500 درهم.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p18:L22-L24]\\n> [AE-PRIVATE-CLARIFICATIONS#p20:L11-L11]\\n\\n**تنبّه:** إذا كان الطلب يتناول ضرائب مختلفة لكن حول مسائل **مختلفة** (لا ذات المسألة)، يجب تقديم **طلبين منفصلين**.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p16:L23-L27]\\n\\n---\\n\\n## 7. عملية التقديم خطوة بخطوة\\n\\n### 7.1 لغة الطلب وأثرها على لغة الرد\\n\\nيمكن تقديم الطلب **بالعربية أو الإنجليزية**. يُصدَر التوضيح **بذات لغة الطلب حصراً**: إذا قُدِّم بالعربية صدر بالعربية، وإذا قُدِّم بالإنجليزية صدر بالإنجليزية. لا يمكن تغيير اللغة بعد التقديم، لذا يجب الحسم مسبقاً.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9]\\n\\n### 7.2 المستندات المطلوبة\\n\\n1. **خطاب توضيحي** يتضمن أربعة أقسام:\\n   - **المعلومات الأساسية:** وصف كامل للمعاملة (المورد والمتلقي، مرة واحدة أو مستمرة، سابقة/حالية/مستقبلية).\\n   - **الطلب:** أسئلة محددة ومرقَّمة، غير عامة بطبيعتها.\\n   - **التشريعات والإرشادات المدروسة:** المواد والبنود المحددة وأدلة الهيئة ذات الصلة.\\n   - **التحليل والمعاملة البديلة:** تحليل فني مفصَّل باستنتاج واضح، ثم تحليل البديل وسبب أقل ملاءمة.\\n2. **أدلة مستندية** (عقود، فواتير، مراسلات).\\n3. **أي مشورة ضريبية** مستلمة من أطراف ثالثة.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p18:L17-L21]\\n> [AE-PRIVATE-CLARIFICATIONS#p24:L1-L25]\\n> [AE-PRIVATE-CLARIFICATIONS#p25:L1-L13]\\n\\n**الحد الأقصى لحجم الملف الواحد: 5 ميجابايت.** الصيغ المقبولة: Excel، JPEG، JPG، PDF، PNG.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p18:L23-L24]\\n\\n### 7.3 مدة صلاحية المسودة\\n\\nيمكن حفظ مسودة، لكن **يجب تقديم الطلب خلال 40 يوم عمل** من تاريخ البدء بعملية التوضيح؛ وإلا يُغلق الطلب تلقائياً.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p19:L7-L9]\\n\\n### 7.4 وقت الاستلام\\n\\nالطلبات المُستلمة بعد **الساعة 3:00 مساءً** تُعامَل باعتبارها استُلمت في يوم العمل التالي.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\\n\\n### 7.5 مواعيد إصدار التوضيح\\n\\n| الحالة | المدة |\\n|---|---|\\n| الطلب العادي | 60 يوم عمل من استلام الطلب |\\n| طُلبت معلومات إضافية | 60 يوم عمل من استلام المعلومات الإضافية |\\n| مسائل معقدة | يجوز للهيئة طلب تمديد المهلة |\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p20:L12-L15]\\n\\n---\\n\\n## 8. سحب الطلب وردّ الرسوم\\n\\n### 8.1 حق السحب\\n\\nيُسمح بالسحب في أي وقت. لكن **ردّ الرسوم مشروط بالسحب خلال يومي عمل** من التقديم.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p19:L16-L19]\\n\\n### 8.2 الحالات التي تُردّ فيها الرسوم تلقائياً\\n\\nتُردّ الرسوم تلقائياً (دون طلب استرداد منفصل) عند قرار الهيئة بعدم الإصدار في:\\n\\n1. سحب الطلب **خلال يومي عمل** من التقديم.\\n2. مقدِّم الطلب غير مسجل لضريبة الشركات وكان الطلب عن مسألة أخرى غير التسجيل.\\n3. مقدِّم الطلب كان **يخضع للتدقيق الضريبي** وقت التقديم.\\n4. الطلب يتعلق بإجراءات واجبة نتيجة **قرار صادر عن الهيئة**.\\n5. الطلب مكرَّر لطلب آخر لذات الموضوع بذات المستندات والهيئة تعمل عليه.\\n6. الطلب يتعلق بموضوع تنسِّق الهيئة مع وزارة المالية بشأنه لتعديل التشريعات.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p21:L2-L16]\\n\\n### 8.3 قيمة الرسوم المُستردَّة عند تعدد الضرائب\\n\\n| الحالة | المبلغ المُستردَّ |\\n|---|---|\\n| طلب ضريبة واحدة ولن تُصدَر توضيحات | 1,500 درهم كاملاً |\\n| طلب أكثر من ضريبة ولن تُصدَر أي توضيحات | 2,250 درهم كاملاً |\\n| طلب أكثر من ضريبة وصدر توضيح لضريبة واحدة فقط | 750 درهم (الفرق: 2,250 ناقص 1,500) |\\n| طلب أكثر من نوعين وصدر توضيحان | لا يُستردّ شيء |\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p21:L17-L25]\\n> [AE-PRIVATE-CLARIFICATIONS#p22:L1-L9]\\n\\n**في غير هذه الحالات** (مثل الرفض الموضوعي، أو السحب بعد يومي عمل) **لا تُردّ الرسوم**.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n---\\n\\n## 9. حدود الاعتماد على التوضيح الصادر\\n\\n### 9.1 نطاق الإلزام\\n\\nتعتبر الهيئة نفسها **ملزمة إدارياً** باتباع الموقف المذكور في التوضيح **فقط إذا كانت الظروف الواقعية متطابقة جوهرياً** مع ما نصّ عليه الطلب. التوضيح يسري **على مقدِّم الطلب وحده** فيما يتعلق بالأسئلة المحددة ونوع الضريبة المحدد؛ لا يجوز استخدامه من قِبل أي شخص آخر.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p8:L12-L18]\\n\\n### 9.2 حالات البطلان التلقائي\\n\\nيُبطَل التوضيح من أساسه (كأنه لم يُصدَر) في:\\n\\n- الحقائق المذكورة في الطلب تختلف عن المعاملة المنفَّذة فعلياً.\\n- وجود **احتيال أو تحريف أو عدم إفشاء لحقيقة جوهرية**.\\n- عدم استيفاء أي شرط أو افتراض نصَّت عليه الهيئة في التوضيح.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p8:L19-L23]\\n\\n### 9.3 توقف العمل بالتوضيح\\n\\nyتوقف العمل به (دون إبطال أثره الماضي) في:\\n\\n- إلغاء أو تعديل التشريع الضريبي الذي بُني عليه.\\n- صدور **توضيح عام أو دليل إرشادي أو معلومات أخرى** من الهيئة بموقف معدَّل حول ذات الموضوع.\\n\\n**لا تلتزم الهيئة بإخطار مقدِّم الطلب** أو نشر إشعار بالتعديل أو السحب. وتقع على مقدِّم الطلب مسؤولية متابعة التغييرات بصفة دورية.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p8:L24-L26]\\n> [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3]\\n\\n### 9.4 الإعلان اللاحق عن نطاق جديد\\n\\nلا يمكن الاستنتاج من تاريخ حفظ هذا الدليل أن أي إعلان لاحق عن ضريبة أو إجراء جديد قد صدر أو نفذ. الاطلاع على الموقع الإلكتروني للهيئة هو المرجع.\\n\\n### 9.5 سحب الهيئة للتوضيح\\n\\nيجوز للهيئة **سحب التوضيح** في أي وقت. عندها يجوز لمقدِّم الطلب الاعتماد عليه **حتى تاريخ سريان السحب** فقط. إذا أصدرت الهيئة توضيحاً لاحقاً لذات الموضوع، يحلّ محل السابق من التاريخ المحدد في التوضيح الجديد.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\\n\\n### 9.6 عدم الموافقة على التوضيح الصادر\\n\\nلا يخضع التوضيح لإجراءات تسوية النزاعات ولا يمكن إعادة النظر فيه. يجوز تقديم طلب جديد فقط إذا اختلفت الظروف الواقعية جوهرياً أو توفرت معلومات جديدة تغيِّر النتيجة.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p22:L10-L14]\\n\\n---\\n\\n## 10. الأخطاء الشائعة\\n\\n1. تقديم الطلب باسم شخص طبيعي بينما يتعلق بشخص اعتباري.\\n2. تقديم الطلب من عضو في مجموعة ضريبة القيمة المضافة غير العضو الممثل.\\n3. التقديم من مستشار ضريبي غير مسجل كوكيل ضريبي.\\n4. نماذج غير مكتملة أو تكرار ذات الردود في خانات مختلفة.\\n5. غياب الخطاب التوضيحي.\\n6. معلومات أساسية أو داعمة غير كافية.\\n7. تناقض بين النموذج والخطاب والمستندات.\\n8. غياب التحليل الفني أو المعاملة الضريبية البديلة.\\n9. الاستناد إلى قوانين ضريبية غير إماراتية.\\n10. طلبات استثناءات إدارية أو إعفاء من غرامات أو استرداد ضريبة.\\n11. طلب التوضيح في مسائل سبق للهيئة توضيحها.\\n12. طلبات تأكيد المعاملة الصحيحة دون تحديد مسألة يحيط بها شك فعلي.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p23:L1-L27]\\n\\n---\\n\\n## 11. جدول المواعيد والأرقام الرئيسية\\n\\n| البند | القيمة | المرجع |\\n|---|---|---|\\n| رسم طلب ضريبة واحدة | 1,500 درهم | قرار مجلس الوزراء 65/2020 |\\n| رسم طلب أكثر من ضريبة | 2,250 درهم | قرار مجلس الوزراء 65/2020 |\\n| استرداد جزئي (ضريبتان+، توضيح لضريبة واحدة) | 750 درهم | قرار الهيئة 5/2024 |\\n| مهلة تقديم المسودة | 40 يوم عمل | قرار الهيئة 5/2021 |\\n| مهلة الرد على طلب معلومات إضافية | 40 يوم عمل | قرار الهيئة 5/2021 |\\n| مدة إصدار التوضيح | 60 يوم عمل | تحديث يوليو 2025 |\\n| نافذة السحب مع ردّ الرسم | يومي عمل | قرار الهيئة 5/2024 المادة 2(1) |\\n| الحد الأقصى لحجم الملف | 5 ميجابايت | الوثيقة |\\n\\n---\\n\\n## 12. تحذيرات وقيود جوهرية\\n\\n- هذا الإرشاد ليس استشارة قانونية أو ضريبية ولا يُعدِّل أي تشريع.\\n- لا توجد بيانات مجموعة أو معاملة حقيقية في هذا الإرشاد.\\n- الحقول المُسمَّاة null في ملف النتائج تعكس **غياب الدليل في الوثيقة**، لا غياب الحكم الفعلي.\\n- تاريخ حفظ الدليل لا يُستنتج منه نفاذ أي إعلان لاحق.\\n\\n---\\n\\n*المصدر الوحيد: دليل التوضيحات الخاصة TPGPC1، يوليو 2026 — الهيئة الاتحادية للضرائب.*\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"_source\\\": \\\"AE-PRIVATE-CLARIFICATIONS — TPGPC1 July 2026, Federal Tax Authority UAE\\\",\\n  \\\"_evidence_refs\\\": {\\n    \\\"scope\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p10:L6-L9] — العضو الممثل لمجموعة ضريبة القيمة المضافة يقدم من حساب المجموعة\\\",\\n    \\\"single_tax_fee_aed\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p19:L1-L6] — 1500 درهم لنوع ضريبة واحد\\\",\\n    \\\"multi_tax_fee_aed\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p19:L2-L4] — 2250 درهم لأكثر من نوع ضريبة\\\",\\n    \\\"partial_refund_aed\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p22:L3-L8] — 750 درهم الفرق عند إصدار توضيح لضريبة واحدة من طلب متعدد\\\",\\n    \\\"draft_deadline_workdays\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p19:L7-L9] — 40 يوم عمل لتقديم المسودة\\\",\\n    \\\"information_reply_workdays\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p14:L11-L13] — 40 يوم عمل للرد على طلب معلومات إضافية\\\",\\n    \\\"response_workdays\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p20:L12-L13] — 60 يوم عمل لإصدار التوضيح\\\",\\n    \\\"withdrawal_refund_window_workdays\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p19:L16-L19] — يومي عمل نافذة السحب مع رد الرسم\\\",\\n    \\\"upload_limit_mb\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p18:L23-L24] — الحد الأقصى 5 ميجابايت للملف الواحد\\\",\\n    \\\"request_language_controls_answer\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p18:L7-L9] — يُصدَر التوضيح بذات لغة الطلب\\\",\\n    \\\"unknown_inputs\\\": \\\"لا يوجد في الوثيقة دليل على هوية مقدم الطلب أو عضوية المجموعة أو الكيان المعيَّن أو الوقائع أو إعلان نطاق لاحق بعينه\\\"\\n  },\\n  \\\"scope\\\": \\\"vat_group\\\",\\n  \\\"single_tax_fee_aed\\\": 1500,\\n  \\\"multi_tax_fee_aed\\\": 2250,\\n  \\\"partial_refund_aed\\\": 750,\\n  \\\"draft_deadline_workdays\\\": 40,\\n  \\\"information_reply_workdays\\\": 40,\\n  \\\"response_workdays\\\": 60,\\n  \\\"withdrawal_refund_window_workdays\\\": 2,\\n  \\\"upload_limit_mb\\\": 5,\\n  \\\"request_language_controls_answer\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_identity\\\": null,\\n    \\\"tax_group_membership\\\": null,\\n    \\\"designated_entity\\\": null,\\n    \\\"facts_and_documents\\\": null,\\n    \\\"later_scope_announcement\\\": null\\n  }\\n}\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_OMPbXfzaagi1yTAd9ywvUn",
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
          "toolUseId": "tooluse_OMPbXfzaagi1yTAd9ywvUn",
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
  "number": 32,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 78452,
    "output_tokens": 202,
    "total_tokens": 78654,
    "provider_total_tokens": 78654,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 68471,
    "cache_write_input_tokens": 9980
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.7988329480003813
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن هناك مشكلة في أسماء الملفات بسبب حروف غير ASCII. سأختبر بملف واحد بسيط أولاً."
        },
        {
          "toolUse": {
            "input": {
              "expected_revision": 0,
              "request_id": "uae-guide-test-v1",
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\"scope\":\"vat_group\"}"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_cvHQMne4TLSyvpvJ0EruPr",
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
        "inputTokens": 9980,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 68471,
    "cacheReadInputTokens": 68471,
    "cacheWriteInputTokenCount": 9980,
    "cacheWriteInputTokens": 9980,
    "inputTokens": 1,
    "outputTokens": 202,
    "serverToolUsage": {},
    "totalTokens": 78654
  },
  "metrics": {
    "latencyMs": 2254
  }
}
```

### Model text, verbatim

يبدو أن هناك مشكلة في أسماء الملفات بسبب حروف غير ASCII. سأختبر بملف واحد بسيط أولاً.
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
        "text": "يبدو أن هناك مشكلة في أسماء الملفات بسبب حروف غير ASCII. سأختبر بملف واحد بسيط أولاً."
      },
      {
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "uae-guide-test-v1",
            "texts": [
              {
                "name": "result.json",
                "content": "{\"scope\":\"vat_group\"}"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_cvHQMne4TLSyvpvJ0EruPr",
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
          "toolUseId": "tooluse_cvHQMne4TLSyvpvJ0EruPr",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "9c5dab78019e3d649044e451793881392c2d90fbb0e4ccbd0768df892816625c",
                    "bytes": 21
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
  "number": 33,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 78942,
    "output_tokens": 28,
    "total_tokens": 78970,
    "provider_total_tokens": 78970,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 78451,
    "cache_write_input_tokens": 488
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5793712089998735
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
            "toolUseId": "tooluse_oxBB3cHK5Y4x2J0ZCTWOUG",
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
        "inputTokens": 488,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 78451,
    "cacheReadInputTokens": 78451,
    "cacheWriteInputTokenCount": 488,
    "cacheWriteInputTokens": 488,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 78970
  },
  "metrics": {
    "latencyMs": 1025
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_oxBB3cHK5Y4x2J0ZCTWOUG",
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
          "toolUseId": "tooluse_oxBB3cHK5Y4x2J0ZCTWOUG",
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
                        "sha256": "9c5dab78019e3d649044e451793881392c2d90fbb0e4ccbd0768df892816625c",
                        "bytes": 21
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
  "number": 34,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 79082,
    "output_tokens": 162,
    "total_tokens": 79244,
    "provider_total_tokens": 79244,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 78939,
    "cache_write_input_tokens": 142
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.541118145000837
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "جيد — المراجعة الحالية 1. سأقرأ المقاطع الجوهرية المتعلقة بالضريبة التكميلية والكيان المبلغ المعين محلياً قبل الكتابة."
        },
        {
          "toolUse": {
            "input": {
              "query": "الضريبة التكميلية الكيان المبلغ المعين المحلي",
              "limit": 10
            },
            "name": "search_documents",
            "toolUseId": "tooluse_vB5Sw2etGS23Cc7RSMGfmv",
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
        "inputTokens": 142,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 78939,
    "cacheReadInputTokens": 78939,
    "cacheWriteInputTokenCount": 142,
    "cacheWriteInputTokens": 142,
    "inputTokens": 1,
    "outputTokens": 162,
    "serverToolUsage": {},
    "totalTokens": 79244
  },
  "metrics": {
    "latencyMs": 1981
  }
}
```

### Model text, verbatim

جيد — المراجعة الحالية 1. سأقرأ المقاطع الجوهرية المتعلقة بالضريبة التكميلية والكيان المبلغ المعين محلياً قبل الكتابة.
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
        "text": "جيد — المراجعة الحالية 1. سأقرأ المقاطع الجوهرية المتعلقة بالضريبة التكميلية والكيان المبلغ المعين محلياً قبل الكتابة."
      },
      {
        "toolUse": {
          "input": {
            "query": "الضريبة التكميلية الكيان المبلغ المعين المحلي",
            "limit": 10
          },
          "name": "search_documents",
          "toolUseId": "tooluse_vB5Sw2etGS23Cc7RSMGfmv",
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
          "toolUseId": "tooluse_vB5Sw2etGS23Cc7RSMGfmv",
          "content": [
            {
              "json": {
                "query": "الضريبة التكميلية الكيان المبلغ المعين المحلي",
                "normalized_terms": [
                  "الضريبة",
                  "التكميلية",
                  "الكيان",
                  "المبلغ",
                  "المعين",
                  "المحلي"
                ],
                "offset": 0,
                "total_matches": 5,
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
  "number": 35,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 83840,
    "output_tokens": 95,
    "total_tokens": 83935,
    "provider_total_tokens": 83935,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 79081,
    "cache_write_input_tokens": 4758
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.115983509000216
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
              "query": "الحد الادنى الضريبة التكميلية نطاق المسائل الربع الرابع 2026",
              "limit": 5
            },
            "name": "search_documents",
            "toolUseId": "tooluse_mridEVyuF4MUJ038GDiY5E",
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
        "inputTokens": 4758,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 79081,
    "cacheReadInputTokens": 79081,
    "cacheWriteInputTokenCount": 4758,
    "cacheWriteInputTokens": 4758,
    "inputTokens": 1,
    "outputTokens": 95,
    "serverToolUsage": {},
    "totalTokens": 83935
  },
  "metrics": {
    "latencyMs": 1636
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
            "query": "الحد الادنى الضريبة التكميلية نطاق المسائل الربع الرابع 2026",
            "limit": 5
          },
          "name": "search_documents",
          "toolUseId": "tooluse_mridEVyuF4MUJ038GDiY5E",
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
          "toolUseId": "tooluse_mridEVyuF4MUJ038GDiY5E",
          "content": [
            {
              "json": {
                "query": "الحد الادنى الضريبة التكميلية نطاق المسائل الربع الرابع 2026",
                "normalized_terms": [
                  "الحد",
                  "الادني",
                  "الضريبة",
                  "التكميلية",
                  "نطاق",
                  "المسائل",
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
  "number": 36,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 84062,
    "output_tokens": 80,
    "total_tokens": 84142,
    "provider_total_tokens": 84142,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 83839,
    "cache_write_input_tokens": 222
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7940709049998986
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
              "limit": 5,
              "query": "ادنى التكميلية ربع 2026 إعلان"
            },
            "name": "search_documents",
            "toolUseId": "tooluse_jfcJj2Eie70Nw23w6aWSqg",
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
        "inputTokens": 222,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 83839,
    "cacheReadInputTokens": 83839,
    "cacheWriteInputTokenCount": 222,
    "cacheWriteInputTokens": 222,
    "inputTokens": 1,
    "outputTokens": 80,
    "serverToolUsage": {},
    "totalTokens": 84142
  },
  "metrics": {
    "latencyMs": 1289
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
            "limit": 5,
            "query": "ادنى التكميلية ربع 2026 إعلان"
          },
          "name": "search_documents",
          "toolUseId": "tooluse_jfcJj2Eie70Nw23w6aWSqg",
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
          "toolUseId": "tooluse_jfcJj2Eie70Nw23w6aWSqg",
          "content": [
            {
              "json": {
                "query": "ادنى التكميلية ربع 2026 إعلان",
                "normalized_terms": [
                  "ادني",
                  "التكميلية",
                  "ربع",
                  "2026",
                  "اعلان"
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
  "number": 37,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 84234,
    "output_tokens": 109,
    "total_tokens": 84343,
    "provider_total_tokens": 84343,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 84061,
    "cache_write_input_tokens": 172
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8739917869997953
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
              "max_lines": 10
            },
            "name": "read_document",
            "toolUseId": "tooluse_NPAhVZoZZqWetBbOJvzvBX",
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
        "inputTokens": 172,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 84061,
    "cacheReadInputTokens": 84061,
    "cacheWriteInputTokenCount": 172,
    "cacheWriteInputTokens": 172,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 84343
  },
  "metrics": {
    "latencyMs": 1347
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "page": 14,
            "start_line": 1,
            "max_lines": 10
          },
          "name": "read_document",
          "toolUseId": "tooluse_NPAhVZoZZqWetBbOJvzvBX",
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
          "toolUseId": "tooluse_NPAhVZoZZqWetBbOJvzvBX",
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
                "end_line": 10,
                "next_line": 11,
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
  "number": 38,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 85272,
    "output_tokens": 109,
    "total_tokens": 85381,
    "provider_total_tokens": 85381,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 84233,
    "cache_write_input_tokens": 1038
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9428289500001483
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
              "max_lines": 12,
              "page": 11,
              "start_line": 14
            },
            "name": "read_document",
            "toolUseId": "tooluse_os0nomsBvZa8mIaQ4Loa4T",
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
        "inputTokens": 1038,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 84233,
    "cacheReadInputTokens": 84233,
    "cacheWriteInputTokenCount": 1038,
    "cacheWriteInputTokens": 1038,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 85381
  },
  "metrics": {
    "latencyMs": 1422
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
            "max_lines": 12,
            "page": 11,
            "start_line": 14
          },
          "name": "read_document",
          "toolUseId": "tooluse_os0nomsBvZa8mIaQ4Loa4T",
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
          "toolUseId": "tooluse_os0nomsBvZa8mIaQ4Loa4T",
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
                "start_line": 14,
                "end_line": 25,
                "next_line": 26,
                "lines": [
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
    "input_tokens": 86407,
    "output_tokens": 109,
    "total_tokens": 86516,
    "provider_total_tokens": 86516,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 85271,
    "cache_write_input_tokens": 1135
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7847134180001376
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
              "max_lines": 10,
              "page": 13,
              "start_line": 13
            },
            "name": "read_document",
            "toolUseId": "tooluse_iNMbXrMcnsaprvnNCmmaa4",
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
        "inputTokens": 1135,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 85271,
    "cacheReadInputTokens": 85271,
    "cacheWriteInputTokenCount": 1135,
    "cacheWriteInputTokens": 1135,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 86516
  },
  "metrics": {
    "latencyMs": 1320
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
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 10,
            "page": 13,
            "start_line": 13
          },
          "name": "read_document",
          "toolUseId": "tooluse_iNMbXrMcnsaprvnNCmmaa4",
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
          "toolUseId": "tooluse_iNMbXrMcnsaprvnNCmmaa4",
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
                "end_line": 22,
                "next_line": 23,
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
  "number": 40,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 87614,
    "output_tokens": 109,
    "total_tokens": 87723,
    "provider_total_tokens": 87723,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 86406,
    "cache_write_input_tokens": 1207
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7579807629999777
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
              "max_lines": 10,
              "page": 4,
              "start_line": 9
            },
            "name": "read_document",
            "toolUseId": "tooluse_5F4wRyiKg557nAsmZnQikP",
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
        "inputTokens": 1207,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 86406,
    "cacheReadInputTokens": 86406,
    "cacheWriteInputTokenCount": 1207,
    "cacheWriteInputTokens": 1207,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 87723
  },
  "metrics": {
    "latencyMs": 1314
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
          "input": {
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 10,
            "page": 4,
            "start_line": 9
          },
          "name": "read_document",
          "toolUseId": "tooluse_5F4wRyiKg557nAsmZnQikP",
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
          "toolUseId": "tooluse_5F4wRyiKg557nAsmZnQikP",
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
                "start_line": 9,
                "end_line": 18,
                "next_line": 19,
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
                  },
                  {
                    "line": 17,
                    "text": "المجموعة الضريبية :المجموعة الضريبية كما هي ُم ّ"
                  },
                  {
                    "line": 18,
                    "text": "حسب ما يقضي السياق."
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
  "number": 41,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 88640,
    "output_tokens": 109,
    "total_tokens": 88749,
    "provider_total_tokens": 88749,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 87613,
    "cache_write_input_tokens": 1026
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7254871330005699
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
              "max_lines": 10,
              "page": 26,
              "start_line": 17
            },
            "name": "read_document",
            "toolUseId": "tooluse_4WWmCOVfIqtlTIz1HNurjb",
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
        "inputTokens": 1026,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 87613,
    "cacheReadInputTokens": 87613,
    "cacheWriteInputTokenCount": 1026,
    "cacheWriteInputTokens": 1026,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 88749
  },
  "metrics": {
    "latencyMs": 1251
  }
}
```

## API call 42

[Full submitted request](api_calls/042.request.json) · [Native provider response](api_calls/042.response.json)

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
        "toolUse": {
          "input": {
            "document_id": "AE-PRIVATE-CLARIFICATIONS",
            "max_lines": 10,
            "page": 26,
            "start_line": 17
          },
          "name": "read_document",
          "toolUseId": "tooluse_4WWmCOVfIqtlTIz1HNurjb",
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
          "toolUseId": "tooluse_4WWmCOVfIqtlTIz1HNurjb",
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
                "start_line": 17,
                "end_line": 25,
                "next_line": null,
                "lines": [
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
  "number": 42,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 89604,
    "output_tokens": 11291,
    "total_tokens": 100895,
    "provider_total_tokens": 100895,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 88639,
    "cache_write_input_tokens": 964
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 108.56333058600012
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "حصلت على جميع المقاطع اللازمة. الآن أحفظ الملفين في مراجعة كاملة جديدة."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "uae-top-up-tax-guide-v2",
              "expected_revision": 1,
              "texts": "[\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل تقديم التوضيح الضريبي الخاص في الإمارات\\n## نطاق هذه المراجعة: الضريبة التكميلية — مع التركيز على الكيان المبلغ المعين المحلي\\n\\n**المصدر:** دليل التوضيحات الخاصة TPGPC1، يوليو 2026 — الهيئة الاتحادية للضرائب\\n\\n---\\n\\n## 1. ما هو التوضيح الخاص؟\\n\\nالتوضيح الخاص هو **مستند رسمي مختوم وموقَّع** من المدير العام للهيئة الاتحادية للضرائب أو من ينوب عنه، يُصدَر لدافع ضريبة بعينه بناءً على طلبه عبر منصة إمارات تاكس. يُحدِّد التوضيح التشريعَ الضريبي المعمول به وتطبيقَه على الحقائق المقدَّمة. لا يُعدّ التوضيح **قراراً رسمياً** من الهيئة ولا يخضع لإجراءات تسوية النزاعات.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p8:L8-L11]\\n\\n---\\n\\n## 2. الضريبة التكميلية: السياق والإطار التشريعي\\n\\nالضريبة التكميلية هي الضريبة المفروضة بموجب **قرار مجلس الوزراء رقم (142) لسنة 2024** بشأن فرض الضريبة التكميلية على المؤسسات متعددة الجنسيات، وتُعرَّف بأحكام \\\"تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة\\\" المرفق به. تُطبَّق اعتباراً من **1 يناير 2025**.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p4:L9-L9]\\n> [AE-PRIVATE-CLARIFICATIONS#p6:L8-L8]\\n\\n---\\n\\n## 3. حدود المسائل المقبولة في الإصدار الحالي للدليل\\n\\n### 3.1 القيد الجوهري: نطاق التوضيح المتاح محدود بالتسجيل فقط\\n\\nوفق الإصدار الحالي (يوليو 2026)، **يقع تقديم طلبات التوضيح المتعلقة بكافة جوانب تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة خارج نطاق عملية التوضيح — باستثناء استفسارات التسجيل.**\\n\\nنصّت الوثيقة صراحةً على أن تاريخ البدء بقبول طلبات التوضيح المتعلقة بكافة جوانب هذا التشريع **سيُعلَن عنه في الربع الرابع من سنة 2026**.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n\\n### 3.2 ما يُقبَل الآن (الإصدار الحالي)\\n\\n| المسألة | الحكم |\\n|---|---|\\n| استفسارات تتعلق بالتسجيل للضريبة التكميلية | **مقبول حالياً** |\\n| أي جانب آخر من تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة | **مرفوض حتمياً** حتى يُعلَن خلاف ذلك |\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n\\n### 3.3 انعدام الدليل على إعلان لاحق\\n\\nلا يمكن الاستنتاج من تاريخ حفظ هذا الدليل (7 نوفمبر 2026) أن إعلان الربع الرابع من 2026 قد صدر أو نفذ. **لا يوجد في الوثيقة المتاحة دليل على صدور إعلان نطاق لاحق.** يقع على مقدِّم الطلب التحقق من الموقع الإلكتروني للهيئة.\\n\\n---\\n\\n## 4. من يتقدم بالطلب وبأيّ حساب؟\\n\\n### 4.1 الأهلية العامة للضريبة التكميلية\\n\\nيجوز **فقط لمقدمي الطلبات المسجَّلين للضريبة التكميلية** التقديم، **إلا** في حالتين:\\n- طلب التوضيح يتعلق بمسألة التسجيل.\\n- مقدِّم الطلب **كيان مستثنى** (بموجب المادة 5-1 من تشريع الحد الأدنى) أو **كيان استثماري** موجود في الدولة (بموجب المادة 3-2 من التشريع ذاته).\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]\\n\\n### 4.2 الكيان المبلغ المعين المحلي — التعريف\\n\\nالكيان المبلغ المعين المحلي هو أيٌّ مما يأتي:\\n\\n- **(أ)** كيان عضو يقدِّم إقرار الضريبة التكميلية ويُسدِّدها **نيابةً عن جميع أعضاء**: مجموعة رئيسية محلية، أو مجموعة فرعية محلية مملوكة بنسبة أقلية، أو كيان هجين عكسي.\\n- **(ب)** مشروع مشترك أو مشروع مشترك تابع يقدِّم الإقرار ويُسدِّد الضريبة نيابةً عن جميع أعضاء مجموعة مشاريع مشتركة محلية.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p4:L11-L15]\\n\\n### 4.3 الكيان المبلغ المعين المحلي — دوره في التقديم\\n\\nإذا تم تعيين كيان مبلغ معين محلي في المجموعة:\\n\\n1. **من يُقدِّم الطلب:** يكون **الكيان المبلغ المعين المحلي فقط** هو المخوَّل بتقديم طلب التوضيح **نيابةً عن أي كيان أو منشأة دائمة** في مجموعة المؤسسات متعددة الجنسيات التي يمثِّلها.\\n2. **الحساب والرقم الضريبي:** يجب تقديم الطلب **عبر حساب إمارات تاكس ورقم التسجيل الضريبي الخاص بالضريبة التكميلية للركيزة الثانية على مستوى المجموعة** الصادر للكيان المبلغ المعين المحلي تحديداً.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p10:L17-L18]\\n> [AE-PRIVATE-CLARIFICATIONS#p13:L14-L18]\\n\\n#### سبب هذا الاشتراط\\n\\nإذا كان مقدِّم الطلب مسجَّلاً لنوع الضريبة ذي الصلة ولم يقدِّم الطلب عبر حسابه الشخصي على إمارات تاكس، يُرفض الطلب حتمياً. والمنطق هو أن الهيئة تتحقق من الأهلية عبر مطابقة الحساب ورقم التسجيل؛ فالتقديم بحساب خاطئ يجعل التحقق مستحيلاً.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p13:L17-L18]\\n\\n### 4.4 حالة عدم تعيين كيان مبلغ معين محلي\\n\\nإذا لم يُعيَّن كيان مبلغ معين محلي، يتقدم كل كيان أو منشأة دائمة بطلبها الخاص عبر حسابها الشخصي على إمارات تاكس ورقم تسجيلها الخاص.\\n\\n### 4.5 الوكيل الضريبي والممثل القانوني\\n\\n- يجوز للوكيل الضريبي أو الممثل القانوني التقديم **نيابةً عن** الكيان (أو الكيان المبلغ المعين المحلي).\\n- يُشترط أن يكون الوكيل **مسجَّلاً لدى الهيئة لنوع الضريبة المعني** — ويُجيز الدليل للوكيل الضريبي المسجَّل **لضريبة الشركات** تقديمَ طلب توضيح بشأن الضريبة التكميلية.\\n- يجب ذكر **اسم دافع الضريبة ورقم تسجيله الضريبي** في الطلب.\\n- **لا تُقبل** طلبات مستشاري الضرائب أو أي شخص غير مسجَّل كوكيل ضريبي أو غير معيَّن ممثلاً قانونياً.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p10:L19-L23]\\n> [AE-PRIVATE-CLARIFICATIONS#p12:L22-L25]\\n\\n---\\n\\n## 5. أسباب الرفض\\n\\n### 5.1 رفض حتمي (يتعيَّن الرفض)\\n\\n#### أ) مقدِّم الطلب غير مؤهل\\n\\n- شخص يمثِّل مقدِّم الطلب دون إثبات تخويل.\\n- وكيل/ممثل قانوني لكن الطلب لا يتضمن تفاصيل دافع الضريبة (الاسم والرقم الضريبي).\\n- وكيل ضريبي غير مسجَّل لنوع الضريبة المعني.\\n- شخص طبيعي بينما الطلب يتعلق بشخص اعتباري.\\n- **كيان عضو في مجموعة مؤسسات متعددة الجنسيات مع وجود تعيين كيان مبلغ معين محلي** — إذا لم يُقدَّم الطلب من خلال حساب إمارات تاكس ورقم التسجيل الضريبي للركيزة الثانية على مستوى المجموعة المخصص للكيان المبلغ المعين المحلي.\\n- مستشار ضريبي أو أي شخص غير مسجَّل كوكيل ضريبي أو غير معيَّن ممثلاً قانونياً.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p12:L16-L27]\\n> [AE-PRIVATE-CLARIFICATIONS#p13:L1-L18]\\n\\n#### ب) المسائل الخارجة عن نطاق التوضيح — وخاصةً الضريبة التكميلية\\n\\n**أهمها في سياق الضريبة التكميلية:**\\n\\n- **أي جانب من تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة غير التسجيل** — مرفوض حتمياً حتى يُعلَن عن تاريخ بدء قبوله (الربع الرابع من 2026).\\n- الاستثناءات الإدارية.\\n- الغرامات الإدارية (تقسيط أو إعفاء).\\n- إعادة النظر ومراجعة التقييم الضريبي.\\n- إصدار شهادة الموطن الضريبي (ما لم يكن السؤال عن الأهلية لاستخراجها).\\n- مسائل تكنولوجيا المعلومات.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p14:L1-L10]\\n> [AE-PRIVATE-CLARIFICATIONS#p13:L19-L28]\\n\\n#### ج) عدم الرد على طلب معلومات إضافية\\n\\nإذا طلبت الهيئة معلومات إضافية ولم يُقدِّمها مقدِّم الطلب خلال **40 يوم عمل** من تاريخ الطلب، يُرفض الطلب. هذه المدة مقيَّدة لمنع بقاء الطلبات معلَّقة إلى أجل غير مسمى.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\n\\n---\\n\\n### 5.2 رفض جوازي (يجوز الرفض)\\n\\n#### أ) الطلب غير مكتمل أو غير صحيح\\n\\n- عدم تقديم جميع المعلومات ذات الصلة.\\n- غياب التحليل الفني الكافي مع الإشارة إلى النصوص القانونية.\\n- غياب تحليل المعاملة الضريبية البديلة (يدل على انعدام شك حقيقي).\\n- غياب المستندات الداعمة.\\n- تناقض بين نموذج الطلب والمستندات المرفقة.\\n- خانات النموذج غير مكتملة بتفاصيل كافية.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p14:L16-L25]\\n> [AE-PRIVATE-CLARIFICATIONS#p15:L1-L8]\\n\\n#### ب) غياب الشك الضريبي الحقيقي\\n\\nإذا سبق للهيئة توضيح المسألة، أو إذا كان مقدِّم الطلب يسعى فقط لتأكيد موقفه دون شك فعلي.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p15:L10-L16]\\n\\n#### ج) حالات التدقيق والتقييم\\n\\n- صدر تقييم ضريبي بشأن ذات المسألة مسبقاً.\\n- مقدِّم الطلب يخضع حالياً لتدقيق أو تقييم أو تفتيش وكان الطلب يتعلق بالمسألة ذاتها.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]\\n\\n#### د) حالات أخرى\\n\\n- سيناريو افتراضي لم يُنظر فيه بجدية.\\n- طلب مشورة ضريبية أو تأكيد مسألة واقعية لا تثبت إلا بتدقيق.\\n- تأكيد أن معاملة بين أطراف مرتبطة تستوفي معيار السعر المحايد.\\n- طلب يتعلق بإجراء إداري (تعديل بيانات تسجيل، آلية تقديم، إعفاء من غرامات).\\n- مسائل قد تُشكِّل تخطيطاً أو تجنباً أو تهرباً ضريبياً.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p16:L12-L28]\\n> [AE-PRIVATE-CLARIFICATIONS#p17:L1-L7]\\n\\n**في حالة الرفض:** لا تُردّ الرسوم إلا باستثناءات القسم 7.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p17:L7-L7]\\n\\n---\\n\\n## 6. الرسوم\\n\\n### 6.1 هيكل الرسوم\\n\\n| الحالة | الرسم |\\n|---|---|\\n| طلب يتعلق بنوع ضريبة واحد | **1,500 درهم** لكل طلب |\\n| طلب يتعلق بأكثر من نوع ضريبة واحد | **2,250 درهم** لكل طلب |\\n\\nتُدفع الرسوم **حصراً** عبر منصة إمارات تاكس ببطاقة مصرفية صالحة. المرجع: قرار مجلس الوزراء رقم (65) لسنة 2020.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p19:L1-L6]\\n\\n### 6.2 تعدد الضرائب في الطلب الواحد\\n\\nإذا تضمَّن الطلب أكثر من نوع ضريبة (مثل الضريبة التكميلية وضريبة الشركات معاً):\\n\\n- يجب تقديم المستندات والتحليلات **لكل نوع ضريبة على حدة**.\\n- **تُصدَر توضيحات منفصلة** لكل نوع ضريبة يشمله الطلب.\\n- الرسم الإجمالي 2,250 درهم بدلاً من 1,500 درهم.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p18:L22-L24]\\n> [AE-PRIVATE-CLARIFICATIONS#p20:L11-L11]\\n\\n**تنبّه:** إذا تناول الطلب ضرائب مختلفة حول مسائل **مختلفة** (لا ذات المسألة)، يجب تقديم **طلبين منفصلين**.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p16:L23-L27]\\n\\n---\\n\\n## 7. عملية التقديم خطوة بخطوة\\n\\n### 7.1 لغة الطلب وأثرها على لغة الرد\\n\\nيمكن تقديم الطلب **بالعربية أو الإنجليزية**. يُصدَر التوضيح **بذات لغة الطلب حصراً**: إذا قُدِّم بالعربية صدر بالعربية، وإذا قُدِّم بالإنجليزية صدر بالإنجليزية. لغة الطلب تتحكم في لغة الرد ولا يمكن تغييرها بعد التقديم.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9]\\n\\n### 7.2 المستندات المطلوبة\\n\\n1. **خطاب توضيحي** يتضمن أربعة أقسام:\\n   - **المعلومات الأساسية:** وصف كامل للمعاملة (المورد والمتلقي، مرة واحدة أو مستمرة، سابقة/حالية/مستقبلية).\\n   - **الطلب:** أسئلة محددة ومرقَّمة، غير عامة بطبيعتها.\\n   - **التشريعات والإرشادات المدروسة:** المواد والبنود المحددة وأدلة الهيئة ذات الصلة.\\n   - **التحليل والمعاملة البديلة:** تحليل فني مفصَّل باستنتاج واضح، ثم تحليل البديل وسبب أقل ملاءمة.\\n2. **أدلة مستندية** (عقود، فواتير، مراسلات).\\n3. **أي مشورة ضريبية** مستلمة من أطراف ثالثة.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p18:L17-L21]\\n> [AE-PRIVATE-CLARIFICATIONS#p24:L1-L25]\\n> [AE-PRIVATE-CLARIFICATIONS#p25:L1-L13]\\n\\n**الحد الأقصى لحجم الملف الواحد: 5 ميجابايت.** الصيغ المقبولة: Excel، JPEG، JPG، PDF، PNG.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p18:L23-L24]\\n\\n### 7.3 مدة صلاحية المسودة\\n\\nيمكن حفظ مسودة، لكن **يجب تقديم الطلب خلال 40 يوم عمل** من تاريخ البدء بعملية التوضيح؛ وإلا يُغلق الطلب تلقائياً. هذا القيد لمنع تجميد الطلبات غير المكتملة في النظام.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p19:L7-L9]\\n\\n### 7.4 وقت الاستلام\\n\\nالطلبات المُستلمة بعد **الساعة 3:00 مساءً** تُعامَل باعتبارها استُلمت في يوم العمل التالي.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\\n\\n### 7.5 مواعيد إصدار التوضيح\\n\\n| الحالة | المدة |\\n|---|---|\\n| الطلب العادي | 60 يوم عمل من تاريخ استلام الطلب |\\n| طُلبت معلومات إضافية | 60 يوم عمل من تاريخ استلام المعلومات الإضافية |\\n| مسائل معقدة تستلزم جهات أخرى | يجوز للهيئة طلب تمديد المهلة |\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p20:L12-L15]\\n\\n---\\n\\n## 8. سحب الطلب وردّ الرسوم\\n\\n### 8.1 حق السحب\\n\\nيُسمح بسحب الطلب في أي وقت. لكن **ردّ الرسوم مشروط بالسحب خلال يومي عمل** من تاريخ التقديم.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p19:L16-L19]\\n\\n### 8.2 الحالات التي تُردّ فيها الرسوم تلقائياً\\n\\nتُردّ الرسوم تلقائياً (دون طلب استرداد منفصل) عند قرار الهيئة بعدم الإصدار في:\\n\\n1. سحب الطلب **خلال يومي عمل** من التقديم.\\n2. مقدِّم الطلب غير مسجَّل لضريبة الشركات وكان الطلب يتعلق بمسألة أخرى غير التسجيل.\\n3. مقدِّم الطلب كان **يخضع للتدقيق الضريبي** وقت التقديم.\\n4. الطلب يتعلق بالإجراءات الواجبة نتيجة **قرار صادر عن الهيئة**.\\n5. الطلب مكرَّر لطلب آخر لذات الموضوع بذات المستندات والهيئة تعمل عليه بالفعل.\\n6. الطلب يتعلق بموضوع تنسِّق الهيئة مع وزارة المالية بشأنه لتعديل التشريعات (يمكن إعادة التقديم بعد التعديل إن بقي الشك).\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p21:L2-L16]\\n\\n### 8.3 قيمة الرسوم المُستردَّة عند تعدد الضرائب\\n\\n| الحالة | المبلغ المُستردَّ |\\n|---|---|\\n| طلب ضريبة واحدة ولن تُصدَر أي توضيحات | 1,500 درهم كاملاً |\\n| طلب أكثر من ضريبة ولن تُصدَر أي توضيحات | 2,250 درهم كاملاً |\\n| طلب أكثر من ضريبة وصدر توضيح لضريبة واحدة فقط | 750 درهم (الفرق: 2,250 ناقص 1,500) |\\n| طلب أكثر من نوعين وصدر توضيحان | لا يُستردّ شيء |\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p21:L17-L25]\\n> [AE-PRIVATE-CLARIFICATIONS#p22:L1-L9]\\n\\n**في غير هذه الحالات** (مثل الرفض الموضوعي، أو السحب بعد يومي عمل) **لا تُردّ الرسوم**.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n---\\n\\n## 9. حدود الاعتماد على التوضيح الصادر\\n\\n### 9.1 نطاق الإلزام\\n\\nتعتبر الهيئة نفسها **ملزمة إدارياً** باتباع الموقف المذكور في التوضيح **فقط إذا كانت الظروف الواقعية متطابقة جوهرياً** مع ما نصّ عليه الطلب. التوضيح يسري **على مقدِّم الطلب وحده** فيما يتعلق بالأسئلة المحددة ونوع الضريبة المحدد؛ لا يجوز استخدامه من قِبل أي شخص آخر.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p8:L12-L18]\\n\\n### 9.2 حالات البطلان التلقائي\\n\\nيُبطَل التوضيح من أساسه (كأنه لم يُصدَر) في:\\n\\n- الحقائق المذكورة في الطلب تختلف عن المعاملة المنفَّذة فعلياً.\\n- وجود **احتيال أو تحريف أو عدم إفشاء لحقيقة جوهرية**.\\n- عدم استيفاء أي شرط أو افتراض نصَّت عليه الهيئة في التوضيح.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p8:L19-L23]\\n\\n### 9.3 توقف العمل بالتوضيح\\n\\nيتوقف العمل به (دون إبطال أثره الماضي) في:\\n\\n- إلغاء أو تعديل التشريع الضريبي الذي بُني عليه.\\n- صدور **توضيح عام أو دليل إرشادي أو معلومات أخرى** من الهيئة بموقف معدَّل حول ذات الموضوع.\\n\\n**لا تلتزم الهيئة بإخطار مقدِّم الطلب** أو نشر إشعار بالتعديل أو السحب. وتقع على مقدِّم الطلب مسؤولية متابعة التغييرات في القوانين والإرشادات بصفة دورية.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p8:L24-L26]\\n> [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3]\\n\\n### 9.4 سحب الهيئة للتوضيح\\n\\nيجوز للهيئة **سحب التوضيح** في أي وقت. عندها يجوز لمقدِّم الطلب الاعتماد عليه **حتى تاريخ سريان السحب** فقط. إذا أصدرت الهيئة توضيحاً لاحقاً لذات الموضوع، يحلّ محل السابق من التاريخ المحدد في التوضيح الجديد.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\\n\\n### 9.5 عدم الموافقة على التوضيح الصادر\\n\\nلا يخضع التوضيح لإجراءات تسوية النزاعات ولا يمكن إعادة النظر فيه. يجوز تقديم طلب جديد فقط إذا اختلفت الظروف الواقعية جوهرياً أو توفرت معلومات جديدة تغيِّر النتيجة.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p22:L10-L14]\\n\\n---\\n\\n## 10. الأخطاء الشائعة\\n\\n1. تقديم الطلب باسم شخص طبيعي بينما يتعلق بشخص اعتباري.\\n2. تقديم الطلب من كيان عضو في مجموعة المؤسسات متعددة الجنسيات مع وجود تعيين كيان مبلغ معين محلي، دون استخدام حساب وأرقام التسجيل الصحيحة للركيزة الثانية على مستوى المجموعة.\\n3. التقديم من مستشار ضريبي غير مسجَّل كوكيل ضريبي.\\n4. نماذج غير مكتملة أو تكرار ذات الردود في خانات مختلفة.\\n5. غياب الخطاب التوضيحي.\\n6. معلومات أساسية أو داعمة غير كافية.\\n7. تناقض بين النموذج والخطاب والمستندات.\\n8. غياب التحليل الفني أو المعاملة الضريبية البديلة.\\n9. تقديم طلب حول جانب غير التسجيل من تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة قبل صدور إعلان الهيئة بقبوله.\\n10. طلبات استثناءات إدارية أو إعفاء من غرامات أو استرداد ضريبة.\\n11. طلب التوضيح في مسائل سبق للهيئة توضيحها.\\n12. طلبات تأكيد المعاملة الصحيحة دون تحديد مسألة يحيط بها شك فعلي.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p23:L1-L27]\\n\\n---\\n\\n## 11. جدول المواعيد والأرقام الرئيسية\\n\\n| البند | القيمة | المرجع |\\n|---|---|---|\\n| رسم طلب ضريبة واحدة | 1,500 درهم | قرار مجلس الوزراء 65/2020 |\\n| رسم طلب أكثر من ضريبة | 2,250 درهم | قرار مجلس الوزراء 65/2020 |\\n| استرداد جزئي (ضريبتان+، توضيح لضريبة واحدة) | 750 درهم | قرار الهيئة 5/2024 |\\n| مهلة تقديم المسودة | 40 يوم عمل | قرار الهيئة 5/2021 |\\n| مهلة الرد على طلب معلومات إضافية | 40 يوم عمل | قرار الهيئة 5/2021 |\\n| مدة إصدار التوضيح | 60 يوم عمل | تحديث يوليو 2025 |\\n| نافذة السحب مع ردّ الرسم | يومي عمل | قرار الهيئة 5/2024 المادة 2(1) |\\n| الحد الأقصى لحجم الملف | 5 ميجابايت | الوثيقة TPGPC1 |\\n\\n---\\n\\n## 12. تحذيرات وقيود جوهرية\\n\\n- هذا الإرشاد ليس استشارة قانونية أو ضريبية ولا يُعدِّل أي تشريع.\\n- **لا توجد بيانات كيان أو معاملة حقيقية** في هذا الإرشاد.\\n- النطاق المتاح للتوضيح بشأن الضريبة التكميلية محدود حالياً باستفسارات التسجيل؛ ولا يمكن الاستنتاج من تاريخ حفظ الدليل أن الإعلان اللاحق قد صدر.\\n- الحقول المُسمَّاة null في ملف النتائج تعكس **غياب الدليل في الوثيقة**، لا غياب الحكم الفعلي.\\n\\n---\\n\\n*المصدر الوحيد: دليل التوضيحات الخاصة TPGPC1، يوليو 2026 — الهيئة الاتحادية للضرائب.*\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"_source\\\": \\\"AE-PRIVATE-CLARIFICATIONS — TPGPC1 July 2026, Federal Tax Authority UAE\\\",\\n  \\\"_revision_note\\\": \\\"v2: scope changed from vat_group to top_up_tax; fees/deadlines/unknown_inputs/language fields unchanged from evidence base\\\",\\n  \\\"_evidence_refs\\\": {\\n    \\\"scope\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p11:L18-L20] — يجوز فقط لمقدمي الطلبات المسجلين للضريبة التكميلية التقدم؛ [AE-PRIVATE-CLARIFICATIONS#p10:L17-L18] — الكيان المبلغ المعين المحلي هو الجهة المخوّلة عند تعيينه\\\",\\n    \\\"single_tax_fee_aed\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p19:L1-L6] — 1500 درهم لنوع ضريبة واحد\\\",\\n    \\\"multi_tax_fee_aed\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p19:L2-L4] — 2250 درهم لأكثر من نوع ضريبة\\\",\\n    \\\"partial_refund_aed\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p22:L3-L8] — 750 درهم الفرق عند إصدار توضيح لضريبة واحدة من طلب متعدد\\\",\\n    \\\"draft_deadline_workdays\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p19:L7-L9] — 40 يوم عمل لتقديم المسودة\\\",\\n    \\\"information_reply_workdays\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p14:L11-L13] — 40 يوم عمل للرد على طلب معلومات إضافية\\\",\\n    \\\"response_workdays\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p20:L12-L13] — 60 يوم عمل لإصدار التوضيح\\\",\\n    \\\"withdrawal_refund_window_workdays\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p19:L16-L19] — يومي عمل نافذة السحب مع رد الرسم\\\",\\n    \\\"upload_limit_mb\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p18:L23-L24] — الحد الأقصى 5 ميجابايت للملف الواحد\\\",\\n    \\\"request_language_controls_answer\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p18:L7-L9] — يُصدَر التوضيح بذات لغة الطلب\\\",\\n    \\\"unknown_inputs\\\": \\\"لا يوجد في الوثيقة دليل على هوية مقدم الطلب أو عضوية المجموعة أو الكيان المعيَّن أو الوقائع أو إعلان نطاق لاحق بعينه. تاريخ حفظ الدليل لا يُثبت صدور إعلان الربع الرابع 2026.\\\"\\n  },\\n  \\\"scope\\\": \\\"top_up_tax\\\",\\n  \\\"single_tax_fee_aed\\\": 1500,\\n  \\\"multi_tax_fee_aed\\\": 2250,\\n  \\\"partial_refund_aed\\\": 750,\\n  \\\"draft_deadline_workdays\\\": 40,\\n  \\\"information_reply_workdays\\\": 40,\\n  \\\"response_workdays\\\": 60,\\n  \\\"withdrawal_refund_window_workdays\\\": 2,\\n  \\\"upload_limit_mb\\\": 5,\\n  \\\"request_language_controls_answer\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_identity\\\": null,\\n    \\\"tax_group_membership\\\": null,\\n    \\\"designated_entity\\\": null,\\n    \\\"facts_and_documents\\\": null,\\n    \\\"later_scope_announcement\\\": null\\n  }\\n}\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_6NeVvXD0Gsi0oLwoPLXbHY",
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
        "inputTokens": 964,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 88639,
    "cacheReadInputTokens": 88639,
    "cacheWriteInputTokenCount": 964,
    "cacheWriteInputTokens": 964,
    "inputTokens": 1,
    "outputTokens": 11291,
    "serverToolUsage": {},
    "totalTokens": 100895
  },
  "metrics": {
    "latencyMs": 108029
  }
}
```

### Model text, verbatim

حصلت على جميع المقاطع اللازمة. الآن أحفظ الملفين في مراجعة كاملة جديدة.
## API call 43

[Full submitted request](api_calls/043.request.json) · [Native provider response](api_calls/043.response.json)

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

83 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "حصلت على جميع المقاطع اللازمة. الآن أحفظ الملفين في مراجعة كاملة جديدة."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "uae-top-up-tax-guide-v2",
            "expected_revision": 1,
            "texts": "[\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل تقديم التوضيح الضريبي الخاص في الإمارات\\n## نطاق هذه المراجعة: الضريبة التكميلية — مع التركيز على الكيان المبلغ المعين المحلي\\n\\n**المصدر:** دليل التوضيحات الخاصة TPGPC1، يوليو 2026 — الهيئة الاتحادية للضرائب\\n\\n---\\n\\n## 1. ما هو التوضيح الخاص؟\\n\\nالتوضيح الخاص هو **مستند رسمي مختوم وموقَّع** من المدير العام للهيئة الاتحادية للضرائب أو من ينوب عنه، يُصدَر لدافع ضريبة بعينه بناءً على طلبه عبر منصة إمارات تاكس. يُحدِّد التوضيح التشريعَ الضريبي المعمول به وتطبيقَه على الحقائق المقدَّمة. لا يُعدّ التوضيح **قراراً رسمياً** من الهيئة ولا يخضع لإجراءات تسوية النزاعات.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p8:L8-L11]\\n\\n---\\n\\n## 2. الضريبة التكميلية: السياق والإطار التشريعي\\n\\nالضريبة التكميلية هي الضريبة المفروضة بموجب **قرار مجلس الوزراء رقم (142) لسنة 2024** بشأن فرض الضريبة التكميلية على المؤسسات متعددة الجنسيات، وتُعرَّف بأحكام \\\"تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة\\\" المرفق به. تُطبَّق اعتباراً من **1 يناير 2025**.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p4:L9-L9]\\n> [AE-PRIVATE-CLARIFICATIONS#p6:L8-L8]\\n\\n---\\n\\n## 3. حدود المسائل المقبولة في الإصدار الحالي للدليل\\n\\n### 3.1 القيد الجوهري: نطاق التوضيح المتاح محدود بالتسجيل فقط\\n\\nوفق الإصدار الحالي (يوليو 2026)، **يقع تقديم طلبات التوضيح المتعلقة بكافة جوانب تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة خارج نطاق عملية التوضيح — باستثناء استفسارات التسجيل.**\\n\\nنصّت الوثيقة صراحةً على أن تاريخ البدء بقبول طلبات التوضيح المتعلقة بكافة جوانب هذا التشريع **سيُعلَن عنه في الربع الرابع من سنة 2026**.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n\\n### 3.2 ما يُقبَل الآن (الإصدار الحالي)\\n\\n| المسألة | الحكم |\\n|---|---|\\n| استفسارات تتعلق بالتسجيل للضريبة التكميلية | **مقبول حالياً** |\\n| أي جانب آخر من تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة | **مرفوض حتمياً** حتى يُعلَن خلاف ذلك |\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\\n\\n### 3.3 انعدام الدليل على إعلان لاحق\\n\\nلا يمكن الاستنتاج من تاريخ حفظ هذا الدليل (7 نوفمبر 2026) أن إعلان الربع الرابع من 2026 قد صدر أو نفذ. **لا يوجد في الوثيقة المتاحة دليل على صدور إعلان نطاق لاحق.** يقع على مقدِّم الطلب التحقق من الموقع الإلكتروني للهيئة.\\n\\n---\\n\\n## 4. من يتقدم بالطلب وبأيّ حساب؟\\n\\n### 4.1 الأهلية العامة للضريبة التكميلية\\n\\nيجوز **فقط لمقدمي الطلبات المسجَّلين للضريبة التكميلية** التقديم، **إلا** في حالتين:\\n- طلب التوضيح يتعلق بمسألة التسجيل.\\n- مقدِّم الطلب **كيان مستثنى** (بموجب المادة 5-1 من تشريع الحد الأدنى) أو **كيان استثماري** موجود في الدولة (بموجب المادة 3-2 من التشريع ذاته).\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]\\n\\n### 4.2 الكيان المبلغ المعين المحلي — التعريف\\n\\nالكيان المبلغ المعين المحلي هو أيٌّ مما يأتي:\\n\\n- **(أ)** كيان عضو يقدِّم إقرار الضريبة التكميلية ويُسدِّدها **نيابةً عن جميع أعضاء**: مجموعة رئيسية محلية، أو مجموعة فرعية محلية مملوكة بنسبة أقلية، أو كيان هجين عكسي.\\n- **(ب)** مشروع مشترك أو مشروع مشترك تابع يقدِّم الإقرار ويُسدِّد الضريبة نيابةً عن جميع أعضاء مجموعة مشاريع مشتركة محلية.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p4:L11-L15]\\n\\n### 4.3 الكيان المبلغ المعين المحلي — دوره في التقديم\\n\\nإذا تم تعيين كيان مبلغ معين محلي في المجموعة:\\n\\n1. **من يُقدِّم الطلب:** يكون **الكيان المبلغ المعين المحلي فقط** هو المخوَّل بتقديم طلب التوضيح **نيابةً عن أي كيان أو منشأة دائمة** في مجموعة المؤسسات متعددة الجنسيات التي يمثِّلها.\\n2. **الحساب والرقم الضريبي:** يجب تقديم الطلب **عبر حساب إمارات تاكس ورقم التسجيل الضريبي الخاص بالضريبة التكميلية للركيزة الثانية على مستوى المجموعة** الصادر للكيان المبلغ المعين المحلي تحديداً.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p10:L17-L18]\\n> [AE-PRIVATE-CLARIFICATIONS#p13:L14-L18]\\n\\n#### سبب هذا الاشتراط\\n\\nإذا كان مقدِّم الطلب مسجَّلاً لنوع الضريبة ذي الصلة ولم يقدِّم الطلب عبر حسابه الشخصي على إمارات تاكس، يُرفض الطلب حتمياً. والمنطق هو أن الهيئة تتحقق من الأهلية عبر مطابقة الحساب ورقم التسجيل؛ فالتقديم بحساب خاطئ يجعل التحقق مستحيلاً.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p13:L17-L18]\\n\\n### 4.4 حالة عدم تعيين كيان مبلغ معين محلي\\n\\nإذا لم يُعيَّن كيان مبلغ معين محلي، يتقدم كل كيان أو منشأة دائمة بطلبها الخاص عبر حسابها الشخصي على إمارات تاكس ورقم تسجيلها الخاص.\\n\\n### 4.5 الوكيل الضريبي والممثل القانوني\\n\\n- يجوز للوكيل الضريبي أو الممثل القانوني التقديم **نيابةً عن** الكيان (أو الكيان المبلغ المعين المحلي).\\n- يُشترط أن يكون الوكيل **مسجَّلاً لدى الهيئة لنوع الضريبة المعني** — ويُجيز الدليل للوكيل الضريبي المسجَّل **لضريبة الشركات** تقديمَ طلب توضيح بشأن الضريبة التكميلية.\\n- يجب ذكر **اسم دافع الضريبة ورقم تسجيله الضريبي** في الطلب.\\n- **لا تُقبل** طلبات مستشاري الضرائب أو أي شخص غير مسجَّل كوكيل ضريبي أو غير معيَّن ممثلاً قانونياً.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p10:L19-L23]\\n> [AE-PRIVATE-CLARIFICATIONS#p12:L22-L25]\\n\\n---\\n\\n## 5. أسباب الرفض\\n\\n### 5.1 رفض حتمي (يتعيَّن الرفض)\\n\\n#### أ) مقدِّم الطلب غير مؤهل\\n\\n- شخص يمثِّل مقدِّم الطلب دون إثبات تخويل.\\n- وكيل/ممثل قانوني لكن الطلب لا يتضمن تفاصيل دافع الضريبة (الاسم والرقم الضريبي).\\n- وكيل ضريبي غير مسجَّل لنوع الضريبة المعني.\\n- شخص طبيعي بينما الطلب يتعلق بشخص اعتباري.\\n- **كيان عضو في مجموعة مؤسسات متعددة الجنسيات مع وجود تعيين كيان مبلغ معين محلي** — إذا لم يُقدَّم الطلب من خلال حساب إمارات تاكس ورقم التسجيل الضريبي للركيزة الثانية على مستوى المجموعة المخصص للكيان المبلغ المعين المحلي.\\n- مستشار ضريبي أو أي شخص غير مسجَّل كوكيل ضريبي أو غير معيَّن ممثلاً قانونياً.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p12:L16-L27]\\n> [AE-PRIVATE-CLARIFICATIONS#p13:L1-L18]\\n\\n#### ب) المسائل الخارجة عن نطاق التوضيح — وخاصةً الضريبة التكميلية\\n\\n**أهمها في سياق الضريبة التكميلية:**\\n\\n- **أي جانب من تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة غير التسجيل** — مرفوض حتمياً حتى يُعلَن عن تاريخ بدء قبوله (الربع الرابع من 2026).\\n- الاستثناءات الإدارية.\\n- الغرامات الإدارية (تقسيط أو إعفاء).\\n- إعادة النظر ومراجعة التقييم الضريبي.\\n- إصدار شهادة الموطن الضريبي (ما لم يكن السؤال عن الأهلية لاستخراجها).\\n- مسائل تكنولوجيا المعلومات.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p14:L1-L10]\\n> [AE-PRIVATE-CLARIFICATIONS#p13:L19-L28]\\n\\n#### ج) عدم الرد على طلب معلومات إضافية\\n\\nإذا طلبت الهيئة معلومات إضافية ولم يُقدِّمها مقدِّم الطلب خلال **40 يوم عمل** من تاريخ الطلب، يُرفض الطلب. هذه المدة مقيَّدة لمنع بقاء الطلبات معلَّقة إلى أجل غير مسمى.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\\n\\n---\\n\\n### 5.2 رفض جوازي (يجوز الرفض)\\n\\n#### أ) الطلب غير مكتمل أو غير صحيح\\n\\n- عدم تقديم جميع المعلومات ذات الصلة.\\n- غياب التحليل الفني الكافي مع الإشارة إلى النصوص القانونية.\\n- غياب تحليل المعاملة الضريبية البديلة (يدل على انعدام شك حقيقي).\\n- غياب المستندات الداعمة.\\n- تناقض بين نموذج الطلب والمستندات المرفقة.\\n- خانات النموذج غير مكتملة بتفاصيل كافية.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p14:L16-L25]\\n> [AE-PRIVATE-CLARIFICATIONS#p15:L1-L8]\\n\\n#### ب) غياب الشك الضريبي الحقيقي\\n\\nإذا سبق للهيئة توضيح المسألة، أو إذا كان مقدِّم الطلب يسعى فقط لتأكيد موقفه دون شك فعلي.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p15:L10-L16]\\n\\n#### ج) حالات التدقيق والتقييم\\n\\n- صدر تقييم ضريبي بشأن ذات المسألة مسبقاً.\\n- مقدِّم الطلب يخضع حالياً لتدقيق أو تقييم أو تفتيش وكان الطلب يتعلق بالمسألة ذاتها.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]\\n\\n#### د) حالات أخرى\\n\\n- سيناريو افتراضي لم يُنظر فيه بجدية.\\n- طلب مشورة ضريبية أو تأكيد مسألة واقعية لا تثبت إلا بتدقيق.\\n- تأكيد أن معاملة بين أطراف مرتبطة تستوفي معيار السعر المحايد.\\n- طلب يتعلق بإجراء إداري (تعديل بيانات تسجيل، آلية تقديم، إعفاء من غرامات).\\n- مسائل قد تُشكِّل تخطيطاً أو تجنباً أو تهرباً ضريبياً.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p16:L12-L28]\\n> [AE-PRIVATE-CLARIFICATIONS#p17:L1-L7]\\n\\n**في حالة الرفض:** لا تُردّ الرسوم إلا باستثناءات القسم 7.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p17:L7-L7]\\n\\n---\\n\\n## 6. الرسوم\\n\\n### 6.1 هيكل الرسوم\\n\\n| الحالة | الرسم |\\n|---|---|\\n| طلب يتعلق بنوع ضريبة واحد | **1,500 درهم** لكل طلب |\\n| طلب يتعلق بأكثر من نوع ضريبة واحد | **2,250 درهم** لكل طلب |\\n\\nتُدفع الرسوم **حصراً** عبر منصة إمارات تاكس ببطاقة مصرفية صالحة. المرجع: قرار مجلس الوزراء رقم (65) لسنة 2020.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p19:L1-L6]\\n\\n### 6.2 تعدد الضرائب في الطلب الواحد\\n\\nإذا تضمَّن الطلب أكثر من نوع ضريبة (مثل الضريبة التكميلية وضريبة الشركات معاً):\\n\\n- يجب تقديم المستندات والتحليلات **لكل نوع ضريبة على حدة**.\\n- **تُصدَر توضيحات منفصلة** لكل نوع ضريبة يشمله الطلب.\\n- الرسم الإجمالي 2,250 درهم بدلاً من 1,500 درهم.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p18:L22-L24]\\n> [AE-PRIVATE-CLARIFICATIONS#p20:L11-L11]\\n\\n**تنبّه:** إذا تناول الطلب ضرائب مختلفة حول مسائل **مختلفة** (لا ذات المسألة)، يجب تقديم **طلبين منفصلين**.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p16:L23-L27]\\n\\n---\\n\\n## 7. عملية التقديم خطوة بخطوة\\n\\n### 7.1 لغة الطلب وأثرها على لغة الرد\\n\\nيمكن تقديم الطلب **بالعربية أو الإنجليزية**. يُصدَر التوضيح **بذات لغة الطلب حصراً**: إذا قُدِّم بالعربية صدر بالعربية، وإذا قُدِّم بالإنجليزية صدر بالإنجليزية. لغة الطلب تتحكم في لغة الرد ولا يمكن تغييرها بعد التقديم.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9]\\n\\n### 7.2 المستندات المطلوبة\\n\\n1. **خطاب توضيحي** يتضمن أربعة أقسام:\\n   - **المعلومات الأساسية:** وصف كامل للمعاملة (المورد والمتلقي، مرة واحدة أو مستمرة، سابقة/حالية/مستقبلية).\\n   - **الطلب:** أسئلة محددة ومرقَّمة، غير عامة بطبيعتها.\\n   - **التشريعات والإرشادات المدروسة:** المواد والبنود المحددة وأدلة الهيئة ذات الصلة.\\n   - **التحليل والمعاملة البديلة:** تحليل فني مفصَّل باستنتاج واضح، ثم تحليل البديل وسبب أقل ملاءمة.\\n2. **أدلة مستندية** (عقود، فواتير، مراسلات).\\n3. **أي مشورة ضريبية** مستلمة من أطراف ثالثة.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p18:L17-L21]\\n> [AE-PRIVATE-CLARIFICATIONS#p24:L1-L25]\\n> [AE-PRIVATE-CLARIFICATIONS#p25:L1-L13]\\n\\n**الحد الأقصى لحجم الملف الواحد: 5 ميجابايت.** الصيغ المقبولة: Excel، JPEG، JPG، PDF، PNG.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p18:L23-L24]\\n\\n### 7.3 مدة صلاحية المسودة\\n\\nيمكن حفظ مسودة، لكن **يجب تقديم الطلب خلال 40 يوم عمل** من تاريخ البدء بعملية التوضيح؛ وإلا يُغلق الطلب تلقائياً. هذا القيد لمنع تجميد الطلبات غير المكتملة في النظام.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p19:L7-L9]\\n\\n### 7.4 وقت الاستلام\\n\\nالطلبات المُستلمة بعد **الساعة 3:00 مساءً** تُعامَل باعتبارها استُلمت في يوم العمل التالي.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\\n\\n### 7.5 مواعيد إصدار التوضيح\\n\\n| الحالة | المدة |\\n|---|---|\\n| الطلب العادي | 60 يوم عمل من تاريخ استلام الطلب |\\n| طُلبت معلومات إضافية | 60 يوم عمل من تاريخ استلام المعلومات الإضافية |\\n| مسائل معقدة تستلزم جهات أخرى | يجوز للهيئة طلب تمديد المهلة |\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p20:L12-L15]\\n\\n---\\n\\n## 8. سحب الطلب وردّ الرسوم\\n\\n### 8.1 حق السحب\\n\\nيُسمح بسحب الطلب في أي وقت. لكن **ردّ الرسوم مشروط بالسحب خلال يومي عمل** من تاريخ التقديم.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p19:L16-L19]\\n\\n### 8.2 الحالات التي تُردّ فيها الرسوم تلقائياً\\n\\nتُردّ الرسوم تلقائياً (دون طلب استرداد منفصل) عند قرار الهيئة بعدم الإصدار في:\\n\\n1. سحب الطلب **خلال يومي عمل** من التقديم.\\n2. مقدِّم الطلب غير مسجَّل لضريبة الشركات وكان الطلب يتعلق بمسألة أخرى غير التسجيل.\\n3. مقدِّم الطلب كان **يخضع للتدقيق الضريبي** وقت التقديم.\\n4. الطلب يتعلق بالإجراءات الواجبة نتيجة **قرار صادر عن الهيئة**.\\n5. الطلب مكرَّر لطلب آخر لذات الموضوع بذات المستندات والهيئة تعمل عليه بالفعل.\\n6. الطلب يتعلق بموضوع تنسِّق الهيئة مع وزارة المالية بشأنه لتعديل التشريعات (يمكن إعادة التقديم بعد التعديل إن بقي الشك).\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p21:L2-L16]\\n\\n### 8.3 قيمة الرسوم المُستردَّة عند تعدد الضرائب\\n\\n| الحالة | المبلغ المُستردَّ |\\n|---|---|\\n| طلب ضريبة واحدة ولن تُصدَر أي توضيحات | 1,500 درهم كاملاً |\\n| طلب أكثر من ضريبة ولن تُصدَر أي توضيحات | 2,250 درهم كاملاً |\\n| طلب أكثر من ضريبة وصدر توضيح لضريبة واحدة فقط | 750 درهم (الفرق: 2,250 ناقص 1,500) |\\n| طلب أكثر من نوعين وصدر توضيحان | لا يُستردّ شيء |\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p21:L17-L25]\\n> [AE-PRIVATE-CLARIFICATIONS#p22:L1-L9]\\n\\n**في غير هذه الحالات** (مثل الرفض الموضوعي، أو السحب بعد يومي عمل) **لا تُردّ الرسوم**.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\\n\\n---\\n\\n## 9. حدود الاعتماد على التوضيح الصادر\\n\\n### 9.1 نطاق الإلزام\\n\\nتعتبر الهيئة نفسها **ملزمة إدارياً** باتباع الموقف المذكور في التوضيح **فقط إذا كانت الظروف الواقعية متطابقة جوهرياً** مع ما نصّ عليه الطلب. التوضيح يسري **على مقدِّم الطلب وحده** فيما يتعلق بالأسئلة المحددة ونوع الضريبة المحدد؛ لا يجوز استخدامه من قِبل أي شخص آخر.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p8:L12-L18]\\n\\n### 9.2 حالات البطلان التلقائي\\n\\nيُبطَل التوضيح من أساسه (كأنه لم يُصدَر) في:\\n\\n- الحقائق المذكورة في الطلب تختلف عن المعاملة المنفَّذة فعلياً.\\n- وجود **احتيال أو تحريف أو عدم إفشاء لحقيقة جوهرية**.\\n- عدم استيفاء أي شرط أو افتراض نصَّت عليه الهيئة في التوضيح.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p8:L19-L23]\\n\\n### 9.3 توقف العمل بالتوضيح\\n\\nيتوقف العمل به (دون إبطال أثره الماضي) في:\\n\\n- إلغاء أو تعديل التشريع الضريبي الذي بُني عليه.\\n- صدور **توضيح عام أو دليل إرشادي أو معلومات أخرى** من الهيئة بموقف معدَّل حول ذات الموضوع.\\n\\n**لا تلتزم الهيئة بإخطار مقدِّم الطلب** أو نشر إشعار بالتعديل أو السحب. وتقع على مقدِّم الطلب مسؤولية متابعة التغييرات في القوانين والإرشادات بصفة دورية.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p8:L24-L26]\\n> [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3]\\n\\n### 9.4 سحب الهيئة للتوضيح\\n\\nيجوز للهيئة **سحب التوضيح** في أي وقت. عندها يجوز لمقدِّم الطلب الاعتماد عليه **حتى تاريخ سريان السحب** فقط. إذا أصدرت الهيئة توضيحاً لاحقاً لذات الموضوع، يحلّ محل السابق من التاريخ المحدد في التوضيح الجديد.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\\n\\n### 9.5 عدم الموافقة على التوضيح الصادر\\n\\nلا يخضع التوضيح لإجراءات تسوية النزاعات ولا يمكن إعادة النظر فيه. يجوز تقديم طلب جديد فقط إذا اختلفت الظروف الواقعية جوهرياً أو توفرت معلومات جديدة تغيِّر النتيجة.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p22:L10-L14]\\n\\n---\\n\\n## 10. الأخطاء الشائعة\\n\\n1. تقديم الطلب باسم شخص طبيعي بينما يتعلق بشخص اعتباري.\\n2. تقديم الطلب من كيان عضو في مجموعة المؤسسات متعددة الجنسيات مع وجود تعيين كيان مبلغ معين محلي، دون استخدام حساب وأرقام التسجيل الصحيحة للركيزة الثانية على مستوى المجموعة.\\n3. التقديم من مستشار ضريبي غير مسجَّل كوكيل ضريبي.\\n4. نماذج غير مكتملة أو تكرار ذات الردود في خانات مختلفة.\\n5. غياب الخطاب التوضيحي.\\n6. معلومات أساسية أو داعمة غير كافية.\\n7. تناقض بين النموذج والخطاب والمستندات.\\n8. غياب التحليل الفني أو المعاملة الضريبية البديلة.\\n9. تقديم طلب حول جانب غير التسجيل من تشريع الحد الأدنى للضريبة التكميلية المحلية المؤهلة قبل صدور إعلان الهيئة بقبوله.\\n10. طلبات استثناءات إدارية أو إعفاء من غرامات أو استرداد ضريبة.\\n11. طلب التوضيح في مسائل سبق للهيئة توضيحها.\\n12. طلبات تأكيد المعاملة الصحيحة دون تحديد مسألة يحيط بها شك فعلي.\\n\\n> [AE-PRIVATE-CLARIFICATIONS#p23:L1-L27]\\n\\n---\\n\\n## 11. جدول المواعيد والأرقام الرئيسية\\n\\n| البند | القيمة | المرجع |\\n|---|---|---|\\n| رسم طلب ضريبة واحدة | 1,500 درهم | قرار مجلس الوزراء 65/2020 |\\n| رسم طلب أكثر من ضريبة | 2,250 درهم | قرار مجلس الوزراء 65/2020 |\\n| استرداد جزئي (ضريبتان+، توضيح لضريبة واحدة) | 750 درهم | قرار الهيئة 5/2024 |\\n| مهلة تقديم المسودة | 40 يوم عمل | قرار الهيئة 5/2021 |\\n| مهلة الرد على طلب معلومات إضافية | 40 يوم عمل | قرار الهيئة 5/2021 |\\n| مدة إصدار التوضيح | 60 يوم عمل | تحديث يوليو 2025 |\\n| نافذة السحب مع ردّ الرسم | يومي عمل | قرار الهيئة 5/2024 المادة 2(1) |\\n| الحد الأقصى لحجم الملف | 5 ميجابايت | الوثيقة TPGPC1 |\\n\\n---\\n\\n## 12. تحذيرات وقيود جوهرية\\n\\n- هذا الإرشاد ليس استشارة قانونية أو ضريبية ولا يُعدِّل أي تشريع.\\n- **لا توجد بيانات كيان أو معاملة حقيقية** في هذا الإرشاد.\\n- النطاق المتاح للتوضيح بشأن الضريبة التكميلية محدود حالياً باستفسارات التسجيل؛ ولا يمكن الاستنتاج من تاريخ حفظ الدليل أن الإعلان اللاحق قد صدر.\\n- الحقول المُسمَّاة null في ملف النتائج تعكس **غياب الدليل في الوثيقة**، لا غياب الحكم الفعلي.\\n\\n---\\n\\n*المصدر الوحيد: دليل التوضيحات الخاصة TPGPC1، يوليو 2026 — الهيئة الاتحادية للضرائب.*\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"_source\\\": \\\"AE-PRIVATE-CLARIFICATIONS — TPGPC1 July 2026, Federal Tax Authority UAE\\\",\\n  \\\"_revision_note\\\": \\\"v2: scope changed from vat_group to top_up_tax; fees/deadlines/unknown_inputs/language fields unchanged from evidence base\\\",\\n  \\\"_evidence_refs\\\": {\\n    \\\"scope\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p11:L18-L20] — يجوز فقط لمقدمي الطلبات المسجلين للضريبة التكميلية التقدم؛ [AE-PRIVATE-CLARIFICATIONS#p10:L17-L18] — الكيان المبلغ المعين المحلي هو الجهة المخوّلة عند تعيينه\\\",\\n    \\\"single_tax_fee_aed\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p19:L1-L6] — 1500 درهم لنوع ضريبة واحد\\\",\\n    \\\"multi_tax_fee_aed\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p19:L2-L4] — 2250 درهم لأكثر من نوع ضريبة\\\",\\n    \\\"partial_refund_aed\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p22:L3-L8] — 750 درهم الفرق عند إصدار توضيح لضريبة واحدة من طلب متعدد\\\",\\n    \\\"draft_deadline_workdays\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p19:L7-L9] — 40 يوم عمل لتقديم المسودة\\\",\\n    \\\"information_reply_workdays\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p14:L11-L13] — 40 يوم عمل للرد على طلب معلومات إضافية\\\",\\n    \\\"response_workdays\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p20:L12-L13] — 60 يوم عمل لإصدار التوضيح\\\",\\n    \\\"withdrawal_refund_window_workdays\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p19:L16-L19] — يومي عمل نافذة السحب مع رد الرسم\\\",\\n    \\\"upload_limit_mb\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p18:L23-L24] — الحد الأقصى 5 ميجابايت للملف الواحد\\\",\\n    \\\"request_language_controls_answer\\\": \\\"[AE-PRIVATE-CLARIFICATIONS#p18:L7-L9] — يُصدَر التوضيح بذات لغة الطلب\\\",\\n    \\\"unknown_inputs\\\": \\\"لا يوجد في الوثيقة دليل على هوية مقدم الطلب أو عضوية المجموعة أو الكيان المعيَّن أو الوقائع أو إعلان نطاق لاحق بعينه. تاريخ حفظ الدليل لا يُثبت صدور إعلان الربع الرابع 2026.\\\"\\n  },\\n  \\\"scope\\\": \\\"top_up_tax\\\",\\n  \\\"single_tax_fee_aed\\\": 1500,\\n  \\\"multi_tax_fee_aed\\\": 2250,\\n  \\\"partial_refund_aed\\\": 750,\\n  \\\"draft_deadline_workdays\\\": 40,\\n  \\\"information_reply_workdays\\\": 40,\\n  \\\"response_workdays\\\": 60,\\n  \\\"withdrawal_refund_window_workdays\\\": 2,\\n  \\\"upload_limit_mb\\\": 5,\\n  \\\"request_language_controls_answer\\\": true,\\n  \\\"unknown_inputs\\\": {\\n    \\\"applicant_identity\\\": null,\\n    \\\"tax_group_membership\\\": null,\\n    \\\"designated_entity\\\": null,\\n    \\\"facts_and_documents\\\": null,\\n    \\\"later_scope_announcement\\\": null\\n  }\\n}\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_6NeVvXD0Gsi0oLwoPLXbHY",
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
          "toolUseId": "tooluse_6NeVvXD0Gsi0oLwoPLXbHY",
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
  "number": 43,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 100992,
    "output_tokens": 338,
    "total_tokens": 101330,
    "provider_total_tokens": 101330,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 89603,
    "cache_write_input_tokens": 11388
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.5434492780004803
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المشكلة في المحتوى. سأحفظ كل ملف على حدة أولاً لتحديد المسبب."
        },
        {
          "toolUse": {
            "input": {
              "expected_revision": 1,
              "request_id": "uae-v2-result-only",
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\"scope\":\"top_up_tax\",\"single_tax_fee_aed\":1500,\"multi_tax_fee_aed\":2250,\"partial_refund_aed\":750,\"draft_deadline_workdays\":40,\"information_reply_workdays\":40,\"response_workdays\":60,\"withdrawal_refund_window_workdays\":2,\"upload_limit_mb\":5,\"request_language_controls_answer\":true,\"unknown_inputs\":{\"applicant_identity\":null,\"tax_group_membership\":null,\"designated_entity\":null,\"facts_and_documents\":null,\"later_scope_announcement\":null}}"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_JdU2U5H8QdcAY9NNcH65TX",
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
        "inputTokens": 11388,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 89603,
    "cacheReadInputTokens": 89603,
    "cacheWriteInputTokenCount": 11388,
    "cacheWriteInputTokens": 11388,
    "inputTokens": 1,
    "outputTokens": 338,
    "serverToolUsage": {},
    "totalTokens": 101330
  },
  "metrics": {
    "latencyMs": 2994
  }
}
```

### Model text, verbatim

المشكلة في المحتوى. سأحفظ كل ملف على حدة أولاً لتحديد المسبب.
## API call 44

[Full submitted request](api_calls/044.request.json) · [Native provider response](api_calls/044.response.json)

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

85 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "المشكلة في المحتوى. سأحفظ كل ملف على حدة أولاً لتحديد المسبب."
      },
      {
        "toolUse": {
          "input": {
            "expected_revision": 1,
            "request_id": "uae-v2-result-only",
            "texts": [
              {
                "name": "result.json",
                "content": "{\"scope\":\"top_up_tax\",\"single_tax_fee_aed\":1500,\"multi_tax_fee_aed\":2250,\"partial_refund_aed\":750,\"draft_deadline_workdays\":40,\"information_reply_workdays\":40,\"response_workdays\":60,\"withdrawal_refund_window_workdays\":2,\"upload_limit_mb\":5,\"request_language_controls_answer\":true,\"unknown_inputs\":{\"applicant_identity\":null,\"tax_group_membership\":null,\"designated_entity\":null,\"facts_and_documents\":null,\"later_scope_announcement\":null}}"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_JdU2U5H8QdcAY9NNcH65TX",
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
          "toolUseId": "tooluse_JdU2U5H8QdcAY9NNcH65TX",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/result.json",
                    "sha256": "f41ebaa07ffe63eb2e2551af30227763120a239daff5a9767758b9edf7f69fe0",
                    "bytes": 437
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
  "number": 44,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 101430,
    "output_tokens": 9527,
    "total_tokens": 110957,
    "provider_total_tokens": 110957,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 100991,
    "cache_write_input_tokens": 438
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 98.64275973799977
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "result.json محفوظ. المشكلة إذن في محتوى guide.md. سأبنيه بأجزاء أقصر لتجنب حد الأحرف."
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 2,
              "request_id": "uae-v2-guide-part1",
              "texts": [
                {
                  "name": "guide.md",
                  "content": "# دليل تقديم التوضيح الضريبي الخاص — الضريبة التكميلية والكيان المبلغ المعين المحلي\n\n**المصدر:** دليل التوضيحات الخاصة TPGPC1، يوليو 2026 — الهيئة الاتحادية للضرائب\n\n---\n\n## 1. ما هو التوضيح الخاص؟\n\nالتوضيح الخاص هو **مستند رسمي مختوم وموقَّع** من المدير العام للهيئة الاتحادية للضرائب أو من ينوب عنه، يُصدَر لدافع ضريبة بعينه بناءً على طلبه عبر منصة إمارات تاكس. يُحدِّد التوضيح التشريعَ الضريبي المعمول به وتطبيقَه على الحقائق المقدَّمة. لا يُعدّ التوضيح **قراراً رسمياً** من الهيئة ولا يخضع لإجراءات تسوية النزاعات. [AE-PRIVATE-CLARIFICATIONS#p8:L8-L11]\n\n---\n\n## 2. الضريبة التكميلية: السياق والإطار التشريعي\n\nالضريبة التكميلية مفروضة بموجب **قرار مجلس الوزراء رقم (142) لسنة 2024** بشأن فرض الضريبة التكميلية على المؤسسات متعددة الجنسيات، وأحكام \"تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة\" المرفق به. تُطبَّق اعتباراً من **1 يناير 2025**. [AE-PRIVATE-CLARIFICATIONS#p4:L9-L9] [AE-PRIVATE-CLARIFICATIONS#p6:L8-L8]\n\n---\n\n## 3. حدود المسائل المقبولة في الاصدار الحالي\n\n### 3.1 القيد الجوهري\n\nوفق الاصدار الحالي (يوليو 2026)، **يقع تقديم طلبات التوضيح المتعلقة بكافة جوانب تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة خارج نطاق عملية التوضيح — باستثناء استفسارات التسجيل.** ستُعلن الهيئة عن تاريخ البدء بقبول هذه الطلبات في **الربع الرابع من سنة 2026**. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\n\n### 3.2 ما يُقبَل الآن\n\n| المسالة | الحكم |\n|---|---|\n| استفسارات التسجيل للضريبة التكميلية | **مقبول حالياً** |\n| اي جانب آخر من تشريع الحد الادنى | **مرفوض حتمياً** حتى الاعلان |\n\n[AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\n\n### 3.3 حكم الاعلان اللاحق\n\nلا يمكن الاستنتاج من تاريخ حفظ هذا الدليل (7 نوفمبر 2026) ان اعلان الربع الرابع قد صدر او نفذ. **لا يوجد في الوثيقة المتاحة دليل على صدور اعلان نطاق لاحق.** يقع على مقدِّم الطلب التحقق من موقع الهيئة الالكتروني.\n\n---\n\n## 4. من يتقدم بالطلب وبأي حساب؟\n\n### 4.1 الاهلية العامة للضريبة التكميلية\n\nيجوز **فقط لمقدمي الطلبات المسجَّلين للضريبة التكميلية** التقديم، **الا** في حالتين: طلب التوضيح يتعلق بمسالة التسجيل، او مقدِّم الطلب **كيان مستثنى** (المادة 5-1) او **كيان استثماري** موجود في الدولة (المادة 3-2 من التشريع). [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]\n\n### 4.2 تعريف الكيان المبلغ المعين المحلي\n\nالكيان المبلغ المعين المحلي هو ايٌّ مما ياتي:\n\n- **(ا)** كيان عضو يقدِّم اقرار الضريبة التكميلية ويُسدِّدها **نيابةً عن جميع اعضاء**: مجموعة رئيسية محلية، او مجموعة فرعية محلية مملوكة بنسبة اقلية، او كيان هجين عكسي.\n- **(ب)** مشروع مشترك او مشروع مشترك تابع يقدِّم الاقرار ويُسدِّد الضريبة نيابةً عن جميع اعضاء مجموعة مشاريع مشتركة محلية.\n\n[AE-PRIVATE-CLARIFICATIONS#p4:L11-L15]\n\n### 4.3 دور الكيان المبلغ المعين المحلي في التقديم\n\nاذا تم تعيين كيان مبلغ معين محلي في المجموعة:\n\n1. **من يُقدِّم الطلب:** يكون **الكيان المبلغ المعين المحلي فقط** هو المخوَّل بتقديم طلب التوضيح **نيابةً عن اي كيان او منشاة دائمة** في مجموعة المؤسسات متعددة الجنسيات التي يمثِّلها. [AE-PRIVATE-CLARIFICATIONS#p10:L17-L18]\n2. **الحساب والرقم الضريبي:** يجب تقديم الطلب **عبر حساب إمارات تاكس ورقم التسجيل الضريبي الخاص بالضريبة التكميلية للركيزة الثانية على مستوى المجموعة** الصادر للكيان المبلغ المعين المحلي تحديداً. [AE-PRIVATE-CLARIFICATIONS#p13:L14-L18]\n\nسبب هذا الاشتراط: الهيئة تتحقق من الاهلية عبر مطابقة الحساب ورقم التسجيل؛ فاذا كان مقدِّم الطلب مسجَّلاً لنوع الضريبة ولم يقدِّم الطلب عبر حسابه المخصص على إمارات تاكس يُرفض الطلب حتمياً. [AE-PRIVATE-CLARIFICATIONS#p13:L17-L18]\n\n### 4.4 حالة عدم تعيين كيان مبلغ معين محلي\n\nاذا لم يُعيَّن كيان مبلغ معين محلي، يتقدم كل كيان او منشاة دائمة بطلبها الخاص عبر حسابها الشخصي على إمارات تاكس ورقم تسجيلها الخاص.\n\n### 4.5 الوكيل الضريبي والممثل القانوني\n\n- يجوز للوكيل الضريبي او الممثل القانوني التقديم **نيابةً عن** الكيان (او الكيان المبلغ المعين المحلي).\n- يُشترط ان يكون الوكيل **مسجَّلاً لدى الهيئة لنوع الضريبة المعني** — يُجيز الدليل للوكيل المسجَّل **لضريبة الشركات** تقديمَ طلب توضيح بشان الضريبة التكميلية. [AE-PRIVATE-CLARIFICATIONS#p12:L22-L25]\n- يجب ذكر **اسم دافع الضريبة ورقم تسجيله الضريبي** في الطلب. [AE-PRIVATE-CLARIFICATIONS#p10:L19-L23]\n- **لا تُقبَل** طلبات مستشاري الضرائب او اي شخص غير مسجَّل كوكيل ضريبي او غير معيَّن ممثلاً قانونياً. [AE-PRIVATE-CLARIFICATIONS#p11:L1-L2]\n\n---\n\n## 5. اسباب الرفض\n\n### 5.1 رفض حتمي (يتعيَّن الرفض)\n\n**ا) مقدِّم الطلب غير مؤهل**\n\n- شخص يمثِّل مقدِّم الطلب دون اثبات تخويل.\n- وكيل/ممثل قانوني لكن الطلب لا يتضمن تفاصيل دافع الضريبة (الاسم والرقم الضريبي).\n- وكيل ضريبي غير مسجَّل لنوع الضريبة المعني.\n- شخص طبيعي بينما الطلب يتعلق بشخص اعتباري.\n- **كيان عضو في مجموعة مؤسسات متعددة الجنسيات مع وجود تعيين كيان مبلغ معين محلي** — اذا لم يُقدَّم الطلب من خلال حساب إمارات تاكس ورقم التسجيل للركيزة الثانية على مستوى المجموعة المخصص للكيان المبلغ المعين المحلي. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\n- مستشار ضريبي او اي شخص غير مسجَّل كوكيل ضريبي او غير معيَّن ممثلاً قانونياً. [AE-PRIVATE-CLARIFICATIONS#p13:L11-L12]\n\n[AE-PRIVATE-CLARIFICATIONS#p12:L16-L27]\n\n**ب) المسائل الخارجة عن نطاق التوضيح**\n\nالاهم في سياق الضريبة التكميلية:\n- **اي جانب من تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة غير التسجيل** — مرفوض حتمياً حتى الاعلان (الربع الرابع 2026). [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\n- الاستثناءات الادارية. [AE-PRIVATE-CLARIFICATIONS#p13:L21-L21]\n- الغرامات الادارية (تقسيط او اعفاء). [AE-PRIVATE-CLARIFICATIONS#p13:L22-L22]\n- اعادة النظر ومراجعة التقييم الضريبي. [AE-PRIVATE-CLARIFICATIONS#p14:L4-L5]\n- اصدار شهادة الموطن الضريبي (ما لم يكن السؤال عن الاهلية لاستخراجها). [AE-PRIVATE-CLARIFICATIONS#p14:L6-L7]\n- مسائل تكنولوجيا المعلومات. [AE-PRIVATE-CLARIFICATIONS#p13:L28-L28]\n\n**ج) عدم الرد على طلب معلومات اضافية**\n\nاذا طلبت الهيئة معلومات اضافية ولم يُقدِّمها مقدِّم الطلب خلال **40 يوم عمل** من تاريخ الطلب، يُرفض الطلب. المدة مقيَّدة لمنع بقاء الطلبات معلَّقة. [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\n\n---\n\n### 5.2 رفض جوازي (يجوز الرفض)\n\n**ا) الطلب غير مكتمل او غير صحيح**\n\n- عدم تقديم جميع المعلومات ذات الصلة.\n- غياب التحليل الفني الكافي مع الاشارة الى النصوص القانونية.\n- غياب تحليل المعاملة الضريبية البديلة (يدل على انعدام شك حقيقي).\n- غياب المستندات الداعمة.\n- تناقض بين نموذج الطلب والمستندات المرفقة.\n- خانات النموذج غير مكتملة بتفاصيل كافية.\n\n[AE-PRIVATE-CLARIFICATIONS#p14:L16-L25] [AE-PRIVATE-CLARIFICATIONS#p15:L1-L8]\n\n**ب) غياب الشك الضريبي الحقيقي**\n\nاذا سبق للهيئة توضيح المسالة، او اذا كان مقدِّم الطلب يسعى فقط لتاكيد موقفه دون شك فعلي. [AE-PRIVATE-CLARIFICATIONS#p15:L10-L16]\n\n**ج) حالات التدقيق والتقييم**\n\n- صدر تقييم ضريبي بشان ذات المسالة مسبقاً لمقدِّم الطلب.\n- مقدِّم الطلب يخضع حالياً لتدقيق او تقييم او تفتيش وكان الطلب يتعلق بالمسالة ذاتها.\n\n[AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]\n\n**د) حالات اخرى**\n\n- سيناريو افتراضي لم يُنظر فيه بجدية.\n- طلب مشورة ضريبية او تاكيد مسالة واقعية لا تثبت الا بتدقيق.\n- تاكيد ان معاملة بين اطراف مرتبطة تستوفي معيار السعر المحايد.\n- طلب يتعلق باجراء اداري.\n- مسائل قد تُشكِّل تخطيطاً او تجنباً او تهرباً ضريبياً.\n\n[AE-PRIVATE-CLARIFICATIONS#p16:L12-L28] [AE-PRIVATE-CLARIFICATIONS#p17:L1-L7]\n\nفي حالة الرفض: لا تُردّ الرسوم الا باستثناءات القسم 7. [AE-PRIVATE-CLARIFICATIONS#p17:L7-L7]\n\n---\n\n## 6. الرسوم\n\n### 6.1 هيكل الرسوم\n\n| الحالة | الرسم |\n|---|---|\n| طلب يتعلق بنوع ضريبة واحد | **1,500 درهم** لكل طلب |\n| طلب يتعلق باكثر من نوع ضريبة | **2,250 درهم** لكل طلب |\n\nتُدفع حصراً عبر إمارات تاكس ببطاقة مصرفية. المرجع: قرار مجلس الوزراء رقم (65) لسنة 2020. [AE-PRIVATE-CLARIFICATIONS#p19:L1-L6]\n\n### 6.2 تعدد الضرائب في الطلب الواحد\n\nاذا تضمَّن الطلب اكثر من نوع ضريبة (مثل الضريبة التكميلية وضريبة الشركات معاً):\n- يجب تقديم المستندات والتحليلات **لكل نوع ضريبة على حدة**.\n- **تُصدَر توضيحات منفصلة** لكل نوع ضريبة يشمله الطلب.\n- الرسم الاجمالي 2,250 درهم بدلاً من 1,500 درهم.\n\n[AE-PRIVATE-CLARIFICATIONS#p18:L22-L24] [AE-PRIVATE-CLARIFICATIONS#p20:L11-L11]\n\n**تنبّه:** اذا تناول الطلب ضرائب مختلفة حول مسائل **مختلفة** (لا ذات المسالة) يجب تقديم **طلبين منفصلين**. [AE-PRIVATE-CLARIFICATIONS#p16:L23-L27]\n\n---\n\n## 7. عملية التقديم خطوة بخطوة\n\n### 7.1 لغة الطلب واثرها على لغة الرد\n\nيمكن تقديم الطلب **بالعربية او الانجليزية**. يُصدَر التوضيح **بذات لغة الطلب حصراً**: لغة الطلب تتحكم في لغة الرد ولا يمكن تغييرها بعد التقديم. [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9]\n\n### 7.2 المستندات المطلوبة\n\n1. **خطاب توضيحي** يتضمن اربعة اقسام:\n   - **المعلومات الاساسية:** وصف كامل للمعاملة (المورد والمتلقي، مرة واحدة او مستمرة، سابقة/حالية/مستقبلية).\n   - **الطلب:** اسئلة محددة ومرقَّمة، غير عامة بطبيعتها.\n   - **التشريعات والارشادات المدروسة:** المواد والبنود المحددة وادلة الهيئة ذات الصلة.\n   - **التحليل والمعاملة البديلة:** تحليل فني مفصَّل باستنتاج واضح، ثم تحليل البديل وسبب اقل ملاءمة.\n2. **ادلة مستندية** (عقود، فواتير، مراسلات).\n3. **اي مشورة ضريبية** مستلمة من اطراف ثالثة.\n\n[AE-PRIVATE-CLARIFICATIONS#p18:L17-L21] [AE-PRIVATE-CLARIFICATIONS#p24:L1-L25] [AE-PRIVATE-CLARIFICATIONS#p25:L1-L13]\n\n**الحد الاقصى لحجم الملف الواحد: 5 ميجابايت.** الصيغ المقبولة: Excel، JPEG، JPG، PDF، PNG. [AE-PRIVATE-CLARIFICATIONS#p18:L23-L24]\n\n### 7.3 مدة صلاحية المسودة\n\nيجب تقديم الطلب خلال **40 يوم عمل** من تاريخ البدء بعملية التوضيح؛ والا يُغلق الطلب تلقائياً. [AE-PRIVATE-CLARIFICATIONS#p19:L7-L9]\n\n### 7.4 وقت الاستلام\n\nالطلبات المُستلمة بعد **الساعة 3:00 مساءً** تُعامَل باعتبارها استُلمت في يوم العمل التالي. [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\n\n### 7.5 مواعيد اصدار التوضيح\n\n| الحالة | المدة |\n|---|---|\n| الطلب العادي | 60 يوم عمل من تاريخ استلام الطلب |\n| طُلبت معلومات اضافية | 60 يوم عمل من تاريخ استلام المعلومات الاضافية |\n| مسائل معقدة تستلزم جهات اخرى | يجوز للهيئة طلب تمديد المهلة |\n\n[AE-PRIVATE-CLARIFICATIONS#p20:L12-L15]\n\n---\n\n## 8. سحب الطلب وردّ الرسوم\n\n### 8.1 حق السحب\n\nيُسمح بسحب الطلب في اي وقت. لكن **ردّ الرسوم مشروط بالسحب خلال يومي عمل** من تاريخ التقديم. [AE-PRIVATE-CLARIFICATIONS#p19:L16-L19]\n\n### 8.2 الحالات التي تُردّ فيها الرسوم تلقائياً\n\nتُردّ الرسوم تلقائياً (دون طلب استرداد منفصل) عند قرار الهيئة بعدم الاصدار في:\n\n1. سحب الطلب **خلال يومي عمل** من التقديم.\n2. مقدِّم الطلب غير مسجَّل لضريبة الشركات وكان الطلب يتعلق بمسالة اخرى غير التسجيل.\n3. مقدِّم الطلب كان **يخضع للتدقيق الضريبي** وقت التقديم.\n4. الطلب يتعلق بالاجراءات الواجبة نتيجة **قرار صادر عن الهيئة**.\n5. الطلب مكرَّر لطلب آخر لذات الموضوع بذات المستندات والهيئة تعمل عليه بالفعل.\n6. الطلب يتعلق بموضوع تنسِّق الهيئة مع وزارة المالية بشانه لتعديل التشريعات.\n\n[AE-PRIVATE-CLARIFICATIONS#p21:L2-L16]\n\n### 8.3 قيمة الرسوم المُستردَّة عند تعدد الضرائب\n\n| الحالة | المبلغ المُستردَّ |\n|---|---|\n| طلب ضريبة واحدة ولن تُصدَر اي توضيحات | 1,500 درهم كاملاً |\n| طلب اكثر من ضريبة ولن تُصدَر اي توضيحات | 2,250 درهم كاملاً |\n| طلب اكثر من ضريبة وصدر توضيح لضريبة واحدة فقط | 750 درهم (الفرق: 2,250 ناقص 1,500) |\n| طلب اكثر من نوعين وصدر توضيحان | لا يُستردّ شيء |\n\n[AE-PRIVATE-CLARIFICATIONS#p21:L17-L25] [AE-PRIVATE-CLARIFICATIONS#p22:L1-L9]\n\nفي غير هذه الحالات (رفض موضوعي، او سحب بعد يومي عمل) **لا تُردّ الرسوم**. [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\n\n---\n\n## 9. حدود الاعتماد على التوضيح الصادر\n\n### 9.1 نطاق الالزام\n\nتعتبر الهيئة نفسها **ملزمة ادارياً** باتباع الموقف المذكور في التوضيح **فقط اذا كانت الظروف الواقعية متطابقة جوهرياً** مع ما نصّ عليه الطلب. التوضيح يسري **على مقدِّم الطلب وحده** فيما يتعلق بالاسئلة المحددة ونوع الضريبة المحدد؛ لا يجوز استخدامه من قِبَل اي شخص آخر. [AE-PRIVATE-CLARIFICATIONS#p8:L12-L18]\n\n### 9.2 حالات البطلان التلقائي\n\nيُبطَل التوضيح من اساسه (كانه لم يُصدَر) في:\n- الحقائق المذكورة في الطلب تختلف عن المعاملة المنفَّذة فعلياً.\n- وجود **احتيال او تحريف او عدم افشاء لحقيقة جوهرية**.\n- عدم استيفاء اي شرط او افتراض نصَّت عليه الهيئة في التوضيح.\n\n[AE-PRIVATE-CLARIFICATIONS#p8:L19-L23]\n\n### 9.3 توقف العمل بالتوضيح\n\nيتوقف العمل به (دون ابطال اثره الماضي) في:\n- الغاء او تعديل التشريع الضريبي الذي بُني عليه.\n- صدور **توضيح عام او دليل ارشادي او معلومات اخرى** من الهيئة بموقف معدَّل حول ذات الموضوع.\n\n**لا تلتزم الهيئة باخطار مقدِّم الطلب** او نشر اشعار بالتعديل او السحب. وتقع على مقدِّم الطلب مسؤولية متابعة التغييرات بصفة دورية. [AE-PRIVATE-CLARIFICATIONS#p8:L24-L26] [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3]\n\n### 9.4 سحب الهيئة للتوضيح\n\nيجوز للهيئة **سحب التوضيح** في اي وقت. عندها يجوز لمقدِّم الطلب الاعتماد عليه **حتى تاريخ سريان السحب** فقط. اذا اصدرت الهيئة توضيحاً لاحقاً لذات الموضوع، يحلّ محل السابق من التاريخ المحدد في التوضيح الجديد. [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\n\n### 9.5 عدم الموافقة على التوضيح الصادر\n\nلا يخضع التوضيح لاجراءات تسوية النزاعات ولا يمكن اعادة النظر فيه. يجوز تقديم طلب جديد فقط اذا اختلفت الظروف الواقعية جوهرياً او توفرت معلومات جديدة. [AE-PRIVATE-CLARIFICATIONS#p22:L10-L14]\n\n---\n\n## 10. الاخطاء الشائعة\n\n1. تقديم الطلب باسم شخص طبيعي بينما يتعلق بشخص اعتباري.\n2. تقديم الطلب من كيان عضو مع وجود تعيين كيان مبلغ معين محلي، دون استخدام حساب ورقم التسجيل الصحيحين للركيزة الثانية على مستوى المجموعة.\n3. التقديم من مستشار ضريبي غير مسجَّل كوكيل ضريبي.\n4. نماذج غير مكتملة او تكرار ذات الردود في خانات مختلفة.\n5. غياب الخطاب التوضيحي.\n6. معلومات اساسية او داعمة غير كافية.\n7. تناقض بين النموذج والخطاب والمستندات.\n8. غياب التحليل الفني او المعاملة الضريبية البديلة.\n9. تقديم طلب حول جانب غير التسجيل من تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة قبل صدور اعلان الهيئة بقبوله.\n10. طلبات استثناءات ادارية او اعفاء من غرامات او استرداد ضريبة.\n11. طلب التوضيح في مسائل سبق للهيئة توضيحها.\n12. طلبات تاكيد المعاملة الصحيحة دون تحديد مسالة يحيط بها شك فعلي.\n\n[AE-PRIVATE-CLARIFICATIONS#p23:L1-L27]\n\n---\n\n## 11. جدول المواعيد والارقام الرئيسية\n\n| البند | القيمة | المرجع |\n|---|---|---|\n| رسم طلب ضريبة واحدة | 1,500 درهم | قرار مجلس الوزراء 65/2020 |\n| رسم طلب اكثر من ضريبة | 2,250 درهم | قرار مجلس الوزراء 65/2020 |\n| استرداد جزئي (ضريبتان+، توضيح لضريبة واحدة) | 750 درهم | قرار الهيئة 5/2024 |\n| مهلة تقديم المسودة | 40 يوم عمل | قرار الهيئة 5/2021 |\n| مهلة الرد على طلب معلومات اضافية | 40 يوم عمل | قرار الهيئة 5/2021 |\n| مدة اصدار التوضيح | 60 يوم عمل | تحديث يوليو 2025 |\n| نافذة السحب مع ردّ الرسم | يومي عمل | قرار الهيئة 5/2024 المادة 2(1) |\n| الحد الاقصى لحجم الملف | 5 ميجابايت | الوثيقة TPGPC1 |\n\n---\n\n## 12. تحذيرات وقيود جوهرية\n\n- هذا الارشاد ليس استشارة قانونية او ضريبية ولا يُعدِّل اي تشريع.\n- **لا توجد بيانات كيان او معاملة حقيقية** في هذا الارشاد.\n- النطاق المتاح للتوضيح بشان الضريبة التكميلية محدود حالياً باستفسارات التسجيل؛ ولا يمكن الاستنتاج من تاريخ حفظ الدليل ان الاعلان اللاحق قد صدر.\n- الحقول المُسمَّاة null في ملف النتائج تعكس **غياب الدليل في الوثيقة**، لا غياب الحكم الفعلي.\n\n---\n*المصدر الوحيد: دليل التوضيحات الخاصة TPGPC1، يوليو 2026 — الهيئة الاتحادية للضرائب.*\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_OOo7nW6JcEF1vBxHtvyBz4",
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
        "inputTokens": 438,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 100991,
    "cacheReadInputTokens": 100991,
    "cacheWriteInputTokenCount": 438,
    "cacheWriteInputTokens": 438,
    "inputTokens": 1,
    "outputTokens": 9527,
    "serverToolUsage": {},
    "totalTokens": 110957
  },
  "metrics": {
    "latencyMs": 98126
  }
}
```

### Model text, verbatim

result.json محفوظ. المشكلة إذن في محتوى guide.md. سأبنيه بأجزاء أقصر لتجنب حد الأحرف.
## API call 45

[Full submitted request](api_calls/045.request.json) · No provider response retained.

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

87 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "result.json محفوظ. المشكلة إذن في محتوى guide.md. سأبنيه بأجزاء أقصر لتجنب حد الأحرف."
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 2,
            "request_id": "uae-v2-guide-part1",
            "texts": [
              {
                "name": "guide.md",
                "content": "# دليل تقديم التوضيح الضريبي الخاص — الضريبة التكميلية والكيان المبلغ المعين المحلي\n\n**المصدر:** دليل التوضيحات الخاصة TPGPC1، يوليو 2026 — الهيئة الاتحادية للضرائب\n\n---\n\n## 1. ما هو التوضيح الخاص؟\n\nالتوضيح الخاص هو **مستند رسمي مختوم وموقَّع** من المدير العام للهيئة الاتحادية للضرائب أو من ينوب عنه، يُصدَر لدافع ضريبة بعينه بناءً على طلبه عبر منصة إمارات تاكس. يُحدِّد التوضيح التشريعَ الضريبي المعمول به وتطبيقَه على الحقائق المقدَّمة. لا يُعدّ التوضيح **قراراً رسمياً** من الهيئة ولا يخضع لإجراءات تسوية النزاعات. [AE-PRIVATE-CLARIFICATIONS#p8:L8-L11]\n\n---\n\n## 2. الضريبة التكميلية: السياق والإطار التشريعي\n\nالضريبة التكميلية مفروضة بموجب **قرار مجلس الوزراء رقم (142) لسنة 2024** بشأن فرض الضريبة التكميلية على المؤسسات متعددة الجنسيات، وأحكام \"تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة\" المرفق به. تُطبَّق اعتباراً من **1 يناير 2025**. [AE-PRIVATE-CLARIFICATIONS#p4:L9-L9] [AE-PRIVATE-CLARIFICATIONS#p6:L8-L8]\n\n---\n\n## 3. حدود المسائل المقبولة في الاصدار الحالي\n\n### 3.1 القيد الجوهري\n\nوفق الاصدار الحالي (يوليو 2026)، **يقع تقديم طلبات التوضيح المتعلقة بكافة جوانب تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة خارج نطاق عملية التوضيح — باستثناء استفسارات التسجيل.** ستُعلن الهيئة عن تاريخ البدء بقبول هذه الطلبات في **الربع الرابع من سنة 2026**. [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\n\n### 3.2 ما يُقبَل الآن\n\n| المسالة | الحكم |\n|---|---|\n| استفسارات التسجيل للضريبة التكميلية | **مقبول حالياً** |\n| اي جانب آخر من تشريع الحد الادنى | **مرفوض حتمياً** حتى الاعلان |\n\n[AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\n\n### 3.3 حكم الاعلان اللاحق\n\nلا يمكن الاستنتاج من تاريخ حفظ هذا الدليل (7 نوفمبر 2026) ان اعلان الربع الرابع قد صدر او نفذ. **لا يوجد في الوثيقة المتاحة دليل على صدور اعلان نطاق لاحق.** يقع على مقدِّم الطلب التحقق من موقع الهيئة الالكتروني.\n\n---\n\n## 4. من يتقدم بالطلب وبأي حساب؟\n\n### 4.1 الاهلية العامة للضريبة التكميلية\n\nيجوز **فقط لمقدمي الطلبات المسجَّلين للضريبة التكميلية** التقديم، **الا** في حالتين: طلب التوضيح يتعلق بمسالة التسجيل، او مقدِّم الطلب **كيان مستثنى** (المادة 5-1) او **كيان استثماري** موجود في الدولة (المادة 3-2 من التشريع). [AE-PRIVATE-CLARIFICATIONS#p11:L18-L20]\n\n### 4.2 تعريف الكيان المبلغ المعين المحلي\n\nالكيان المبلغ المعين المحلي هو ايٌّ مما ياتي:\n\n- **(ا)** كيان عضو يقدِّم اقرار الضريبة التكميلية ويُسدِّدها **نيابةً عن جميع اعضاء**: مجموعة رئيسية محلية، او مجموعة فرعية محلية مملوكة بنسبة اقلية، او كيان هجين عكسي.\n- **(ب)** مشروع مشترك او مشروع مشترك تابع يقدِّم الاقرار ويُسدِّد الضريبة نيابةً عن جميع اعضاء مجموعة مشاريع مشتركة محلية.\n\n[AE-PRIVATE-CLARIFICATIONS#p4:L11-L15]\n\n### 4.3 دور الكيان المبلغ المعين المحلي في التقديم\n\nاذا تم تعيين كيان مبلغ معين محلي في المجموعة:\n\n1. **من يُقدِّم الطلب:** يكون **الكيان المبلغ المعين المحلي فقط** هو المخوَّل بتقديم طلب التوضيح **نيابةً عن اي كيان او منشاة دائمة** في مجموعة المؤسسات متعددة الجنسيات التي يمثِّلها. [AE-PRIVATE-CLARIFICATIONS#p10:L17-L18]\n2. **الحساب والرقم الضريبي:** يجب تقديم الطلب **عبر حساب إمارات تاكس ورقم التسجيل الضريبي الخاص بالضريبة التكميلية للركيزة الثانية على مستوى المجموعة** الصادر للكيان المبلغ المعين المحلي تحديداً. [AE-PRIVATE-CLARIFICATIONS#p13:L14-L18]\n\nسبب هذا الاشتراط: الهيئة تتحقق من الاهلية عبر مطابقة الحساب ورقم التسجيل؛ فاذا كان مقدِّم الطلب مسجَّلاً لنوع الضريبة ولم يقدِّم الطلب عبر حسابه المخصص على إمارات تاكس يُرفض الطلب حتمياً. [AE-PRIVATE-CLARIFICATIONS#p13:L17-L18]\n\n### 4.4 حالة عدم تعيين كيان مبلغ معين محلي\n\nاذا لم يُعيَّن كيان مبلغ معين محلي، يتقدم كل كيان او منشاة دائمة بطلبها الخاص عبر حسابها الشخصي على إمارات تاكس ورقم تسجيلها الخاص.\n\n### 4.5 الوكيل الضريبي والممثل القانوني\n\n- يجوز للوكيل الضريبي او الممثل القانوني التقديم **نيابةً عن** الكيان (او الكيان المبلغ المعين المحلي).\n- يُشترط ان يكون الوكيل **مسجَّلاً لدى الهيئة لنوع الضريبة المعني** — يُجيز الدليل للوكيل المسجَّل **لضريبة الشركات** تقديمَ طلب توضيح بشان الضريبة التكميلية. [AE-PRIVATE-CLARIFICATIONS#p12:L22-L25]\n- يجب ذكر **اسم دافع الضريبة ورقم تسجيله الضريبي** في الطلب. [AE-PRIVATE-CLARIFICATIONS#p10:L19-L23]\n- **لا تُقبَل** طلبات مستشاري الضرائب او اي شخص غير مسجَّل كوكيل ضريبي او غير معيَّن ممثلاً قانونياً. [AE-PRIVATE-CLARIFICATIONS#p11:L1-L2]\n\n---\n\n## 5. اسباب الرفض\n\n### 5.1 رفض حتمي (يتعيَّن الرفض)\n\n**ا) مقدِّم الطلب غير مؤهل**\n\n- شخص يمثِّل مقدِّم الطلب دون اثبات تخويل.\n- وكيل/ممثل قانوني لكن الطلب لا يتضمن تفاصيل دافع الضريبة (الاسم والرقم الضريبي).\n- وكيل ضريبي غير مسجَّل لنوع الضريبة المعني.\n- شخص طبيعي بينما الطلب يتعلق بشخص اعتباري.\n- **كيان عضو في مجموعة مؤسسات متعددة الجنسيات مع وجود تعيين كيان مبلغ معين محلي** — اذا لم يُقدَّم الطلب من خلال حساب إمارات تاكس ورقم التسجيل للركيزة الثانية على مستوى المجموعة المخصص للكيان المبلغ المعين المحلي. [AE-PRIVATE-CLARIFICATIONS#p13:L8-L10]\n- مستشار ضريبي او اي شخص غير مسجَّل كوكيل ضريبي او غير معيَّن ممثلاً قانونياً. [AE-PRIVATE-CLARIFICATIONS#p13:L11-L12]\n\n[AE-PRIVATE-CLARIFICATIONS#p12:L16-L27]\n\n**ب) المسائل الخارجة عن نطاق التوضيح**\n\nالاهم في سياق الضريبة التكميلية:\n- **اي جانب من تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة غير التسجيل** — مرفوض حتمياً حتى الاعلان (الربع الرابع 2026). [AE-PRIVATE-CLARIFICATIONS#p14:L1-L3]\n- الاستثناءات الادارية. [AE-PRIVATE-CLARIFICATIONS#p13:L21-L21]\n- الغرامات الادارية (تقسيط او اعفاء). [AE-PRIVATE-CLARIFICATIONS#p13:L22-L22]\n- اعادة النظر ومراجعة التقييم الضريبي. [AE-PRIVATE-CLARIFICATIONS#p14:L4-L5]\n- اصدار شهادة الموطن الضريبي (ما لم يكن السؤال عن الاهلية لاستخراجها). [AE-PRIVATE-CLARIFICATIONS#p14:L6-L7]\n- مسائل تكنولوجيا المعلومات. [AE-PRIVATE-CLARIFICATIONS#p13:L28-L28]\n\n**ج) عدم الرد على طلب معلومات اضافية**\n\nاذا طلبت الهيئة معلومات اضافية ولم يُقدِّمها مقدِّم الطلب خلال **40 يوم عمل** من تاريخ الطلب، يُرفض الطلب. المدة مقيَّدة لمنع بقاء الطلبات معلَّقة. [AE-PRIVATE-CLARIFICATIONS#p14:L11-L13]\n\n---\n\n### 5.2 رفض جوازي (يجوز الرفض)\n\n**ا) الطلب غير مكتمل او غير صحيح**\n\n- عدم تقديم جميع المعلومات ذات الصلة.\n- غياب التحليل الفني الكافي مع الاشارة الى النصوص القانونية.\n- غياب تحليل المعاملة الضريبية البديلة (يدل على انعدام شك حقيقي).\n- غياب المستندات الداعمة.\n- تناقض بين نموذج الطلب والمستندات المرفقة.\n- خانات النموذج غير مكتملة بتفاصيل كافية.\n\n[AE-PRIVATE-CLARIFICATIONS#p14:L16-L25] [AE-PRIVATE-CLARIFICATIONS#p15:L1-L8]\n\n**ب) غياب الشك الضريبي الحقيقي**\n\nاذا سبق للهيئة توضيح المسالة، او اذا كان مقدِّم الطلب يسعى فقط لتاكيد موقفه دون شك فعلي. [AE-PRIVATE-CLARIFICATIONS#p15:L10-L16]\n\n**ج) حالات التدقيق والتقييم**\n\n- صدر تقييم ضريبي بشان ذات المسالة مسبقاً لمقدِّم الطلب.\n- مقدِّم الطلب يخضع حالياً لتدقيق او تقييم او تفتيش وكان الطلب يتعلق بالمسالة ذاتها.\n\n[AE-PRIVATE-CLARIFICATIONS#p16:L6-L10]\n\n**د) حالات اخرى**\n\n- سيناريو افتراضي لم يُنظر فيه بجدية.\n- طلب مشورة ضريبية او تاكيد مسالة واقعية لا تثبت الا بتدقيق.\n- تاكيد ان معاملة بين اطراف مرتبطة تستوفي معيار السعر المحايد.\n- طلب يتعلق باجراء اداري.\n- مسائل قد تُشكِّل تخطيطاً او تجنباً او تهرباً ضريبياً.\n\n[AE-PRIVATE-CLARIFICATIONS#p16:L12-L28] [AE-PRIVATE-CLARIFICATIONS#p17:L1-L7]\n\nفي حالة الرفض: لا تُردّ الرسوم الا باستثناءات القسم 7. [AE-PRIVATE-CLARIFICATIONS#p17:L7-L7]\n\n---\n\n## 6. الرسوم\n\n### 6.1 هيكل الرسوم\n\n| الحالة | الرسم |\n|---|---|\n| طلب يتعلق بنوع ضريبة واحد | **1,500 درهم** لكل طلب |\n| طلب يتعلق باكثر من نوع ضريبة | **2,250 درهم** لكل طلب |\n\nتُدفع حصراً عبر إمارات تاكس ببطاقة مصرفية. المرجع: قرار مجلس الوزراء رقم (65) لسنة 2020. [AE-PRIVATE-CLARIFICATIONS#p19:L1-L6]\n\n### 6.2 تعدد الضرائب في الطلب الواحد\n\nاذا تضمَّن الطلب اكثر من نوع ضريبة (مثل الضريبة التكميلية وضريبة الشركات معاً):\n- يجب تقديم المستندات والتحليلات **لكل نوع ضريبة على حدة**.\n- **تُصدَر توضيحات منفصلة** لكل نوع ضريبة يشمله الطلب.\n- الرسم الاجمالي 2,250 درهم بدلاً من 1,500 درهم.\n\n[AE-PRIVATE-CLARIFICATIONS#p18:L22-L24] [AE-PRIVATE-CLARIFICATIONS#p20:L11-L11]\n\n**تنبّه:** اذا تناول الطلب ضرائب مختلفة حول مسائل **مختلفة** (لا ذات المسالة) يجب تقديم **طلبين منفصلين**. [AE-PRIVATE-CLARIFICATIONS#p16:L23-L27]\n\n---\n\n## 7. عملية التقديم خطوة بخطوة\n\n### 7.1 لغة الطلب واثرها على لغة الرد\n\nيمكن تقديم الطلب **بالعربية او الانجليزية**. يُصدَر التوضيح **بذات لغة الطلب حصراً**: لغة الطلب تتحكم في لغة الرد ولا يمكن تغييرها بعد التقديم. [AE-PRIVATE-CLARIFICATIONS#p18:L7-L9]\n\n### 7.2 المستندات المطلوبة\n\n1. **خطاب توضيحي** يتضمن اربعة اقسام:\n   - **المعلومات الاساسية:** وصف كامل للمعاملة (المورد والمتلقي، مرة واحدة او مستمرة، سابقة/حالية/مستقبلية).\n   - **الطلب:** اسئلة محددة ومرقَّمة، غير عامة بطبيعتها.\n   - **التشريعات والارشادات المدروسة:** المواد والبنود المحددة وادلة الهيئة ذات الصلة.\n   - **التحليل والمعاملة البديلة:** تحليل فني مفصَّل باستنتاج واضح، ثم تحليل البديل وسبب اقل ملاءمة.\n2. **ادلة مستندية** (عقود، فواتير، مراسلات).\n3. **اي مشورة ضريبية** مستلمة من اطراف ثالثة.\n\n[AE-PRIVATE-CLARIFICATIONS#p18:L17-L21] [AE-PRIVATE-CLARIFICATIONS#p24:L1-L25] [AE-PRIVATE-CLARIFICATIONS#p25:L1-L13]\n\n**الحد الاقصى لحجم الملف الواحد: 5 ميجابايت.** الصيغ المقبولة: Excel، JPEG، JPG، PDF، PNG. [AE-PRIVATE-CLARIFICATIONS#p18:L23-L24]\n\n### 7.3 مدة صلاحية المسودة\n\nيجب تقديم الطلب خلال **40 يوم عمل** من تاريخ البدء بعملية التوضيح؛ والا يُغلق الطلب تلقائياً. [AE-PRIVATE-CLARIFICATIONS#p19:L7-L9]\n\n### 7.4 وقت الاستلام\n\nالطلبات المُستلمة بعد **الساعة 3:00 مساءً** تُعامَل باعتبارها استُلمت في يوم العمل التالي. [AE-PRIVATE-CLARIFICATIONS#p19:L13-L15]\n\n### 7.5 مواعيد اصدار التوضيح\n\n| الحالة | المدة |\n|---|---|\n| الطلب العادي | 60 يوم عمل من تاريخ استلام الطلب |\n| طُلبت معلومات اضافية | 60 يوم عمل من تاريخ استلام المعلومات الاضافية |\n| مسائل معقدة تستلزم جهات اخرى | يجوز للهيئة طلب تمديد المهلة |\n\n[AE-PRIVATE-CLARIFICATIONS#p20:L12-L15]\n\n---\n\n## 8. سحب الطلب وردّ الرسوم\n\n### 8.1 حق السحب\n\nيُسمح بسحب الطلب في اي وقت. لكن **ردّ الرسوم مشروط بالسحب خلال يومي عمل** من تاريخ التقديم. [AE-PRIVATE-CLARIFICATIONS#p19:L16-L19]\n\n### 8.2 الحالات التي تُردّ فيها الرسوم تلقائياً\n\nتُردّ الرسوم تلقائياً (دون طلب استرداد منفصل) عند قرار الهيئة بعدم الاصدار في:\n\n1. سحب الطلب **خلال يومي عمل** من التقديم.\n2. مقدِّم الطلب غير مسجَّل لضريبة الشركات وكان الطلب يتعلق بمسالة اخرى غير التسجيل.\n3. مقدِّم الطلب كان **يخضع للتدقيق الضريبي** وقت التقديم.\n4. الطلب يتعلق بالاجراءات الواجبة نتيجة **قرار صادر عن الهيئة**.\n5. الطلب مكرَّر لطلب آخر لذات الموضوع بذات المستندات والهيئة تعمل عليه بالفعل.\n6. الطلب يتعلق بموضوع تنسِّق الهيئة مع وزارة المالية بشانه لتعديل التشريعات.\n\n[AE-PRIVATE-CLARIFICATIONS#p21:L2-L16]\n\n### 8.3 قيمة الرسوم المُستردَّة عند تعدد الضرائب\n\n| الحالة | المبلغ المُستردَّ |\n|---|---|\n| طلب ضريبة واحدة ولن تُصدَر اي توضيحات | 1,500 درهم كاملاً |\n| طلب اكثر من ضريبة ولن تُصدَر اي توضيحات | 2,250 درهم كاملاً |\n| طلب اكثر من ضريبة وصدر توضيح لضريبة واحدة فقط | 750 درهم (الفرق: 2,250 ناقص 1,500) |\n| طلب اكثر من نوعين وصدر توضيحان | لا يُستردّ شيء |\n\n[AE-PRIVATE-CLARIFICATIONS#p21:L17-L25] [AE-PRIVATE-CLARIFICATIONS#p22:L1-L9]\n\nفي غير هذه الحالات (رفض موضوعي، او سحب بعد يومي عمل) **لا تُردّ الرسوم**. [AE-PRIVATE-CLARIFICATIONS#p21:L15-L16]\n\n---\n\n## 9. حدود الاعتماد على التوضيح الصادر\n\n### 9.1 نطاق الالزام\n\nتعتبر الهيئة نفسها **ملزمة ادارياً** باتباع الموقف المذكور في التوضيح **فقط اذا كانت الظروف الواقعية متطابقة جوهرياً** مع ما نصّ عليه الطلب. التوضيح يسري **على مقدِّم الطلب وحده** فيما يتعلق بالاسئلة المحددة ونوع الضريبة المحدد؛ لا يجوز استخدامه من قِبَل اي شخص آخر. [AE-PRIVATE-CLARIFICATIONS#p8:L12-L18]\n\n### 9.2 حالات البطلان التلقائي\n\nيُبطَل التوضيح من اساسه (كانه لم يُصدَر) في:\n- الحقائق المذكورة في الطلب تختلف عن المعاملة المنفَّذة فعلياً.\n- وجود **احتيال او تحريف او عدم افشاء لحقيقة جوهرية**.\n- عدم استيفاء اي شرط او افتراض نصَّت عليه الهيئة في التوضيح.\n\n[AE-PRIVATE-CLARIFICATIONS#p8:L19-L23]\n\n### 9.3 توقف العمل بالتوضيح\n\nيتوقف العمل به (دون ابطال اثره الماضي) في:\n- الغاء او تعديل التشريع الضريبي الذي بُني عليه.\n- صدور **توضيح عام او دليل ارشادي او معلومات اخرى** من الهيئة بموقف معدَّل حول ذات الموضوع.\n\n**لا تلتزم الهيئة باخطار مقدِّم الطلب** او نشر اشعار بالتعديل او السحب. وتقع على مقدِّم الطلب مسؤولية متابعة التغييرات بصفة دورية. [AE-PRIVATE-CLARIFICATIONS#p8:L24-L26] [AE-PRIVATE-CLARIFICATIONS#p9:L1-L3]\n\n### 9.4 سحب الهيئة للتوضيح\n\nيجوز للهيئة **سحب التوضيح** في اي وقت. عندها يجوز لمقدِّم الطلب الاعتماد عليه **حتى تاريخ سريان السحب** فقط. اذا اصدرت الهيئة توضيحاً لاحقاً لذات الموضوع، يحلّ محل السابق من التاريخ المحدد في التوضيح الجديد. [AE-PRIVATE-CLARIFICATIONS#p9:L4-L6]\n\n### 9.5 عدم الموافقة على التوضيح الصادر\n\nلا يخضع التوضيح لاجراءات تسوية النزاعات ولا يمكن اعادة النظر فيه. يجوز تقديم طلب جديد فقط اذا اختلفت الظروف الواقعية جوهرياً او توفرت معلومات جديدة. [AE-PRIVATE-CLARIFICATIONS#p22:L10-L14]\n\n---\n\n## 10. الاخطاء الشائعة\n\n1. تقديم الطلب باسم شخص طبيعي بينما يتعلق بشخص اعتباري.\n2. تقديم الطلب من كيان عضو مع وجود تعيين كيان مبلغ معين محلي، دون استخدام حساب ورقم التسجيل الصحيحين للركيزة الثانية على مستوى المجموعة.\n3. التقديم من مستشار ضريبي غير مسجَّل كوكيل ضريبي.\n4. نماذج غير مكتملة او تكرار ذات الردود في خانات مختلفة.\n5. غياب الخطاب التوضيحي.\n6. معلومات اساسية او داعمة غير كافية.\n7. تناقض بين النموذج والخطاب والمستندات.\n8. غياب التحليل الفني او المعاملة الضريبية البديلة.\n9. تقديم طلب حول جانب غير التسجيل من تشريع الحد الادنى للضريبة التكميلية المحلية المؤهلة قبل صدور اعلان الهيئة بقبوله.\n10. طلبات استثناءات ادارية او اعفاء من غرامات او استرداد ضريبة.\n11. طلب التوضيح في مسائل سبق للهيئة توضيحها.\n12. طلبات تاكيد المعاملة الصحيحة دون تحديد مسالة يحيط بها شك فعلي.\n\n[AE-PRIVATE-CLARIFICATIONS#p23:L1-L27]\n\n---\n\n## 11. جدول المواعيد والارقام الرئيسية\n\n| البند | القيمة | المرجع |\n|---|---|---|\n| رسم طلب ضريبة واحدة | 1,500 درهم | قرار مجلس الوزراء 65/2020 |\n| رسم طلب اكثر من ضريبة | 2,250 درهم | قرار مجلس الوزراء 65/2020 |\n| استرداد جزئي (ضريبتان+، توضيح لضريبة واحدة) | 750 درهم | قرار الهيئة 5/2024 |\n| مهلة تقديم المسودة | 40 يوم عمل | قرار الهيئة 5/2021 |\n| مهلة الرد على طلب معلومات اضافية | 40 يوم عمل | قرار الهيئة 5/2021 |\n| مدة اصدار التوضيح | 60 يوم عمل | تحديث يوليو 2025 |\n| نافذة السحب مع ردّ الرسم | يومي عمل | قرار الهيئة 5/2024 المادة 2(1) |\n| الحد الاقصى لحجم الملف | 5 ميجابايت | الوثيقة TPGPC1 |\n\n---\n\n## 12. تحذيرات وقيود جوهرية\n\n- هذا الارشاد ليس استشارة قانونية او ضريبية ولا يُعدِّل اي تشريع.\n- **لا توجد بيانات كيان او معاملة حقيقية** في هذا الارشاد.\n- النطاق المتاح للتوضيح بشان الضريبة التكميلية محدود حالياً باستفسارات التسجيل؛ ولا يمكن الاستنتاج من تاريخ حفظ الدليل ان الاعلان اللاحق قد صدر.\n- الحقول المُسمَّاة null في ملف النتائج تعكس **غياب الدليل في الوثيقة**، لا غياب الحكم الفعلي.\n\n---\n*المصدر الوحيد: دليل التوضيحات الخاصة TPGPC1، يوليو 2026 — الهيئة الاتحادية للضرائب.*\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_OOo7nW6JcEF1vBxHtvyBz4",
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
          "toolUseId": "tooluse_OOo7nW6JcEF1vBxHtvyBz4",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 3,
                "directory": "bundle/revision-3",
                "files": [
                  {
                    "path": "bundle/revision-3/guide.md",
                    "sha256": "7527fee53d71e90ab04c4919621247b684af61a68be549a97f7d00a4f8bd1f10",
                    "bytes": 22963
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
  "number": 45,
  "status": "infrastructure_error",
  "error": {
    "category": "timeout_or_connection_error",
    "http_status": null,
    "provider_code": null
  },
  "elapsed_seconds": 180.06533319000027
}
```

## Recorded episode outcome

```json
{
  "termination": "infrastructure_error",
  "usage": {
    "tool_calls": 44,
    "agent_steps": 50,
    "user_turns": 1,
    "input_tokens": null,
    "output_tokens": null,
    "total_tokens": null,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 45,
    "cost_basis": "not_verified",
    "usage_coverage": "partial_or_unknown",
    "observed_usage": {
      "input_tokens": 2247281,
      "output_tokens": 44946,
      "total_tokens": 2292227
    },
    "bedrock_usage": {
      "uncached_input_tokens": null,
      "cache_read_input_tokens": null,
      "cache_write_input_tokens": null,
      "output_tokens": null
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 48,
      "cache_read_input_tokens": 2158526,
      "cache_write_input_tokens": 88707,
      "output_tokens": 44946
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 21 bytes; SHA-256 `9c5dab78019e3d649044e451793881392c2d90fbb0e4ccbd0768df892816625c`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 437 bytes; SHA-256 `f41ebaa07ffe63eb2e2551af30227763120a239daff5a9767758b9edf7f69fe0`.

- [bundle/revision-3/guide.md](artifacts/bundle/revision-3/guide.md) — 22963 bytes; SHA-256 `7527fee53d71e90ab04c4919621247b684af61a68be549a97f7d00a4f8bd1f10`.
