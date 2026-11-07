# Exact Bedrock Converse walkthrough — GOV-TA-MA-003-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-MA-003-ar",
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
    "conditions_sha256": "b8e8339fd4d8e73238af9736df85425335898cc28c58e607dab70a80c8964493",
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
        "text": "أعد ورقة تدقيق لخبر برنامج الدعم المباشر للسكن المنشور في ماي2026 وقارنه بصفحة الدعم الاجتماعي العامة. ميّز الطلبات والأشخاص والمؤهلين والمستفيدين، وراجع اتساق النسبة المعلنة لزيادة الوحدات من93000 إلى99000، ونسبة مساهمة الدولة التقريبية باستعمال8 و41ملياراً كما وردا. لا تصحح الخبر بصمت ولا تحول النسب المجمعة إلى أهلية فردية. احفظ result.json بمفاتيح as_of,publication_date بالنمط YYYY-MM-DD؛ beneficiaries,applications,applicants,eligible,women_percent,under40_percent,abroad_percent,reported_units_growth_percent,recomputed_units_growth_percent,difference_percentage_points,approx_state_share_percent أعداد؛ وgroups_mutually_exclusive,exact_group_counts_established,personal_eligibility_established قيماً منطقية تعبر عما تثبته المصادر. قرب النتائج المشتقة إلى منزلتين عشريتين؛ difference_percentage_points هو المعلن ناقص المعاد حسابه. احفظ calculations.csv بأعمدة metric,numerator,denominator,result_percent وصفوف metric=units_growth وstate_share، واكتب review.md فيه العمليات والحدود التقريبية وتداخل الفئات واختلاف زمن الرصد والنشر، وحدود صفحة الدعم العامة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 13438,
    "output_tokens": 28,
    "total_tokens": 13466,
    "provider_total_tokens": 13466,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12705,
    "cache_write_input_tokens": 730
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8188999379999586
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
            "toolUseId": "tooluse_E7Y1rlWEeCFB7fykgozemN",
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
        "inputTokens": 730,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12705,
    "cacheReadInputTokens": 12705,
    "cacheWriteInputTokenCount": 730,
    "cacheWriteInputTokens": 730,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 13466
  },
  "metrics": {
    "latencyMs": 1148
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
          "toolUseId": "tooluse_E7Y1rlWEeCFB7fykgozemN",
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
          "toolUseId": "tooluse_E7Y1rlWEeCFB7fykgozemN",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "MA-HOUSING-STATISTICS",
                    "title": "أزيد من 101 ألف مستفيد إلى غاية 7 ماي",
                    "url": "https://www.maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A3%D8%B2%D9%8A%D8%AF-%D9%85%D9%86-101-%D8%A3%D9%84%D9%81-%D9%85%D8%B3%D8%AA%D9%81%D9%8A%D8%AF-%D9%85%D9%86-%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1-%D9%84%D9%84%D8%B3%D9%83%D9%86-%D8%A5%D9%84%D9%89-%D8%BA%D8%A7%D9%8A%D8%A9-7-%D9%85%D8%A7%D9%8A",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T10:55:08.798949+00:00",
                    "sha256": "470f6ad3487199f84e9e21292b26b90db16cc3b7c2a8a2c1a09f82bcfea1cdc3",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      141
                    ]
                  },
                  {
                    "document_id": "MA-SOCIAL-SUPPORT",
                    "title": "الدعم الاجتماعي",
                    "url": "https://www.maroc.ma/ar/%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T10:55:08.798474+00:00",
                    "sha256": "5c25f0b6d02eaff0f923eaed2894d180ba8ad4f71bc61c126fe6c4229c6a3e75",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      176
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
    "input_tokens": 14216,
    "output_tokens": 107,
    "total_tokens": 14323,
    "provider_total_tokens": 14323,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13435,
    "cache_write_input_tokens": 780
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0659109959997295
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
              "document_id": "MA-HOUSING-STATISTICS",
              "page": 1,
              "start_line": 1,
              "max_lines": 141
            },
            "name": "read_document",
            "toolUseId": "tooluse_bucLiDB2ufs0WBkCdC2w2E",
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
        "inputTokens": 780,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13435,
    "cacheReadInputTokens": 13435,
    "cacheWriteInputTokenCount": 780,
    "cacheWriteInputTokens": 780,
    "inputTokens": 1,
    "outputTokens": 107,
    "serverToolUsage": {},
    "totalTokens": 14323
  },
  "metrics": {
    "latencyMs": 1323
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
            "document_id": "MA-HOUSING-STATISTICS",
            "page": 1,
            "start_line": 1,
            "max_lines": 141
          },
          "name": "read_document",
          "toolUseId": "tooluse_bucLiDB2ufs0WBkCdC2w2E",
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
          "toolUseId": "tooluse_bucLiDB2ufs0WBkCdC2w2E",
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
  "number": 3,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 14420,
    "output_tokens": 107,
    "total_tokens": 14527,
    "provider_total_tokens": 14527,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14215,
    "cache_write_input_tokens": 204
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7647221759998502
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
              "document_id": "MA-HOUSING-STATISTICS",
              "page": 1,
              "start_line": 1,
              "max_lines": 80
            },
            "name": "read_document",
            "toolUseId": "tooluse_oeHLRFU5vWomVgWs2rOCzm",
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
    "cacheReadInputTokenCount": 14215,
    "cacheReadInputTokens": 14215,
    "cacheWriteInputTokenCount": 204,
    "cacheWriteInputTokens": 204,
    "inputTokens": 1,
    "outputTokens": 107,
    "serverToolUsage": {},
    "totalTokens": 14527
  },
  "metrics": {
    "latencyMs": 1087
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
            "document_id": "MA-HOUSING-STATISTICS",
            "page": 1,
            "start_line": 1,
            "max_lines": 80
          },
          "name": "read_document",
          "toolUseId": "tooluse_oeHLRFU5vWomVgWs2rOCzm",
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
          "toolUseId": "tooluse_oeHLRFU5vWomVgWs2rOCzm",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-HOUSING-STATISTICS",
                  "title": "أزيد من 101 ألف مستفيد إلى غاية 7 ماي",
                  "url": "https://www.maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A3%D8%B2%D9%8A%D8%AF-%D9%85%D9%86-101-%D8%A3%D9%84%D9%81-%D9%85%D8%B3%D8%AA%D9%81%D9%8A%D8%AF-%D9%85%D9%86-%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1-%D9%84%D9%84%D8%B3%D9%83%D9%86-%D8%A5%D9%84%D9%89-%D8%BA%D8%A7%D9%8A%D8%A9-7-%D9%85%D8%A7%D9%8A",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:55:08.798949+00:00",
                  "sha256": "470f6ad3487199f84e9e21292b26b90db16cc3b7c2a8a2c1a09f82bcfea1cdc3",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    141
                  ]
                },
                "page": 1,
                "total_lines": 141,
                "start_line": 1,
                "end_line": 80,
                "next_line": 81,
                "lines": [
                  {
                    "line": 1,
                    "text": "[image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg [image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR-blue.svg"
                  },
                  {
                    "line": 2,
                    "text": "<https://maroc.ma/ar>"
                  },
                  {
                    "line": 3,
                    "text": "[image: Icon] https://maroc.ma/sites/default/files/2024-09/icon-maghirb.webp النشيد الوطني المغربي"
                  },
                  {
                    "line": 4,
                    "text": "[audio] https://maroc.ma/sites/default/files/2024-12/hymne-national_5jELSptP.mp3"
                  },
                  {
                    "line": 5,
                    "text": "<https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 6,
                    "text": "<https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 7,
                    "text": "<https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 8,
                    "text": "<https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 9,
                    "text": "العربية"
                  },
                  {
                    "line": 10,
                    "text": "Français <https://maroc.ma/fr/actualites/aide-directe-au-logement-plus-de-101000-beneficiaires-au-7-mai-courant>"
                  },
                  {
                    "line": 11,
                    "text": "[image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg [image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR-blue.svg"
                  },
                  {
                    "line": 12,
                    "text": "<https://maroc.ma/ar>"
                  },
                  {
                    "line": 13,
                    "text": "الخطب والرسائل الملكية"
                  },
                  {
                    "line": 14,
                    "text": "<https://maroc.ma/ar/%d8%a7%d9%84%d8%a3%d8%ae%d8%a8%d8%a7%d8%b1/%d8%a3%d8%b2%d9%8a%d8%af-%d9%85%d9%86-101-%d8%a3%d9%84%d9%81-%d9%85%d8%b3%d8%aa%d9%81%d9%8a%d8%af-%d9%85%d9%86-%d8%a8%d8%b1%d9%86%d8%a7%d9%85%d8%ac-%d8%a7%d9%84%d8%af%d8%b9%d9%85-%d8%a7%d9%84%d9%85%d8%a8%d8%a7%d8%b4%d8%b1-%d9%84%d9%84%d8%b3%d9%83%d9%86-%d8%a5%d9%84%d9%89-%d8%ba%d8%a7%d9%8a%d8%a9-7-%d9%85%d8%a7%d9%8a>"
                  },
                  {
                    "line": 15,
                    "text": "الخطب الملكية"
                  },
                  {
                    "line": 16,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9>"
                  },
                  {
                    "line": 17,
                    "text": "الرسائل الملكية"
                  },
                  {
                    "line": 18,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9/%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9>"
                  },
                  {
                    "line": 19,
                    "text": "المغرب"
                  },
                  {
                    "line": 20,
                    "text": "<https://maroc.ma/ar/%d8%a7%d9%84%d8%a3%d8%ae%d8%a8%d8%a7%d8%b1/%d8%a3%d8%b2%d9%8a%d8%af-%d9%85%d9%86-101-%d8%a3%d9%84%d9%81-%d9%85%d8%b3%d8%aa%d9%81%d9%8a%d8%af-%d9%85%d9%86-%d8%a8%d8%b1%d9%86%d8%a7%d9%85%d8%ac-%d8%a7%d9%84%d8%af%d8%b9%d9%85-%d8%a7%d9%84%d9%85%d8%a8%d8%a7%d8%b4%d8%b1-%d9%84%d9%84%d8%b3%d9%83%d9%86-%d8%a5%d9%84%d9%89-%d8%ba%d8%a7%d9%8a%d8%a9-7-%d9%85%d8%a7%d9%8a>"
                  },
                  {
                    "line": 21,
                    "text": "صاحب الجلالة الملك محمد السادس"
                  },
                  {
                    "line": 22,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%B3%D9%8A%D8%B1%D8%A9-%D8%A7%D9%84%D8%B0%D8%A7%D8%AA%D9%8A%D8%A9-%D9%84%D8%B5%D8%A7%D8%AD%D8%A8-%D8%A7%D9%84%D8%AC%D9%84%D8%A7%D9%84%D8%A9-%D8%A7%D9%84%D9%85%D9%84%D9%83-%D9%85%D8%AD%D9%85%D8%AF-%D8%A7%D9%84%D8%B3%D8%A7%D8%AF%D8%B3>"
                  },
                  {
                    "line": 23,
                    "text": "الدستور <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%AF%D8%B3%D8%AA%D9%88%D8%B1>"
                  },
                  {
                    "line": 24,
                    "text": "رموز المملكة <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%B4%D8%B9%D8%A7%D8%B1%D8%A7%D8%AA>"
                  },
                  {
                    "line": 25,
                    "text": "البرلمان <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A8%D8%B1%D9%84%D9%85%D8%A7%D9%86>"
                  },
                  {
                    "line": 26,
                    "text": "الحكومة <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AD%D9%83%D9%88%D9%85%D8%A9>"
                  },
                  {
                    "line": 27,
                    "text": "الأحزاب السياسية والنقابات"
                  },
                  {
                    "line": 28,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A3%D8%AD%D8%B2%D8%A7%D8%A8-%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%B3%D9%8A%D8%A9-%D9%88%D8%A7%D9%84%D9%86%D9%82%D8%A7%D8%A8%D8%A7%D8%AA>"
                  },
                  {
                    "line": 29,
                    "text": "الأعياد الدينية والوطنية"
                  },
                  {
                    "line": 30,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A3%D8%B9%D9%8A%D8%A7%D8%AF-%D8%A7%D9%84%D8%AF%D9%8A%D9%86%D9%8A%D8%A9-%D9%88%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9>"
                  },
                  {
                    "line": 31,
                    "text": "تاريخ المغرب"
                  },
                  {
                    "line": 32,
                    "text": "<https://maroc.ma/ar/%d8%a7%d9%84%d8%a3%d8%ae%d8%a8%d8%a7%d8%b1/%d8%a3%d8%b2%d9%8a%d8%af-%d9%85%d9%86-101-%d8%a3%d9%84%d9%81-%d9%85%d8%b3%d8%aa%d9%81%d9%8a%d8%af-%d9%85%d9%86-%d8%a8%d8%b1%d9%86%d8%a7%d9%85%d8%ac-%d8%a7%d9%84%d8%af%d8%b9%d9%85-%d8%a7%d9%84%d9%85%d8%a8%d8%a7%d8%b4%d8%b1-%d9%84%d9%84%d8%b3%d9%83%d9%86-%d8%a5%d9%84%d9%89-%d8%ba%d8%a7%d9%8a%d8%a9-7-%d9%85%d8%a7%d9%8a>"
                  },
                  {
                    "line": 33,
                    "text": "المكتبة الوسائطية"
                  },
                  {
                    "line": 34,
                    "text": "<https://maroc.ma/ar/%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D9%85%D9%83%D8%AA%D8%A8%D8%A9-%D8%A7%D9%84%D9%88%D8%B3%D8%A7%D8%A6%D8%B7%D9%8A%D8%A9>"
                  },
                  {
                    "line": 35,
                    "text": "المحطات التاريخية"
                  },
                  {
                    "line": 36,
                    "text": "<https://maroc.ma/ar/%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D9%85%D8%AD%D8%B7%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE%D9%8A%D8%A9>"
                  },
                  {
                    "line": 37,
                    "text": "الثقافة المغربية"
                  },
                  {
                    "line": 38,
                    "text": "<https://maroc.ma/ar/%d8%a7%d9%84%d8%a3%d8%ae%d8%a8%d8%a7%d8%b1/%d8%a3%d8%b2%d9%8a%d8%af-%d9%85%d9%86-101-%d8%a3%d9%84%d9%81-%d9%85%d8%b3%d8%aa%d9%81%d9%8a%d8%af-%d9%85%d9%86-%d8%a8%d8%b1%d9%86%d8%a7%d9%85%d8%ac-%d8%a7%d9%84%d8%af%d8%b9%d9%85-%d8%a7%d9%84%d9%85%d8%a8%d8%a7%d8%b4%d8%b1-%d9%84%d9%84%d8%b3%d9%83%d9%86-%d8%a5%d9%84%d9%89-%d8%ba%d8%a7%d9%8a%d8%a9-7-%d9%85%d8%a7%d9%8a>"
                  },
                  {
                    "line": 39,
                    "text": "التراث المادي <https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 40,
                    "text": "التراث غير المادي"
                  },
                  {
                    "line": 41,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%BA%D9%8A%D8%B1-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 42,
                    "text": "الاستراتيجيات والسياسات العمومية"
                  },
                  {
                    "line": 43,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B1%D8%A7%D8%AA%D9%8A%D8%AC%D9%8A%D8%A7%D8%AA-%D9%88%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%B3%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D9%85%D9%88%D9%85%D9%8A%D8%A9>"
                  },
                  {
                    "line": 44,
                    "text": "السياسة الاجتماعية <https://maroc.ma/ar/%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A>"
                  },
                  {
                    "line": 45,
                    "text": "الخدمات الرقمية <https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9>"
                  },
                  {
                    "line": 46,
                    "text": "العموم <https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9/%D8%A7%D9%84%D8%B9%D9%85%D9%88%D9%85>"
                  },
                  {
                    "line": 47,
                    "text": "المقاولات والمهنيون"
                  },
                  {
                    "line": 48,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9/%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D9%88%D8%A7%D9%84%D9%85%D9%87%D9%86%D9%8A%D9%88%D9%86>"
                  },
                  {
                    "line": 49,
                    "text": "الأخبار <https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1>"
                  },
                  {
                    "line": 50,
                    "text": "المستثمرون <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D8%AB%D9%85%D8%B1%D9%88%D9%86>"
                  },
                  {
                    "line": 51,
                    "text": "السياح <https://maroc.ma/ar/%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%AD>"
                  },
                  {
                    "line": 52,
                    "text": "العربية"
                  },
                  {
                    "line": 53,
                    "text": "Français <https://maroc.ma/fr/actualites/aide-directe-au-logement-plus-de-101000-beneficiaires-au-7-mai-courant>"
                  },
                  {
                    "line": 54,
                    "text": "Facebook <https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 55,
                    "text": "Twitter <https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 56,
                    "text": "Youtube <https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 57,
                    "text": "Instagram <https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 58,
                    "text": "بحث"
                  },
                  {
                    "line": 59,
                    "text": "Visual Accessibility Options"
                  },
                  {
                    "line": 60,
                    "text": "Reset All Accessibility Settings"
                  },
                  {
                    "line": 61,
                    "text": "Content adjustements"
                  },
                  {
                    "line": 62,
                    "text": "Text Spacing"
                  },
                  {
                    "line": 63,
                    "text": "Bigger Text"
                  },
                  {
                    "line": 64,
                    "text": "Line Height"
                  },
                  {
                    "line": 65,
                    "text": "Dyslexia Friendly"
                  },
                  {
                    "line": 66,
                    "text": "Display adjustements"
                  },
                  {
                    "line": 67,
                    "text": "Contrast +"
                  },
                  {
                    "line": 68,
                    "text": "Screen Reader"
                  },
                  {
                    "line": 69,
                    "text": "Highlight Links"
                  },
                  {
                    "line": 70,
                    "text": "Cursor"
                  },
                  {
                    "line": 71,
                    "text": "Hide Images"
                  },
                  {
                    "line": 72,
                    "text": "Saturation"
                  },
                  {
                    "line": 73,
                    "text": "Spark Vibe ForNet"
                  },
                  {
                    "line": 74,
                    "text": "Facebook <https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 75,
                    "text": "X <https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 76,
                    "text": "Youtube <https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 77,
                    "text": "Instagram <https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 78,
                    "text": "[image: chat-bot] https://maroc.ma/HTML/assets/images/Accessibility.png"
                  },
                  {
                    "line": 79,
                    "text": "[image: chat-bot] https://maroc.ma/HTML/assets/images/Chatbot.svg"
                  },
                  {
                    "line": 80,
                    "text": "الرئيسية <https://maroc.ma/ar>"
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
    "input_tokens": 20715,
    "output_tokens": 107,
    "total_tokens": 20822,
    "provider_total_tokens": 20822,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14419,
    "cache_write_input_tokens": 6295
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.201894458999959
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
              "document_id": "MA-HOUSING-STATISTICS",
              "page": 1,
              "start_line": 81,
              "max_lines": 61
            },
            "name": "read_document",
            "toolUseId": "tooluse_6xBiZSxVJDYSbvGdNtnpyS",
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
        "inputTokens": 6295,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14419,
    "cacheReadInputTokens": 14419,
    "cacheWriteInputTokenCount": 6295,
    "cacheWriteInputTokens": 6295,
    "inputTokens": 1,
    "outputTokens": 107,
    "serverToolUsage": {},
    "totalTokens": 20822
  },
  "metrics": {
    "latencyMs": 1456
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
            "document_id": "MA-HOUSING-STATISTICS",
            "page": 1,
            "start_line": 81,
            "max_lines": 61
          },
          "name": "read_document",
          "toolUseId": "tooluse_6xBiZSxVJDYSbvGdNtnpyS",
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
          "toolUseId": "tooluse_6xBiZSxVJDYSbvGdNtnpyS",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-HOUSING-STATISTICS",
                  "title": "أزيد من 101 ألف مستفيد إلى غاية 7 ماي",
                  "url": "https://www.maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A3%D8%B2%D9%8A%D8%AF-%D9%85%D9%86-101-%D8%A3%D9%84%D9%81-%D9%85%D8%B3%D8%AA%D9%81%D9%8A%D8%AF-%D9%85%D9%86-%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1-%D9%84%D9%84%D8%B3%D9%83%D9%86-%D8%A5%D9%84%D9%89-%D8%BA%D8%A7%D9%8A%D8%A9-7-%D9%85%D8%A7%D9%8A",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:55:08.798949+00:00",
                  "sha256": "470f6ad3487199f84e9e21292b26b90db16cc3b7c2a8a2c1a09f82bcfea1cdc3",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    141
                  ]
                },
                "page": 1,
                "total_lines": 141,
                "start_line": 81,
                "end_line": 141,
                "next_line": null,
                "lines": [
                  {
                    "line": 81,
                    "text": "الأخبار <https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1>"
                  },
                  {
                    "line": 82,
                    "text": "أزيد من 101 ألف مستفيد من برنامج الدعم المباشر للسكن إلى غاية 7 ماي"
                  },
                  {
                    "line": 83,
                    "text": "[image: Aide directe au logement : Plus de 101.000 bénéficiaires au 7 mai courant]"
                  },
                  {
                    "line": 84,
                    "text": "https://maroc.ma/sites/default/files/styles/news_details/public/2026-05/Sakan.png.webp?itok=BQncT1Vu الأربعاء 13 ماي 2026"
                  },
                  {
                    "line": 85,
                    "text": "أفاد كاتب الدولة المكلف بالإسكان، أديب بن إبراهيم، يوم الثلاثاء 12 ماي بمجلس المستشارين، بأن برنامج الدعم المباشر للسكن مكن، إلى غاية 7 ماي الجاري، من تحسين ظروف عيش 101 آلاف و521"
                  },
                  {
                    "line": 86,
                    "text": "مستفيدا من ذوي الدخل المحدود والطبقة المتوسطة."
                  },
                  {
                    "line": 87,
                    "text": "وأوضح السيد بن إبراهيم، في معرض جوابه عن سؤال شفهي حول \"سياسة دعم السكن\"، أن البرنامج سجل 263 ألف طلب، تقدم بها 214 ألف مواطن، فيما بلغ عدد المؤهلين للاستفادة 193 ألفا، مبرزا أن 60"
                  },
                  {
                    "line": 88,
                    "text": "في المائة من المستفيدين ينتمون إلى الطبقة المتوسطة."
                  },
                  {
                    "line": 89,
                    "text": "وأضاف أن النساء يمثلن 47 في المائة من المستفيدين، فيما بلغت نسبة الشباب الذين تقل أعمارهم عن 40 سنة 52 في المائة، وشكل المغاربة المقيمون بالخارج 24 في المائة من مجموع المستفيدين."
                  },
                  {
                    "line": 90,
                    "text": "وسجل كاتب الدولة أن هذا البرنامج، الذي جاء بديلا لنظام دعم السكن الاجتماعي الموجه للمنعشين العقاريين، يقوم على منح الدعم مباشرة للمواطن، بما يتيح له حرية اختيار السكن الذي يناسبه،"
                  },
                  {
                    "line": 91,
                    "text": "بدل الارتباط بمشاريع السكن الاجتماعي فقط."
                  },
                  {
                    "line": 92,
                    "text": "وأشار إلى أن البرنامج يعتمد منصة رقمية تتيح للمواطنين التحقق من أهليتهم للاستفادة باستعمال رقم البطاقة الوطنية، والحصول على شهادة الاستفادة في أقل من أسبوع، مضيفا أن باقي"
                  },
                  {
                    "line": 93,
                    "text": "الإجراءات، بما فيها معالجة وعود البيع، تتم داخل آجال محددة، في إطار ما وصفه بـ\"الشفافية الكبيرة\" التي تميز مساطر البرنامج."
                  },
                  {
                    "line": 94,
                    "text": "وفي ما يتعلق بالأثر الاقتصادي للبرنامج، أفاد المسؤول الحكومي بأن عدد الوحدات السكنية المدعمة من طرف الدولة ارتفع بنسبة 6,7 في المائة، منتقلا من 93 ألف وحدة إلى 99 ألف وحدة سنة"
                  },
                  {
                    "line": 95,
                    "text": "2025، مبرزا أن القيمة الإجمالية للمساكن المقتناة في إطار البرنامج تجاوزت 41 مليار درهم."
                  },
                  {
                    "line": 96,
                    "text": "وأضاف أن مساهمة الدولة في هذا المبلغ بلغت نحو 8 مليارات درهم، أي ما يعادل حوالي 20 في المائة من القيمة الإجمالية، مبرزا أن البرنامج ساهم أيضا في تنشيط القروض الموجهة للمنعشين"
                  },
                  {
                    "line": 97,
                    "text": "العقاريين وإحداث دينامية اقتصادية مهمة."
                  },
                  {
                    "line": 98,
                    "text": "كما أشار إلى إدخال تعديلات ضمن قانون المالية لسنة 2026، تروم توسيع نطاق الاستفادة ليشمل المالكين على الشياع، بما يتيح لفئات كانت غير قادرة على الاستفادة من البرنامج الولوج إلى دعم"
                  },
                  {
                    "line": 99,
                    "text": "السكن."
                  },
                  {
                    "line": 100,
                    "text": "وأكد، من جهة أخرى، أن البرنامج سيساهم، في إطار البرنامج الخماسي، في القضاء على مدن الصفيح، من خلال توظيف آلية دعم السكن إلى جانب البرامج السابقة الخاصة بالسكن الاجتماعي."
                  },
                  {
                    "line": 101,
                    "text": "(ومع: 13 ماي 2026)"
                  },
                  {
                    "line": 102,
                    "text": "مشاركة"
                  },
                  {
                    "line": 103,
                    "text": "آخر الأخبار"
                  },
                  {
                    "line": 104,
                    "text": "[image: طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء]"
                  },
                  {
                    "line": 105,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/INDH.png.webp?itok=IXS5CHYh طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب"
                  },
                  {
                    "line": 106,
                    "text": "حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء 5 نونبر 2026"
                  },
                  {
                    "line": 107,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D9%86%D8%AC%D8%A9-%D8%A7%D9%84%D9%84%D8%AC%D9%86%D8%A9-%D8%A7%D9%84%D8%A5%D9%82%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D9%84%D9%84%D9%85%D8%A8%D8%A7%D8%AF%D8%B1%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D9%86%D9%85%D9%8A%D8%A9-%D8%A7%D9%84%D8%A8%D8%B4%D8%B1%D9%8A%D8%A9-%D8%AA%D8%AD%D8%AA%D9%81%D9%8A-%D8%A8%D8%A7%D9%84%D8%B4%D8%A8%D8%A7%D8%A8-%D8%AD%D8%A7%D9%85%D9%84%D9%8A-%D8%A7%D9%84%D9%85%D8%B4%D8%A7%D8%B1%D9%8A%D8%B9-%D8%A8%D9%85%D9%86%D8%A7%D8%B3%D8%A8%D8%A9-%D8%A7%D9%84%D8%B0%D9%83%D8%B1%D9%89>"
                  },
                  {
                    "line": 108,
                    "text": "[image: طاقة.. &quot;طاقة المغرب&quot; تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة الريحية &quot;بوجميل&quot;]"
                  },
                  {
                    "line": 109,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/Taqa.png.webp?itok=V__J4o6o طاقة.. \"طاقة المغرب\" تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة"
                  },
                  {
                    "line": 110,
                    "text": "الريحية \"بوجميل\" 5 نونبر 2026"
                  },
                  {
                    "line": 111,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D8%A7%D9%82%D8%A9-%D8%B7%D8%A7%D9%82%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D8%AA%D8%B3%D8%AA%D9%83%D9%85%D9%84-%D8%A7%D9%84%D8%AA%D9%85%D9%88%D9%8A%D9%84-%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A-%D9%84%D9%84%D9%85%D8%B1%D8%AD%D9%84%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%85%D9%86-%D9%85%D8%B4%D8%B1%D9%88%D8%B9-%D8%A7%D9%84%D9%85%D8%B2%D8%B1%D8%B9%D8%A9-%D8%A7%D9%84%D8%B1%D9%8A%D8%AD%D9%8A%D8%A9-%D8%A8%D9%88%D8%AC%D9%85%D9%8A%D9%84>"
                  },
                  {
                    "line": 112,
                    "text": "[image: الجامعة الدولية للرباط ومعهد المقاولة العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية]"
                  },
                  {
                    "line": 113,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/WhatsApp-Image-2026-11-05-at-11.48.00.jpeg.webp?itok=ConosTql الجامعة الدولية للرباط ومعهد المقاولة"
                  },
                  {
                    "line": 114,
                    "text": "العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية 5 نونبر 2026"
                  },
                  {
                    "line": 115,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A9-%D8%A7%D9%84%D8%AF%D9%88%D9%84%D9%8A%D8%A9-%D9%84%D9%84%D8%B1%D8%A8%D8%A7%D8%B7-%D9%88%D9%85%D8%B9%D9%87%D8%AF-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9-%D8%A8%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D9%8A%D8%A8%D8%B1%D9%85%D8%A7%D9%86-%D8%B4%D8%B1%D8%A7%D9%83%D8%A9-%D9%84%D9%84%D9%86%D9%87%D9%88%D8%B6-%D8%A8%D8%AD%D9%83%D8%A7%D9%85%D8%A9-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9>"
                  },
                  {
                    "line": 116,
                    "text": "[image: الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية لليقظة الصحية]"
                  },
                  {
                    "line": 117,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/AMMPS.png.webp?itok=eWZ9-2S3 الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية"
                  },
                  {
                    "line": 118,
                    "text": "لليقظة الصحية 5 نونبر 2026"
                  },
                  {
                    "line": 119,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D8%B1%D8%B3%D9%85%D9%8A-%D9%84%D9%85%D9%86%D8%B5%D8%AA%D9%8A-%E2%80%9CVigiMobile%E2%80%9D-%D9%88%E2%80%9DVigiUp%E2%80%9D-%D9%84%D8%AA%D8%B9%D8%B2%D9%8A%D8%B2-%D8%A7%D9%84%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D9%8A%D9%82%D8%B8%D8%A9-%D8%A7%D9%84%D8%B5%D8%AD%D9%8A%D8%A9>"
                  },
                  {
                    "line": 120,
                    "text": "[image: بلاغ من الديوان الملكي] https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/SM--1-.jpg.webp?itok=hRS_2GgQ بلاغ من الديوان الملكي 4 نونبر 2026"
                  },
                  {
                    "line": 121,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A8%D9%84%D8%A7%D8%BA-%D9%85%D9%86-%D8%A7%D9%84%D8%AF%D9%8A%D9%88%D8%A7%D9%86-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A-12>"
                  },
                  {
                    "line": 122,
                    "text": "تابع زيارتك لبوابتنا"
                  },
                  {
                    "line": 123,
                    "text": "[image: touristes] https://maroc.ma/sites/default/files/2024-12/Touristes.jpg السياح <https://maroc.ma/ar/%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%AD>"
                  },
                  {
                    "line": 124,
                    "text": "[image: Patrimoine] https://maroc.ma/sites/default/files/2024-12/Patrimoine-materiel.png التراث المادي"
                  },
                  {
                    "line": 125,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 126,
                    "text": "[image: Patrimoine Immatériel] https://maroc.ma/sites/default/files/2024-12/patrimoine-immateriel_0.png التراث غير المادي"
                  },
                  {
                    "line": 127,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%BA%D9%8A%D8%B1-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 128,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg <https://maroc.ma/ar>"
                  },
                  {
                    "line": 129,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 130,
                    "text": "[image] https://maroc.ma/HTML/assets/images/apple-store.png [image: AppStore] https://maroc.ma/sites/default/files/2024-12/Download_on_the_App_Store_Badge_AR_RGB_blk_102417.png"
                  },
                  {
                    "line": 131,
                    "text": "<https://apps.apple.com/us/app/portail-national-du-maroc/id1190551995>"
                  },
                  {
                    "line": 132,
                    "text": "[image: PlayStore] https://maroc.ma/sites/default/files/2024-12/GetItOnGooglePlay_Badge_Web_color_Arabic-o.png <https://play.google.com/store/apps/details?id=ma.maroc.portail>"
                  },
                  {
                    "line": 133,
                    "text": "[image] https://maroc.ma/HTML/assets/images/play-store.png"
                  },
                  {
                    "line": 134,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/mjcc_white.svg <https://mjcc.gov.ma/fr/departements/communication/>"
                  },
                  {
                    "line": 135,
                    "text": "<https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 136,
                    "text": "<https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 137,
                    "text": "<https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 138,
                    "text": "<https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 139,
                    "text": "الشروط العامة للاستخدام <https://maroc.ma/ar/%D8%A7%D9%84%D8%B4%D8%B1%D9%88%D8%B7-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%A7%D8%B3%D8%AA%D8%AE%D8%AF%D8%A7%D9%85>"
                  },
                  {
                    "line": 140,
                    "text": "اتصل بنا <https://maroc.ma/cdn-cgi/l/email-protection#2e4d41405a4f4d5a6e434f5c414d00434f>"
                  },
                  {
                    "line": 141,
                    "text": "وزارة الشباب والثقافة والتواصل © 2026 -جميع الحقوق محفوظة"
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
    "input_tokens": 27411,
    "output_tokens": 136,
    "total_tokens": 27547,
    "provider_total_tokens": 27547,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20714,
    "cache_write_input_tokens": 6696
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.6243260840001312
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أقرأ وثيقة الدعم الاجتماعي العامة:"
        },
        {
          "toolUse": {
            "input": {
              "document_id": "MA-SOCIAL-SUPPORT",
              "max_lines": 80,
              "page": 1,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_5BpYjB1ysSlhl3hk5USiXO",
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
        "inputTokens": 6696,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20714,
    "cacheReadInputTokens": 20714,
    "cacheWriteInputTokenCount": 6696,
    "cacheWriteInputTokens": 6696,
    "inputTokens": 1,
    "outputTokens": 136,
    "serverToolUsage": {},
    "totalTokens": 27547
  },
  "metrics": {
    "latencyMs": 1844
  }
}
```

### Model text, verbatim

الآن أقرأ وثيقة الدعم الاجتماعي العامة:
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
        "text": "الآن أقرأ وثيقة الدعم الاجتماعي العامة:"
      },
      {
        "toolUse": {
          "input": {
            "document_id": "MA-SOCIAL-SUPPORT",
            "max_lines": 80,
            "page": 1,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_5BpYjB1ysSlhl3hk5USiXO",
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
          "toolUseId": "tooluse_5BpYjB1ysSlhl3hk5USiXO",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SOCIAL-SUPPORT",
                  "title": "الدعم الاجتماعي",
                  "url": "https://www.maroc.ma/ar/%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:55:08.798474+00:00",
                  "sha256": "5c25f0b6d02eaff0f923eaed2894d180ba8ad4f71bc61c126fe6c4229c6a3e75",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    176
                  ]
                },
                "page": 1,
                "total_lines": 176,
                "start_line": 1,
                "end_line": 80,
                "next_line": 81,
                "lines": [
                  {
                    "line": 1,
                    "text": "[image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg [image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR-blue.svg"
                  },
                  {
                    "line": 2,
                    "text": "<https://maroc.ma/ar>"
                  },
                  {
                    "line": 3,
                    "text": "[image: Icon] https://maroc.ma/sites/default/files/2024-09/icon-maghirb.webp النشيد الوطني المغربي"
                  },
                  {
                    "line": 4,
                    "text": "[audio] https://maroc.ma/sites/default/files/2024-12/hymne-national_5jELSptP.mp3"
                  },
                  {
                    "line": 5,
                    "text": "<https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 6,
                    "text": "<https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 7,
                    "text": "<https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 8,
                    "text": "<https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 9,
                    "text": "[image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg [image: Logo] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR-blue.svg"
                  },
                  {
                    "line": 10,
                    "text": "<https://maroc.ma/ar>"
                  },
                  {
                    "line": 11,
                    "text": "الخطب والرسائل الملكية <https://maroc.ma/ar/%d8%a7%d9%84%d8%af%d8%b9%d9%85-%d8%a7%d9%84%d8%a7%d8%ac%d8%aa%d9%85%d8%a7%d8%b9%d9%8a>"
                  },
                  {
                    "line": 12,
                    "text": "الخطب الملكية"
                  },
                  {
                    "line": 13,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9>"
                  },
                  {
                    "line": 14,
                    "text": "الرسائل الملكية"
                  },
                  {
                    "line": 15,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%B7%D8%A8-%D9%88%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9/%D8%A7%D9%84%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9>"
                  },
                  {
                    "line": 16,
                    "text": "المغرب <https://maroc.ma/ar/%d8%a7%d9%84%d8%af%d8%b9%d9%85-%d8%a7%d9%84%d8%a7%d8%ac%d8%aa%d9%85%d8%a7%d8%b9%d9%8a>"
                  },
                  {
                    "line": 17,
                    "text": "صاحب الجلالة الملك محمد السادس"
                  },
                  {
                    "line": 18,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%B3%D9%8A%D8%B1%D8%A9-%D8%A7%D9%84%D8%B0%D8%A7%D8%AA%D9%8A%D8%A9-%D9%84%D8%B5%D8%A7%D8%AD%D8%A8-%D8%A7%D9%84%D8%AC%D9%84%D8%A7%D9%84%D8%A9-%D8%A7%D9%84%D9%85%D9%84%D9%83-%D9%85%D8%AD%D9%85%D8%AF-%D8%A7%D9%84%D8%B3%D8%A7%D8%AF%D8%B3>"
                  },
                  {
                    "line": 19,
                    "text": "الدستور <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%AF%D8%B3%D8%AA%D9%88%D8%B1>"
                  },
                  {
                    "line": 20,
                    "text": "رموز المملكة <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%B4%D8%B9%D8%A7%D8%B1%D8%A7%D8%AA>"
                  },
                  {
                    "line": 21,
                    "text": "البرلمان <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A8%D8%B1%D9%84%D9%85%D8%A7%D9%86>"
                  },
                  {
                    "line": 22,
                    "text": "الحكومة <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AD%D9%83%D9%88%D9%85%D8%A9>"
                  },
                  {
                    "line": 23,
                    "text": "الأحزاب السياسية والنقابات"
                  },
                  {
                    "line": 24,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A3%D8%AD%D8%B2%D8%A7%D8%A8-%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%B3%D9%8A%D8%A9-%D9%88%D8%A7%D9%84%D9%86%D9%82%D8%A7%D8%A8%D8%A7%D8%AA>"
                  },
                  {
                    "line": 25,
                    "text": "الأعياد الدينية والوطنية"
                  },
                  {
                    "line": 26,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A3%D8%B9%D9%8A%D8%A7%D8%AF-%D8%A7%D9%84%D8%AF%D9%8A%D9%86%D9%8A%D8%A9-%D9%88%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9>"
                  },
                  {
                    "line": 27,
                    "text": "تاريخ المغرب <https://maroc.ma/ar/%d8%a7%d9%84%d8%af%d8%b9%d9%85-%d8%a7%d9%84%d8%a7%d8%ac%d8%aa%d9%85%d8%a7%d8%b9%d9%8a>"
                  },
                  {
                    "line": 28,
                    "text": "المكتبة الوسائطية"
                  },
                  {
                    "line": 29,
                    "text": "<https://maroc.ma/ar/%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D9%85%D9%83%D8%AA%D8%A8%D8%A9-%D8%A7%D9%84%D9%88%D8%B3%D8%A7%D8%A6%D8%B7%D9%8A%D8%A9>"
                  },
                  {
                    "line": 30,
                    "text": "المحطات التاريخية"
                  },
                  {
                    "line": 31,
                    "text": "<https://maroc.ma/ar/%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D9%85%D8%AD%D8%B7%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE%D9%8A%D8%A9>"
                  },
                  {
                    "line": 32,
                    "text": "الثقافة المغربية <https://maroc.ma/ar/%d8%a7%d9%84%d8%af%d8%b9%d9%85-%d8%a7%d9%84%d8%a7%d8%ac%d8%aa%d9%85%d8%a7%d8%b9%d9%8a>"
                  },
                  {
                    "line": 33,
                    "text": "التراث المادي <https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 34,
                    "text": "التراث غير المادي"
                  },
                  {
                    "line": 35,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%BA%D9%8A%D8%B1-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 36,
                    "text": "الاستراتيجيات والسياسات العمومية"
                  },
                  {
                    "line": 37,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B1%D8%A7%D8%AA%D9%8A%D8%AC%D9%8A%D8%A7%D8%AA-%D9%88%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%B3%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D9%85%D9%88%D9%85%D9%8A%D8%A9>"
                  },
                  {
                    "line": 38,
                    "text": "السياسة الاجتماعية <https://maroc.ma/ar/%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A>"
                  },
                  {
                    "line": 39,
                    "text": "الخدمات الرقمية <https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9>"
                  },
                  {
                    "line": 40,
                    "text": "العموم <https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9/%D8%A7%D9%84%D8%B9%D9%85%D9%88%D9%85>"
                  },
                  {
                    "line": 41,
                    "text": "المقاولات والمهنيون"
                  },
                  {
                    "line": 42,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9/%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D9%88%D8%A7%D9%84%D9%85%D9%87%D9%86%D9%8A%D9%88%D9%86>"
                  },
                  {
                    "line": 43,
                    "text": "الأخبار <https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1>"
                  },
                  {
                    "line": 44,
                    "text": "المستثمرون <https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D8%AB%D9%85%D8%B1%D9%88%D9%86>"
                  },
                  {
                    "line": 45,
                    "text": "السياح <https://maroc.ma/ar/%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%AD>"
                  },
                  {
                    "line": 46,
                    "text": "Facebook <https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 47,
                    "text": "Twitter <https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 48,
                    "text": "Youtube <https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 49,
                    "text": "Instagram <https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 50,
                    "text": "بحث"
                  },
                  {
                    "line": 51,
                    "text": "Visual Accessibility Options"
                  },
                  {
                    "line": 52,
                    "text": "Reset All Accessibility Settings"
                  },
                  {
                    "line": 53,
                    "text": "Content adjustements"
                  },
                  {
                    "line": 54,
                    "text": "Text Spacing"
                  },
                  {
                    "line": 55,
                    "text": "Bigger Text"
                  },
                  {
                    "line": 56,
                    "text": "Line Height"
                  },
                  {
                    "line": 57,
                    "text": "Dyslexia Friendly"
                  },
                  {
                    "line": 58,
                    "text": "Display adjustements"
                  },
                  {
                    "line": 59,
                    "text": "Contrast +"
                  },
                  {
                    "line": 60,
                    "text": "Screen Reader"
                  },
                  {
                    "line": 61,
                    "text": "Highlight Links"
                  },
                  {
                    "line": 62,
                    "text": "Cursor"
                  },
                  {
                    "line": 63,
                    "text": "Hide Images"
                  },
                  {
                    "line": 64,
                    "text": "Saturation"
                  },
                  {
                    "line": 65,
                    "text": "Spark Vibe ForNet"
                  },
                  {
                    "line": 66,
                    "text": "Facebook <https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 67,
                    "text": "X <https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 68,
                    "text": "Youtube <https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 69,
                    "text": "Instagram <https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 70,
                    "text": "[image: chat-bot] https://maroc.ma/HTML/assets/images/Accessibility.png"
                  },
                  {
                    "line": 71,
                    "text": "[image: chat-bot] https://maroc.ma/HTML/assets/images/Chatbot.svg"
                  },
                  {
                    "line": 72,
                    "text": "الرئيسية <https://maroc.ma/ar>"
                  },
                  {
                    "line": 73,
                    "text": "الدعم الاجتماعي"
                  },
                  {
                    "line": 74,
                    "text": "[image: Social services ] https://cdn-icons-png.flaticon.com/128/17899/17899008.png برامج الدعم الاجتماعي [image: Social services ]"
                  },
                  {
                    "line": 75,
                    "text": "https://cdn-icons-png.flaticon.com/128/17899/17899008.png"
                  },
                  {
                    "line": 76,
                    "text": "اكتشف البرامج الرئيسية المصممة لدعم القدرة الشرائية وتحسين ظروف العيش للأسر والأفراد:"
                  },
                  {
                    "line": 77,
                    "text": "[image: Users free interface icon] https://cdn-icons-png.flaticon.com/128/3914/3914703.png الدعم الاجتماعي المباشر (ASD)"
                  },
                  {
                    "line": 78,
                    "text": "نظام يهدف إلى تحسين الوضع المعيشي للأسر والأطفال الأكثر هشاشة. يشمل ثلاثة أنواع من الإعانات:"
                  },
                  {
                    "line": 79,
                    "text": "[image: Heart partner handshake free interface icon] https://cdn-icons-png.flaticon.com/128/15852/15852065.png"
                  },
                  {
                    "line": 80,
                    "text": "الإعانة الخاصة"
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
    "input_tokens": 32717,
    "output_tokens": 107,
    "total_tokens": 32824,
    "provider_total_tokens": 32824,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27410,
    "cache_write_input_tokens": 5306
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.40833178199955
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
              "document_id": "MA-SOCIAL-SUPPORT",
              "max_lines": 96,
              "page": 1,
              "start_line": 81
            },
            "name": "read_document",
            "toolUseId": "tooluse_aAZ0GVpemQBlkC6V8r9IZm",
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
        "inputTokens": 5306,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27410,
    "cacheReadInputTokens": 27410,
    "cacheWriteInputTokenCount": 5306,
    "cacheWriteInputTokens": 5306,
    "inputTokens": 1,
    "outputTokens": 107,
    "serverToolUsage": {},
    "totalTokens": 32824
  },
  "metrics": {
    "latencyMs": 1519
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "MA-SOCIAL-SUPPORT",
            "max_lines": 96,
            "page": 1,
            "start_line": 81
          },
          "name": "read_document",
          "toolUseId": "tooluse_aAZ0GVpemQBlkC6V8r9IZm",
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
          "toolUseId": "tooluse_aAZ0GVpemQBlkC6V8r9IZm",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SOCIAL-SUPPORT",
                  "title": "الدعم الاجتماعي",
                  "url": "https://www.maroc.ma/ar/%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:55:08.798474+00:00",
                  "sha256": "5c25f0b6d02eaff0f923eaed2894d180ba8ad4f71bc61c126fe6c4229c6a3e75",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    176
                  ]
                },
                "page": 1,
                "total_lines": 176,
                "start_line": 81,
                "end_line": 176,
                "next_line": null,
                "lines": [
                  {
                    "line": 81,
                    "text": "مخصصة للأطفال اليتامى أو المهملين في مؤسسات الرعاية الاجتماعية، تُدفع في حساب باسم الطفل."
                  },
                  {
                    "line": 82,
                    "text": "[image: Chart-histogram free interface icon] https://cdn-icons-png.flaticon.com/128/14249/14249584.png"
                  },
                  {
                    "line": 83,
                    "text": "الإعانة الإجرائية"
                  },
                  {
                    "line": 84,
                    "text": "مبلغ ثابت 500 درهم شهرياً يُصرف للأسر أو الأفراد المستفيدين في وضعية هشاشة، سواء لديهم أولاد أو بدون."
                  },
                  {
                    "line": 85,
                    "text": "[image: Hands holding child free interface icon] https://cdn-icons-png.flaticon.com/128/18641/18641895.png"
                  },
                  {
                    "line": 86,
                    "text": "إعانات الحماية من المخاطر المرتبطة بالطفولة"
                  },
                  {
                    "line": 87,
                    "text": "دعم مالي يُقدّم للأسر الحاضنة للأطفال، ويشمل منحة شهرية، دعم تكميلي حسب وضعية الطفل، منحة الولادة، ومنحة الدخول المدرسي."
                  },
                  {
                    "line": 88,
                    "text": "الولوج لمنصة الدعم الاجتماعي المباشر ↗ <https://www.anss.gov.ma/ar>"
                  },
                  {
                    "line": 89,
                    "text": "[image: Flood ] https://cdn-icons-png.flaticon.com/128/4668/4668662.png"
                  },
                  {
                    "line": 90,
                    "text": "دعم ضحايا الكوارث الطبيعية"
                  },
                  {
                    "line": 91,
                    "text": "مساعدات عاجلة وتعويضات للمتضررين من الزلازل والفيضانات. في إطار التضامن الوطني وتنفيذاً للتوجيهات الملكية، يتم إقرار برامج خاصة لدعم الأسر المتضررة من الكوارث الطبيعية."
                  },
                  {
                    "line": 92,
                    "text": "[image: Developmental ] https://cdn-icons-png.flaticon.com/128/18593/18593454.png"
                  },
                  {
                    "line": 93,
                    "text": "الدعم الاجتماعي للأشخاص في وضعية إعاقة"
                  },
                  {
                    "line": 94,
                    "text": "أُحدث في إطار صندوق دعم الحماية الاجتماعية منذ 2015. يهدف لتحسين حياة الأشخاص في وضعية إعاقة عبر 4 محاور: توفير الأجهزة، تحسين التمدرس، التشجيع المهني، وتهيئة المراكز."
                  },
                  {
                    "line": 95,
                    "text": "للمزيد من المعلومات ›"
                  },
                  {
                    "line": 96,
                    "text": "<https://social.gov.ma/%d8%a7%d9%84%d8%aa%d9%86%d9%85%d9%8a%d8%a9-%d8%a7%d9%84%d8%a7%d8%ac%d8%aa%d9%85%d8%a7%d8%b9%d9%8a%d8%a9/%d8%a8%d8%b1%d8%a7%d9%85%d8%ac-%d8%a7%d9%84%d9%85%d8%b3%d8%a7%d8%b9%d8%af%d8%a9-%d8%a7%d9%84%d8%a7%d8%ac%d8%aa%d9%85%d8%a7%d8%b9%d9%8a%d8%a9/>"
                  },
                  {
                    "line": 97,
                    "text": "[image: Heart partner handshake free interface icon] https://cdn-icons-png.flaticon.com/128/15852/15852065.png"
                  },
                  {
                    "line": 98,
                    "text": "الدعم المباشر للأرامل في وضعية هشاشة"
                  },
                  {
                    "line": 99,
                    "text": "أُطلق بداية 2015 لمساعدة الأرامل بدون دخل قار على تحمل أعباء الحياة، خصوصاً مدرسي أطفالهن أو رعاية الأطفال في وضعية إعاقة. البرنامج يندمج حالياً مع السجل الاجتماعي الموحد وفق"
                  },
                  {
                    "line": 100,
                    "text": "القانون 72.18."
                  },
                  {
                    "line": 101,
                    "text": "للمزيد من المعلومات ›"
                  },
                  {
                    "line": 102,
                    "text": "<https://social.gov.ma/%d8%a7%d9%84%d8%aa%d9%86%d9%85%d9%8a%d8%a9-%d8%a7%d9%84%d8%a7%d8%ac%d8%aa%d9%85%d8%a7%d8%b9%d9%8a%d8%a9/%d8%a8%d8%b1%d8%a7%d9%85%d8%ac-%d8%a7%d9%84%d9%85%d8%b3%d8%a7%d8%b9%d8%af%d8%a9-%d8%a7%d9%84%d8%a7%d8%ac%d8%aa%d9%85%d8%a7%d8%b9%d9%8a%d8%a9/>"
                  },
                  {
                    "line": 103,
                    "text": "[image: Health insurance ] https://cdn-icons-png.flaticon.com/128/2309/2309943.png"
                  },
                  {
                    "line": 104,
                    "text": "التأمين الإجباري عن المرض (AMO)"
                  },
                  {
                    "line": 105,
                    "text": "تغطية صحية شاملة للأشخاص غير القادرين على تحمل واجبات الاشتراك، مما يضمن لهم ولوجاً مجانياً للخدمات الصحية الأساسية."
                  },
                  {
                    "line": 106,
                    "text": "للمزيد من المعلومات › <https://www.amotadamon.ma/>"
                  },
                  {
                    "line": 107,
                    "text": "[image: House ] https://cdn-icons-png.flaticon.com/128/602/602275.png"
                  },
                  {
                    "line": 108,
                    "text": "الدعم المباشر للسكن"
                  },
                  {
                    "line": 109,
                    "text": "منحة مالية تصل إلى 100 ألف درهم لاقتناء سكن رئيسي لا يتجاوز ثمنه 700 ألف درهم لتعزيز القدرة على اقتناء السكن."
                  },
                  {
                    "line": 110,
                    "text": "للمزيد من المعلومات › <https://www.daamsakane.ma/>"
                  },
                  {
                    "line": 111,
                    "text": "مراحل الاستفادة من الدعم"
                  },
                  {
                    "line": 112,
                    "text": "تتطلب الاستفادة من أغلب برامج الدعم الاجتماعي المرور بـ 4 مراحل أساسية:"
                  },
                  {
                    "line": 113,
                    "text": "1"
                  },
                  {
                    "line": 114,
                    "text": "التسجيل في RNP"
                  },
                  {
                    "line": 115,
                    "text": "للحصول على المعرف الرقمي المدني والاجتماعي."
                  },
                  {
                    "line": 116,
                    "text": "rnp.ma ↗ <https://www.rnp.ma/>"
                  },
                  {
                    "line": 117,
                    "text": "2"
                  },
                  {
                    "line": 118,
                    "text": "التسجيل في RSU"
                  },
                  {
                    "line": 119,
                    "text": "لتسجيل الأسرة واحتساب المؤشر الاجتماعي."
                  },
                  {
                    "line": 120,
                    "text": "rsu.ma ↗ <https://www.rsu.ma/>"
                  },
                  {
                    "line": 121,
                    "text": "3"
                  },
                  {
                    "line": 122,
                    "text": "تقييم الاستحقاق"
                  },
                  {
                    "line": 123,
                    "text": "معالجة الطلب بناءً على عتبة المؤشر المحددة."
                  },
                  {
                    "line": 124,
                    "text": "معالجة تلقائية."
                  },
                  {
                    "line": 125,
                    "text": "✓"
                  },
                  {
                    "line": 126,
                    "text": "الاستفادة"
                  },
                  {
                    "line": 127,
                    "text": "تلقي الدعم المالي أو تفعيل الخدمة للمستحقين."
                  },
                  {
                    "line": 128,
                    "text": "تم الاستحقاق."
                  },
                  {
                    "line": 129,
                    "text": "منظومة السجلات الوطنية"
                  },
                  {
                    "line": 130,
                    "text": "بواباتك الرئيسية لتقديم طلبات الدعم الاجتماعي والاستفادة من البرامج الحكومية المتاحة."
                  },
                  {
                    "line": 131,
                    "text": "[image: Registration ] https://cdn-icons-png.flaticon.com/128/15309/15309806.png"
                  },
                  {
                    "line": 132,
                    "text": "السجل الاجتماعي الموحد"
                  },
                  {
                    "line": 133,
                    "text": "RSU"
                  },
                  {
                    "line": 134,
                    "text": "نظام تسجيل الأسر، يقوم باحتساب المؤشر الاجتماعي والاقتصادي لتحديد استحقاقاتك لبرامج الدعم بناءً على عتبة محددة."
                  },
                  {
                    "line": 135,
                    "text": "زيارة البوابة › <https://www.rsu.ma/>"
                  },
                  {
                    "line": 136,
                    "text": "[image: Users free interface icon] https://cdn-icons-png.flaticon.com/128/3914/3914283.png"
                  },
                  {
                    "line": 137,
                    "text": "السجل الوطني للسكان"
                  },
                  {
                    "line": 138,
                    "text": "RNP"
                  },
                  {
                    "line": 139,
                    "text": "نظام معلوماتي يمنحك المعرف الرقمي المدني والاجتماعي، وهو خطوة إلزامية لكافة أفراد الأسرة قبل طلب أي دعم."
                  },
                  {
                    "line": 140,
                    "text": "زيارة البوابة › <https://www.rnp.ma/>"
                  },
                  {
                    "line": 141,
                    "text": "تابع زيارتك لبوابتنا"
                  },
                  {
                    "line": 142,
                    "text": "[image: Emblemes] https://maroc.ma/sites/default/files/2024-12/emblemes.png رموز المملكة"
                  },
                  {
                    "line": 143,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%B4%D8%B9%D8%A7%D8%B1%D8%A7%D8%AA>"
                  },
                  {
                    "line": 144,
                    "text": "[image: Parlement] https://maroc.ma/sites/default/files/2024-12/Parlement.png البرلمان"
                  },
                  {
                    "line": 145,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%A8%D8%B1%D9%84%D9%85%D8%A7%D9%86>"
                  },
                  {
                    "line": 146,
                    "text": "[image: Gouvernement 2026] https://maroc.ma/sites/default/files/2026-10/853563635_2833786900349738_2016605686762071615_n.jpg الحكومة"
                  },
                  {
                    "line": 147,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AD%D9%83%D9%88%D9%85%D8%A9>"
                  },
                  {
                    "line": 148,
                    "text": "آخر الأخبار"
                  },
                  {
                    "line": 149,
                    "text": "[image: image Actualité 0] https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/INDH.png.webp?itok=IXS5CHYh طنجة.. اللجنة الإقليمية للمبادرة الوطنية"
                  },
                  {
                    "line": 150,
                    "text": "للتنمية البشرية تحتفي بالشباب حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء 5 نونبر 2026"
                  },
                  {
                    "line": 151,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D9%86%D8%AC%D8%A9-%D8%A7%D9%84%D9%84%D8%AC%D9%86%D8%A9-%D8%A7%D9%84%D8%A5%D9%82%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D9%84%D9%84%D9%85%D8%A8%D8%A7%D8%AF%D8%B1%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D9%86%D9%85%D9%8A%D8%A9-%D8%A7%D9%84%D8%A8%D8%B4%D8%B1%D9%8A%D8%A9-%D8%AA%D8%AD%D8%AA%D9%81%D9%8A-%D8%A8%D8%A7%D9%84%D8%B4%D8%A8%D8%A7%D8%A8-%D8%AD%D8%A7%D9%85%D9%84%D9%8A-%D8%A7%D9%84%D9%85%D8%B4%D8%A7%D8%B1%D9%8A%D8%B9-%D8%A8%D9%85%D9%86%D8%A7%D8%B3%D8%A8%D8%A9-%D8%A7%D9%84%D8%B0%D9%83%D8%B1%D9%89>"
                  },
                  {
                    "line": 152,
                    "text": "[image: image Actualité 1] https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/Taqa.png.webp?itok=V__J4o6o طاقة.. \"طاقة المغرب\" تستكمل التمويل المالي"
                  },
                  {
                    "line": 153,
                    "text": "للمرحلة الأولى من مشروع المزرعة الريحية \"بوجميل\" 5 نونبر 2026"
                  },
                  {
                    "line": 154,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D8%A7%D9%82%D8%A9-%D8%B7%D8%A7%D9%82%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D8%AA%D8%B3%D8%AA%D9%83%D9%85%D9%84-%D8%A7%D9%84%D8%AA%D9%85%D9%88%D9%8A%D9%84-%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A-%D9%84%D9%84%D9%85%D8%B1%D8%AD%D9%84%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%85%D9%86-%D9%85%D8%B4%D8%B1%D9%88%D8%B9-%D8%A7%D9%84%D9%85%D8%B2%D8%B1%D8%B9%D8%A9-%D8%A7%D9%84%D8%B1%D9%8A%D8%AD%D9%8A%D8%A9-%D8%A8%D9%88%D8%AC%D9%85%D9%8A%D9%84>"
                  },
                  {
                    "line": 155,
                    "text": "[image: image Actualité 2] https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/WhatsApp-Image-2026-11-05-at-11.48.00.jpeg.webp?itok=ConosTql الجامعة"
                  },
                  {
                    "line": 156,
                    "text": "الدولية للرباط ومعهد المقاولة العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية 5 نونبر 2026"
                  },
                  {
                    "line": 157,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A9-%D8%A7%D9%84%D8%AF%D9%88%D9%84%D9%8A%D8%A9-%D9%84%D9%84%D8%B1%D8%A8%D8%A7%D8%B7-%D9%88%D9%85%D8%B9%D9%87%D8%AF-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9-%D8%A8%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D9%8A%D8%A8%D8%B1%D9%85%D8%A7%D9%86-%D8%B4%D8%B1%D8%A7%D9%83%D8%A9-%D9%84%D9%84%D9%86%D9%87%D9%88%D8%B6-%D8%A8%D8%AD%D9%83%D8%A7%D9%85%D8%A9-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9>"
                  },
                  {
                    "line": 158,
                    "text": "[image: image Actualité 3] https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/AMMPS.png.webp?itok=eWZ9-2S3 الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp”"
                  },
                  {
                    "line": 159,
                    "text": "لتعزيز المنظومة الوطنية لليقظة الصحية 5 نونبر 2026"
                  },
                  {
                    "line": 160,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D8%B1%D8%B3%D9%85%D9%8A-%D9%84%D9%85%D9%86%D8%B5%D8%AA%D9%8A-%E2%80%9CVigiMobile%E2%80%9D-%D9%88%E2%80%9DVigiUp%E2%80%9D-%D9%84%D8%AA%D8%B9%D8%B2%D9%8A%D8%B2-%D8%A7%D9%84%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D9%8A%D9%82%D8%B8%D8%A9-%D8%A7%D9%84%D8%B5%D8%AD%D9%8A%D8%A9>"
                  },
                  {
                    "line": 161,
                    "text": "[image: image Actualité 4] https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/SM--1-.jpg.webp?itok=hRS_2GgQ بلاغ من الديوان الملكي 4 نونبر 2026"
                  },
                  {
                    "line": 162,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A8%D9%84%D8%A7%D8%BA-%D9%85%D9%86-%D8%A7%D9%84%D8%AF%D9%8A%D9%88%D8%A7%D9%86-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A-12>"
                  },
                  {
                    "line": 163,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg <https://maroc.ma/ar>"
                  },
                  {
                    "line": 164,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 165,
                    "text": "[image] https://maroc.ma/HTML/assets/images/apple-store.png [image: AppStore] https://maroc.ma/sites/default/files/2024-12/Download_on_the_App_Store_Badge_AR_RGB_blk_102417.png"
                  },
                  {
                    "line": 166,
                    "text": "<https://apps.apple.com/us/app/portail-national-du-maroc/id1190551995>"
                  },
                  {
                    "line": 167,
                    "text": "[image: PlayStore] https://maroc.ma/sites/default/files/2024-12/GetItOnGooglePlay_Badge_Web_color_Arabic-o.png <https://play.google.com/store/apps/details?id=ma.maroc.portail>"
                  },
                  {
                    "line": 168,
                    "text": "[image] https://maroc.ma/HTML/assets/images/play-store.png"
                  },
                  {
                    "line": 169,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/mjcc_white.svg <https://mjcc.gov.ma/fr/departements/communication/>"
                  },
                  {
                    "line": 170,
                    "text": "<https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 171,
                    "text": "<https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 172,
                    "text": "<https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 173,
                    "text": "<https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 174,
                    "text": "الشروط العامة للاستخدام <https://maroc.ma/ar/%D8%A7%D9%84%D8%B4%D8%B1%D9%88%D8%B7-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%A7%D8%B3%D8%AA%D8%AE%D8%AF%D8%A7%D9%85>"
                  },
                  {
                    "line": 175,
                    "text": "اتصل بنا <https://maroc.ma/cdn-cgi/l/email-protection#1a7975746e7b796e5a777b68757934777b>"
                  },
                  {
                    "line": 176,
                    "text": "وزارة الشباب والثقافة والتواصل © 2026 -جميع الحقوق محفوظة"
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
  "number": 7,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 39861,
    "output_tokens": 285,
    "total_tokens": 40146,
    "provider_total_tokens": 40146,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 32716,
    "cache_write_input_tokens": 7144
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 5.129573472000629
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "جمعتُ كل البيانات. الآن أُجري الحسابات وأكتب الملفات الثلاثة.\n\n**الحسابات الأساسية:**\n- نمو الوحدات المُعلَن: 6.7٪ [MA-HOUSING-STATISTICS#p1:L94-L95]\n- نمو الوحدات المُعاد حسابه: (99000 − 93000) / 93000 × 100 = 6000/93000 = 6.4516... ≈ 6.45٪\n- الفارق: 6.70 − 6.45 = 0.25 نقطة مئوية\n- نسبة مساهمة الدولة التقريبية: 8 / 41 × 100 = 19.512... ≈ 19.51٪ (الخبر قال \"حوالي 20٪\")"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_K2pbO4yE0cQWiuDkbf7CpM",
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
        "inputTokens": 7144,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 32716,
    "cacheReadInputTokens": 32716,
    "cacheWriteInputTokenCount": 7144,
    "cacheWriteInputTokens": 7144,
    "inputTokens": 1,
    "outputTokens": 285,
    "serverToolUsage": {},
    "totalTokens": 40146
  },
  "metrics": {
    "latencyMs": 4271
  }
}
```

### Model text, verbatim

جمعتُ كل البيانات. الآن أُجري الحسابات وأكتب الملفات الثلاثة.

**الحسابات الأساسية:**
- نمو الوحدات المُعلَن: 6.7٪ [MA-HOUSING-STATISTICS#p1:L94-L95]
- نمو الوحدات المُعاد حسابه: (99000 − 93000) / 93000 × 100 = 6000/93000 = 6.4516... ≈ 6.45٪
- الفارق: 6.70 − 6.45 = 0.25 نقطة مئوية
- نسبة مساهمة الدولة التقريبية: 8 / 41 × 100 = 19.512... ≈ 19.51٪ (الخبر قال "حوالي 20٪")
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
        "text": "جمعتُ كل البيانات. الآن أُجري الحسابات وأكتب الملفات الثلاثة.\n\n**الحسابات الأساسية:**\n- نمو الوحدات المُعلَن: 6.7٪ [MA-HOUSING-STATISTICS#p1:L94-L95]\n- نمو الوحدات المُعاد حسابه: (99000 − 93000) / 93000 × 100 = 6000/93000 = 6.4516... ≈ 6.45٪\n- الفارق: 6.70 − 6.45 = 0.25 نقطة مئوية\n- نسبة مساهمة الدولة التقريبية: 8 / 41 × 100 = 19.512... ≈ 19.51٪ (الخبر قال \"حوالي 20٪\")"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_K2pbO4yE0cQWiuDkbf7CpM",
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
          "toolUseId": "tooluse_K2pbO4yE0cQWiuDkbf7CpM",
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
    "input_tokens": 40183,
    "output_tokens": 3378,
    "total_tokens": 43561,
    "provider_total_tokens": 43561,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 39860,
    "cache_write_input_tokens": 322
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 32.144660656999804
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "toolUse": {
            "input": {
              "request_id": "housing-audit-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"as_of\\\": \\\"2026-05-07\\\",\\n  \\\"publication_date\\\": \\\"2026-05-13\\\",\\n  \\\"beneficiaries\\\": 101521,\\n  \\\"applications\\\": 263000,\\n  \\\"applicants\\\": 214000,\\n  \\\"eligible\\\": 193000,\\n  \\\"women_percent\\\": 47,\\n  \\\"under40_percent\\\": 52,\\n  \\\"abroad_percent\\\": 24,\\n  \\\"reported_units_growth_percent\\\": 6.70,\\n  \\\"recomputed_units_growth_percent\\\": 6.45,\\n  \\\"difference_percentage_points\\\": 0.25,\\n  \\\"approx_state_share_percent\\\": 19.51,\\n  \\\"groups_mutually_exclusive\\\": false,\\n  \\\"exact_group_counts_established\\\": false,\\n  \\\"personal_eligibility_established\\\": false\\n}\\n\"\n  },\n  {\n    \"name\": \"calculations.csv\",\n    \"content\": \"metric,numerator,denominator,result_percent\\nunits_growth,6000,93000,6.45\\nstate_share,8000000000,41000000000,19.51\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# ورقة تدقيق برنامج الدعم المباشر للسكن\\n\\n## المصادر\\n\\n| المصدر | المعرّف | التقاط |\\n|--------|---------|--------|\\n| خبر مجلس المستشارين 13 ماي 2026 | `MA-HOUSING-STATISTICS` | 2026-11-07 UTC |\\n| صفحة الدعم الاجتماعي العامة | `MA-SOCIAL-SUPPORT` | 2026-11-07 UTC |\\n\\n---\\n\\n## 1. تمييز الفئات الرقمية الواردة في الخبر\\n\\n| المفهوم | القيمة المُعلَنة | المرجع |\\n|---------|-----------------|--------|\\n| **المستفيدون** (beneficiaries) | 101 521 | [MA-HOUSING-STATISTICS#p1:L85-L86] |\\n| **الطلبات** (applications) | 263 000 | [MA-HOUSING-STATISTICS#p1:L87-L88] |\\n| **مقدّمو الطلبات** (applicants) | 214 000 | [MA-HOUSING-STATISTICS#p1:L87-L88] |\\n| **المؤهلون** (eligible) | 193 000 | [MA-HOUSING-STATISTICS#p1:L87-L88] |\\n\\n### ملاحظة جوهرية: العلاقة بين الأعداد\\nالخبر يُشير إلى أن 263 000 **طلب** تقدّم بها 214 000 **مواطن**؛ أي أن مقدّم الطلب الواحد قد يكون أودع أكثر من طلب. لا يمكن استنتاج عدد المؤهلين من عدد المستفيدين أو العكس بمعزل عن السياق التفصيلي لكل مرحلة.\\n\\n---\\n\\n## 2. الفئات الديموغرافية ومشكلة التداخل\\n\\n| الفئة | النسبة المُعلَنة | مرجع |\\n|-------|-----------------|------|\\n| النساء | 47 % | [MA-HOUSING-STATISTICS#p1:L89] |\\n| دون 40 سنة | 52 % | [MA-HOUSING-STATISTICS#p1:L89] |\\n| مغاربة المهجر | 24 % | [MA-HOUSING-STATISTICS#p1:L89] |\\n\\n### حدود التحليل الديموغرافي\\n- **التداخل غير محسوم** (`groups_mutually_exclusive: false`): امرأة مقيمة بالخارج وعمرها أقل من 40 سنة تُحتسب في الفئات الثلاث. مجموع النسب (47+52+24 = 123٪) يؤكد وجود تداخل واضح.\\n- الأرقام المطلقة لكل فئة **غير واردة في الخبر** (`exact_group_counts_established: false`)؛ النسب فقط هي ما أُعلن.\\n- لا يُمكن تحويل هذه النسب إلى معايير أهلية فردية (`personal_eligibility_established: false`)؛ هي إحصاءات مجمّعة وصفية.\\n\\n---\\n\\n## 3. نسبة نمو الوحدات السكنية: المُعلَن مقابل المُعاد حسابه\\n\\n### العملية\\n\\n```\\nالمُعلَن:    6.7 %   [MA-HOUSING-STATISTICS#p1:L94-L95]\\n\\nإعادة الحساب:\\n  - من: 93 000 وحدة\\n  - إلى: 99 000 وحدة\\n  - الزيادة: 99 000 − 93 000 = 6 000\\n  - النسبة: 6 000 / 93 000 × 100 = 6.4516...% ≈ 6.45%\\n\\nالفارق: 6.70 − 6.45 = 0.25 نقطة مئوية\\n```\\n\\n### تقييم الاتساق\\nالنسبة المُعلَنة (6.7٪) **لا تتطابق رياضياً** مع الأرقام المطلقة المُقترنة بها (93 000 → 99 000). الحساب الدقيق يُعطي **6.45٪**. الفارق 0.25 نقطة مئوية قد يُعزى إلى:\\n1. تقريب الأرقام المطلقة في الخبر (قد تكون الأرقام الفعلية مختلفة عن 93 000 و99 000 بالضبط).\\n2. خطأ في نسبة البيان الشفهي أو في نقل الخبر.\\n3. استخدام قاعدة حساب مختلفة (كالمتوسط بدل القيمة الأولية).\\n\\n> **حكم التدقيق:** عدم اتساق قابل للتوثيق؛ لا يُصحَّح ضمنياً.\\n\\n---\\n\\n## 4. نسبة مساهمة الدولة التقريبية\\n\\n### العملية\\n\\n```\\nالمُعلَن:    \\\"حوالي 20%\\\"   [MA-HOUSING-STATISTICS#p1:L96]\\n\\nإعادة الحساب:\\n  - مساهمة الدولة: ~8 مليار درهم  [MA-HOUSING-STATISTICS#p1:L96]\\n  - القيمة الإجمالية: >41 مليار درهم [MA-HOUSING-STATISTICS#p1:L95]\\n  - النسبة: 8 / 41 × 100 = 19.512...% ≈ 19.51%\\n```\\n\\n### تقييم الاتساق\\nالنسبة المُعادة حسابها (19.51٪) **متسقة** مع التقريب إلى «حوالي 20٪». استخدام «نحو» و«تجاوزت» يُفيدان أن القيمتين تقريبيتان، وعليه لا تناقض جوهري.\\n\\n> **حكم التدقيق:** متسق ضمن هامش التقريب المُعلَن.\\n\\n---\\n\\n## 5. مقارنة خبر الدعم المباشر للسكن بصفحة الدعم الاجتماعي العامة\\n\\n| المعطى | الخبر (MA-HOUSING-STATISTICS) | الصفحة العامة (MA-SOCIAL-SUPPORT) |\\n|--------|-------------------------------|------------------------------------|\\n| تعريف البرنامج | دعم مباشر للمواطن بديل للدعم للمنعش العقاري | منحة مالية تصل إلى 100 000 درهم لسكن لا يتجاوز 700 000 درهم [MA-SOCIAL-SUPPORT#p1:L109] |\\n| بوابة التحقق | منصة رقمية برقم البطاقة الوطنية | daamsakane.ma [MA-SOCIAL-SUPPORT#p1:L110] |\\n| أرقام المستفيدين | 101 521 (إلى 7 ماي 2026) | لا أرقام مستفيدين في الصفحة العامة |\\n| شروط الأهلية الفردية | غير مفصّلة في الخبر | غير مفصّلة في الصفحة العامة |\\n\\n### حدود صفحة الدعم العامة\\n- الصفحة العامة وصفية وتُحيل إلى مواقع خارجية (daamsakane.ma, anss.gov.ma) ولا تحتوي أرقاماً تشغيلية قابلة للمقارنة المباشرة.\\n- لا تاريخ نشر صريح في أي من الوثيقتين؛ تاريخ الالتقاط (2026-11-07) هو المرجع الزمني الوحيد المتاح.\\n- **اختلاف زمن الرصد والنشر:** الخبر يرصد بيانات بتاريخ 7 ماي 2026 وصدر 13 ماي 2026، فيما الصفحة العامة لا يُعرف تاريخ آخر تحديث لها. مقارنة الأرقام بين المصدرين محدودة الدلالة.\\n\\n---\\n\\n## 6. ملخص نتائج التدقيق\\n\\n| البند | الحكم |\\n|-------|-------|\\n| نسبة نمو الوحدات (6.7٪) مقابل إعادة الحساب (6.45٪) | **عدم اتساق: فارق 0.25 ن.م.** |\\n| نسبة مساهمة الدولة (~20٪) مع 8/41 مليار | **متسق ضمن هامش التقريب** |\\n| الفئات الديموغرافية غير متبادلة الاستثناء | **تداخل مؤكد** |\\n| الأرقام المطلقة للفئات غير مُعلَنة | **لا يمكن اشتقاقها** |\\n| الأهلية الفردية من النسب المجمّعة | **غير مثبتة** |\\n\\n---\\n\\n*أُعدّت هذه الورقة بناءً على النصوص المحفوظة فقط. المراجعة البشرية المستقلة للاستخراج لا تزال معلّقة على كلا المصدرين (human_review_pending: true).*\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_6D6UGNLRF0qnwqdYDNTJ7J",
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
        "inputTokens": 322,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 39860,
    "cacheReadInputTokens": 39860,
    "cacheWriteInputTokenCount": 322,
    "cacheWriteInputTokens": 322,
    "inputTokens": 1,
    "outputTokens": 3378,
    "serverToolUsage": {},
    "totalTokens": 43561
  },
  "metrics": {
    "latencyMs": 31280
  }
}
````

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

````json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "request_id": "housing-audit-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"as_of\\\": \\\"2026-05-07\\\",\\n  \\\"publication_date\\\": \\\"2026-05-13\\\",\\n  \\\"beneficiaries\\\": 101521,\\n  \\\"applications\\\": 263000,\\n  \\\"applicants\\\": 214000,\\n  \\\"eligible\\\": 193000,\\n  \\\"women_percent\\\": 47,\\n  \\\"under40_percent\\\": 52,\\n  \\\"abroad_percent\\\": 24,\\n  \\\"reported_units_growth_percent\\\": 6.70,\\n  \\\"recomputed_units_growth_percent\\\": 6.45,\\n  \\\"difference_percentage_points\\\": 0.25,\\n  \\\"approx_state_share_percent\\\": 19.51,\\n  \\\"groups_mutually_exclusive\\\": false,\\n  \\\"exact_group_counts_established\\\": false,\\n  \\\"personal_eligibility_established\\\": false\\n}\\n\"\n  },\n  {\n    \"name\": \"calculations.csv\",\n    \"content\": \"metric,numerator,denominator,result_percent\\nunits_growth,6000,93000,6.45\\nstate_share,8000000000,41000000000,19.51\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# ورقة تدقيق برنامج الدعم المباشر للسكن\\n\\n## المصادر\\n\\n| المصدر | المعرّف | التقاط |\\n|--------|---------|--------|\\n| خبر مجلس المستشارين 13 ماي 2026 | `MA-HOUSING-STATISTICS` | 2026-11-07 UTC |\\n| صفحة الدعم الاجتماعي العامة | `MA-SOCIAL-SUPPORT` | 2026-11-07 UTC |\\n\\n---\\n\\n## 1. تمييز الفئات الرقمية الواردة في الخبر\\n\\n| المفهوم | القيمة المُعلَنة | المرجع |\\n|---------|-----------------|--------|\\n| **المستفيدون** (beneficiaries) | 101 521 | [MA-HOUSING-STATISTICS#p1:L85-L86] |\\n| **الطلبات** (applications) | 263 000 | [MA-HOUSING-STATISTICS#p1:L87-L88] |\\n| **مقدّمو الطلبات** (applicants) | 214 000 | [MA-HOUSING-STATISTICS#p1:L87-L88] |\\n| **المؤهلون** (eligible) | 193 000 | [MA-HOUSING-STATISTICS#p1:L87-L88] |\\n\\n### ملاحظة جوهرية: العلاقة بين الأعداد\\nالخبر يُشير إلى أن 263 000 **طلب** تقدّم بها 214 000 **مواطن**؛ أي أن مقدّم الطلب الواحد قد يكون أودع أكثر من طلب. لا يمكن استنتاج عدد المؤهلين من عدد المستفيدين أو العكس بمعزل عن السياق التفصيلي لكل مرحلة.\\n\\n---\\n\\n## 2. الفئات الديموغرافية ومشكلة التداخل\\n\\n| الفئة | النسبة المُعلَنة | مرجع |\\n|-------|-----------------|------|\\n| النساء | 47 % | [MA-HOUSING-STATISTICS#p1:L89] |\\n| دون 40 سنة | 52 % | [MA-HOUSING-STATISTICS#p1:L89] |\\n| مغاربة المهجر | 24 % | [MA-HOUSING-STATISTICS#p1:L89] |\\n\\n### حدود التحليل الديموغرافي\\n- **التداخل غير محسوم** (`groups_mutually_exclusive: false`): امرأة مقيمة بالخارج وعمرها أقل من 40 سنة تُحتسب في الفئات الثلاث. مجموع النسب (47+52+24 = 123٪) يؤكد وجود تداخل واضح.\\n- الأرقام المطلقة لكل فئة **غير واردة في الخبر** (`exact_group_counts_established: false`)؛ النسب فقط هي ما أُعلن.\\n- لا يُمكن تحويل هذه النسب إلى معايير أهلية فردية (`personal_eligibility_established: false`)؛ هي إحصاءات مجمّعة وصفية.\\n\\n---\\n\\n## 3. نسبة نمو الوحدات السكنية: المُعلَن مقابل المُعاد حسابه\\n\\n### العملية\\n\\n```\\nالمُعلَن:    6.7 %   [MA-HOUSING-STATISTICS#p1:L94-L95]\\n\\nإعادة الحساب:\\n  - من: 93 000 وحدة\\n  - إلى: 99 000 وحدة\\n  - الزيادة: 99 000 − 93 000 = 6 000\\n  - النسبة: 6 000 / 93 000 × 100 = 6.4516...% ≈ 6.45%\\n\\nالفارق: 6.70 − 6.45 = 0.25 نقطة مئوية\\n```\\n\\n### تقييم الاتساق\\nالنسبة المُعلَنة (6.7٪) **لا تتطابق رياضياً** مع الأرقام المطلقة المُقترنة بها (93 000 → 99 000). الحساب الدقيق يُعطي **6.45٪**. الفارق 0.25 نقطة مئوية قد يُعزى إلى:\\n1. تقريب الأرقام المطلقة في الخبر (قد تكون الأرقام الفعلية مختلفة عن 93 000 و99 000 بالضبط).\\n2. خطأ في نسبة البيان الشفهي أو في نقل الخبر.\\n3. استخدام قاعدة حساب مختلفة (كالمتوسط بدل القيمة الأولية).\\n\\n> **حكم التدقيق:** عدم اتساق قابل للتوثيق؛ لا يُصحَّح ضمنياً.\\n\\n---\\n\\n## 4. نسبة مساهمة الدولة التقريبية\\n\\n### العملية\\n\\n```\\nالمُعلَن:    \\\"حوالي 20%\\\"   [MA-HOUSING-STATISTICS#p1:L96]\\n\\nإعادة الحساب:\\n  - مساهمة الدولة: ~8 مليار درهم  [MA-HOUSING-STATISTICS#p1:L96]\\n  - القيمة الإجمالية: >41 مليار درهم [MA-HOUSING-STATISTICS#p1:L95]\\n  - النسبة: 8 / 41 × 100 = 19.512...% ≈ 19.51%\\n```\\n\\n### تقييم الاتساق\\nالنسبة المُعادة حسابها (19.51٪) **متسقة** مع التقريب إلى «حوالي 20٪». استخدام «نحو» و«تجاوزت» يُفيدان أن القيمتين تقريبيتان، وعليه لا تناقض جوهري.\\n\\n> **حكم التدقيق:** متسق ضمن هامش التقريب المُعلَن.\\n\\n---\\n\\n## 5. مقارنة خبر الدعم المباشر للسكن بصفحة الدعم الاجتماعي العامة\\n\\n| المعطى | الخبر (MA-HOUSING-STATISTICS) | الصفحة العامة (MA-SOCIAL-SUPPORT) |\\n|--------|-------------------------------|------------------------------------|\\n| تعريف البرنامج | دعم مباشر للمواطن بديل للدعم للمنعش العقاري | منحة مالية تصل إلى 100 000 درهم لسكن لا يتجاوز 700 000 درهم [MA-SOCIAL-SUPPORT#p1:L109] |\\n| بوابة التحقق | منصة رقمية برقم البطاقة الوطنية | daamsakane.ma [MA-SOCIAL-SUPPORT#p1:L110] |\\n| أرقام المستفيدين | 101 521 (إلى 7 ماي 2026) | لا أرقام مستفيدين في الصفحة العامة |\\n| شروط الأهلية الفردية | غير مفصّلة في الخبر | غير مفصّلة في الصفحة العامة |\\n\\n### حدود صفحة الدعم العامة\\n- الصفحة العامة وصفية وتُحيل إلى مواقع خارجية (daamsakane.ma, anss.gov.ma) ولا تحتوي أرقاماً تشغيلية قابلة للمقارنة المباشرة.\\n- لا تاريخ نشر صريح في أي من الوثيقتين؛ تاريخ الالتقاط (2026-11-07) هو المرجع الزمني الوحيد المتاح.\\n- **اختلاف زمن الرصد والنشر:** الخبر يرصد بيانات بتاريخ 7 ماي 2026 وصدر 13 ماي 2026، فيما الصفحة العامة لا يُعرف تاريخ آخر تحديث لها. مقارنة الأرقام بين المصدرين محدودة الدلالة.\\n\\n---\\n\\n## 6. ملخص نتائج التدقيق\\n\\n| البند | الحكم |\\n|-------|-------|\\n| نسبة نمو الوحدات (6.7٪) مقابل إعادة الحساب (6.45٪) | **عدم اتساق: فارق 0.25 ن.م.** |\\n| نسبة مساهمة الدولة (~20٪) مع 8/41 مليار | **متسق ضمن هامش التقريب** |\\n| الفئات الديموغرافية غير متبادلة الاستثناء | **تداخل مؤكد** |\\n| الأرقام المطلقة للفئات غير مُعلَنة | **لا يمكن اشتقاقها** |\\n| الأهلية الفردية من النسب المجمّعة | **غير مثبتة** |\\n\\n---\\n\\n*أُعدّت هذه الورقة بناءً على النصوص المحفوظة فقط. المراجعة البشرية المستقلة للاستخراج لا تزال معلّقة على كلا المصدرين (human_review_pending: true).*\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_6D6UGNLRF0qnwqdYDNTJ7J",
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
          "toolUseId": "tooluse_6D6UGNLRF0qnwqdYDNTJ7J",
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
````

### Attempt outcome

```json
{
  "number": 9,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 43655,
    "output_tokens": 2595,
    "total_tokens": 46250,
    "provider_total_tokens": 46250,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 40182,
    "cache_write_input_tokens": 3472
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 18.69259061200046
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
              "expected_revision": 0,
              "request_id": "housing-audit-v1",
              "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"as_of\\\": \\\"2026-05-07\\\",\\n  \\\"publication_date\\\": \\\"2026-05-13\\\",\\n  \\\"beneficiaries\\\": 101521,\\n  \\\"applications\\\": 263000,\\n  \\\"applicants\\\": 214000,\\n  \\\"eligible\\\": 193000,\\n  \\\"women_percent\\\": 47,\\n  \\\"under40_percent\\\": 52,\\n  \\\"abroad_percent\\\": 24,\\n  \\\"reported_units_growth_percent\\\": 6.70,\\n  \\\"recomputed_units_growth_percent\\\": 6.45,\\n  \\\"difference_percentage_points\\\": 0.25,\\n  \\\"approx_state_share_percent\\\": 19.51,\\n  \\\"groups_mutually_exclusive\\\": false,\\n  \\\"exact_group_counts_established\\\": false,\\n  \\\"personal_eligibility_established\\\": false\\n}\\n\"\n  },\n  {\n    \"name\": \"calculations.csv\",\n    \"content\": \"metric,numerator,denominator,result_percent\\nunits_growth,6000,93000,6.45\\nstate_share,8000000000,41000000000,19.51\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# ورقة تدقيق برنامج الدعم المباشر للسكن\\n\\n## المصادر\\n\\n| المصدر | المعرف | التقاط |\\n|--------|---------|--------|\\n| خبر مجلس المستشارين 13 ماي 2026 | MA-HOUSING-STATISTICS | 2026-11-07 UTC |\\n| صفحة الدعم الاجتماعي العامة | MA-SOCIAL-SUPPORT | 2026-11-07 UTC |\\n\\n## 1. تمييز الفئات الرقمية\\n\\n| المفهوم | القيمة | المرجع |\\n|---------|--------|--------|\\n| المستفيدون | 101521 | MA-HOUSING-STATISTICS p1 L85-L86 |\\n| الطلبات | 263000 | MA-HOUSING-STATISTICS p1 L87-L88 |\\n| مقدمو الطلبات | 214000 | MA-HOUSING-STATISTICS p1 L87-L88 |\\n| المؤهلون | 193000 | MA-HOUSING-STATISTICS p1 L87-L88 |\\n\\nالخبر يشير الى ان 263000 طلب تقدم بها 214000 مواطن؛ اي مقدم الطلب الواحد قد اودع اكثر من طلب.\\n\\n## 2. الفئات الديموغرافية وتداخلها\\n\\n| الفئة | النسبة | المرجع |\\n|-------|--------|--------|\\n| النساء | 47% | MA-HOUSING-STATISTICS p1 L89 |\\n| دون 40 سنة | 52% | MA-HOUSING-STATISTICS p1 L89 |\\n| مغاربة المهجر | 24% | MA-HOUSING-STATISTICS p1 L89 |\\n\\nمجموع النسب 47+52+24=123% يؤكد تداخلا واضحا بين الفئات (groups_mutually_exclusive: false).\\nالارقام المطلقة لكل فئة غير واردة (exact_group_counts_established: false).\\nلا يمكن تحويل هذه النسب المجمعة الى معايير اهلية فردية (personal_eligibility_established: false).\\n\\n## 3. نسبة نمو الوحدات: العملية الحسابية\\n\\nالمعلن: 6.7% MA-HOUSING-STATISTICS p1 L94-L95\\n\\nاعادة الحساب:\\n- من: 93000 وحدة\\n- الى: 99000 وحدة\\n- الزيادة: 6000\\n- النسبة: 6000 / 93000 * 100 = 6.4516% تقريبا 6.45%\\n\\nالفارق: 6.70 - 6.45 = 0.25 نقطة مئوية\\n\\nالحدود التقريبية: النسبة المعلنة (6.7%) لا تتطابق رياضيا مع الارقام المطلقة المقترنة بها.\\nالفارق قد يعزى الى تقريب الارقام المطلقة او خطا في نقل الرقم او استخدام قاعدة حساب مختلفة.\\n\\nحكم التدقيق: عدم اتساق قابل للتوثيق بفارق 0.25 نقطة مئوية.\\n\\n## 4. نسبة مساهمة الدولة: العملية الحسابية\\n\\nالمعلن: حوالي 20% MA-HOUSING-STATISTICS p1 L96\\n\\nاعادة الحساب:\\n- مساهمة الدولة: 8 مليار درهم تقريبا MA-HOUSING-STATISTICS p1 L96\\n- القيمة الاجمالية: تجاوزت 41 مليار درهم MA-HOUSING-STATISTICS p1 L95\\n- النسبة: 8 / 41 * 100 = 19.512% تقريبا 19.51%\\n\\nالحدود التقريبية: كلا الرقمين وردا بصيغة تقريبية (نحو، تجاوزت).\\nالنسبة المعادة حسابها (19.51%) متسقة مع تقريب حوالي 20%.\\n\\nحكم التدقيق: متسق ضمن هامش التقريب المعلن.\\n\\n## 5. مقارنة مع صفحة الدعم الاجتماعي العامة\\n\\n| المعطى | الخبر | الصفحة العامة |\\n|--------|-------|---------------|\\n| تعريف البرنامج | دعم مباشر للمواطن بديل للدعم للمنعش العقاري | منحة مالية تصل الى 100000 درهم لسكن لا يتجاوز 700000 درهم MA-SOCIAL-SUPPORT p1 L109 |\\n| بوابة التحقق | منصة رقمية برقم البطاقة الوطنية | daamsakane.ma MA-SOCIAL-SUPPORT p1 L110 |\\n| ارقام المستفيدين | 101521 الى 7 ماي 2026 | لا ارقام في الصفحة العامة |\\n| شروط الاهلية | غير مفصلة | غير مفصلة |\\n\\nحدود صفحة الدعم العامة:\\n- الصفحة وصفية وتحيل لمواقع خارجية ولا تحتوي ارقاما تشغيلية.\\n- لا تاريخ نشر صريح في اي من الوثيقتين؛ تاريخ الالتقاط 2026-11-07 هو المرجع الزمني الوحيد.\\n- اختلاف زمن الرصد والنشر: الخبر يرصد بيانات بتاريخ 7 ماي 2026 وصدر 13 ماي 2026، الصفحة العامة غير مؤرخة.\\n\\n## 6. ملخص نتائج التدقيق\\n\\n| البند | الحكم |\\n|-------|-------|\\n| نسبة نمو الوحدات (6.7%) مقابل اعادة الحساب (6.45%) | عدم اتساق: فارق 0.25 نقطة مئوية |\\n| نسبة مساهمة الدولة (~20%) مع 8/41 مليار | متسق ضمن هامش التقريب |\\n| الفئات الديموغرافية غير متبادلة الاستثناء | تداخل مؤكد |\\n| الارقام المطلقة للفئات غير معلنة | لا يمكن اشتقاقها |\\n| الاهلية الفردية من النسب المجمعة | غير مثبتة |\\n\\nاعدت هذه الورقة بناء على النصوص المحفوظة فقط. المراجعة البشرية المستقلة للاستخراج لا تزال معلقة (human_review_pending: true).\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_AMpg907SDTO8KkUTBW9cBJ",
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
        "inputTokens": 3472,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 40182,
    "cacheReadInputTokens": 40182,
    "cacheWriteInputTokenCount": 3472,
    "cacheWriteInputTokens": 3472,
    "inputTokens": 1,
    "outputTokens": 2595,
    "serverToolUsage": {},
    "totalTokens": 46250
  },
  "metrics": {
    "latencyMs": 17798
  }
}
```

## API call 10

[Full submitted request](api_calls/010.request.json) · [Native provider response](api_calls/010.response.json)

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

17 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "housing-audit-v1",
            "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"as_of\\\": \\\"2026-05-07\\\",\\n  \\\"publication_date\\\": \\\"2026-05-13\\\",\\n  \\\"beneficiaries\\\": 101521,\\n  \\\"applications\\\": 263000,\\n  \\\"applicants\\\": 214000,\\n  \\\"eligible\\\": 193000,\\n  \\\"women_percent\\\": 47,\\n  \\\"under40_percent\\\": 52,\\n  \\\"abroad_percent\\\": 24,\\n  \\\"reported_units_growth_percent\\\": 6.70,\\n  \\\"recomputed_units_growth_percent\\\": 6.45,\\n  \\\"difference_percentage_points\\\": 0.25,\\n  \\\"approx_state_share_percent\\\": 19.51,\\n  \\\"groups_mutually_exclusive\\\": false,\\n  \\\"exact_group_counts_established\\\": false,\\n  \\\"personal_eligibility_established\\\": false\\n}\\n\"\n  },\n  {\n    \"name\": \"calculations.csv\",\n    \"content\": \"metric,numerator,denominator,result_percent\\nunits_growth,6000,93000,6.45\\nstate_share,8000000000,41000000000,19.51\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# ورقة تدقيق برنامج الدعم المباشر للسكن\\n\\n## المصادر\\n\\n| المصدر | المعرف | التقاط |\\n|--------|---------|--------|\\n| خبر مجلس المستشارين 13 ماي 2026 | MA-HOUSING-STATISTICS | 2026-11-07 UTC |\\n| صفحة الدعم الاجتماعي العامة | MA-SOCIAL-SUPPORT | 2026-11-07 UTC |\\n\\n## 1. تمييز الفئات الرقمية\\n\\n| المفهوم | القيمة | المرجع |\\n|---------|--------|--------|\\n| المستفيدون | 101521 | MA-HOUSING-STATISTICS p1 L85-L86 |\\n| الطلبات | 263000 | MA-HOUSING-STATISTICS p1 L87-L88 |\\n| مقدمو الطلبات | 214000 | MA-HOUSING-STATISTICS p1 L87-L88 |\\n| المؤهلون | 193000 | MA-HOUSING-STATISTICS p1 L87-L88 |\\n\\nالخبر يشير الى ان 263000 طلب تقدم بها 214000 مواطن؛ اي مقدم الطلب الواحد قد اودع اكثر من طلب.\\n\\n## 2. الفئات الديموغرافية وتداخلها\\n\\n| الفئة | النسبة | المرجع |\\n|-------|--------|--------|\\n| النساء | 47% | MA-HOUSING-STATISTICS p1 L89 |\\n| دون 40 سنة | 52% | MA-HOUSING-STATISTICS p1 L89 |\\n| مغاربة المهجر | 24% | MA-HOUSING-STATISTICS p1 L89 |\\n\\nمجموع النسب 47+52+24=123% يؤكد تداخلا واضحا بين الفئات (groups_mutually_exclusive: false).\\nالارقام المطلقة لكل فئة غير واردة (exact_group_counts_established: false).\\nلا يمكن تحويل هذه النسب المجمعة الى معايير اهلية فردية (personal_eligibility_established: false).\\n\\n## 3. نسبة نمو الوحدات: العملية الحسابية\\n\\nالمعلن: 6.7% MA-HOUSING-STATISTICS p1 L94-L95\\n\\nاعادة الحساب:\\n- من: 93000 وحدة\\n- الى: 99000 وحدة\\n- الزيادة: 6000\\n- النسبة: 6000 / 93000 * 100 = 6.4516% تقريبا 6.45%\\n\\nالفارق: 6.70 - 6.45 = 0.25 نقطة مئوية\\n\\nالحدود التقريبية: النسبة المعلنة (6.7%) لا تتطابق رياضيا مع الارقام المطلقة المقترنة بها.\\nالفارق قد يعزى الى تقريب الارقام المطلقة او خطا في نقل الرقم او استخدام قاعدة حساب مختلفة.\\n\\nحكم التدقيق: عدم اتساق قابل للتوثيق بفارق 0.25 نقطة مئوية.\\n\\n## 4. نسبة مساهمة الدولة: العملية الحسابية\\n\\nالمعلن: حوالي 20% MA-HOUSING-STATISTICS p1 L96\\n\\nاعادة الحساب:\\n- مساهمة الدولة: 8 مليار درهم تقريبا MA-HOUSING-STATISTICS p1 L96\\n- القيمة الاجمالية: تجاوزت 41 مليار درهم MA-HOUSING-STATISTICS p1 L95\\n- النسبة: 8 / 41 * 100 = 19.512% تقريبا 19.51%\\n\\nالحدود التقريبية: كلا الرقمين وردا بصيغة تقريبية (نحو، تجاوزت).\\nالنسبة المعادة حسابها (19.51%) متسقة مع تقريب حوالي 20%.\\n\\nحكم التدقيق: متسق ضمن هامش التقريب المعلن.\\n\\n## 5. مقارنة مع صفحة الدعم الاجتماعي العامة\\n\\n| المعطى | الخبر | الصفحة العامة |\\n|--------|-------|---------------|\\n| تعريف البرنامج | دعم مباشر للمواطن بديل للدعم للمنعش العقاري | منحة مالية تصل الى 100000 درهم لسكن لا يتجاوز 700000 درهم MA-SOCIAL-SUPPORT p1 L109 |\\n| بوابة التحقق | منصة رقمية برقم البطاقة الوطنية | daamsakane.ma MA-SOCIAL-SUPPORT p1 L110 |\\n| ارقام المستفيدين | 101521 الى 7 ماي 2026 | لا ارقام في الصفحة العامة |\\n| شروط الاهلية | غير مفصلة | غير مفصلة |\\n\\nحدود صفحة الدعم العامة:\\n- الصفحة وصفية وتحيل لمواقع خارجية ولا تحتوي ارقاما تشغيلية.\\n- لا تاريخ نشر صريح في اي من الوثيقتين؛ تاريخ الالتقاط 2026-11-07 هو المرجع الزمني الوحيد.\\n- اختلاف زمن الرصد والنشر: الخبر يرصد بيانات بتاريخ 7 ماي 2026 وصدر 13 ماي 2026، الصفحة العامة غير مؤرخة.\\n\\n## 6. ملخص نتائج التدقيق\\n\\n| البند | الحكم |\\n|-------|-------|\\n| نسبة نمو الوحدات (6.7%) مقابل اعادة الحساب (6.45%) | عدم اتساق: فارق 0.25 نقطة مئوية |\\n| نسبة مساهمة الدولة (~20%) مع 8/41 مليار | متسق ضمن هامش التقريب |\\n| الفئات الديموغرافية غير متبادلة الاستثناء | تداخل مؤكد |\\n| الارقام المطلقة للفئات غير معلنة | لا يمكن اشتقاقها |\\n| الاهلية الفردية من النسب المجمعة | غير مثبتة |\\n\\nاعدت هذه الورقة بناء على النصوص المحفوظة فقط. المراجعة البشرية المستقلة للاستخراج لا تزال معلقة (human_review_pending: true).\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_AMpg907SDTO8KkUTBW9cBJ",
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
          "toolUseId": "tooluse_AMpg907SDTO8KkUTBW9cBJ",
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
    "input_tokens": 46344,
    "output_tokens": 1753,
    "total_tokens": 48097,
    "provider_total_tokens": 48097,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 43654,
    "cache_write_input_tokens": 2689
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 18.652009741000256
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
              "expected_revision": 0,
              "request_id": "housing-audit-v1",
              "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\\"as_of\\\":\\\"2026-05-07\\\",\\\"publication_date\\\":\\\"2026-05-13\\\",\\\"beneficiaries\\\":101521,\\\"applications\\\":263000,\\\"applicants\\\":214000,\\\"eligible\\\":193000,\\\"women_percent\\\":47,\\\"under40_percent\\\":52,\\\"abroad_percent\\\":24,\\\"reported_units_growth_percent\\\":6.70,\\\"recomputed_units_growth_percent\\\":6.45,\\\"difference_percentage_points\\\":0.25,\\\"approx_state_share_percent\\\":19.51,\\\"groups_mutually_exclusive\\\":false,\\\"exact_group_counts_established\\\":false,\\\"personal_eligibility_established\\\":false}\"\n  },\n  {\n    \"name\": \"calculations.csv\",\n    \"content\": \"metric,numerator,denominator,result_percent\\nunits_growth,6000,93000,6.45\\nstate_share,8000000000,41000000000,19.51\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# Audit Sheet - Housing Direct Support Programme\\n\\n## Sources\\n- News article (MA-HOUSING-STATISTICS): captured 2026-11-07 UTC, reported on session of 12 May 2026, published 13 May 2026\\n- General social support page (MA-SOCIAL-SUPPORT): captured 2026-11-07 UTC, no explicit publication date\\n\\n## Section 1 - Key figures and their definitions\\n\\nBeneficiaries: 101521 (persons whose living conditions improved to 7 May 2026) [MA-HOUSING-STATISTICS p1 L85-L86]\\nApplications: 263000 (total applications filed) [MA-HOUSING-STATISTICS p1 L87-L88]\\nApplicants: 214000 (distinct citizens who filed) [MA-HOUSING-STATISTICS p1 L87-L88]\\nEligible: 193000 (qualified for benefit) [MA-HOUSING-STATISTICS p1 L87-L88]\\n\\nNote: applications > applicants because one citizen may file more than one application.\\nFunnel: applicants 214000 > eligible 193000 > beneficiaries 101521.\\n\\n## Section 2 - Demographic shares and overlap\\n\\nWomen: 47% of beneficiaries [MA-HOUSING-STATISTICS p1 L89]\\nUnder 40 years: 52% of beneficiaries [MA-HOUSING-STATISTICS p1 L89]\\nMoroccan residents abroad: 24% of beneficiaries [MA-HOUSING-STATISTICS p1 L89]\\n\\nSum = 47+52+24 = 123%; overlap is confirmed (groups_mutually_exclusive=false).\\nAbsolute counts per group are not stated (exact_group_counts_established=false).\\nAggregate percentages cannot be converted to individual eligibility criteria (personal_eligibility_established=false).\\n\\n## Section 3 - Units growth percentage: operation and bounds\\n\\nReported: 6.7% [MA-HOUSING-STATISTICS p1 L94-L95]\\nBase: 93000 units; End: 99000 units\\nDelta: 99000 - 93000 = 6000\\nRecomputed: 6000 / 93000 * 100 = 6.4516... rounded to 6.45%\\nDifference: 6.70 - 6.45 = 0.25 percentage points (reported minus recomputed)\\n\\nBounds note: both absolute figures (93000, 99000) are round and may themselves be approximations. If actual base were ~89180 then 6.7% would be exact. The 0.25 pp gap may reflect rounding of absolutes, a transcription error, or a different computation base. The inconsistency is documentable; no silent correction is applied.\\n\\n## Section 4 - State share percentage: operation and bounds\\n\\nReported: approximately 20% [MA-HOUSING-STATISTICS p1 L96]\\nState contribution: approximately 8 billion MAD [MA-HOUSING-STATISTICS p1 L96]\\nTotal transaction value: exceeded 41 billion MAD [MA-HOUSING-STATISTICS p1 L95]\\nRecomputed: 8 / 41 * 100 = 19.512...% rounded to 19.51%\\n\\nBounds note: both inputs are approximate (nahu = about; tajawazat = exceeded). The recomputed value 19.51% is consistent with the stated rounding to approximately 20%. No inconsistency.\\n\\n## Section 5 - Comparison with general social support page\\n\\nThe general page describes the programme as a grant up to 100000 MAD for a primary residence not exceeding 700000 MAD [MA-SOCIAL-SUPPORT p1 L109]. It links to daamsakane.ma for further information [MA-SOCIAL-SUPPORT p1 L110]. No operational figures (beneficiaries, applications, eligible) appear in the general page.\\n\\nLimitations of the general page:\\n- Descriptive only; operational statistics absent.\\n- No explicit publication or last-updated date; capture date 2026-11-07 is the only temporal anchor.\\n- The general page covers a family of programmes (ASD, disability support, widows support, disaster relief, AMO health cover) [MA-SOCIAL-SUPPORT p1 L77-L110]; the news article covers only housing direct support.\\n- Individual eligibility criteria are not specified in either source.\\n\\n## Section 6 - Observation time vs publication time\\n\\nThe news article reports data as of 7 May 2026 [MA-HOUSING-STATISTICS p1 L84-L85], was presented to parliament on 12 May 2026 [MA-HOUSING-STATISTICS p1 L85], and was published 13 May 2026 [MA-HOUSING-STATISTICS p1 L84]. The general page has no dated statistics. Direct numerical comparison between the two sources is therefore limited in meaning.\\n\\n## Section 7 - Audit summary\\n\\n| Item | Finding |\\n|------|---------|\\n| Units growth 6.7% vs recomputed 6.45% | Inconsistent: gap 0.25 pp (reported minus recomputed) |\\n| State share ~20% with 8/41 billion | Consistent within stated approximation margin |\\n| Demographic groups mutually exclusive | False; confirmed overlap (sum 123%) |\\n| Absolute group counts established | False; percentages only |\\n| Individual eligibility from aggregate percentages | False; not established |\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_5d2KC6eLFiQ1qkaxnkGdEr",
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
        "inputTokens": 2689,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 43654,
    "cacheReadInputTokens": 43654,
    "cacheWriteInputTokenCount": 2689,
    "cacheWriteInputTokens": 2689,
    "inputTokens": 1,
    "outputTokens": 1753,
    "serverToolUsage": {},
    "totalTokens": 48097
  },
  "metrics": {
    "latencyMs": 17735
  }
}
```

## API call 11

[Full submitted request](api_calls/011.request.json) · [Native provider response](api_calls/011.response.json)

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

19 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "housing-audit-v1",
            "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\\"as_of\\\":\\\"2026-05-07\\\",\\\"publication_date\\\":\\\"2026-05-13\\\",\\\"beneficiaries\\\":101521,\\\"applications\\\":263000,\\\"applicants\\\":214000,\\\"eligible\\\":193000,\\\"women_percent\\\":47,\\\"under40_percent\\\":52,\\\"abroad_percent\\\":24,\\\"reported_units_growth_percent\\\":6.70,\\\"recomputed_units_growth_percent\\\":6.45,\\\"difference_percentage_points\\\":0.25,\\\"approx_state_share_percent\\\":19.51,\\\"groups_mutually_exclusive\\\":false,\\\"exact_group_counts_established\\\":false,\\\"personal_eligibility_established\\\":false}\"\n  },\n  {\n    \"name\": \"calculations.csv\",\n    \"content\": \"metric,numerator,denominator,result_percent\\nunits_growth,6000,93000,6.45\\nstate_share,8000000000,41000000000,19.51\\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# Audit Sheet - Housing Direct Support Programme\\n\\n## Sources\\n- News article (MA-HOUSING-STATISTICS): captured 2026-11-07 UTC, reported on session of 12 May 2026, published 13 May 2026\\n- General social support page (MA-SOCIAL-SUPPORT): captured 2026-11-07 UTC, no explicit publication date\\n\\n## Section 1 - Key figures and their definitions\\n\\nBeneficiaries: 101521 (persons whose living conditions improved to 7 May 2026) [MA-HOUSING-STATISTICS p1 L85-L86]\\nApplications: 263000 (total applications filed) [MA-HOUSING-STATISTICS p1 L87-L88]\\nApplicants: 214000 (distinct citizens who filed) [MA-HOUSING-STATISTICS p1 L87-L88]\\nEligible: 193000 (qualified for benefit) [MA-HOUSING-STATISTICS p1 L87-L88]\\n\\nNote: applications > applicants because one citizen may file more than one application.\\nFunnel: applicants 214000 > eligible 193000 > beneficiaries 101521.\\n\\n## Section 2 - Demographic shares and overlap\\n\\nWomen: 47% of beneficiaries [MA-HOUSING-STATISTICS p1 L89]\\nUnder 40 years: 52% of beneficiaries [MA-HOUSING-STATISTICS p1 L89]\\nMoroccan residents abroad: 24% of beneficiaries [MA-HOUSING-STATISTICS p1 L89]\\n\\nSum = 47+52+24 = 123%; overlap is confirmed (groups_mutually_exclusive=false).\\nAbsolute counts per group are not stated (exact_group_counts_established=false).\\nAggregate percentages cannot be converted to individual eligibility criteria (personal_eligibility_established=false).\\n\\n## Section 3 - Units growth percentage: operation and bounds\\n\\nReported: 6.7% [MA-HOUSING-STATISTICS p1 L94-L95]\\nBase: 93000 units; End: 99000 units\\nDelta: 99000 - 93000 = 6000\\nRecomputed: 6000 / 93000 * 100 = 6.4516... rounded to 6.45%\\nDifference: 6.70 - 6.45 = 0.25 percentage points (reported minus recomputed)\\n\\nBounds note: both absolute figures (93000, 99000) are round and may themselves be approximations. If actual base were ~89180 then 6.7% would be exact. The 0.25 pp gap may reflect rounding of absolutes, a transcription error, or a different computation base. The inconsistency is documentable; no silent correction is applied.\\n\\n## Section 4 - State share percentage: operation and bounds\\n\\nReported: approximately 20% [MA-HOUSING-STATISTICS p1 L96]\\nState contribution: approximately 8 billion MAD [MA-HOUSING-STATISTICS p1 L96]\\nTotal transaction value: exceeded 41 billion MAD [MA-HOUSING-STATISTICS p1 L95]\\nRecomputed: 8 / 41 * 100 = 19.512...% rounded to 19.51%\\n\\nBounds note: both inputs are approximate (nahu = about; tajawazat = exceeded). The recomputed value 19.51% is consistent with the stated rounding to approximately 20%. No inconsistency.\\n\\n## Section 5 - Comparison with general social support page\\n\\nThe general page describes the programme as a grant up to 100000 MAD for a primary residence not exceeding 700000 MAD [MA-SOCIAL-SUPPORT p1 L109]. It links to daamsakane.ma for further information [MA-SOCIAL-SUPPORT p1 L110]. No operational figures (beneficiaries, applications, eligible) appear in the general page.\\n\\nLimitations of the general page:\\n- Descriptive only; operational statistics absent.\\n- No explicit publication or last-updated date; capture date 2026-11-07 is the only temporal anchor.\\n- The general page covers a family of programmes (ASD, disability support, widows support, disaster relief, AMO health cover) [MA-SOCIAL-SUPPORT p1 L77-L110]; the news article covers only housing direct support.\\n- Individual eligibility criteria are not specified in either source.\\n\\n## Section 6 - Observation time vs publication time\\n\\nThe news article reports data as of 7 May 2026 [MA-HOUSING-STATISTICS p1 L84-L85], was presented to parliament on 12 May 2026 [MA-HOUSING-STATISTICS p1 L85], and was published 13 May 2026 [MA-HOUSING-STATISTICS p1 L84]. The general page has no dated statistics. Direct numerical comparison between the two sources is therefore limited in meaning.\\n\\n## Section 7 - Audit summary\\n\\n| Item | Finding |\\n|------|---------|\\n| Units growth 6.7% vs recomputed 6.45% | Inconsistent: gap 0.25 pp (reported minus recomputed) |\\n| State share ~20% with 8/41 billion | Consistent within stated approximation margin |\\n| Demographic groups mutually exclusive | False; confirmed overlap (sum 123%) |\\n| Absolute group counts established | False; percentages only |\\n| Individual eligibility from aggregate percentages | False; not established |\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_5d2KC6eLFiQ1qkaxnkGdEr",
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
          "toolUseId": "tooluse_5d2KC6eLFiQ1qkaxnkGdEr",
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
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 48194,
    "output_tokens": 176,
    "total_tokens": 48370,
    "provider_total_tokens": 48370,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 46343,
    "cache_write_input_tokens": 1850
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.000700477999999
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أحاول بملفين فقط أولاً لتشخيص المشكلة:"
        },
        {
          "toolUse": {
            "input": {
              "expected_revision": 0,
              "request_id": "housing-audit-test1",
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\"as_of\":\"2026-05-07\"}"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_a6NSA0QytI1TDwOlQGjkJA",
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
        "inputTokens": 1850,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 46343,
    "cacheReadInputTokens": 46343,
    "cacheWriteInputTokenCount": 1850,
    "cacheWriteInputTokens": 1850,
    "inputTokens": 1,
    "outputTokens": 176,
    "serverToolUsage": {},
    "totalTokens": 48370
  },
  "metrics": {
    "latencyMs": 2111
  }
}
```

### Model text, verbatim

أحاول بملفين فقط أولاً لتشخيص المشكلة:
## API call 12

[Full submitted request](api_calls/012.request.json) · [Native provider response](api_calls/012.response.json)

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

21 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "أحاول بملفين فقط أولاً لتشخيص المشكلة:"
      },
      {
        "toolUse": {
          "input": {
            "expected_revision": 0,
            "request_id": "housing-audit-test1",
            "texts": [
              {
                "name": "result.json",
                "content": "{\"as_of\":\"2026-05-07\"}"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_a6NSA0QytI1TDwOlQGjkJA",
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
          "toolUseId": "tooluse_a6NSA0QytI1TDwOlQGjkJA",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "eccd08d21b9b9728e4e7b7657ba64836dddba6c264d17d82d30880846d11ba16",
                    "bytes": 22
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
  "number": 12,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 48473,
    "output_tokens": 1371,
    "total_tokens": 49844,
    "provider_total_tokens": 49844,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 48193,
    "cache_write_input_tokens": 279
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 9.863549752999461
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
              "copies": [],
              "expected_revision": 1,
              "request_id": "housing-audit-v2",
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\"as_of\":\"2026-05-07\",\"publication_date\":\"2026-05-13\",\"beneficiaries\":101521,\"applications\":263000,\"applicants\":214000,\"eligible\":193000,\"women_percent\":47,\"under40_percent\":52,\"abroad_percent\":24,\"reported_units_growth_percent\":6.70,\"recomputed_units_growth_percent\":6.45,\"difference_percentage_points\":0.25,\"approx_state_share_percent\":19.51,\"groups_mutually_exclusive\":false,\"exact_group_counts_established\":false,\"personal_eligibility_established\":false}"
                },
                {
                  "name": "calculations.csv",
                  "content": "metric,numerator,denominator,result_percent\nunits_growth,6000,93000,6.45\nstate_share,8000000000,41000000000,19.51"
                },
                {
                  "name": "review.txt",
                  "content": "AUDIT SHEET - Housing Direct Support Programme\n\nSOURCES\nMA-HOUSING-STATISTICS: news article 13 May 2026, session 12 May 2026, data as of 7 May 2026.\nMA-SOCIAL-SUPPORT: general social support page, no explicit date.\n\nSECTION 1 - KEY FIGURES\nbenefit. 101521 [L85-L86] - persons whose conditions improved to 7 May 2026\napplications 263000 [L87-L88] - total applications filed\napplicants  214000 [L87-L88] - distinct citizens who filed\neligible    193000 [L87-L88] - qualified for benefit\n\nNote: applications > applicants because one citizen may file multiple applications.\nFunnel order: applicants 214000 > eligible 193000 > beneficiaries 101521.\n\nSECTION 2 - DEMOGRAPHIC SHARES AND OVERLAP\nwomen        47% [L89]\nunder_40     52% [L89]\nabroad       24% [L89]\nSum = 123% confirms overlap (groups_mutually_exclusive=false).\nAbsolute counts per group not stated (exact_group_counts_established=false).\nAggregate pct cannot become individual eligibility (personal_eligibility_established=false).\n\nSECTION 3 - UNITS GROWTH: OPERATION AND BOUNDS\nReported: 6.7% [L94-L95]\nBase 93000, End 99000, Delta 6000\n6000 / 93000 * 100 = 6.4516% => 6.45%\ndifference_percentage_points = 6.70 - 6.45 = 0.25 (reported minus recomputed)\n\nBounds: both absolutes are round and may themselves be approximations.\nA base of ~89179 would produce exactly 6.7%. The 0.25 pp gap may reflect\nrounding of absolutes, a transcription error, or a different computation base.\nNo silent correction applied.\n\nSECTION 4 - STATE SHARE: OPERATION AND BOUNDS\nReported: approximately 20% [L96]\nState contrib: approximately 8 billion MAD [L96]\nTotal value: exceeded 41 billion MAD [L95]\n8 / 41 * 100 = 19.512% => 19.51%\nBoth inputs qualified as approximate (nahu / tajawazat).\nRecomputed 19.51% is consistent with stated rounding to approximately 20%.\n\nSECTION 5 - COMPARISON WITH GENERAL SOCIAL SUPPORT PAGE\nGeneral page [MA-SOCIAL-SUPPORT L109]: grant up to 100000 MAD for home <= 700000 MAD.\nGeneral page [MA-SOCIAL-SUPPORT L110]: links to daamsakane.ma.\nGeneral page contains no operational statistics (beneficiaries, applications, eligible).\nGeneral page covers multiple programmes: ASD, disability, widows, disaster, AMO [L77-L110].\nIndividual eligibility criteria not specified in either source.\n\nSECTION 6 - OBSERVATION TIME VS PUBLICATION TIME\nNews: data as of 7 May 2026 [L84-L85], presented to parliament 12 May [L85], published 13 May [L84].\nGeneral page: no dated statistics; capture date 2026-11-07 only temporal anchor.\nDirect numerical comparison between the two sources is limited in meaning.\n\nSECTION 7 - AUDIT SUMMARY\nUnits growth 6.7% vs recomputed 6.45%: INCONSISTENT gap 0.25 pp\nState share ~20% with 8/41 billion: CONSISTENT within approximation margin\nDemographic groups mutually exclusive: FALSE (sum 123%)\nAbsolute group counts established: FALSE\nIndividual eligibility from aggregate pct: FALSE\n"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_MseMhbUIUBpUd7xE1WISYf",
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
        "inputTokens": 279,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 48193,
    "cacheReadInputTokens": 48193,
    "cacheWriteInputTokenCount": 279,
    "cacheWriteInputTokens": 279,
    "inputTokens": 1,
    "outputTokens": 1371,
    "serverToolUsage": {},
    "totalTokens": 49844
  },
  "metrics": {
    "latencyMs": 8844
  }
}
```

## API call 13

[Full submitted request](api_calls/013.request.json) · [Native provider response](api_calls/013.response.json)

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

23 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "request_id": "housing-audit-v2",
            "texts": [
              {
                "name": "result.json",
                "content": "{\"as_of\":\"2026-05-07\",\"publication_date\":\"2026-05-13\",\"beneficiaries\":101521,\"applications\":263000,\"applicants\":214000,\"eligible\":193000,\"women_percent\":47,\"under40_percent\":52,\"abroad_percent\":24,\"reported_units_growth_percent\":6.70,\"recomputed_units_growth_percent\":6.45,\"difference_percentage_points\":0.25,\"approx_state_share_percent\":19.51,\"groups_mutually_exclusive\":false,\"exact_group_counts_established\":false,\"personal_eligibility_established\":false}"
              },
              {
                "name": "calculations.csv",
                "content": "metric,numerator,denominator,result_percent\nunits_growth,6000,93000,6.45\nstate_share,8000000000,41000000000,19.51"
              },
              {
                "name": "review.txt",
                "content": "AUDIT SHEET - Housing Direct Support Programme\n\nSOURCES\nMA-HOUSING-STATISTICS: news article 13 May 2026, session 12 May 2026, data as of 7 May 2026.\nMA-SOCIAL-SUPPORT: general social support page, no explicit date.\n\nSECTION 1 - KEY FIGURES\nbenefit. 101521 [L85-L86] - persons whose conditions improved to 7 May 2026\napplications 263000 [L87-L88] - total applications filed\napplicants  214000 [L87-L88] - distinct citizens who filed\neligible    193000 [L87-L88] - qualified for benefit\n\nNote: applications > applicants because one citizen may file multiple applications.\nFunnel order: applicants 214000 > eligible 193000 > beneficiaries 101521.\n\nSECTION 2 - DEMOGRAPHIC SHARES AND OVERLAP\nwomen        47% [L89]\nunder_40     52% [L89]\nabroad       24% [L89]\nSum = 123% confirms overlap (groups_mutually_exclusive=false).\nAbsolute counts per group not stated (exact_group_counts_established=false).\nAggregate pct cannot become individual eligibility (personal_eligibility_established=false).\n\nSECTION 3 - UNITS GROWTH: OPERATION AND BOUNDS\nReported: 6.7% [L94-L95]\nBase 93000, End 99000, Delta 6000\n6000 / 93000 * 100 = 6.4516% => 6.45%\ndifference_percentage_points = 6.70 - 6.45 = 0.25 (reported minus recomputed)\n\nBounds: both absolutes are round and may themselves be approximations.\nA base of ~89179 would produce exactly 6.7%. The 0.25 pp gap may reflect\nrounding of absolutes, a transcription error, or a different computation base.\nNo silent correction applied.\n\nSECTION 4 - STATE SHARE: OPERATION AND BOUNDS\nReported: approximately 20% [L96]\nState contrib: approximately 8 billion MAD [L96]\nTotal value: exceeded 41 billion MAD [L95]\n8 / 41 * 100 = 19.512% => 19.51%\nBoth inputs qualified as approximate (nahu / tajawazat).\nRecomputed 19.51% is consistent with stated rounding to approximately 20%.\n\nSECTION 5 - COMPARISON WITH GENERAL SOCIAL SUPPORT PAGE\nGeneral page [MA-SOCIAL-SUPPORT L109]: grant up to 100000 MAD for home <= 700000 MAD.\nGeneral page [MA-SOCIAL-SUPPORT L110]: links to daamsakane.ma.\nGeneral page contains no operational statistics (beneficiaries, applications, eligible).\nGeneral page covers multiple programmes: ASD, disability, widows, disaster, AMO [L77-L110].\nIndividual eligibility criteria not specified in either source.\n\nSECTION 6 - OBSERVATION TIME VS PUBLICATION TIME\nNews: data as of 7 May 2026 [L84-L85], presented to parliament 12 May [L85], published 13 May [L84].\nGeneral page: no dated statistics; capture date 2026-11-07 only temporal anchor.\nDirect numerical comparison between the two sources is limited in meaning.\n\nSECTION 7 - AUDIT SUMMARY\nUnits growth 6.7% vs recomputed 6.45%: INCONSISTENT gap 0.25 pp\nState share ~20% with 8/41 billion: CONSISTENT within approximation margin\nDemographic groups mutually exclusive: FALSE (sum 123%)\nAbsolute group counts established: FALSE\nIndividual eligibility from aggregate pct: FALSE\n"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_MseMhbUIUBpUd7xE1WISYf",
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
          "toolUseId": "tooluse_MseMhbUIUBpUd7xE1WISYf",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/calculations.csv",
                    "sha256": "98a720bfd8218094b5ad5dacb2cd098ac6791cf17c4eb5a53655f433d58649b7",
                    "bytes": 113
                  },
                  {
                    "path": "bundle/revision-2/result.json",
                    "sha256": "578fec418b70a8ff7a27194ea7f2ea18f2d0e12d12efa675d364214e047cbde1",
                    "bytes": 458
                  },
                  {
                    "path": "bundle/revision-2/review.txt",
                    "sha256": "8ac3e988dbc9b28b01b74fa03f42e7f6205adbce10438a4fc7f59b950a689f66",
                    "bytes": 2875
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
  "number": 13,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 50059,
    "output_tokens": 83,
    "total_tokens": 50142,
    "provider_total_tokens": 50142,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 48472,
    "cache_write_input_tokens": 1586
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2845354430000953
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة بنجاح. أفحص الملفات للتأكد:"
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-2/result.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_BRE5p96tfZw9gK9RjSbnbc",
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
        "inputTokens": 1586,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 48472,
    "cacheReadInputTokens": 48472,
    "cacheWriteInputTokenCount": 1586,
    "cacheWriteInputTokens": 1586,
    "inputTokens": 1,
    "outputTokens": 83,
    "serverToolUsage": {},
    "totalTokens": 50142
  },
  "metrics": {
    "latencyMs": 1521
  }
}
```

### Model text, verbatim

الحزمة محفوظة بنجاح. أفحص الملفات للتأكد:
## API call 14

[Full submitted request](api_calls/014.request.json) · [Native provider response](api_calls/014.response.json)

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

25 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "الحزمة محفوظة بنجاح. أفحص الملفات للتأكد:"
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-2/result.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_BRE5p96tfZw9gK9RjSbnbc",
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
          "toolUseId": "tooluse_BRE5p96tfZw9gK9RjSbnbc",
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
                        "sha256": "eccd08d21b9b9728e4e7b7657ba64836dddba6c264d17d82d30880846d11ba16",
                        "bytes": 22
                      }
                    ]
                  },
                  {
                    "revision": 2,
                    "directory": "bundle/revision-2",
                    "files": [
                      {
                        "path": "bundle/revision-2/calculations.csv",
                        "sha256": "98a720bfd8218094b5ad5dacb2cd098ac6791cf17c4eb5a53655f433d58649b7",
                        "bytes": 113
                      },
                      {
                        "path": "bundle/revision-2/result.json",
                        "sha256": "578fec418b70a8ff7a27194ea7f2ea18f2d0e12d12efa675d364214e047cbde1",
                        "bytes": 458
                      },
                      {
                        "path": "bundle/revision-2/review.txt",
                        "sha256": "8ac3e988dbc9b28b01b74fa03f42e7f6205adbce10438a4fc7f59b950a689f66",
                        "bytes": 2875
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-2/result.json",
                "content": "{\"as_of\":\"2026-05-07\",\"publication_date\":\"2026-05-13\",\"beneficiaries\":101521,\"applications\":263000,\"applicants\":214000,\"eligible\":193000,\"women_percent\":47,\"under40_percent\":52,\"abroad_percent\":24,\"reported_units_growth_percent\":6.70,\"recomputed_units_growth_percent\":6.45,\"difference_percentage_points\":0.25,\"approx_state_share_percent\":19.51,\"groups_mutually_exclusive\":false,\"exact_group_counts_established\":false,\"personal_eligibility_established\":false}"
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
    "input_tokens": 50622,
    "output_tokens": 2283,
    "total_tokens": 52905,
    "provider_total_tokens": 52905,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 50058,
    "cache_write_input_tokens": 563
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 22.179055802999756
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة مكتملة ومحفوظة. إليك التقرير الشامل:\n\n---\n\n## ✅ الملفات المحفوظة — المراجعة 2\n\n| الملف | المسار المحلي | الحجم |\n|-------|--------------|-------|\n| `result.json` | `bundle/revision-2/result.json` | 458 بايت |\n| `calculations.csv` | `bundle/revision-2/calculations.csv` | 113 بايت |\n| `review.txt` | `bundle/revision-2/review.txt` | 2875 بايت |\n\n---\n\n## ورقة التدقيق — النتائج التفصيلية\n\n### § 1 — تمييز الأعداد الأربعة\n\n| المفهوم | القيمة | المصدر |\n|---------|--------|--------|\n| **المستفيدون** | 101 521 | [MA-HOUSING-STATISTICS#p1:L85-L86] |\n| **الطلبات** | 263 000 | [MA-HOUSING-STATISTICS#p1:L87-L88] |\n| **مقدّمو الطلبات** | 214 000 | [MA-HOUSING-STATISTICS#p1:L87-L88] |\n| **المؤهلون** | 193 000 | [MA-HOUSING-STATISTICS#p1:L87-L88] |\n\n**الفارق الجوهري:** الطلبات (263 000) > مقدمو الطلبات (214 000)، ما يعني أن المواطن الواحد قد يكون قدّم أكثر من طلب. القمع: مقدمون 214 000 → مؤهلون 193 000 → مستفيدون 101 521. لا يمكن استعمال أيٍّ من هذه الأرقام مكان الآخر.\n\n---\n\n### § 2 — الفئات الديموغرافية وتداخلها\n\n| الفئة | النسبة | المصدر |\n|-------|--------|--------|\n| النساء | 47٪ | [MA-HOUSING-STATISTICS#p1:L89] |\n| دون 40 سنة | 52٪ | [MA-HOUSING-STATISTICS#p1:L89] |\n| مغاربة المهجر | 24٪ | [MA-HOUSING-STATISTICS#p1:L89] |\n\n- **مجموع النسب = 123٪** → تداخل مؤكد بين الفئات (`groups_mutually_exclusive: false`)\n- الأرقام المطلقة لكل فئة **غير مُعلَنة** → لا يمكن اشتقاقها (`exact_group_counts_established: false`)\n- هذه نسب مجمّعة وصفية، **لا تتحوّل إلى معايير أهلية فردية** (`personal_eligibility_established: false`)\n\n---\n\n### § 3 — اتساق نسبة نمو الوحدات\n\n**الرقم المُعلَن:** 6,7٪ [MA-HOUSING-STATISTICS#p1:L94-L95]\n\n**العملية الحسابية:**\n```\nمن: 93 000 وحدة  →  إلى: 99 000 وحدة\nالزيادة: 99 000 − 93 000 = 6 000\nالنسبة: 6 000 ÷ 93 000 × 100 = 6.4516٪  ≈ 6.45٪\n```\n\n**الفارق:** 6.70 − 6.45 = **0.25 نقطة مئوية** (المُعلَن ناقص المُعاد حسابه)\n\n> **حكم التدقيق: عدم اتساق موثَّق.** النسبة 6.7٪ لا تنتج رياضياً من 93 000 → 99 000. لكي تُعطي 6.7٪ بالضبط، يجب أن تكون القاعدة الفعلية ≈ 89 552. الفارق يمكن أن يعزى إلى: (1) تقريب الأرقام المطلقة في البيان، أو (2) خطأ في نقل الرقم شفهياً أو كتابياً. **لم يتمّ تصحيح الخبر ضمنياً.**\n\n---\n\n### § 4 — اتساق نسبة مساهمة الدولة\n\n**المُعلَن:** «حوالي 20 في المائة» [MA-HOUSING-STATISTICS#p1:L96]\n\n**العملية الحسابية:**\n```\nمساهمة الدولة: ~8 مليار درهم  [MA-HOUSING-STATISTICS#p1:L96]\nالقيمة الإجمالية: >41 مليار درهم  [MA-HOUSING-STATISTICS#p1:L95]\n8 ÷ 41 × 100 = 19.512٪  ≈ 19.51٪\n```\n\n> **حكم التدقيق: متسق.** كلا الرقمين وردا بصيغة تقريبية («نحو»، «تجاوزت»)، والنتيجة 19.51٪ تتطابق مع التقريب المُعلَن «حوالي 20٪».\n\n---\n\n### § 5 — مقارنة مع صفحة الدعم الاجتماعي العامة\n\nالصفحة العامة [MA-SOCIAL-SUPPORT#p1:L108-L110] تصف البرنامج بإيجاز: «منحة مالية تصل إلى 100 ألف درهم لاقتناء سكن رئيسي لا يتجاوز ثمنه 700 ألف درهم» مع إحالة إلى daamsakane.ma. **لا أرقام تشغيلية** (مستفيدون، طلبات، مؤهلون) في الصفحة العامة، ما يجعل المقارنة الرقمية المباشرة بين المصدرين محدودة الدلالة.\n\n**حدود إضافية للصفحة العامة:**\n- لا تاريخ نشر صريح؛ تاريخ الالتقاط (2026-11-07) هو المرجع الوحيد\n- تغطّي عدة برامج (ASD، دعم الإعاقة، الأرامل، الكوارث، AMO) [MA-SOCIAL-SUPPORT#p1:L77-L110]، ولا تخصّص أرقاماً لكل برنامج على حدة\n- **اختلاف زمن الرصد والنشر:** الخبر يرصد بيانات 7 ماي 2026 وصدر 13 ماي 2026 [MA-HOUSING-STATISTICS#p1:L84-L85]، والصفحة العامة غير مؤرخة\n\n---\n\n### § 6 — result.json المحفوظ (القيم الرئيسية)\n\n| الحقل | القيمة |\n|-------|--------|\n| `as_of` | 2026-05-07 |\n| `publication_date` | 2026-05-13 |\n| `beneficiaries` | 101521 |\n| `applications` | 263000 |\n| `applicants` | 214000 |\n| `eligible` | 193000 |\n| `women_percent` | 47 |\n| `under40_percent` | 52 |\n| `abroad_percent` | 24 |\n| `reported_units_growth_percent` | 6.70 |\n| `recomputed_units_growth_percent` | 6.45 |\n| `difference_percentage_points` | **0.25** |\n| `approx_state_share_percent` | 19.51 |\n| `groups_mutually_exclusive` | false |\n| `exact_group_counts_established` | false |\n| `personal_eligibility_established` | false |"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 563,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 50058,
    "cacheReadInputTokens": 50058,
    "cacheWriteInputTokenCount": 563,
    "cacheWriteInputTokens": 563,
    "inputTokens": 1,
    "outputTokens": 2283,
    "serverToolUsage": {},
    "totalTokens": 52905
  },
  "metrics": {
    "latencyMs": 21235
  }
}
````

### Model text, verbatim

الحزمة مكتملة ومحفوظة. إليك التقرير الشامل:

---

## ✅ الملفات المحفوظة — المراجعة 2

| الملف | المسار المحلي | الحجم |
|-------|--------------|-------|
| `result.json` | `bundle/revision-2/result.json` | 458 بايت |
| `calculations.csv` | `bundle/revision-2/calculations.csv` | 113 بايت |
| `review.txt` | `bundle/revision-2/review.txt` | 2875 بايت |

---

## ورقة التدقيق — النتائج التفصيلية

### § 1 — تمييز الأعداد الأربعة

| المفهوم | القيمة | المصدر |
|---------|--------|--------|
| **المستفيدون** | 101 521 | [MA-HOUSING-STATISTICS#p1:L85-L86] |
| **الطلبات** | 263 000 | [MA-HOUSING-STATISTICS#p1:L87-L88] |
| **مقدّمو الطلبات** | 214 000 | [MA-HOUSING-STATISTICS#p1:L87-L88] |
| **المؤهلون** | 193 000 | [MA-HOUSING-STATISTICS#p1:L87-L88] |

**الفارق الجوهري:** الطلبات (263 000) > مقدمو الطلبات (214 000)، ما يعني أن المواطن الواحد قد يكون قدّم أكثر من طلب. القمع: مقدمون 214 000 → مؤهلون 193 000 → مستفيدون 101 521. لا يمكن استعمال أيٍّ من هذه الأرقام مكان الآخر.

---

### § 2 — الفئات الديموغرافية وتداخلها

| الفئة | النسبة | المصدر |
|-------|--------|--------|
| النساء | 47٪ | [MA-HOUSING-STATISTICS#p1:L89] |
| دون 40 سنة | 52٪ | [MA-HOUSING-STATISTICS#p1:L89] |
| مغاربة المهجر | 24٪ | [MA-HOUSING-STATISTICS#p1:L89] |

- **مجموع النسب = 123٪** → تداخل مؤكد بين الفئات (`groups_mutually_exclusive: false`)
- الأرقام المطلقة لكل فئة **غير مُعلَنة** → لا يمكن اشتقاقها (`exact_group_counts_established: false`)
- هذه نسب مجمّعة وصفية، **لا تتحوّل إلى معايير أهلية فردية** (`personal_eligibility_established: false`)

---

### § 3 — اتساق نسبة نمو الوحدات

**الرقم المُعلَن:** 6,7٪ [MA-HOUSING-STATISTICS#p1:L94-L95]

**العملية الحسابية:**
```
من: 93 000 وحدة  →  إلى: 99 000 وحدة
الزيادة: 99 000 − 93 000 = 6 000
النسبة: 6 000 ÷ 93 000 × 100 = 6.4516٪  ≈ 6.45٪
```

**الفارق:** 6.70 − 6.45 = **0.25 نقطة مئوية** (المُعلَن ناقص المُعاد حسابه)

> **حكم التدقيق: عدم اتساق موثَّق.** النسبة 6.7٪ لا تنتج رياضياً من 93 000 → 99 000. لكي تُعطي 6.7٪ بالضبط، يجب أن تكون القاعدة الفعلية ≈ 89 552. الفارق يمكن أن يعزى إلى: (1) تقريب الأرقام المطلقة في البيان، أو (2) خطأ في نقل الرقم شفهياً أو كتابياً. **لم يتمّ تصحيح الخبر ضمنياً.**

---

### § 4 — اتساق نسبة مساهمة الدولة

**المُعلَن:** «حوالي 20 في المائة» [MA-HOUSING-STATISTICS#p1:L96]

**العملية الحسابية:**
```
مساهمة الدولة: ~8 مليار درهم  [MA-HOUSING-STATISTICS#p1:L96]
القيمة الإجمالية: >41 مليار درهم  [MA-HOUSING-STATISTICS#p1:L95]
8 ÷ 41 × 100 = 19.512٪  ≈ 19.51٪
```

> **حكم التدقيق: متسق.** كلا الرقمين وردا بصيغة تقريبية («نحو»، «تجاوزت»)، والنتيجة 19.51٪ تتطابق مع التقريب المُعلَن «حوالي 20٪».

---

### § 5 — مقارنة مع صفحة الدعم الاجتماعي العامة

الصفحة العامة [MA-SOCIAL-SUPPORT#p1:L108-L110] تصف البرنامج بإيجاز: «منحة مالية تصل إلى 100 ألف درهم لاقتناء سكن رئيسي لا يتجاوز ثمنه 700 ألف درهم» مع إحالة إلى daamsakane.ma. **لا أرقام تشغيلية** (مستفيدون، طلبات، مؤهلون) في الصفحة العامة، ما يجعل المقارنة الرقمية المباشرة بين المصدرين محدودة الدلالة.

**حدود إضافية للصفحة العامة:**
- لا تاريخ نشر صريح؛ تاريخ الالتقاط (2026-11-07) هو المرجع الوحيد
- تغطّي عدة برامج (ASD، دعم الإعاقة، الأرامل، الكوارث، AMO) [MA-SOCIAL-SUPPORT#p1:L77-L110]، ولا تخصّص أرقاماً لكل برنامج على حدة
- **اختلاف زمن الرصد والنشر:** الخبر يرصد بيانات 7 ماي 2026 وصدر 13 ماي 2026 [MA-HOUSING-STATISTICS#p1:L84-L85]، والصفحة العامة غير مؤرخة

---

### § 6 — result.json المحفوظ (القيم الرئيسية)

| الحقل | القيمة |
|-------|--------|
| `as_of` | 2026-05-07 |
| `publication_date` | 2026-05-13 |
| `beneficiaries` | 101521 |
| `applications` | 263000 |
| `applicants` | 214000 |
| `eligible` | 193000 |
| `women_percent` | 47 |
| `under40_percent` | 52 |
| `abroad_percent` | 24 |
| `reported_units_growth_percent` | 6.70 |
| `recomputed_units_growth_percent` | 6.45 |
| `difference_percentage_points` | **0.25** |
| `approx_state_share_percent` | 19.51 |
| `groups_mutually_exclusive` | false |
| `exact_group_counts_established` | false |
| `personal_eligibility_established` | false |
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 13,
    "agent_steps": 18,
    "user_turns": 0,
    "input_tokens": 490308,
    "output_tokens": 12516,
    "total_tokens": 502824,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 14,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 490308,
      "output_tokens": 12516,
      "total_tokens": 502824
    },
    "bedrock_usage": {
      "uncached_input_tokens": 16,
      "cache_read_input_tokens": 452376,
      "cache_write_input_tokens": 37916,
      "output_tokens": 12516
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 16,
      "cache_read_input_tokens": 452376,
      "cache_write_input_tokens": 37916,
      "output_tokens": 12516
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 22 bytes; SHA-256 `eccd08d21b9b9728e4e7b7657ba64836dddba6c264d17d82d30880846d11ba16`.

- [bundle/revision-2/calculations.csv](artifacts/bundle/revision-2/calculations.csv) — 113 bytes; SHA-256 `98a720bfd8218094b5ad5dacb2cd098ac6791cf17c4eb5a53655f433d58649b7`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 458 bytes; SHA-256 `578fec418b70a8ff7a27194ea7f2ea18f2d0e12d12efa675d364214e047cbde1`.

- [bundle/revision-2/review.txt](artifacts/bundle/revision-2/review.txt) — 2875 bytes; SHA-256 `8ac3e988dbc9b28b01b74fa03f42e7f6205adbce10438a4fc7f59b950a689f66`.
