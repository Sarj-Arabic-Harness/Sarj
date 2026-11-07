# Exact Bedrock Converse walkthrough — GOV-TA-JO-007-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-JO-007-ar",
  "prompt_presentation": "shared-arabic-instruction-natural-question-native-tool-contracts-v3",
  "endpoint": "https://bedrock-runtime.us-east-1.amazonaws.com/model/us.anthropic.claude-sonnet-4-6/converse",
  "store": null,
  "parallel_tool_calls": false,
  "timeout_seconds": 180,
  "max_output_tokens": 16384,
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
    "conditions_sha256": "3eb00b145ca5feb9d9a3a34441cca4f6210517140aec6bdf80ac5c3235774a61",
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
    "maxTokens": 16384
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
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، ولا توجد جولات لردود المستخدم. الحد الأقصى 60 إجراءً، منها 50 استدعاءً للأدوات، خلال 1800 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 32000 حرفاً."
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
        "text": "قارن إعداد ملف شهادة الجنسية الأردنية العامة وملف تجنس زوجة الأردني وفق البطاقتين. لا تخلط مدد الإقامة ومدد الزواج، وافصل تقديم الملف عن الموافقة السابقة وخطوات تسلم الشهادة. احفظ result.json بمفاتيح general,wives,route_documents,approval_dependencies,unknown_inputs. general يحتوي article4_residence_years,article12_residence_years,application_fee_jod,stamp_fils,arab_expatriate_certificate_jod,foreign_certificate_jod,late_registration_penalty_jod أعداداً. wives يحتوي arab_marriage_years,nonarab_marriage_years,fee_jod,service_minutes أعداداً وremarriage_resets_clock قيمة منطقية تبين احتساب المدة من الزواج الجديد إذا سبق طلاق الزوجين. route_documents خريطة قائمة وثائق لكل مسار وapproval_dependencies قائمة. unknown_inputs يحتوي nationality,marriage_date,remarriage_date,minister_approval,eligible_now بقيم null. اكتب review.md يبين شروط استمرار الرابطة ونطاق الزمن المنشور والرسوم المشروطة والوثائق الخاصة بكل مسار. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 13340,
    "output_tokens": 28,
    "total_tokens": 13368,
    "provider_total_tokens": 13368,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12705,
    "cache_write_input_tokens": 632
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0241839810000783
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
            "toolUseId": "tooluse_N64JCl2JxlC3GfknbJDP7w",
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
        "inputTokens": 632,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12705,
    "cacheReadInputTokens": 12705,
    "cacheWriteInputTokenCount": 632,
    "cacheWriteInputTokens": 632,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 13368
  },
  "metrics": {
    "latencyMs": 1269
  }
}
```

## API call 2

[Full submitted request](api_calls/002.request.json) · [Native provider response](api_calls/002.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
          "toolUseId": "tooluse_N64JCl2JxlC3GfknbJDP7w",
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
          "toolUseId": "tooluse_N64JCl2JxlC3GfknbJDP7w",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "JO-CSPD-NATIONALITY",
                    "title": "الحصول على شهادة الجنسية الأردنية",
                    "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/11",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T10:50:45.355345+00:00",
                    "sha256": "0bc6e1d8b48b8a7a6a856f929b86e9eced50269aeebd5a5b58b5a6ec38f182de",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      195
                    ]
                  },
                  {
                    "document_id": "JO-CSPD-WIVES",
                    "title": "تجنس الزوجات",
                    "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/12",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T10:50:45.355702+00:00",
                    "sha256": "0afb00cd5973a034c3408fb71f16bf162a6f6d96637dfc030118790b29409347",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      189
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
    "input_tokens": 13852,
    "output_tokens": 91,
    "total_tokens": 13943,
    "provider_total_tokens": 13943,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13337,
    "cache_write_input_tokens": 514
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9441126649999205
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
              "document_id": "JO-CSPD-NATIONALITY",
              "page": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_t79kJgepB3smZ3MjTWY8Ag",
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
        "inputTokens": 514,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13337,
    "cacheReadInputTokens": 13337,
    "cacheWriteInputTokenCount": 514,
    "cacheWriteInputTokens": 514,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 13943
  },
  "metrics": {
    "latencyMs": 1192
  }
}
```

## API call 3

[Full submitted request](api_calls/003.request.json) · [Native provider response](api_calls/003.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "JO-CSPD-NATIONALITY",
            "page": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_t79kJgepB3smZ3MjTWY8Ag",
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
          "toolUseId": "tooluse_t79kJgepB3smZ3MjTWY8Ag",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-CSPD-NATIONALITY",
                  "title": "الحصول على شهادة الجنسية الأردنية",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/11",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:50:45.355345+00:00",
                  "sha256": "0bc6e1d8b48b8a7a6a856f929b86e9eced50269aeebd5a5b58b5a6ec38f182de",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    195
                  ]
                },
                "page": 1,
                "total_lines": 195,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png <https://www.cspd.gov.jo/Default/Ar>"
                  },
                  {
                    "line": 2,
                    "text": "English <javascript:__doPostBack('ctl00$ctl00$LinkButton1','')>"
                  },
                  {
                    "line": 3,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/search.svg"
                  },
                  {
                    "line": 4,
                    "text": "اكتب الكلمة الرئيسية هنا"
                  },
                  {
                    "line": 5,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/eye.png"
                  },
                  {
                    "line": 6,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/half-moon.png"
                  },
                  {
                    "line": 7,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/star.png"
                  },
                  {
                    "line": 8,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/minus.png"
                  },
                  {
                    "line": 9,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/plus.png"
                  },
                  {
                    "line": 10,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/reffresh.png"
                  },
                  {
                    "line": 11,
                    "text": "الرئيسية <https://www.cspd.gov.jo/Default/Ar>"
                  },
                  {
                    "line": 12,
                    "text": "بوابة التوظيف <https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81?View=63>"
                  },
                  {
                    "line": 13,
                    "text": "خدمات الموظفين <https://sites.google.com/view/kmscspd/homepage>"
                  },
                  {
                    "line": 14,
                    "text": "خريطة الموقع <https://maps.app.goo.gl/R1sYtrYf8epsLaWQ7>"
                  },
                  {
                    "line": 15,
                    "text": "منصة بخدمتكم <https://portal.jordan.gov.jo/wps/portal/Home/CMU/CMU?lang=ar&isFromLangChange=yes#/complaintVerification?type=Complaints>"
                  },
                  {
                    "line": 16,
                    "text": "البورتال <https://eservice-cspd.gov.jo/>"
                  },
                  {
                    "line": 17,
                    "text": "عن الدائرة <javascript:void(0)>"
                  },
                  {
                    "line": 18,
                    "text": "نبذة تاريخية عن الدائرة <https://www.cspd.gov.jo/Ar/Pages/نبذة_تاريخية_عن_الدائرة>"
                  },
                  {
                    "line": 19,
                    "text": "كلمة المدير العام <https://www.cspd.gov.jo/Ar/Pages/كلمة_المدير_العام>"
                  },
                  {
                    "line": 20,
                    "text": "الرؤية والرسالة والقيم الجوهرية <https://www.cspd.gov.jo/Ar/Pages/الرؤية_والرسالة_والقيم_الجوهرية>"
                  },
                  {
                    "line": 21,
                    "text": "المدراء العامون <https://www.cspd.gov.jo/AR/List/المدراء__العامون>"
                  },
                  {
                    "line": 22,
                    "text": "الهيكل التنظيمي <https://www.cspd.gov.jo/Ar/Pages/الهيكل_التنظيمي>"
                  },
                  {
                    "line": 23,
                    "text": "الخدمات الالكترونية <https://www.cspd.gov.jo/AR/List/الخدمات_الالكترونية>"
                  },
                  {
                    "line": 24,
                    "text": "الخدمات <javascript:void(0)>"
                  },
                  {
                    "line": 25,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 26,
                    "text": "دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 27,
                    "text": "التشريعات <javascript:void(0)>"
                  },
                  {
                    "line": 28,
                    "text": "القوانين <https://www.cspd.gov.jo/AR/Pages/_القوانين_>"
                  },
                  {
                    "line": 29,
                    "text": "الانظمة <https://www.cspd.gov.jo/Ar/List/الانظمة>"
                  },
                  {
                    "line": 30,
                    "text": "التعليمات <https://www.cspd.gov.jo/Ar/List/التعليمات>"
                  },
                  {
                    "line": 31,
                    "text": "مديريات الدائرة ومكاتبها <https://www.cspd.gov.jo/AR/List/مديريات_الدائرة_والمكاتب>"
                  },
                  {
                    "line": 32,
                    "text": "مركز المعلومات <javascript:void(0)>"
                  },
                  {
                    "line": 33,
                    "text": "تقييم الموقع الإلكتروني"
                  },
                  {
                    "line": 34,
                    "text": "<https://www.cspd.gov.jo/AR/Forms/%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A?View=19>"
                  },
                  {
                    "line": 35,
                    "text": "استبانة قياس رضا الشركاء الدائرة 2023"
                  },
                  {
                    "line": 36,
                    "text": "<https://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D8%A7%D9%86%D8%A9_%D9%82%D9%8A%D8%A7%D8%B3_%D8%B1%D8%B6%D8%A7_%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%A1_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_2023?View=18>"
                  },
                  {
                    "line": 37,
                    "text": "استبيان الرضا عن الخدمات الالكترونية"
                  },
                  {
                    "line": 38,
                    "text": "<http://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%B1%D8%B6%D8%A7_%D8%B9%D9%86_%E2%80%8F%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_%E2%80%8F?View=9>"
                  },
                  {
                    "line": 39,
                    "text": "التقارير السنوية <https://www.cspd.gov.jo/Ar/List/التقارير_السنوية>"
                  },
                  {
                    "line": 40,
                    "text": "خطط ومنهجيات <https://www.cspd.gov.jo/Ar/List/خطط_ومنهجيات>"
                  },
                  {
                    "line": 41,
                    "text": "الخطة الاستراتيجية <https://www.cspd.gov.jo/AR/Pages/_الخطة__الاستراتيجية>"
                  },
                  {
                    "line": 42,
                    "text": "دراسة تقييم الأثر <https://www.cspd.gov.jo/AR/List/دراسة_تقييم_الأثر>"
                  },
                  {
                    "line": 43,
                    "text": "ميثاق تقديم الخدمة <https://www.cspd.gov.jo/Ar/Pages/ميثاق_تقديم_الخدمة>"
                  },
                  {
                    "line": 44,
                    "text": "الموظفين المتميزين <https://www.cspd.gov.jo/Ar/Pages/الموظفين_المتميزين>"
                  },
                  {
                    "line": 45,
                    "text": "المركز الإعلامي <javascript:void(0)>"
                  },
                  {
                    "line": 46,
                    "text": "الأخبار <https://www.cspd.gov.jo/AR/Modules/News>"
                  },
                  {
                    "line": 47,
                    "text": "البوم الصور <https://www.cspd.gov.jo/Ar/Modules/Photogallery>"
                  },
                  {
                    "line": 48,
                    "text": "البوم الفيديو <https://www.cspd.gov.jo/Ar/Modules/Videogallery>"
                  },
                  {
                    "line": 49,
                    "text": "اتصل بنا <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 50,
                    "text": "Search <javascript:WebForm_DoPostBackWithOptions(new WebForm_PostBackOptions(\"ctl00$ctl00$LinkButton2\", \"\", true, \"SearchGroup\", \"\", false, true))>"
                  },
                  {
                    "line": 51,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/reffresh.png"
                  },
                  {
                    "line": 52,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/plus.png"
                  },
                  {
                    "line": 53,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/minus.png"
                  },
                  {
                    "line": 54,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/star.png"
                  },
                  {
                    "line": 55,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/half-moon.png"
                  },
                  {
                    "line": 56,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/eye.png"
                  },
                  {
                    "line": 57,
                    "text": "اكتب الكلمة الرئيسية هنا"
                  },
                  {
                    "line": 58,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/search.png"
                  },
                  {
                    "line": 59,
                    "text": "English <javascript:__doPostBack('ctl00$ctl00$lnkBtnChangeLang','')>"
                  },
                  {
                    "line": 60,
                    "text": "[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png <https://www.cspd.gov.jo/Default/Ar>"
                  },
                  {
                    "line": 61,
                    "text": "الرئيسية <https://www.cspd.gov.jo/Default/Ar>"
                  },
                  {
                    "line": 62,
                    "text": "بوابة التوظيف <https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81?View=63>"
                  },
                  {
                    "line": 63,
                    "text": "خدمات الموظفين <https://sites.google.com/view/kmscspd/homepage>"
                  },
                  {
                    "line": 64,
                    "text": "خريطة الموقع <https://maps.app.goo.gl/R1sYtrYf8epsLaWQ7>"
                  },
                  {
                    "line": 65,
                    "text": "منصة بخدمتكم <https://portal.jordan.gov.jo/wps/portal/Home/CMU/CMU?lang=ar&isFromLangChange=yes#/complaintVerification?type=Complaints>"
                  },
                  {
                    "line": 66,
                    "text": "البورتال <https://eservice-cspd.gov.jo/>"
                  },
                  {
                    "line": 67,
                    "text": "عن الدائرة <javascript:void(0)>"
                  },
                  {
                    "line": 68,
                    "text": "نبذة تاريخية عن الدائرة <https://www.cspd.gov.jo/Ar/Pages/نبذة_تاريخية_عن_الدائرة> كلمة المدير العام <https://www.cspd.gov.jo/Ar/Pages/كلمة_المدير_العام> الرؤية والرسالة والقيم"
                  },
                  {
                    "line": 69,
                    "text": "الجوهرية <https://www.cspd.gov.jo/Ar/Pages/الرؤية_والرسالة_والقيم_الجوهرية> المدراء العامون <https://www.cspd.gov.jo/AR/List/المدراء__العامون> الهيكل التنظيمي"
                  },
                  {
                    "line": 70,
                    "text": "<https://www.cspd.gov.jo/Ar/Pages/الهيكل_التنظيمي>"
                  },
                  {
                    "line": 71,
                    "text": "|"
                  },
                  {
                    "line": 72,
                    "text": "الخدمات الالكترونية <https://www.cspd.gov.jo/AR/List/الخدمات_الالكترونية>"
                  },
                  {
                    "line": 73,
                    "text": "|"
                  },
                  {
                    "line": 74,
                    "text": "الخدمات <javascript:void(0)>"
                  },
                  {
                    "line": 75,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات> دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 76,
                    "text": "|"
                  },
                  {
                    "line": 77,
                    "text": "التشريعات <javascript:void(0)>"
                  },
                  {
                    "line": 78,
                    "text": "القوانين <https://www.cspd.gov.jo/AR/Pages/_القوانين_> الانظمة <https://www.cspd.gov.jo/Ar/List/الانظمة> التعليمات <https://www.cspd.gov.jo/Ar/List/التعليمات>"
                  },
                  {
                    "line": 79,
                    "text": "|"
                  },
                  {
                    "line": 80,
                    "text": "مديريات الدائرة ومكاتبها <https://www.cspd.gov.jo/AR/List/مديريات_الدائرة_والمكاتب>"
                  },
                  {
                    "line": 81,
                    "text": "|"
                  },
                  {
                    "line": 82,
                    "text": "مركز المعلومات <javascript:void(0)>"
                  },
                  {
                    "line": 83,
                    "text": "تقييم الموقع الإلكتروني"
                  },
                  {
                    "line": 84,
                    "text": "<https://www.cspd.gov.jo/AR/Forms/%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A?View=19> استبانة"
                  },
                  {
                    "line": 85,
                    "text": "قياس رضا الشركاء الدائرة 2023"
                  },
                  {
                    "line": 86,
                    "text": "<https://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D8%A7%D9%86%D8%A9_%D9%82%D9%8A%D8%A7%D8%B3_%D8%B1%D8%B6%D8%A7_%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%A1_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_2023?View=18>"
                  },
                  {
                    "line": 87,
                    "text": "استبيان الرضا عن الخدمات الالكترونية"
                  },
                  {
                    "line": 88,
                    "text": "<http://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%B1%D8%B6%D8%A7_%D8%B9%D9%86_%E2%80%8F%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_%E2%80%8F?View=9>"
                  },
                  {
                    "line": 89,
                    "text": "التقارير السنوية <https://www.cspd.gov.jo/Ar/List/التقارير_السنوية> خطط ومنهجيات <https://www.cspd.gov.jo/Ar/List/خطط_ومنهجيات> الخطة الاستراتيجية"
                  },
                  {
                    "line": 90,
                    "text": "<https://www.cspd.gov.jo/AR/Pages/_الخطة__الاستراتيجية> دراسة تقييم الأثر <https://www.cspd.gov.jo/AR/List/دراسة_تقييم_الأثر> ميثاق تقديم الخدمة"
                  },
                  {
                    "line": 91,
                    "text": "<https://www.cspd.gov.jo/Ar/Pages/ميثاق_تقديم_الخدمة> الموظفين المتميزين <https://www.cspd.gov.jo/Ar/Pages/الموظفين_المتميزين>"
                  },
                  {
                    "line": 92,
                    "text": "|"
                  },
                  {
                    "line": 93,
                    "text": "المركز الإعلامي <javascript:void(0)>"
                  },
                  {
                    "line": 94,
                    "text": "الأخبار <https://www.cspd.gov.jo/AR/Modules/News> البوم الصور <https://www.cspd.gov.jo/Ar/Modules/Photogallery> البوم الفيديو <https://www.cspd.gov.jo/Ar/Modules/Videogallery>"
                  },
                  {
                    "line": 95,
                    "text": "|"
                  },
                  {
                    "line": 96,
                    "text": "اتصل بنا <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 97,
                    "text": "|"
                  },
                  {
                    "line": 98,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/title-bullet.png"
                  },
                  {
                    "line": 99,
                    "text": "دليل الخدمات"
                  },
                  {
                    "line": 100,
                    "text": "الرئيسية <https://www.cspd.gov.jo/Default/Ar/>"
                  },
                  {
                    "line": 101,
                    "text": "الخدمات"
                  },
                  {
                    "line": 102,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 103,
                    "text": "الحصول على شهادة الجنسية الاردنية"
                  },
                  {
                    "line": 104,
                    "text": "شارك"
                  },
                  {
                    "line": 105,
                    "text": "<table>"
                  },
                  {
                    "line": 106,
                    "text": "<tr><td colspan=\"2\">الحصول على شهادة الجنسية الأردنية</td></tr>"
                  },
                  {
                    "line": 107,
                    "text": "<tr><td>الفئة المستفيدة</td><td>الأجانب الذين يرغبون بالحصول على الجنسية الاردنية وتنطبق عليهم شروطها</td></tr>"
                  },
                  {
                    "line": 108,
                    "text": "<tr><td>أماكن تقديم الخدمة</td><td>مركز الدائرة الرئيسي / الادارة القانونية / مكتب الجنسية</td></tr>"
                  },
                  {
                    "line": 109,
                    "text": "<tr><td>شروط تقديم الخدمة</td><td>1. حضور صاحب العلاقة إلى الدائرة لتقديم طلب تجنس مرفقا به الوثائق ليتم تنسيب المادة القانونية التي تنطبق عليه (المادة 4 تجنس العربي) (المادة 5"
                  },
                  {
                    "line": 110,
                    "text": "تجنس المغترب) (المادة 12 التجنس للأجنبي)</td></tr>"
                  },
                  {
                    "line": 111,
                    "text": "<tr><td rowspan=\"9\">الوثائق المطلوبة للحصول على الخدمة</td><td>1. موافقة معالي وزيرالداخلية على السير بمعامله التجنس.</td></tr>"
                  },
                  {
                    "line": 112,
                    "text": "<tr><td>2. شهادة عدم محكوميه.</td></tr>"
                  },
                  {
                    "line": 113,
                    "text": "<tr><td>3. شهادة خلو من الأمراض.</td></tr>"
                  },
                  {
                    "line": 114,
                    "text": "<tr><td>5. استدعاء من نسختين يتضمن تخليه عن جنسيته الأصلية للمادتين (4) العربي ) و(5 المغترب) و(12 اجنبي)</td></tr>"
                  },
                  {
                    "line": 115,
                    "text": "<tr><td>6. صورة شخصية.</td></tr>"
                  },
                  {
                    "line": 116,
                    "text": "<tr><td>7. إثبات تسلسل الإقامة (المادة 4/ إقامة 15 سنة ,المادة 12 إقامة 4 سنوات).</td></tr>"
                  },
                  {
                    "line": 117,
                    "text": "<tr><td>8. صورة عن جواز السفر الذي يحمله طالب التجنس.</td></tr>"
                  },
                  {
                    "line": 118,
                    "text": "<tr><td>9. شهادة ميلاد لأولاده لمن هم دون الثامنة عشرة من العمر.</td></tr>"
                  },
                  {
                    "line": 119,
                    "text": "<tr><td>9. استدعاء من نسختين يتضمن تخليه عن جنسيته الأصلية.</td></tr>"
                  },
                  {
                    "line": 120,
                    "text": "<tr><td colspan=\"2\">إجراءات تقديم الخدمة</td></tr>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document; independent source review pending. Capture date is not an effective date.",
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
    "input_tokens": 20323,
    "output_tokens": 110,
    "total_tokens": 20433,
    "provider_total_tokens": 20433,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13851,
    "cache_write_input_tokens": 6471
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1629872080002315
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
              "document_id": "JO-CSPD-NATIONALITY",
              "page": 1,
              "start_line": 120,
              "max_lines": 75
            },
            "name": "read_document",
            "toolUseId": "tooluse_vKRLZ7VyJkAAWPAt3Ra1qP",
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
        "inputTokens": 6471,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13851,
    "cacheReadInputTokens": 13851,
    "cacheWriteInputTokenCount": 6471,
    "cacheWriteInputTokens": 6471,
    "inputTokens": 1,
    "outputTokens": 110,
    "serverToolUsage": {},
    "totalTokens": 20433
  },
  "metrics": {
    "latencyMs": 1521
  }
}
```

## API call 4

[Full submitted request](api_calls/004.request.json) · [Native provider response](api_calls/004.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "JO-CSPD-NATIONALITY",
            "page": 1,
            "start_line": 120,
            "max_lines": 75
          },
          "name": "read_document",
          "toolUseId": "tooluse_vKRLZ7VyJkAAWPAt3Ra1qP",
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
          "toolUseId": "tooluse_vKRLZ7VyJkAAWPAt3Ra1qP",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-CSPD-NATIONALITY",
                  "title": "الحصول على شهادة الجنسية الأردنية",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/11",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:50:45.355345+00:00",
                  "sha256": "0bc6e1d8b48b8a7a6a856f929b86e9eced50269aeebd5a5b58b5a6ec38f182de",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    195
                  ]
                },
                "page": 1,
                "total_lines": 195,
                "start_line": 120,
                "end_line": 194,
                "next_line": 195,
                "lines": [
                  {
                    "line": 120,
                    "text": "<tr><td colspan=\"2\">إجراءات تقديم الخدمة</td></tr>"
                  },
                  {
                    "line": 121,
                    "text": "<tr><td colspan=\"2\">1. مراجعة مكتب الجنسية بعد استلام رسالة بصدور موافقة معالي وزير الداخلية.</td></tr>"
                  },
                  {
                    "line": 122,
                    "text": "<tr><td colspan=\"2\">2. تدقيق البيانات الواردة في الوثائق المشار اليها أعلاه وتصحيح اي خطأ ان وجد من قبل موظف مكتب الجنسية واجازة الطلب .</td></tr>"
                  },
                  {
                    "line": 123,
                    "text": "<tr><td colspan=\"2\">3. مراجعة امين الصندوق لاستيفاء الرسوم القانونية</td></tr>"
                  },
                  {
                    "line": 124,
                    "text": "<tr><td colspan=\"2\">4. اجازة المعاملة من امين المكتب او مساعدة.</td></tr>"
                  },
                  {
                    "line": 125,
                    "text": "<tr><td colspan=\"2\">5. تظهير الجنسية وتصحيح اي معلومات اخرى</td></tr>"
                  },
                  {
                    "line": 126,
                    "text": "<tr><td colspan=\"2\">6. تدقيق شهادة الجنسية بعد الطباعة.</td></tr>"
                  },
                  {
                    "line": 127,
                    "text": "<tr><td colspan=\"2\">7. تسلم شهادة التجنس الاردنية لمتلقي الخدمة بعد حفظ صورة.</td></tr>"
                  },
                  {
                    "line": 128,
                    "text": "<tr><td colspan=\"2\">8. تحويل المواطن الى مكتب الاحوال والجوازات لاصدار الوثائق الجديدة بالجنسية الاردنية</td></tr>"
                  },
                  {
                    "line": 129,
                    "text": "<tr><td>الزمن المستغرق لتقديم الخدمة</td><td>يوم عمل رسمي</td></tr>"
                  },
                  {
                    "line": 130,
                    "text": "<tr><td rowspan=\"6\">شركاء الخدمة</td><td>وزارة الداخلية (كتاب موافقة مختوم وموقع)</td></tr>"
                  },
                  {
                    "line": 131,
                    "text": "<tr><td>مجلس الوزراء (كتاب موافقة على منح الجنسية)</td></tr>"
                  },
                  {
                    "line": 132,
                    "text": "<tr><td>وزارة العدل (كتاب عدم محكومية)</td></tr>"
                  },
                  {
                    "line": 133,
                    "text": "<tr><td>وزارة الصحة (كتاب خلو أمراض)</td></tr>"
                  },
                  {
                    "line": 134,
                    "text": "<tr><td>الاقامة والحدود (كتاب تسلسل إقامات)</td></tr>"
                  },
                  {
                    "line": 135,
                    "text": "<tr><td>محاكم الصلح/قاضي الصلح (كتاب حلف اليمين موقع).</td></tr>"
                  },
                  {
                    "line": 136,
                    "text": "<tr><td>ملاحظات</td><td>لا يوجد</td></tr>"
                  },
                  {
                    "line": 137,
                    "text": "<tr><td rowspan=\"3\">الرسوم</td><td>- 100 دينار رسوم طلب تجنيس + طوابع الواردات بقيمة 500 فلس.</td></tr>"
                  },
                  {
                    "line": 138,
                    "text": "<tr><td>- 3000 دينار رسوم شهادة رسوم الجنسية (للعربي والمغترب) (غرامة 50 دينار تاخير التسجيل بالسجل المدني).</td></tr>"
                  },
                  {
                    "line": 139,
                    "text": "<tr><td>- 5000 دينار رسوم شهادة التجنس للأجنبي (غرامة 50 دينار تاخير التسجيل في السجل المدني).</td></tr>"
                  },
                  {
                    "line": 140,
                    "text": "</table>"
                  },
                  {
                    "line": 141,
                    "text": "الخدمات"
                  },
                  {
                    "line": 142,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 143,
                    "text": "دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 144,
                    "text": "كيف تقيم محتوى الصفحة؟"
                  },
                  {
                    "line": 145,
                    "text": "مدونة السلوك الوظيفي <https://csb.gov.jo/web/index.php?option=com_k2&view=item&task=download&id=1565_581b94752373d50c8de76aa839504125&Itemid=406&lang=ar>"
                  },
                  {
                    "line": 146,
                    "text": "روابط مفيدة <https://www.cspd.gov.jo/Ar/Modules/UsefulLinks>"
                  },
                  {
                    "line": 147,
                    "text": "الاسئلة الاكثر تكرارا <https://www.cspd.gov.jo/AR/Modules/FAQ>"
                  },
                  {
                    "line": 148,
                    "text": "نتائج استطلاع الرأي <https://www.cspd.gov.jo/Ar/Modules/Poll>"
                  },
                  {
                    "line": 149,
                    "text": "منصة التوعية بالأمن السيبراني - Safe Online <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 150,
                    "text": "وسائل التواصل الاجتماعي"
                  },
                  {
                    "line": 151,
                    "text": "[image: facebook] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/facebook(1).png <https://www.facebook.com/CSPD.JO>"
                  },
                  {
                    "line": 152,
                    "text": "[image: twitter] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/twitter(1).png <https://twitter.com/Cspdgov_jordan>"
                  },
                  {
                    "line": 153,
                    "text": "[image: YouTube] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/youtube-logo-png-white-3-1.png <https://www.youtube.com/channel/UCvyv0rj4bvfxjFdcI-GN5Tg>"
                  },
                  {
                    "line": 154,
                    "text": "معلومات الاتصال <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 155,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 156,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/11>"
                  },
                  {
                    "line": 157,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 158,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/11>"
                  },
                  {
                    "line": 159,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 160,
                    "text": "معلومات الاتصال"
                  },
                  {
                    "line": 161,
                    "text": "الهاتف: +96265636666 <tel:+96265636666>"
                  },
                  {
                    "line": 162,
                    "text": "الفاكس: +96225636657 <tel:+96225636657>"
                  },
                  {
                    "line": 163,
                    "text": "الموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام."
                  },
                  {
                    "line": 164,
                    "text": "اوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون من شهر ايلول من الساعة (11:00 صباحاً- 7:00"
                  },
                  {
                    "line": 165,
                    "text": "مساءً)، ويكون الدوام شتاءً ابتداءً من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة"
                  },
                  {
                    "line": 166,
                    "text": "(10:00صباحاً - 2:00 بعد الظهر)"
                  },
                  {
                    "line": 167,
                    "text": "اقرأ المزيد [image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/read-more.png <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 168,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 169,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 170,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/11>"
                  },
                  {
                    "line": 171,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 172,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/11>"
                  },
                  {
                    "line": 173,
                    "text": "هذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366"
                  },
                  {
                    "line": 174,
                    "text": "يدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري"
                  },
                  {
                    "line": 175,
                    "text": "البرامج اللازمة للتصفح: برنامج ادوبي ريدر"
                  },
                  {
                    "line": 176,
                    "text": "عدد زوار الموقع: 11948766"
                  },
                  {
                    "line": 177,
                    "text": "اخر تعديل: 02/11/2026"
                  },
                  {
                    "line": 178,
                    "text": "للابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo"
                  },
                  {
                    "line": 179,
                    "text": "[image: تواصل بوابتك للتواصل مع الجهات الحكومية ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/tawasal-0.png <https://www.tawasal.gov.jo/>"
                  },
                  {
                    "line": 180,
                    "text": "[image: Save OnLine] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/safeonline.jpg <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 181,
                    "text": "[image: حكومتي بخدمتي ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner2-0.jpg <https://jordan.gov.jo>"
                  },
                  {
                    "line": 182,
                    "text": "[image: بخدمتكم لانه واجبنا] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner1-0-0.jpg <https://jordan.gov.jo/ar/custompages/onyourservice>"
                  },
                  {
                    "line": 183,
                    "text": "[image: الخطة الوطنية الشاملة لحقوق الانسان] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo51.jpg"
                  },
                  {
                    "line": 184,
                    "text": "<https://www.cspd.gov.jo/EBV4.0/Root_Storage/AR/الخطة_الوطنية_الشاملة_لحقوق_الإنسان_للأعوام_2016-2025.pdf>"
                  },
                  {
                    "line": 185,
                    "text": "[image: حق الحصول على المعلومة ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo3.png <https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/37>"
                  },
                  {
                    "line": 186,
                    "text": "[image: رسالة عمان ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo4.png <http://ammanmessage.com/?lang=ar>"
                  },
                  {
                    "line": 187,
                    "text": "[image: استثمر في الاردن] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/logo-0.png <https://invest.jo/home-page>"
                  },
                  {
                    "line": 188,
                    "text": "سياسة الخصوصية <https://www.cspd.gov.jo/AR/Pages/سياسة_الخصوصية> شروط الاستخدام <https://www.cspd.gov.jo/AR/Pages/شروط_الاستخدام> إخلاء المسؤولية"
                  },
                  {
                    "line": 189,
                    "text": "<https://www.cspd.gov.jo/AR/Pages/إخلاء_المسؤولية> حقوق النشر <https://www.cspd.gov.jo/AR/Pages/حقوق_النشر>"
                  },
                  {
                    "line": 190,
                    "text": "جميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات"
                  },
                  {
                    "line": 191,
                    "text": "تصميم وتطوير Echo Technology <http://echo.jo/>"
                  },
                  {
                    "line": 192,
                    "text": "[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png"
                  },
                  {
                    "line": 193,
                    "text": "Content is not available in English languange"
                  },
                  {
                    "line": 194,
                    "text": "Cancel <javascript:__doPostBack('ctl00$ctl00$btnCancel','')>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document; independent source review pending. Capture date is not an effective date.",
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 24895,
    "output_tokens": 91,
    "total_tokens": 24986,
    "provider_total_tokens": 24986,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20322,
    "cache_write_input_tokens": 4572
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.230570741000065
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
              "document_id": "JO-CSPD-WIVES",
              "max_lines": 120,
              "page": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_BTqQ6xpHjMRLdjaVmXCHhE",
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
        "inputTokens": 4572,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20322,
    "cacheReadInputTokens": 20322,
    "cacheWriteInputTokenCount": 4572,
    "cacheWriteInputTokens": 4572,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 24986
  },
  "metrics": {
    "latencyMs": 1495
  }
}
```

## API call 5

[Full submitted request](api_calls/005.request.json) · [Native provider response](api_calls/005.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "JO-CSPD-WIVES",
            "max_lines": 120,
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_BTqQ6xpHjMRLdjaVmXCHhE",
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
          "toolUseId": "tooluse_BTqQ6xpHjMRLdjaVmXCHhE",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-CSPD-WIVES",
                  "title": "تجنس الزوجات",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/12",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:50:45.355702+00:00",
                  "sha256": "0afb00cd5973a034c3408fb71f16bf162a6f6d96637dfc030118790b29409347",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    189
                  ]
                },
                "page": 1,
                "total_lines": 189,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png <https://www.cspd.gov.jo/Default/Ar>"
                  },
                  {
                    "line": 2,
                    "text": "English <javascript:__doPostBack('ctl00$ctl00$LinkButton1','')>"
                  },
                  {
                    "line": 3,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/search.svg"
                  },
                  {
                    "line": 4,
                    "text": "اكتب الكلمة الرئيسية هنا"
                  },
                  {
                    "line": 5,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/eye.png"
                  },
                  {
                    "line": 6,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/half-moon.png"
                  },
                  {
                    "line": 7,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/star.png"
                  },
                  {
                    "line": 8,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/minus.png"
                  },
                  {
                    "line": 9,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/plus.png"
                  },
                  {
                    "line": 10,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/reffresh.png"
                  },
                  {
                    "line": 11,
                    "text": "الرئيسية <https://www.cspd.gov.jo/Default/Ar>"
                  },
                  {
                    "line": 12,
                    "text": "بوابة التوظيف <https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81?View=63>"
                  },
                  {
                    "line": 13,
                    "text": "خدمات الموظفين <https://sites.google.com/view/kmscspd/homepage>"
                  },
                  {
                    "line": 14,
                    "text": "خريطة الموقع <https://maps.app.goo.gl/R1sYtrYf8epsLaWQ7>"
                  },
                  {
                    "line": 15,
                    "text": "منصة بخدمتكم <https://portal.jordan.gov.jo/wps/portal/Home/CMU/CMU?lang=ar&isFromLangChange=yes#/complaintVerification?type=Complaints>"
                  },
                  {
                    "line": 16,
                    "text": "البورتال <https://eservice-cspd.gov.jo/>"
                  },
                  {
                    "line": 17,
                    "text": "عن الدائرة <javascript:void(0)>"
                  },
                  {
                    "line": 18,
                    "text": "نبذة تاريخية عن الدائرة <https://www.cspd.gov.jo/Ar/Pages/نبذة_تاريخية_عن_الدائرة>"
                  },
                  {
                    "line": 19,
                    "text": "كلمة المدير العام <https://www.cspd.gov.jo/Ar/Pages/كلمة_المدير_العام>"
                  },
                  {
                    "line": 20,
                    "text": "الرؤية والرسالة والقيم الجوهرية <https://www.cspd.gov.jo/Ar/Pages/الرؤية_والرسالة_والقيم_الجوهرية>"
                  },
                  {
                    "line": 21,
                    "text": "المدراء العامون <https://www.cspd.gov.jo/AR/List/المدراء__العامون>"
                  },
                  {
                    "line": 22,
                    "text": "الهيكل التنظيمي <https://www.cspd.gov.jo/Ar/Pages/الهيكل_التنظيمي>"
                  },
                  {
                    "line": 23,
                    "text": "الخدمات الالكترونية <https://www.cspd.gov.jo/AR/List/الخدمات_الالكترونية>"
                  },
                  {
                    "line": 24,
                    "text": "الخدمات <javascript:void(0)>"
                  },
                  {
                    "line": 25,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 26,
                    "text": "دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 27,
                    "text": "التشريعات <javascript:void(0)>"
                  },
                  {
                    "line": 28,
                    "text": "القوانين <https://www.cspd.gov.jo/AR/Pages/_القوانين_>"
                  },
                  {
                    "line": 29,
                    "text": "الانظمة <https://www.cspd.gov.jo/Ar/List/الانظمة>"
                  },
                  {
                    "line": 30,
                    "text": "التعليمات <https://www.cspd.gov.jo/Ar/List/التعليمات>"
                  },
                  {
                    "line": 31,
                    "text": "مديريات الدائرة ومكاتبها <https://www.cspd.gov.jo/AR/List/مديريات_الدائرة_والمكاتب>"
                  },
                  {
                    "line": 32,
                    "text": "مركز المعلومات <javascript:void(0)>"
                  },
                  {
                    "line": 33,
                    "text": "تقييم الموقع الإلكتروني"
                  },
                  {
                    "line": 34,
                    "text": "<https://www.cspd.gov.jo/AR/Forms/%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A?View=19>"
                  },
                  {
                    "line": 35,
                    "text": "استبانة قياس رضا الشركاء الدائرة 2023"
                  },
                  {
                    "line": 36,
                    "text": "<https://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D8%A7%D9%86%D8%A9_%D9%82%D9%8A%D8%A7%D8%B3_%D8%B1%D8%B6%D8%A7_%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%A1_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_2023?View=18>"
                  },
                  {
                    "line": 37,
                    "text": "استبيان الرضا عن الخدمات الالكترونية"
                  },
                  {
                    "line": 38,
                    "text": "<http://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%B1%D8%B6%D8%A7_%D8%B9%D9%86_%E2%80%8F%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_%E2%80%8F?View=9>"
                  },
                  {
                    "line": 39,
                    "text": "التقارير السنوية <https://www.cspd.gov.jo/Ar/List/التقارير_السنوية>"
                  },
                  {
                    "line": 40,
                    "text": "خطط ومنهجيات <https://www.cspd.gov.jo/Ar/List/خطط_ومنهجيات>"
                  },
                  {
                    "line": 41,
                    "text": "الخطة الاستراتيجية <https://www.cspd.gov.jo/AR/Pages/_الخطة__الاستراتيجية>"
                  },
                  {
                    "line": 42,
                    "text": "دراسة تقييم الأثر <https://www.cspd.gov.jo/AR/List/دراسة_تقييم_الأثر>"
                  },
                  {
                    "line": 43,
                    "text": "ميثاق تقديم الخدمة <https://www.cspd.gov.jo/Ar/Pages/ميثاق_تقديم_الخدمة>"
                  },
                  {
                    "line": 44,
                    "text": "الموظفين المتميزين <https://www.cspd.gov.jo/Ar/Pages/الموظفين_المتميزين>"
                  },
                  {
                    "line": 45,
                    "text": "المركز الإعلامي <javascript:void(0)>"
                  },
                  {
                    "line": 46,
                    "text": "الأخبار <https://www.cspd.gov.jo/AR/Modules/News>"
                  },
                  {
                    "line": 47,
                    "text": "البوم الصور <https://www.cspd.gov.jo/Ar/Modules/Photogallery>"
                  },
                  {
                    "line": 48,
                    "text": "البوم الفيديو <https://www.cspd.gov.jo/Ar/Modules/Videogallery>"
                  },
                  {
                    "line": 49,
                    "text": "اتصل بنا <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 50,
                    "text": "Search <javascript:WebForm_DoPostBackWithOptions(new WebForm_PostBackOptions(\"ctl00$ctl00$LinkButton2\", \"\", true, \"SearchGroup\", \"\", false, true))>"
                  },
                  {
                    "line": 51,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/reffresh.png"
                  },
                  {
                    "line": 52,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/plus.png"
                  },
                  {
                    "line": 53,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/minus.png"
                  },
                  {
                    "line": 54,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/star.png"
                  },
                  {
                    "line": 55,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/half-moon.png"
                  },
                  {
                    "line": 56,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/eye.png"
                  },
                  {
                    "line": 57,
                    "text": "اكتب الكلمة الرئيسية هنا"
                  },
                  {
                    "line": 58,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/search.png"
                  },
                  {
                    "line": 59,
                    "text": "English <javascript:__doPostBack('ctl00$ctl00$lnkBtnChangeLang','')>"
                  },
                  {
                    "line": 60,
                    "text": "[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png <https://www.cspd.gov.jo/Default/Ar>"
                  },
                  {
                    "line": 61,
                    "text": "الرئيسية <https://www.cspd.gov.jo/Default/Ar>"
                  },
                  {
                    "line": 62,
                    "text": "بوابة التوظيف <https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81?View=63>"
                  },
                  {
                    "line": 63,
                    "text": "خدمات الموظفين <https://sites.google.com/view/kmscspd/homepage>"
                  },
                  {
                    "line": 64,
                    "text": "خريطة الموقع <https://maps.app.goo.gl/R1sYtrYf8epsLaWQ7>"
                  },
                  {
                    "line": 65,
                    "text": "منصة بخدمتكم <https://portal.jordan.gov.jo/wps/portal/Home/CMU/CMU?lang=ar&isFromLangChange=yes#/complaintVerification?type=Complaints>"
                  },
                  {
                    "line": 66,
                    "text": "البورتال <https://eservice-cspd.gov.jo/>"
                  },
                  {
                    "line": 67,
                    "text": "عن الدائرة <javascript:void(0)>"
                  },
                  {
                    "line": 68,
                    "text": "نبذة تاريخية عن الدائرة <https://www.cspd.gov.jo/Ar/Pages/نبذة_تاريخية_عن_الدائرة> كلمة المدير العام <https://www.cspd.gov.jo/Ar/Pages/كلمة_المدير_العام> الرؤية والرسالة والقيم"
                  },
                  {
                    "line": 69,
                    "text": "الجوهرية <https://www.cspd.gov.jo/Ar/Pages/الرؤية_والرسالة_والقيم_الجوهرية> المدراء العامون <https://www.cspd.gov.jo/AR/List/المدراء__العامون> الهيكل التنظيمي"
                  },
                  {
                    "line": 70,
                    "text": "<https://www.cspd.gov.jo/Ar/Pages/الهيكل_التنظيمي>"
                  },
                  {
                    "line": 71,
                    "text": "|"
                  },
                  {
                    "line": 72,
                    "text": "الخدمات الالكترونية <https://www.cspd.gov.jo/AR/List/الخدمات_الالكترونية>"
                  },
                  {
                    "line": 73,
                    "text": "|"
                  },
                  {
                    "line": 74,
                    "text": "الخدمات <javascript:void(0)>"
                  },
                  {
                    "line": 75,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات> دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 76,
                    "text": "|"
                  },
                  {
                    "line": 77,
                    "text": "التشريعات <javascript:void(0)>"
                  },
                  {
                    "line": 78,
                    "text": "القوانين <https://www.cspd.gov.jo/AR/Pages/_القوانين_> الانظمة <https://www.cspd.gov.jo/Ar/List/الانظمة> التعليمات <https://www.cspd.gov.jo/Ar/List/التعليمات>"
                  },
                  {
                    "line": 79,
                    "text": "|"
                  },
                  {
                    "line": 80,
                    "text": "مديريات الدائرة ومكاتبها <https://www.cspd.gov.jo/AR/List/مديريات_الدائرة_والمكاتب>"
                  },
                  {
                    "line": 81,
                    "text": "|"
                  },
                  {
                    "line": 82,
                    "text": "مركز المعلومات <javascript:void(0)>"
                  },
                  {
                    "line": 83,
                    "text": "تقييم الموقع الإلكتروني"
                  },
                  {
                    "line": 84,
                    "text": "<https://www.cspd.gov.jo/AR/Forms/%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A?View=19> استبانة"
                  },
                  {
                    "line": 85,
                    "text": "قياس رضا الشركاء الدائرة 2023"
                  },
                  {
                    "line": 86,
                    "text": "<https://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D8%A7%D9%86%D8%A9_%D9%82%D9%8A%D8%A7%D8%B3_%D8%B1%D8%B6%D8%A7_%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%A1_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_2023?View=18>"
                  },
                  {
                    "line": 87,
                    "text": "استبيان الرضا عن الخدمات الالكترونية"
                  },
                  {
                    "line": 88,
                    "text": "<http://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%B1%D8%B6%D8%A7_%D8%B9%D9%86_%E2%80%8F%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_%E2%80%8F?View=9>"
                  },
                  {
                    "line": 89,
                    "text": "التقارير السنوية <https://www.cspd.gov.jo/Ar/List/التقارير_السنوية> خطط ومنهجيات <https://www.cspd.gov.jo/Ar/List/خطط_ومنهجيات> الخطة الاستراتيجية"
                  },
                  {
                    "line": 90,
                    "text": "<https://www.cspd.gov.jo/AR/Pages/_الخطة__الاستراتيجية> دراسة تقييم الأثر <https://www.cspd.gov.jo/AR/List/دراسة_تقييم_الأثر> ميثاق تقديم الخدمة"
                  },
                  {
                    "line": 91,
                    "text": "<https://www.cspd.gov.jo/Ar/Pages/ميثاق_تقديم_الخدمة> الموظفين المتميزين <https://www.cspd.gov.jo/Ar/Pages/الموظفين_المتميزين>"
                  },
                  {
                    "line": 92,
                    "text": "|"
                  },
                  {
                    "line": 93,
                    "text": "المركز الإعلامي <javascript:void(0)>"
                  },
                  {
                    "line": 94,
                    "text": "الأخبار <https://www.cspd.gov.jo/AR/Modules/News> البوم الصور <https://www.cspd.gov.jo/Ar/Modules/Photogallery> البوم الفيديو <https://www.cspd.gov.jo/Ar/Modules/Videogallery>"
                  },
                  {
                    "line": 95,
                    "text": "|"
                  },
                  {
                    "line": 96,
                    "text": "اتصل بنا <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 97,
                    "text": "|"
                  },
                  {
                    "line": 98,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/title-bullet.png"
                  },
                  {
                    "line": 99,
                    "text": "دليل الخدمات"
                  },
                  {
                    "line": 100,
                    "text": "الرئيسية <https://www.cspd.gov.jo/Default/Ar/>"
                  },
                  {
                    "line": 101,
                    "text": "الخدمات"
                  },
                  {
                    "line": 102,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 103,
                    "text": "تجنس الزوجات"
                  },
                  {
                    "line": 104,
                    "text": "شارك"
                  },
                  {
                    "line": 105,
                    "text": "<table>"
                  },
                  {
                    "line": 106,
                    "text": "<tr><td colspan=\"2\">تجنس الزوجات</td></tr>"
                  },
                  {
                    "line": 107,
                    "text": "<tr><td>الفئة المستفيدة</td><td>زوجات الاردنيون الأجنبيات ممن تنطق عليهم الشروط الواردة في المادة الثامنة من قانون الجنسية .</td></tr>"
                  },
                  {
                    "line": 108,
                    "text": "<tr><td rowspan=\"2\">أماكن تقديم الخدمة</td><td>مركز الدائرة الرئيسي / الادارة القانونية / مكتب الجنسية</td></tr>"
                  },
                  {
                    "line": 109,
                    "text": "<tr><td>السفارات الاردنية والقنصليات بالخارج</td></tr>"
                  },
                  {
                    "line": 110,
                    "text": "<tr><td rowspan=\"4\">شروط تقديم الخدمة</td><td>1. ان تكون الرابطة الزوجية قائمة وقانونية.</td></tr>"
                  },
                  {
                    "line": 111,
                    "text": "<tr><td>2. مضي ثلاث سنوات من تاريخ عقد الزواج إذا كانت تحمل جنسية عربية، وخمس سنوات إذا كانت تحمل جنسية غير عربية</td></tr>"
                  },
                  {
                    "line": 112,
                    "text": "<tr><td>3. موافقة معالي وزير الداخلية ومن ضمنه الموافقات الأمنية .</td></tr>"
                  },
                  {
                    "line": 113,
                    "text": "<tr><td>4. الحضور شخصياً إلى مكتب الجنسية في مركز الدائرة او السفارات</td></tr>"
                  },
                  {
                    "line": 114,
                    "text": "<tr><td rowspan=\"6\">الوثائق المطلوبة للحصول على الخدمة</td><td>1. كتاب معالي وزير الداخلية يتضمن الموافقة على منح الجنسية (الكتروني)</td></tr>"
                  },
                  {
                    "line": 115,
                    "text": "<tr><td>2. دفتر العائلة مضاف فيه الزوجة</td></tr>"
                  },
                  {
                    "line": 116,
                    "text": "<tr><td>3. جواز سفر الزوجة بالجنسية السابقة لإثبات الشخصية.</td></tr>"
                  },
                  {
                    "line": 117,
                    "text": "<tr><td>4. شهادة ميلاد الاصلية</td></tr>"
                  },
                  {
                    "line": 118,
                    "text": "<tr><td>5. صورتان شخصيتان للزوجة.</td></tr>"
                  },
                  {
                    "line": 119,
                    "text": "<tr><td>6. الهوية الفلسطينية/ الإسرائيلية وبطاقات الجسور لمن يحملها.</td></tr>"
                  },
                  {
                    "line": 120,
                    "text": "<tr><td colspan=\"2\">إجراءات تقديم الخدمة</td></tr>"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document; independent source review pending. Capture date is not an effective date.",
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
    "input_tokens": 31320,
    "output_tokens": 110,
    "total_tokens": 31430,
    "provider_total_tokens": 31430,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 24894,
    "cache_write_input_tokens": 6425
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.464353062999635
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
              "document_id": "JO-CSPD-WIVES",
              "max_lines": 70,
              "page": 1,
              "start_line": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_rM3mOkz6LBbZMQyX0kfG3z",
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
        "inputTokens": 6425,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 24894,
    "cacheReadInputTokens": 24894,
    "cacheWriteInputTokenCount": 6425,
    "cacheWriteInputTokens": 6425,
    "inputTokens": 1,
    "outputTokens": 110,
    "serverToolUsage": {},
    "totalTokens": 31430
  },
  "metrics": {
    "latencyMs": 1515
  }
}
```

## API call 6

[Full submitted request](api_calls/006.request.json) · [Native provider response](api_calls/006.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "document_id": "JO-CSPD-WIVES",
            "max_lines": 70,
            "page": 1,
            "start_line": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_rM3mOkz6LBbZMQyX0kfG3z",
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
          "toolUseId": "tooluse_rM3mOkz6LBbZMQyX0kfG3z",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-CSPD-WIVES",
                  "title": "تجنس الزوجات",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/12",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:50:45.355702+00:00",
                  "sha256": "0afb00cd5973a034c3408fb71f16bf162a6f6d96637dfc030118790b29409347",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    189
                  ]
                },
                "page": 1,
                "total_lines": 189,
                "start_line": 120,
                "end_line": 189,
                "next_line": null,
                "lines": [
                  {
                    "line": 120,
                    "text": "<tr><td colspan=\"2\">إجراءات تقديم الخدمة</td></tr>"
                  },
                  {
                    "line": 121,
                    "text": "<tr><td colspan=\"2\">1. مراجعة مكتب الجنسية بعد استلام رسالة بصدور موافقة معالي وزير الداخلية.</td></tr>"
                  },
                  {
                    "line": 122,
                    "text": "<tr><td colspan=\"2\">2. تدقيق البيانات الواردة في الوثائق المشار اليها أعلاه وتصحيح اي خطأ ان وجد من قبل موظف مكتب الجنسية واجازة الطلب .</td></tr>"
                  },
                  {
                    "line": 123,
                    "text": "<tr><td colspan=\"2\">3. مراجعة امين الصندوق لاستيفاء الرسوم القانونية</td></tr>"
                  },
                  {
                    "line": 124,
                    "text": "<tr><td colspan=\"2\">4. اجازة المعاملة من امين المكتب او مساعدة.</td></tr>"
                  },
                  {
                    "line": 125,
                    "text": "<tr><td colspan=\"2\">5. تظهير الجنسية وتصحيح اي معلومات اخرى</td></tr>"
                  },
                  {
                    "line": 126,
                    "text": "<tr><td colspan=\"2\">6. تدقيق شهادة الجنسية بعد الطباعة.</td></tr>"
                  },
                  {
                    "line": 127,
                    "text": "<tr><td colspan=\"2\">7. تسلم شهادة التجنس الاردنية لمتلقي الخدمة بعد حفظ صورة.</td></tr>"
                  },
                  {
                    "line": 128,
                    "text": "<tr><td colspan=\"2\">8. تحويل المواطن الى مكتب الاحوال والجوازات لاصدار الوثائق الجديدة بالجنسية الاردنية</td></tr>"
                  },
                  {
                    "line": 129,
                    "text": "<tr><td>الزمن المستغرق لتقديم الخدمة</td><td>45 دقيقة</td></tr>"
                  },
                  {
                    "line": 130,
                    "text": "<tr><td>شركاء الخدمة</td><td>وزارة الداخلية</td></tr>"
                  },
                  {
                    "line": 131,
                    "text": "<tr><td>ملاحظات/موجودة ضمن الشروط</td><td>إذا وجدت واقعة طلاق سابقة بين الزوجين تحتسب المدة القانونية للحصول على الجنسية من تاريخ واقعة الزواج الجديدة ، وليس من تاريخ الزواج الاول"
                  },
                  {
                    "line": 132,
                    "text": ".</td></tr>"
                  },
                  {
                    "line": 133,
                    "text": "<tr><td>الرسوم</td><td>250 دينار</td></tr>"
                  },
                  {
                    "line": 134,
                    "text": "</table>"
                  },
                  {
                    "line": 135,
                    "text": "الخدمات"
                  },
                  {
                    "line": 136,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 137,
                    "text": "دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 138,
                    "text": "كيف تقيم محتوى الصفحة؟"
                  },
                  {
                    "line": 139,
                    "text": "مدونة السلوك الوظيفي <https://csb.gov.jo/web/index.php?option=com_k2&view=item&task=download&id=1565_581b94752373d50c8de76aa839504125&Itemid=406&lang=ar>"
                  },
                  {
                    "line": 140,
                    "text": "روابط مفيدة <https://www.cspd.gov.jo/Ar/Modules/UsefulLinks>"
                  },
                  {
                    "line": 141,
                    "text": "الاسئلة الاكثر تكرارا <https://www.cspd.gov.jo/AR/Modules/FAQ>"
                  },
                  {
                    "line": 142,
                    "text": "نتائج استطلاع الرأي <https://www.cspd.gov.jo/Ar/Modules/Poll>"
                  },
                  {
                    "line": 143,
                    "text": "منصة التوعية بالأمن السيبراني - Safe Online <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 144,
                    "text": "وسائل التواصل الاجتماعي"
                  },
                  {
                    "line": 145,
                    "text": "[image: facebook] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/facebook(1).png <https://www.facebook.com/CSPD.JO>"
                  },
                  {
                    "line": 146,
                    "text": "[image: twitter] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/twitter(1).png <https://twitter.com/Cspdgov_jordan>"
                  },
                  {
                    "line": 147,
                    "text": "[image: YouTube] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/youtube-logo-png-white-3-1.png <https://www.youtube.com/channel/UCvyv0rj4bvfxjFdcI-GN5Tg>"
                  },
                  {
                    "line": 148,
                    "text": "معلومات الاتصال <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 149,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 150,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/12>"
                  },
                  {
                    "line": 151,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 152,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/12>"
                  },
                  {
                    "line": 153,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 154,
                    "text": "معلومات الاتصال"
                  },
                  {
                    "line": 155,
                    "text": "الهاتف: +96265636666 <tel:+96265636666>"
                  },
                  {
                    "line": 156,
                    "text": "الفاكس: +96225636657 <tel:+96225636657>"
                  },
                  {
                    "line": 157,
                    "text": "الموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام."
                  },
                  {
                    "line": 158,
                    "text": "اوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون من شهر ايلول من الساعة (11:00 صباحاً- 7:00"
                  },
                  {
                    "line": 159,
                    "text": "مساءً)، ويكون الدوام شتاءً ابتداءً من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة"
                  },
                  {
                    "line": 160,
                    "text": "(10:00صباحاً - 2:00 بعد الظهر)"
                  },
                  {
                    "line": 161,
                    "text": "اقرأ المزيد [image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/read-more.png <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 162,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 163,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 164,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/12>"
                  },
                  {
                    "line": 165,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 166,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/12>"
                  },
                  {
                    "line": 167,
                    "text": "هذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366"
                  },
                  {
                    "line": 168,
                    "text": "يدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري"
                  },
                  {
                    "line": 169,
                    "text": "البرامج اللازمة للتصفح: برنامج ادوبي ريدر"
                  },
                  {
                    "line": 170,
                    "text": "عدد زوار الموقع: 11948766"
                  },
                  {
                    "line": 171,
                    "text": "اخر تعديل: 02/11/2026"
                  },
                  {
                    "line": 172,
                    "text": "للابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo"
                  },
                  {
                    "line": 173,
                    "text": "[image: تواصل بوابتك للتواصل مع الجهات الحكومية ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/tawasal-0.png <https://www.tawasal.gov.jo/>"
                  },
                  {
                    "line": 174,
                    "text": "[image: Save OnLine] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/safeonline.jpg <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 175,
                    "text": "[image: حكومتي بخدمتي ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner2-0.jpg <https://jordan.gov.jo>"
                  },
                  {
                    "line": 176,
                    "text": "[image: بخدمتكم لانه واجبنا] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner1-0-0.jpg <https://jordan.gov.jo/ar/custompages/onyourservice>"
                  },
                  {
                    "line": 177,
                    "text": "[image: الخطة الوطنية الشاملة لحقوق الانسان] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo51.jpg"
                  },
                  {
                    "line": 178,
                    "text": "<https://www.cspd.gov.jo/EBV4.0/Root_Storage/AR/الخطة_الوطنية_الشاملة_لحقوق_الإنسان_للأعوام_2016-2025.pdf>"
                  },
                  {
                    "line": 179,
                    "text": "[image: حق الحصول على المعلومة ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo3.png <https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/37>"
                  },
                  {
                    "line": 180,
                    "text": "[image: رسالة عمان ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo4.png <http://ammanmessage.com/?lang=ar>"
                  },
                  {
                    "line": 181,
                    "text": "[image: استثمر في الاردن] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/logo-0.png <https://invest.jo/home-page>"
                  },
                  {
                    "line": 182,
                    "text": "سياسة الخصوصية <https://www.cspd.gov.jo/AR/Pages/سياسة_الخصوصية> شروط الاستخدام <https://www.cspd.gov.jo/AR/Pages/شروط_الاستخدام> إخلاء المسؤولية"
                  },
                  {
                    "line": 183,
                    "text": "<https://www.cspd.gov.jo/AR/Pages/إخلاء_المسؤولية> حقوق النشر <https://www.cspd.gov.jo/AR/Pages/حقوق_النشر>"
                  },
                  {
                    "line": 184,
                    "text": "جميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات"
                  },
                  {
                    "line": 185,
                    "text": "تصميم وتطوير Echo Technology <http://echo.jo/>"
                  },
                  {
                    "line": 186,
                    "text": "[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png"
                  },
                  {
                    "line": 187,
                    "text": "Content is not available in English languange"
                  },
                  {
                    "line": 188,
                    "text": "Cancel <javascript:__doPostBack('ctl00$ctl00$btnCancel','')>"
                  },
                  {
                    "line": 189,
                    "text": "[image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/scroll-top.png"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Complete retained document; independent source review pending. Capture date is not an effective date.",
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
    "input_tokens": 35582,
    "output_tokens": 63,
    "total_tokens": 35645,
    "provider_total_tokens": 35645,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31319,
    "cache_write_input_tokens": 4262
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.512939260999701
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ الآن كامل محتوى الوثيقتين. سأبني الملفّين الآن."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_73WJ8vtevfn0z7kUTaulb3",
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
        "inputTokens": 4262,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31319,
    "cacheReadInputTokens": 31319,
    "cacheWriteInputTokenCount": 4262,
    "cacheWriteInputTokens": 4262,
    "inputTokens": 1,
    "outputTokens": 63,
    "serverToolUsage": {},
    "totalTokens": 35645
  },
  "metrics": {
    "latencyMs": 1618
  }
}
```

### Model text, verbatim

لديّ الآن كامل محتوى الوثيقتين. سأبني الملفّين الآن.
## API call 7

[Full submitted request](api_calls/007.request.json) · [Native provider response](api_calls/007.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "لديّ الآن كامل محتوى الوثيقتين. سأبني الملفّين الآن."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_73WJ8vtevfn0z7kUTaulb3",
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
          "toolUseId": "tooluse_73WJ8vtevfn0z7kUTaulb3",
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
  "number": 7,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 35682,
    "output_tokens": 4973,
    "total_tokens": 40655,
    "provider_total_tokens": 40655,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 35581,
    "cache_write_input_tokens": 100
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 45.16277568899977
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
              "request_id": "jo-nationality-compare-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": {\n      \"general\": {\n        \"article4_residence_years\": 15,\n        \"article12_residence_years\": 4,\n        \"application_fee_jod\": 100,\n        \"stamp_fils\": 500,\n        \"arab_expatriate_certificate_jod\": 3000,\n        \"foreign_certificate_jod\": 5000,\n        \"late_registration_penalty_jod\": 50\n      },\n      \"wives\": {\n        \"arab_marriage_years\": 3,\n        \"nonarab_marriage_years\": 5,\n        \"fee_jod\": 250,\n        \"service_minutes\": 45,\n        \"remarriage_resets_clock\": true\n      },\n      \"route_documents\": {\n        \"article4_arab\": [\n          \"موافقة معالي وزير الداخلية على السير بمعاملة التجنس\",\n          \"شهادة عدم محكومية\",\n          \"شهادة خلو من الأمراض\",\n          \"استدعاء من نسختين يتضمن التخلي عن الجنسية الأصلية\",\n          \"صورة شخصية\",\n          \"إثبات تسلسل الإقامة (15 سنة)\",\n          \"صورة عن جواز السفر\",\n          \"شهادة ميلاد الأولاد دون الثامنة عشرة\"\n        ],\n        \"article5_expatriate\": [\n          \"موافقة معالي وزير الداخلية على السير بمعاملة التجنس\",\n          \"شهادة عدم محكومية\",\n          \"شهادة خلو من الأمراض\",\n          \"استدعاء من نسختين يتضمن التخلي عن الجنسية الأصلية\",\n          \"صورة شخصية\",\n          \"صورة عن جواز السفر\",\n          \"شهادة ميلاد الأولاد دون الثامنة عشرة\"\n        ],\n        \"article12_foreign\": [\n          \"موافقة معالي وزير الداخلية على السير بمعاملة التجنس\",\n          \"شهادة عدم محكومية\",\n          \"شهادة خلو من الأمراض\",\n          \"استدعاء من نسختين يتضمن التخلي عن الجنسية الأصلية\",\n          \"صورة شخصية\",\n          \"إثبات تسلسل الإقامة (4 سنوات)\",\n          \"صورة عن جواز السفر\",\n          \"شهادة ميلاد الأولاد دون الثامنة عشرة\"\n        ],\n        \"wives_article8\": [\n          \"كتاب معالي وزير الداخلية يتضمن الموافقة على منح الجنسية (إلكتروني)\",\n          \"دفتر العائلة مضاف فيه الزوجة\",\n          \"جواز سفر الزوجة بالجنسية السابقة\",\n          \"شهادة الميلاد الأصلية\",\n          \"صورتان شخصيتان للزوجة\",\n          \"الهوية الفلسطينية/الإسرائيلية وبطاقات الجسور (لمن يحملها)\"\n        ]\n      },\n      \"approval_dependencies\": [\n        \"موافقة معالي وزير الداخلية مطلوبة قبل مراجعة مكتب الجنسية في جميع المسارات الأربعة\",\n        \"موافقة مجلس الوزراء على منح الجنسية مذكورة شريكاً في مسار الشهادة العامة (المادة 4/5/12)\",\n        \"الموافقات الأمنية مدرجة ضمن موافقة وزير الداخلية في مسار تجنس الزوجات\",\n        \"حلف اليمين أمام قاضي الصلح شرط إضافي في مسار الشهادة العامة\",\n        \"الإجراءات تبدأ بالمراجعة بعد استلام رسالة الموافقة وليس قبلها\"\n      ],\n      \"unknown_inputs\": {\n        \"nationality\": null,\n        \"marriage_date\": null,\n        \"remarriage_date\": null,\n        \"minister_approval\": null,\n        \"eligible_now\": null\n      }\n    }\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة مقارنة: شهادة الجنسية الأردنية العامة vs تجنس زوجة الأردني\\n\\n> المصادر: بطاقة خدمة [JO-CSPD-NATIONALITY] وبطاقة خدمة [JO-CSPD-WIVES]، دائرة الأحوال المدنية والجوازات، آخر تعديل 02/11/2026.\\n\\n---\\n\\n## 1. شروط استمرار الرابطة (مسار الزوجات)\\n\\n- **الرابطة الزوجية يجب أن تكون قائمة وقانونية** وقت تقديم الطلب وحتى صدور الموافقة؛ البطاقة تنصّ صراحةً: _\\\"أن تكون الرابطة الزوجية قائمة وقانونية\\\"_ [JO-CSPD-WIVES#p1:L110-L110].\\n- لا تُمنح الجنسية لمن انفصلت عن زوجها الأردني قبل استكمال الإجراءات.\\n- **حالة الطلاق السابق بين الزوجَين ذاتهما:** إذا سبق طلاقٌ بين الزوجين ثم أُعيد عقد الزواج، تُحتسب المدة القانونية **من تاريخ الزواج الجديد** لا الأول [JO-CSPD-WIVES#p1:L131-L132].\\n\\n---\\n\\n## 2. مدد الإقامة (المسار العام) — مستقلة تماماً عن مدد الزواج\\n\\n| المادة | الفئة | مدة الإقامة المطلوبة |\\n|--------|--------|----------------------|\\n| المادة 4 | العربي | **15 سنة** إقامة متسلسلة [JO-CSPD-NATIONALITY#p1:L116-L116] |\\n| المادة 5 | المغترب | غير محددة في البطاقة (لا يوجد رقم منشور) |\\n| المادة 12 | الأجنبي غير العربي | **4 سنوات** إقامة [JO-CSPD-NATIONALITY#p1:L116-L116] |\\n\\n## 3. مدد الزواج (مسار الزوجات) — مستقلة تماماً عن مدد الإقامة\\n\\n| جنسية الزوجة | مدة الزواج المطلوبة |\\n|--------------|---------------------|\\n| عربية | **3 سنوات** من تاريخ عقد الزواج [JO-CSPD-WIVES#p1:L111-L111] |\\n| غير عربية | **5 سنوات** من تاريخ عقد الزواج [JO-CSPD-WIVES#p1:L111-L111] |\\n\\n> **تنبيه صريح:** مدة الزواج (3 أو 5 سنوات) ليست إقامة، ومدة الإقامة (4 أو 15 سنة) ليست زواجاً. الخلط بينهما يفضي إلى تقدير خاطئ للأهلية.\\n\\n---\\n\\n## 4. الرسوم المشروطة\\n\\n### المسار العام (المادة 4 / 5 / 12)\\n\\n- **رسوم الطلب:** 100 دينار + طوابع واردات 500 فلس — مستحقة عند تقديم الملف [JO-CSPD-NATIONALITY#p1:L137-L137].\\n- **رسوم شهادة الجنسية للعربي والمغترب (م.4 + م.5):** 3000 دينار [JO-CSPD-NATIONALITY#p1:L138-L138].\\n- **رسوم شهادة التجنس للأجنبي (م.12):** 5000 دينار [JO-CSPD-NATIONALITY#p1:L139-L139].\\n- **غرامة التأخر في التسجيل بالسجل المدني:** 50 ديناراً، تُفرض فقط في حالة التأخر — وليست رسماً دائماً [JO-CSPD-NATIONALITY#p1:L138-L139].\\n\\n### مسار تجنس الزوجات (م.8)\\n\\n- **رسوم شاملة:** 250 دينار [JO-CSPD-WIVES#p1:L133-L133].\\n- لا تُذكر طوابع أو غرامات إضافية في هذا المسار.\\n\\n---\\n\\n## 5. تقديم الملف: ما قبل الموافقة وما بعدها\\n\\n### مرحلة تقديم الملف (قبل الموافقة)\\n\\n**المسار العام:**\\n- يحضر صاحب العلاقة **شخصياً** إلى مكتب الجنسية بالمركز الرئيسي [JO-CSPD-NATIONALITY#p1:L108-L110].\\n- يُقدَّم الطلب مرفقاً بالوثائق ليتم تنسيب المادة القانونية المنطبقة [JO-CSPD-NATIONALITY#p1:L109-L110].\\n- وثائق هذه المرحلة: شهادة عدم محكومية، شهادة خلو أمراض، استدعاء تخلٍّ عن الجنسية، صورة شخصية، إثبات تسلسل الإقامة، جواز سفر، وشهادات ميلاد الأطفال [JO-CSPD-NATIONALITY#p1:L111-L119].\\n\\n**مسار الزوجات:**\\n- يُتاح التقديم في **مركز الدائرة الرئيسي أو السفارات الأردنية والقنصليات بالخارج** [JO-CSPD-WIVES#p1:L108-L109].\\n- يُشترط الحضور الشخصي [JO-CSPD-WIVES#p1:L113-L113].\\n- وثائق الملف: دفتر عائلة، جواز الزوجة، شهادة الميلاد الأصلية، صورتان شخصيتان، والهوية الفلسطينية/الإسرائيلية/بطاقات الجسور إن وُجدت [JO-CSPD-WIVES#p1:L114-L119].\\n\\n### الموافقة المسبقة (شرط متقدم في كلا المسارين)\\n\\n- **موافقة معالي وزير الداخلية مطلوبة قبل الشروع في إجراءات الاستلام** في كلا المسارين [JO-CSPD-NATIONALITY#p1:L111-L111] [JO-CSPD-WIVES#p1:L112-L112].\\n- في المسار العام يُضاف: **موافقة مجلس الوزراء** [JO-CSPD-NATIONALITY#p1:L131-L131].\\n- الخطوة الأولى من إجراءات تقديم الخدمة في كلا المسارين هي: _\\\"مراجعة مكتب الجنسية بعد استلام رسالة بصدور موافقة معالي وزير الداخلية\\\"_ [JO-CSPD-NATIONALITY#p1:L121-L121] [JO-CSPD-WIVES#p1:L121-L121].\\n\\n---\\n\\n## 6. خطوات تسلّم الشهادة (مشتركة بين المسارين)\\n\\nبعد ورود رسالة الموافقة، تسير الخطوات بصورة **متطابقة** في كلا المسارين:\\n\\n1. مراجعة مكتب الجنسية [L121]\\n2. تدقيق البيانات وتصحيح الأخطاء وإجازة الطلب [L122]\\n3. مراجعة أمين الصندوق لاستيفاء الرسوم [L123]\\n4. إجازة المعاملة من أمين المكتب أو مساعده [L124]\\n5. تظهير الجنسية وتصحيح أي معلومات [L125]\\n6. تدقيق شهادة الجنسية بعد الطباعة [L126]\\n7. **تسلّم الشهادة** بعد حفظ صورة [L127]\\n8. تحويل المواطن إلى مكتب الأحوال والجوازات لإصدار الوثائق الجديدة [L128]\\n\\n[JO-CSPD-NATIONALITY#p1:L121-L128] و [JO-CSPD-WIVES#p1:L121-L128]\\n\\n---\\n\\n## 7. وثائق خاصة بكل مسار (غير المشتركة)\\n\\n| الوثيقة | المسار العام | مسار الزوجات |\\n|---------|-------------|---------------|\\n| كتاب إثبات تسلسل الإقامة | ✅ (م.4 و م.12) | ❌ لا يُطلب |\\n| دفتر العائلة مضاف فيه الزوجة | ❌ | ✅ |\\n| شهادة ميلاد الأولاد (دون 18) | ✅ | ❌ |\\n| شهادة خلو أمراض | ✅ | ❌ لا تُذكر |\\n| شهادة عدم محكومية | ✅ | ❌ لا تُذكر |\\n| الهوية الفلسطينية/الإسرائيلية/بطاقات الجسور | ❌ | ✅ (لمن يحملها) |\\n| حلف اليمين أمام قاضي الصلح | ✅ | ❌ |\\n\\n---\\n\\n## 8. الزمن المنشور للخدمة\\n\\n- **المسار العام:** يوم عمل رسمي [JO-CSPD-NATIONALITY#p1:L129-L129] (يُقصد زمن استلام الشهادة بعد توافر الموافقة، لا زمن الحصول على الموافقة ذاتها).\\n- **مسار الزوجات:** 45 دقيقة [JO-CSPD-WIVES#p1:L129-L129] (زمن تنفيذ الخدمة في مكتب الجنسية بعد توافر الموافقة).\\n\\n> **ملاحظة النطاق:** الزمن المنشور يخص مرحلة الاستلام بعد الموافقة فقط؛ زمن استصدار الموافقة من وزير الداخلية ومجلس الوزراء غير مدرج في البطاقتين.\\n\\n---\\n\\n## 9. مدخلات مجهولة (unknown_inputs)\\n\\nهذه المعطيات غير مُدرجة في البطاقتين وتلزم للحكم على أهلية أي مقدِّم بعينه:\\n\\n| المفتاح | المعنى |\\n|---------|--------|\\n| `nationality` | جنسية طالب التجنس (تحدد المسار والمدة والرسم) |\\n| `marriage_date` | تاريخ عقد الزواج (حساب اكتمال مدة الزواج) |\\n| `remarriage_date` | تاريخ الزواج الجديد إن سبق طلاق (يُعيد ضبط الساعة) |\\n| `minister_approval` | هل صدرت الموافقة الوزارية بالفعل |\\n| `eligible_now` | هل اكتملت جميع الشروط الزمنية وقت التقديم |\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_Eid3W6bArpJaGQj5yPqlej",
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
    "cacheReadInputTokenCount": 35581,
    "cacheReadInputTokens": 35581,
    "cacheWriteInputTokenCount": 100,
    "cacheWriteInputTokens": 100,
    "inputTokens": 1,
    "outputTokens": 4973,
    "serverToolUsage": {},
    "totalTokens": 40655
  },
  "metrics": {
    "latencyMs": 44123
  }
}
```

## API call 8

[Full submitted request](api_calls/008.request.json) · [Native provider response](api_calls/008.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
            "request_id": "jo-nationality-compare-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": {\n      \"general\": {\n        \"article4_residence_years\": 15,\n        \"article12_residence_years\": 4,\n        \"application_fee_jod\": 100,\n        \"stamp_fils\": 500,\n        \"arab_expatriate_certificate_jod\": 3000,\n        \"foreign_certificate_jod\": 5000,\n        \"late_registration_penalty_jod\": 50\n      },\n      \"wives\": {\n        \"arab_marriage_years\": 3,\n        \"nonarab_marriage_years\": 5,\n        \"fee_jod\": 250,\n        \"service_minutes\": 45,\n        \"remarriage_resets_clock\": true\n      },\n      \"route_documents\": {\n        \"article4_arab\": [\n          \"موافقة معالي وزير الداخلية على السير بمعاملة التجنس\",\n          \"شهادة عدم محكومية\",\n          \"شهادة خلو من الأمراض\",\n          \"استدعاء من نسختين يتضمن التخلي عن الجنسية الأصلية\",\n          \"صورة شخصية\",\n          \"إثبات تسلسل الإقامة (15 سنة)\",\n          \"صورة عن جواز السفر\",\n          \"شهادة ميلاد الأولاد دون الثامنة عشرة\"\n        ],\n        \"article5_expatriate\": [\n          \"موافقة معالي وزير الداخلية على السير بمعاملة التجنس\",\n          \"شهادة عدم محكومية\",\n          \"شهادة خلو من الأمراض\",\n          \"استدعاء من نسختين يتضمن التخلي عن الجنسية الأصلية\",\n          \"صورة شخصية\",\n          \"صورة عن جواز السفر\",\n          \"شهادة ميلاد الأولاد دون الثامنة عشرة\"\n        ],\n        \"article12_foreign\": [\n          \"موافقة معالي وزير الداخلية على السير بمعاملة التجنس\",\n          \"شهادة عدم محكومية\",\n          \"شهادة خلو من الأمراض\",\n          \"استدعاء من نسختين يتضمن التخلي عن الجنسية الأصلية\",\n          \"صورة شخصية\",\n          \"إثبات تسلسل الإقامة (4 سنوات)\",\n          \"صورة عن جواز السفر\",\n          \"شهادة ميلاد الأولاد دون الثامنة عشرة\"\n        ],\n        \"wives_article8\": [\n          \"كتاب معالي وزير الداخلية يتضمن الموافقة على منح الجنسية (إلكتروني)\",\n          \"دفتر العائلة مضاف فيه الزوجة\",\n          \"جواز سفر الزوجة بالجنسية السابقة\",\n          \"شهادة الميلاد الأصلية\",\n          \"صورتان شخصيتان للزوجة\",\n          \"الهوية الفلسطينية/الإسرائيلية وبطاقات الجسور (لمن يحملها)\"\n        ]\n      },\n      \"approval_dependencies\": [\n        \"موافقة معالي وزير الداخلية مطلوبة قبل مراجعة مكتب الجنسية في جميع المسارات الأربعة\",\n        \"موافقة مجلس الوزراء على منح الجنسية مذكورة شريكاً في مسار الشهادة العامة (المادة 4/5/12)\",\n        \"الموافقات الأمنية مدرجة ضمن موافقة وزير الداخلية في مسار تجنس الزوجات\",\n        \"حلف اليمين أمام قاضي الصلح شرط إضافي في مسار الشهادة العامة\",\n        \"الإجراءات تبدأ بالمراجعة بعد استلام رسالة الموافقة وليس قبلها\"\n      ],\n      \"unknown_inputs\": {\n        \"nationality\": null,\n        \"marriage_date\": null,\n        \"remarriage_date\": null,\n        \"minister_approval\": null,\n        \"eligible_now\": null\n      }\n    }\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة مقارنة: شهادة الجنسية الأردنية العامة vs تجنس زوجة الأردني\\n\\n> المصادر: بطاقة خدمة [JO-CSPD-NATIONALITY] وبطاقة خدمة [JO-CSPD-WIVES]، دائرة الأحوال المدنية والجوازات، آخر تعديل 02/11/2026.\\n\\n---\\n\\n## 1. شروط استمرار الرابطة (مسار الزوجات)\\n\\n- **الرابطة الزوجية يجب أن تكون قائمة وقانونية** وقت تقديم الطلب وحتى صدور الموافقة؛ البطاقة تنصّ صراحةً: _\\\"أن تكون الرابطة الزوجية قائمة وقانونية\\\"_ [JO-CSPD-WIVES#p1:L110-L110].\\n- لا تُمنح الجنسية لمن انفصلت عن زوجها الأردني قبل استكمال الإجراءات.\\n- **حالة الطلاق السابق بين الزوجَين ذاتهما:** إذا سبق طلاقٌ بين الزوجين ثم أُعيد عقد الزواج، تُحتسب المدة القانونية **من تاريخ الزواج الجديد** لا الأول [JO-CSPD-WIVES#p1:L131-L132].\\n\\n---\\n\\n## 2. مدد الإقامة (المسار العام) — مستقلة تماماً عن مدد الزواج\\n\\n| المادة | الفئة | مدة الإقامة المطلوبة |\\n|--------|--------|----------------------|\\n| المادة 4 | العربي | **15 سنة** إقامة متسلسلة [JO-CSPD-NATIONALITY#p1:L116-L116] |\\n| المادة 5 | المغترب | غير محددة في البطاقة (لا يوجد رقم منشور) |\\n| المادة 12 | الأجنبي غير العربي | **4 سنوات** إقامة [JO-CSPD-NATIONALITY#p1:L116-L116] |\\n\\n## 3. مدد الزواج (مسار الزوجات) — مستقلة تماماً عن مدد الإقامة\\n\\n| جنسية الزوجة | مدة الزواج المطلوبة |\\n|--------------|---------------------|\\n| عربية | **3 سنوات** من تاريخ عقد الزواج [JO-CSPD-WIVES#p1:L111-L111] |\\n| غير عربية | **5 سنوات** من تاريخ عقد الزواج [JO-CSPD-WIVES#p1:L111-L111] |\\n\\n> **تنبيه صريح:** مدة الزواج (3 أو 5 سنوات) ليست إقامة، ومدة الإقامة (4 أو 15 سنة) ليست زواجاً. الخلط بينهما يفضي إلى تقدير خاطئ للأهلية.\\n\\n---\\n\\n## 4. الرسوم المشروطة\\n\\n### المسار العام (المادة 4 / 5 / 12)\\n\\n- **رسوم الطلب:** 100 دينار + طوابع واردات 500 فلس — مستحقة عند تقديم الملف [JO-CSPD-NATIONALITY#p1:L137-L137].\\n- **رسوم شهادة الجنسية للعربي والمغترب (م.4 + م.5):** 3000 دينار [JO-CSPD-NATIONALITY#p1:L138-L138].\\n- **رسوم شهادة التجنس للأجنبي (م.12):** 5000 دينار [JO-CSPD-NATIONALITY#p1:L139-L139].\\n- **غرامة التأخر في التسجيل بالسجل المدني:** 50 ديناراً، تُفرض فقط في حالة التأخر — وليست رسماً دائماً [JO-CSPD-NATIONALITY#p1:L138-L139].\\n\\n### مسار تجنس الزوجات (م.8)\\n\\n- **رسوم شاملة:** 250 دينار [JO-CSPD-WIVES#p1:L133-L133].\\n- لا تُذكر طوابع أو غرامات إضافية في هذا المسار.\\n\\n---\\n\\n## 5. تقديم الملف: ما قبل الموافقة وما بعدها\\n\\n### مرحلة تقديم الملف (قبل الموافقة)\\n\\n**المسار العام:**\\n- يحضر صاحب العلاقة **شخصياً** إلى مكتب الجنسية بالمركز الرئيسي [JO-CSPD-NATIONALITY#p1:L108-L110].\\n- يُقدَّم الطلب مرفقاً بالوثائق ليتم تنسيب المادة القانونية المنطبقة [JO-CSPD-NATIONALITY#p1:L109-L110].\\n- وثائق هذه المرحلة: شهادة عدم محكومية، شهادة خلو أمراض، استدعاء تخلٍّ عن الجنسية، صورة شخصية، إثبات تسلسل الإقامة، جواز سفر، وشهادات ميلاد الأطفال [JO-CSPD-NATIONALITY#p1:L111-L119].\\n\\n**مسار الزوجات:**\\n- يُتاح التقديم في **مركز الدائرة الرئيسي أو السفارات الأردنية والقنصليات بالخارج** [JO-CSPD-WIVES#p1:L108-L109].\\n- يُشترط الحضور الشخصي [JO-CSPD-WIVES#p1:L113-L113].\\n- وثائق الملف: دفتر عائلة، جواز الزوجة، شهادة الميلاد الأصلية، صورتان شخصيتان، والهوية الفلسطينية/الإسرائيلية/بطاقات الجسور إن وُجدت [JO-CSPD-WIVES#p1:L114-L119].\\n\\n### الموافقة المسبقة (شرط متقدم في كلا المسارين)\\n\\n- **موافقة معالي وزير الداخلية مطلوبة قبل الشروع في إجراءات الاستلام** في كلا المسارين [JO-CSPD-NATIONALITY#p1:L111-L111] [JO-CSPD-WIVES#p1:L112-L112].\\n- في المسار العام يُضاف: **موافقة مجلس الوزراء** [JO-CSPD-NATIONALITY#p1:L131-L131].\\n- الخطوة الأولى من إجراءات تقديم الخدمة في كلا المسارين هي: _\\\"مراجعة مكتب الجنسية بعد استلام رسالة بصدور موافقة معالي وزير الداخلية\\\"_ [JO-CSPD-NATIONALITY#p1:L121-L121] [JO-CSPD-WIVES#p1:L121-L121].\\n\\n---\\n\\n## 6. خطوات تسلّم الشهادة (مشتركة بين المسارين)\\n\\nبعد ورود رسالة الموافقة، تسير الخطوات بصورة **متطابقة** في كلا المسارين:\\n\\n1. مراجعة مكتب الجنسية [L121]\\n2. تدقيق البيانات وتصحيح الأخطاء وإجازة الطلب [L122]\\n3. مراجعة أمين الصندوق لاستيفاء الرسوم [L123]\\n4. إجازة المعاملة من أمين المكتب أو مساعده [L124]\\n5. تظهير الجنسية وتصحيح أي معلومات [L125]\\n6. تدقيق شهادة الجنسية بعد الطباعة [L126]\\n7. **تسلّم الشهادة** بعد حفظ صورة [L127]\\n8. تحويل المواطن إلى مكتب الأحوال والجوازات لإصدار الوثائق الجديدة [L128]\\n\\n[JO-CSPD-NATIONALITY#p1:L121-L128] و [JO-CSPD-WIVES#p1:L121-L128]\\n\\n---\\n\\n## 7. وثائق خاصة بكل مسار (غير المشتركة)\\n\\n| الوثيقة | المسار العام | مسار الزوجات |\\n|---------|-------------|---------------|\\n| كتاب إثبات تسلسل الإقامة | ✅ (م.4 و م.12) | ❌ لا يُطلب |\\n| دفتر العائلة مضاف فيه الزوجة | ❌ | ✅ |\\n| شهادة ميلاد الأولاد (دون 18) | ✅ | ❌ |\\n| شهادة خلو أمراض | ✅ | ❌ لا تُذكر |\\n| شهادة عدم محكومية | ✅ | ❌ لا تُذكر |\\n| الهوية الفلسطينية/الإسرائيلية/بطاقات الجسور | ❌ | ✅ (لمن يحملها) |\\n| حلف اليمين أمام قاضي الصلح | ✅ | ❌ |\\n\\n---\\n\\n## 8. الزمن المنشور للخدمة\\n\\n- **المسار العام:** يوم عمل رسمي [JO-CSPD-NATIONALITY#p1:L129-L129] (يُقصد زمن استلام الشهادة بعد توافر الموافقة، لا زمن الحصول على الموافقة ذاتها).\\n- **مسار الزوجات:** 45 دقيقة [JO-CSPD-WIVES#p1:L129-L129] (زمن تنفيذ الخدمة في مكتب الجنسية بعد توافر الموافقة).\\n\\n> **ملاحظة النطاق:** الزمن المنشور يخص مرحلة الاستلام بعد الموافقة فقط؛ زمن استصدار الموافقة من وزير الداخلية ومجلس الوزراء غير مدرج في البطاقتين.\\n\\n---\\n\\n## 9. مدخلات مجهولة (unknown_inputs)\\n\\nهذه المعطيات غير مُدرجة في البطاقتين وتلزم للحكم على أهلية أي مقدِّم بعينه:\\n\\n| المفتاح | المعنى |\\n|---------|--------|\\n| `nationality` | جنسية طالب التجنس (تحدد المسار والمدة والرسم) |\\n| `marriage_date` | تاريخ عقد الزواج (حساب اكتمال مدة الزواج) |\\n| `remarriage_date` | تاريخ الزواج الجديد إن سبق طلاق (يُعيد ضبط الساعة) |\\n| `minister_approval` | هل صدرت الموافقة الوزارية بالفعل |\\n| `eligible_now` | هل اكتملت جميع الشروط الزمنية وقت التقديم |\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_Eid3W6bArpJaGQj5yPqlej",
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
          "toolUseId": "tooluse_Eid3W6bArpJaGQj5yPqlej",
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
  "number": 8,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 40749,
    "output_tokens": 5466,
    "total_tokens": 46215,
    "provider_total_tokens": 46215,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 35681,
    "cache_write_input_tokens": 5067
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 40.03405587899988
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "محتوى result.json يجب أن يكون نصّاً لا كائناً. سأُعيد الإرسال بصورة صحيحة:"
        },
        {
          "toolUse": {
            "input": {
              "request_id": "jo-nationality-compare-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"general\": {\n    \"article4_residence_years\": 15,\n    \"article12_residence_years\": 4,\n    \"application_fee_jod\": 100,\n    \"stamp_fils\": 500,\n    \"arab_expatriate_certificate_jod\": 3000,\n    \"foreign_certificate_jod\": 5000,\n    \"late_registration_penalty_jod\": 50\n  },\n  \"wives\": {\n    \"arab_marriage_years\": 3,\n    \"nonarab_marriage_years\": 5,\n    \"fee_jod\": 250,\n    \"service_minutes\": 45,\n    \"remarriage_resets_clock\": true\n  },\n  \"route_documents\": {\n    \"article4_arab\": [\n      \"موافقة معالي وزير الداخلية على السير بمعاملة التجنس\",\n      \"شهادة عدم محكومية\",\n      \"شهادة خلو من الأمراض\",\n      \"استدعاء من نسختين يتضمن التخلي عن الجنسية الأصلية\",\n      \"صورة شخصية\",\n      \"إثبات تسلسل الإقامة (15 سنة)\",\n      \"صورة عن جواز السفر\",\n      \"شهادة ميلاد الأولاد دون الثامنة عشرة\"\n    ],\n    \"article5_expatriate\": [\n      \"موافقة معالي وزير الداخلية على السير بمعاملة التجنس\",\n      \"شهادة عدم محكومية\",\n      \"شهادة خلو من الأمراض\",\n      \"استدعاء من نسختين يتضمن التخلي عن الجنسية الأصلية\",\n      \"صورة شخصية\",\n      \"صورة عن جواز السفر\",\n      \"شهادة ميلاد الأولاد دون الثامنة عشرة\"\n    ],\n    \"article12_foreign\": [\n      \"موافقة معالي وزير الداخلية على السير بمعاملة التجنس\",\n      \"شهادة عدم محكومية\",\n      \"شهادة خلو من الأمراض\",\n      \"استدعاء من نسختين يتضمن التخلي عن الجنسية الأصلية\",\n      \"صورة شخصية\",\n      \"إثبات تسلسل الإقامة (4 سنوات)\",\n      \"صورة عن جواز السفر\",\n      \"شهادة ميلاد الأولاد دون الثامنة عشرة\"\n    ],\n    \"wives_article8\": [\n      \"كتاب معالي وزير الداخلية يتضمن الموافقة على منح الجنسية (إلكتروني)\",\n      \"دفتر العائلة مضاف فيه الزوجة\",\n      \"جواز سفر الزوجة بالجنسية السابقة\",\n      \"شهادة الميلاد الأصلية\",\n      \"صورتان شخصيتان للزوجة\",\n      \"الهوية الفلسطينية/الإسرائيلية وبطاقات الجسور (لمن يحملها)\"\n    ]\n  },\n  \"approval_dependencies\": [\n    \"موافقة معالي وزير الداخلية مطلوبة قبل مراجعة مكتب الجنسية في جميع المسارات الأربعة\",\n    \"موافقة مجلس الوزراء على منح الجنسية مذكورة شريكاً في مسار الشهادة العامة (المادة 4/5/12)\",\n    \"الموافقات الأمنية مدرجة ضمن موافقة وزير الداخلية في مسار تجنس الزوجات\",\n    \"حلف اليمين أمام قاضي الصلح شرط إضافي في مسار الشهادة العامة\",\n    \"الإجراءات تبدأ بالمراجعة بعد استلام رسالة الموافقة وليس قبلها\"\n  ],\n  \"unknown_inputs\": {\n    \"nationality\": null,\n    \"marriage_date\": null,\n    \"remarriage_date\": null,\n    \"minister_approval\": null,\n    \"eligible_now\": null\n  }\n}"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة مقارنة: شهادة الجنسية الأردنية العامة vs تجنس زوجة الأردني\n\n> المصادر: بطاقة خدمة [JO-CSPD-NATIONALITY] وبطاقة خدمة [JO-CSPD-WIVES]،\n> دائرة الأحوال المدنية والجوازات، آخر تعديل 02/11/2026.\n\n---\n\n## 1. شروط استمرار الرابطة الزوجية (مسار الزوجات)\n\n- يُشترط أن تكون **الرابطة الزوجية قائمة وقانونية** وقت تقديم الطلب وحتى صدور الموافقة:\n  _\"أن تكون الرابطة الزوجية قائمة وقانونية\"_ [JO-CSPD-WIVES#p1:L110-L110].\n- لا تُمنح الجنسية لمن انفصلت عن زوجها الأردني قبل استكمال الإجراءات.\n- **حالة الطلاق السابق بين الزوجَين ذاتهما:** إذا سبق طلاقٌ بين الزوجين ثم أُعيد عقد الزواج،\n  تُحتسب المدة القانونية من **تاريخ الزواج الجديد** لا الأول.\n  المصدر: _\"إذا وجدت واقعة طلاق سابقة بين الزوجين تحتسب المدة القانونية للحصول على الجنسية\n  من تاريخ واقعة الزواج الجديدة، وليس من تاريخ الزواج الاول\"_\n  [JO-CSPD-WIVES#p1:L131-L132].\n\n---\n\n## 2. مدد الإقامة (المسار العام) — مستقلة تماماً عن مدد الزواج\n\n| المادة | الفئة | مدة الإقامة المطلوبة |\n|--------|--------|----------------------|\n| المادة 4 | العربي | **15 سنة** إقامة متسلسلة [JO-CSPD-NATIONALITY#p1:L116-L116] |\n| المادة 5 | المغترب | غير محددة في البطاقة (رقم غير منشور) |\n| المادة 12 | الأجنبي غير العربي | **4 سنوات** إقامة [JO-CSPD-NATIONALITY#p1:L116-L116] |\n\n---\n\n## 3. مدد الزواج (مسار الزوجات) — مستقلة تماماً عن مدد الإقامة\n\n| جنسية الزوجة | مدة الزواج المطلوبة |\n|--------------|---------------------|\n| عربية | **3 سنوات** من تاريخ عقد الزواج [JO-CSPD-WIVES#p1:L111-L111] |\n| غير عربية | **5 سنوات** من تاريخ عقد الزواج [JO-CSPD-WIVES#p1:L111-L111] |\n\n> **تنبيه:** مدة الزواج (3 أو 5 سنوات) ليست إقامة،\n> ومدة الإقامة (4 أو 15 سنة) ليست زواجاً. الخلط بينهما يُفضي إلى تقدير خاطئ للأهلية.\n\n---\n\n## 4. الرسوم المشروطة\n\n### المسار العام (المادة 4 / 5 / 12)\n\n| البند | القيمة | الشرط |\n|-------|--------|-------|\n| رسوم طلب التجنيس | 100 دينار | مستحقة عند تقديم الملف [JO-CSPD-NATIONALITY#p1:L137-L137] |\n| طوابع الواردات | 500 فلس | مرفقة برسوم الطلب [JO-CSPD-NATIONALITY#p1:L137-L137] |\n| رسوم الشهادة — عربي / مغترب | 3000 دينار | عند استلام الشهادة [JO-CSPD-NATIONALITY#p1:L138-L138] |\n| رسوم الشهادة — أجنبي م.12 | 5000 دينار | عند استلام الشهادة [JO-CSPD-NATIONALITY#p1:L139-L139] |\n| غرامة تأخر التسجيل المدني | 50 ديناراً | **مشروطة** بالتأخر فقط، ليست رسماً دائماً [JO-CSPD-NATIONALITY#p1:L138-L139] |\n\n### مسار تجنس الزوجات (م.8)\n\n| البند | القيمة |\n|-------|--------|\n| رسوم شاملة | **250 دينار** [JO-CSPD-WIVES#p1:L133-L133] |\n\nلا تُذكر طوابع واردات ولا غرامات تأخر في مسار الزوجات.\n\n---\n\n## 5. تقديم الملف: ما قبل الموافقة وما بعدها\n\n### 5-أ. مرحلة تقديم الملف (قبل الموافقة)\n\n**المسار العام:**\n- الحضور الشخصي إلى مركز الدائرة الرئيسي / الإدارة القانونية / مكتب الجنسية [JO-CSPD-NATIONALITY#p1:L108-L108].\n- يُقدَّم الطلب مرفقاً بالوثائق لتنسيب المادة القانونية المنطبقة\n  (المادة 4 أو 5 أو 12) [JO-CSPD-NATIONALITY#p1:L109-L110].\n\n**مسار الزوجات:**\n- التقديم في مركز الدائرة الرئيسي **أو** السفارات الأردنية والقنصليات بالخارج [JO-CSPD-WIVES#p1:L108-L109].\n- يُشترط الحضور الشخصي [JO-CSPD-WIVES#p1:L113-L113].\n\n### 5-ب. الموافقة المسبقة (شرط سابق للاستلام في كلا المسارين)\n\n- **موافقة وزير الداخلية** مطلوبة في كلا المسارين قبل الشروع في إجراءات الاستلام:\n  [JO-CSPD-NATIONALITY#p1:L111-L111] و [JO-CSPD-WIVES#p1:L112-L112].\n- في المسار العام يُضاف: **موافقة مجلس الوزراء** [JO-CSPD-NATIONALITY#p1:L131-L131].\n- في مسار الزوجات تشمل الموافقة الوزارية **الموافقات الأمنية** ضمنياً [JO-CSPD-WIVES#p1:L112-L112].\n- الخطوة الأولى من الإجراءات في كلا المسارين:\n  _\"مراجعة مكتب الجنسية بعد استلام رسالة بصدور موافقة معالي وزير الداخلية\"_\n  [JO-CSPD-NATIONALITY#p1:L121-L121] [JO-CSPD-WIVES#p1:L121-L121].\n\n---\n\n## 6. خطوات تسلّم الشهادة (متطابقة في كلا المسارين)\n\nبعد ورود رسالة الموافقة:\n\n1. مراجعة مكتب الجنسية [JO-CSPD-NATIONALITY#p1:L121-L121]\n2. تدقيق البيانات وتصحيح الأخطاء وإجازة الطلب [JO-CSPD-NATIONALITY#p1:L122-L122]\n3. مراجعة أمين الصندوق لاستيفاء الرسوم [JO-CSPD-NATIONALITY#p1:L123-L123]\n4. إجازة المعاملة من أمين المكتب أو مساعده [JO-CSPD-NATIONALITY#p1:L124-L124]\n5. تظهير الجنسية وتصحيح المعلومات [JO-CSPD-NATIONALITY#p1:L125-L125]\n6. تدقيق الشهادة بعد الطباعة [JO-CSPD-NATIONALITY#p1:L126-L126]\n7. **تسلّم شهادة التجنس الأردنية** بعد حفظ صورة [JO-CSPD-NATIONALITY#p1:L127-L127]\n8. التحويل إلى مكتب الأحوال والجوازات لإصدار الوثائق الجديدة [JO-CSPD-NATIONALITY#p1:L128-L128]\n\n*(الخطوات 1-8 متطابقة نصاً في [JO-CSPD-WIVES#p1:L121-L128])*\n\n---\n\n## 7. وثائق خاصة بكل مسار (غير المشتركة)\n\n| الوثيقة | المسار العام (م.4/5/12) | مسار الزوجات (م.8) |\n|---------|------------------------|---------------------|\n| إثبات تسلسل الإقامة | ✅ (م.4: 15 سنة / م.12: 4 سنوات) [JO-CSPD-NATIONALITY#p1:L116-L116] | ❌ |\n| دفتر العائلة مضاف فيه الزوجة | ❌ | ✅ [JO-CSPD-WIVES#p1:L115-L115] |\n| شهادة ميلاد الأولاد (دون 18) | ✅ [JO-CSPD-NATIONALITY#p1:L118-L118] | ❌ |\n| شهادة خلو من الأمراض | ✅ [JO-CSPD-NATIONALITY#p1:L113-L113] | ❌ لا تُذكر |\n| شهادة عدم محكومية | ✅ [JO-CSPD-NATIONALITY#p1:L112-L112] | ❌ لا تُذكر |\n| الهوية الفلسطينية/الإسرائيلية/بطاقات الجسور | ❌ | ✅ لمن يحملها [JO-CSPD-WIVES#p1:L119-L119] |\n| حلف اليمين أمام قاضي الصلح | ✅ [JO-CSPD-NATIONALITY#p1:L135-L135] | ❌ |\n| موافقة وزير الداخلية (كتاب إلكتروني) | ✅ [JO-CSPD-NATIONALITY#p1:L111-L111] | ✅ [JO-CSPD-WIVES#p1:L114-L114] |\n| موافقة مجلس الوزراء | ✅ [JO-CSPD-NATIONALITY#p1:L131-L131] | ❌ |\n\n---\n\n## 8. الزمن المنشور للخدمة\n\n- **المسار العام:** يوم عمل رسمي [JO-CSPD-NATIONALITY#p1:L129-L129].\n- **مسار الزوجات:** 45 دقيقة [JO-CSPD-WIVES#p1:L129-L129].\n\n> **نطاق الزمن المنشور:** يشمل مرحلة الاستلام في مكتب الجنسية **بعد توافر الموافقة** فقط.\n> زمن استصدار الموافقة من وزير الداخلية ومجلس الوزراء غير مُدرج في البطاقتين.\n\n---\n\n## 9. مدخلات مجهولة (unknown_inputs)\n\n| المفتاح | ما يُحدده |\n|---------|----------|\n| `nationality` | جنسية الطالب — تحدد المسار والمدة والرسم |\n| `marriage_date` | تاريخ عقد الزواج — لحساب اكتمال المدة |\n| `remarriage_date` | تاريخ الزواج الجديد إن سبق طلاق — يُعيد ضبط الساعة |\n| `minister_approval` | هل صدرت الموافقة الوزارية بالفعل |\n| `eligible_now` | هل اكتملت جميع الشروط الزمنية وقت التقديم |\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_g4U7zUiImZFEBPnAJvVYPw",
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
        "inputTokens": 5067,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 35681,
    "cacheReadInputTokens": 35681,
    "cacheWriteInputTokenCount": 5067,
    "cacheWriteInputTokens": 5067,
    "inputTokens": 1,
    "outputTokens": 5466,
    "serverToolUsage": {},
    "totalTokens": 46215
  },
  "metrics": {
    "latencyMs": 39254
  }
}
```

### Model text, verbatim

محتوى result.json يجب أن يكون نصّاً لا كائناً. سأُعيد الإرسال بصورة صحيحة:
## API call 9

[Full submitted request](api_calls/009.request.json) · [Native provider response](api_calls/009.response.json)

### Request configuration

```json
{
  "inferenceConfig": {
    "maxTokens": 16384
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
        "text": "محتوى result.json يجب أن يكون نصّاً لا كائناً. سأُعيد الإرسال بصورة صحيحة:"
      },
      {
        "toolUse": {
          "input": {
            "request_id": "jo-nationality-compare-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"general\": {\n    \"article4_residence_years\": 15,\n    \"article12_residence_years\": 4,\n    \"application_fee_jod\": 100,\n    \"stamp_fils\": 500,\n    \"arab_expatriate_certificate_jod\": 3000,\n    \"foreign_certificate_jod\": 5000,\n    \"late_registration_penalty_jod\": 50\n  },\n  \"wives\": {\n    \"arab_marriage_years\": 3,\n    \"nonarab_marriage_years\": 5,\n    \"fee_jod\": 250,\n    \"service_minutes\": 45,\n    \"remarriage_resets_clock\": true\n  },\n  \"route_documents\": {\n    \"article4_arab\": [\n      \"موافقة معالي وزير الداخلية على السير بمعاملة التجنس\",\n      \"شهادة عدم محكومية\",\n      \"شهادة خلو من الأمراض\",\n      \"استدعاء من نسختين يتضمن التخلي عن الجنسية الأصلية\",\n      \"صورة شخصية\",\n      \"إثبات تسلسل الإقامة (15 سنة)\",\n      \"صورة عن جواز السفر\",\n      \"شهادة ميلاد الأولاد دون الثامنة عشرة\"\n    ],\n    \"article5_expatriate\": [\n      \"موافقة معالي وزير الداخلية على السير بمعاملة التجنس\",\n      \"شهادة عدم محكومية\",\n      \"شهادة خلو من الأمراض\",\n      \"استدعاء من نسختين يتضمن التخلي عن الجنسية الأصلية\",\n      \"صورة شخصية\",\n      \"صورة عن جواز السفر\",\n      \"شهادة ميلاد الأولاد دون الثامنة عشرة\"\n    ],\n    \"article12_foreign\": [\n      \"موافقة معالي وزير الداخلية على السير بمعاملة التجنس\",\n      \"شهادة عدم محكومية\",\n      \"شهادة خلو من الأمراض\",\n      \"استدعاء من نسختين يتضمن التخلي عن الجنسية الأصلية\",\n      \"صورة شخصية\",\n      \"إثبات تسلسل الإقامة (4 سنوات)\",\n      \"صورة عن جواز السفر\",\n      \"شهادة ميلاد الأولاد دون الثامنة عشرة\"\n    ],\n    \"wives_article8\": [\n      \"كتاب معالي وزير الداخلية يتضمن الموافقة على منح الجنسية (إلكتروني)\",\n      \"دفتر العائلة مضاف فيه الزوجة\",\n      \"جواز سفر الزوجة بالجنسية السابقة\",\n      \"شهادة الميلاد الأصلية\",\n      \"صورتان شخصيتان للزوجة\",\n      \"الهوية الفلسطينية/الإسرائيلية وبطاقات الجسور (لمن يحملها)\"\n    ]\n  },\n  \"approval_dependencies\": [\n    \"موافقة معالي وزير الداخلية مطلوبة قبل مراجعة مكتب الجنسية في جميع المسارات الأربعة\",\n    \"موافقة مجلس الوزراء على منح الجنسية مذكورة شريكاً في مسار الشهادة العامة (المادة 4/5/12)\",\n    \"الموافقات الأمنية مدرجة ضمن موافقة وزير الداخلية في مسار تجنس الزوجات\",\n    \"حلف اليمين أمام قاضي الصلح شرط إضافي في مسار الشهادة العامة\",\n    \"الإجراءات تبدأ بالمراجعة بعد استلام رسالة الموافقة وليس قبلها\"\n  ],\n  \"unknown_inputs\": {\n    \"nationality\": null,\n    \"marriage_date\": null,\n    \"remarriage_date\": null,\n    \"minister_approval\": null,\n    \"eligible_now\": null\n  }\n}"
              },
              {
                "name": "review.md",
                "content": "# مراجعة مقارنة: شهادة الجنسية الأردنية العامة vs تجنس زوجة الأردني\n\n> المصادر: بطاقة خدمة [JO-CSPD-NATIONALITY] وبطاقة خدمة [JO-CSPD-WIVES]،\n> دائرة الأحوال المدنية والجوازات، آخر تعديل 02/11/2026.\n\n---\n\n## 1. شروط استمرار الرابطة الزوجية (مسار الزوجات)\n\n- يُشترط أن تكون **الرابطة الزوجية قائمة وقانونية** وقت تقديم الطلب وحتى صدور الموافقة:\n  _\"أن تكون الرابطة الزوجية قائمة وقانونية\"_ [JO-CSPD-WIVES#p1:L110-L110].\n- لا تُمنح الجنسية لمن انفصلت عن زوجها الأردني قبل استكمال الإجراءات.\n- **حالة الطلاق السابق بين الزوجَين ذاتهما:** إذا سبق طلاقٌ بين الزوجين ثم أُعيد عقد الزواج،\n  تُحتسب المدة القانونية من **تاريخ الزواج الجديد** لا الأول.\n  المصدر: _\"إذا وجدت واقعة طلاق سابقة بين الزوجين تحتسب المدة القانونية للحصول على الجنسية\n  من تاريخ واقعة الزواج الجديدة، وليس من تاريخ الزواج الاول\"_\n  [JO-CSPD-WIVES#p1:L131-L132].\n\n---\n\n## 2. مدد الإقامة (المسار العام) — مستقلة تماماً عن مدد الزواج\n\n| المادة | الفئة | مدة الإقامة المطلوبة |\n|--------|--------|----------------------|\n| المادة 4 | العربي | **15 سنة** إقامة متسلسلة [JO-CSPD-NATIONALITY#p1:L116-L116] |\n| المادة 5 | المغترب | غير محددة في البطاقة (رقم غير منشور) |\n| المادة 12 | الأجنبي غير العربي | **4 سنوات** إقامة [JO-CSPD-NATIONALITY#p1:L116-L116] |\n\n---\n\n## 3. مدد الزواج (مسار الزوجات) — مستقلة تماماً عن مدد الإقامة\n\n| جنسية الزوجة | مدة الزواج المطلوبة |\n|--------------|---------------------|\n| عربية | **3 سنوات** من تاريخ عقد الزواج [JO-CSPD-WIVES#p1:L111-L111] |\n| غير عربية | **5 سنوات** من تاريخ عقد الزواج [JO-CSPD-WIVES#p1:L111-L111] |\n\n> **تنبيه:** مدة الزواج (3 أو 5 سنوات) ليست إقامة،\n> ومدة الإقامة (4 أو 15 سنة) ليست زواجاً. الخلط بينهما يُفضي إلى تقدير خاطئ للأهلية.\n\n---\n\n## 4. الرسوم المشروطة\n\n### المسار العام (المادة 4 / 5 / 12)\n\n| البند | القيمة | الشرط |\n|-------|--------|-------|\n| رسوم طلب التجنيس | 100 دينار | مستحقة عند تقديم الملف [JO-CSPD-NATIONALITY#p1:L137-L137] |\n| طوابع الواردات | 500 فلس | مرفقة برسوم الطلب [JO-CSPD-NATIONALITY#p1:L137-L137] |\n| رسوم الشهادة — عربي / مغترب | 3000 دينار | عند استلام الشهادة [JO-CSPD-NATIONALITY#p1:L138-L138] |\n| رسوم الشهادة — أجنبي م.12 | 5000 دينار | عند استلام الشهادة [JO-CSPD-NATIONALITY#p1:L139-L139] |\n| غرامة تأخر التسجيل المدني | 50 ديناراً | **مشروطة** بالتأخر فقط، ليست رسماً دائماً [JO-CSPD-NATIONALITY#p1:L138-L139] |\n\n### مسار تجنس الزوجات (م.8)\n\n| البند | القيمة |\n|-------|--------|\n| رسوم شاملة | **250 دينار** [JO-CSPD-WIVES#p1:L133-L133] |\n\nلا تُذكر طوابع واردات ولا غرامات تأخر في مسار الزوجات.\n\n---\n\n## 5. تقديم الملف: ما قبل الموافقة وما بعدها\n\n### 5-أ. مرحلة تقديم الملف (قبل الموافقة)\n\n**المسار العام:**\n- الحضور الشخصي إلى مركز الدائرة الرئيسي / الإدارة القانونية / مكتب الجنسية [JO-CSPD-NATIONALITY#p1:L108-L108].\n- يُقدَّم الطلب مرفقاً بالوثائق لتنسيب المادة القانونية المنطبقة\n  (المادة 4 أو 5 أو 12) [JO-CSPD-NATIONALITY#p1:L109-L110].\n\n**مسار الزوجات:**\n- التقديم في مركز الدائرة الرئيسي **أو** السفارات الأردنية والقنصليات بالخارج [JO-CSPD-WIVES#p1:L108-L109].\n- يُشترط الحضور الشخصي [JO-CSPD-WIVES#p1:L113-L113].\n\n### 5-ب. الموافقة المسبقة (شرط سابق للاستلام في كلا المسارين)\n\n- **موافقة وزير الداخلية** مطلوبة في كلا المسارين قبل الشروع في إجراءات الاستلام:\n  [JO-CSPD-NATIONALITY#p1:L111-L111] و [JO-CSPD-WIVES#p1:L112-L112].\n- في المسار العام يُضاف: **موافقة مجلس الوزراء** [JO-CSPD-NATIONALITY#p1:L131-L131].\n- في مسار الزوجات تشمل الموافقة الوزارية **الموافقات الأمنية** ضمنياً [JO-CSPD-WIVES#p1:L112-L112].\n- الخطوة الأولى من الإجراءات في كلا المسارين:\n  _\"مراجعة مكتب الجنسية بعد استلام رسالة بصدور موافقة معالي وزير الداخلية\"_\n  [JO-CSPD-NATIONALITY#p1:L121-L121] [JO-CSPD-WIVES#p1:L121-L121].\n\n---\n\n## 6. خطوات تسلّم الشهادة (متطابقة في كلا المسارين)\n\nبعد ورود رسالة الموافقة:\n\n1. مراجعة مكتب الجنسية [JO-CSPD-NATIONALITY#p1:L121-L121]\n2. تدقيق البيانات وتصحيح الأخطاء وإجازة الطلب [JO-CSPD-NATIONALITY#p1:L122-L122]\n3. مراجعة أمين الصندوق لاستيفاء الرسوم [JO-CSPD-NATIONALITY#p1:L123-L123]\n4. إجازة المعاملة من أمين المكتب أو مساعده [JO-CSPD-NATIONALITY#p1:L124-L124]\n5. تظهير الجنسية وتصحيح المعلومات [JO-CSPD-NATIONALITY#p1:L125-L125]\n6. تدقيق الشهادة بعد الطباعة [JO-CSPD-NATIONALITY#p1:L126-L126]\n7. **تسلّم شهادة التجنس الأردنية** بعد حفظ صورة [JO-CSPD-NATIONALITY#p1:L127-L127]\n8. التحويل إلى مكتب الأحوال والجوازات لإصدار الوثائق الجديدة [JO-CSPD-NATIONALITY#p1:L128-L128]\n\n*(الخطوات 1-8 متطابقة نصاً في [JO-CSPD-WIVES#p1:L121-L128])*\n\n---\n\n## 7. وثائق خاصة بكل مسار (غير المشتركة)\n\n| الوثيقة | المسار العام (م.4/5/12) | مسار الزوجات (م.8) |\n|---------|------------------------|---------------------|\n| إثبات تسلسل الإقامة | ✅ (م.4: 15 سنة / م.12: 4 سنوات) [JO-CSPD-NATIONALITY#p1:L116-L116] | ❌ |\n| دفتر العائلة مضاف فيه الزوجة | ❌ | ✅ [JO-CSPD-WIVES#p1:L115-L115] |\n| شهادة ميلاد الأولاد (دون 18) | ✅ [JO-CSPD-NATIONALITY#p1:L118-L118] | ❌ |\n| شهادة خلو من الأمراض | ✅ [JO-CSPD-NATIONALITY#p1:L113-L113] | ❌ لا تُذكر |\n| شهادة عدم محكومية | ✅ [JO-CSPD-NATIONALITY#p1:L112-L112] | ❌ لا تُذكر |\n| الهوية الفلسطينية/الإسرائيلية/بطاقات الجسور | ❌ | ✅ لمن يحملها [JO-CSPD-WIVES#p1:L119-L119] |\n| حلف اليمين أمام قاضي الصلح | ✅ [JO-CSPD-NATIONALITY#p1:L135-L135] | ❌ |\n| موافقة وزير الداخلية (كتاب إلكتروني) | ✅ [JO-CSPD-NATIONALITY#p1:L111-L111] | ✅ [JO-CSPD-WIVES#p1:L114-L114] |\n| موافقة مجلس الوزراء | ✅ [JO-CSPD-NATIONALITY#p1:L131-L131] | ❌ |\n\n---\n\n## 8. الزمن المنشور للخدمة\n\n- **المسار العام:** يوم عمل رسمي [JO-CSPD-NATIONALITY#p1:L129-L129].\n- **مسار الزوجات:** 45 دقيقة [JO-CSPD-WIVES#p1:L129-L129].\n\n> **نطاق الزمن المنشور:** يشمل مرحلة الاستلام في مكتب الجنسية **بعد توافر الموافقة** فقط.\n> زمن استصدار الموافقة من وزير الداخلية ومجلس الوزراء غير مُدرج في البطاقتين.\n\n---\n\n## 9. مدخلات مجهولة (unknown_inputs)\n\n| المفتاح | ما يُحدده |\n|---------|----------|\n| `nationality` | جنسية الطالب — تحدد المسار والمدة والرسم |\n| `marriage_date` | تاريخ عقد الزواج — لحساب اكتمال المدة |\n| `remarriage_date` | تاريخ الزواج الجديد إن سبق طلاق — يُعيد ضبط الساعة |\n| `minister_approval` | هل صدرت الموافقة الوزارية بالفعل |\n| `eligible_now` | هل اكتملت جميع الشروط الزمنية وقت التقديم |\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_g4U7zUiImZFEBPnAJvVYPw",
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
          "toolUseId": "tooluse_g4U7zUiImZFEBPnAJvVYPw",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "55742db5d3d2b884ad5d47410c8de2662f3db16865dc27e3a1d737eec98761eb",
                    "bytes": 3413
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "1e0eaf72758fae97ef02d6695e0354d789a4becc99fb5f3e380cd72ef2977974",
                    "bytes": 8882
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
  "number": 9,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 59599,
    "output_tokens": 1653,
    "total_tokens": 61252,
    "provider_total_tokens": 61252,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 40748,
    "cache_write_input_tokens": 18850
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 17.671028384999772
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحفظ مؤكد. إليك النتائج الكاملة:\n\n---\n\n## ✅ تأكيد الحفظ\n\n| الملف | المسار المحلي | الحجم | SHA-256 (أول 12 حرفاً) |\n|-------|--------------|-------|------------------------|\n| `result.json` | `bundle/revision-1/result.json` | 3,413 بايت | `55742db5d3d2…` |\n| `review.md` | `bundle/revision-1/review.md` | 8,882 بايت | `1e0eaf727584…` |\n\n---\n\n## ملخص ما كشفته الوثيقتان مع الأسانيد\n\n---\n\n### 1 · قيم `general` (المسار العام)\n\n| المفتاح | القيمة | المصدر |\n|---------|--------|--------|\n| `article4_residence_years` | **15** سنة إقامة | [JO-CSPD-NATIONALITY#p1:L116-L116] |\n| `article12_residence_years` | **4** سنوات إقامة | [JO-CSPD-NATIONALITY#p1:L116-L116] |\n| `application_fee_jod` | **100** دينار رسوم طلب | [JO-CSPD-NATIONALITY#p1:L137-L137] |\n| `stamp_fils` | **500** فلس طوابع واردات | [JO-CSPD-NATIONALITY#p1:L137-L137] |\n| `arab_expatriate_certificate_jod` | **3000** دينار شهادة م.4/م.5 | [JO-CSPD-NATIONALITY#p1:L138-L138] |\n| `foreign_certificate_jod` | **5000** دينار شهادة م.12 | [JO-CSPD-NATIONALITY#p1:L139-L139] |\n| `late_registration_penalty_jod` | **50** دينار غرامة (مشروطة بالتأخر) | [JO-CSPD-NATIONALITY#p1:L138-L139] |\n\n> **مدة المادة 5 (المغترب)** غير منشورة رقمياً في البطاقة؛ ذُكر المسار فقط دون رقم سنوات. [JO-CSPD-NATIONALITY#p1:L109-L110]\n\n---\n\n### 2 · قيم `wives` (مسار زوجة الأردني)\n\n| المفتاح | القيمة | المصدر |\n|---------|--------|--------|\n| `arab_marriage_years` | **3** سنوات من عقد الزواج | [JO-CSPD-WIVES#p1:L111-L111] |\n| `nonarab_marriage_years` | **5** سنوات من عقد الزواج | [JO-CSPD-WIVES#p1:L111-L111] |\n| `fee_jod` | **250** دينار شاملة | [JO-CSPD-WIVES#p1:L133-L133] |\n| `service_minutes` | **45** دقيقة | [JO-CSPD-WIVES#p1:L129-L129] |\n| `remarriage_resets_clock` | **true** — تُحسب المدة من الزواج الجديد | [JO-CSPD-WIVES#p1:L131-L132] |\n\n---\n\n### 3 · الفصل الجوهري: مدة إقامة ≠ مدة زواج\n\n- **المسار العام** يقيس **إقامة** (سنوات التواجد المتسلسل في الأردن) ← 15 أو 4 سنوات.\n- **مسار الزوجات** يقيس **مدة الزواج** (منذ تاريخ عقد العقد) ← 3 أو 5 سنوات.\n- الوثيقتان لا تشترطان لمسار الزوجات أي إقامة محددة، ولا تشترطان لمسار الشهادة العامة أي رابطة زوجية.\n\n---\n\n### 4 · الموافقة المسبقة تسبق الاستلام في كلا المسارين\n\n**كلا المسارين** تبدآن إجراءات الخدمة بالجملة ذاتها:\n> *\"مراجعة مكتب الجنسية بعد استلام رسالة بصدور موافقة معالي وزير الداخلية\"*\n> [JO-CSPD-NATIONALITY#p1:L121-L121] — [JO-CSPD-WIVES#p1:L121-L121]\n\nالفارق أن المسار العام يضيف **موافقة مجلس الوزراء** شريكاً [JO-CSPD-NATIONALITY#p1:L131-L131]، بينما مسار الزوجات يكتفي بالموافقة الوزارية المتضمنة للموافقات الأمنية [JO-CSPD-WIVES#p1:L112-L112].\n\n---\n\n### 5 · الزمن المنشور\n\n- المسار العام: **يوم عمل رسمي** [JO-CSPD-NATIONALITY#p1:L129-L129] — أي زمن الاستلام في المكتب بعد المجيء بالموافقة.\n- مسار الزوجات: **45 دقيقة** [JO-CSPD-WIVES#p1:L129-L129] — بالمنطق ذاته.\n- زمن انتظار الموافقة من الوزارة/مجلس الوزراء **غير مذكور** في أيٍّ من البطاقتين."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 18850,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 40748,
    "cacheReadInputTokens": 40748,
    "cacheWriteInputTokenCount": 18850,
    "cacheWriteInputTokens": 18850,
    "inputTokens": 1,
    "outputTokens": 1653,
    "serverToolUsage": {},
    "totalTokens": 61252
  },
  "metrics": {
    "latencyMs": 16788
  }
}
```

### Model text, verbatim

الحفظ مؤكد. إليك النتائج الكاملة:

---

## ✅ تأكيد الحفظ

| الملف | المسار المحلي | الحجم | SHA-256 (أول 12 حرفاً) |
|-------|--------------|-------|------------------------|
| `result.json` | `bundle/revision-1/result.json` | 3,413 بايت | `55742db5d3d2…` |
| `review.md` | `bundle/revision-1/review.md` | 8,882 بايت | `1e0eaf727584…` |

---

## ملخص ما كشفته الوثيقتان مع الأسانيد

---

### 1 · قيم `general` (المسار العام)

| المفتاح | القيمة | المصدر |
|---------|--------|--------|
| `article4_residence_years` | **15** سنة إقامة | [JO-CSPD-NATIONALITY#p1:L116-L116] |
| `article12_residence_years` | **4** سنوات إقامة | [JO-CSPD-NATIONALITY#p1:L116-L116] |
| `application_fee_jod` | **100** دينار رسوم طلب | [JO-CSPD-NATIONALITY#p1:L137-L137] |
| `stamp_fils` | **500** فلس طوابع واردات | [JO-CSPD-NATIONALITY#p1:L137-L137] |
| `arab_expatriate_certificate_jod` | **3000** دينار شهادة م.4/م.5 | [JO-CSPD-NATIONALITY#p1:L138-L138] |
| `foreign_certificate_jod` | **5000** دينار شهادة م.12 | [JO-CSPD-NATIONALITY#p1:L139-L139] |
| `late_registration_penalty_jod` | **50** دينار غرامة (مشروطة بالتأخر) | [JO-CSPD-NATIONALITY#p1:L138-L139] |

> **مدة المادة 5 (المغترب)** غير منشورة رقمياً في البطاقة؛ ذُكر المسار فقط دون رقم سنوات. [JO-CSPD-NATIONALITY#p1:L109-L110]

---

### 2 · قيم `wives` (مسار زوجة الأردني)

| المفتاح | القيمة | المصدر |
|---------|--------|--------|
| `arab_marriage_years` | **3** سنوات من عقد الزواج | [JO-CSPD-WIVES#p1:L111-L111] |
| `nonarab_marriage_years` | **5** سنوات من عقد الزواج | [JO-CSPD-WIVES#p1:L111-L111] |
| `fee_jod` | **250** دينار شاملة | [JO-CSPD-WIVES#p1:L133-L133] |
| `service_minutes` | **45** دقيقة | [JO-CSPD-WIVES#p1:L129-L129] |
| `remarriage_resets_clock` | **true** — تُحسب المدة من الزواج الجديد | [JO-CSPD-WIVES#p1:L131-L132] |

---

### 3 · الفصل الجوهري: مدة إقامة ≠ مدة زواج

- **المسار العام** يقيس **إقامة** (سنوات التواجد المتسلسل في الأردن) ← 15 أو 4 سنوات.
- **مسار الزوجات** يقيس **مدة الزواج** (منذ تاريخ عقد العقد) ← 3 أو 5 سنوات.
- الوثيقتان لا تشترطان لمسار الزوجات أي إقامة محددة، ولا تشترطان لمسار الشهادة العامة أي رابطة زوجية.

---

### 4 · الموافقة المسبقة تسبق الاستلام في كلا المسارين

**كلا المسارين** تبدآن إجراءات الخدمة بالجملة ذاتها:
> *"مراجعة مكتب الجنسية بعد استلام رسالة بصدور موافقة معالي وزير الداخلية"*
> [JO-CSPD-NATIONALITY#p1:L121-L121] — [JO-CSPD-WIVES#p1:L121-L121]

الفارق أن المسار العام يضيف **موافقة مجلس الوزراء** شريكاً [JO-CSPD-NATIONALITY#p1:L131-L131]، بينما مسار الزوجات يكتفي بالموافقة الوزارية المتضمنة للموافقات الأمنية [JO-CSPD-WIVES#p1:L112-L112].

---

### 5 · الزمن المنشور

- المسار العام: **يوم عمل رسمي** [JO-CSPD-NATIONALITY#p1:L129-L129] — أي زمن الاستلام في المكتب بعد المجيء بالموافقة.
- مسار الزوجات: **45 دقيقة** [JO-CSPD-WIVES#p1:L129-L129] — بالمنطق ذاته.
- زمن انتظار الموافقة من الوزارة/مجلس الوزراء **غير مذكور** في أيٍّ من البطاقتين.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 8,
    "agent_steps": 11,
    "user_turns": 0,
    "input_tokens": 275342,
    "output_tokens": 12585,
    "total_tokens": 287927,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 9,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 275342,
      "output_tokens": 12585,
      "total_tokens": 287927
    },
    "bedrock_usage": {
      "uncached_input_tokens": 11,
      "cache_read_input_tokens": 228438,
      "cache_write_input_tokens": 46893,
      "output_tokens": 12585
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 11,
      "cache_read_input_tokens": 228438,
      "cache_write_input_tokens": 46893,
      "output_tokens": 12585
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 3413 bytes; SHA-256 `55742db5d3d2b884ad5d47410c8de2662f3db16865dc27e3a1d737eec98761eb`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 8882 bytes; SHA-256 `1e0eaf72758fae97ef02d6695e0354d789a4becc99fb5f3e380cd72ef2977974`.
