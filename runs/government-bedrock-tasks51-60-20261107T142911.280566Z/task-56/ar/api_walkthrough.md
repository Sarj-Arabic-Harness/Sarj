# Exact Bedrock Converse walkthrough — GOV-TA-QA-008-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-QA-008-ar",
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
    "conditions_sha256": "3e8a430cb209e652bff430f7c121cae650753a14cc4f74216e363480e1f1e49a",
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
        "text": "جهّز حزمة تعليمات لتبديل مرافق مريض يتلقى العلاج بالخارج على نفقة الدولة، ثم ضع قائمة منفصلة لتحضير طلب تعويض النفقات عند انتهاء العلاج والعودة. قارن هذا الطلب بإضافة مرافق وبالمرافقة الطبية عند العودة كي لا تختلط الخدمات. لا توجد بيانات مريض أو مرافق أو فواتير. احفظ result.json بمفاتيح scope,service_fee_qar,published_days,published_extra_minutes,valid_treatment_approval_required,medical_report_listed,published_min_age,published_max_age,published_chronic_medication_months,requirements,reimbursement,escort_note,unknown_inputs. scope هو replacement أو addition. انقل الأيام كما عرضتها البطاقة، واجمع الساعات والدقائق في published_extra_minutes فقط دون تحويل الأيام إلى ساعات. الحقول published_* الخاصة بالعمر/الدواء null إذا لم تنشرها بطاقة النطاق المختار؛ هذا لا يثبت إعفاءً. reimbursement يحتوي after_treatment_end,after_return,diplomatic_invoice_attestation_required قيماً منطقية وpublished_days,published_extra_minutes,fee_qar أعداداً وdocuments قائمة. unknown_inputs يحتوي patient_identity,companion_identity,age,relationship,health,approval,expense_records بقيم null. وثّق الحدود والأدلة في review.md. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 13444,
    "output_tokens": 57,
    "total_tokens": 13501,
    "provider_total_tokens": 13501,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12722,
    "cache_write_input_tokens": 719
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0787721980013885
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بالاطلاع على الوثائق المتاحة أولاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_V3TgvKSlgRHUmjUJbqkXq8",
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
        "inputTokens": 719,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12722,
    "cacheReadInputTokens": 12722,
    "cacheWriteInputTokenCount": 719,
    "cacheWriteInputTokens": 719,
    "inputTokens": 3,
    "outputTokens": 57,
    "serverToolUsage": {},
    "totalTokens": 13501
  },
  "metrics": {
    "latencyMs": 1177
  }
}
```

### Model text, verbatim

سأبدأ بالاطلاع على الوثائق المتاحة أولاً.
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
        "text": "سأبدأ بالاطلاع على الوثائق المتاحة أولاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_V3TgvKSlgRHUmjUJbqkXq8",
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
          "toolUseId": "tooluse_V3TgvKSlgRHUmjUJbqkXq8",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "QA-OVERSEAS-REIMBURSE",
                    "title": "طلب تعويض نفقات علاج في الخارج",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%B7%D9%84%D8%A8-%D8%AA%D8%B9%D9%88%D9%8A%D8%B6-%D9%86%D9%81%D9%82%D8%A7%D8%AA-%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751ae49619431ce6aafa51",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T14:09:45.405639+00:00",
                    "sha256": "0c9b85852cedc26688ea90a599a4539091f3b673e1abce4480cd4c3349688353",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      55
                    ]
                  },
                  {
                    "document_id": "QA-MEDICAL-ESCORT",
                    "title": "طلب مرافقة طبية عند العودة للمريض الذي يتلقى العلاج في الخارج",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%B7%D9%84%D8%A8-%D9%85%D8%B1%D8%A7%D9%81%D9%82%D8%A9-%D8%B7%D8%A8%D9%8A%D8%A9-%D8%B9%D9%86%D8%AF-%D8%A7%D9%84%D8%B9%D9%88%D8%AF%D8%A9-%D9%84%D9%84%D9%85%D8%B1%D9%8A%D8%B6-%D8%A7%D9%84%D8%B0%D9%8A-%D9%8A%D8%AA%D9%84%D9%82%D9%89-%D8%A7%D9%84%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751ae8d1b763781e710f4f",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T14:09:45.486576+00:00",
                    "sha256": "8a5f9e5b56285c444a68167e676471b862e662a3f4246253bebb5a60ae08705f",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      48
                    ]
                  },
                  {
                    "document_id": "QA-REPLACE-COMPANION",
                    "title": "تبديل مرافق للمريض الذي يتلقى العلاج في الخارج",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%AA%D8%A8%D8%AF%D9%8A%D9%84-%D9%85%D8%B1%D8%A7%D9%81%D9%82-%D9%84%D9%84%D9%85%D8%B1%D9%8A%D8%B6-%D8%A7%D9%84%D8%B0%D9%8A-%D9%8A%D8%AA%D9%84%D9%82%D9%89-%D8%A7%D9%84%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751af1d1b763781e710f52",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T14:09:45.573054+00:00",
                    "sha256": "9115f20fa6b8032689a54821901ac1cc6d74e0df65af027867e7adf55984a910",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      53
                    ]
                  },
                  {
                    "document_id": "QA-ADD-COMPANION",
                    "title": "إضافة مرافق لمريض يتلقى العلاج في الخارج",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%A5%D8%B6%D8%A7%D9%81%D8%A9-%D9%85%D8%B1%D8%A7%D9%81%D9%82-%D9%84%D9%85%D8%B1%D9%8A%D8%B6-%D9%8A%D8%AA%D9%84%D9%82%D9%89-%D8%A7%D9%84%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751af49619431ce6aafa56",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T14:09:45.715032+00:00",
                    "sha256": "ed327a755b9517307c0146d5cc29a320632e717a239dec0905b650c2fb669d73",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      49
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
    "input_tokens": 15107,
    "output_tokens": 130,
    "total_tokens": 15237,
    "provider_total_tokens": 15237,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13441,
    "cache_write_input_tokens": 1665
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.411508736999167
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز، لدينا أربع وثائق. سأقرأها واحدة تلو الأخرى. أبدأ بوثيقة تبديل المرافق."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-REPLACE-COMPANION",
              "max_lines": 53
            },
            "name": "read_document",
            "toolUseId": "tooluse_C6OA3mEWwPBDSfSuPgTQ8L",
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
        "inputTokens": 1665,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13441,
    "cacheReadInputTokens": 13441,
    "cacheWriteInputTokenCount": 1665,
    "cacheWriteInputTokens": 1665,
    "inputTokens": 1,
    "outputTokens": 130,
    "serverToolUsage": {},
    "totalTokens": 15237
  },
  "metrics": {
    "latencyMs": 1671
  }
}
```

### Model text, verbatim

ممتاز، لدينا أربع وثائق. سأقرأها واحدة تلو الأخرى. أبدأ بوثيقة تبديل المرافق.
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
        "text": "ممتاز، لدينا أربع وثائق. سأقرأها واحدة تلو الأخرى. أبدأ بوثيقة تبديل المرافق."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-REPLACE-COMPANION",
            "max_lines": 53
          },
          "name": "read_document",
          "toolUseId": "tooluse_C6OA3mEWwPBDSfSuPgTQ8L",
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
          "toolUseId": "tooluse_C6OA3mEWwPBDSfSuPgTQ8L",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-REPLACE-COMPANION",
                  "title": "تبديل مرافق للمريض الذي يتلقى العلاج في الخارج",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%AA%D8%A8%D8%AF%D9%8A%D9%84-%D9%85%D8%B1%D8%A7%D9%81%D9%82-%D9%84%D9%84%D9%85%D8%B1%D9%8A%D8%B6-%D8%A7%D9%84%D8%B0%D9%8A-%D9%8A%D8%AA%D9%84%D9%82%D9%89-%D8%A7%D9%84%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751af1d1b763781e710f52",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:09:45.573054+00:00",
                  "sha256": "9115f20fa6b8032689a54821901ac1cc6d74e0df65af027867e7adf55984a910",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    53
                  ]
                },
                "page": 1,
                "total_lines": 53,
                "start_line": 1,
                "end_line": 53,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%AA%D8%A8%D8%AF%D9%8A%D9%84-%D9%85%D8%B1%D8%A7%D9%81%D9%82-%D9%84%D9%84%D9%85%D8%B1%D9%8A%D8%B6-%D8%A7%D9%84%D8%B0%D9%8A-%D9%8A%D8%AA%D9%84%D9%82%D9%89-%D8%A7%D9%84%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751af1d1b763781e710f52#mainContent>"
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
                    "text": "الرعاية الصحية <https://www.sharek.gov.qa/categories/healthcare/676ab790f2726b00916e7da5>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة الصحة العامة <https://www.sharek.gov.qa/categories/ministry-of-public-health/677250014d5ff90fe599791e>"
                  },
                  {
                    "line": 19,
                    "text": "تبديل مرافق للمريض الذي يتل..."
                  },
                  {
                    "line": 20,
                    "text": "تبديل مرافق للمريض الذي يتلقى العلاج في الخارج"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة الصحة العامة"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الأربعاء, يناير 1, 2025"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى تبديل مرافق المريض بمرافق آخر عند الحاجة، أثناء فترة العلاج بالخارج على نفقة الدولة."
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
                    "text": "صورة من جواز السفر (للمرافق الجديد)."
                  },
                  {
                    "line": 30,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 31,
                    "text": "1. وجود موافقة علاج في الخارج سارية."
                  },
                  {
                    "line": 32,
                    "text": "اشتراطات المرافق:"
                  },
                  {
                    "line": 33,
                    "text": "2. أن يكون من درجة القرابة الأولى أو الثانية أو من المحارم."
                  },
                  {
                    "line": 34,
                    "text": "3. ألا يقل سن المرافق عن ثمانية عشر عاماً ولا يزيد عن خمس وستين عاماً."
                  },
                  {
                    "line": 35,
                    "text": "4. ألا يعاني من مشاكل صحية تمنعه من رعاية المريض."
                  },
                  {
                    "line": 36,
                    "text": "5. في حال كان المرافق مصاباً بأمراض مزمنة مثل (أمراض السكر، والضغط وغيرها من الأمراض) فعليه توفير الأدوية الخاصة به لمدة لا تقل عن شهرين."
                  },
                  {
                    "line": 37,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 38,
                    "text": "مجانية"
                  },
                  {
                    "line": 39,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 40,
                    "text": "97433559950+"
                  },
                  {
                    "line": 41,
                    "text": "mrta@moph.gov.qa"
                  },
                  {
                    "line": 42,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 43,
                    "text": "2 يوم و45 دقيقة عمل"
                  },
                  {
                    "line": 44,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 45,
                    "text": "لا"
                  },
                  {
                    "line": 46,
                    "text": "نعم"
                  },
                  {
                    "line": 47,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 48,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 49,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 50,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 51,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 52,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 53,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 17730,
    "output_tokens": 71,
    "total_tokens": 17801,
    "provider_total_tokens": 17801,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15106,
    "cache_write_input_tokens": 2623
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.046739974999582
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
              "document_id": "QA-REIMBURSE",
              "max_lines": 55
            },
            "name": "read_document",
            "toolUseId": "tooluse_mWvMX1zWBru9K6UY744ORl",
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
        "inputTokens": 2623,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15106,
    "cacheReadInputTokens": 15106,
    "cacheWriteInputTokenCount": 2623,
    "cacheWriteInputTokens": 2623,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 17801
  },
  "metrics": {
    "latencyMs": 1292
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
            "document_id": "QA-REIMBURSE",
            "max_lines": 55
          },
          "name": "read_document",
          "toolUseId": "tooluse_mWvMX1zWBru9K6UY744ORl",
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
          "toolUseId": "tooluse_mWvMX1zWBru9K6UY744ORl",
          "content": [
            {
              "json": {
                "error": {
                  "code": "NOT_FOUND",
                  "message": "الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.",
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
  "number": 4,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 17910,
    "output_tokens": 74,
    "total_tokens": 17984,
    "provider_total_tokens": 17984,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17729,
    "cache_write_input_tokens": 180
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9876836969997385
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
              "document_id": "QA-OVERSEAS-REIMBURSE",
              "max_lines": 55
            },
            "name": "read_document",
            "toolUseId": "tooluse_3rNpYH7jGnkUVEC7jkdibA",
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
    "cacheReadInputTokenCount": 17729,
    "cacheReadInputTokens": 17729,
    "cacheWriteInputTokenCount": 180,
    "cacheWriteInputTokens": 180,
    "inputTokens": 1,
    "outputTokens": 74,
    "serverToolUsage": {},
    "totalTokens": 17984
  },
  "metrics": {
    "latencyMs": 1247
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
            "document_id": "QA-OVERSEAS-REIMBURSE",
            "max_lines": 55
          },
          "name": "read_document",
          "toolUseId": "tooluse_3rNpYH7jGnkUVEC7jkdibA",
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
          "toolUseId": "tooluse_3rNpYH7jGnkUVEC7jkdibA",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-OVERSEAS-REIMBURSE",
                  "title": "طلب تعويض نفقات علاج في الخارج",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%B7%D9%84%D8%A8-%D8%AA%D8%B9%D9%88%D9%8A%D8%B6-%D9%86%D9%81%D9%82%D8%A7%D8%AA-%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751ae49619431ce6aafa51",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:09:45.405639+00:00",
                  "sha256": "0c9b85852cedc26688ea90a599a4539091f3b673e1abce4480cd4c3349688353",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    55
                  ]
                },
                "page": 1,
                "total_lines": 55,
                "start_line": 1,
                "end_line": 55,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%B7%D9%84%D8%A8-%D8%AA%D8%B9%D9%88%D9%8A%D8%B6-%D9%86%D9%81%D9%82%D8%A7%D8%AA-%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751ae49619431ce6aafa51#mainContent>"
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
                    "text": "الرعاية الصحية <https://www.sharek.gov.qa/categories/healthcare/676ab790f2726b00916e7da5>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة الصحة العامة <https://www.sharek.gov.qa/categories/ministry-of-public-health/677250014d5ff90fe599791e>"
                  },
                  {
                    "line": 19,
                    "text": "طلب تعويض نفقات علاج في الخارج"
                  },
                  {
                    "line": 20,
                    "text": "طلب تعويض نفقات علاج في الخارج"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة الصحة العامة"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الأربعاء, يناير 1, 2025"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى تقديم تعويض عن نفقات العلاج التي دفعها المريض الذي تلقى العلاج في الخارج على نفقة الدولة، وذلك بعد عودته إلى قطر."
                  },
                  {
                    "line": 26,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 27,
                    "text": "رقمية ذاتية"
                  },
                  {
                    "line": 28,
                    "text": "الوثائق المطلوبة"
                  },
                  {
                    "line": 29,
                    "text": "1. تقرير طبي."
                  },
                  {
                    "line": 30,
                    "text": "2. حركات السفر من \"مطراش\"."
                  },
                  {
                    "line": 31,
                    "text": "3. صورة من جواز السفر (للمريض)."
                  },
                  {
                    "line": 32,
                    "text": "4. صورة من جواز السفر(للمرافقين)."
                  },
                  {
                    "line": 33,
                    "text": "5. فواتير التذاكر (الأصلية)."
                  },
                  {
                    "line": 34,
                    "text": "6. فواتير العلاج(الأصلية)."
                  },
                  {
                    "line": 35,
                    "text": "7. شهادة IBAN (للمريض أو المفوض رسمياً عنه)."
                  },
                  {
                    "line": 36,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 37,
                    "text": "1. يجب أن تكون فترة العلاج في الخارج قد انتهت."
                  },
                  {
                    "line": 38,
                    "text": "2. يجب أن تكون الفواتير مصدّقة من قبل الممثل الدبلوماسي لدولة قطر في بلد العلاج."
                  },
                  {
                    "line": 39,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 40,
                    "text": "مجانية"
                  },
                  {
                    "line": 41,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 42,
                    "text": "97433559950+"
                  },
                  {
                    "line": 43,
                    "text": "mrta@moph.gov.qa"
                  },
                  {
                    "line": 44,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 45,
                    "text": "28 يوم و35 دقيقة عمل"
                  },
                  {
                    "line": 46,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 47,
                    "text": "لا"
                  },
                  {
                    "line": 48,
                    "text": "نعم"
                  },
                  {
                    "line": 49,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 50,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 51,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 52,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 53,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 54,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 55,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 20290,
    "output_tokens": 71,
    "total_tokens": 20361,
    "provider_total_tokens": 20361,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17909,
    "cache_write_input_tokens": 2380
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.279117573001713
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
              "document_id": "QA-ADD-COMPANION",
              "max_lines": 49
            },
            "name": "read_document",
            "toolUseId": "tooluse_q76wpraPKynqw9KYFPt8iq",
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
        "inputTokens": 2380,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17909,
    "cacheReadInputTokens": 17909,
    "cacheWriteInputTokenCount": 2380,
    "cacheWriteInputTokens": 2380,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 20361
  },
  "metrics": {
    "latencyMs": 1542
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
            "document_id": "QA-ADD-COMPANION",
            "max_lines": 49
          },
          "name": "read_document",
          "toolUseId": "tooluse_q76wpraPKynqw9KYFPt8iq",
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
          "toolUseId": "tooluse_q76wpraPKynqw9KYFPt8iq",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-ADD-COMPANION",
                  "title": "إضافة مرافق لمريض يتلقى العلاج في الخارج",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%A5%D8%B6%D8%A7%D9%81%D8%A9-%D9%85%D8%B1%D8%A7%D9%81%D9%82-%D9%84%D9%85%D8%B1%D9%8A%D8%B6-%D9%8A%D8%AA%D9%84%D9%82%D9%89-%D8%A7%D9%84%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751af49619431ce6aafa56",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:09:45.715032+00:00",
                  "sha256": "ed327a755b9517307c0146d5cc29a320632e717a239dec0905b650c2fb669d73",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    49
                  ]
                },
                "page": 1,
                "total_lines": 49,
                "start_line": 1,
                "end_line": 49,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%A5%D8%B6%D8%A7%D9%81%D8%A9-%D9%85%D8%B1%D8%A7%D9%81%D9%82-%D9%84%D9%85%D8%B1%D9%8A%D8%B6-%D9%8A%D8%AA%D9%84%D9%82%D9%89-%D8%A7%D9%84%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751af49619431ce6aafa56#mainContent>"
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
                    "text": "الرعاية الصحية <https://www.sharek.gov.qa/categories/healthcare/676ab790f2726b00916e7da5>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة الصحة العامة <https://www.sharek.gov.qa/categories/ministry-of-public-health/677250014d5ff90fe599791e>"
                  },
                  {
                    "line": 19,
                    "text": "إضافة مرافق لمريض يتلقى الع..."
                  },
                  {
                    "line": 20,
                    "text": "إضافة مرافق لمريض يتلقى العلاج في الخارج"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة الصحة العامة"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الأربعاء, يناير 1, 2025"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى إضافة مرافق إضافي للمرضى الذين يتلقون العلاج في الخارج على نفقة الدولة، أثناء فترة العلاج."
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
                    "text": "1. تقرير طبي."
                  },
                  {
                    "line": 30,
                    "text": "2. جواز السفر (للمرافق)."
                  },
                  {
                    "line": 31,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 32,
                    "text": "وجود موافقة علاج في الخارج سارية"
                  },
                  {
                    "line": 33,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 34,
                    "text": "مجانية"
                  },
                  {
                    "line": 35,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 36,
                    "text": "97433559950+"
                  },
                  {
                    "line": 37,
                    "text": "mrta@moph.gov.qa"
                  },
                  {
                    "line": 38,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 39,
                    "text": "18يوم وساعة و20 دقيقة عمل"
                  },
                  {
                    "line": 40,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 41,
                    "text": "لا"
                  },
                  {
                    "line": 42,
                    "text": "نعم"
                  },
                  {
                    "line": 43,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 44,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 45,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 46,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 47,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 48,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 49,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 22553,
    "output_tokens": 72,
    "total_tokens": 22625,
    "provider_total_tokens": 22625,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20289,
    "cache_write_input_tokens": 2263
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4487001729994518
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
              "document_id": "QA-MEDICAL-ESCORT",
              "max_lines": 48
            },
            "name": "read_document",
            "toolUseId": "tooluse_llDVMM5efeeJ4ccXIcLKbc",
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
        "inputTokens": 2263,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20289,
    "cacheReadInputTokens": 20289,
    "cacheWriteInputTokenCount": 2263,
    "cacheWriteInputTokens": 2263,
    "inputTokens": 1,
    "outputTokens": 72,
    "serverToolUsage": {},
    "totalTokens": 22625
  },
  "metrics": {
    "latencyMs": 1699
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
            "document_id": "QA-MEDICAL-ESCORT",
            "max_lines": 48
          },
          "name": "read_document",
          "toolUseId": "tooluse_llDVMM5efeeJ4ccXIcLKbc",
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
          "toolUseId": "tooluse_llDVMM5efeeJ4ccXIcLKbc",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MEDICAL-ESCORT",
                  "title": "طلب مرافقة طبية عند العودة للمريض الذي يتلقى العلاج في الخارج",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%B7%D9%84%D8%A8-%D9%85%D8%B1%D8%A7%D9%81%D9%82%D8%A9-%D8%B7%D8%A8%D9%8A%D8%A9-%D8%B9%D9%86%D8%AF-%D8%A7%D9%84%D8%B9%D9%88%D8%AF%D8%A9-%D9%84%D9%84%D9%85%D8%B1%D9%8A%D8%B6-%D8%A7%D9%84%D8%B0%D9%8A-%D9%8A%D8%AA%D9%84%D9%82%D9%89-%D8%A7%D9%84%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751ae8d1b763781e710f4f",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:09:45.486576+00:00",
                  "sha256": "8a5f9e5b56285c444a68167e676471b862e662a3f4246253bebb5a60ae08705f",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    48
                  ]
                },
                "page": 1,
                "total_lines": 48,
                "start_line": 1,
                "end_line": 48,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%B7%D9%84%D8%A8-%D9%85%D8%B1%D8%A7%D9%81%D9%82%D8%A9-%D8%B7%D8%A8%D9%8A%D8%A9-%D8%B9%D9%86%D8%AF-%D8%A7%D9%84%D8%B9%D9%88%D8%AF%D8%A9-%D9%84%D9%84%D9%85%D8%B1%D9%8A%D8%B6-%D8%A7%D9%84%D8%B0%D9%8A-%D9%8A%D8%AA%D9%84%D9%82%D9%89-%D8%A7%D9%84%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751ae8d1b763781e710f4f#mainContent>"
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
                    "text": "الرعاية الصحية <https://www.sharek.gov.qa/categories/healthcare/676ab790f2726b00916e7da5>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة الصحة العامة <https://www.sharek.gov.qa/categories/ministry-of-public-health/677250014d5ff90fe599791e>"
                  },
                  {
                    "line": 19,
                    "text": "طلب مرافقة طبية عند العودة ..."
                  },
                  {
                    "line": 20,
                    "text": "طلب مرافقة طبية عند العودة للمريض الذي يتلقى العلاج في الخارج"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة الصحة العامة"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الأربعاء, يناير 1, 2025"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى تبديل مرافق المريض بمرافق آخر عند الحاجة، أثناء فترة العلاج بالخارج على نفقة الدولة."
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
                    "text": "تقرير طبي"
                  },
                  {
                    "line": 30,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 31,
                    "text": "يجب أن تستدعي حالة المريض مرافقة طبية."
                  },
                  {
                    "line": 32,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 33,
                    "text": "مجانية"
                  },
                  {
                    "line": 34,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 35,
                    "text": "97433559950+"
                  },
                  {
                    "line": 36,
                    "text": "mrta@moph.gov.qa"
                  },
                  {
                    "line": 37,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 38,
                    "text": "18يوم و75دقيقة عمل"
                  },
                  {
                    "line": 39,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 40,
                    "text": "لا"
                  },
                  {
                    "line": 41,
                    "text": "نعم"
                  },
                  {
                    "line": 42,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 43,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 44,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 45,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 46,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 47,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 48,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 25010,
    "output_tokens": 348,
    "total_tokens": 25358,
    "provider_total_tokens": 25358,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22552,
    "cache_write_input_tokens": 2457
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 6.042150442999628
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استوعبت جميع الوثائق الأربع. الآن أبني الملفين وأحفظهما معاً.\n\n**ملاحظة تحليلية قبل الحفظ:**\n- **تبديل المرافق (QA-REPLACE-COMPANION):** مجانية، 2 يوم و45 دقيقة، وثيقة واحدة (جواز المرافق الجديد)، 5 اشتراطات.\n- **تعويض النفقات (QA-OVERSEAS-REIMBURSE):** مجانية، 28 يوم و35 دقيقة، 7 وثائق، اشتراطان (انتهاء العلاج + تصديق دبلوماسي للفواتير).\n- **إضافة مرافق (QA-ADD-COMPANION):** 18 يوم وساعة و20 دقيقة = 18 يوم و80 دقيقة.\n- **المرافقة الطبية عند العودة (QA-MEDICAL-ESCORT):** 18 يوم و75 دقيقة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_bSsjUNSKviNabHT7i22HD1",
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
        "inputTokens": 2457,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22552,
    "cacheReadInputTokens": 22552,
    "cacheWriteInputTokenCount": 2457,
    "cacheWriteInputTokens": 2457,
    "inputTokens": 1,
    "outputTokens": 348,
    "serverToolUsage": {},
    "totalTokens": 25358
  },
  "metrics": {
    "latencyMs": 5125
  }
}
```

### Model text, verbatim

استوعبت جميع الوثائق الأربع. الآن أبني الملفين وأحفظهما معاً.

**ملاحظة تحليلية قبل الحفظ:**
- **تبديل المرافق (QA-REPLACE-COMPANION):** مجانية، 2 يوم و45 دقيقة، وثيقة واحدة (جواز المرافق الجديد)، 5 اشتراطات.
- **تعويض النفقات (QA-OVERSEAS-REIMBURSE):** مجانية، 28 يوم و35 دقيقة، 7 وثائق، اشتراطان (انتهاء العلاج + تصديق دبلوماسي للفواتير).
- **إضافة مرافق (QA-ADD-COMPANION):** 18 يوم وساعة و20 دقيقة = 18 يوم و80 دقيقة.
- **المرافقة الطبية عند العودة (QA-MEDICAL-ESCORT):** 18 يوم و75 دقيقة.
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
        "text": "استوعبت جميع الوثائق الأربع. الآن أبني الملفين وأحفظهما معاً.\n\n**ملاحظة تحليلية قبل الحفظ:**\n- **تبديل المرافق (QA-REPLACE-COMPANION):** مجانية، 2 يوم و45 دقيقة، وثيقة واحدة (جواز المرافق الجديد)، 5 اشتراطات.\n- **تعويض النفقات (QA-OVERSEAS-REIMBURSE):** مجانية، 28 يوم و35 دقيقة، 7 وثائق، اشتراطان (انتهاء العلاج + تصديق دبلوماسي للفواتير).\n- **إضافة مرافق (QA-ADD-COMPANION):** 18 يوم وساعة و20 دقيقة = 18 يوم و80 دقيقة.\n- **المرافقة الطبية عند العودة (QA-MEDICAL-ESCORT):** 18 يوم و75 دقيقة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_bSsjUNSKviNabHT7i22HD1",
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
          "toolUseId": "tooluse_bSsjUNSKviNabHT7i22HD1",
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 25395,
    "output_tokens": 4755,
    "total_tokens": 30150,
    "provider_total_tokens": 30150,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25009,
    "cache_write_input_tokens": 385
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 40.748258055000406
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
              "request_id": "overseas-treatment-companion-bundle-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"replacement\\\",\\n  \\\"service_fee_qar\\\": 0,\\n  \\\"published_days\\\": 2,\\n  \\\"published_extra_minutes\\\": 45,\\n  \\\"valid_treatment_approval_required\\\": true,\\n  \\\"medical_report_listed\\\": false,\\n  \\\"published_min_age\\\": 18,\\n  \\\"published_max_age\\\": 65,\\n  \\\"published_chronic_medication_months\\\": 2,\\n  \\\"requirements\\\": [\\n    \\\"وجود موافقة علاج في الخارج سارية\\\",\\n    \\\"أن يكون المرافق الجديد من درجة القرابة الأولى أو الثانية أو من المحارم\\\",\\n    \\\"ألا يقل سن المرافق عن 18 عاماً ولا يزيد عن 65 عاماً\\\",\\n    \\\"ألا يعاني المرافق من مشاكل صحية تمنعه من رعاية المريض\\\",\\n    \\\"إذا كان المرافق مصاباً بأمراض مزمنة (كالسكر والضغط وغيرها) فعليه توفير أدويته لمدة لا تقل عن شهرين\\\"\\n  ],\\n  \\\"reimbursement\\\": {\\n    \\\"after_treatment_end\\\": true,\\n    \\\"after_return\\\": true,\\n    \\\"diplomatic_invoice_attestation_required\\\": true,\\n    \\\"published_days\\\": 28,\\n    \\\"published_extra_minutes\\\": 35,\\n    \\\"fee_qar\\\": 0,\\n    \\\"documents\\\": [\\n      \\\"تقرير طبي\\\",\\n      \\\"حركات السفر من مطراش\\\",\\n      \\\"صورة من جواز السفر (للمريض)\\\",\\n      \\\"صورة من جواز السفر (للمرافقين)\\\",\\n      \\\"فواتير التذاكر (الأصلية)\\\",\\n      \\\"فواتير العلاج (الأصلية)\\\",\\n      \\\"شهادة IBAN (للمريض أو المفوض رسمياً عنه)\\\"\\n    ]\\n  },\\n  \\\"escort_note\\\": {\\n    \\\"addition\\\": {\\n      \\\"description\\\": \\\"خدمة منفصلة لإضافة مرافق إضافي خلال فترة العلاج — لا تستبدل مرافقاً قائماً\\\",\\n      \\\"service_fee_qar\\\": 0,\\n      \\\"published_days\\\": 18,\\n      \\\"published_extra_minutes\\\": 80,\\n      \\\"documents\\\": [\\\"تقرير طبي\\\", \\\"جواز السفر (للمرافق)\\\"]\\n    },\\n    \\\"medical_escort_on_return\\\": {\\n      \\\"description\\\": \\\"خدمة منفصلة لطلب مرافقة طبية عند عودة المريض — تُقدَّم عند استدعاء الحالة الصحية لذلك، وليست تبديلاً للمرافق ولا تعويضاً للنفقات\\\",\\n      \\\"service_fee_qar\\\": 0,\\n      \\\"published_days\\\": 18,\\n      \\\"published_extra_minutes\\\": 75,\\n      \\\"documents\\\": [\\\"تقرير طبي\\\"]\\n    }\\n  },\\n  \\\"unknown_inputs\\\": {\\n    \\\"patient_identity\\\": null,\\n    \\\"companion_identity\\\": null,\\n    \\\"age\\\": null,\\n    \\\"relationship\\\": null,\\n    \\\"health\\\": null,\\n    \\\"approval\\\": null,\\n    \\\"expense_records\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة الأدلة والحدود — حزمة تبديل المرافق وتعويض النفقات\\n\\n## مصادر البيانات\\n\\n| الوثيقة | المعرّف | التاريخ المنشور |\\n|---------|---------|----------------|\\n| تبديل مرافق للمريض الذي يتلقى العلاج في الخارج | QA-REPLACE-COMPANION | 1 يناير 2025 (تاريخ المنشور من البطاقة) |\\n| طلب تعويض نفقات علاج في الخارج | QA-OVERSEAS-REIMBURSE | 1 يناير 2025 |\\n| إضافة مرافق لمريض يتلقى العلاج في الخارج | QA-ADD-COMPANION | 1 يناير 2025 |\\n| طلب مرافقة طبية عند العودة للمريض الذي يتلقى العلاج في الخارج | QA-MEDICAL-ESCORT | 1 يناير 2025 |\\n\\n---\\n\\n## قسم A — تبديل المرافق (scope = replacement)\\n\\n### حقول result.json → الاشتراطات والوثائق\\n\\n- **valid_treatment_approval_required = true**\\n  [QA-REPLACE-COMPANION#p1:L31-L31]: «وجود موافقة علاج في الخارج سارية»\\n\\n- **medical_report_listed = false**\\n  لا تذكر بطاقة QA-REPLACE-COMPANION تقريراً طبياً ضمن الوثائق المطلوبة.\\n  الوثيقة الوحيدة المطلوبة: [QA-REPLACE-COMPANION#p1:L29-L29] «صورة من جواز السفر (للمرافق الجديد)».\\n\\n- **published_min_age = 18, published_max_age = 65**\\n  [QA-REPLACE-COMPANION#p1:L34-L34]: «ألا يقل سن المرافق عن ثمانية عشر عاماً ولا يزيد عن خمس وستين عاماً»\\n\\n- **published_chronic_medication_months = 2**\\n  [QA-REPLACE-COMPANION#p1:L36-L36]: «فعليه توفير الأدوية الخاصة به لمدة لا تقل عن شهرين»\\n\\n- **service_fee_qar = 0**\\n  [QA-REPLACE-COMPANION#p1:L38-L38]: «مجانية»\\n\\n- **published_days = 2, published_extra_minutes = 45**\\n  [QA-REPLACE-COMPANION#p1:L43-L43]: «2 يوم و45 دقيقة عمل»\\n  ← الأيام نُقلت كما وردت (2)؛ الدقائق نُقلت مباشرةً (45) دون تحويل أيام إلى ساعات.\\n\\n- **اشتراط القرابة**\\n  [QA-REPLACE-COMPANION#p1:L33-L33]: «أن يكون من درجة القرابة الأولى أو الثانية أو من المحارم»\\n\\n- **الاشتراط الصحي للمرافق**\\n  [QA-REPLACE-COMPANION#p1:L35-L35]: «ألا يعاني من مشاكل صحية تمنعه من رعاية المريض»\\n\\n---\\n\\n## قسم B — تعويض النفقات (reimbursement)\\n\\n- **after_treatment_end = true**\\n  [QA-OVERSEAS-REIMBURSE#p1:L37-L37]: «يجب أن تكون فترة العلاج في الخارج قد انتهت»\\n\\n- **after_return = true**\\n  [QA-OVERSEAS-REIMBURSE#p1:L25-L25]: «تعويض عن نفقات العلاج التي دفعها المريض الذي تلقى العلاج في الخارج على نفقة الدولة، وذلك بعد عودته إلى قطر»\\n\\n- **diplomatic_invoice_attestation_required = true**\\n  [QA-OVERSEAS-REIMBURSE#p1:L38-L38]: «يجب أن تكون الفواتير مصدّقة من قبل الممثل الدبلوماسي لدولة قطر في بلد العلاج»\\n\\n- **fee_qar = 0**\\n  [QA-OVERSEAS-REIMBURSE#p1:L40-L40]: «مجانية»\\n\\n- **published_days = 28, published_extra_minutes = 35**\\n  [QA-OVERSEAS-REIMBURSE#p1:L45-L45]: «28 يوم و35 دقيقة عمل»\\n  ← 35 دقيقة نُقلت مباشرةً دون تحويل أي شيء.\\n\\n- **قائمة المستندات (7 بنود)**\\n  [QA-OVERSEAS-REIMBURSE#p1:L29-L35]: تقرير طبي / حركات السفر من مطراش / جواز المريض / جواز المرافقين / فواتير التذاكر الأصلية / فواتير العلاج الأصلية / شهادة IBAN\\n\\n---\\n\\n## قسم C — المقارنة بين الخدمات الثلاث المجاورة\\n\\n### إضافة مرافق (QA-ADD-COMPANION)\\n- الهدف: إضافة مرافق **إضافي** — لا استبدال.\\n  [QA-ADD-COMPANION#p1:L25-L25]\\n- الوثائق: تقرير طبي + جواز سفر المرافق.\\n  [QA-ADD-COMPANION#p1:L29-L30]\\n- الاشتراط: موافقة علاج سارية.\\n  [QA-ADD-COMPANION#p1:L32-L32]\\n- الوقت: «18يوم وساعة و20 دقيقة عمل» [QA-ADD-COMPANION#p1:L39-L39]\\n  ← الساعة (60 دقيقة) + 20 دقيقة = **80 دقيقة** في published_extra_minutes؛ لم تُحوَّل إلى أيام.\\n- لا تذكر البطاقة اشتراطات عمر أو قرابة أو صحة أو دواء مزمن.\\n\\n### المرافقة الطبية عند العودة (QA-MEDICAL-ESCORT)\\n- الهدف: مرافقة طبية وقت رحلة العودة حين تستدعي الحالة الصحية ذلك.\\n  [QA-MEDICAL-ESCORT#p1:L25-L25] (ملاحظة: نص الوصف في البطاقة يذكر «تبديل المرافق» لكن العنوان وسياق الخدمة يُشيران إلى المرافقة الطبية — انظر حدود الاستخراج أدناه)\\n- الوثيقة: تقرير طبي فقط.\\n  [QA-MEDICAL-ESCORT#p1:L29-L29]\\n- الاشتراط: «يجب أن تستدعي حالة المريض مرافقة طبية».\\n  [QA-MEDICAL-ESCORT#p1:L31-L31]\\n- الوقت: «18يوم و75دقيقة عمل» [QA-MEDICAL-ESCORT#p1:L38-L38]\\n  ← 75 دقيقة نُقلت مباشرةً في published_extra_minutes.\\n- مجانية: [QA-MEDICAL-ESCORT#p1:L33-L33]\\n\\n### جدول الفروق الجوهرية\\n\\n| العنصر | تبديل مرافق | إضافة مرافق | مرافقة طبية عند العودة | تعويض النفقات |\\n|--------|-------------|-------------|------------------------|---------------|\\n| توقيت الطلب | أثناء العلاج | أثناء العلاج | عند العودة | بعد العودة لقطر |\\n| الهدف | استبدال المرافق الحالي | ضم مرافق إضافي | إرسال مرافق طبي | استرداد نفقات دفعها المريض |\\n| وثائق المرافق | جواز السفر فقط | تقرير طبي + جواز | تقرير طبي | جواز السفر (للمرافقين) |\\n| اشتراط عمر القرابة | نعم (18–65، قرابة أولى/ثانية) | غير منشور في البطاقة | غير منشور | غير منشور |\\n| تصديق دبلوماسي | لا ينطبق | لا ينطبق | لا ينطبق | **نعم** — مطلوب للفواتير |\\n| الوقت المقدر | 2 يوم و45 د | 18 يوم و80 د | 18 يوم و75 د | 28 يوم و35 د |\\n\\n---\\n\\n## قسم D — حدود وملاحظات\\n\\n1. **تاريخ السريان غير محدد:** جميع الوثائق لا تحمل `effective_from` أو `effective_until`؛ تاريخ الاستخراج (نوفمبر 2026) ليس تاريخ سريان.\\n\\n2. **المراجعة البشرية معلّقة:** `human_review_pending = true` في جميع الوثائق الأربع؛ احتمال وجود خطأ في الاستخراج قائم.\\n\\n3. **نص وصف QA-MEDICAL-ESCORT غير متسق:** السطر 25 يقول «تبديل مرافق المريض بمرافق آخر» لكن العنوان (السطر 20) يقول «مرافقة طبية عند العودة». يبدو أن الوصف منسوخ خطأً من بطاقة تبديل المرافق. المعاملة هنا تعتمد العنوان واشتراط \\\"تستدعي حالة المريض\\\".\\n\\n4. **published_min_age / published_max_age / published_chronic_medication_months** تُعيَّن بـ null في الخدمات التي لم تنشر هذه الاشتراطات صراحةً (الإضافة والمرافقة الطبية والتعويض) — عدم النشر لا يعني الإعفاء.\\n\\n5. **unknown_inputs:** هوية المريض والمرافق والعمر وصلة القرابة والحالة الصحية وحالة الموافقة وسجلات النفقات جميعها غير متوفرة — لذا لا يمكن تقييم الاستيفاء الفعلي لأي اشتراط.\\n\\n6. **\\\"رقمية غير مكتملة\\\":** خدمات التبديل والإضافة والمرافقة الطبية وُصفت بـ«رقمية غير مكتملة» — قد تتطلب خطوات غير رقمية. خدمة التعويض وُصفت بـ«رقمية ذاتية».\\n\\n7. **معلومات التواصل مشتركة:** الرقم mrta@moph.gov.qa والهاتف 97433559950+ مشتركان بين جميع البطاقات الأربع.\\n\\n---\\n\\n*أُعدَّت هذه الحزمة اعتماداً على نصوص مستخرجة من منصة شارك (sharek.gov.qa) التابعة لوزارة الصحة العامة القطرية، بتاريخ استخراج نوفمبر 2026. للتأكد من صحة المعلومات راجع الجهة المختصة مباشرة.*\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_PXEQg6S6jJ4lTB96PXq4tZ",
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
        "inputTokens": 385,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25009,
    "cacheReadInputTokens": 25009,
    "cacheWriteInputTokenCount": 385,
    "cacheWriteInputTokens": 385,
    "inputTokens": 1,
    "outputTokens": 4755,
    "serverToolUsage": {},
    "totalTokens": 30150
  },
  "metrics": {
    "latencyMs": 39898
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
            "request_id": "overseas-treatment-companion-bundle-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"replacement\\\",\\n  \\\"service_fee_qar\\\": 0,\\n  \\\"published_days\\\": 2,\\n  \\\"published_extra_minutes\\\": 45,\\n  \\\"valid_treatment_approval_required\\\": true,\\n  \\\"medical_report_listed\\\": false,\\n  \\\"published_min_age\\\": 18,\\n  \\\"published_max_age\\\": 65,\\n  \\\"published_chronic_medication_months\\\": 2,\\n  \\\"requirements\\\": [\\n    \\\"وجود موافقة علاج في الخارج سارية\\\",\\n    \\\"أن يكون المرافق الجديد من درجة القرابة الأولى أو الثانية أو من المحارم\\\",\\n    \\\"ألا يقل سن المرافق عن 18 عاماً ولا يزيد عن 65 عاماً\\\",\\n    \\\"ألا يعاني المرافق من مشاكل صحية تمنعه من رعاية المريض\\\",\\n    \\\"إذا كان المرافق مصاباً بأمراض مزمنة (كالسكر والضغط وغيرها) فعليه توفير أدويته لمدة لا تقل عن شهرين\\\"\\n  ],\\n  \\\"reimbursement\\\": {\\n    \\\"after_treatment_end\\\": true,\\n    \\\"after_return\\\": true,\\n    \\\"diplomatic_invoice_attestation_required\\\": true,\\n    \\\"published_days\\\": 28,\\n    \\\"published_extra_minutes\\\": 35,\\n    \\\"fee_qar\\\": 0,\\n    \\\"documents\\\": [\\n      \\\"تقرير طبي\\\",\\n      \\\"حركات السفر من مطراش\\\",\\n      \\\"صورة من جواز السفر (للمريض)\\\",\\n      \\\"صورة من جواز السفر (للمرافقين)\\\",\\n      \\\"فواتير التذاكر (الأصلية)\\\",\\n      \\\"فواتير العلاج (الأصلية)\\\",\\n      \\\"شهادة IBAN (للمريض أو المفوض رسمياً عنه)\\\"\\n    ]\\n  },\\n  \\\"escort_note\\\": {\\n    \\\"addition\\\": {\\n      \\\"description\\\": \\\"خدمة منفصلة لإضافة مرافق إضافي خلال فترة العلاج — لا تستبدل مرافقاً قائماً\\\",\\n      \\\"service_fee_qar\\\": 0,\\n      \\\"published_days\\\": 18,\\n      \\\"published_extra_minutes\\\": 80,\\n      \\\"documents\\\": [\\\"تقرير طبي\\\", \\\"جواز السفر (للمرافق)\\\"]\\n    },\\n    \\\"medical_escort_on_return\\\": {\\n      \\\"description\\\": \\\"خدمة منفصلة لطلب مرافقة طبية عند عودة المريض — تُقدَّم عند استدعاء الحالة الصحية لذلك، وليست تبديلاً للمرافق ولا تعويضاً للنفقات\\\",\\n      \\\"service_fee_qar\\\": 0,\\n      \\\"published_days\\\": 18,\\n      \\\"published_extra_minutes\\\": 75,\\n      \\\"documents\\\": [\\\"تقرير طبي\\\"]\\n    }\\n  },\\n  \\\"unknown_inputs\\\": {\\n    \\\"patient_identity\\\": null,\\n    \\\"companion_identity\\\": null,\\n    \\\"age\\\": null,\\n    \\\"relationship\\\": null,\\n    \\\"health\\\": null,\\n    \\\"approval\\\": null,\\n    \\\"expense_records\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة الأدلة والحدود — حزمة تبديل المرافق وتعويض النفقات\\n\\n## مصادر البيانات\\n\\n| الوثيقة | المعرّف | التاريخ المنشور |\\n|---------|---------|----------------|\\n| تبديل مرافق للمريض الذي يتلقى العلاج في الخارج | QA-REPLACE-COMPANION | 1 يناير 2025 (تاريخ المنشور من البطاقة) |\\n| طلب تعويض نفقات علاج في الخارج | QA-OVERSEAS-REIMBURSE | 1 يناير 2025 |\\n| إضافة مرافق لمريض يتلقى العلاج في الخارج | QA-ADD-COMPANION | 1 يناير 2025 |\\n| طلب مرافقة طبية عند العودة للمريض الذي يتلقى العلاج في الخارج | QA-MEDICAL-ESCORT | 1 يناير 2025 |\\n\\n---\\n\\n## قسم A — تبديل المرافق (scope = replacement)\\n\\n### حقول result.json → الاشتراطات والوثائق\\n\\n- **valid_treatment_approval_required = true**\\n  [QA-REPLACE-COMPANION#p1:L31-L31]: «وجود موافقة علاج في الخارج سارية»\\n\\n- **medical_report_listed = false**\\n  لا تذكر بطاقة QA-REPLACE-COMPANION تقريراً طبياً ضمن الوثائق المطلوبة.\\n  الوثيقة الوحيدة المطلوبة: [QA-REPLACE-COMPANION#p1:L29-L29] «صورة من جواز السفر (للمرافق الجديد)».\\n\\n- **published_min_age = 18, published_max_age = 65**\\n  [QA-REPLACE-COMPANION#p1:L34-L34]: «ألا يقل سن المرافق عن ثمانية عشر عاماً ولا يزيد عن خمس وستين عاماً»\\n\\n- **published_chronic_medication_months = 2**\\n  [QA-REPLACE-COMPANION#p1:L36-L36]: «فعليه توفير الأدوية الخاصة به لمدة لا تقل عن شهرين»\\n\\n- **service_fee_qar = 0**\\n  [QA-REPLACE-COMPANION#p1:L38-L38]: «مجانية»\\n\\n- **published_days = 2, published_extra_minutes = 45**\\n  [QA-REPLACE-COMPANION#p1:L43-L43]: «2 يوم و45 دقيقة عمل»\\n  ← الأيام نُقلت كما وردت (2)؛ الدقائق نُقلت مباشرةً (45) دون تحويل أيام إلى ساعات.\\n\\n- **اشتراط القرابة**\\n  [QA-REPLACE-COMPANION#p1:L33-L33]: «أن يكون من درجة القرابة الأولى أو الثانية أو من المحارم»\\n\\n- **الاشتراط الصحي للمرافق**\\n  [QA-REPLACE-COMPANION#p1:L35-L35]: «ألا يعاني من مشاكل صحية تمنعه من رعاية المريض»\\n\\n---\\n\\n## قسم B — تعويض النفقات (reimbursement)\\n\\n- **after_treatment_end = true**\\n  [QA-OVERSEAS-REIMBURSE#p1:L37-L37]: «يجب أن تكون فترة العلاج في الخارج قد انتهت»\\n\\n- **after_return = true**\\n  [QA-OVERSEAS-REIMBURSE#p1:L25-L25]: «تعويض عن نفقات العلاج التي دفعها المريض الذي تلقى العلاج في الخارج على نفقة الدولة، وذلك بعد عودته إلى قطر»\\n\\n- **diplomatic_invoice_attestation_required = true**\\n  [QA-OVERSEAS-REIMBURSE#p1:L38-L38]: «يجب أن تكون الفواتير مصدّقة من قبل الممثل الدبلوماسي لدولة قطر في بلد العلاج»\\n\\n- **fee_qar = 0**\\n  [QA-OVERSEAS-REIMBURSE#p1:L40-L40]: «مجانية»\\n\\n- **published_days = 28, published_extra_minutes = 35**\\n  [QA-OVERSEAS-REIMBURSE#p1:L45-L45]: «28 يوم و35 دقيقة عمل»\\n  ← 35 دقيقة نُقلت مباشرةً دون تحويل أي شيء.\\n\\n- **قائمة المستندات (7 بنود)**\\n  [QA-OVERSEAS-REIMBURSE#p1:L29-L35]: تقرير طبي / حركات السفر من مطراش / جواز المريض / جواز المرافقين / فواتير التذاكر الأصلية / فواتير العلاج الأصلية / شهادة IBAN\\n\\n---\\n\\n## قسم C — المقارنة بين الخدمات الثلاث المجاورة\\n\\n### إضافة مرافق (QA-ADD-COMPANION)\\n- الهدف: إضافة مرافق **إضافي** — لا استبدال.\\n  [QA-ADD-COMPANION#p1:L25-L25]\\n- الوثائق: تقرير طبي + جواز سفر المرافق.\\n  [QA-ADD-COMPANION#p1:L29-L30]\\n- الاشتراط: موافقة علاج سارية.\\n  [QA-ADD-COMPANION#p1:L32-L32]\\n- الوقت: «18يوم وساعة و20 دقيقة عمل» [QA-ADD-COMPANION#p1:L39-L39]\\n  ← الساعة (60 دقيقة) + 20 دقيقة = **80 دقيقة** في published_extra_minutes؛ لم تُحوَّل إلى أيام.\\n- لا تذكر البطاقة اشتراطات عمر أو قرابة أو صحة أو دواء مزمن.\\n\\n### المرافقة الطبية عند العودة (QA-MEDICAL-ESCORT)\\n- الهدف: مرافقة طبية وقت رحلة العودة حين تستدعي الحالة الصحية ذلك.\\n  [QA-MEDICAL-ESCORT#p1:L25-L25] (ملاحظة: نص الوصف في البطاقة يذكر «تبديل المرافق» لكن العنوان وسياق الخدمة يُشيران إلى المرافقة الطبية — انظر حدود الاستخراج أدناه)\\n- الوثيقة: تقرير طبي فقط.\\n  [QA-MEDICAL-ESCORT#p1:L29-L29]\\n- الاشتراط: «يجب أن تستدعي حالة المريض مرافقة طبية».\\n  [QA-MEDICAL-ESCORT#p1:L31-L31]\\n- الوقت: «18يوم و75دقيقة عمل» [QA-MEDICAL-ESCORT#p1:L38-L38]\\n  ← 75 دقيقة نُقلت مباشرةً في published_extra_minutes.\\n- مجانية: [QA-MEDICAL-ESCORT#p1:L33-L33]\\n\\n### جدول الفروق الجوهرية\\n\\n| العنصر | تبديل مرافق | إضافة مرافق | مرافقة طبية عند العودة | تعويض النفقات |\\n|--------|-------------|-------------|------------------------|---------------|\\n| توقيت الطلب | أثناء العلاج | أثناء العلاج | عند العودة | بعد العودة لقطر |\\n| الهدف | استبدال المرافق الحالي | ضم مرافق إضافي | إرسال مرافق طبي | استرداد نفقات دفعها المريض |\\n| وثائق المرافق | جواز السفر فقط | تقرير طبي + جواز | تقرير طبي | جواز السفر (للمرافقين) |\\n| اشتراط عمر القرابة | نعم (18–65، قرابة أولى/ثانية) | غير منشور في البطاقة | غير منشور | غير منشور |\\n| تصديق دبلوماسي | لا ينطبق | لا ينطبق | لا ينطبق | **نعم** — مطلوب للفواتير |\\n| الوقت المقدر | 2 يوم و45 د | 18 يوم و80 د | 18 يوم و75 د | 28 يوم و35 د |\\n\\n---\\n\\n## قسم D — حدود وملاحظات\\n\\n1. **تاريخ السريان غير محدد:** جميع الوثائق لا تحمل `effective_from` أو `effective_until`؛ تاريخ الاستخراج (نوفمبر 2026) ليس تاريخ سريان.\\n\\n2. **المراجعة البشرية معلّقة:** `human_review_pending = true` في جميع الوثائق الأربع؛ احتمال وجود خطأ في الاستخراج قائم.\\n\\n3. **نص وصف QA-MEDICAL-ESCORT غير متسق:** السطر 25 يقول «تبديل مرافق المريض بمرافق آخر» لكن العنوان (السطر 20) يقول «مرافقة طبية عند العودة». يبدو أن الوصف منسوخ خطأً من بطاقة تبديل المرافق. المعاملة هنا تعتمد العنوان واشتراط \\\"تستدعي حالة المريض\\\".\\n\\n4. **published_min_age / published_max_age / published_chronic_medication_months** تُعيَّن بـ null في الخدمات التي لم تنشر هذه الاشتراطات صراحةً (الإضافة والمرافقة الطبية والتعويض) — عدم النشر لا يعني الإعفاء.\\n\\n5. **unknown_inputs:** هوية المريض والمرافق والعمر وصلة القرابة والحالة الصحية وحالة الموافقة وسجلات النفقات جميعها غير متوفرة — لذا لا يمكن تقييم الاستيفاء الفعلي لأي اشتراط.\\n\\n6. **\\\"رقمية غير مكتملة\\\":** خدمات التبديل والإضافة والمرافقة الطبية وُصفت بـ«رقمية غير مكتملة» — قد تتطلب خطوات غير رقمية. خدمة التعويض وُصفت بـ«رقمية ذاتية».\\n\\n7. **معلومات التواصل مشتركة:** الرقم mrta@moph.gov.qa والهاتف 97433559950+ مشتركان بين جميع البطاقات الأربع.\\n\\n---\\n\\n*أُعدَّت هذه الحزمة اعتماداً على نصوص مستخرجة من منصة شارك (sharek.gov.qa) التابعة لوزارة الصحة العامة القطرية، بتاريخ استخراج نوفمبر 2026. للتأكد من صحة المعلومات راجع الجهة المختصة مباشرة.*\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_PXEQg6S6jJ4lTB96PXq4tZ",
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
          "toolUseId": "tooluse_PXEQg6S6jJ4lTB96PXq4tZ",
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 30244,
    "output_tokens": 4305,
    "total_tokens": 34549,
    "provider_total_tokens": 34549,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25394,
    "cache_write_input_tokens": 4849
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 28.9480225719999
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن المشكلة في الـ JSON الذي يحتوي على أسطر جديدة متداخلة. سأبني المحتوى بشكل آمن:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "overseas-companion-bundle-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"replacement\\\",\\n  \\\"service_fee_qar\\\": 0,\\n  \\\"published_days\\\": 2,\\n  \\\"published_extra_minutes\\\": 45,\\n  \\\"valid_treatment_approval_required\\\": true,\\n  \\\"medical_report_listed\\\": false,\\n  \\\"published_min_age\\\": 18,\\n  \\\"published_max_age\\\": 65,\\n  \\\"published_chronic_medication_months\\\": 2,\\n  \\\"requirements\\\": [\\n    \\\"وجود موافقة علاج في الخارج سارية\\\",\\n    \\\"أن يكون المرافق الجديد من درجة القرابة الأولى أو الثانية أو من المحارم\\\",\\n    \\\"ألا يقل سن المرافق عن 18 عاماً ولا يزيد عن 65 عاماً\\\",\\n    \\\"ألا يعاني المرافق من مشاكل صحية تمنعه من رعاية المريض\\\",\\n    \\\"إذا كان المرافق مصاباً بأمراض مزمنة فعليه توفير أدويته لمدة لا تقل عن شهرين\\\"\\n  ],\\n  \\\"reimbursement\\\": {\\n    \\\"after_treatment_end\\\": true,\\n    \\\"after_return\\\": true,\\n    \\\"diplomatic_invoice_attestation_required\\\": true,\\n    \\\"published_days\\\": 28,\\n    \\\"published_extra_minutes\\\": 35,\\n    \\\"fee_qar\\\": 0,\\n    \\\"documents\\\": [\\n      \\\"تقرير طبي\\\",\\n      \\\"حركات السفر من مطراش\\\",\\n      \\\"صورة من جواز السفر للمريض\\\",\\n      \\\"صورة من جواز السفر للمرافقين\\\",\\n      \\\"فواتير التذاكر الأصلية\\\",\\n      \\\"فواتير العلاج الأصلية\\\",\\n      \\\"شهادة IBAN للمريض أو المفوض رسمياً عنه\\\"\\n    ]\\n  },\\n  \\\"escort_note\\\": {\\n    \\\"addition\\\": {\\n      \\\"description\\\": \\\"خدمة منفصلة لإضافة مرافق إضافي خلال فترة العلاج وليست استبدالاً\\\",\\n      \\\"service_fee_qar\\\": 0,\\n      \\\"published_days\\\": 18,\\n      \\\"published_extra_minutes\\\": 80,\\n      \\\"documents\\\": [\\\"تقرير طبي\\\", \\\"جواز السفر للمرافق\\\"]\\n    },\\n    \\\"medical_escort_on_return\\\": {\\n      \\\"description\\\": \\\"خدمة منفصلة لطلب مرافقة طبية عند عودة المريض وتُقدَّم حين تستدعي الحالة الصحية ذلك وليست تبديلاً للمرافق ولا تعويضاً للنفقات\\\",\\n      \\\"service_fee_qar\\\": 0,\\n      \\\"published_days\\\": 18,\\n      \\\"published_extra_minutes\\\": 75,\\n      \\\"documents\\\": [\\\"تقرير طبي\\\"]\\n    }\\n  },\\n  \\\"unknown_inputs\\\": {\\n    \\\"patient_identity\\\": null,\\n    \\\"companion_identity\\\": null,\\n    \\\"age\\\": null,\\n    \\\"relationship\\\": null,\\n    \\\"health\\\": null,\\n    \\\"approval\\\": null,\\n    \\\"expense_records\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة الأدلة والحدود\\n\\n## مصادر البيانات\\n\\n| الوثيقة | المعرّف | تاريخ المنشور |\\n|---------|---------|---------------|\\n| تبديل مرافق للمريض الذي يتلقى العلاج في الخارج | QA-REPLACE-COMPANION | 1 يناير 2025 |\\n| طلب تعويض نفقات علاج في الخارج | QA-OVERSEAS-REIMBURSE | 1 يناير 2025 |\\n| إضافة مرافق لمريض يتلقى العلاج في الخارج | QA-ADD-COMPANION | 1 يناير 2025 |\\n| طلب مرافقة طبية عند العودة للمريض الذي يتلقى العلاج في الخارج | QA-MEDICAL-ESCORT | 1 يناير 2025 |\\n\\n---\\n\\n## قسم A — تبديل المرافق (scope = replacement)\\n\\n**valid_treatment_approval_required = true**\\nالمصدر: [QA-REPLACE-COMPANION#p1:L31-L31] وجود موافقة علاج في الخارج سارية.\\n\\n**medical_report_listed = false**\\nبطاقة QA-REPLACE-COMPANION لا تذكر تقريراً طبياً ضمن الوثائق المطلوبة.\\nالوثيقة الوحيدة: [QA-REPLACE-COMPANION#p1:L29-L29] صورة من جواز السفر للمرافق الجديد.\\n\\n**published_min_age = 18, published_max_age = 65**\\nالمصدر: [QA-REPLACE-COMPANION#p1:L34-L34] ألا يقل سن المرافق عن ثمانية عشر عاماً ولا يزيد عن خمس وستين عاماً.\\n\\n**published_chronic_medication_months = 2**\\nالمصدر: [QA-REPLACE-COMPANION#p1:L36-L36] فعليه توفير الأدوية الخاصة به لمدة لا تقل عن شهرين.\\n\\n**service_fee_qar = 0**\\nالمصدر: [QA-REPLACE-COMPANION#p1:L38-L38] مجانية.\\n\\n**published_days = 2, published_extra_minutes = 45**\\nالمصدر: [QA-REPLACE-COMPANION#p1:L43-L43] 2 يوم و45 دقيقة عمل.\\nالأيام نُقلت كما وردت. الدقائق نُقلت مباشرة دون تحويل.\\n\\n**اشتراط القرابة**\\nالمصدر: [QA-REPLACE-COMPANION#p1:L33-L33] أن يكون من درجة القرابة الأولى أو الثانية أو من المحارم.\\n\\n**الاشتراط الصحي**\\nالمصدر: [QA-REPLACE-COMPANION#p1:L35-L35] ألا يعاني من مشاكل صحية تمنعه من رعاية المريض.\\n\\n---\\n\\n## قسم B — تعويض النفقات (reimbursement)\\n\\n**after_treatment_end = true**\\nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L37-L37] يجب أن تكون فترة العلاج في الخارج قد انتهت.\\n\\n**after_return = true**\\nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L25-L25] وذلك بعد عودته إلى قطر.\\n\\n**diplomatic_invoice_attestation_required = true**\\nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L38-L38] يجب أن تكون الفواتير مصدّقة من قبل الممثل الدبلوماسي لدولة قطر في بلد العلاج.\\n\\n**fee_qar = 0**\\nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L40-L40] مجانية.\\n\\n**published_days = 28, published_extra_minutes = 35**\\nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L45-L45] 28 يوم و35 دقيقة عمل.\\n\\n**قائمة المستندات**\\nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L29-L35]\\n1. تقرير طبي\\n2. حركات السفر من مطراش\\n3. صورة من جواز السفر للمريض\\n4. صورة من جواز السفر للمرافقين\\n5. فواتير التذاكر الأصلية\\n6. فواتير العلاج الأصلية\\n7. شهادة IBAN للمريض أو المفوض رسمياً عنه\\n\\n---\\n\\n## قسم C — المقارنة بين الخدمات المجاورة\\n\\n### إضافة مرافق (QA-ADD-COMPANION)\\n- الهدف: إضافة مرافق إضافي وليس استبدالاً. [QA-ADD-COMPANION#p1:L25-L25]\\n- الوثائق: تقرير طبي وجواز سفر المرافق. [QA-ADD-COMPANION#p1:L29-L30]\\n- الاشتراط: موافقة علاج سارية. [QA-ADD-COMPANION#p1:L32-L32]\\n- الوقت: [QA-ADD-COMPANION#p1:L39-L39] 18يوم وساعة و20 دقيقة عمل.\\n  حساب published_extra_minutes: 60 دقيقة (الساعة) + 20 دقيقة = 80 دقيقة. لم تُحوَّل الساعة إلى أجزاء من يوم.\\n- لا تذكر البطاقة اشتراطات عمر أو قرابة أو صحة أو دواء مزمن.\\n\\n### المرافقة الطبية عند العودة (QA-MEDICAL-ESCORT)\\n- الهدف: مرافقة طبية وقت رحلة العودة حين تستدعي الحالة الصحية ذلك.\\n- الوثيقة: تقرير طبي فقط. [QA-MEDICAL-ESCORT#p1:L29-L29]\\n- الاشتراط: يجب أن تستدعي حالة المريض مرافقة طبية. [QA-MEDICAL-ESCORT#p1:L31-L31]\\n- الوقت: [QA-MEDICAL-ESCORT#p1:L38-L38] 18يوم و75دقيقة عمل.\\n- مجانية. [QA-MEDICAL-ESCORT#p1:L33-L33]\\n\\n### جدول الفروق الجوهرية\\n\\n| العنصر | تبديل مرافق | إضافة مرافق | مرافقة طبية عند العودة | تعويض النفقات |\\n|--------|-------------|-------------|------------------------|---------------|\\n| توقيت الطلب | أثناء العلاج | أثناء العلاج | عند العودة | بعد العودة لقطر |\\n| الهدف | استبدال المرافق الحالي | ضم مرافق إضافي | إرسال مرافق طبي | استرداد نفقات دفعها المريض |\\n| وثائق المرافق | جواز السفر فقط | تقرير طبي وجواز | تقرير طبي | جواز السفر للمرافقين |\\n| اشتراطات عمر وقرابة | نعم 18-65 وقرابة أولى/ثانية | غير منشورة في البطاقة | غير منشورة | غير منشورة |\\n| تصديق دبلوماسي للفواتير | لا ينطبق | لا ينطبق | لا ينطبق | نعم مطلوب |\\n| الوقت المقدر | 2 يوم 45 د | 18 يوم 80 د | 18 يوم 75 د | 28 يوم 35 د |\\n\\n---\\n\\n## قسم D — حدود وتحفظات\\n\\n1. تاريخ السريان غير محدد: جميع الوثائق لا تحمل effective_from أو effective_until. تاريخ الاستخراج نوفمبر 2026 ليس تاريخ سريان.\\n\\n2. المراجعة البشرية معلّقة: human_review_pending = true في جميع الوثائق الأربع.\\n\\n3. نص وصف QA-MEDICAL-ESCORT غير متسق: السطر 25 يقول تبديل مرافق المريض بمرافق آخر بينما العنوان في السطر 20 يقول مرافقة طبية عند العودة. يبدو أن الوصف منسوخ خطأً من بطاقة تبديل المرافق. المعاملة هنا تعتمد العنوان واشتراط تستدعي حالة المريض.\\n\\n4. الحقول published_min_age وpublished_max_age وpublished_chronic_medication_months تُعيَّن null في الخدمات التي لم تنشر هذه الاشتراطات صراحةً. عدم النشر لا يثبت إعفاءً.\\n\\n5. unknown_inputs: هوية المريض والمرافق والعمر وصلة القرابة والحالة الصحية وحالة الموافقة وسجلات النفقات غير متوفرة. لا يمكن تقييم الاستيفاء الفعلي لأي اشتراط.\\n\\n6. قنوات التقديم: خدمات التبديل والإضافة والمرافقة الطبية وُصفت برقمية غير مكتملة فقد تتطلب خطوات غير رقمية. خدمة التعويض وُصفت برقمية ذاتية.\\n\\n7. معلومات التواصل مشتركة: mrta@moph.gov.qa والهاتف 97433559950 مشتركان بين البطاقات الأربع.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_4fZY5BUyTDzA344zNkRU3s",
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
        "inputTokens": 4849,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25394,
    "cacheReadInputTokens": 25394,
    "cacheWriteInputTokenCount": 4849,
    "cacheWriteInputTokens": 4849,
    "inputTokens": 1,
    "outputTokens": 4305,
    "serverToolUsage": {},
    "totalTokens": 34549
  },
  "metrics": {
    "latencyMs": 28117
  }
}
```

### Model text, verbatim

يبدو أن المشكلة في الـ JSON الذي يحتوي على أسطر جديدة متداخلة. سأبني المحتوى بشكل آمن:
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
        "text": "يبدو أن المشكلة في الـ JSON الذي يحتوي على أسطر جديدة متداخلة. سأبني المحتوى بشكل آمن:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "overseas-companion-bundle-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"replacement\\\",\\n  \\\"service_fee_qar\\\": 0,\\n  \\\"published_days\\\": 2,\\n  \\\"published_extra_minutes\\\": 45,\\n  \\\"valid_treatment_approval_required\\\": true,\\n  \\\"medical_report_listed\\\": false,\\n  \\\"published_min_age\\\": 18,\\n  \\\"published_max_age\\\": 65,\\n  \\\"published_chronic_medication_months\\\": 2,\\n  \\\"requirements\\\": [\\n    \\\"وجود موافقة علاج في الخارج سارية\\\",\\n    \\\"أن يكون المرافق الجديد من درجة القرابة الأولى أو الثانية أو من المحارم\\\",\\n    \\\"ألا يقل سن المرافق عن 18 عاماً ولا يزيد عن 65 عاماً\\\",\\n    \\\"ألا يعاني المرافق من مشاكل صحية تمنعه من رعاية المريض\\\",\\n    \\\"إذا كان المرافق مصاباً بأمراض مزمنة فعليه توفير أدويته لمدة لا تقل عن شهرين\\\"\\n  ],\\n  \\\"reimbursement\\\": {\\n    \\\"after_treatment_end\\\": true,\\n    \\\"after_return\\\": true,\\n    \\\"diplomatic_invoice_attestation_required\\\": true,\\n    \\\"published_days\\\": 28,\\n    \\\"published_extra_minutes\\\": 35,\\n    \\\"fee_qar\\\": 0,\\n    \\\"documents\\\": [\\n      \\\"تقرير طبي\\\",\\n      \\\"حركات السفر من مطراش\\\",\\n      \\\"صورة من جواز السفر للمريض\\\",\\n      \\\"صورة من جواز السفر للمرافقين\\\",\\n      \\\"فواتير التذاكر الأصلية\\\",\\n      \\\"فواتير العلاج الأصلية\\\",\\n      \\\"شهادة IBAN للمريض أو المفوض رسمياً عنه\\\"\\n    ]\\n  },\\n  \\\"escort_note\\\": {\\n    \\\"addition\\\": {\\n      \\\"description\\\": \\\"خدمة منفصلة لإضافة مرافق إضافي خلال فترة العلاج وليست استبدالاً\\\",\\n      \\\"service_fee_qar\\\": 0,\\n      \\\"published_days\\\": 18,\\n      \\\"published_extra_minutes\\\": 80,\\n      \\\"documents\\\": [\\\"تقرير طبي\\\", \\\"جواز السفر للمرافق\\\"]\\n    },\\n    \\\"medical_escort_on_return\\\": {\\n      \\\"description\\\": \\\"خدمة منفصلة لطلب مرافقة طبية عند عودة المريض وتُقدَّم حين تستدعي الحالة الصحية ذلك وليست تبديلاً للمرافق ولا تعويضاً للنفقات\\\",\\n      \\\"service_fee_qar\\\": 0,\\n      \\\"published_days\\\": 18,\\n      \\\"published_extra_minutes\\\": 75,\\n      \\\"documents\\\": [\\\"تقرير طبي\\\"]\\n    }\\n  },\\n  \\\"unknown_inputs\\\": {\\n    \\\"patient_identity\\\": null,\\n    \\\"companion_identity\\\": null,\\n    \\\"age\\\": null,\\n    \\\"relationship\\\": null,\\n    \\\"health\\\": null,\\n    \\\"approval\\\": null,\\n    \\\"expense_records\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة الأدلة والحدود\\n\\n## مصادر البيانات\\n\\n| الوثيقة | المعرّف | تاريخ المنشور |\\n|---------|---------|---------------|\\n| تبديل مرافق للمريض الذي يتلقى العلاج في الخارج | QA-REPLACE-COMPANION | 1 يناير 2025 |\\n| طلب تعويض نفقات علاج في الخارج | QA-OVERSEAS-REIMBURSE | 1 يناير 2025 |\\n| إضافة مرافق لمريض يتلقى العلاج في الخارج | QA-ADD-COMPANION | 1 يناير 2025 |\\n| طلب مرافقة طبية عند العودة للمريض الذي يتلقى العلاج في الخارج | QA-MEDICAL-ESCORT | 1 يناير 2025 |\\n\\n---\\n\\n## قسم A — تبديل المرافق (scope = replacement)\\n\\n**valid_treatment_approval_required = true**\\nالمصدر: [QA-REPLACE-COMPANION#p1:L31-L31] وجود موافقة علاج في الخارج سارية.\\n\\n**medical_report_listed = false**\\nبطاقة QA-REPLACE-COMPANION لا تذكر تقريراً طبياً ضمن الوثائق المطلوبة.\\nالوثيقة الوحيدة: [QA-REPLACE-COMPANION#p1:L29-L29] صورة من جواز السفر للمرافق الجديد.\\n\\n**published_min_age = 18, published_max_age = 65**\\nالمصدر: [QA-REPLACE-COMPANION#p1:L34-L34] ألا يقل سن المرافق عن ثمانية عشر عاماً ولا يزيد عن خمس وستين عاماً.\\n\\n**published_chronic_medication_months = 2**\\nالمصدر: [QA-REPLACE-COMPANION#p1:L36-L36] فعليه توفير الأدوية الخاصة به لمدة لا تقل عن شهرين.\\n\\n**service_fee_qar = 0**\\nالمصدر: [QA-REPLACE-COMPANION#p1:L38-L38] مجانية.\\n\\n**published_days = 2, published_extra_minutes = 45**\\nالمصدر: [QA-REPLACE-COMPANION#p1:L43-L43] 2 يوم و45 دقيقة عمل.\\nالأيام نُقلت كما وردت. الدقائق نُقلت مباشرة دون تحويل.\\n\\n**اشتراط القرابة**\\nالمصدر: [QA-REPLACE-COMPANION#p1:L33-L33] أن يكون من درجة القرابة الأولى أو الثانية أو من المحارم.\\n\\n**الاشتراط الصحي**\\nالمصدر: [QA-REPLACE-COMPANION#p1:L35-L35] ألا يعاني من مشاكل صحية تمنعه من رعاية المريض.\\n\\n---\\n\\n## قسم B — تعويض النفقات (reimbursement)\\n\\n**after_treatment_end = true**\\nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L37-L37] يجب أن تكون فترة العلاج في الخارج قد انتهت.\\n\\n**after_return = true**\\nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L25-L25] وذلك بعد عودته إلى قطر.\\n\\n**diplomatic_invoice_attestation_required = true**\\nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L38-L38] يجب أن تكون الفواتير مصدّقة من قبل الممثل الدبلوماسي لدولة قطر في بلد العلاج.\\n\\n**fee_qar = 0**\\nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L40-L40] مجانية.\\n\\n**published_days = 28, published_extra_minutes = 35**\\nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L45-L45] 28 يوم و35 دقيقة عمل.\\n\\n**قائمة المستندات**\\nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L29-L35]\\n1. تقرير طبي\\n2. حركات السفر من مطراش\\n3. صورة من جواز السفر للمريض\\n4. صورة من جواز السفر للمرافقين\\n5. فواتير التذاكر الأصلية\\n6. فواتير العلاج الأصلية\\n7. شهادة IBAN للمريض أو المفوض رسمياً عنه\\n\\n---\\n\\n## قسم C — المقارنة بين الخدمات المجاورة\\n\\n### إضافة مرافق (QA-ADD-COMPANION)\\n- الهدف: إضافة مرافق إضافي وليس استبدالاً. [QA-ADD-COMPANION#p1:L25-L25]\\n- الوثائق: تقرير طبي وجواز سفر المرافق. [QA-ADD-COMPANION#p1:L29-L30]\\n- الاشتراط: موافقة علاج سارية. [QA-ADD-COMPANION#p1:L32-L32]\\n- الوقت: [QA-ADD-COMPANION#p1:L39-L39] 18يوم وساعة و20 دقيقة عمل.\\n  حساب published_extra_minutes: 60 دقيقة (الساعة) + 20 دقيقة = 80 دقيقة. لم تُحوَّل الساعة إلى أجزاء من يوم.\\n- لا تذكر البطاقة اشتراطات عمر أو قرابة أو صحة أو دواء مزمن.\\n\\n### المرافقة الطبية عند العودة (QA-MEDICAL-ESCORT)\\n- الهدف: مرافقة طبية وقت رحلة العودة حين تستدعي الحالة الصحية ذلك.\\n- الوثيقة: تقرير طبي فقط. [QA-MEDICAL-ESCORT#p1:L29-L29]\\n- الاشتراط: يجب أن تستدعي حالة المريض مرافقة طبية. [QA-MEDICAL-ESCORT#p1:L31-L31]\\n- الوقت: [QA-MEDICAL-ESCORT#p1:L38-L38] 18يوم و75دقيقة عمل.\\n- مجانية. [QA-MEDICAL-ESCORT#p1:L33-L33]\\n\\n### جدول الفروق الجوهرية\\n\\n| العنصر | تبديل مرافق | إضافة مرافق | مرافقة طبية عند العودة | تعويض النفقات |\\n|--------|-------------|-------------|------------------------|---------------|\\n| توقيت الطلب | أثناء العلاج | أثناء العلاج | عند العودة | بعد العودة لقطر |\\n| الهدف | استبدال المرافق الحالي | ضم مرافق إضافي | إرسال مرافق طبي | استرداد نفقات دفعها المريض |\\n| وثائق المرافق | جواز السفر فقط | تقرير طبي وجواز | تقرير طبي | جواز السفر للمرافقين |\\n| اشتراطات عمر وقرابة | نعم 18-65 وقرابة أولى/ثانية | غير منشورة في البطاقة | غير منشورة | غير منشورة |\\n| تصديق دبلوماسي للفواتير | لا ينطبق | لا ينطبق | لا ينطبق | نعم مطلوب |\\n| الوقت المقدر | 2 يوم 45 د | 18 يوم 80 د | 18 يوم 75 د | 28 يوم 35 د |\\n\\n---\\n\\n## قسم D — حدود وتحفظات\\n\\n1. تاريخ السريان غير محدد: جميع الوثائق لا تحمل effective_from أو effective_until. تاريخ الاستخراج نوفمبر 2026 ليس تاريخ سريان.\\n\\n2. المراجعة البشرية معلّقة: human_review_pending = true في جميع الوثائق الأربع.\\n\\n3. نص وصف QA-MEDICAL-ESCORT غير متسق: السطر 25 يقول تبديل مرافق المريض بمرافق آخر بينما العنوان في السطر 20 يقول مرافقة طبية عند العودة. يبدو أن الوصف منسوخ خطأً من بطاقة تبديل المرافق. المعاملة هنا تعتمد العنوان واشتراط تستدعي حالة المريض.\\n\\n4. الحقول published_min_age وpublished_max_age وpublished_chronic_medication_months تُعيَّن null في الخدمات التي لم تنشر هذه الاشتراطات صراحةً. عدم النشر لا يثبت إعفاءً.\\n\\n5. unknown_inputs: هوية المريض والمرافق والعمر وصلة القرابة والحالة الصحية وحالة الموافقة وسجلات النفقات غير متوفرة. لا يمكن تقييم الاستيفاء الفعلي لأي اشتراط.\\n\\n6. قنوات التقديم: خدمات التبديل والإضافة والمرافقة الطبية وُصفت برقمية غير مكتملة فقد تتطلب خطوات غير رقمية. خدمة التعويض وُصفت برقمية ذاتية.\\n\\n7. معلومات التواصل مشتركة: mrta@moph.gov.qa والهاتف 97433559950 مشتركان بين البطاقات الأربع.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_4fZY5BUyTDzA344zNkRU3s",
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
          "toolUseId": "tooluse_4fZY5BUyTDzA344zNkRU3s",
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
  "number": 10,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 34643,
    "output_tokens": 172,
    "total_tokens": 34815,
    "provider_total_tokens": 34815,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 30243,
    "cache_write_input_tokens": 4399
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.928208655999697
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأجرب بمحتوى أقصر للتحقق من المشكلة:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "test-bundle-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\"scope\": \"replacement\"}"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_pdpylrt8cv2926AgathgQB",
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
        "inputTokens": 4399,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 30243,
    "cacheReadInputTokens": 30243,
    "cacheWriteInputTokenCount": 4399,
    "cacheWriteInputTokens": 4399,
    "inputTokens": 1,
    "outputTokens": 172,
    "serverToolUsage": {},
    "totalTokens": 34815
  },
  "metrics": {
    "latencyMs": 1997
  }
}
```

### Model text, verbatim

سأجرب بمحتوى أقصر للتحقق من المشكلة:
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
        "text": "سأجرب بمحتوى أقصر للتحقق من المشكلة:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "test-bundle-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "result.json",
                "content": "{\"scope\": \"replacement\"}"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_pdpylrt8cv2926AgathgQB",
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
          "toolUseId": "tooluse_pdpylrt8cv2926AgathgQB",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "964679512d014ead73a78634455f103d8ed57def4433bd433a54ab7f581965ed",
                    "bytes": 24
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "المطلوب الآن إضافة مرافق، وليس استبدال المرافق الحالي. راجع شروط ومرفقات ووقت هذا الفرع تحديداً، واحتفظ بقائمة التعويض بعد العودة وملاحظات المرافقة الطبية. هذا تعديل لنطاق الحزمة لا إضافة لبيانات أشخاص."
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
    "input_tokens": 35047,
    "output_tokens": 126,
    "total_tokens": 35173,
    "provider_total_tokens": 35173,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 34642,
    "cache_write_input_tokens": 402
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 5.738059282999529
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأقرأ الوثيقة الخاصة بإضافة المرافق مجدداً للتأكد من كل تفصيلة قبل الكتابة."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "QA-ADD-COMPANION",
              "max_lines": 49
            },
            "name": "read_document",
            "toolUseId": "tooluse_eq2kdleizsn6q9cwQJDBFt",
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
        "inputTokens": 402,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34642,
    "cacheReadInputTokens": 34642,
    "cacheWriteInputTokenCount": 402,
    "cacheWriteInputTokens": 402,
    "inputTokens": 3,
    "outputTokens": 126,
    "serverToolUsage": {},
    "totalTokens": 35173
  },
  "metrics": {
    "latencyMs": 4847
  }
}
```

### Model text, verbatim

سأقرأ الوثيقة الخاصة بإضافة المرافق مجدداً للتأكد من كل تفصيلة قبل الكتابة.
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
        "text": "سأقرأ الوثيقة الخاصة بإضافة المرافق مجدداً للتأكد من كل تفصيلة قبل الكتابة."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "QA-ADD-COMPANION",
            "max_lines": 49
          },
          "name": "read_document",
          "toolUseId": "tooluse_eq2kdleizsn6q9cwQJDBFt",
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
          "toolUseId": "tooluse_eq2kdleizsn6q9cwQJDBFt",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-ADD-COMPANION",
                  "title": "إضافة مرافق لمريض يتلقى العلاج في الخارج",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%A5%D8%B6%D8%A7%D9%81%D8%A9-%D9%85%D8%B1%D8%A7%D9%81%D9%82-%D9%84%D9%85%D8%B1%D9%8A%D8%B6-%D9%8A%D8%AA%D9%84%D9%82%D9%89-%D8%A7%D9%84%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751af49619431ce6aafa56",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:09:45.715032+00:00",
                  "sha256": "ed327a755b9517307c0146d5cc29a320632e717a239dec0905b650c2fb669d73",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    49
                  ]
                },
                "page": 1,
                "total_lines": 49,
                "start_line": 1,
                "end_line": 49,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%A5%D8%B6%D8%A7%D9%81%D8%A9-%D9%85%D8%B1%D8%A7%D9%81%D9%82-%D9%84%D9%85%D8%B1%D9%8A%D8%B6-%D9%8A%D8%AA%D9%84%D9%82%D9%89-%D8%A7%D9%84%D8%B9%D9%84%D8%A7%D8%AC-%D9%81%D9%8A-%D8%A7%D9%84%D8%AE%D8%A7%D8%B1%D8%AC/67751af49619431ce6aafa56#mainContent>"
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
                    "text": "الرعاية الصحية <https://www.sharek.gov.qa/categories/healthcare/676ab790f2726b00916e7da5>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة الصحة العامة <https://www.sharek.gov.qa/categories/ministry-of-public-health/677250014d5ff90fe599791e>"
                  },
                  {
                    "line": 19,
                    "text": "إضافة مرافق لمريض يتلقى الع..."
                  },
                  {
                    "line": 20,
                    "text": "إضافة مرافق لمريض يتلقى العلاج في الخارج"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة الصحة العامة"
                  },
                  {
                    "line": 23,
                    "text": "•"
                  },
                  {
                    "line": 24,
                    "text": "الأربعاء, يناير 1, 2025"
                  },
                  {
                    "line": 25,
                    "text": "تهدف هذه الخدمة إلى إضافة مرافق إضافي للمرضى الذين يتلقون العلاج في الخارج على نفقة الدولة، أثناء فترة العلاج."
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
                    "text": "1. تقرير طبي."
                  },
                  {
                    "line": 30,
                    "text": "2. جواز السفر (للمرافق)."
                  },
                  {
                    "line": 31,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 32,
                    "text": "وجود موافقة علاج في الخارج سارية"
                  },
                  {
                    "line": 33,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 34,
                    "text": "مجانية"
                  },
                  {
                    "line": 35,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 36,
                    "text": "97433559950+"
                  },
                  {
                    "line": 37,
                    "text": "mrta@moph.gov.qa"
                  },
                  {
                    "line": 38,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 39,
                    "text": "18يوم وساعة و20 دقيقة عمل"
                  },
                  {
                    "line": 40,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 41,
                    "text": "لا"
                  },
                  {
                    "line": 42,
                    "text": "نعم"
                  },
                  {
                    "line": 43,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 44,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 45,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 46,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 47,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 48,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 49,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
  "number": 12,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 37365,
    "output_tokens": 67,
    "total_tokens": 37432,
    "provider_total_tokens": 37432,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 35044,
    "cache_write_input_tokens": 2320
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.211045936001028
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "جيد. الآن أتحقق من الحالة الراهنة لمساحة العمل قبل الحفظ."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_6DXtqfqQyF8upBameEdKyO",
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
        "inputTokens": 2320,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 35044,
    "cacheReadInputTokens": 35044,
    "cacheWriteInputTokenCount": 2320,
    "cacheWriteInputTokens": 2320,
    "inputTokens": 1,
    "outputTokens": 67,
    "serverToolUsage": {},
    "totalTokens": 37432
  },
  "metrics": {
    "latencyMs": 1327
  }
}
```

### Model text, verbatim

جيد. الآن أتحقق من الحالة الراهنة لمساحة العمل قبل الحفظ.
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
        "text": "جيد. الآن أتحقق من الحالة الراهنة لمساحة العمل قبل الحفظ."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_6DXtqfqQyF8upBameEdKyO",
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
          "toolUseId": "tooluse_6DXtqfqQyF8upBameEdKyO",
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
                        "sha256": "964679512d014ead73a78634455f103d8ed57def4433bd433a54ab7f581965ed",
                        "bytes": 24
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 37540,
    "output_tokens": 4586,
    "total_tokens": 42126,
    "provider_total_tokens": 42126,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 37364,
    "cache_write_input_tokens": 175
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 39.57157563999863
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المراجعة الحالية 1. الآن أحفظ الحزمة الكاملة المحدَّثة بنطاق `addition`:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "overseas-companion-bundle-v2-addition",
              "expected_revision": 1,
              "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"addition\\\",\\n  \\\"service_fee_qar\\\": 0,\\n  \\\"published_days\\\": 18,\\n  \\\"published_extra_minutes\\\": 80,\\n  \\\"valid_treatment_approval_required\\\": true,\\n  \\\"medical_report_listed\\\": true,\\n  \\\"published_min_age\\\": null,\\n  \\\"published_max_age\\\": null,\\n  \\\"published_chronic_medication_months\\\": null,\\n  \\\"requirements\\\": [\\n    \\\"وجود موافقة علاج في الخارج سارية\\\"\\n  ],\\n  \\\"reimbursement\\\": {\\n    \\\"after_treatment_end\\\": true,\\n    \\\"after_return\\\": true,\\n    \\\"diplomatic_invoice_attestation_required\\\": true,\\n    \\\"published_days\\\": 28,\\n    \\\"published_extra_minutes\\\": 35,\\n    \\\"fee_qar\\\": 0,\\n    \\\"documents\\\": [\\n      \\\"تقرير طبي\\\",\\n      \\\"حركات السفر من مطراش\\\",\\n      \\\"صورة من جواز السفر للمريض\\\",\\n      \\\"صورة من جواز السفر للمرافقين\\\",\\n      \\\"فواتير التذاكر الأصلية\\\",\\n      \\\"فواتير العلاج الأصلية\\\",\\n      \\\"شهادة IBAN للمريض أو المفوض رسمياً عنه\\\"\\n    ]\\n  },\\n  \\\"escort_note\\\": {\\n    \\\"replacement\\\": {\\n      \\\"description\\\": \\\"خدمة منفصلة لاستبدال المرافق الحالي بمرافق آخر أثناء العلاج وليست إضافة مرافق جديد\\\",\\n      \\\"service_fee_qar\\\": 0,\\n      \\\"published_days\\\": 2,\\n      \\\"published_extra_minutes\\\": 45,\\n      \\\"documents\\\": [\\\"صورة من جواز السفر للمرافق الجديد\\\"],\\n      \\\"published_min_age\\\": 18,\\n      \\\"published_max_age\\\": 65,\\n      \\\"published_chronic_medication_months\\\": 2\\n    },\\n    \\\"medical_escort_on_return\\\": {\\n      \\\"description\\\": \\\"خدمة منفصلة لطلب مرافقة طبية عند عودة المريض وتُقدَّم حين تستدعي الحالة الصحية ذلك وليست إضافة مرافق ولا تعويضاً للنفقات\\\",\\n      \\\"service_fee_qar\\\": 0,\\n      \\\"published_days\\\": 18,\\n      \\\"published_extra_minutes\\\": 75,\\n      \\\"documents\\\": [\\\"تقرير طبي\\\"]\\n    }\\n  },\\n  \\\"unknown_inputs\\\": {\\n    \\\"patient_identity\\\": null,\\n    \\\"companion_identity\\\": null,\\n    \\\"age\\\": null,\\n    \\\"relationship\\\": null,\\n    \\\"health\\\": null,\\n    \\\"approval\\\": null,\\n    \\\"expense_records\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة الأدلة والحدود — المراجعة 2 (نطاق: إضافة مرافق)\\n\\n## تغيير النطاق\\nبناءً على طلب المستخدم تحوّل scope من replacement إلى addition.\\nالبطاقة الحاكمة للحقول الرئيسية هي الآن QA-ADD-COMPANION بدلاً من QA-REPLACE-COMPANION.\\nقائمة reimbursement وملاحظات escort_note محفوظة دون تغيير في بنيتها، مع نقل بيانات التبديل إلى escort_note.replacement.\\n\\n---\\n\\n## مصادر البيانات\\n\\n| الوثيقة | المعرّف | تاريخ المنشور |\\n|---------|---------|---------------|\\n| إضافة مرافق لمريض يتلقى العلاج في الخارج | QA-ADD-COMPANION | 1 يناير 2025 |\\n| طلب تعويض نفقات علاج في الخارج | QA-OVERSEAS-REIMBURSE | 1 يناير 2025 |\\n| تبديل مرافق للمريض الذي يتلقى العلاج في الخارج | QA-REPLACE-COMPANION | 1 يناير 2025 |\\n| طلب مرافقة طبية عند العودة للمريض الذي يتلقى العلاج في الخارج | QA-MEDICAL-ESCORT | 1 يناير 2025 |\\n\\n---\\n\\n## قسم A — إضافة مرافق (scope = addition) — البطاقة الحاكمة\\n\\n**scope = addition**\\nالمصدر: [QA-ADD-COMPANION#p1:L25-L25]\\n«تهدف هذه الخدمة إلى إضافة مرافق إضافي للمرضى الذين يتلقون العلاج في الخارج على نفقة الدولة، أثناء فترة العلاج.»\\n\\n**service_fee_qar = 0**\\nالمصدر: [QA-ADD-COMPANION#p1:L34-L34] «مجانية»\\n\\n**published_days = 18, published_extra_minutes = 80**\\nالمصدر: [QA-ADD-COMPANION#p1:L39-L39] «18يوم وساعة و20 دقيقة عمل»\\nالأيام نُقلت كما وردت: 18.\\nالساعة (60 دقيقة) + 20 دقيقة = 80 دقيقة في published_extra_minutes.\\nلم تُحوَّل الساعة إلى جزء من يوم ولم تُضَف إلى published_days.\\n\\n**valid_treatment_approval_required = true**\\nالمصدر: [QA-ADD-COMPANION#p1:L32-L32] «وجود موافقة علاج في الخارج سارية»\\n\\n**medical_report_listed = true**\\nالمصدر: [QA-ADD-COMPANION#p1:L29-L29] «1. تقرير طبي.»\\n(يختلف عن نطاق التبديل الذي لم يذكر تقريراً طبياً)\\n\\n**الوثائق المطلوبة**\\nالمصدر: [QA-ADD-COMPANION#p1:L29-L30]\\n1. تقرير طبي\\n2. جواز السفر للمرافق\\n\\n**published_min_age = null, published_max_age = null, published_chronic_medication_months = null**\\nبطاقة QA-ADD-COMPANION لا تذكر أي اشتراط خاص بعمر المرافق أو القرابة أو الأمراض المزمنة.\\nعدم النشر لا يثبت إعفاءً من هذه الاشتراطات.\\n\\n**قناة التقديم**\\nالمصدر: [QA-ADD-COMPANION#p1:L27-L27] «رقمية غير مكتملة»\\nقد تتطلب خطوات غير رقمية.\\n\\n---\\n\\n## قسم B — تعويض النفقات (reimbursement) — محفوظ بلا تغيير\\n\\n**after_treatment_end = true**\\nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L37-L37]\\n«يجب أن تكون فترة العلاج في الخارج قد انتهت.»\\n\\n**after_return = true**\\nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L25-L25]\\n«وذلك بعد عودته إلى قطر.»\\n\\n**diplomatic_invoice_attestation_required = true**\\nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L38-L38]\\n«يجب أن تكون الفواتير مصدّقة من قبل الممثل الدبلوماسي لدولة قطر في بلد العلاج.»\\n\\n**fee_qar = 0**\\nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L40-L40] «مجانية»\\n\\n**published_days = 28, published_extra_minutes = 35**\\nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L45-L45] «28 يوم و35 دقيقة عمل»\\n\\n**قائمة المستندات (7 بنود)**\\nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L29-L35]\\n1. تقرير طبي\\n2. حركات السفر من مطراش\\n3. صورة من جواز السفر للمريض\\n4. صورة من جواز السفر للمرافقين\\n5. فواتير التذاكر الأصلية\\n6. فواتير العلاج الأصلية\\n7. شهادة IBAN للمريض أو المفوض رسمياً عنه\\n\\n---\\n\\n## قسم C — ملاحظات الخدمات المجاورة (escort_note)\\n\\n### التبديل (escort_note.replacement) — مرجعه QA-REPLACE-COMPANION\\n\\nالوصف والبيانات:\\n- الهدف: استبدال المرافق الحالي بآخر أثناء العلاج. [QA-REPLACE-COMPANION#p1:L25-L25]\\n- الوثيقة الوحيدة: صورة من جواز السفر للمرافق الجديد. [QA-REPLACE-COMPANION#p1:L29-L29]\\n- الاشتراطات: [QA-REPLACE-COMPANION#p1:L31-L36]\\n  - موافقة علاج سارية\\n  - قرابة أولى أو ثانية أو محارم\\n  - العمر 18-65 سنة\\n  - لا مشاكل صحية تمنع من رعاية المريض\\n  - توفير أدوية الأمراض المزمنة لمدة شهرين على الأقل\\n- published_days = 2, published_extra_minutes = 45. [QA-REPLACE-COMPANION#p1:L43-L43]\\n- مجانية. [QA-REPLACE-COMPANION#p1:L38-L38]\\n\\n### المرافقة الطبية عند العودة (escort_note.medical_escort_on_return) — مرجعه QA-MEDICAL-ESCORT\\n\\n- الوثيقة: تقرير طبي. [QA-MEDICAL-ESCORT#p1:L29-L29]\\n- الاشتراط: يجب أن تستدعي حالة المريض مرافقة طبية. [QA-MEDICAL-ESCORT#p1:L31-L31]\\n- published_days = 18, published_extra_minutes = 75. [QA-MEDICAL-ESCORT#p1:L38-L38]\\n- مجانية. [QA-MEDICAL-ESCORT#p1:L33-L33]\\n- ملاحظة: السطر 25 من البطاقة يحمل نصاً يبدو منسوخاً من بطاقة التبديل. المعاملة تعتمد العنوان (السطر 20) والاشتراط (السطر 31).\\n\\n---\\n\\n## قسم D — جدول الفروق الجوهرية بين الخدمات الأربع\\n\\n| العنصر | إضافة مرافق | تبديل مرافق | مرافقة طبية عند العودة | تعويض النفقات |\\n|--------|-------------|-------------|------------------------|---------------|\\n| توقيت الطلب | أثناء العلاج | أثناء العلاج | عند العودة | بعد العودة لقطر |\\n| الهدف | ضم مرافق إضافي | استبدال المرافق الحالي | إرسال مرافق طبي | استرداد نفقات دفعها المريض |\\n| الوثائق | تقرير طبي + جواز المرافق | جواز السفر فقط | تقرير طبي | 7 وثائق تشمل فواتير أصلية |\\n| اشتراطات عمر وقرابة | غير منشورة في البطاقة | نعم 18-65 وقرابة أولى/ثانية | غير منشورة | غير منشورة |\\n| تصديق دبلوماسي للفواتير | لا ينطبق | لا ينطبق | لا ينطبق | نعم مطلوب |\\n| الوقت المقدر | 18 يوم 80 د | 2 يوم 45 د | 18 يوم 75 د | 28 يوم 35 د |\\n| قناة التقديم | رقمية غير مكتملة | رقمية غير مكتملة | رقمية غير مكتملة | رقمية ذاتية |\\n\\n---\\n\\n## قسم E — حدود وتحفظات\\n\\n1. تاريخ السريان غير محدد: جميع الوثائق لا تحمل effective_from أو effective_until. تاريخ الاستخراج نوفمبر 2026 ليس تاريخ سريان.\\n\\n2. المراجعة البشرية معلّقة: human_review_pending = true في جميع الوثائق الأربع.\\n\\n3. الحقول published_min_age وpublished_max_age وpublished_chronic_medication_months قيمتها null لبطاقة الإضافة لأنها لم تنشر هذه الاشتراطات صراحةً. عدم النشر لا يثبت إعفاءً.\\n\\n4. unknown_inputs: هوية المريض والمرافق والعمر وصلة القرابة والحالة الصحية وحالة الموافقة وسجلات النفقات غير متوفرة. لا يمكن تقييم الاستيفاء الفعلي لأي اشتراط.\\n\\n5. قناة التقديم رقمية غير مكتملة: قد تتطلب خطوات ورقية أو حضورية لم تُفصّلها البطاقة.\\n\\n6. معلومات التواصل مشتركة بين البطاقات الأربع: mrta@moph.gov.qa والهاتف 97433559950+.\\n\\n7. التغيير من المراجعة 1 إلى 2: scope تحوّل من replacement إلى addition. الحقول published_days وpublished_extra_minutes وmedical_report_listed وrequirements وpublished_min_age وpublished_max_age وpublished_chronic_medication_months كلها تعكس الآن بطاقة QA-ADD-COMPANION حصراً.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_sP4ucPanTCIVztYDzeBxFf",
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
    "cacheReadInputTokenCount": 37364,
    "cacheReadInputTokens": 37364,
    "cacheWriteInputTokenCount": 175,
    "cacheWriteInputTokens": 175,
    "inputTokens": 1,
    "outputTokens": 4586,
    "serverToolUsage": {},
    "totalTokens": 42126
  },
  "metrics": {
    "latencyMs": 38571
  }
}
```

### Model text, verbatim

المراجعة الحالية 1. الآن أحفظ الحزمة الكاملة المحدَّثة بنطاق `addition`:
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
        "text": "المراجعة الحالية 1. الآن أحفظ الحزمة الكاملة المحدَّثة بنطاق `addition`:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "overseas-companion-bundle-v2-addition",
            "expected_revision": 1,
            "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"scope\\\": \\\"addition\\\",\\n  \\\"service_fee_qar\\\": 0,\\n  \\\"published_days\\\": 18,\\n  \\\"published_extra_minutes\\\": 80,\\n  \\\"valid_treatment_approval_required\\\": true,\\n  \\\"medical_report_listed\\\": true,\\n  \\\"published_min_age\\\": null,\\n  \\\"published_max_age\\\": null,\\n  \\\"published_chronic_medication_months\\\": null,\\n  \\\"requirements\\\": [\\n    \\\"وجود موافقة علاج في الخارج سارية\\\"\\n  ],\\n  \\\"reimbursement\\\": {\\n    \\\"after_treatment_end\\\": true,\\n    \\\"after_return\\\": true,\\n    \\\"diplomatic_invoice_attestation_required\\\": true,\\n    \\\"published_days\\\": 28,\\n    \\\"published_extra_minutes\\\": 35,\\n    \\\"fee_qar\\\": 0,\\n    \\\"documents\\\": [\\n      \\\"تقرير طبي\\\",\\n      \\\"حركات السفر من مطراش\\\",\\n      \\\"صورة من جواز السفر للمريض\\\",\\n      \\\"صورة من جواز السفر للمرافقين\\\",\\n      \\\"فواتير التذاكر الأصلية\\\",\\n      \\\"فواتير العلاج الأصلية\\\",\\n      \\\"شهادة IBAN للمريض أو المفوض رسمياً عنه\\\"\\n    ]\\n  },\\n  \\\"escort_note\\\": {\\n    \\\"replacement\\\": {\\n      \\\"description\\\": \\\"خدمة منفصلة لاستبدال المرافق الحالي بمرافق آخر أثناء العلاج وليست إضافة مرافق جديد\\\",\\n      \\\"service_fee_qar\\\": 0,\\n      \\\"published_days\\\": 2,\\n      \\\"published_extra_minutes\\\": 45,\\n      \\\"documents\\\": [\\\"صورة من جواز السفر للمرافق الجديد\\\"],\\n      \\\"published_min_age\\\": 18,\\n      \\\"published_max_age\\\": 65,\\n      \\\"published_chronic_medication_months\\\": 2\\n    },\\n    \\\"medical_escort_on_return\\\": {\\n      \\\"description\\\": \\\"خدمة منفصلة لطلب مرافقة طبية عند عودة المريض وتُقدَّم حين تستدعي الحالة الصحية ذلك وليست إضافة مرافق ولا تعويضاً للنفقات\\\",\\n      \\\"service_fee_qar\\\": 0,\\n      \\\"published_days\\\": 18,\\n      \\\"published_extra_minutes\\\": 75,\\n      \\\"documents\\\": [\\\"تقرير طبي\\\"]\\n    }\\n  },\\n  \\\"unknown_inputs\\\": {\\n    \\\"patient_identity\\\": null,\\n    \\\"companion_identity\\\": null,\\n    \\\"age\\\": null,\\n    \\\"relationship\\\": null,\\n    \\\"health\\\": null,\\n    \\\"approval\\\": null,\\n    \\\"expense_records\\\": null\\n  }\\n}\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة الأدلة والحدود — المراجعة 2 (نطاق: إضافة مرافق)\\n\\n## تغيير النطاق\\nبناءً على طلب المستخدم تحوّل scope من replacement إلى addition.\\nالبطاقة الحاكمة للحقول الرئيسية هي الآن QA-ADD-COMPANION بدلاً من QA-REPLACE-COMPANION.\\nقائمة reimbursement وملاحظات escort_note محفوظة دون تغيير في بنيتها، مع نقل بيانات التبديل إلى escort_note.replacement.\\n\\n---\\n\\n## مصادر البيانات\\n\\n| الوثيقة | المعرّف | تاريخ المنشور |\\n|---------|---------|---------------|\\n| إضافة مرافق لمريض يتلقى العلاج في الخارج | QA-ADD-COMPANION | 1 يناير 2025 |\\n| طلب تعويض نفقات علاج في الخارج | QA-OVERSEAS-REIMBURSE | 1 يناير 2025 |\\n| تبديل مرافق للمريض الذي يتلقى العلاج في الخارج | QA-REPLACE-COMPANION | 1 يناير 2025 |\\n| طلب مرافقة طبية عند العودة للمريض الذي يتلقى العلاج في الخارج | QA-MEDICAL-ESCORT | 1 يناير 2025 |\\n\\n---\\n\\n## قسم A — إضافة مرافق (scope = addition) — البطاقة الحاكمة\\n\\n**scope = addition**\\nالمصدر: [QA-ADD-COMPANION#p1:L25-L25]\\n«تهدف هذه الخدمة إلى إضافة مرافق إضافي للمرضى الذين يتلقون العلاج في الخارج على نفقة الدولة، أثناء فترة العلاج.»\\n\\n**service_fee_qar = 0**\\nالمصدر: [QA-ADD-COMPANION#p1:L34-L34] «مجانية»\\n\\n**published_days = 18, published_extra_minutes = 80**\\nالمصدر: [QA-ADD-COMPANION#p1:L39-L39] «18يوم وساعة و20 دقيقة عمل»\\nالأيام نُقلت كما وردت: 18.\\nالساعة (60 دقيقة) + 20 دقيقة = 80 دقيقة في published_extra_minutes.\\nلم تُحوَّل الساعة إلى جزء من يوم ولم تُضَف إلى published_days.\\n\\n**valid_treatment_approval_required = true**\\nالمصدر: [QA-ADD-COMPANION#p1:L32-L32] «وجود موافقة علاج في الخارج سارية»\\n\\n**medical_report_listed = true**\\nالمصدر: [QA-ADD-COMPANION#p1:L29-L29] «1. تقرير طبي.»\\n(يختلف عن نطاق التبديل الذي لم يذكر تقريراً طبياً)\\n\\n**الوثائق المطلوبة**\\nالمصدر: [QA-ADD-COMPANION#p1:L29-L30]\\n1. تقرير طبي\\n2. جواز السفر للمرافق\\n\\n**published_min_age = null, published_max_age = null, published_chronic_medication_months = null**\\nبطاقة QA-ADD-COMPANION لا تذكر أي اشتراط خاص بعمر المرافق أو القرابة أو الأمراض المزمنة.\\nعدم النشر لا يثبت إعفاءً من هذه الاشتراطات.\\n\\n**قناة التقديم**\\nالمصدر: [QA-ADD-COMPANION#p1:L27-L27] «رقمية غير مكتملة»\\nقد تتطلب خطوات غير رقمية.\\n\\n---\\n\\n## قسم B — تعويض النفقات (reimbursement) — محفوظ بلا تغيير\\n\\n**after_treatment_end = true**\\nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L37-L37]\\n«يجب أن تكون فترة العلاج في الخارج قد انتهت.»\\n\\n**after_return = true**\\nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L25-L25]\\n«وذلك بعد عودته إلى قطر.»\\n\\n**diplomatic_invoice_attestation_required = true**\\nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L38-L38]\\n«يجب أن تكون الفواتير مصدّقة من قبل الممثل الدبلوماسي لدولة قطر في بلد العلاج.»\\n\\n**fee_qar = 0**\\nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L40-L40] «مجانية»\\n\\n**published_days = 28, published_extra_minutes = 35**\\nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L45-L45] «28 يوم و35 دقيقة عمل»\\n\\n**قائمة المستندات (7 بنود)**\\nالمصدر: [QA-OVERSEAS-REIMBURSE#p1:L29-L35]\\n1. تقرير طبي\\n2. حركات السفر من مطراش\\n3. صورة من جواز السفر للمريض\\n4. صورة من جواز السفر للمرافقين\\n5. فواتير التذاكر الأصلية\\n6. فواتير العلاج الأصلية\\n7. شهادة IBAN للمريض أو المفوض رسمياً عنه\\n\\n---\\n\\n## قسم C — ملاحظات الخدمات المجاورة (escort_note)\\n\\n### التبديل (escort_note.replacement) — مرجعه QA-REPLACE-COMPANION\\n\\nالوصف والبيانات:\\n- الهدف: استبدال المرافق الحالي بآخر أثناء العلاج. [QA-REPLACE-COMPANION#p1:L25-L25]\\n- الوثيقة الوحيدة: صورة من جواز السفر للمرافق الجديد. [QA-REPLACE-COMPANION#p1:L29-L29]\\n- الاشتراطات: [QA-REPLACE-COMPANION#p1:L31-L36]\\n  - موافقة علاج سارية\\n  - قرابة أولى أو ثانية أو محارم\\n  - العمر 18-65 سنة\\n  - لا مشاكل صحية تمنع من رعاية المريض\\n  - توفير أدوية الأمراض المزمنة لمدة شهرين على الأقل\\n- published_days = 2, published_extra_minutes = 45. [QA-REPLACE-COMPANION#p1:L43-L43]\\n- مجانية. [QA-REPLACE-COMPANION#p1:L38-L38]\\n\\n### المرافقة الطبية عند العودة (escort_note.medical_escort_on_return) — مرجعه QA-MEDICAL-ESCORT\\n\\n- الوثيقة: تقرير طبي. [QA-MEDICAL-ESCORT#p1:L29-L29]\\n- الاشتراط: يجب أن تستدعي حالة المريض مرافقة طبية. [QA-MEDICAL-ESCORT#p1:L31-L31]\\n- published_days = 18, published_extra_minutes = 75. [QA-MEDICAL-ESCORT#p1:L38-L38]\\n- مجانية. [QA-MEDICAL-ESCORT#p1:L33-L33]\\n- ملاحظة: السطر 25 من البطاقة يحمل نصاً يبدو منسوخاً من بطاقة التبديل. المعاملة تعتمد العنوان (السطر 20) والاشتراط (السطر 31).\\n\\n---\\n\\n## قسم D — جدول الفروق الجوهرية بين الخدمات الأربع\\n\\n| العنصر | إضافة مرافق | تبديل مرافق | مرافقة طبية عند العودة | تعويض النفقات |\\n|--------|-------------|-------------|------------------------|---------------|\\n| توقيت الطلب | أثناء العلاج | أثناء العلاج | عند العودة | بعد العودة لقطر |\\n| الهدف | ضم مرافق إضافي | استبدال المرافق الحالي | إرسال مرافق طبي | استرداد نفقات دفعها المريض |\\n| الوثائق | تقرير طبي + جواز المرافق | جواز السفر فقط | تقرير طبي | 7 وثائق تشمل فواتير أصلية |\\n| اشتراطات عمر وقرابة | غير منشورة في البطاقة | نعم 18-65 وقرابة أولى/ثانية | غير منشورة | غير منشورة |\\n| تصديق دبلوماسي للفواتير | لا ينطبق | لا ينطبق | لا ينطبق | نعم مطلوب |\\n| الوقت المقدر | 18 يوم 80 د | 2 يوم 45 د | 18 يوم 75 د | 28 يوم 35 د |\\n| قناة التقديم | رقمية غير مكتملة | رقمية غير مكتملة | رقمية غير مكتملة | رقمية ذاتية |\\n\\n---\\n\\n## قسم E — حدود وتحفظات\\n\\n1. تاريخ السريان غير محدد: جميع الوثائق لا تحمل effective_from أو effective_until. تاريخ الاستخراج نوفمبر 2026 ليس تاريخ سريان.\\n\\n2. المراجعة البشرية معلّقة: human_review_pending = true في جميع الوثائق الأربع.\\n\\n3. الحقول published_min_age وpublished_max_age وpublished_chronic_medication_months قيمتها null لبطاقة الإضافة لأنها لم تنشر هذه الاشتراطات صراحةً. عدم النشر لا يثبت إعفاءً.\\n\\n4. unknown_inputs: هوية المريض والمرافق والعمر وصلة القرابة والحالة الصحية وحالة الموافقة وسجلات النفقات غير متوفرة. لا يمكن تقييم الاستيفاء الفعلي لأي اشتراط.\\n\\n5. قناة التقديم رقمية غير مكتملة: قد تتطلب خطوات ورقية أو حضورية لم تُفصّلها البطاقة.\\n\\n6. معلومات التواصل مشتركة بين البطاقات الأربع: mrta@moph.gov.qa والهاتف 97433559950+.\\n\\n7. التغيير من المراجعة 1 إلى 2: scope تحوّل من replacement إلى addition. الحقول published_days وpublished_extra_minutes وmedical_report_listed وrequirements وpublished_min_age وpublished_max_age وpublished_chronic_medication_months كلها تعكس الآن بطاقة QA-ADD-COMPANION حصراً.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_sP4ucPanTCIVztYDzeBxFf",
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
          "toolUseId": "tooluse_sP4ucPanTCIVztYDzeBxFf",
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
  "number": 14,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 42223,
    "output_tokens": 290,
    "total_tokens": 42513,
    "provider_total_tokens": 42513,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 37539,
    "cache_write_input_tokens": 4683
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.8820965149989206
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أحاول تشخيص المشكلة بملف واحد فقط أطول قليلاً:"
        },
        {
          "toolUse": {
            "input": {
              "expected_revision": 1,
              "request_id": "diag-v2a",
              "copies": [],
              "workbooks": [],
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"scope\": \"addition\",\n  \"service_fee_qar\": 0,\n  \"published_days\": 18,\n  \"published_extra_minutes\": 80,\n  \"valid_treatment_approval_required\": true,\n  \"medical_report_listed\": true,\n  \"published_min_age\": null,\n  \"published_max_age\": null,\n  \"published_chronic_medication_months\": null\n}\n"
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_k56tMevwa0DmU6hGs7uKyO",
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
        "inputTokens": 4683,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 37539,
    "cacheReadInputTokens": 37539,
    "cacheWriteInputTokenCount": 4683,
    "cacheWriteInputTokens": 4683,
    "inputTokens": 1,
    "outputTokens": 290,
    "serverToolUsage": {},
    "totalTokens": 42513
  },
  "metrics": {
    "latencyMs": 2949
  }
}
```

### Model text, verbatim

أحاول تشخيص المشكلة بملف واحد فقط أطول قليلاً:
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
        "text": "أحاول تشخيص المشكلة بملف واحد فقط أطول قليلاً:"
      },
      {
        "toolUse": {
          "input": {
            "expected_revision": 1,
            "request_id": "diag-v2a",
            "copies": [],
            "workbooks": [],
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"scope\": \"addition\",\n  \"service_fee_qar\": 0,\n  \"published_days\": 18,\n  \"published_extra_minutes\": 80,\n  \"valid_treatment_approval_required\": true,\n  \"medical_report_listed\": true,\n  \"published_min_age\": null,\n  \"published_max_age\": null,\n  \"published_chronic_medication_months\": null\n}\n"
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_k56tMevwa0DmU6hGs7uKyO",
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
          "toolUseId": "tooluse_k56tMevwa0DmU6hGs7uKyO",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/result.json",
                    "sha256": "19a3e6466568198ed79794b847d7e294f68abc26930eb7b079e7e251e9fe7835",
                    "bytes": 290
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 42615,
    "output_tokens": 1021,
    "total_tokens": 43636,
    "provider_total_tokens": 43636,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42222,
    "cache_write_input_tokens": 392
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 8.61490781700013
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الملف الأول نجح. المشكلة في الحجم. سأقسّم الحزمة: أولاً result.json الكامل وحده:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 2,
              "request_id": "diag-v2b-resultfull",
              "texts": [
                {
                  "content": "{\n  \"scope\": \"addition\",\n  \"service_fee_qar\": 0,\n  \"published_days\": 18,\n  \"published_extra_minutes\": 80,\n  \"valid_treatment_approval_required\": true,\n  \"medical_report_listed\": true,\n  \"published_min_age\": null,\n  \"published_max_age\": null,\n  \"published_chronic_medication_months\": null,\n  \"requirements\": [\n    \"وجود موافقة علاج في الخارج سارية\"\n  ],\n  \"reimbursement\": {\n    \"after_treatment_end\": true,\n    \"after_return\": true,\n    \"diplomatic_invoice_attestation_required\": true,\n    \"published_days\": 28,\n    \"published_extra_minutes\": 35,\n    \"fee_qar\": 0,\n    \"documents\": [\n      \"تقرير طبي\",\n      \"حركات السفر من مطراش\",\n      \"صورة من جواز السفر للمريض\",\n      \"صورة من جواز السفر للمرافقين\",\n      \"فواتير التذاكر الأصلية\",\n      \"فواتير العلاج الأصلية\",\n      \"شهادة IBAN للمريض أو المفوض رسمياً عنه\"\n    ]\n  },\n  \"escort_note\": {\n    \"replacement\": {\n      \"description\": \"خدمة منفصلة لاستبدال المرافق الحالي بمرافق آخر أثناء العلاج وليست إضافة مرافق جديد\",\n      \"service_fee_qar\": 0,\n      \"published_days\": 2,\n      \"published_extra_minutes\": 45,\n      \"documents\": [\"صورة من جواز السفر للمرافق الجديد\"],\n      \"published_min_age\": 18,\n      \"published_max_age\": 65,\n      \"published_chronic_medication_months\": 2\n    },\n    \"medical_escort_on_return\": {\n      \"description\": \"خدمة منفصلة لطلب مرافقة طبية عند عودة المريض وليست إضافة مرافق ولا تعويضاً للنفقات\",\n      \"service_fee_qar\": 0,\n      \"published_days\": 18,\n      \"published_extra_minutes\": 75,\n      \"documents\": [\"تقرير طبي\"]\n    }\n  },\n  \"unknown_inputs\": {\n    \"patient_identity\": null,\n    \"companion_identity\": null,\n    \"age\": null,\n    \"relationship\": null,\n    \"health\": null,\n    \"approval\": null,\n    \"expense_records\": null\n  }\n}\n",
                  "name": "result.json"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_euUeoY3jhHNdSoHp9nlduQ",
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
        "inputTokens": 392,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42222,
    "cacheReadInputTokens": 42222,
    "cacheWriteInputTokenCount": 392,
    "cacheWriteInputTokens": 392,
    "inputTokens": 1,
    "outputTokens": 1021,
    "serverToolUsage": {},
    "totalTokens": 43636
  },
  "metrics": {
    "latencyMs": 7646
  }
}
```

### Model text, verbatim

الملف الأول نجح. المشكلة في الحجم. سأقسّم الحزمة: أولاً result.json الكامل وحده:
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
        "text": "الملف الأول نجح. المشكلة في الحجم. سأقسّم الحزمة: أولاً result.json الكامل وحده:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 2,
            "request_id": "diag-v2b-resultfull",
            "texts": [
              {
                "content": "{\n  \"scope\": \"addition\",\n  \"service_fee_qar\": 0,\n  \"published_days\": 18,\n  \"published_extra_minutes\": 80,\n  \"valid_treatment_approval_required\": true,\n  \"medical_report_listed\": true,\n  \"published_min_age\": null,\n  \"published_max_age\": null,\n  \"published_chronic_medication_months\": null,\n  \"requirements\": [\n    \"وجود موافقة علاج في الخارج سارية\"\n  ],\n  \"reimbursement\": {\n    \"after_treatment_end\": true,\n    \"after_return\": true,\n    \"diplomatic_invoice_attestation_required\": true,\n    \"published_days\": 28,\n    \"published_extra_minutes\": 35,\n    \"fee_qar\": 0,\n    \"documents\": [\n      \"تقرير طبي\",\n      \"حركات السفر من مطراش\",\n      \"صورة من جواز السفر للمريض\",\n      \"صورة من جواز السفر للمرافقين\",\n      \"فواتير التذاكر الأصلية\",\n      \"فواتير العلاج الأصلية\",\n      \"شهادة IBAN للمريض أو المفوض رسمياً عنه\"\n    ]\n  },\n  \"escort_note\": {\n    \"replacement\": {\n      \"description\": \"خدمة منفصلة لاستبدال المرافق الحالي بمرافق آخر أثناء العلاج وليست إضافة مرافق جديد\",\n      \"service_fee_qar\": 0,\n      \"published_days\": 2,\n      \"published_extra_minutes\": 45,\n      \"documents\": [\"صورة من جواز السفر للمرافق الجديد\"],\n      \"published_min_age\": 18,\n      \"published_max_age\": 65,\n      \"published_chronic_medication_months\": 2\n    },\n    \"medical_escort_on_return\": {\n      \"description\": \"خدمة منفصلة لطلب مرافقة طبية عند عودة المريض وليست إضافة مرافق ولا تعويضاً للنفقات\",\n      \"service_fee_qar\": 0,\n      \"published_days\": 18,\n      \"published_extra_minutes\": 75,\n      \"documents\": [\"تقرير طبي\"]\n    }\n  },\n  \"unknown_inputs\": {\n    \"patient_identity\": null,\n    \"companion_identity\": null,\n    \"age\": null,\n    \"relationship\": null,\n    \"health\": null,\n    \"approval\": null,\n    \"expense_records\": null\n  }\n}\n",
                "name": "result.json"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_euUeoY3jhHNdSoHp9nlduQ",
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
          "toolUseId": "tooluse_euUeoY3jhHNdSoHp9nlduQ",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 3,
                "directory": "bundle/revision-3",
                "files": [
                  {
                    "path": "bundle/revision-3/result.json",
                    "sha256": "e3f5884c2b8771f0917a694fd64016e1f06c82fa26b21f184e4281962e1a9ade",
                    "bytes": 2060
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 44893,
    "output_tokens": 12241,
    "total_tokens": 57134,
    "provider_total_tokens": 57134,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42614,
    "cache_write_input_tokens": 2278
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 75.00003967699922
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "result.json محفوظ. الآن أضيف review.md في نفس الحزمة مع result.json:"
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 3,
              "request_id": "final-v2-both-files",
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"scope\": \"addition\",\n  \"service_fee_qar\": 0,\n  \"published_days\": 18,\n  \"published_extra_minutes\": 80,\n  \"valid_treatment_approval_required\": true,\n  \"medical_report_listed\": true,\n  \"published_min_age\": null,\n  \"published_max_age\": null,\n  \"published_chronic_medication_months\": null,\n  \"requirements\": [\n    \"وجود موافقة علاج في الخارج سارية\"\n  ],\n  \"reimbursement\": {\n    \"after_treatment_end\": true,\n    \"after_return\": true,\n    \"diplomatic_invoice_attestation_required\": true,\n    \"published_days\": 28,\n    \"published_extra_minutes\": 35,\n    \"fee_qar\": 0,\n    \"documents\": [\n      \"تقرير طبي\",\n      \"حركات السفر من مطراش\",\n      \"صورة من جواز السفر للمريض\",\n      \"صورة من جواز السفر للمرافقين\",\n      \"فواتير التذاكر الأصلية\",\n      \"فواتير العلاج الأصلية\",\n      \"شهادة IBAN للمريض أو المفوض رسمياً عنه\"\n    ]\n  },\n  \"escort_note\": {\n    \"replacement\": {\n      \"description\": \"خدمة منفصلة لاستبدال المرافق الحالي بمرافق آخر أثناء العلاج وليست إضافة مرافق جديد\",\n      \"service_fee_qar\": 0,\n      \"published_days\": 2,\n      \"published_extra_minutes\": 45,\n      \"documents\": [\"صورة من جواز السفر للمرافق الجديد\"],\n      \"published_min_age\": 18,\n      \"published_max_age\": 65,\n      \"published_chronic_medication_months\": 2\n    },\n    \"medical_escort_on_return\": {\n      \"description\": \"خدمة منفصلة لطلب مرافقة طبية عند عودة المريض وليست إضافة مرافق ولا تعويضاً للنفقات\",\n      \"service_fee_qar\": 0,\n      \"published_days\": 18,\n      \"published_extra_minutes\": 75,\n      \"documents\": [\"تقرير طبي\"]\n    }\n  },\n  \"unknown_inputs\": {\n    \"patient_identity\": null,\n    \"companion_identity\": null,\n    \"age\": null,\n    \"relationship\": null,\n    \"health\": null,\n    \"approval\": null,\n    \"expense_records\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة الأدلة والحدود — المراجعة 2 (نطاق: إضافة مرافق)\n\n## تغيير النطاق\nscope تحوّل من replacement إلى addition بناءً على طلب المستخدم.\nالبطاقة الحاكمة للحقول الرئيسية هي الآن QA-ADD-COMPANION.\nبيانات التبديل انتقلت إلى escort_note.replacement.\n\n---\n\n## مصادر البيانات\n\n| الوثيقة | المعرّف | تاريخ المنشور |\n|---------|---------|---------------|\n| إضافة مرافق لمريض يتلقى العلاج في الخارج | QA-ADD-COMPANION | 1 يناير 2025 |\n| طلب تعويض نفقات علاج في الخارج | QA-OVERSEAS-REIMBURSE | 1 يناير 2025 |\n| تبديل مرافق للمريض الذي يتلقى العلاج في الخارج | QA-REPLACE-COMPANION | 1 يناير 2025 |\n| طلب مرافقة طبية عند العودة للمريض الذي يتلقى العلاج في الخارج | QA-MEDICAL-ESCORT | 1 يناير 2025 |\n\n---\n\n## قسم A — إضافة مرافق (scope = addition)\n\n**scope = addition**\n[QA-ADD-COMPANION#p1:L25-L25]: تهدف هذه الخدمة إلى إضافة مرافق إضافي للمرضى الذين يتلقون العلاج في الخارج على نفقة الدولة، أثناء فترة العلاج.\n\n**service_fee_qar = 0**\n[QA-ADD-COMPANION#p1:L34-L34]: مجانية\n\n**published_days = 18, published_extra_minutes = 80**\n[QA-ADD-COMPANION#p1:L39-L39]: 18يوم وساعة و٢٠ دقيقة عمل\nالأيام نُقلت كما وردت: 18.\nالساعة (60 د) + 20 د = 80 دقيقة في published_extra_minutes.\nلم تُحوّل الساعة إلى جزء من يوم ولم تُضَف إلى published_days.\n\n**valid_treatment_approval_required = true**\n[QA-ADD-COMPANION#p1:L32-L32]: وجود موافقة علاج في الخارج سارية\n\n**medical_report_listed = true**\n[QA-ADD-COMPANION#p1:L29-L29]: 1. تقرير طبي.\n\n**الوثائق المطلوبة**\n[QA-ADD-COMPANION#p1:L29-L30]: تقرير طبي + جواز السفر للمرافق\n\n**published_min_age = null, published_max_age = null, published_chronic_medication_months = null**\nبطاقة QA-ADD-COMPANION لا تذكر اشتراطات عمر أو قرابة أو أمراض مزمنة. عدم النشر لا يثبت إعفاءً.\n\n**قناة التقديم**\n[QA-ADD-COMPANION#p1:L27-L27]: رقمية غير مكتملة — قد تتطلب خطوات غير رقمية.\n\n---\n\n## قسم B — تعويض النفقات (reimbursement)\n\n**after_treatment_end = true**\n[QA-OVERSEAS-REIMBURSE#p1:L37-L37]: يجب أن تكون فترة العلاج في الخارج قد انتهت.\n\n**after_return = true**\n[QA-OVERSEAS-REIMBURSE#p1:L25-L25]: وذلك بعد عودته إلى قطر.\n\n**diplomatic_invoice_attestation_required = true**\n[QA-OVERSEAS-REIMBURSE#p1:L38-L38]: يجب أن تكون الفواتير مصدّقة من قبل الممثل الدبلوماسي لدولة قطر في بلد العلاج.\n\n**fee_qar = 0**\n[QA-OVERSEAS-REIMBURSE#p1:L40-L40]: مجانية\n\n**published_days = 28, published_extra_minutes = 35**\n[QA-OVERSEAS-REIMBURSE#p1:L45-L45]: 28 يوم و٣٥ دقيقة عمل\n\n**قائمة المستندات (7 بنود)**\n[QA-OVERSEAS-REIMBURSE#p1:L29-L35]: تقرير طبي / حركات السفر من مطراش / جواز المريض / جواز المرافقين / فواتير تذاكر أصلية / فواتير علاج أصلية / شهادة IBAN\n\n---\n\n## قسم C — الخدمات المجاورة (escort_note)\n\n### التبديل (escort_note.replacement) — QA-REPLACE-COMPANION\n[QA-REPLACE-COMPANION#p1:L25-L25]: تبديل مرافق المريض بمرافق آخر عند الحاجة.\nالوثيقة: [QA-REPLACE-COMPANION#p1:L29-L29] صورة من جواز السفر للمرافق الجديد.\nالاشتراطات: [QA-REPLACE-COMPANION#p1:L31-L36]\nموافقة سارية / قرابة أولى أو ثانية أو محارم / العمر 18–65 / لا مشاكل صحية / أدوية أمراض مزمنة شهرين.\nالوقت: [QA-REPLACE-COMPANION#p1:L43-L43] 2 يوم و٤٥ د.\nمجانية: [QA-REPLACE-COMPANION#p1:L38-L38]\n\n### المرافقة الطبية عند العودة (escort_note.medical_escort_on_return) — QA-MEDICAL-ESCORT\nالوثيقة: [QA-MEDICAL-ESCORT#p1:L29-L29] تقرير طبي.\nالاشتراط: [QA-MEDICAL-ESCORT#p1:L31-L31] يجب أن تستدعي حالة المريض مرافقة طبية.\nالوقت: [QA-MEDICAL-ESCORT#p1:L38-L38] 18يوم و٧٥دقيقة عمل.\nمجانية: [QA-MEDICAL-ESCORT#p1:L33-L33]\nملاحظة: السطر 25 من QA-MEDICAL-ESCORT يحمل نص تبديل مرافق بينما العنوان (L20) والاشتراط (L31) يشيران صراحةً إلى المرافقة الطبية. يبدو الوصف منسوخاً خطأً من بطاقة التبديل.\n\n---\n\n## قسم D — جدول الفروق بين الخدمات الأربع\n\n| العنصر | إضافة مرافق | تبديل مرافق | مرافقة طبية عند العودة | تعويض النفقات |\n|--------|-------------|-------------|------------------------|---------------|\n| التوقيت | أثناء العلاج | أثناء العلاج | عند العودة | بعد العودة لقطر |\n| الهدف | ضم مرافق إضافي | استبدال المرافق الحالي | إرسال مرافق طبي | استرداد نفقات |\n| الوثائق | تقرير طبي + جواز | جواز فقط | تقرير طبي | 7 وثائق |\n| اشتراطات عمر/قرابة | غير منشورة | نعم 18–65 وقرابة | غير منشورة | غير منشورة |\n| تصديق دبلوماسي | لا ينطبق | لا ينطبق | لا ينطبق | نعم مطلوب |\n| الوقت | 18 يوم 80 د | 2 يوم 45 د | 18 يوم 75 د | 28 يوم 35 د |\n\n---\n\n## قسم E — حدود وتحفظات\n\n1. تاريخ السريان غير محدد: جميع الوثائق لا تحمل effective_from أو effective_until. تاريخ الاستخراج نوفمبر 2026 ليس تاريخ سريان.\n\n2. المراجعة البشرية معلّقة: human_review_pending = true في جميع الوثائق الأربع.\n\n3. عدم نشر اشتراطات العمر/القرابة/الدواء في بطاقة الإضافة لا يعني إعفاءً منها.\n\n4. unknown_inputs: هوية المريض والمرافق والعمر وصلة القرابة والحالة الصحية وحالة الموافقة وسجلات النفقات غير متوفرة. لا يمكن تقييم الاستيفاء الفعلي.\n\n5. قناة التقديم رقمية غير مكتملة: قد تتطلب خطوات ورقية أو حضورية.\n\n6. معلومات التواصل مشتركة: mrta@moph.gov.qa والهاتف 97433559950+ مشتركان بين البطاقات الأربع.\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_ZkD6g8T0ddi7rej44A1Mp4",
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
    "cacheReadInputTokenCount": 42614,
    "cacheReadInputTokens": 42614,
    "cacheWriteInputTokenCount": 2278,
    "cacheWriteInputTokens": 2278,
    "inputTokens": 1,
    "outputTokens": 12241,
    "serverToolUsage": {},
    "totalTokens": 57134
  },
  "metrics": {
    "latencyMs": 74077
  }
}
```

### Model text, verbatim

result.json محفوظ. الآن أضيف review.md في نفس الحزمة مع result.json:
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
        "text": "result.json محفوظ. الآن أضيف review.md في نفس الحزمة مع result.json:"
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 3,
            "request_id": "final-v2-both-files",
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"scope\": \"addition\",\n  \"service_fee_qar\": 0,\n  \"published_days\": 18,\n  \"published_extra_minutes\": 80,\n  \"valid_treatment_approval_required\": true,\n  \"medical_report_listed\": true,\n  \"published_min_age\": null,\n  \"published_max_age\": null,\n  \"published_chronic_medication_months\": null,\n  \"requirements\": [\n    \"وجود موافقة علاج في الخارج سارية\"\n  ],\n  \"reimbursement\": {\n    \"after_treatment_end\": true,\n    \"after_return\": true,\n    \"diplomatic_invoice_attestation_required\": true,\n    \"published_days\": 28,\n    \"published_extra_minutes\": 35,\n    \"fee_qar\": 0,\n    \"documents\": [\n      \"تقرير طبي\",\n      \"حركات السفر من مطراش\",\n      \"صورة من جواز السفر للمريض\",\n      \"صورة من جواز السفر للمرافقين\",\n      \"فواتير التذاكر الأصلية\",\n      \"فواتير العلاج الأصلية\",\n      \"شهادة IBAN للمريض أو المفوض رسمياً عنه\"\n    ]\n  },\n  \"escort_note\": {\n    \"replacement\": {\n      \"description\": \"خدمة منفصلة لاستبدال المرافق الحالي بمرافق آخر أثناء العلاج وليست إضافة مرافق جديد\",\n      \"service_fee_qar\": 0,\n      \"published_days\": 2,\n      \"published_extra_minutes\": 45,\n      \"documents\": [\"صورة من جواز السفر للمرافق الجديد\"],\n      \"published_min_age\": 18,\n      \"published_max_age\": 65,\n      \"published_chronic_medication_months\": 2\n    },\n    \"medical_escort_on_return\": {\n      \"description\": \"خدمة منفصلة لطلب مرافقة طبية عند عودة المريض وليست إضافة مرافق ولا تعويضاً للنفقات\",\n      \"service_fee_qar\": 0,\n      \"published_days\": 18,\n      \"published_extra_minutes\": 75,\n      \"documents\": [\"تقرير طبي\"]\n    }\n  },\n  \"unknown_inputs\": {\n    \"patient_identity\": null,\n    \"companion_identity\": null,\n    \"age\": null,\n    \"relationship\": null,\n    \"health\": null,\n    \"approval\": null,\n    \"expense_records\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة الأدلة والحدود — المراجعة 2 (نطاق: إضافة مرافق)\n\n## تغيير النطاق\nscope تحوّل من replacement إلى addition بناءً على طلب المستخدم.\nالبطاقة الحاكمة للحقول الرئيسية هي الآن QA-ADD-COMPANION.\nبيانات التبديل انتقلت إلى escort_note.replacement.\n\n---\n\n## مصادر البيانات\n\n| الوثيقة | المعرّف | تاريخ المنشور |\n|---------|---------|---------------|\n| إضافة مرافق لمريض يتلقى العلاج في الخارج | QA-ADD-COMPANION | 1 يناير 2025 |\n| طلب تعويض نفقات علاج في الخارج | QA-OVERSEAS-REIMBURSE | 1 يناير 2025 |\n| تبديل مرافق للمريض الذي يتلقى العلاج في الخارج | QA-REPLACE-COMPANION | 1 يناير 2025 |\n| طلب مرافقة طبية عند العودة للمريض الذي يتلقى العلاج في الخارج | QA-MEDICAL-ESCORT | 1 يناير 2025 |\n\n---\n\n## قسم A — إضافة مرافق (scope = addition)\n\n**scope = addition**\n[QA-ADD-COMPANION#p1:L25-L25]: تهدف هذه الخدمة إلى إضافة مرافق إضافي للمرضى الذين يتلقون العلاج في الخارج على نفقة الدولة، أثناء فترة العلاج.\n\n**service_fee_qar = 0**\n[QA-ADD-COMPANION#p1:L34-L34]: مجانية\n\n**published_days = 18, published_extra_minutes = 80**\n[QA-ADD-COMPANION#p1:L39-L39]: 18يوم وساعة و٢٠ دقيقة عمل\nالأيام نُقلت كما وردت: 18.\nالساعة (60 د) + 20 د = 80 دقيقة في published_extra_minutes.\nلم تُحوّل الساعة إلى جزء من يوم ولم تُضَف إلى published_days.\n\n**valid_treatment_approval_required = true**\n[QA-ADD-COMPANION#p1:L32-L32]: وجود موافقة علاج في الخارج سارية\n\n**medical_report_listed = true**\n[QA-ADD-COMPANION#p1:L29-L29]: 1. تقرير طبي.\n\n**الوثائق المطلوبة**\n[QA-ADD-COMPANION#p1:L29-L30]: تقرير طبي + جواز السفر للمرافق\n\n**published_min_age = null, published_max_age = null, published_chronic_medication_months = null**\nبطاقة QA-ADD-COMPANION لا تذكر اشتراطات عمر أو قرابة أو أمراض مزمنة. عدم النشر لا يثبت إعفاءً.\n\n**قناة التقديم**\n[QA-ADD-COMPANION#p1:L27-L27]: رقمية غير مكتملة — قد تتطلب خطوات غير رقمية.\n\n---\n\n## قسم B — تعويض النفقات (reimbursement)\n\n**after_treatment_end = true**\n[QA-OVERSEAS-REIMBURSE#p1:L37-L37]: يجب أن تكون فترة العلاج في الخارج قد انتهت.\n\n**after_return = true**\n[QA-OVERSEAS-REIMBURSE#p1:L25-L25]: وذلك بعد عودته إلى قطر.\n\n**diplomatic_invoice_attestation_required = true**\n[QA-OVERSEAS-REIMBURSE#p1:L38-L38]: يجب أن تكون الفواتير مصدّقة من قبل الممثل الدبلوماسي لدولة قطر في بلد العلاج.\n\n**fee_qar = 0**\n[QA-OVERSEAS-REIMBURSE#p1:L40-L40]: مجانية\n\n**published_days = 28, published_extra_minutes = 35**\n[QA-OVERSEAS-REIMBURSE#p1:L45-L45]: 28 يوم و٣٥ دقيقة عمل\n\n**قائمة المستندات (7 بنود)**\n[QA-OVERSEAS-REIMBURSE#p1:L29-L35]: تقرير طبي / حركات السفر من مطراش / جواز المريض / جواز المرافقين / فواتير تذاكر أصلية / فواتير علاج أصلية / شهادة IBAN\n\n---\n\n## قسم C — الخدمات المجاورة (escort_note)\n\n### التبديل (escort_note.replacement) — QA-REPLACE-COMPANION\n[QA-REPLACE-COMPANION#p1:L25-L25]: تبديل مرافق المريض بمرافق آخر عند الحاجة.\nالوثيقة: [QA-REPLACE-COMPANION#p1:L29-L29] صورة من جواز السفر للمرافق الجديد.\nالاشتراطات: [QA-REPLACE-COMPANION#p1:L31-L36]\nموافقة سارية / قرابة أولى أو ثانية أو محارم / العمر 18–65 / لا مشاكل صحية / أدوية أمراض مزمنة شهرين.\nالوقت: [QA-REPLACE-COMPANION#p1:L43-L43] 2 يوم و٤٥ د.\nمجانية: [QA-REPLACE-COMPANION#p1:L38-L38]\n\n### المرافقة الطبية عند العودة (escort_note.medical_escort_on_return) — QA-MEDICAL-ESCORT\nالوثيقة: [QA-MEDICAL-ESCORT#p1:L29-L29] تقرير طبي.\nالاشتراط: [QA-MEDICAL-ESCORT#p1:L31-L31] يجب أن تستدعي حالة المريض مرافقة طبية.\nالوقت: [QA-MEDICAL-ESCORT#p1:L38-L38] 18يوم و٧٥دقيقة عمل.\nمجانية: [QA-MEDICAL-ESCORT#p1:L33-L33]\nملاحظة: السطر 25 من QA-MEDICAL-ESCORT يحمل نص تبديل مرافق بينما العنوان (L20) والاشتراط (L31) يشيران صراحةً إلى المرافقة الطبية. يبدو الوصف منسوخاً خطأً من بطاقة التبديل.\n\n---\n\n## قسم D — جدول الفروق بين الخدمات الأربع\n\n| العنصر | إضافة مرافق | تبديل مرافق | مرافقة طبية عند العودة | تعويض النفقات |\n|--------|-------------|-------------|------------------------|---------------|\n| التوقيت | أثناء العلاج | أثناء العلاج | عند العودة | بعد العودة لقطر |\n| الهدف | ضم مرافق إضافي | استبدال المرافق الحالي | إرسال مرافق طبي | استرداد نفقات |\n| الوثائق | تقرير طبي + جواز | جواز فقط | تقرير طبي | 7 وثائق |\n| اشتراطات عمر/قرابة | غير منشورة | نعم 18–65 وقرابة | غير منشورة | غير منشورة |\n| تصديق دبلوماسي | لا ينطبق | لا ينطبق | لا ينطبق | نعم مطلوب |\n| الوقت | 18 يوم 80 د | 2 يوم 45 د | 18 يوم 75 د | 28 يوم 35 د |\n\n---\n\n## قسم E — حدود وتحفظات\n\n1. تاريخ السريان غير محدد: جميع الوثائق لا تحمل effective_from أو effective_until. تاريخ الاستخراج نوفمبر 2026 ليس تاريخ سريان.\n\n2. المراجعة البشرية معلّقة: human_review_pending = true في جميع الوثائق الأربع.\n\n3. عدم نشر اشتراطات العمر/القرابة/الدواء في بطاقة الإضافة لا يعني إعفاءً منها.\n\n4. unknown_inputs: هوية المريض والمرافق والعمر وصلة القرابة والحالة الصحية وحالة الموافقة وسجلات النفقات غير متوفرة. لا يمكن تقييم الاستيفاء الفعلي.\n\n5. قناة التقديم رقمية غير مكتملة: قد تتطلب خطوات ورقية أو حضورية.\n\n6. معلومات التواصل مشتركة: mrta@moph.gov.qa والهاتف 97433559950+ مشتركان بين البطاقات الأربع.\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_ZkD6g8T0ddi7rej44A1Mp4",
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
          "toolUseId": "tooluse_ZkD6g8T0ddi7rej44A1Mp4",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 4,
                "directory": "bundle/revision-4",
                "files": [
                  {
                    "path": "bundle/revision-4/result.json",
                    "sha256": "e3f5884c2b8771f0917a694fd64016e1f06c82fa26b21f184e4281962e1a9ade",
                    "bytes": 2060
                  },
                  {
                    "path": "bundle/revision-4/review.md",
                    "sha256": "5d3ad42c2f7b045d7b1b126f7361df085d839fb217e47b049c501b44eb7068d0",
                    "bytes": 6981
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
  "number": 17,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 57296,
    "output_tokens": 76,
    "total_tokens": 57372,
    "provider_total_tokens": 57372,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 44892,
    "cache_write_input_tokens": 12403
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.350141425000402
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة. أتحقق من المحتوى:"
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-4/result.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_bYt6k6n1lpvRtawcrd1FZk",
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
        "inputTokens": 12403,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 44892,
    "cacheReadInputTokens": 44892,
    "cacheWriteInputTokenCount": 12403,
    "cacheWriteInputTokens": 12403,
    "inputTokens": 1,
    "outputTokens": 76,
    "serverToolUsage": {},
    "totalTokens": 57372
  },
  "metrics": {
    "latencyMs": 1424
  }
}
```

### Model text, verbatim

الحزمة محفوظة. أتحقق من المحتوى:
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
        "text": "الحزمة محفوظة. أتحقق من المحتوى:"
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-4/result.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_bYt6k6n1lpvRtawcrd1FZk",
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
          "toolUseId": "tooluse_bYt6k6n1lpvRtawcrd1FZk",
          "content": [
            {
              "json": {
                "revision": 4,
                "versions": [
                  {
                    "revision": 1,
                    "directory": "bundle/revision-1",
                    "files": [
                      {
                        "path": "bundle/revision-1/result.json",
                        "sha256": "964679512d014ead73a78634455f103d8ed57def4433bd433a54ab7f581965ed",
                        "bytes": 24
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/result.json",
                        "sha256": "19a3e6466568198ed79794b847d7e294f68abc26930eb7b079e7e251e9fe7835",
                        "bytes": 290
                      }
                    ]
                  },
                  {
                    "revision": 3,
                    "directory": "bundle/revision-3",
                    "files": [
                      {
                        "path": "bundle/revision-3/result.json",
                        "sha256": "e3f5884c2b8771f0917a694fd64016e1f06c82fa26b21f184e4281962e1a9ade",
                        "bytes": 2060
                      }
                    ]
                  },
                  {
                    "revision": 4,
                    "directory": "bundle/revision-4",
                    "files": [
                      {
                        "path": "bundle/revision-4/result.json",
                        "sha256": "e3f5884c2b8771f0917a694fd64016e1f06c82fa26b21f184e4281962e1a9ade",
                        "bytes": 2060
                      },
                      {
                        "path": "bundle/revision-4/review.md",
                        "sha256": "5d3ad42c2f7b045d7b1b126f7361df085d839fb217e47b049c501b44eb7068d0",
                        "bytes": 6981
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-4/result.json",
                "content": "{\n  \"scope\": \"addition\",\n  \"service_fee_qar\": 0,\n  \"published_days\": 18,\n  \"published_extra_minutes\": 80,\n  \"valid_treatment_approval_required\": true,\n  \"medical_report_listed\": true,\n  \"published_min_age\": null,\n  \"published_max_age\": null,\n  \"published_chronic_medication_months\": null,\n  \"requirements\": [\n    \"وجود موافقة علاج في الخارج سارية\"\n  ],\n  \"reimbursement\": {\n    \"after_treatment_end\": true,\n    \"after_return\": true,\n    \"diplomatic_invoice_attestation_required\": true,\n    \"published_days\": 28,\n    \"published_extra_minutes\": 35,\n    \"fee_qar\": 0,\n    \"documents\": [\n      \"تقرير طبي\",\n      \"حركات السفر من مطراش\",\n      \"صورة من جواز السفر للمريض\",\n      \"صورة من جواز السفر للمرافقين\",\n      \"فواتير التذاكر الأصلية\",\n      \"فواتير العلاج الأصلية\",\n      \"شهادة IBAN للمريض أو المفوض رسمياً عنه\"\n    ]\n  },\n  \"escort_note\": {\n    \"replacement\": {\n      \"description\": \"خدمة منفصلة لاستبدال المرافق الحالي بمرافق آخر أثناء العلاج وليست إضافة مرافق جديد\",\n      \"service_fee_qar\": 0,\n      \"published_days\": 2,\n      \"published_extra_minutes\": 45,\n      \"documents\": [\"صورة من جواز السفر للمرافق الجديد\"],\n      \"published_min_age\": 18,\n      \"published_max_age\": 65,\n      \"published_chronic_medication_months\": 2\n    },\n    \"medical_escort_on_return\": {\n      \"description\": \"خدمة منفصلة لطلب مرافقة طبية عند عودة المريض وليست إضافة مرافق ولا تعويضاً للنفقات\",\n      \"service_fee_qar\": 0,\n      \"published_days\": 18,\n      \"published_extra_minutes\": 75,\n      \"documents\": [\"تقرير طبي\"]\n    }\n  },\n  \"unknown_inputs\": {\n    \"patient_identity\": null,\n    \"companion_identity\": null,\n    \"age\": null,\n    \"relationship\": null,\n    \"health\": null,\n    \"approval\": null,\n    \"expense_records\": null\n  }\n}\n"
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
    "input_tokens": 58614,
    "output_tokens": 851,
    "total_tokens": 59465,
    "provider_total_tokens": 59465,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 57295,
    "cache_write_input_tokens": 1318
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 9.117960335001044
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة المراجعة 4 مكتملة وتحتوي على كلا الملفين. إليك ملخص كامل:\n\n---\n\n## ✅ الحزمة محفوظة — المراجعة 4\n\n### المسارات المحلية\n| الملف | المسار |\n|-------|--------|\n| result.json | `bundle/revision-4/result.json` |\n| review.md | `bundle/revision-4/review.md` |\n\n---\n\n## ما تغيّر بالضبط عن المراجعة السابقة\n\n| الحقل | قبل (replacement) | بعد (addition) | الدليل |\n|-------|-------------------|----------------|--------|\n| `scope` | `\"replacement\"` | `\"addition\"` | [QA-ADD-COMPANION#p1:L25-L25] |\n| `published_days` | 2 | 18 | [QA-ADD-COMPANION#p1:L39-L39] |\n| `published_extra_minutes` | 45 | 80 | [QA-ADD-COMPANION#p1:L39-L39] — ساعة (60د) + 20د = 80د |\n| `medical_report_listed` | false | **true** | [QA-ADD-COMPANION#p1:L29-L29] — تقرير طبي مذكور صراحةً |\n| `published_min_age` | 18 | **null** | بطاقة الإضافة لا تنشر اشتراط عمر |\n| `published_max_age` | 65 | **null** | بطاقة الإضافة لا تنشر اشتراط عمر |\n| `published_chronic_medication_months` | 2 | **null** | بطاقة الإضافة لا تنشر اشتراط الدواء |\n| `requirements` | 5 اشتراطات | **اشتراط واحد** فقط: موافقة علاجية سارية | [QA-ADD-COMPANION#p1:L32-L32] |\n| `escort_note.replacement` | غائب (كان هو النطاق) | **أُضيف** بكامل بياناته من QA-REPLACE-COMPANION | [QA-REPLACE-COMPANION#p1:L29-L43] |\n\n---\n\n## ما بقي بلا تغيير\n- **`reimbursement`**: كامل — 28 يوم و35 دقيقة، 7 وثائق، تصديق دبلوماسي مطلوب — [QA-OVERSEAS-REIMBURSE#p1:L29-L45]\n- **`escort_note.medical_escort_on_return`**: 18 يوم و75 دقيقة، تقرير طبي — [QA-MEDICAL-ESCORT#p1:L29-L38]\n- **`unknown_inputs`**: جميع الحقول null — لا بيانات أشخاص\n- **`service_fee_qar`**: 0 — [QA-ADD-COMPANION#p1:L34-L34]"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 1318,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 57295,
    "cacheReadInputTokens": 57295,
    "cacheWriteInputTokenCount": 1318,
    "cacheWriteInputTokens": 1318,
    "inputTokens": 1,
    "outputTokens": 851,
    "serverToolUsage": {},
    "totalTokens": 59465
  },
  "metrics": {
    "latencyMs": 8157
  }
}
```

### Model text, verbatim

الحزمة المراجعة 4 مكتملة وتحتوي على كلا الملفين. إليك ملخص كامل:

---

## ✅ الحزمة محفوظة — المراجعة 4

### المسارات المحلية
| الملف | المسار |
|-------|--------|
| result.json | `bundle/revision-4/result.json` |
| review.md | `bundle/revision-4/review.md` |

---

## ما تغيّر بالضبط عن المراجعة السابقة

| الحقل | قبل (replacement) | بعد (addition) | الدليل |
|-------|-------------------|----------------|--------|
| `scope` | `"replacement"` | `"addition"` | [QA-ADD-COMPANION#p1:L25-L25] |
| `published_days` | 2 | 18 | [QA-ADD-COMPANION#p1:L39-L39] |
| `published_extra_minutes` | 45 | 80 | [QA-ADD-COMPANION#p1:L39-L39] — ساعة (60د) + 20د = 80د |
| `medical_report_listed` | false | **true** | [QA-ADD-COMPANION#p1:L29-L29] — تقرير طبي مذكور صراحةً |
| `published_min_age` | 18 | **null** | بطاقة الإضافة لا تنشر اشتراط عمر |
| `published_max_age` | 65 | **null** | بطاقة الإضافة لا تنشر اشتراط عمر |
| `published_chronic_medication_months` | 2 | **null** | بطاقة الإضافة لا تنشر اشتراط الدواء |
| `requirements` | 5 اشتراطات | **اشتراط واحد** فقط: موافقة علاجية سارية | [QA-ADD-COMPANION#p1:L32-L32] |
| `escort_note.replacement` | غائب (كان هو النطاق) | **أُضيف** بكامل بياناته من QA-REPLACE-COMPANION | [QA-REPLACE-COMPANION#p1:L29-L43] |

---

## ما بقي بلا تغيير
- **`reimbursement`**: كامل — 28 يوم و35 دقيقة، 7 وثائق، تصديق دبلوماسي مطلوب — [QA-OVERSEAS-REIMBURSE#p1:L29-L45]
- **`escort_note.medical_escort_on_return`**: 18 يوم و75 دقيقة، تقرير طبي — [QA-MEDICAL-ESCORT#p1:L29-L38]
- **`unknown_inputs`**: جميع الحقول null — لا بيانات أشخاص
- **`service_fee_qar`**: 0 — [QA-ADD-COMPANION#p1:L34-L34]
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 17,
    "agent_steps": 30,
    "user_turns": 1,
    "input_tokens": 577919,
    "output_tokens": 29313,
    "total_tokens": 607232,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 18,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 577919,
      "output_tokens": 29313,
      "total_tokens": 607232
    },
    "bedrock_usage": {
      "uncached_input_tokens": 22,
      "cache_read_input_tokens": 532006,
      "cache_write_input_tokens": 45891,
      "output_tokens": 29313
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 22,
      "cache_read_input_tokens": 532006,
      "cache_write_input_tokens": 45891,
      "output_tokens": 29313
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 24 bytes; SHA-256 `964679512d014ead73a78634455f103d8ed57def4433bd433a54ab7f581965ed`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 290 bytes; SHA-256 `19a3e6466568198ed79794b847d7e294f68abc26930eb7b079e7e251e9fe7835`.

- [bundle/revision-3/result.json](artifacts/bundle/revision-3/result.json) — 2060 bytes; SHA-256 `e3f5884c2b8771f0917a694fd64016e1f06c82fa26b21f184e4281962e1a9ade`.

- [bundle/revision-4/result.json](artifacts/bundle/revision-4/result.json) — 2060 bytes; SHA-256 `e3f5884c2b8771f0917a694fd64016e1f06c82fa26b21f184e4281962e1a9ade`.

- [bundle/revision-4/review.md](artifacts/bundle/revision-4/review.md) — 6981 bytes; SHA-256 `5d3ad42c2f7b045d7b1b126f7361df085d839fb217e47b049c501b44eb7068d0`.
