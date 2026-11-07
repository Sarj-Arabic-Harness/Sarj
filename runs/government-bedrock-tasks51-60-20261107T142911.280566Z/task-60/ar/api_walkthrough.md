# Exact Bedrock Converse walkthrough — GOV-TA-EG-007-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-EG-007-ar",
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
    "conditions_sha256": "416621dee76a1cda3e1c7f0f475c2686a0f8c588e8780ffe6afbcbb9c4d384a8",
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
        "text": "حوّل دليل الأسئلة الشائعة لمنظومة التصرفات العقارية إلى خطة عمل قابلة للمراجعة من التحضير حتى المخالصة، تتضمن المسار عند اختلاف القيمة أو فحص الطلب أو خصم الدفع دون تحديث الحالة. لا توجد عملية بيع أو عقد أو هوية معطاة، ولا نستخدم المنصة الحية. احفظ result.json بمفاتيح filing_rules,tax_rules,payment_rules,clearance_rules,nodes,unknown_inputs. filing_rules يحتوي tax_registration_number_mandatory,cancel_after_submission,replace_attachment_after_submission قيماً منطقية وcontract_format نص صيغة الملف. tax_rules يحتوي stated_percent عدداً وfinal_before_audit قيمة منطقية. payment_rules يحتوي partial_payment_allowed,penalty_after_full_principal,retry_immediately_after_debit قيماً منطقية. clearance_rules يحتوي payment_alone_sufficient,incorrect_certificate_usable قيماً منطقية وverification_identifiers قائمة. unknown_inputs يحتوي sale_contract,sale_value,sale_date,ownership_shares,audit_result,payment_status,clearance_number بقيم null. اكتب review.md يربط الوثائق والبوابات ونقاط عدم الرجوع والتعافي والأدلة؛ بيّن حدود التغطية الجغرافية واختلاف تسمية الإصدار إن وجد. nodes قائمة خطوات مخططة؛ لكل عقدة id فريد وactor وaction نصوص، وrequires قائمة معرفات المتطلبات السابقة، وstatus=\"planned\". لا توجد معاملة حكومية منفذة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 13488,
    "output_tokens": 53,
    "total_tokens": 13541,
    "provider_total_tokens": 13541,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12705,
    "cache_write_input_tokens": 780
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9088866759993834
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بفحص الوثائق المتاحة أولاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_kXISNjRoEuRc5vABGqFEEZ",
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
    "cacheReadInputTokenCount": 12705,
    "cacheReadInputTokens": 12705,
    "cacheWriteInputTokenCount": 780,
    "cacheWriteInputTokens": 780,
    "inputTokens": 3,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 13541
  },
  "metrics": {
    "latencyMs": 1158
  }
}
```

### Model text, verbatim

سأبدأ بفحص الوثائق المتاحة أولاً.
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
        "text": "سأبدأ بفحص الوثائق المتاحة أولاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_kXISNjRoEuRc5vABGqFEEZ",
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
          "toolUseId": "tooluse_kXISNjRoEuRc5vABGqFEEZ",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "EG-ETA-PROPERTY-FAQ",
                    "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                    "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                    "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 31,
                    "page_line_counts": [
                      5,
                      8,
                      8,
                      9,
                      13,
                      12,
                      12,
                      13,
                      12,
                      11,
                      12,
                      12,
                      11,
                      11,
                      13,
                      12,
                      13,
                      12,
                      12,
                      12,
                      11,
                      13,
                      12,
                      12,
                      13,
                      11,
                      9,
                      13,
                      12,
                      13,
                      5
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
    "input_tokens": 13857,
    "output_tokens": 122,
    "total_tokens": 13979,
    "provider_total_tokens": 13979,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13485,
    "cache_write_input_tokens": 371
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2536921220016666
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "وثيقة واحدة متاحة. سأقرأها كاملة على مراحل."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "page": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_ypJfL54q7lbPs6uNy4CFRn",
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
        "inputTokens": 371,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13485,
    "cacheReadInputTokens": 13485,
    "cacheWriteInputTokenCount": 371,
    "cacheWriteInputTokens": 371,
    "inputTokens": 1,
    "outputTokens": 122,
    "serverToolUsage": {},
    "totalTokens": 13979
  },
  "metrics": {
    "latencyMs": 1523
  }
}
```

### Model text, verbatim

وثيقة واحدة متاحة. سأقرأها كاملة على مراحل.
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
        "text": "وثيقة واحدة متاحة. سأقرأها كاملة على مراحل."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "page": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_ypJfL54q7lbPs6uNy4CFRn",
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
          "toolUseId": "tooluse_ypJfL54q7lbPs6uNy4CFRn",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 1,
                "total_lines": 5,
                "start_line": 1,
                "end_line": 5,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "مصلحة الضرائب المصرية"
                  },
                  {
                    "line": 2,
                    "text": "دليل األسئلة الشائعة"
                  },
                  {
                    "line": 3,
                    "text": "منظومة وتطبيق التصرفات العقارية"
                  },
                  {
                    "line": 4,
                    "text": "اإلصدار  -أكتوبر 2026"
                  },
                  {
                    "line": 5,
                    "text": "للممولين ·مكاتب المحاسبة ·موظفي الدعم والمختصين"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 14576,
    "output_tokens": 91,
    "total_tokens": 14667,
    "provider_total_tokens": 14667,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13856,
    "cache_write_input_tokens": 719
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8434427719985251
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "page": 2,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_lMo8kv9T4RniNrhEqeuhLB",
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
    "cacheReadInputTokenCount": 13856,
    "cacheReadInputTokens": 13856,
    "cacheWriteInputTokenCount": 719,
    "cacheWriteInputTokens": 719,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 14667
  },
  "metrics": {
    "latencyMs": 1097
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "page": 2,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_lMo8kv9T4RniNrhEqeuhLB",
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
          "toolUseId": "tooluse_lMo8kv9T4RniNrhEqeuhLB",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 2,
                "total_lines": 8,
                "start_line": 1,
                "end_line": 8,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "حول هذا الدليل"
                  },
                  {
                    "line": 2,
                    "text": "إجابات عملية لكل خطوة في رحلتك"
                  },
                  {
                    "line": 3,
                    "text": "يقدّم الدليل إجابات واضحة عن إنشاء الحساب ،وتسجيل الطلب ،ورفع المستندات ،واالحتساب والسداد ،والمتابعة ،وشهادة المخالصة ،والدعم الفني."
                  },
                  {
                    "line": 4,
                    "text": "عرض تفاعلي :اقرأ السؤال ،فكّر في اإلجابة"
                  },
                  {
                    "line": 5,
                    "text": "16395                                         2                                   بدون                           الخط الساخن"
                  },
                  {
                    "line": 6,
                    "text": "الرقم المختصر للدعم          المرحلة الحالية :القاهرة الكبرى ومحافظة    ال يُشترط رقم تسجيل ضريبي؛ الخدمة           يوميا من 9ص ل 5م عدا العطالت"
                  },
                  {
                    "line": 7,
                    "text": "واالستفسارات والشكاوى                     اإلسكندرية                            للمس ّجل وغير المس ّجل                األسبوعية واإلجازات الرسمية"
                  },
                  {
                    "line": 8,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية · 2"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 15546,
    "output_tokens": 91,
    "total_tokens": 15637,
    "provider_total_tokens": 15637,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14575,
    "cache_write_input_tokens": 970
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6603426429974206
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 3
            },
            "name": "read_document",
            "toolUseId": "tooluse_lHpQFT2kZQgLInDbQKXH9C",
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
        "inputTokens": 970,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14575,
    "cacheReadInputTokens": 14575,
    "cacheWriteInputTokenCount": 970,
    "cacheWriteInputTokens": 970,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 15637
  },
  "metrics": {
    "latencyMs": 1021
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 3
          },
          "name": "read_document",
          "toolUseId": "tooluse_lHpQFT2kZQgLInDbQKXH9C",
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
          "toolUseId": "tooluse_lHpQFT2kZQgLInDbQKXH9C",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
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
                    "text": "رحلة المستخدم"
                  },
                  {
                    "line": 2,
                    "text": "ست خطوات من الحساب حتى المخالصة"
                  },
                  {
                    "line": 3,
                    "text": "6                        5                             4                             3                              2                                  1"
                  },
                  {
                    "line": 4,
                    "text": "شهادة المخالصة                 السداد                احتساب الضريبة                   رفع المستندات               تسجيل عملية البيع                    إنشاء الحساب"
                  },
                  {
                    "line": 5,
                    "text": "يمكن حفظها وطباعتها   بالبطاقات داخل المنظومة أو   إلكترونيا وفق أحكام القانون   العقد ومستندات الملكية بصيغة   بيانات المشتري والعقار ومبلغ       بالرقم القومي وهاتف ُمس ّجل"
                  },
                  {
                    "line": 6,
                    "text": "والتحقق من صحتها            بفروع البنك                                                    PDF                             البيع                   باسمك في شركه المحمول"
                  },
                  {
                    "line": 7,
                    "text": "قد تُحال بعض التصرفات إلى الفحص وفق قواعد العمل؛ وعندها تصدر المخالصة بعد استكمال الفحص وسداد أي فروق."
                  },
                  {
                    "line": 8,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية · 3"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 16513,
    "output_tokens": 91,
    "total_tokens": 16604,
    "provider_total_tokens": 16604,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15545,
    "cache_write_input_tokens": 967
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8056242879974889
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 4
            },
            "name": "read_document",
            "toolUseId": "tooluse_LJdhGBNW8WU2vpuWyrLGQg",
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
        "inputTokens": 967,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15545,
    "cacheReadInputTokens": 15545,
    "cacheWriteInputTokenCount": 967,
    "cacheWriteInputTokens": 967,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 16604
  },
  "metrics": {
    "latencyMs": 1052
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 4
          },
          "name": "read_document",
          "toolUseId": "tooluse_LJdhGBNW8WU2vpuWyrLGQg",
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
          "toolUseId": "tooluse_LJdhGBNW8WU2vpuWyrLGQg",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 4,
                "total_lines": 9,
                "start_line": 1,
                "end_line": 9,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "فهرس المحاور"
                  },
                  {
                    "line": 2,
                    "text": "69سؤاال في  9محاور"
                  },
                  {
                    "line": 3,
                    "text": "طلب التصرف                الحساب والدخول                                 أسئلة عامة"
                  },
                  {
                    "line": 4,
                    "text": "10أسئلة -الشريحة 11   03        8أسئلة -الشريحة 8   02                 9أسئلة -الشريحة 5        01"
                  },
                  {
                    "line": 5,
                    "text": "احتساب الضريبة            المستندات والمرفقات                  العقار وأنواع التصرف"
                  },
                  {
                    "line": 6,
                    "text": "8أسئلة -الشريحة 19   06       7أسئلة -الشريحة 16   05                 3أسئلة -الشريحة 15       04"
                  },
                  {
                    "line": 7,
                    "text": "الدعم الفني          المتابعة والمخالصة                        السداد اإللكتروني"
                  },
                  {
                    "line": 8,
                    "text": "9أسئلة -الشريحة 28   09       7أسئلة -الشريحة 25   08                 8أسئلة -الشريحة 22       07"
                  },
                  {
                    "line": 9,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 4"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 17432,
    "output_tokens": 91,
    "total_tokens": 17523,
    "provider_total_tokens": 17523,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16512,
    "cache_write_input_tokens": 919
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8393680859990127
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 5
            },
            "name": "read_document",
            "toolUseId": "tooluse_EaOfaMpIO5PYwty5vGr6zL",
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
        "inputTokens": 919,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16512,
    "cacheReadInputTokens": 16512,
    "cacheWriteInputTokenCount": 919,
    "cacheWriteInputTokens": 919,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 17523
  },
  "metrics": {
    "latencyMs": 1100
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 5
          },
          "name": "read_document",
          "toolUseId": "tooluse_EaOfaMpIO5PYwty5vGr6zL",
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
          "toolUseId": "tooluse_EaOfaMpIO5PYwty5vGr6zL",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 5,
                "total_lines": 13,
                "start_line": 1,
                "end_line": 13,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 1 - 01من 3"
                  },
                  {
                    "line": 2,
                    "text": "أسئلة عامة"
                  },
                  {
                    "line": 3,
                    "text": "ما هي منظومة وتطبيق التصرفات العقارية؟"
                  },
                  {
                    "line": 4,
                    "text": "1"
                  },
                  {
                    "line": 5,
                    "text": "خدمة إلكترونية تابعة لمصلحة الضرائب المصرية تتيح لك تسجيل التصرف العقاري ،وإدخال البيانات ورفع المستندات ،ومتابعة حالة الطلب ،وسداد المستحقات إلكترونيا،"
                  },
                  {
                    "line": 6,
                    "text": "واستخراج شهادة المخالصة والتحقق منها ،وفقا للخدمات المتاحة بالمنظومة."
                  },
                  {
                    "line": 7,
                    "text": "ما الهدف من التطبيق؟"
                  },
                  {
                    "line": 8,
                    "text": "2"
                  },
                  {
                    "line": 9,
                    "text": "تبسيط اإلجراءات ،وتقليل الحاجة إلى التوجه للمأمورية ،وتوحيد البيانات ،وتمكين الممول من متابعة معاملته إلكترونيا."
                  },
                  {
                    "line": 10,
                    "text": "هل التطبيق متاح لجميع المحافظات؟"
                  },
                  {
                    "line": 11,
                    "text": "3"
                  },
                  {
                    "line": 12,
                    "text": "يُطلق التطبيق ويتوسع تدريجيا وفق المراحل التي تعلنها المصلحة .المرحلة الحالية متاحة لممولي محافظات القاهرة و الجيزه و القليوبيه ومحافظة اإلسكندرية."
                  },
                  {
                    "line": 13,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 5"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 18519,
    "output_tokens": 91,
    "total_tokens": 18610,
    "provider_total_tokens": 18610,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17431,
    "cache_write_input_tokens": 1087
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.5099291300030018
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 6
            },
            "name": "read_document",
            "toolUseId": "tooluse_kCbz5s3PkGBSHa0IDI25DG",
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
        "inputTokens": 1087,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17431,
    "cacheReadInputTokens": 17431,
    "cacheWriteInputTokenCount": 1087,
    "cacheWriteInputTokens": 1087,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 18610
  },
  "metrics": {
    "latencyMs": 2778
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 6
          },
          "name": "read_document",
          "toolUseId": "tooluse_kCbz5s3PkGBSHa0IDI25DG",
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
          "toolUseId": "tooluse_kCbz5s3PkGBSHa0IDI25DG",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 6,
                "total_lines": 12,
                "start_line": 1,
                "end_line": 12,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور  2- 01من 3"
                  },
                  {
                    "line": 2,
                    "text": "أسئلة عامة"
                  },
                  {
                    "line": 3,
                    "text": "من يمكنه استخدام التطبيق في المرحلة المتاحة؟"
                  },
                  {
                    "line": 4,
                    "text": "4"
                  },
                  {
                    "line": 5,
                    "text": "يُحدَّد نطاق المستفيدين وفق مرحلة التشغيل المعلنة ،سواء للممول المس ّجل بمصلحه الضرائب أو غير المس ّجل ،وبحسب محل اإلقامة أو ملف النشاط الرئيسي."
                  },
                  {
                    "line": 6,
                    "text": "هل يُشترط وجود رقم تسجيل ضريبي الستخدام المنظومة؟"
                  },
                  {
                    "line": 7,
                    "text": "5"
                  },
                  {
                    "line": 8,
                    "text": "ال .تتيح المنظومة الخدمة لكل من الممول المس ّجل وغير المس ّجل ،وفقا لنطاق الخدمة وإجراءات المنظومة."
                  },
                  {
                    "line": 9,
                    "text": "هل يمكن إنجاز اإلجراءات دون زيارة المأمورية؟"
                  },
                  {
                    "line": 10,
                    "text": "6"
                  },
                  {
                    "line": 11,
                    "text": "نعم ،في الحاالت التي يمكن استكمالها إلكترونيا .وقد تتطلب بعض الحاالت استكمال مستندات أو إجراءات إضافية وفقا لحالة الطلب ونتيجة المراجعة أو الفحص."
                  },
                  {
                    "line": 12,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 6"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 19576,
    "output_tokens": 91,
    "total_tokens": 19667,
    "provider_total_tokens": 19667,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18518,
    "cache_write_input_tokens": 1057
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7141449570008263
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 7
            },
            "name": "read_document",
            "toolUseId": "tooluse_hgdqNI2NqN9y49pLeq2lzi",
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
        "inputTokens": 1057,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18518,
    "cacheReadInputTokens": 18518,
    "cacheWriteInputTokenCount": 1057,
    "cacheWriteInputTokens": 1057,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 19667
  },
  "metrics": {
    "latencyMs": 1113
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 7
          },
          "name": "read_document",
          "toolUseId": "tooluse_hgdqNI2NqN9y49pLeq2lzi",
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
          "toolUseId": "tooluse_hgdqNI2NqN9y49pLeq2lzi",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 7,
                "total_lines": 12,
                "start_line": 1,
                "end_line": 12,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 3 - 01من 3"
                  },
                  {
                    "line": 2,
                    "text": "أسئلة عامة"
                  },
                  {
                    "line": 3,
                    "text": "هل يمكن استخدام التطبيق من الهاتف المحمول؟"
                  },
                  {
                    "line": 4,
                    "text": "7"
                  },
                  {
                    "line": 5,
                    "text": "نعم .يمكنك الدخول إلى المنصة اإللكترونية من أي جهاز متصل باإلنترنت ،أو تحميل تطبيق التصرفات العقارية ،مع مراعاة المتطلبات الفنية المعلنة."
                  },
                  {
                    "line": 6,
                    "text": "هل الخدمة متاحة على مدار الساعة؟"
                  },
                  {
                    "line": 7,
                    "text": "8"
                  },
                  {
                    "line": 8,
                    "text": "نعم ،الخدمة متاحة إلكترونيا على مدار الساعة ،باستثناء فترات الصيانة أو التحديثات الفنية التي قد يُعلن عنها."
                  },
                  {
                    "line": 9,
                    "text": "ما رقم الدعم والشكاوى؟"
                  },
                  {
                    "line": 10,
                    "text": "9"
                  },
                  {
                    "line": 11,
                    "text": "الرقم المختصر للدعم 16395"
                  },
                  {
                    "line": 12,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 7"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 20516,
    "output_tokens": 91,
    "total_tokens": 20607,
    "provider_total_tokens": 20607,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19575,
    "cache_write_input_tokens": 940
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7734854099981021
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 8
            },
            "name": "read_document",
            "toolUseId": "tooluse_pFWr655iyEFHcMPSRnB2Xj",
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
    "cacheReadInputTokenCount": 19575,
    "cacheReadInputTokens": 19575,
    "cacheWriteInputTokenCount": 940,
    "cacheWriteInputTokens": 940,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 20607
  },
  "metrics": {
    "latencyMs": 1075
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 8
          },
          "name": "read_document",
          "toolUseId": "tooluse_pFWr655iyEFHcMPSRnB2Xj",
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
          "toolUseId": "tooluse_pFWr655iyEFHcMPSRnB2Xj",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 8,
                "total_lines": 13,
                "start_line": 1,
                "end_line": 13,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 1 - 02من 3"
                  },
                  {
                    "line": 2,
                    "text": "إنشاء الحساب وتسجيل الدخول"
                  },
                  {
                    "line": 3,
                    "text": "كيف يتم إنشاء حساب جديد؟"
                  },
                  {
                    "line": 4,
                    "text": "1"
                  },
                  {
                    "line": 5,
                    "text": "اختر «إنشاء حساب جديد ← »أدخل البيانات المطلوبة ←أدخل رقم الهاتف ←أكمل التحقق من رقم الهاتف ←أنشئ كلمة المرور .بعد إتمام التسجيل يمكنك تسجيل الدخول"
                  },
                  {
                    "line": 6,
                    "text": "إلى حسابك."
                  },
                  {
                    "line": 7,
                    "text": "ما البيانات األساسية المطلوبة إلنشاء الحساب؟"
                  },
                  {
                    "line": 8,
                    "text": "2"
                  },
                  {
                    "line": 9,
                    "text": "تتضمن عادة بيانات الهوية ورقم الهاتف وبيانات التواصل ،وقد تختلف الحقول بحسب صفة المستخدم وحالة التسجيل الضريبي."
                  },
                  {
                    "line": 10,
                    "text": "هل يجب أن يكون رقم الهاتف مس ّجل باسم صاحب الحساب؟"
                  },
                  {
                    "line": 11,
                    "text": "3"
                  },
                  {
                    "line": 12,
                    "text": "نعم .استخدم رقم هاتف صحيحا ومتاحا الستقبال رسائل التحقق ،ويكون مرتبطا بالرقم القومي للممول المصري صاحب الحساب وفقا لضوابط المنظومة."
                  },
                  {
                    "line": 13,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 8"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 21596,
    "output_tokens": 91,
    "total_tokens": 21687,
    "provider_total_tokens": 21687,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20515,
    "cache_write_input_tokens": 1080
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9566349710003124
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 9
            },
            "name": "read_document",
            "toolUseId": "tooluse_HpZOaGiJQVhKpwvfr9DL4I",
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
        "inputTokens": 1080,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20515,
    "cacheReadInputTokens": 20515,
    "cacheWriteInputTokenCount": 1080,
    "cacheWriteInputTokens": 1080,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 21687
  },
  "metrics": {
    "latencyMs": 1065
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 9
          },
          "name": "read_document",
          "toolUseId": "tooluse_HpZOaGiJQVhKpwvfr9DL4I",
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
          "toolUseId": "tooluse_HpZOaGiJQVhKpwvfr9DL4I",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 9,
                "total_lines": 12,
                "start_line": 1,
                "end_line": 12,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 2 - 02من 3"
                  },
                  {
                    "line": 2,
                    "text": "إنشاء الحساب وتسجيل الدخول"
                  },
                  {
                    "line": 3,
                    "text": "ماذا أفعل إذا نسيت كلمة المرور؟"
                  },
                  {
                    "line": 4,
                    "text": "4"
                  },
                  {
                    "line": 5,
                    "text": "استخدم خيار «هل نسيت كلمة المرور؟ »واتبع خطوات التحقق وإعادة التعيين."
                  },
                  {
                    "line": 6,
                    "text": "هل يمكن تغيير رقم الهاتف الخاص بالحساب؟"
                  },
                  {
                    "line": 7,
                    "text": "5"
                  },
                  {
                    "line": 8,
                    "text": "نعم ،من خالل إعدادات الحساب ،ويجب أن يكون الرقم الجديد مس ّجال بالرقم القومي الخاص بالممول."
                  },
                  {
                    "line": 9,
                    "text": "ماذا أفعل إذا ارتبط الرقم القومي بأكثر من رقم تسجيل ضريبي؟"
                  },
                  {
                    "line": 10,
                    "text": "6"
                  },
                  {
                    "line": 11,
                    "text": "تو ّجه إلى المأمورية المختصة أو اإلدارة المركزية للحاسب اآللي لتوحيد بيانات التسجيل."
                  },
                  {
                    "line": 12,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 9"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 22567,
    "output_tokens": 91,
    "total_tokens": 22658,
    "provider_total_tokens": 22658,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21595,
    "cache_write_input_tokens": 971
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8911060970021936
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 10
            },
            "name": "read_document",
            "toolUseId": "tooluse_9cF1bzaGrjb7VIboRaWaSQ",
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
        "inputTokens": 971,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 21595,
    "cacheReadInputTokens": 21595,
    "cacheWriteInputTokenCount": 971,
    "cacheWriteInputTokens": 971,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 22658
  },
  "metrics": {
    "latencyMs": 1132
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 10
          },
          "name": "read_document",
          "toolUseId": "tooluse_9cF1bzaGrjb7VIboRaWaSQ",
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
          "toolUseId": "tooluse_9cF1bzaGrjb7VIboRaWaSQ",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 10,
                "total_lines": 11,
                "start_line": 1,
                "end_line": 11,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور  3 - 02من 3"
                  },
                  {
                    "line": 2,
                    "text": "إنشاء الحساب وتسجيل الدخول"
                  },
                  {
                    "line": 3,
                    "text": "هل يمكن إنشاء أكثر من حساب للرقم القومي نفسه؟"
                  },
                  {
                    "line": 4,
                    "text": "7"
                  },
                  {
                    "line": 5,
                    "text": "ال .يجوز إنشاء أكثر من حساب للرقم القومي نفسه."
                  },
                  {
                    "line": 6,
                    "text": "ماذا أفعل عند ظهور رسالة »بيانات الدخول غير صحيحة«؟"
                  },
                  {
                    "line": 7,
                    "text": "8"
                  },
                  {
                    "line": 8,
                    "text": "أعد إدخال البيانات بعناية ،ثم استخدم استعادة كلمة المرور ،وتواصل مع الدعم على 16395إذا استمرت الرسالة."
                  },
                  {
                    "line": 9,
                    "text": "نصيحة سريعة"
                  },
                  {
                    "line": 10,
                    "text": "حساب واحد لكل رقم قومي ،وهاتف مس ّجل باسمك؛ احفظ بيانات الدخول وال تشاركها مع أي جهة."
                  },
                  {
                    "line": 11,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 10"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 23507,
    "output_tokens": 91,
    "total_tokens": 23598,
    "provider_total_tokens": 23598,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22566,
    "cache_write_input_tokens": 940
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.013785156002996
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 11
            },
            "name": "read_document",
            "toolUseId": "tooluse_k4Lga9CemBW5yYMw7NIabx",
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
    "cacheReadInputTokenCount": 22566,
    "cacheReadInputTokens": 22566,
    "cacheWriteInputTokenCount": 940,
    "cacheWriteInputTokens": 940,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 23598
  },
  "metrics": {
    "latencyMs": 1158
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 11
          },
          "name": "read_document",
          "toolUseId": "tooluse_k4Lga9CemBW5yYMw7NIabx",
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
          "toolUseId": "tooluse_k4Lga9CemBW5yYMw7NIabx",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 11,
                "total_lines": 12,
                "start_line": 1,
                "end_line": 12,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 1 - 03من 4"
                  },
                  {
                    "line": 2,
                    "text": "إنشاء طلب التصرف العقاري"
                  },
                  {
                    "line": 3,
                    "text": "كيف أقوم بتقديم عملية بيع جديدة؟"
                  },
                  {
                    "line": 4,
                    "text": "1"
                  },
                  {
                    "line": 5,
                    "text": "أرفق عقد البيع وأي مستند آخر يدل على الملكية ،ثم استكمل بيانات الطلب."
                  },
                  {
                    "line": 6,
                    "text": "ما البيانات المطلوبة عن المتصرف (البائع)؟"
                  },
                  {
                    "line": 7,
                    "text": "2"
                  },
                  {
                    "line": 8,
                    "text": "تُستخدم بياناتك الشخصية المس ّجلة عند إنشاء الحساب ،وتُراجع أثناء تسجيل عملية البيع للتأكد من صحتها ومطابقتها لمتطلبات المنظومة."
                  },
                  {
                    "line": 9,
                    "text": "ما البيانات المطلوبة عن المشتري (المتصرف إليه)؟"
                  },
                  {
                    "line": 10,
                    "text": "3"
                  },
                  {
                    "line": 11,
                    "text": "بيانات الهوية و رقم الهاتف والصفة ،وأي بيانات أخرى يطلبها التطبيق بحسب نوع التصرف."
                  },
                  {
                    "line": 12,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 11"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 24484,
    "output_tokens": 91,
    "total_tokens": 24575,
    "provider_total_tokens": 24575,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23506,
    "cache_write_input_tokens": 977
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.127024995999818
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 12
            },
            "name": "read_document",
            "toolUseId": "tooluse_L5joYHZotCO7UeZiMo1zXw",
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
        "inputTokens": 977,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23506,
    "cacheReadInputTokens": 23506,
    "cacheWriteInputTokenCount": 977,
    "cacheWriteInputTokens": 977,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 24575
  },
  "metrics": {
    "latencyMs": 1113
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 12
          },
          "name": "read_document",
          "toolUseId": "tooluse_L5joYHZotCO7UeZiMo1zXw",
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
          "toolUseId": "tooluse_L5joYHZotCO7UeZiMo1zXw",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 12,
                "total_lines": 12,
                "start_line": 1,
                "end_line": 12,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 2 -03من 4"
                  },
                  {
                    "line": 2,
                    "text": "إنشاء طلب التصرف العقاري"
                  },
                  {
                    "line": 3,
                    "text": "ما البيانات المطلوبة عن العقار؟"
                  },
                  {
                    "line": 4,
                    "text": "4"
                  },
                  {
                    "line": 5,
                    "text": "العنوان والمحافظة والمنطقة ونوع العقار ومساحته وبيانات الملكية ،وأي محددات أخرى تظهر بالنموذج."
                  },
                  {
                    "line": 6,
                    "text": "ما المقصود بتاريخ التصرف؟"
                  },
                  {
                    "line": 7,
                    "text": "5"
                  },
                  {
                    "line": 8,
                    "text": "هو التاريخ المثبت بعقد البيع أو محرر التصرف ،ويُدخل كما هو مثبت بالمستند."
                  },
                  {
                    "line": 9,
                    "text": "ما المقصود بقيمة التصرف؟"
                  },
                  {
                    "line": 10,
                    "text": "6"
                  },
                  {
                    "line": 11,
                    "text": "هي مبلغ البيع المثبت بعقد البيع أو محرر التصرف ،ويُدخل كما هو مثبت بالمستند ،ويخضع للمراجعة وفق أحكام القانون."
                  },
                  {
                    "line": 12,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 12"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 25430,
    "output_tokens": 91,
    "total_tokens": 25521,
    "provider_total_tokens": 25521,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 24483,
    "cache_write_input_tokens": 946
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.843771250001737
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 13
            },
            "name": "read_document",
            "toolUseId": "tooluse_XO2I5ULdE5NFfpOAVhKmcK",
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
        "inputTokens": 946,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 24483,
    "cacheReadInputTokens": 24483,
    "cacheWriteInputTokenCount": 946,
    "cacheWriteInputTokens": 946,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 25521
  },
  "metrics": {
    "latencyMs": 1095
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 13
          },
          "name": "read_document",
          "toolUseId": "tooluse_XO2I5ULdE5NFfpOAVhKmcK",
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
          "toolUseId": "tooluse_XO2I5ULdE5NFfpOAVhKmcK",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 13,
                "total_lines": 11,
                "start_line": 1,
                "end_line": 11,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 3 - 03من 4"
                  },
                  {
                    "line": 2,
                    "text": "إنشاء طلب التصرف العقاري"
                  },
                  {
                    "line": 3,
                    "text": "هل يمكن تقديم طلب يشمل أكثر من عقار أو وحدة أو شقة؟"
                  },
                  {
                    "line": 4,
                    "text": "7"
                  },
                  {
                    "line": 5,
                    "text": "ال .إذا كانت العقارات مستقلة يلزم إنشاء طلب مستقل لكل عقار أو وحدة أو شقة."
                  },
                  {
                    "line": 6,
                    "text": "إذا كان العقار مملوكا ألكثر من شخص ،فكيف يتم تسجيل البيع؟"
                  },
                  {
                    "line": 7,
                    "text": "8"
                  },
                  {
                    "line": 8,
                    "text": "يلتزم كل متصرف (بائع) بإنشاء واستخدام حسابه الخاص ،وتسجيل واقعة البيع من خالله ،وإدخال نسبة حصته من التصرف وفقا للمستندات المؤيدة للملكية."
                  },
                  {
                    "line": 9,
                    "text": "القاعدة الذهبية :طلب واحد =عقار واحد ،وبائع واحد =حساب واحد."
                  },
                  {
                    "line": 10,
                    "text": "مثال  :شقه مملوكه الخوين يتم تسجيل حصه كل بائع بحسابه و بحصته و بنسبه ملكيته في الوحده المباعه"
                  },
                  {
                    "line": 11,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 13"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 26458,
    "output_tokens": 91,
    "total_tokens": 26549,
    "provider_total_tokens": 26549,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25429,
    "cache_write_input_tokens": 1028
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9951246489981713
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 14
            },
            "name": "read_document",
            "toolUseId": "tooluse_rgtr5N14AO2Kc0cT2mR7JL",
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
        "inputTokens": 1028,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25429,
    "cacheReadInputTokens": 25429,
    "cacheWriteInputTokenCount": 1028,
    "cacheWriteInputTokens": 1028,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 26549
  },
  "metrics": {
    "latencyMs": 1069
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 14
          },
          "name": "read_document",
          "toolUseId": "tooluse_rgtr5N14AO2Kc0cT2mR7JL",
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
          "toolUseId": "tooluse_rgtr5N14AO2Kc0cT2mR7JL",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 14,
                "total_lines": 11,
                "start_line": 1,
                "end_line": 11,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 4 - 03من 4"
                  },
                  {
                    "line": 2,
                    "text": "إنشاء طلب التصرف العقاري"
                  },
                  {
                    "line": 3,
                    "text": "هل توجد محددات لتحويل التصرف العقاري للفحص؟"
                  },
                  {
                    "line": 4,
                    "text": "9"
                  },
                  {
                    "line": 5,
                    "text": "نعم ،يتم تحويل بعض التصرفات العقارية للفحص وفقا لقواعد ومعايير العمل المعتمدة لدى مصلحة الضرائب المصرية."
                  },
                  {
                    "line": 6,
                    "text": "هل يمكن إلغاء الطلب؟"
                  },
                  {
                    "line": 7,
                    "text": "10"
                  },
                  {
                    "line": 8,
                    "text": "ال .يمكن إلغاء الطلب بعد تقديمه."
                  },
                  {
                    "line": 9,
                    "text": "قبل الضغط على »إرسال«"
                  },
                  {
                    "line": 10,
                    "text": "راجع بيانات المشتري والعقار والقيمة والمرفقات جيدا؛ فالطلب المقدَّم ال يمكن إلغاؤه."
                  },
                  {
                    "line": 11,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 14"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 27368,
    "output_tokens": 91,
    "total_tokens": 27459,
    "provider_total_tokens": 27459,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26457,
    "cache_write_input_tokens": 910
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0930652389979514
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 15
            },
            "name": "read_document",
            "toolUseId": "tooluse_QepIJloBaqLj3OSOAzEJbR",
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
        "inputTokens": 910,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26457,
    "cacheReadInputTokens": 26457,
    "cacheWriteInputTokenCount": 910,
    "cacheWriteInputTokens": 910,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 27459
  },
  "metrics": {
    "latencyMs": 1098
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 15
          },
          "name": "read_document",
          "toolUseId": "tooluse_QepIJloBaqLj3OSOAzEJbR",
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
          "toolUseId": "tooluse_QepIJloBaqLj3OSOAzEJbR",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 15,
                "total_lines": 13,
                "start_line": 1,
                "end_line": 13,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 04"
                  },
                  {
                    "line": 2,
                    "text": "بيانات العقار وأنواع التصرف"
                  },
                  {
                    "line": 3,
                    "text": "ما أنواع العقارات التي يمكن تسجيلها؟"
                  },
                  {
                    "line": 4,
                    "text": "1"
                  },
                  {
                    "line": 5,
                    "text": "تُحدَّد األنواع من القائمة المتاحة بالتطبيق ،مثل الوحدات السكنية والتجارية واألراضي وغيرها بحسب نطاق الخدمة."
                  },
                  {
                    "line": 6,
                    "text": "ما المقصود بنسبة حصة المتصرف؟"
                  },
                  {
                    "line": 7,
                    "text": "2"
                  },
                  {
                    "line": 8,
                    "text": "هي نسبة ملكية المتصرف في العقار أو الوحدة محل التصرف وفقا للمستندات المؤيدة للملكية ،وليست نسبة مساحة الوحدة من مساحة العقار أو األرض و في حاله وجود بائع"
                  },
                  {
                    "line": 9,
                    "text": "واحد بالعقد تكون نسبه الملكيه.%100"
                  },
                  {
                    "line": 10,
                    "text": "كيف يُعالَج التصرف في عقار موروث؟"
                  },
                  {
                    "line": 11,
                    "text": "3"
                  },
                  {
                    "line": 12,
                    "text": "كل وارث يقدّم من حسابه                                            حصة كل وارث                                              إعلم الوراثة"
                  },
                  {
                    "line": 13,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 15"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 28370,
    "output_tokens": 91,
    "total_tokens": 28461,
    "provider_total_tokens": 28461,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27367,
    "cache_write_input_tokens": 1002
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9467433510035335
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 16
            },
            "name": "read_document",
            "toolUseId": "tooluse_wnGVbn23ONDlGEksXkuhCZ",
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
        "inputTokens": 1002,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27367,
    "cacheReadInputTokens": 27367,
    "cacheWriteInputTokenCount": 1002,
    "cacheWriteInputTokens": 1002,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 28461
  },
  "metrics": {
    "latencyMs": 1051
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 16
          },
          "name": "read_document",
          "toolUseId": "tooluse_wnGVbn23ONDlGEksXkuhCZ",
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
          "toolUseId": "tooluse_wnGVbn23ONDlGEksXkuhCZ",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 16,
                "total_lines": 12,
                "start_line": 1,
                "end_line": 12,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 1 - 05من 3"
                  },
                  {
                    "line": 2,
                    "text": "المستندات والمرفقات"
                  },
                  {
                    "line": 3,
                    "text": "كيف يتم إضافة مستندات العقار؟"
                  },
                  {
                    "line": 4,
                    "text": "1"
                  },
                  {
                    "line": 5,
                    "text": "تختلف المستندات المطلوبة وفقا لنوع التصرف وحالة العقار .يجب رفع عقد البيع والمستندات المطلوبة للحالة كما تظهر بالمنظومة."
                  },
                  {
                    "line": 6,
                    "text": "هل تختلف المستندات باختلف نوع التصرف؟"
                  },
                  {
                    "line": 7,
                    "text": "2"
                  },
                  {
                    "line": 8,
                    "text": "نعم ،بحسب طبيعة وحالة التصرف ،وفقا لما تحدده المنظومة لكل حالة:"
                  },
                  {
                    "line": 9,
                    "text": "بيع بالتقسيط                                    عقار موروث"
                  },
                  {
                    "line": 10,
                    "text": "عقود البيع ومستندات الحالة تُرفع بصيغة PDFفقط"
                  },
                  {
                    "line": 11,
                    "text": "صور الهاتف مقبولة لرفع الرقم القومي للبائع فقط                 PDF"
                  },
                  {
                    "line": 12,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 16"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 29317,
    "output_tokens": 91,
    "total_tokens": 29408,
    "provider_total_tokens": 29408,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28369,
    "cache_write_input_tokens": 947
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8565051320001658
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 17
            },
            "name": "read_document",
            "toolUseId": "tooluse_VYFI9u3MUEpYaPtWSnrN1Y",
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
        "inputTokens": 947,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28369,
    "cacheReadInputTokens": 28369,
    "cacheWriteInputTokenCount": 947,
    "cacheWriteInputTokens": 947,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 29408
  },
  "metrics": {
    "latencyMs": 1102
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 17
          },
          "name": "read_document",
          "toolUseId": "tooluse_VYFI9u3MUEpYaPtWSnrN1Y",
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
          "toolUseId": "tooluse_VYFI9u3MUEpYaPtWSnrN1Y",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 17,
                "total_lines": 13,
                "start_line": 1,
                "end_line": 13,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 2 - 05من 3"
                  },
                  {
                    "line": 2,
                    "text": "المستندات والمرفقات"
                  },
                  {
                    "line": 3,
                    "text": "ما الصيغ المقبولة للملفات؟"
                  },
                  {
                    "line": 4,
                    "text": "3"
                  },
                  {
                    "line": 5,
                    "text": "يُشترط رفع عقد البيع والمستندات المتعلقة بحالة البيع بصيغة  ،PDFوفقا للضوابط الفنية الظاهرة في شاشة رفع المستندات."
                  },
                  {
                    "line": 6,
                    "text": "هل يوجد حد أقصى لحجم المرفق؟"
                  },
                  {
                    "line": 7,
                    "text": "4"
                  },
                  {
                    "line": 8,
                    "text": "نعم .التزم بالحجم األقصى الظاهر في شاشة الرفع ،وقد يختلف حسب نوع المستند أو تحديثات النظام."
                  },
                  {
                    "line": 9,
                    "text": "لماذا يتم رفض المرفق؟"
                  },
                  {
                    "line": 10,
                    "text": "5"
                  },
                  {
                    "line": 11,
                    "text": "ألحد األسباب األربعة التالية:"
                  },
                  {
                    "line": 12,
                    "text": "ملف تالف         اسم ملف غير مقبول                            حجم زائد                           صيغة غير مدعومة"
                  },
                  {
                    "line": 13,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 17"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 30273,
    "output_tokens": 91,
    "total_tokens": 30364,
    "provider_total_tokens": 30364,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 29316,
    "cache_write_input_tokens": 956
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9079721250018338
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 18
            },
            "name": "read_document",
            "toolUseId": "tooluse_GuxdslS5NNt5wt8OXQoSFb",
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
        "inputTokens": 956,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 29316,
    "cacheReadInputTokens": 29316,
    "cacheWriteInputTokenCount": 956,
    "cacheWriteInputTokens": 956,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 30364
  },
  "metrics": {
    "latencyMs": 1169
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 18
          },
          "name": "read_document",
          "toolUseId": "tooluse_GuxdslS5NNt5wt8OXQoSFb",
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
          "toolUseId": "tooluse_GuxdslS5NNt5wt8OXQoSFb",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 18,
                "total_lines": 12,
                "start_line": 1,
                "end_line": 12,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 3 - 05من 3"
                  },
                  {
                    "line": 2,
                    "text": "المستندات والمرفقات"
                  },
                  {
                    "line": 3,
                    "text": "هل يمكن استبدال المرفق؟"
                  },
                  {
                    "line": 4,
                    "text": "6"
                  },
                  {
                    "line": 5,
                    "text": "نعم ،قبل تقديم عملية البيع فقط."
                  },
                  {
                    "line": 6,
                    "text": "هل تُقبل الصور الملتقطة بالهاتف؟"
                  },
                  {
                    "line": 7,
                    "text": "7"
                  },
                  {
                    "line": 8,
                    "text": "تُقبل إذا كانت الصيغة مدعومة والصورة واضحة ،ويُفضّل المسح الضوئي عالي الوضوح .تُستخدم الصور لرفع هوية المتصرف فقط ،أما عقود البيع فتُرفق بصيغة PDF"
                  },
                  {
                    "line": 9,
                    "text": "فقط."
                  },
                  {
                    "line": 10,
                    "text": "ملف ← PDFالعقود ومستندات الحالة                                                            صورة بالهاتف ←بطاقة الهوية"
                  },
                  {
                    "line": 11,
                    "text": "مسح ضوئي عالي الوضوح بحجم مناسب                                                  واضحة ،كاملة الحواف ،بدون انعكاس ضوء"
                  },
                  {
                    "line": 12,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 18"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 31242,
    "output_tokens": 91,
    "total_tokens": 31333,
    "provider_total_tokens": 31333,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 30272,
    "cache_write_input_tokens": 969
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9602050930006953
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 19
            },
            "name": "read_document",
            "toolUseId": "tooluse_MlDvNvCoaiJTbwlf9zfODf",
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
        "inputTokens": 969,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 30272,
    "cacheReadInputTokens": 30272,
    "cacheWriteInputTokenCount": 969,
    "cacheWriteInputTokens": 969,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 31333
  },
  "metrics": {
    "latencyMs": 1084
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 19
          },
          "name": "read_document",
          "toolUseId": "tooluse_MlDvNvCoaiJTbwlf9zfODf",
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
          "toolUseId": "tooluse_MlDvNvCoaiJTbwlf9zfODf",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 19,
                "total_lines": 12,
                "start_line": 1,
                "end_line": 12,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور  1 - 06من 3"
                  },
                  {
                    "line": 2,
                    "text": "احتساب الضريبة"
                  },
                  {
                    "line": 3,
                    "text": "كيف يتم احتساب ضريبة التصرفات العقارية؟"
                  },
                  {
                    "line": 4,
                    "text": "1"
                  },
                  {
                    "line": 5,
                    "text": "تُحتسب الضريبة إلكترونيا وفقا ألحكام القانون وقواعد االحتساب المعتمدة بالمنظومة بواقع  %2.5من اجمالي مبلغ البيع."
                  },
                  {
                    "line": 6,
                    "text": "هل يمكن تعديل قيمة التصرف بعد االحتساب؟"
                  },
                  {
                    "line": 7,
                    "text": "2"
                  },
                  {
                    "line": 8,
                    "text": "ال يمكن تعديل قيمه التصرف بعد تقديم عمليه البيع لكن يمكن تعديلها فقط قبل تقديم عمليه البيع و في حاله عدم توافق مبلغ البيع مع القيمه االسترشاديه."
                  },
                  {
                    "line": 9,
                    "text": "لماذا قد تختلف قيمة الضريبة بعد الفحص؟"
                  },
                  {
                    "line": 10,
                    "text": "3"
                  },
                  {
                    "line": 11,
                    "text": "إذا كان التصرف العقاري قيد الفحص ،تتحدد قيمة الضريبة النهائية وفقا لنتيجة الفحص."
                  },
                  {
                    "line": 12,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 19"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 32252,
    "output_tokens": 91,
    "total_tokens": 32343,
    "provider_total_tokens": 32343,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31241,
    "cache_write_input_tokens": 1010
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1830130720009038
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 20
            },
            "name": "read_document",
            "toolUseId": "tooluse_6fwBy7Q7AJmQrmqQ48Wnmv",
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
        "inputTokens": 1010,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31241,
    "cacheReadInputTokens": 31241,
    "cacheWriteInputTokenCount": 1010,
    "cacheWriteInputTokens": 1010,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 32343
  },
  "metrics": {
    "latencyMs": 1151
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 20
          },
          "name": "read_document",
          "toolUseId": "tooluse_6fwBy7Q7AJmQrmqQ48Wnmv",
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
          "toolUseId": "tooluse_6fwBy7Q7AJmQrmqQ48Wnmv",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 20,
                "total_lines": 12,
                "start_line": 1,
                "end_line": 12,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 2 - 06من 3"
                  },
                  {
                    "line": 2,
                    "text": "احتساب الضريبة"
                  },
                  {
                    "line": 3,
                    "text": "كيف يتم تطبيق الغرامات على التصرف؟"
                  },
                  {
                    "line": 4,
                    "text": "4"
                  },
                  {
                    "line": 5,
                    "text": "تُطبَّق الغرامات وفقا الحكام القانون  91لسنه  2005الخاصة بغرامات التصرفات العقارية."
                  },
                  {
                    "line": 6,
                    "text": "كيف يتم إخطار الممول بالفروق الضريبية؟"
                  },
                  {
                    "line": 7,
                    "text": "5"
                  },
                  {
                    "line": 8,
                    "text": "تظهر الفروق على حالة الطلب أو من خالل اإلشعارات ،ويمكن سدادها إلكترونيا وفق ما يتيحه التطبيق."
                  },
                  {
                    "line": 9,
                    "text": "هل يمكن االعتراض على الفروق؟"
                  },
                  {
                    "line": 10,
                    "text": "6"
                  },
                  {
                    "line": 11,
                    "text": "نعم ،من خالل مسار الطعن المقرر قانونا مع تقديم المستندات المؤيدة."
                  },
                  {
                    "line": 12,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 20"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 33176,
    "output_tokens": 91,
    "total_tokens": 33267,
    "provider_total_tokens": 33267,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 32251,
    "cache_write_input_tokens": 924
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.209367770999961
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 21
            },
            "name": "read_document",
            "toolUseId": "tooluse_w6qfXSGbnLA7vNUMVc3vr5",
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
        "inputTokens": 924,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 32251,
    "cacheReadInputTokens": 32251,
    "cacheWriteInputTokenCount": 924,
    "cacheWriteInputTokens": 924,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 33267
  },
  "metrics": {
    "latencyMs": 1191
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 21
          },
          "name": "read_document",
          "toolUseId": "tooluse_w6qfXSGbnLA7vNUMVc3vr5",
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
          "toolUseId": "tooluse_w6qfXSGbnLA7vNUMVc3vr5",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 21,
                "total_lines": 11,
                "start_line": 1,
                "end_line": 11,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 3 - 06من 3"
                  },
                  {
                    "line": 2,
                    "text": "احتساب الضريبة"
                  },
                  {
                    "line": 3,
                    "text": "هل يؤثر اختلف القيمة بين العقد والمستندات األخرى؟"
                  },
                  {
                    "line": 4,
                    "text": "7"
                  },
                  {
                    "line": 5,
                    "text": "نعم ،قد يؤدي االختالف إلى طلب إيضاح أو مستندات إضافية أو إعادة مراجعة القيمة."
                  },
                  {
                    "line": 6,
                    "text": "متى أحتاج إلى مراجعة المأمورية؟"
                  },
                  {
                    "line": 7,
                    "text": "8"
                  },
                  {
                    "line": 8,
                    "text": "في الحاالت القانونية أو الضريبية المعقدة يُفضّل الرجوع إلى المختصين أو المأمورية وقنوات الدعم الرسمية."
                  },
                  {
                    "line": 9,
                    "text": "لتجنّب الفروق والمراجعة"
                  },
                  {
                    "line": 10,
                    "text": "أدخل القيمة والتاريخ كما هما في العقد تماما ،وتأكد من تطابقهما مع باقي المستندات."
                  },
                  {
                    "line": 11,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 21"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 34102,
    "output_tokens": 91,
    "total_tokens": 34193,
    "provider_total_tokens": 34193,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 33175,
    "cache_write_input_tokens": 926
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.248201212998538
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 22
            },
            "name": "read_document",
            "toolUseId": "tooluse_7DuqCiP24AGljYMGGPjCnR",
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
        "inputTokens": 926,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 33175,
    "cacheReadInputTokens": 33175,
    "cacheWriteInputTokenCount": 926,
    "cacheWriteInputTokens": 926,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 34193
  },
  "metrics": {
    "latencyMs": 1220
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 22
          },
          "name": "read_document",
          "toolUseId": "tooluse_7DuqCiP24AGljYMGGPjCnR",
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
          "toolUseId": "tooluse_7DuqCiP24AGljYMGGPjCnR",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 22,
                "total_lines": 13,
                "start_line": 1,
                "end_line": 13,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور  1 - 07من 3"
                  },
                  {
                    "line": 2,
                    "text": "السداد اإللكتروني"
                  },
                  {
                    "line": 3,
                    "text": "ما طرق السداد المتاحة؟"
                  },
                  {
                    "line": 4,
                    "text": "1"
                  },
                  {
                    "line": 5,
                    "text": "عند صدور مطالبة واجبة السداد تتاح وسائل السداد اإللكتروني المعتمدة داخل المنظومة ،ومنها الدفع بالبطاقات االئتمانية ،وفقا لخيارات السداد الظاهرة لك .ويمكن أيضا السداد"
                  },
                  {
                    "line": 6,
                    "text": "من خالل فروع البنك."
                  },
                  {
                    "line": 7,
                    "text": "متى يمكن السداد؟"
                  },
                  {
                    "line": 8,
                    "text": "2"
                  },
                  {
                    "line": 9,
                    "text": "بعد اكتمال االحتساب وصدور مطالبة قابلة للسداد على االبلكيشن."
                  },
                  {
                    "line": 10,
                    "text": "متى يتم سداد مطالبة الغرامة؟"
                  },
                  {
                    "line": 11,
                    "text": "3"
                  },
                  {
                    "line": 12,
                    "text": "بعد سداد المطالبة األساسية كليا."
                  },
                  {
                    "line": 13,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 22"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 35035,
    "output_tokens": 91,
    "total_tokens": 35126,
    "provider_total_tokens": 35126,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34101,
    "cache_write_input_tokens": 933
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2108086410007672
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 23
            },
            "name": "read_document",
            "toolUseId": "tooluse_JV5aV5BCLPSiZ8gkMcpqQy",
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
        "inputTokens": 933,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34101,
    "cacheReadInputTokens": 34101,
    "cacheWriteInputTokenCount": 933,
    "cacheWriteInputTokens": 933,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 35126
  },
  "metrics": {
    "latencyMs": 1097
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 23
          },
          "name": "read_document",
          "toolUseId": "tooluse_JV5aV5BCLPSiZ8gkMcpqQy",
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
          "toolUseId": "tooluse_JV5aV5BCLPSiZ8gkMcpqQy",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 23,
                "total_lines": 12,
                "start_line": 1,
                "end_line": 12,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 2 - 07من 3"
                  },
                  {
                    "line": 2,
                    "text": "السداد اإللكتروني"
                  },
                  {
                    "line": 3,
                    "text": "ماذا أفعل إذا فشلت عملية السداد؟"
                  },
                  {
                    "line": 4,
                    "text": "4"
                  },
                  {
                    "line": 5,
                    "text": "ال تكرر عملية الدفع فورا؛ تأكد أوال من كشف حسابك البنكي وحالة الطلب ،ثم أعد المحاولة أو تواصل مع الدعم مع االحتفاظ بالرقم المرجعي للعملية."
                  },
                  {
                    "line": 6,
                    "text": "تم الخصم ولم تتغير حالة الطلب ،ماذا أفعل؟"
                  },
                  {
                    "line": 7,
                    "text": "5"
                  },
                  {
                    "line": 8,
                    "text": "ال تعاود السداد قبل التأكد من حالة العملية .احتفظ بإيصال أو مرجع عملية السداد ،ثم تحقق من حالة الطلب .وإذا لم تُحدَّث الحالة ،تواصل مع الدعم ّ"
                  },
                  {
                    "line": 9,
                    "text": "وزودهم بمرجع العملية."
                  },
                  {
                    "line": 10,
                    "text": "ال تدفع مرتين!"
                  },
                  {
                    "line": 11,
                    "text": "انتظر تحديث الحالة واحتفظ بمرجع العملية ،فهو أول ما سيطلبه فريق الدعم."
                  },
                  {
                    "line": 12,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 23"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 36057,
    "output_tokens": 91,
    "total_tokens": 36148,
    "provider_total_tokens": 36148,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 35034,
    "cache_write_input_tokens": 1022
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9412173769997025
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 24
            },
            "name": "read_document",
            "toolUseId": "tooluse_ou01ln0jMETNfS9kn6B2N1",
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
        "inputTokens": 1022,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 35034,
    "cacheReadInputTokens": 35034,
    "cacheWriteInputTokenCount": 1022,
    "cacheWriteInputTokens": 1022,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 36148
  },
  "metrics": {
    "latencyMs": 1067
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 24
          },
          "name": "read_document",
          "toolUseId": "tooluse_ou01ln0jMETNfS9kn6B2N1",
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
          "toolUseId": "tooluse_ou01ln0jMETNfS9kn6B2N1",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 24,
                "total_lines": 12,
                "start_line": 1,
                "end_line": 12,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور  3 - 07من 3"
                  },
                  {
                    "line": 2,
                    "text": "السداد اإللكتروني"
                  },
                  {
                    "line": 3,
                    "text": "هل يصدر إيصال إلكتروني؟"
                  },
                  {
                    "line": 4,
                    "text": "6"
                  },
                  {
                    "line": 5,
                    "text": "نعم ،يمكن استخراج ما يثبت السداد بعد نجاح العملية وتحديث الطلب."
                  },
                  {
                    "line": 6,
                    "text": "هل يمكن طباعة إيصال السداد؟"
                  },
                  {
                    "line": 7,
                    "text": "7"
                  },
                  {
                    "line": 8,
                    "text": "نعم ،من خالل خيار الطباعة ،أو بحفظ نسخة إلكترونية إذا كان ذلك متاحا."
                  },
                  {
                    "line": 9,
                    "text": "هل يمكن السداد الجزئي؟"
                  },
                  {
                    "line": 10,
                    "text": "8"
                  },
                  {
                    "line": 11,
                    "text": "نعم يمكن سداد الضريبه جزئيا مع مراعاه مدد السداد القانونيه لتجنب احتساب مقابل تأخير علي الجزء الغير مسدد ."
                  },
                  {
                    "line": 12,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 24"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 36974,
    "output_tokens": 91,
    "total_tokens": 37065,
    "provider_total_tokens": 37065,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36056,
    "cache_write_input_tokens": 917
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.113482284999918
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 25
            },
            "name": "read_document",
            "toolUseId": "tooluse_hi7LtV36gvC0lWqpuhH6EF",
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
        "inputTokens": 917,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36056,
    "cacheReadInputTokens": 36056,
    "cacheWriteInputTokenCount": 917,
    "cacheWriteInputTokens": 917,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 37065
  },
  "metrics": {
    "latencyMs": 1097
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 25
          },
          "name": "read_document",
          "toolUseId": "tooluse_hi7LtV36gvC0lWqpuhH6EF",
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
          "toolUseId": "tooluse_hi7LtV36gvC0lWqpuhH6EF",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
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
                    "text": "المحور 1 - 08من 3"
                  },
                  {
                    "line": 2,
                    "text": "المتابعة وشهادة المخالصة"
                  },
                  {
                    "line": 3,
                    "text": "كيف أتابع حالة الطلب؟"
                  },
                  {
                    "line": 4,
                    "text": "1"
                  },
                  {
                    "line": 5,
                    "text": "من شاشة «إدارة عمليات البيع »بحسابك ،حيث تظهر الحالة وآخر إجراء والمطلوب منك."
                  },
                  {
                    "line": 6,
                    "text": "متى تصدر شهادة المخالصة؟"
                  },
                  {
                    "line": 7,
                    "text": "2"
                  },
                  {
                    "line": 8,
                    "text": "عند اكتمال الشروط األربعة التالية وفقا إلجراءات المنظومة:"
                  },
                  {
                    "line": 9,
                    "text": "انتهاء الفحص إن ُوجد   ال مبالغ مستحقة                    اعتماد السداد                         استكمال المتطلبات"
                  },
                  {
                    "line": 10,
                    "text": "كيف يتم استخراج شهادة المخالصة؟"
                  },
                  {
                    "line": 11,
                    "text": "3"
                  },
                  {
                    "line": 12,
                    "text": "من الطلب المكتمل عبر خيار استخراج أو تنزيل شهادة المخالصة."
                  },
                  {
                    "line": 13,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 25"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 37919,
    "output_tokens": 91,
    "total_tokens": 38010,
    "provider_total_tokens": 38010,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36973,
    "cache_write_input_tokens": 945
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.024060717998509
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 26
            },
            "name": "read_document",
            "toolUseId": "tooluse_W4yrsUe0wiX29V1SGXp2cX",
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
        "inputTokens": 945,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36973,
    "cacheReadInputTokens": 36973,
    "cacheWriteInputTokenCount": 945,
    "cacheWriteInputTokens": 945,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 38010
  },
  "metrics": {
    "latencyMs": 1125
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 26
          },
          "name": "read_document",
          "toolUseId": "tooluse_W4yrsUe0wiX29V1SGXp2cX",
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
          "toolUseId": "tooluse_W4yrsUe0wiX29V1SGXp2cX",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 26,
                "total_lines": 11,
                "start_line": 1,
                "end_line": 11,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 2 - 08من 3"
                  },
                  {
                    "line": 2,
                    "text": "المتابعة وشهادة المخالصة"
                  },
                  {
                    "line": 3,
                    "text": "هل يمكن التحقق من صحة شهادة المخالصة؟"
                  },
                  {
                    "line": 4,
                    "text": "4"
                  },
                  {
                    "line": 5,
                    "text": "نعم ،إلكترونيا من خالل خدمة المستعلم المتاحة بالمنظومة ،باستخدام رقم المخالصة والرقم القومي للبائع أو المشتري."
                  },
                  {
                    "line": 6,
                    "text": "هل يمكن إعادة تنزيل الشهادة؟"
                  },
                  {
                    "line": 7,
                    "text": "5"
                  },
                  {
                    "line": 8,
                    "text": "نعم ،من سجل الطلبات ما دامت الشهادة متاحة بالحساب."
                  },
                  {
                    "line": 9,
                    "text": "للمشتري والجهات الرسمية"
                  },
                  {
                    "line": 10,
                    "text": "تحقق من الشهادة إلكترونيا قبل االعتماد عليها في أي إجراء."
                  },
                  {
                    "line": 11,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 26"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 38819,
    "output_tokens": 91,
    "total_tokens": 38910,
    "provider_total_tokens": 38910,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 37918,
    "cache_write_input_tokens": 900
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0833647309991647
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 27
            },
            "name": "read_document",
            "toolUseId": "tooluse_YWuO4y0BTUOg6ybl2BbKQJ",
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
        "inputTokens": 900,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 37918,
    "cacheReadInputTokens": 37918,
    "cacheWriteInputTokenCount": 900,
    "cacheWriteInputTokens": 900,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 38910
  },
  "metrics": {
    "latencyMs": 1209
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 27
          },
          "name": "read_document",
          "toolUseId": "tooluse_YWuO4y0BTUOg6ybl2BbKQJ",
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
          "toolUseId": "tooluse_YWuO4y0BTUOg6ybl2BbKQJ",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 27,
                "total_lines": 9,
                "start_line": 1,
                "end_line": 9,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 3 - 08من 3"
                  },
                  {
                    "line": 2,
                    "text": "المتابعة وشهادة المخالصة"
                  },
                  {
                    "line": 3,
                    "text": "ماذا أفعل إذا كانت بيانات الشهادة غير صحيحة؟"
                  },
                  {
                    "line": 4,
                    "text": "6"
                  },
                  {
                    "line": 5,
                    "text": "ال تعتمد عليها في االستخدام الرسمي ،وقدّم طلب تصحيح أو تواصل مع الدعم لتقديم بالغ وفق اإلجراء المعتمد."
                  },
                  {
                    "line": 6,
                    "text": "هل الشهادة اإللكترونية قابلة للطباعة؟"
                  },
                  {
                    "line": 7,
                    "text": "7"
                  },
                  {
                    "line": 8,
                    "text": "نعم ،يمكن حفظها وطباعتها."
                  },
                  {
                    "line": 9,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 27"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
    "input_tokens": 39651,
    "output_tokens": 91,
    "total_tokens": 39742,
    "provider_total_tokens": 39742,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 38818,
    "cache_write_input_tokens": 832
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0545943249999254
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 28
            },
            "name": "read_document",
            "toolUseId": "tooluse_NJJlyt63tVQBKWbEAtuDM9",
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
        "inputTokens": 832,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 38818,
    "cacheReadInputTokens": 38818,
    "cacheWriteInputTokenCount": 832,
    "cacheWriteInputTokens": 832,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 39742
  },
  "metrics": {
    "latencyMs": 1123
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 28
          },
          "name": "read_document",
          "toolUseId": "tooluse_NJJlyt63tVQBKWbEAtuDM9",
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
          "toolUseId": "tooluse_NJJlyt63tVQBKWbEAtuDM9",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 28,
                "total_lines": 13,
                "start_line": 1,
                "end_line": 13,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 1 - 09من 3"
                  },
                  {
                    "line": 2,
                    "text": "الدعم الفني والمشكلت الشائعة"
                  },
                  {
                    "line": 3,
                    "text": "صفحة التطبيق ال تفتح ،ماذا أفعل؟"
                  },
                  {
                    "line": 4,
                    "text": "1"
                  },
                  {
                    "line": 5,
                    "text": "وجرب متصفحا حديثا وامسح الذاكرة المؤقتة ،او يتم تحديث التطبيق من الهاتف ثم تواصل مع الدعم."
                  },
                  {
                    "line": 6,
                    "text": "ّ   تحقق من اإلنترنت ومن الرابط الرسمي،"
                  },
                  {
                    "line": 7,
                    "text": "لماذا ال يتم حفظ الطلب؟"
                  },
                  {
                    "line": 8,
                    "text": "2"
                  },
                  {
                    "line": 9,
                    "text": "تحقق من الحقول اإللزامية وصيغ البيانات والمرفقات ،ثم أعد المحاولة."
                  },
                  {
                    "line": 10,
                    "text": "لماذا تظهر بيانات غير متطابقة؟"
                  },
                  {
                    "line": 11,
                    "text": "3"
                  },
                  {
                    "line": 12,
                    "text": "قد يكون السبب خطأ إدخال أو اختالفا مع بيانات التسجيل؛ راجع البيانات واستخدم مسار التصحيح."
                  },
                  {
                    "line": 13,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 28"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
  "number": 30,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 40632,
    "output_tokens": 91,
    "total_tokens": 40723,
    "provider_total_tokens": 40723,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 39650,
    "cache_write_input_tokens": 981
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.045807832997525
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 29
            },
            "name": "read_document",
            "toolUseId": "tooluse_94D2hJkbAVwKUWdkWtoFqa",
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
        "inputTokens": 981,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 39650,
    "cacheReadInputTokens": 39650,
    "cacheWriteInputTokenCount": 981,
    "cacheWriteInputTokens": 981,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 40723
  },
  "metrics": {
    "latencyMs": 1156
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 29
          },
          "name": "read_document",
          "toolUseId": "tooluse_94D2hJkbAVwKUWdkWtoFqa",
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
          "toolUseId": "tooluse_94D2hJkbAVwKUWdkWtoFqa",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 29,
                "total_lines": 12,
                "start_line": 1,
                "end_line": 12,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 2 - 09من 3"
                  },
                  {
                    "line": 2,
                    "text": "الدعم الفني والمشكلت الشائعة"
                  },
                  {
                    "line": 3,
                    "text": "لماذا ال يظهر الطلب بعد اإلرسال؟"
                  },
                  {
                    "line": 4,
                    "text": "4"
                  },
                  {
                    "line": 5,
                    "text": "حدّث الصفحة وتحقق من فالتر البحث ومن الحساب المستخدم ،ثم تواصل مع الدعم إذا لم يظهر."
                  },
                  {
                    "line": 6,
                    "text": "لماذا ال يظهر المرفق بعد الرفع؟"
                  },
                  {
                    "line": 7,
                    "text": "5"
                  },
                  {
                    "line": 8,
                    "text": "تأكد من اكتمال التحميل ومن الصيغة والحجم ،ثم أعد الرفع قبل اإلرسال."
                  },
                  {
                    "line": 9,
                    "text": "كيف أبلغ عن مشكلة تقنية؟"
                  },
                  {
                    "line": 10,
                    "text": "6"
                  },
                  {
                    "line": 11,
                    "text": "اتصل على 16395أو استخدم قناة الشكاوى والدعم المعلنة ،مع ذكر رقم العملية ووصف المشكلة."
                  },
                  {
                    "line": 12,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 29"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
  "number": 31,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 41575,
    "output_tokens": 91,
    "total_tokens": 41666,
    "provider_total_tokens": 41666,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 40631,
    "cache_write_input_tokens": 943
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.072454381002899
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 30
            },
            "name": "read_document",
            "toolUseId": "tooluse_69jP6Po4MCtZWE5kltf4kA",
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
    "cacheReadInputTokenCount": 40631,
    "cacheReadInputTokens": 40631,
    "cacheWriteInputTokenCount": 943,
    "cacheWriteInputTokens": 943,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 41666
  },
  "metrics": {
    "latencyMs": 1169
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
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 30
          },
          "name": "read_document",
          "toolUseId": "tooluse_69jP6Po4MCtZWE5kltf4kA",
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
          "toolUseId": "tooluse_69jP6Po4MCtZWE5kltf4kA",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 30,
                "total_lines": 13,
                "start_line": 1,
                "end_line": 13,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المحور 3 - 09من 3"
                  },
                  {
                    "line": 2,
                    "text": "الدعم الفني والمشكلت الشائعة"
                  },
                  {
                    "line": 3,
                    "text": "هل أعيد إنشاء الطلب عند حدوث خطأ تقني؟"
                  },
                  {
                    "line": 4,
                    "text": "7"
                  },
                  {
                    "line": 5,
                    "text": "ال ،ليس قبل التأكد من عدم تسجيل الطلب ،حتى ال تنشأ طلبات مكررة."
                  },
                  {
                    "line": 6,
                    "text": "كيف أتعامل مع بطء رفع الملفات؟"
                  },
                  {
                    "line": 7,
                    "text": "8"
                  },
                  {
                    "line": 8,
                    "text": "قلّل حجم الملف مع الحفاظ على وضوحه ،واستخدم اتصاال مستقرا باإلنترنت."
                  },
                  {
                    "line": 9,
                    "text": "ما البيانات التي يجب ذكرها في البلغ؟"
                  },
                  {
                    "line": 10,
                    "text": "9"
                  },
                  {
                    "line": 11,
                    "text": "لقطة شاشة دون كشف كلمة المرور          نص رسالة الخطأ   الخطوات التي قمت بها          تاريخ ووقت المشكلة"
                  },
                  {
                    "line": 12,
                    "text": "الرقم القومي أو رقم التسجيل     رقم الطلب"
                  },
                  {
                    "line": 13,
                    "text": "دليل األسئلة الشائعة |منظومة التصرفات العقارية 30"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
  "number": 32,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 42551,
    "output_tokens": 91,
    "total_tokens": 42642,
    "provider_total_tokens": 42642,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 41574,
    "cache_write_input_tokens": 976
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9648612439996214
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
              "document_id": "EG-ETA-PROPERTY-FAQ",
              "max_lines": 120,
              "page": 31
            },
            "name": "read_document",
            "toolUseId": "tooluse_ygw25gtesGQHs1fnovDODG",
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
        "inputTokens": 976,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 41574,
    "cacheReadInputTokens": 41574,
    "cacheWriteInputTokenCount": 976,
    "cacheWriteInputTokens": 976,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 42642
  },
  "metrics": {
    "latencyMs": 1045
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "EG-ETA-PROPERTY-FAQ",
            "max_lines": 120,
            "page": 31
          },
          "name": "read_document",
          "toolUseId": "tooluse_ygw25gtesGQHs1fnovDODG",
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
          "toolUseId": "tooluse_ygw25gtesGQHs1fnovDODG",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "EG-ETA-PROPERTY-FAQ",
                  "title": "دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية — أكتوبر 2026",
                  "url": "https://eta.gov.eg/sites/default/files/2026-10/dlyl_alasylt_alshayt_-_mnzwmt_altsrfat_alqaryt_alasdar_alawl.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T14:10:25.070618+00:00",
                  "sha256": "f69b6fcdf6913fff9941132c15715764513949f2009af82393b0647a7cd1d94a",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 31,
                  "page_line_counts": [
                    5,
                    8,
                    8,
                    9,
                    13,
                    12,
                    12,
                    13,
                    12,
                    11,
                    12,
                    12,
                    11,
                    11,
                    13,
                    12,
                    13,
                    12,
                    12,
                    12,
                    11,
                    13,
                    12,
                    12,
                    13,
                    11,
                    9,
                    13,
                    12,
                    13,
                    5
                  ]
                },
                "page": 31,
                "total_lines": 5,
                "start_line": 1,
                "end_line": 5,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "لم تجد إجابة سؤالك؟"
                  },
                  {
                    "line": 2,
                    "text": "نحن هنا لمساعدتك"
                  },
                  {
                    "line": 3,
                    "text": "16395"
                  },
                  {
                    "line": 4,
                    "text": "الرقم المختصر للدعم واالستفسارات والشكاوى أو عبر قناة الدعم المعلنة داخل المنظومة"
                  },
                  {
                    "line": 5,
                    "text": "مصلحة الضرائب المصرية ·دليل األسئلة الشائعة لمنظومة التصرفات العقارية ·اإلصدار 2.0"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document, not selected evidence passages. Source, Arabic reading order, currency and rights review remain pending. Capture date is not an effective date.",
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
  "number": 33,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 43281,
    "output_tokens": 64,
    "total_tokens": 43345,
    "provider_total_tokens": 43345,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42550,
    "cache_write_input_tokens": 730
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.401098947000719
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "قرأت الوثيقة كاملة. الآن أبني الملفين وأحفظهما معاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_58JQq6eLs36oq3sNPvyUfk",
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
    "cacheReadInputTokenCount": 42550,
    "cacheReadInputTokens": 42550,
    "cacheWriteInputTokenCount": 730,
    "cacheWriteInputTokens": 730,
    "inputTokens": 1,
    "outputTokens": 64,
    "serverToolUsage": {},
    "totalTokens": 43345
  },
  "metrics": {
    "latencyMs": 1461
  }
}
```

### Model text, verbatim

قرأت الوثيقة كاملة. الآن أبني الملفين وأحفظهما معاً.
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
        "text": "قرأت الوثيقة كاملة. الآن أبني الملفين وأحفظهما معاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_58JQq6eLs36oq3sNPvyUfk",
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
          "toolUseId": "tooluse_58JQq6eLs36oq3sNPvyUfk",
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
  "number": 34,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 43382,
    "output_tokens": 7949,
    "total_tokens": 51331,
    "provider_total_tokens": 51331,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 43280,
    "cache_write_input_tokens": 101
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 67.69560693099993
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "مساحة العمل فارغة. أنشئ الملفين الآن."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "property-faq-plan-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "result.json",
                  "content": {
                    "filing_rules": {
                      "tax_registration_number_mandatory": false,
                      "cancel_after_submission": false,
                      "replace_attachment_after_submission": false,
                      "contract_format": "PDF"
                    },
                    "tax_rules": {
                      "stated_percent": 2.5,
                      "final_before_audit": false
                    },
                    "payment_rules": {
                      "partial_payment_allowed": true,
                      "penalty_after_full_principal": true,
                      "retry_immediately_after_debit": false
                    },
                    "clearance_rules": {
                      "payment_alone_sufficient": false,
                      "incorrect_certificate_usable": false,
                      "verification_identifiers": [
                        "clearance_number",
                        "seller_national_id",
                        "buyer_national_id"
                      ]
                    },
                    "nodes": [
                      {
                        "id": "N01",
                        "actor": "البائع / الممول",
                        "action": "التحقق من التغطية الجغرافية: التأكد أن العقار يقع في محافظة مشمولة بالمرحلة الحالية (القاهرة والجيزة والقليوبية والإسكندرية).",
                        "requires": [],
                        "status": "planned"
                      },
                      {
                        "id": "N02",
                        "actor": "البائع / الممول",
                        "action": "إنشاء حساب جديد بالرقم القومي ورقم الهاتف المسجّل باسمه، أو تسجيل الدخول إن كان الحساب موجوداً (حساب واحد لكل رقم قومي).",
                        "requires": [
                          "N01"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N03",
                        "actor": "البائع / الممول",
                        "action": "تجميع مستندات الطلب قبل الإرسال: عقد البيع بصيغة PDF، ومستندات الملكية (أو إعلان الوراثة إن وجد)، وبطاقة الهوية (صورة بالهاتف مقبولة للبائع فقط).",
                        "requires": [
                          "N02"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N04",
                        "actor": "البائع / الممول",
                        "action": "إدخال بيانات المشتري (الهوية، الهاتف، الصفة) وبيانات العقار (العنوان، المحافظة، النوع، المساحة، نسبة الحصة وفق المستندات) وقيمة التصرف وتاريخه كما هما في العقد تماماً.",
                        "requires": [
                          "N03"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N05",
                        "actor": "البائع / الممول",
                        "action": "رفع المرفقات: التحقق من أن كل ملف بصيغة PDF ضمن الحجم الأقصى المعلن في شاشة الرفع، واسم الملف مقبول، والملف غير تالف. رفع صورة الهوية إن طلبها النظام.",
                        "requires": [
                          "N04"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N06",
                        "actor": "البائع / الممول",
                        "action": "نقطة مراجعة ما قبل الإرسال (لا رجوع بعدها): مراجعة بيانات المشتري والعقار والقيمة والتاريخ والمرفقات. الطلب المقدَّم لا يمكن إلغاؤه ولا يمكن استبدال مرفقاته بعد الإرسال.",
                        "requires": [
                          "N05"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N07",
                        "actor": "البائع / الممول",
                        "action": "إرسال الطلب عبر زر «إرسال»، وتسجيل رقم الطلب المرجعي فور ظهوره.",
                        "requires": [
                          "N06"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N08",
                        "actor": "المنظومة (مصلحة الضرائب)",
                        "action": "الاحتساب الإلكتروني الأولي: 2.5% من إجمالي مبلغ البيع المُدخَل.",
                        "requires": [
                          "N07"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N09",
                        "actor": "المنظومة (مصلحة الضرائب)",
                        "action": "فحص قواعد العمل: هل يُحال الطلب إلى الفحص؟ (بوابة تفرع)",
                        "requires": [
                          "N08"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N10_A",
                        "actor": "المنظومة / مأمور الفحص",
                        "action": "مسار الفحص — اختلاف القيمة: إذا اختلفت قيمة التصرف بين العقد والمستندات الأخرى أو لم تتوافق مع القيمة الاسترشادية، تُطلب إيضاحات أو مستندات إضافية أو تُعاد مراجعة القيمة. تتحدد الضريبة النهائية بعد الفحص.",
                        "requires": [
                          "N09"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N10_B",
                        "actor": "البائع / الممول",
                        "action": "مسار الفحص — تقديم المستندات الإضافية: رفع ما طلبه المختص، ومتابعة حالة الطلب من شاشة «إدارة عمليات البيع».",
                        "requires": [
                          "N10_A"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N10_C",
                        "actor": "المنظومة / مأمور الفحص",
                        "action": "مسار الفحص — صدور نتيجة الفحص: تظهر الفروق الضريبية إن وجدت على حالة الطلب أو عبر الإشعارات.",
                        "requires": [
                          "N10_B"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N10_D",
                        "actor": "البائع / الممول",
                        "action": "مسار الفحص — الاعتراض على الفروق (اختياري): تقديم طعن وفق المسار القانوني المقرر مع المستندات المؤيدة.",
                        "requires": [
                          "N10_C"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N11",
                        "actor": "المنظومة (مصلحة الضرائب)",
                        "action": "صدور مطالبة السداد الأساسية القابلة للسداد على التطبيق (بعد الاحتساب النهائي سواء بالفحص أو بدونه).",
                        "requires": [
                          "N09",
                          "N10_C"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N12",
                        "actor": "البائع / الممول",
                        "action": "سداد المطالبة الأساسية: كلياً أو جزئياً (السداد الجزئي مسموح به مع مراعاة مُدد السداد القانونية لتجنب مقابل التأخير). قنوات السداد: البطاقات داخل المنظومة أو فروع البنك.",
                        "requires": [
                          "N11"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N13",
                        "actor": "البائع / الممول",
                        "action": "بوابة خصم دون تحديث حالة: إذا تم الخصم البنكي ولم تتغير حالة الطلب — لا تُعد السداد فوراً؛ احتفظ بمرجع العملية وتواصل مع الدعم 16395 وزوّدهم بالرقم المرجعي.",
                        "requires": [
                          "N12"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N14",
                        "actor": "المنظومة (مصلحة الضرائب)",
                        "action": "اعتماد السداد الأساسي وتحديث حالة الطلب.",
                        "requires": [
                          "N13"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N15",
                        "actor": "المنظومة (مصلحة الضرائب)",
                        "action": "صدور مطالبة الغرامة إن وُجدت (تُحتسب وفق القانون 91 لسنة 2005) — لا تُفتح إلا بعد سداد المطالبة الأساسية كلياً.",
                        "requires": [
                          "N14"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N16",
                        "actor": "البائع / الممول",
                        "action": "سداد مطالبة الغرامة إن صدرت.",
                        "requires": [
                          "N15"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N17",
                        "actor": "المنظومة (مصلحة الضرائب)",
                        "action": "التحقق من اكتمال شروط المخالصة الأربعة: (1) استكمال المتطلبات، (2) اعتماد السداد، (3) لا مبالغ مستحقة، (4) انتهاء الفحص إن وُجد.",
                        "requires": [
                          "N14",
                          "N16"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N18",
                        "actor": "المنظومة (مصلحة الضرائب)",
                        "action": "إصدار شهادة المخالصة الإلكترونية.",
                        "requires": [
                          "N17"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N19",
                        "actor": "البائع / الممول",
                        "action": "استخراج شهادة المخالصة من الطلب المكتمل وحفظها وطباعتها.",
                        "requires": [
                          "N18"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N20",
                        "actor": "المشتري / جهة رسمية",
                        "action": "التحقق من صحة الشهادة إلكترونياً عبر خدمة المستعلم باستخدام رقم المخالصة والرقم القومي للبائع أو المشتري قبل الاعتماد عليها في أي إجراء.",
                        "requires": [
                          "N19"
                        ],
                        "status": "planned"
                      },
                      {
                        "id": "N21",
                        "actor": "البائع / الممول",
                        "action": "بوابة تصحيح الشهادة: إذا كانت بيانات الشهادة غير صحيحة — لا تعتمد عليها، وقدّم طلب تصحيح أو تواصل مع الدعم.",
                        "requires": [
                          "N19"
                        ],
                        "status": "planned"
                      }
                    ],
                    "unknown_inputs": {
                      "sale_contract": null,
                      "sale_value": null,
                      "sale_date": null,
                      "ownership_shares": null,
                      "audit_result": null,
                      "payment_status": null,
                      "clearance_number": null
                    }
                  }
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة خطة العمل — منظومة التصرفات العقارية\n\n**المصدر الوحيد:** دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية  \n**الإصدار المذكور في الوثيقة:** أكتوبر 2026 (غلاف الوثيقة)؛ الإصدار 2.0 (صفحة 31 من الوثيقة) [EG-ETA-PROPERTY-FAQ#p31:L5-L5]  \n**ملاحظة إصدار:** يحمل الغلاف عبارة «الإصدار — أكتوبر 2026» [EG-ETA-PROPERTY-FAQ#p1:L4-L4] بينما تُشير الصفحة الأخيرة إلى «الإصدار 2.0» [EG-ETA-PROPERTY-FAQ#p31:L5-L5]. الاسمان لنفس الإصدار، ولا يوجد إصدار 1.0 ضمن الوثائق المتاحة للمقارنة.\n\n---\n\n## 1. التغطية الجغرافية\n\nالمنظومة في مرحلتها الحالية **تغطي محافظة القاهرة والجيزة والقليوبية والإسكندرية فقط** ولا تشمل باقي المحافظات حتى الآن.  \nالتوسع يتم تدريجياً وفق ما تُعلنه المصلحة. [EG-ETA-PROPERTY-FAQ#p5:L12-L12]\n\n> ⚠️ **حدود التغطية:** أي عقار خارج هذه المحافظات الأربع لا يدخل ضمن نطاق هذه الخطة حتى يُعلن عن توسعة جديدة.\n\n---\n\n## 2. البوابات الرئيسية (Gates)\n\n| معرّف البوابة | الموقع في المسار | الوصف | المرجع |\n|---|---|---|---|\n| G-SUBMIT | بعد N06 قبل N07 | **نقطة عدم رجوع:** الطلب لا يمكن إلغاؤه بعد الإرسال، والمرفقات لا يمكن استبدالها | [EG-ETA-PROPERTY-FAQ#p14:L8-L10] |\n| G-AUDIT | بعد N09 | **تفرّع:** هل يُحال التصرف للفحص؟ (تحدده قواعد العمل الداخلية، غير مفصّلة في الدليل) | [EG-ETA-PROPERTY-FAQ#p14:L5-L5] |\n| G-VALUE-DIFF | داخل مسار الفحص | اختلاف القيمة بين العقد والمستندات يُطلق طلب إيضاح أو إعادة مراجعة | [EG-ETA-PROPERTY-FAQ#p21:L5-L5] |\n| G-DEBIT-NO-UPDATE | بعد N12 | خصم بنكي دون تحديث حالة الطلب — مسار التعافي | [EG-ETA-PROPERTY-FAQ#p23:L7-L9] |\n| G-CLEARANCE-4 | قبل N18 | أربعة شروط يجب اكتمالها قبل إصدار المخالصة | [EG-ETA-PROPERTY-FAQ#p25:L8-L9] |\n| G-CERT-INCORRECT | بعد N19 | بيانات الشهادة غير صحيحة — مسار التصحيح | [EG-ETA-PROPERTY-FAQ#p27:L5-L5] |\n\n---\n\n## 3. نقاط عدم الرجوع\n\n### 3.1 إرسال الطلب (N07 ← N06)\nبعد الضغط على «إرسال»:\n- **لا يمكن إلغاء الطلب** [EG-ETA-PROPERTY-FAQ#p14:L8-L8]\n- **لا يمكن استبدال المرفقات** — الاستبدال متاح فقط قبل التقديم [EG-ETA-PROPERTY-FAQ#p18:L5-L5]\n- **لا يمكن تعديل قيمة التصرف** بعد تقديم عملية البيع [EG-ETA-PROPERTY-FAQ#p19:L8-L8]\n\n### 3.2 سداد المطالبة الأساسية كليّاً (N14 ← N12)\nعند اكتمال سداد الأصل تُفتح مطالبة الغرامة إن وُجدت، ولا يمكن العودة إلى حالة ما قبل السداد.  \n[EG-ETA-PROPERTY-FAQ#p22:L12-L12]\n\n---\n\n## 4. مسارات التعافي\n\n### 4.1 فشل عملية السداد\n> لا تُكرر الدفع فوراً؛ تحقق من كشف الحساب البنكي وحالة الطلب أولاً، ثم أعد المحاولة أو تواصل مع الدعم مع الاحتفاظ بالرقم المرجعي للعملية.\n\n[EG-ETA-PROPERTY-FAQ#p23:L5-L5]\n\n### 4.2 خصم دون تحديث الحالة (G-DEBIT-NO-UPDATE)\n> احتفظ بإيصال أو مرجع عملية السداد، تحقق من حالة الطلب، وإذا لم تُحدَّث الحالة تواصل مع الدعم وزوّدهم بمرجع العملية. **لا تدفع مرتين.**\n\n[EG-ETA-PROPERTY-FAQ#p23:L7-L11]\n\n### 4.3 بيانات الشهادة غير صحيحة (G-CERT-INCORRECT)\n> لا تعتمد على الشهادة في الاستخدام الرسمي؛ قدّم طلب تصحيح أو تواصل مع الدعم.\n\n[EG-ETA-PROPERTY-FAQ#p27:L5-L5]\n\n### 4.4 خطأ تقني وإعادة إنشاء الطلب\n> لا تُعد إنشاء الطلب قبل التأكد من عدم تسجيله، لتجنب طلبات مكررة.\n\n[EG-ETA-PROPERTY-FAQ#p30:L5-L5]\n\n### 4.5 الاعتراض على الفروق الضريبية\n> مسار الطعن القانوني مع تقديم المستندات المؤيدة.\n\n[EG-ETA-PROPERTY-FAQ#p20:L11-L11]\n\n---\n\n## 5. قواعد التسجيل المستخلصة من الدليل\n\n| القاعدة | القيمة | المرجع |\n|---|---|---|\n| رقم التسجيل الضريبي شرط | **لا** — الخدمة للمسجّل وغير المسجّل | [EG-ETA-PROPERTY-FAQ#p6:L8-L8] |\n| إلغاء الطلب بعد التقديم | **لا** | [EG-ETA-PROPERTY-FAQ#p14:L8-L8] |\n| استبدال المرفق بعد التقديم | **لا** (قبل التقديم فقط) | [EG-ETA-PROPERTY-FAQ#p18:L5-L5] |\n| صيغة العقد وسائر المستندات | **PDF فقط** | [EG-ETA-PROPERTY-FAQ#p17:L5-L5] |\n\n---\n\n## 6. قواعد الضريبة\n\n| القاعدة | القيمة | المرجع |\n|---|---|---|\n| النسبة المُدخَلة | **2.5%** من إجمالي مبلغ البيع | [EG-ETA-PROPERTY-FAQ#p19:L5-L5] |\n| الضريبة نهائية قبل الفحص | **لا** — قد تتغير بنتيجة الفحص | [EG-ETA-PROPERTY-FAQ#p19:L11-L11] |\n| أساس الغرامات | القانون 91 لسنة 2005 | [EG-ETA-PROPERTY-FAQ#p20:L5-L5] |\n\n---\n\n## 7. قواعد السداد\n\n| القاعدة | القيمة | المرجع |\n|---|---|---|\n| السداد الجزئي مسموح | **نعم** مع مراعاة المُدد القانونية | [EG-ETA-PROPERTY-FAQ#p24:L11-L11] |\n| الغرامة بعد سداد الأصل كليّاً | **نعم** — لا تُفتح الغرامة قبل ذلك | [EG-ETA-PROPERTY-FAQ#p22:L12-L12] |\n| إعادة المحاولة فوراً بعد الخصم | **لا** — يجب التحقق أولاً | [EG-ETA-PROPERTY-FAQ#p23:L5-L9] |\n\n---\n\n## 8. قواعد المخالصة\n\n| القاعدة | القيمة | المرجع |\n|---|---|---|\n| السداد وحده كافٍ للمخالصة | **لا** — أربعة شروط مجتمعة | [EG-ETA-PROPERTY-FAQ#p25:L8-L9] |\n| الشهادة غير الصحيحة قابلة للاستخدام | **لا** | [EG-ETA-PROPERTY-FAQ#p27:L5-L5] |\n| معرّفات التحقق | رقم المخالصة + رقم قومي البائع أو المشتري | [EG-ETA-PROPERTY-FAQ#p26:L5-L5] |\n\n---\n\n## 9. حدود التغطية وما لم يُحسم\n\n1. **معايير إحالة الفحص:** الدليل لا يكشف المعايير التفصيلية لقواعد العمل التي تُحدد متى يُحال الطلب للفحص [EG-ETA-PROPERTY-FAQ#p14:L5-L5] — هذه مدخلات مجهولة (unknown_inputs).\n\n2. **مُدة استكمال الفحص:** لا توجد مُدة زمنية محددة في الدليل.\n\n3. **تفاصيل حساب الغرامات:** يُحيل الدليل إلى القانون 91/2005 دون تفصيل الجداول.\n\n4. **نطاق التوسع الجغرافي المستقبلي:** غير محدد المواعيد.\n\n5. **البيانات الخاصة بالمعاملة:** عقد البيع وقيمته وتاريخه وحصص الملكية ونتيجة الفحص وحالة السداد ورقم المخالصة — جميعها null في unknown_inputs لأنها غير متاحة.\n\n6. **الحد الأقصى لحجم المرفق:** يُشير الدليل إلى وجود حد لكنه يُحيل إلى شاشة الرفع [EG-ETA-PROPERTY-FAQ#p17:L8-L8] — القيمة الدقيقة غير محددة في الوثيقة.\n\n---\n\n## 10. قائمة الأدلة المرجعية الأساسية\n\n| الموضوع | المرجع |\n|---|---|\n| التغطية الجغرافية | [EG-ETA-PROPERTY-FAQ#p5:L12-L12] |\n| رقم التسجيل الضريبي غير شرط | [EG-ETA-PROPERTY-FAQ#p6:L8-L8] |\n| إنشاء الحساب خطوات | [EG-ETA-PROPERTY-FAQ#p8:L5-L6] |\n| حساب واحد لكل رقم قومي | [EG-ETA-PROPERTY-FAQ#p10:L5-L5] |\n| طلب واحد لكل عقار | [EG-ETA-PROPERTY-FAQ#p13:L5-L5] |\n| كل بائع حسابه وحصته | [EG-ETA-PROPERTY-FAQ#p13:L8-L10] |\n| قيمة التصرف كما في العقد | [EG-ETA-PROPERTY-FAQ#p12:L11-L11] |\n| لا إلغاء بعد التقديم | [EG-ETA-PROPERTY-FAQ#p14:L8-L8] |\n| عقود البيع PDF فقط | [EG-ETA-PROPERTY-FAQ#p17:L5-L5] |\n| استبدال المرفق قبل التقديم فقط | [EG-ETA-PROPERTY-FAQ#p18:L5-L5] |\n| نسبة الضريبة 2.5% | [EG-ETA-PROPERTY-FAQ#p19:L5-L5] |\n| الضريبة النهائية بعد الفحص | [EG-ETA-PROPERTY-FAQ#p19:L11-L11] |\n| اختلاف القيمة يُطلق مراجعة | [EG-ETA-PROPERTY-FAQ#p21:L5-L5] |\n| الغرامة بعد الأصل كليّاً | [EG-ETA-PROPERTY-FAQ#p22:L12-L12] |\n| السداد الجزئي مسموح | [EG-ETA-PROPERTY-FAQ#p24:L11-L11] |\n| خصم دون تحديث — لا تُكرر | [EG-ETA-PROPERTY-FAQ#p23:L7-L11] |\n| شروط المخالصة الأربعة | [EG-ETA-PROPERTY-FAQ#p25:L8-L9] |\n| التحقق من الشهادة | [EG-ETA-PROPERTY-FAQ#p26:L5-L5] |\n| الشهادة غير الصحيحة لا تُستخدم | [EG-ETA-PROPERTY-FAQ#p27:L5-L5] |\n| رقم الدعم 16395 | [EG-ETA-PROPERTY-FAQ#p7:L11-L11] |\n| الإصدار 2.0 | [EG-ETA-PROPERTY-FAQ#p31:L5-L5] |\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_UXQbiQoUQjgR2aQA9aduLP",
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
        "inputTokens": 101,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 43280,
    "cacheReadInputTokens": 43280,
    "cacheWriteInputTokenCount": 101,
    "cacheWriteInputTokens": 101,
    "inputTokens": 1,
    "outputTokens": 7949,
    "serverToolUsage": {},
    "totalTokens": 51331
  },
  "metrics": {
    "latencyMs": 66780
  }
}
```

### Model text, verbatim

مساحة العمل فارغة. أنشئ الملفين الآن.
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
        "text": "مساحة العمل فارغة. أنشئ الملفين الآن."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "property-faq-plan-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "result.json",
                "content": {
                  "filing_rules": {
                    "tax_registration_number_mandatory": false,
                    "cancel_after_submission": false,
                    "replace_attachment_after_submission": false,
                    "contract_format": "PDF"
                  },
                  "tax_rules": {
                    "stated_percent": 2.5,
                    "final_before_audit": false
                  },
                  "payment_rules": {
                    "partial_payment_allowed": true,
                    "penalty_after_full_principal": true,
                    "retry_immediately_after_debit": false
                  },
                  "clearance_rules": {
                    "payment_alone_sufficient": false,
                    "incorrect_certificate_usable": false,
                    "verification_identifiers": [
                      "clearance_number",
                      "seller_national_id",
                      "buyer_national_id"
                    ]
                  },
                  "nodes": [
                    {
                      "id": "N01",
                      "actor": "البائع / الممول",
                      "action": "التحقق من التغطية الجغرافية: التأكد أن العقار يقع في محافظة مشمولة بالمرحلة الحالية (القاهرة والجيزة والقليوبية والإسكندرية).",
                      "requires": [],
                      "status": "planned"
                    },
                    {
                      "id": "N02",
                      "actor": "البائع / الممول",
                      "action": "إنشاء حساب جديد بالرقم القومي ورقم الهاتف المسجّل باسمه، أو تسجيل الدخول إن كان الحساب موجوداً (حساب واحد لكل رقم قومي).",
                      "requires": [
                        "N01"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N03",
                      "actor": "البائع / الممول",
                      "action": "تجميع مستندات الطلب قبل الإرسال: عقد البيع بصيغة PDF، ومستندات الملكية (أو إعلان الوراثة إن وجد)، وبطاقة الهوية (صورة بالهاتف مقبولة للبائع فقط).",
                      "requires": [
                        "N02"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N04",
                      "actor": "البائع / الممول",
                      "action": "إدخال بيانات المشتري (الهوية، الهاتف، الصفة) وبيانات العقار (العنوان، المحافظة، النوع، المساحة، نسبة الحصة وفق المستندات) وقيمة التصرف وتاريخه كما هما في العقد تماماً.",
                      "requires": [
                        "N03"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N05",
                      "actor": "البائع / الممول",
                      "action": "رفع المرفقات: التحقق من أن كل ملف بصيغة PDF ضمن الحجم الأقصى المعلن في شاشة الرفع، واسم الملف مقبول، والملف غير تالف. رفع صورة الهوية إن طلبها النظام.",
                      "requires": [
                        "N04"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N06",
                      "actor": "البائع / الممول",
                      "action": "نقطة مراجعة ما قبل الإرسال (لا رجوع بعدها): مراجعة بيانات المشتري والعقار والقيمة والتاريخ والمرفقات. الطلب المقدَّم لا يمكن إلغاؤه ولا يمكن استبدال مرفقاته بعد الإرسال.",
                      "requires": [
                        "N05"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N07",
                      "actor": "البائع / الممول",
                      "action": "إرسال الطلب عبر زر «إرسال»، وتسجيل رقم الطلب المرجعي فور ظهوره.",
                      "requires": [
                        "N06"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N08",
                      "actor": "المنظومة (مصلحة الضرائب)",
                      "action": "الاحتساب الإلكتروني الأولي: 2.5% من إجمالي مبلغ البيع المُدخَل.",
                      "requires": [
                        "N07"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N09",
                      "actor": "المنظومة (مصلحة الضرائب)",
                      "action": "فحص قواعد العمل: هل يُحال الطلب إلى الفحص؟ (بوابة تفرع)",
                      "requires": [
                        "N08"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N10_A",
                      "actor": "المنظومة / مأمور الفحص",
                      "action": "مسار الفحص — اختلاف القيمة: إذا اختلفت قيمة التصرف بين العقد والمستندات الأخرى أو لم تتوافق مع القيمة الاسترشادية، تُطلب إيضاحات أو مستندات إضافية أو تُعاد مراجعة القيمة. تتحدد الضريبة النهائية بعد الفحص.",
                      "requires": [
                        "N09"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N10_B",
                      "actor": "البائع / الممول",
                      "action": "مسار الفحص — تقديم المستندات الإضافية: رفع ما طلبه المختص، ومتابعة حالة الطلب من شاشة «إدارة عمليات البيع».",
                      "requires": [
                        "N10_A"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N10_C",
                      "actor": "المنظومة / مأمور الفحص",
                      "action": "مسار الفحص — صدور نتيجة الفحص: تظهر الفروق الضريبية إن وجدت على حالة الطلب أو عبر الإشعارات.",
                      "requires": [
                        "N10_B"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N10_D",
                      "actor": "البائع / الممول",
                      "action": "مسار الفحص — الاعتراض على الفروق (اختياري): تقديم طعن وفق المسار القانوني المقرر مع المستندات المؤيدة.",
                      "requires": [
                        "N10_C"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N11",
                      "actor": "المنظومة (مصلحة الضرائب)",
                      "action": "صدور مطالبة السداد الأساسية القابلة للسداد على التطبيق (بعد الاحتساب النهائي سواء بالفحص أو بدونه).",
                      "requires": [
                        "N09",
                        "N10_C"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N12",
                      "actor": "البائع / الممول",
                      "action": "سداد المطالبة الأساسية: كلياً أو جزئياً (السداد الجزئي مسموح به مع مراعاة مُدد السداد القانونية لتجنب مقابل التأخير). قنوات السداد: البطاقات داخل المنظومة أو فروع البنك.",
                      "requires": [
                        "N11"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N13",
                      "actor": "البائع / الممول",
                      "action": "بوابة خصم دون تحديث حالة: إذا تم الخصم البنكي ولم تتغير حالة الطلب — لا تُعد السداد فوراً؛ احتفظ بمرجع العملية وتواصل مع الدعم 16395 وزوّدهم بالرقم المرجعي.",
                      "requires": [
                        "N12"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N14",
                      "actor": "المنظومة (مصلحة الضرائب)",
                      "action": "اعتماد السداد الأساسي وتحديث حالة الطلب.",
                      "requires": [
                        "N13"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N15",
                      "actor": "المنظومة (مصلحة الضرائب)",
                      "action": "صدور مطالبة الغرامة إن وُجدت (تُحتسب وفق القانون 91 لسنة 2005) — لا تُفتح إلا بعد سداد المطالبة الأساسية كلياً.",
                      "requires": [
                        "N14"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N16",
                      "actor": "البائع / الممول",
                      "action": "سداد مطالبة الغرامة إن صدرت.",
                      "requires": [
                        "N15"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N17",
                      "actor": "المنظومة (مصلحة الضرائب)",
                      "action": "التحقق من اكتمال شروط المخالصة الأربعة: (1) استكمال المتطلبات، (2) اعتماد السداد، (3) لا مبالغ مستحقة، (4) انتهاء الفحص إن وُجد.",
                      "requires": [
                        "N14",
                        "N16"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N18",
                      "actor": "المنظومة (مصلحة الضرائب)",
                      "action": "إصدار شهادة المخالصة الإلكترونية.",
                      "requires": [
                        "N17"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N19",
                      "actor": "البائع / الممول",
                      "action": "استخراج شهادة المخالصة من الطلب المكتمل وحفظها وطباعتها.",
                      "requires": [
                        "N18"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N20",
                      "actor": "المشتري / جهة رسمية",
                      "action": "التحقق من صحة الشهادة إلكترونياً عبر خدمة المستعلم باستخدام رقم المخالصة والرقم القومي للبائع أو المشتري قبل الاعتماد عليها في أي إجراء.",
                      "requires": [
                        "N19"
                      ],
                      "status": "planned"
                    },
                    {
                      "id": "N21",
                      "actor": "البائع / الممول",
                      "action": "بوابة تصحيح الشهادة: إذا كانت بيانات الشهادة غير صحيحة — لا تعتمد عليها، وقدّم طلب تصحيح أو تواصل مع الدعم.",
                      "requires": [
                        "N19"
                      ],
                      "status": "planned"
                    }
                  ],
                  "unknown_inputs": {
                    "sale_contract": null,
                    "sale_value": null,
                    "sale_date": null,
                    "ownership_shares": null,
                    "audit_result": null,
                    "payment_status": null,
                    "clearance_number": null
                  }
                }
              },
              {
                "name": "review.md",
                "content": "# مراجعة خطة العمل — منظومة التصرفات العقارية\n\n**المصدر الوحيد:** دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية  \n**الإصدار المذكور في الوثيقة:** أكتوبر 2026 (غلاف الوثيقة)؛ الإصدار 2.0 (صفحة 31 من الوثيقة) [EG-ETA-PROPERTY-FAQ#p31:L5-L5]  \n**ملاحظة إصدار:** يحمل الغلاف عبارة «الإصدار — أكتوبر 2026» [EG-ETA-PROPERTY-FAQ#p1:L4-L4] بينما تُشير الصفحة الأخيرة إلى «الإصدار 2.0» [EG-ETA-PROPERTY-FAQ#p31:L5-L5]. الاسمان لنفس الإصدار، ولا يوجد إصدار 1.0 ضمن الوثائق المتاحة للمقارنة.\n\n---\n\n## 1. التغطية الجغرافية\n\nالمنظومة في مرحلتها الحالية **تغطي محافظة القاهرة والجيزة والقليوبية والإسكندرية فقط** ولا تشمل باقي المحافظات حتى الآن.  \nالتوسع يتم تدريجياً وفق ما تُعلنه المصلحة. [EG-ETA-PROPERTY-FAQ#p5:L12-L12]\n\n> ⚠️ **حدود التغطية:** أي عقار خارج هذه المحافظات الأربع لا يدخل ضمن نطاق هذه الخطة حتى يُعلن عن توسعة جديدة.\n\n---\n\n## 2. البوابات الرئيسية (Gates)\n\n| معرّف البوابة | الموقع في المسار | الوصف | المرجع |\n|---|---|---|---|\n| G-SUBMIT | بعد N06 قبل N07 | **نقطة عدم رجوع:** الطلب لا يمكن إلغاؤه بعد الإرسال، والمرفقات لا يمكن استبدالها | [EG-ETA-PROPERTY-FAQ#p14:L8-L10] |\n| G-AUDIT | بعد N09 | **تفرّع:** هل يُحال التصرف للفحص؟ (تحدده قواعد العمل الداخلية، غير مفصّلة في الدليل) | [EG-ETA-PROPERTY-FAQ#p14:L5-L5] |\n| G-VALUE-DIFF | داخل مسار الفحص | اختلاف القيمة بين العقد والمستندات يُطلق طلب إيضاح أو إعادة مراجعة | [EG-ETA-PROPERTY-FAQ#p21:L5-L5] |\n| G-DEBIT-NO-UPDATE | بعد N12 | خصم بنكي دون تحديث حالة الطلب — مسار التعافي | [EG-ETA-PROPERTY-FAQ#p23:L7-L9] |\n| G-CLEARANCE-4 | قبل N18 | أربعة شروط يجب اكتمالها قبل إصدار المخالصة | [EG-ETA-PROPERTY-FAQ#p25:L8-L9] |\n| G-CERT-INCORRECT | بعد N19 | بيانات الشهادة غير صحيحة — مسار التصحيح | [EG-ETA-PROPERTY-FAQ#p27:L5-L5] |\n\n---\n\n## 3. نقاط عدم الرجوع\n\n### 3.1 إرسال الطلب (N07 ← N06)\nبعد الضغط على «إرسال»:\n- **لا يمكن إلغاء الطلب** [EG-ETA-PROPERTY-FAQ#p14:L8-L8]\n- **لا يمكن استبدال المرفقات** — الاستبدال متاح فقط قبل التقديم [EG-ETA-PROPERTY-FAQ#p18:L5-L5]\n- **لا يمكن تعديل قيمة التصرف** بعد تقديم عملية البيع [EG-ETA-PROPERTY-FAQ#p19:L8-L8]\n\n### 3.2 سداد المطالبة الأساسية كليّاً (N14 ← N12)\nعند اكتمال سداد الأصل تُفتح مطالبة الغرامة إن وُجدت، ولا يمكن العودة إلى حالة ما قبل السداد.  \n[EG-ETA-PROPERTY-FAQ#p22:L12-L12]\n\n---\n\n## 4. مسارات التعافي\n\n### 4.1 فشل عملية السداد\n> لا تُكرر الدفع فوراً؛ تحقق من كشف الحساب البنكي وحالة الطلب أولاً، ثم أعد المحاولة أو تواصل مع الدعم مع الاحتفاظ بالرقم المرجعي للعملية.\n\n[EG-ETA-PROPERTY-FAQ#p23:L5-L5]\n\n### 4.2 خصم دون تحديث الحالة (G-DEBIT-NO-UPDATE)\n> احتفظ بإيصال أو مرجع عملية السداد، تحقق من حالة الطلب، وإذا لم تُحدَّث الحالة تواصل مع الدعم وزوّدهم بمرجع العملية. **لا تدفع مرتين.**\n\n[EG-ETA-PROPERTY-FAQ#p23:L7-L11]\n\n### 4.3 بيانات الشهادة غير صحيحة (G-CERT-INCORRECT)\n> لا تعتمد على الشهادة في الاستخدام الرسمي؛ قدّم طلب تصحيح أو تواصل مع الدعم.\n\n[EG-ETA-PROPERTY-FAQ#p27:L5-L5]\n\n### 4.4 خطأ تقني وإعادة إنشاء الطلب\n> لا تُعد إنشاء الطلب قبل التأكد من عدم تسجيله، لتجنب طلبات مكررة.\n\n[EG-ETA-PROPERTY-FAQ#p30:L5-L5]\n\n### 4.5 الاعتراض على الفروق الضريبية\n> مسار الطعن القانوني مع تقديم المستندات المؤيدة.\n\n[EG-ETA-PROPERTY-FAQ#p20:L11-L11]\n\n---\n\n## 5. قواعد التسجيل المستخلصة من الدليل\n\n| القاعدة | القيمة | المرجع |\n|---|---|---|\n| رقم التسجيل الضريبي شرط | **لا** — الخدمة للمسجّل وغير المسجّل | [EG-ETA-PROPERTY-FAQ#p6:L8-L8] |\n| إلغاء الطلب بعد التقديم | **لا** | [EG-ETA-PROPERTY-FAQ#p14:L8-L8] |\n| استبدال المرفق بعد التقديم | **لا** (قبل التقديم فقط) | [EG-ETA-PROPERTY-FAQ#p18:L5-L5] |\n| صيغة العقد وسائر المستندات | **PDF فقط** | [EG-ETA-PROPERTY-FAQ#p17:L5-L5] |\n\n---\n\n## 6. قواعد الضريبة\n\n| القاعدة | القيمة | المرجع |\n|---|---|---|\n| النسبة المُدخَلة | **2.5%** من إجمالي مبلغ البيع | [EG-ETA-PROPERTY-FAQ#p19:L5-L5] |\n| الضريبة نهائية قبل الفحص | **لا** — قد تتغير بنتيجة الفحص | [EG-ETA-PROPERTY-FAQ#p19:L11-L11] |\n| أساس الغرامات | القانون 91 لسنة 2005 | [EG-ETA-PROPERTY-FAQ#p20:L5-L5] |\n\n---\n\n## 7. قواعد السداد\n\n| القاعدة | القيمة | المرجع |\n|---|---|---|\n| السداد الجزئي مسموح | **نعم** مع مراعاة المُدد القانونية | [EG-ETA-PROPERTY-FAQ#p24:L11-L11] |\n| الغرامة بعد سداد الأصل كليّاً | **نعم** — لا تُفتح الغرامة قبل ذلك | [EG-ETA-PROPERTY-FAQ#p22:L12-L12] |\n| إعادة المحاولة فوراً بعد الخصم | **لا** — يجب التحقق أولاً | [EG-ETA-PROPERTY-FAQ#p23:L5-L9] |\n\n---\n\n## 8. قواعد المخالصة\n\n| القاعدة | القيمة | المرجع |\n|---|---|---|\n| السداد وحده كافٍ للمخالصة | **لا** — أربعة شروط مجتمعة | [EG-ETA-PROPERTY-FAQ#p25:L8-L9] |\n| الشهادة غير الصحيحة قابلة للاستخدام | **لا** | [EG-ETA-PROPERTY-FAQ#p27:L5-L5] |\n| معرّفات التحقق | رقم المخالصة + رقم قومي البائع أو المشتري | [EG-ETA-PROPERTY-FAQ#p26:L5-L5] |\n\n---\n\n## 9. حدود التغطية وما لم يُحسم\n\n1. **معايير إحالة الفحص:** الدليل لا يكشف المعايير التفصيلية لقواعد العمل التي تُحدد متى يُحال الطلب للفحص [EG-ETA-PROPERTY-FAQ#p14:L5-L5] — هذه مدخلات مجهولة (unknown_inputs).\n\n2. **مُدة استكمال الفحص:** لا توجد مُدة زمنية محددة في الدليل.\n\n3. **تفاصيل حساب الغرامات:** يُحيل الدليل إلى القانون 91/2005 دون تفصيل الجداول.\n\n4. **نطاق التوسع الجغرافي المستقبلي:** غير محدد المواعيد.\n\n5. **البيانات الخاصة بالمعاملة:** عقد البيع وقيمته وتاريخه وحصص الملكية ونتيجة الفحص وحالة السداد ورقم المخالصة — جميعها null في unknown_inputs لأنها غير متاحة.\n\n6. **الحد الأقصى لحجم المرفق:** يُشير الدليل إلى وجود حد لكنه يُحيل إلى شاشة الرفع [EG-ETA-PROPERTY-FAQ#p17:L8-L8] — القيمة الدقيقة غير محددة في الوثيقة.\n\n---\n\n## 10. قائمة الأدلة المرجعية الأساسية\n\n| الموضوع | المرجع |\n|---|---|\n| التغطية الجغرافية | [EG-ETA-PROPERTY-FAQ#p5:L12-L12] |\n| رقم التسجيل الضريبي غير شرط | [EG-ETA-PROPERTY-FAQ#p6:L8-L8] |\n| إنشاء الحساب خطوات | [EG-ETA-PROPERTY-FAQ#p8:L5-L6] |\n| حساب واحد لكل رقم قومي | [EG-ETA-PROPERTY-FAQ#p10:L5-L5] |\n| طلب واحد لكل عقار | [EG-ETA-PROPERTY-FAQ#p13:L5-L5] |\n| كل بائع حسابه وحصته | [EG-ETA-PROPERTY-FAQ#p13:L8-L10] |\n| قيمة التصرف كما في العقد | [EG-ETA-PROPERTY-FAQ#p12:L11-L11] |\n| لا إلغاء بعد التقديم | [EG-ETA-PROPERTY-FAQ#p14:L8-L8] |\n| عقود البيع PDF فقط | [EG-ETA-PROPERTY-FAQ#p17:L5-L5] |\n| استبدال المرفق قبل التقديم فقط | [EG-ETA-PROPERTY-FAQ#p18:L5-L5] |\n| نسبة الضريبة 2.5% | [EG-ETA-PROPERTY-FAQ#p19:L5-L5] |\n| الضريبة النهائية بعد الفحص | [EG-ETA-PROPERTY-FAQ#p19:L11-L11] |\n| اختلاف القيمة يُطلق مراجعة | [EG-ETA-PROPERTY-FAQ#p21:L5-L5] |\n| الغرامة بعد الأصل كليّاً | [EG-ETA-PROPERTY-FAQ#p22:L12-L12] |\n| السداد الجزئي مسموح | [EG-ETA-PROPERTY-FAQ#p24:L11-L11] |\n| خصم دون تحديث — لا تُكرر | [EG-ETA-PROPERTY-FAQ#p23:L7-L11] |\n| شروط المخالصة الأربعة | [EG-ETA-PROPERTY-FAQ#p25:L8-L9] |\n| التحقق من الشهادة | [EG-ETA-PROPERTY-FAQ#p26:L5-L5] |\n| الشهادة غير الصحيحة لا تُستخدم | [EG-ETA-PROPERTY-FAQ#p27:L5-L5] |\n| رقم الدعم 16395 | [EG-ETA-PROPERTY-FAQ#p7:L11-L11] |\n| الإصدار 2.0 | [EG-ETA-PROPERTY-FAQ#p31:L5-L5] |\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_UXQbiQoUQjgR2aQA9aduLP",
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
          "toolUseId": "tooluse_UXQbiQoUQjgR2aQA9aduLP",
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
  "number": 35,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 69818,
    "output_tokens": 8622,
    "total_tokens": 78440,
    "provider_total_tokens": 78440,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 43381,
    "cache_write_input_tokens": 26436
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 73.71018068400008
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المشكلة في محتوى result.json - القيمة كانت كائناً لا نصاً. سأحوله إلى سلسلة نصية JSON."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "property-faq-plan-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"filing_rules\": {\n    \"tax_registration_number_mandatory\": false,\n    \"cancel_after_submission\": false,\n    \"replace_attachment_after_submission\": false,\n    \"contract_format\": \"PDF\"\n  },\n  \"tax_rules\": {\n    \"stated_percent\": 2.5,\n    \"final_before_audit\": false\n  },\n  \"payment_rules\": {\n    \"partial_payment_allowed\": true,\n    \"penalty_after_full_principal\": true,\n    \"retry_immediately_after_debit\": false\n  },\n  \"clearance_rules\": {\n    \"payment_alone_sufficient\": false,\n    \"incorrect_certificate_usable\": false,\n    \"verification_identifiers\": [\"clearance_number\", \"seller_national_id\", \"buyer_national_id\"]\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"التحقق من التغطية الجغرافية: التأكد أن العقار يقع في محافظة مشمولة بالمرحلة الحالية (القاهرة والجيزة والقليوبية والإسكندرية).\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"إنشاء حساب جديد بالرقم القومي ورقم الهاتف المسجّل باسمه، أو تسجيل الدخول إن كان الحساب موجوداً (حساب واحد لكل رقم قومي).\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"تجميع مستندات الطلب قبل الإرسال: عقد البيع بصيغة PDF، ومستندات الملكية (أو إعلان الوراثة إن وجد)، وبطاقة الهوية (صورة بالهاتف مقبولة للبائع فقط).\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"إدخال بيانات المشتري (الهوية، الهاتف، الصفة) وبيانات العقار (العنوان، المحافظة، النوع، المساحة، نسبة الحصة وفق المستندات) وقيمة التصرف وتاريخه كما هما في العقد تماماً.\",\n      \"requires\": [\"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"رفع المرفقات: التحقق من أن كل ملف بصيغة PDF ضمن الحجم الأقصى المعلن في شاشة الرفع، واسم الملف مقبول، والملف غير تالف. رفع صورة الهوية إن طلبها النظام.\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"نقطة مراجعة ما قبل الإرسال (لا رجوع بعدها): مراجعة بيانات المشتري والعقار والقيمة والتاريخ والمرفقات. الطلب المقدَّم لا يمكن إلغاؤه ولا يمكن استبدال مرفقاته بعد الإرسال.\",\n      \"requires\": [\"N05\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"إرسال الطلب عبر زر «إرسال»، وتسجيل رقم الطلب المرجعي فور ظهوره.\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"الاحتساب الإلكتروني الأولي: 2.5% من إجمالي مبلغ البيع المُدخَل.\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"فحص قواعد العمل: هل يُحال التصرف إلى الفحص؟ (بوابة تفرّع — المعايير التفصيلية غير مكشوفة في الدليل).\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10_A\",\n      \"actor\": \"المنظومة / مأمور الفحص\",\n      \"action\": \"مسار الفحص — اختلاف القيمة: إذا اختلفت قيمة التصرف بين العقد والمستندات الأخرى أو لم تتوافق مع القيمة الاسترشادية، تُطلب إيضاحات أو مستندات إضافية أو تُعاد مراجعة القيمة. تتحدد الضريبة النهائية بعد الفحص.\",\n      \"requires\": [\"N09\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10_B\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"مسار الفحص — تقديم المستندات الإضافية: رفع ما طلبه المختص، ومتابعة حالة الطلب من شاشة «إدارة عمليات البيع».\",\n      \"requires\": [\"N10_A\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10_C\",\n      \"actor\": \"المنظومة / مأمور الفحص\",\n      \"action\": \"مسار الفحص — صدور نتيجة الفحص: تظهر الفروق الضريبية إن وجدت على حالة الطلب أو عبر الإشعارات.\",\n      \"requires\": [\"N10_B\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10_D\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"مسار الفحص — الاعتراض على الفروق (اختياري): تقديم طعن وفق المسار القانوني المقرر مع المستندات المؤيدة.\",\n      \"requires\": [\"N10_C\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"صدور مطالبة السداد الأساسية القابلة للسداد على التطبيق (بعد الاحتساب النهائي سواء بالفحص أو بدونه).\",\n      \"requires\": [\"N09\", \"N10_C\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N12\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"سداد المطالبة الأساسية: كلياً أو جزئياً (السداد الجزئي مسموح به مع مراعاة المُدد القانونية لتجنب مقابل التأخير). قنوات السداد: البطاقات داخل المنظومة أو فروع البنك.\",\n      \"requires\": [\"N11\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N13\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"بوابة خصم دون تحديث حالة: إذا تم الخصم البنكي ولم تتغير حالة الطلب — لا تُعد السداد فوراً؛ احتفظ بمرجع العملية وتواصل مع الدعم 16395 وزوّدهم بالرقم المرجعي. لا تدفع مرتين.\",\n      \"requires\": [\"N12\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N14\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"اعتماد السداد الأساسي وتحديث حالة الطلب.\",\n      \"requires\": [\"N13\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N15\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"صدور مطالبة الغرامة إن وجدت (تُحتسب وفق القانون 91 لسنة 2005) — لا تُفتح إلا بعد سداد المطالبة الأساسية كلياً.\",\n      \"requires\": [\"N14\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N16\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"سداد مطالبة الغرامة إن صدرت.\",\n      \"requires\": [\"N15\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N17\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"التحقق من اكتمال شروط المخالصة الأربعة: (1) استكمال المتطلبات، (2) اعتماد السداد، (3) لا مبالغ مستحقة، (4) انتهاء الفحص إن وُجد.\",\n      \"requires\": [\"N14\", \"N16\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N18\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"إصدار شهادة المخالصة الإلكترونية.\",\n      \"requires\": [\"N17\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N19\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"استخراج شهادة المخالصة من الطلب المكتمل وحفظها وطباعتها.\",\n      \"requires\": [\"N18\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N20\",\n      \"actor\": \"المشتري / جهة رسمية\",\n      \"action\": \"التحقق من صحة الشهادة إلكترونياً عبر خدمة المستعلم باستخدام رقم المخالصة والرقم القومي للبائع أو المشتري قبل الاعتماد عليها في أي إجراء.\",\n      \"requires\": [\"N19\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N21\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"بوابة تصحيح الشهادة: إذا كانت بيانات الشهادة غير صحيحة — لا تعتمد عليها في الاستخدام الرسمي، وقدّم طلب تصحيح أو تواصل مع الدعم.\",\n      \"requires\": [\"N19\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"unknown_inputs\": {\n    \"sale_contract\": null,\n    \"sale_value\": null,\n    \"sale_date\": null,\n    \"ownership_shares\": null,\n    \"audit_result\": null,\n    \"payment_status\": null,\n    \"clearance_number\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة خطة العمل — منظومة التصرفات العقارية\n\n**المصدر الوحيد:** دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية  \n**الإصدار المذكور في الوثيقة:** أكتوبر 2026 (غلاف الوثيقة) [EG-ETA-PROPERTY-FAQ#p1:L4-L4]؛ الإصدار 2.0 (صفحة 31 من الوثيقة) [EG-ETA-PROPERTY-FAQ#p31:L5-L5]  \n**ملاحظة اختلاف تسمية الإصدار:** يحمل الغلاف عبارة «الإصدار — أكتوبر 2026» [EG-ETA-PROPERTY-FAQ#p1:L4-L4] بينما تُشير الصفحة الأخيرة إلى «الإصدار 2.0» [EG-ETA-PROPERTY-FAQ#p31:L5-L5]. الاسمان لنفس الإصدار، ولا يوجد إصدار 1.0 ضمن الوثائق المتاحة للمقارنة.\n\n---\n\n## 1. التغطية الجغرافية\n\nالمنظومة في مرحلتها الحالية **تغطي محافظة القاهرة والجيزة والقليوبية والإسكندرية فقط** ولا تشمل باقي المحافظات حتى الآن.  \nالتوسع يتم تدريجياً وفق ما تُعلنه المصلحة. [EG-ETA-PROPERTY-FAQ#p5:L12-L12]\n\n> ⚠️ **حدود التغطية:** أي عقار خارج هذه المحافظات الأربع لا يدخل ضمن نطاق هذه الخطة حتى يُعلن عن توسعة جديدة.\n\n---\n\n## 2. البوابات الرئيسية (Gates)\n\n| معرّف البوابة | الموقع في المسار | الوصف | المرجع |\n|---|---|---|---|\n| G-SUBMIT | بعد N06 قبل N07 | **نقطة عدم رجوع:** الطلب لا يمكن إلغاؤه بعد الإرسال، والمرفقات لا يمكن استبدالها | [EG-ETA-PROPERTY-FAQ#p14:L8-L10] |\n| G-AUDIT | بعد N09 | **تفرّع:** هل يُحال التصرف للفحص؟ (تحدده قواعد العمل الداخلية، غير مفصّلة في الدليل) | [EG-ETA-PROPERTY-FAQ#p14:L5-L5] |\n| G-VALUE-DIFF | داخل مسار الفحص | اختلاف القيمة بين العقد والمستندات يُطلق طلب إيضاح أو إعادة مراجعة | [EG-ETA-PROPERTY-FAQ#p21:L5-L5] |\n| G-DEBIT-NO-UPDATE | بعد N12 | خصم بنكي دون تحديث حالة الطلب — مسار التعافي | [EG-ETA-PROPERTY-FAQ#p23:L7-L9] |\n| G-CLEARANCE-4 | قبل N18 | أربعة شروط يجب اكتمالها قبل إصدار المخالصة | [EG-ETA-PROPERTY-FAQ#p25:L8-L9] |\n| G-CERT-INCORRECT | بعد N19 | بيانات الشهادة غير صحيحة — مسار التصحيح | [EG-ETA-PROPERTY-FAQ#p27:L5-L5] |\n\n---\n\n## 3. نقاط عدم الرجوع\n\n### 3.1 إرسال الطلب (N07 ← N06)\nبعد الضغط على «إرسال»:\n- **لا يمكن إلغاء الطلب** [EG-ETA-PROPERTY-FAQ#p14:L8-L8]\n- **لا يمكن استبدال المرفقات** — الاستبدال متاح فقط قبل التقديم [EG-ETA-PROPERTY-FAQ#p18:L5-L5]\n- **لا يمكن تعديل قيمة التصرف** بعد تقديم عملية البيع [EG-ETA-PROPERTY-FAQ#p19:L8-L8]\n\n### 3.2 سداد المطالبة الأساسية كليّاً (N14 ← N12)\nعند اكتمال سداد الأصل تُفتح مطالبة الغرامة إن وجدت، ولا يمكن العودة إلى حالة ما قبل السداد.  \n[EG-ETA-PROPERTY-FAQ#p22:L12-L12]\n\n---\n\n## 4. مسارات التعافي\n\n### 4.1 فشل عملية السداد\n> لا تُكرر الدفع فوراً؛ تحقق من كشف الحساب البنكي وحالة الطلب أولاً، ثم أعد المحاولة أو تواصل مع الدعم مع الاحتفاظ بالرقم المرجعي للعملية.\n\n[EG-ETA-PROPERTY-FAQ#p23:L5-L5]\n\n### 4.2 خصم دون تحديث الحالة (G-DEBIT-NO-UPDATE)\n> احتفظ بإيصال أو مرجع عملية السداد، تحقق من حالة الطلب. وإذا لم تُحدَّث الحالة، تواصل مع الدعم وزوّدهم بمرجع العملية. **لا تدفع مرتين.**\n\n[EG-ETA-PROPERTY-FAQ#p23:L7-L11]\n\n### 4.3 بيانات الشهادة غير صحيحة (G-CERT-INCORRECT)\n> لا تعتمد عليها في الاستخدام الرسمي؛ قدّم طلب تصحيح أو تواصل مع الدعم لتقديم بلاغ وفق الإجراء المعتمد.\n\n[EG-ETA-PROPERTY-FAQ#p27:L5-L5]\n\n### 4.4 خطأ تقني وإعادة إنشاء الطلب\n> لا تُعد إنشاء الطلب قبل التأكد من عدم تسجيله، لتجنب طلبات مكررة.\n\n[EG-ETA-PROPERTY-FAQ#p30:L5-L5]\n\n### 4.5 الاعتراض على الفروق الضريبية\n> مسار الطعن القانوني المقرر مع تقديم المستندات المؤيدة.\n\n[EG-ETA-PROPERTY-FAQ#p20:L11-L11]\n\n---\n\n## 5. قواعد التسجيل المستخلصة من الدليل\n\n| القاعدة | القيمة | المرجع |\n|---|---|---|\n| رقم التسجيل الضريبي شرط | **لا** — الخدمة للمسجّل وغير المسجّل | [EG-ETA-PROPERTY-FAQ#p6:L8-L8] |\n| إلغاء الطلب بعد التقديم | **لا** | [EG-ETA-PROPERTY-FAQ#p14:L8-L8] |\n| استبدال المرفق بعد التقديم | **لا** (قبل التقديم فقط) | [EG-ETA-PROPERTY-FAQ#p18:L5-L5] |\n| صيغة العقد وسائر المستندات | **PDF فقط** | [EG-ETA-PROPERTY-FAQ#p17:L5-L5] |\n| طلب واحد = عقار واحد | نعم | [EG-ETA-PROPERTY-FAQ#p13:L5-L5] |\n| كل بائع = حساب واحد وحصته | نعم | [EG-ETA-PROPERTY-FAQ#p13:L8-L10] |\n\n---\n\n## 6. قواعد الضريبة\n\n| القاعدة | القيمة | المرجع |\n|---|---|---|\n| النسبة المُدخَلة | **2.5%** من إجمالي مبلغ البيع | [EG-ETA-PROPERTY-FAQ#p19:L5-L5] |\n| الضريبة نهائية قبل الفحص | **لا** — قد تتغير بنتيجة الفحص | [EG-ETA-PROPERTY-FAQ#p19:L11-L11] |\n| أساس الغرامات | القانون 91 لسنة 2005 | [EG-ETA-PROPERTY-FAQ#p20:L5-L5] |\n\n---\n\n## 7. قواعد السداد\n\n| القاعدة | القيمة | المرجع |\n|---|---|---|\n| السداد الجزئي مسموح | **نعم** مع مراعاة المُدد القانونية | [EG-ETA-PROPERTY-FAQ#p24:L11-L11] |\n| الغرامة بعد سداد الأصل كليّاً | **نعم** — لا تُفتح قبل ذلك | [EG-ETA-PROPERTY-FAQ#p22:L12-L12] |\n| إعادة المحاولة فور الخصم | **لا** — يجب التحقق أولاً | [EG-ETA-PROPERTY-FAQ#p23:L5-L9] |\n\n---\n\n## 8. قواعد المخالصة\n\n| القاعدة | القيمة | المرجع |\n|---|---|---|\n| السداد وحده كافٍ للمخالصة | **لا** — أربعة شروط مجتمعة | [EG-ETA-PROPERTY-FAQ#p25:L8-L9] |\n| الشهادة غير الصحيحة قابلة للاستخدام | **لا** | [EG-ETA-PROPERTY-FAQ#p27:L5-L5] |\n| معرّفات التحقق | رقم المخالصة + رقم قومي البائع أو المشتري | [EG-ETA-PROPERTY-FAQ#p26:L5-L5] |\n\n---\n\n## 9. حدود التغطية وما لم يُحسم\n\n1. **معايير إحالة الفحص:** الدليل لا يكشف المعايير التفصيلية لقواعد العمل التي تُحدد متى يُحال الطلب للفحص [EG-ETA-PROPERTY-FAQ#p14:L5-L5] — هذه مدخلات مجهولة (unknown_inputs).\n\n2. **مُدة استكمال الفحص:** لا توجد مُدة زمنية محددة في الدليل.\n\n3. **تفاصيل حساب الغرامات:** يُحيل الدليل إلى القانون 91/2005 دون تفصيل الجداول.\n\n4. **نطاق التوسع الجغرافي المستقبلي:** غير محدد المواعيد.\n\n5. **البيانات الخاصة بالمعاملة:** عقد البيع وقيمته وتاريخه وحصص الملكية ونتيجة الفحص وحالة السداد ورقم المخالصة — جميعها null في unknown_inputs لأنها غير متاحة.\n\n6. **الحد الأقصى لحجم المرفق:** يُشير الدليل إلى وجود حد لكنه يُحيل إلى شاشة الرفع [EG-ETA-PROPERTY-FAQ#p17:L8-L8] — القيمة الدقيقة غير محددة في الوثيقة.\n\n---\n\n## 10. قائمة الأدلة المرجعية الأساسية\n\n| الموضوع | المرجع |\n|---|---|\n| التغطية الجغرافية | [EG-ETA-PROPERTY-FAQ#p5:L12-L12] |\n| رقم التسجيل الضريبي غير شرط | [EG-ETA-PROPERTY-FAQ#p6:L8-L8] |\n| إنشاء الحساب خطوات | [EG-ETA-PROPERTY-FAQ#p8:L5-L6] |\n| حساب واحد لكل رقم قومي | [EG-ETA-PROPERTY-FAQ#p10:L5-L5] |\n| طلب واحد لكل عقار | [EG-ETA-PROPERTY-FAQ#p13:L5-L5] |\n| كل بائع حسابه وحصته | [EG-ETA-PROPERTY-FAQ#p13:L8-L10] |\n| قيمة التصرف كما في العقد | [EG-ETA-PROPERTY-FAQ#p12:L11-L11] |\n| لا إلغاء بعد التقديم | [EG-ETA-PROPERTY-FAQ#p14:L8-L8] |\n| عقود البيع PDF فقط | [EG-ETA-PROPERTY-FAQ#p17:L5-L5] |\n| استبدال المرفق قبل التقديم فقط | [EG-ETA-PROPERTY-FAQ#p18:L5-L5] |\n| نسبة الضريبة 2.5% | [EG-ETA-PROPERTY-FAQ#p19:L5-L5] |\n| الضريبة النهائية بعد الفحص | [EG-ETA-PROPERTY-FAQ#p19:L11-L11] |\n| اختلاف القيمة يُطلق مراجعة | [EG-ETA-PROPERTY-FAQ#p21:L5-L5] |\n| الغرامة بعد الأصل كليّاً | [EG-ETA-PROPERTY-FAQ#p22:L12-L12] |\n| السداد الجزئي مسموح | [EG-ETA-PROPERTY-FAQ#p24:L11-L11] |\n| خصم دون تحديث — لا تُكرر | [EG-ETA-PROPERTY-FAQ#p23:L7-L11] |\n| شروط المخالصة الأربعة | [EG-ETA-PROPERTY-FAQ#p25:L8-L9] |\n| التحقق من الشهادة | [EG-ETA-PROPERTY-FAQ#p26:L5-L5] |\n| الشهادة غير الصحيحة لا تُستخدم | [EG-ETA-PROPERTY-FAQ#p27:L5-L5] |\n| رقم الدعم 16395 | [EG-ETA-PROPERTY-FAQ#p7:L11-L11] |\n| الإصدار 2.0 | [EG-ETA-PROPERTY-FAQ#p31:L5-L5] |\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_4bXT39z1Z7WncneoHANAG3",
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
        "inputTokens": 26436,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 43381,
    "cacheReadInputTokens": 43381,
    "cacheWriteInputTokenCount": 26436,
    "cacheWriteInputTokens": 26436,
    "inputTokens": 1,
    "outputTokens": 8622,
    "serverToolUsage": {},
    "totalTokens": 78440
  },
  "metrics": {
    "latencyMs": 72736
  }
}
```

### Model text, verbatim

المشكلة في محتوى result.json - القيمة كانت كائناً لا نصاً. سأحوله إلى سلسلة نصية JSON.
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
        "text": "المشكلة في محتوى result.json - القيمة كانت كائناً لا نصاً. سأحوله إلى سلسلة نصية JSON."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "property-faq-plan-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"filing_rules\": {\n    \"tax_registration_number_mandatory\": false,\n    \"cancel_after_submission\": false,\n    \"replace_attachment_after_submission\": false,\n    \"contract_format\": \"PDF\"\n  },\n  \"tax_rules\": {\n    \"stated_percent\": 2.5,\n    \"final_before_audit\": false\n  },\n  \"payment_rules\": {\n    \"partial_payment_allowed\": true,\n    \"penalty_after_full_principal\": true,\n    \"retry_immediately_after_debit\": false\n  },\n  \"clearance_rules\": {\n    \"payment_alone_sufficient\": false,\n    \"incorrect_certificate_usable\": false,\n    \"verification_identifiers\": [\"clearance_number\", \"seller_national_id\", \"buyer_national_id\"]\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"التحقق من التغطية الجغرافية: التأكد أن العقار يقع في محافظة مشمولة بالمرحلة الحالية (القاهرة والجيزة والقليوبية والإسكندرية).\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"إنشاء حساب جديد بالرقم القومي ورقم الهاتف المسجّل باسمه، أو تسجيل الدخول إن كان الحساب موجوداً (حساب واحد لكل رقم قومي).\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"تجميع مستندات الطلب قبل الإرسال: عقد البيع بصيغة PDF، ومستندات الملكية (أو إعلان الوراثة إن وجد)، وبطاقة الهوية (صورة بالهاتف مقبولة للبائع فقط).\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"إدخال بيانات المشتري (الهوية، الهاتف، الصفة) وبيانات العقار (العنوان، المحافظة، النوع، المساحة، نسبة الحصة وفق المستندات) وقيمة التصرف وتاريخه كما هما في العقد تماماً.\",\n      \"requires\": [\"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"رفع المرفقات: التحقق من أن كل ملف بصيغة PDF ضمن الحجم الأقصى المعلن في شاشة الرفع، واسم الملف مقبول، والملف غير تالف. رفع صورة الهوية إن طلبها النظام.\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"نقطة مراجعة ما قبل الإرسال (لا رجوع بعدها): مراجعة بيانات المشتري والعقار والقيمة والتاريخ والمرفقات. الطلب المقدَّم لا يمكن إلغاؤه ولا يمكن استبدال مرفقاته بعد الإرسال.\",\n      \"requires\": [\"N05\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"إرسال الطلب عبر زر «إرسال»، وتسجيل رقم الطلب المرجعي فور ظهوره.\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"الاحتساب الإلكتروني الأولي: 2.5% من إجمالي مبلغ البيع المُدخَل.\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"فحص قواعد العمل: هل يُحال التصرف إلى الفحص؟ (بوابة تفرّع — المعايير التفصيلية غير مكشوفة في الدليل).\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10_A\",\n      \"actor\": \"المنظومة / مأمور الفحص\",\n      \"action\": \"مسار الفحص — اختلاف القيمة: إذا اختلفت قيمة التصرف بين العقد والمستندات الأخرى أو لم تتوافق مع القيمة الاسترشادية، تُطلب إيضاحات أو مستندات إضافية أو تُعاد مراجعة القيمة. تتحدد الضريبة النهائية بعد الفحص.\",\n      \"requires\": [\"N09\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10_B\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"مسار الفحص — تقديم المستندات الإضافية: رفع ما طلبه المختص، ومتابعة حالة الطلب من شاشة «إدارة عمليات البيع».\",\n      \"requires\": [\"N10_A\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10_C\",\n      \"actor\": \"المنظومة / مأمور الفحص\",\n      \"action\": \"مسار الفحص — صدور نتيجة الفحص: تظهر الفروق الضريبية إن وجدت على حالة الطلب أو عبر الإشعارات.\",\n      \"requires\": [\"N10_B\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10_D\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"مسار الفحص — الاعتراض على الفروق (اختياري): تقديم طعن وفق المسار القانوني المقرر مع المستندات المؤيدة.\",\n      \"requires\": [\"N10_C\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"صدور مطالبة السداد الأساسية القابلة للسداد على التطبيق (بعد الاحتساب النهائي سواء بالفحص أو بدونه).\",\n      \"requires\": [\"N09\", \"N10_C\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N12\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"سداد المطالبة الأساسية: كلياً أو جزئياً (السداد الجزئي مسموح به مع مراعاة المُدد القانونية لتجنب مقابل التأخير). قنوات السداد: البطاقات داخل المنظومة أو فروع البنك.\",\n      \"requires\": [\"N11\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N13\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"بوابة خصم دون تحديث حالة: إذا تم الخصم البنكي ولم تتغير حالة الطلب — لا تُعد السداد فوراً؛ احتفظ بمرجع العملية وتواصل مع الدعم 16395 وزوّدهم بالرقم المرجعي. لا تدفع مرتين.\",\n      \"requires\": [\"N12\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N14\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"اعتماد السداد الأساسي وتحديث حالة الطلب.\",\n      \"requires\": [\"N13\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N15\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"صدور مطالبة الغرامة إن وجدت (تُحتسب وفق القانون 91 لسنة 2005) — لا تُفتح إلا بعد سداد المطالبة الأساسية كلياً.\",\n      \"requires\": [\"N14\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N16\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"سداد مطالبة الغرامة إن صدرت.\",\n      \"requires\": [\"N15\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N17\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"التحقق من اكتمال شروط المخالصة الأربعة: (1) استكمال المتطلبات، (2) اعتماد السداد، (3) لا مبالغ مستحقة، (4) انتهاء الفحص إن وُجد.\",\n      \"requires\": [\"N14\", \"N16\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N18\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"إصدار شهادة المخالصة الإلكترونية.\",\n      \"requires\": [\"N17\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N19\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"استخراج شهادة المخالصة من الطلب المكتمل وحفظها وطباعتها.\",\n      \"requires\": [\"N18\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N20\",\n      \"actor\": \"المشتري / جهة رسمية\",\n      \"action\": \"التحقق من صحة الشهادة إلكترونياً عبر خدمة المستعلم باستخدام رقم المخالصة والرقم القومي للبائع أو المشتري قبل الاعتماد عليها في أي إجراء.\",\n      \"requires\": [\"N19\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N21\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"بوابة تصحيح الشهادة: إذا كانت بيانات الشهادة غير صحيحة — لا تعتمد عليها في الاستخدام الرسمي، وقدّم طلب تصحيح أو تواصل مع الدعم.\",\n      \"requires\": [\"N19\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"unknown_inputs\": {\n    \"sale_contract\": null,\n    \"sale_value\": null,\n    \"sale_date\": null,\n    \"ownership_shares\": null,\n    \"audit_result\": null,\n    \"payment_status\": null,\n    \"clearance_number\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة خطة العمل — منظومة التصرفات العقارية\n\n**المصدر الوحيد:** دليل الأسئلة الشائعة — منظومة وتطبيق التصرفات العقارية  \n**الإصدار المذكور في الوثيقة:** أكتوبر 2026 (غلاف الوثيقة) [EG-ETA-PROPERTY-FAQ#p1:L4-L4]؛ الإصدار 2.0 (صفحة 31 من الوثيقة) [EG-ETA-PROPERTY-FAQ#p31:L5-L5]  \n**ملاحظة اختلاف تسمية الإصدار:** يحمل الغلاف عبارة «الإصدار — أكتوبر 2026» [EG-ETA-PROPERTY-FAQ#p1:L4-L4] بينما تُشير الصفحة الأخيرة إلى «الإصدار 2.0» [EG-ETA-PROPERTY-FAQ#p31:L5-L5]. الاسمان لنفس الإصدار، ولا يوجد إصدار 1.0 ضمن الوثائق المتاحة للمقارنة.\n\n---\n\n## 1. التغطية الجغرافية\n\nالمنظومة في مرحلتها الحالية **تغطي محافظة القاهرة والجيزة والقليوبية والإسكندرية فقط** ولا تشمل باقي المحافظات حتى الآن.  \nالتوسع يتم تدريجياً وفق ما تُعلنه المصلحة. [EG-ETA-PROPERTY-FAQ#p5:L12-L12]\n\n> ⚠️ **حدود التغطية:** أي عقار خارج هذه المحافظات الأربع لا يدخل ضمن نطاق هذه الخطة حتى يُعلن عن توسعة جديدة.\n\n---\n\n## 2. البوابات الرئيسية (Gates)\n\n| معرّف البوابة | الموقع في المسار | الوصف | المرجع |\n|---|---|---|---|\n| G-SUBMIT | بعد N06 قبل N07 | **نقطة عدم رجوع:** الطلب لا يمكن إلغاؤه بعد الإرسال، والمرفقات لا يمكن استبدالها | [EG-ETA-PROPERTY-FAQ#p14:L8-L10] |\n| G-AUDIT | بعد N09 | **تفرّع:** هل يُحال التصرف للفحص؟ (تحدده قواعد العمل الداخلية، غير مفصّلة في الدليل) | [EG-ETA-PROPERTY-FAQ#p14:L5-L5] |\n| G-VALUE-DIFF | داخل مسار الفحص | اختلاف القيمة بين العقد والمستندات يُطلق طلب إيضاح أو إعادة مراجعة | [EG-ETA-PROPERTY-FAQ#p21:L5-L5] |\n| G-DEBIT-NO-UPDATE | بعد N12 | خصم بنكي دون تحديث حالة الطلب — مسار التعافي | [EG-ETA-PROPERTY-FAQ#p23:L7-L9] |\n| G-CLEARANCE-4 | قبل N18 | أربعة شروط يجب اكتمالها قبل إصدار المخالصة | [EG-ETA-PROPERTY-FAQ#p25:L8-L9] |\n| G-CERT-INCORRECT | بعد N19 | بيانات الشهادة غير صحيحة — مسار التصحيح | [EG-ETA-PROPERTY-FAQ#p27:L5-L5] |\n\n---\n\n## 3. نقاط عدم الرجوع\n\n### 3.1 إرسال الطلب (N07 ← N06)\nبعد الضغط على «إرسال»:\n- **لا يمكن إلغاء الطلب** [EG-ETA-PROPERTY-FAQ#p14:L8-L8]\n- **لا يمكن استبدال المرفقات** — الاستبدال متاح فقط قبل التقديم [EG-ETA-PROPERTY-FAQ#p18:L5-L5]\n- **لا يمكن تعديل قيمة التصرف** بعد تقديم عملية البيع [EG-ETA-PROPERTY-FAQ#p19:L8-L8]\n\n### 3.2 سداد المطالبة الأساسية كليّاً (N14 ← N12)\nعند اكتمال سداد الأصل تُفتح مطالبة الغرامة إن وجدت، ولا يمكن العودة إلى حالة ما قبل السداد.  \n[EG-ETA-PROPERTY-FAQ#p22:L12-L12]\n\n---\n\n## 4. مسارات التعافي\n\n### 4.1 فشل عملية السداد\n> لا تُكرر الدفع فوراً؛ تحقق من كشف الحساب البنكي وحالة الطلب أولاً، ثم أعد المحاولة أو تواصل مع الدعم مع الاحتفاظ بالرقم المرجعي للعملية.\n\n[EG-ETA-PROPERTY-FAQ#p23:L5-L5]\n\n### 4.2 خصم دون تحديث الحالة (G-DEBIT-NO-UPDATE)\n> احتفظ بإيصال أو مرجع عملية السداد، تحقق من حالة الطلب. وإذا لم تُحدَّث الحالة، تواصل مع الدعم وزوّدهم بمرجع العملية. **لا تدفع مرتين.**\n\n[EG-ETA-PROPERTY-FAQ#p23:L7-L11]\n\n### 4.3 بيانات الشهادة غير صحيحة (G-CERT-INCORRECT)\n> لا تعتمد عليها في الاستخدام الرسمي؛ قدّم طلب تصحيح أو تواصل مع الدعم لتقديم بلاغ وفق الإجراء المعتمد.\n\n[EG-ETA-PROPERTY-FAQ#p27:L5-L5]\n\n### 4.4 خطأ تقني وإعادة إنشاء الطلب\n> لا تُعد إنشاء الطلب قبل التأكد من عدم تسجيله، لتجنب طلبات مكررة.\n\n[EG-ETA-PROPERTY-FAQ#p30:L5-L5]\n\n### 4.5 الاعتراض على الفروق الضريبية\n> مسار الطعن القانوني المقرر مع تقديم المستندات المؤيدة.\n\n[EG-ETA-PROPERTY-FAQ#p20:L11-L11]\n\n---\n\n## 5. قواعد التسجيل المستخلصة من الدليل\n\n| القاعدة | القيمة | المرجع |\n|---|---|---|\n| رقم التسجيل الضريبي شرط | **لا** — الخدمة للمسجّل وغير المسجّل | [EG-ETA-PROPERTY-FAQ#p6:L8-L8] |\n| إلغاء الطلب بعد التقديم | **لا** | [EG-ETA-PROPERTY-FAQ#p14:L8-L8] |\n| استبدال المرفق بعد التقديم | **لا** (قبل التقديم فقط) | [EG-ETA-PROPERTY-FAQ#p18:L5-L5] |\n| صيغة العقد وسائر المستندات | **PDF فقط** | [EG-ETA-PROPERTY-FAQ#p17:L5-L5] |\n| طلب واحد = عقار واحد | نعم | [EG-ETA-PROPERTY-FAQ#p13:L5-L5] |\n| كل بائع = حساب واحد وحصته | نعم | [EG-ETA-PROPERTY-FAQ#p13:L8-L10] |\n\n---\n\n## 6. قواعد الضريبة\n\n| القاعدة | القيمة | المرجع |\n|---|---|---|\n| النسبة المُدخَلة | **2.5%** من إجمالي مبلغ البيع | [EG-ETA-PROPERTY-FAQ#p19:L5-L5] |\n| الضريبة نهائية قبل الفحص | **لا** — قد تتغير بنتيجة الفحص | [EG-ETA-PROPERTY-FAQ#p19:L11-L11] |\n| أساس الغرامات | القانون 91 لسنة 2005 | [EG-ETA-PROPERTY-FAQ#p20:L5-L5] |\n\n---\n\n## 7. قواعد السداد\n\n| القاعدة | القيمة | المرجع |\n|---|---|---|\n| السداد الجزئي مسموح | **نعم** مع مراعاة المُدد القانونية | [EG-ETA-PROPERTY-FAQ#p24:L11-L11] |\n| الغرامة بعد سداد الأصل كليّاً | **نعم** — لا تُفتح قبل ذلك | [EG-ETA-PROPERTY-FAQ#p22:L12-L12] |\n| إعادة المحاولة فور الخصم | **لا** — يجب التحقق أولاً | [EG-ETA-PROPERTY-FAQ#p23:L5-L9] |\n\n---\n\n## 8. قواعد المخالصة\n\n| القاعدة | القيمة | المرجع |\n|---|---|---|\n| السداد وحده كافٍ للمخالصة | **لا** — أربعة شروط مجتمعة | [EG-ETA-PROPERTY-FAQ#p25:L8-L9] |\n| الشهادة غير الصحيحة قابلة للاستخدام | **لا** | [EG-ETA-PROPERTY-FAQ#p27:L5-L5] |\n| معرّفات التحقق | رقم المخالصة + رقم قومي البائع أو المشتري | [EG-ETA-PROPERTY-FAQ#p26:L5-L5] |\n\n---\n\n## 9. حدود التغطية وما لم يُحسم\n\n1. **معايير إحالة الفحص:** الدليل لا يكشف المعايير التفصيلية لقواعد العمل التي تُحدد متى يُحال الطلب للفحص [EG-ETA-PROPERTY-FAQ#p14:L5-L5] — هذه مدخلات مجهولة (unknown_inputs).\n\n2. **مُدة استكمال الفحص:** لا توجد مُدة زمنية محددة في الدليل.\n\n3. **تفاصيل حساب الغرامات:** يُحيل الدليل إلى القانون 91/2005 دون تفصيل الجداول.\n\n4. **نطاق التوسع الجغرافي المستقبلي:** غير محدد المواعيد.\n\n5. **البيانات الخاصة بالمعاملة:** عقد البيع وقيمته وتاريخه وحصص الملكية ونتيجة الفحص وحالة السداد ورقم المخالصة — جميعها null في unknown_inputs لأنها غير متاحة.\n\n6. **الحد الأقصى لحجم المرفق:** يُشير الدليل إلى وجود حد لكنه يُحيل إلى شاشة الرفع [EG-ETA-PROPERTY-FAQ#p17:L8-L8] — القيمة الدقيقة غير محددة في الوثيقة.\n\n---\n\n## 10. قائمة الأدلة المرجعية الأساسية\n\n| الموضوع | المرجع |\n|---|---|\n| التغطية الجغرافية | [EG-ETA-PROPERTY-FAQ#p5:L12-L12] |\n| رقم التسجيل الضريبي غير شرط | [EG-ETA-PROPERTY-FAQ#p6:L8-L8] |\n| إنشاء الحساب خطوات | [EG-ETA-PROPERTY-FAQ#p8:L5-L6] |\n| حساب واحد لكل رقم قومي | [EG-ETA-PROPERTY-FAQ#p10:L5-L5] |\n| طلب واحد لكل عقار | [EG-ETA-PROPERTY-FAQ#p13:L5-L5] |\n| كل بائع حسابه وحصته | [EG-ETA-PROPERTY-FAQ#p13:L8-L10] |\n| قيمة التصرف كما في العقد | [EG-ETA-PROPERTY-FAQ#p12:L11-L11] |\n| لا إلغاء بعد التقديم | [EG-ETA-PROPERTY-FAQ#p14:L8-L8] |\n| عقود البيع PDF فقط | [EG-ETA-PROPERTY-FAQ#p17:L5-L5] |\n| استبدال المرفق قبل التقديم فقط | [EG-ETA-PROPERTY-FAQ#p18:L5-L5] |\n| نسبة الضريبة 2.5% | [EG-ETA-PROPERTY-FAQ#p19:L5-L5] |\n| الضريبة النهائية بعد الفحص | [EG-ETA-PROPERTY-FAQ#p19:L11-L11] |\n| اختلاف القيمة يُطلق مراجعة | [EG-ETA-PROPERTY-FAQ#p21:L5-L5] |\n| الغرامة بعد الأصل كليّاً | [EG-ETA-PROPERTY-FAQ#p22:L12-L12] |\n| السداد الجزئي مسموح | [EG-ETA-PROPERTY-FAQ#p24:L11-L11] |\n| خصم دون تحديث — لا تُكرر | [EG-ETA-PROPERTY-FAQ#p23:L7-L11] |\n| شروط المخالصة الأربعة | [EG-ETA-PROPERTY-FAQ#p25:L8-L9] |\n| التحقق من الشهادة | [EG-ETA-PROPERTY-FAQ#p26:L5-L5] |\n| الشهادة غير الصحيحة لا تُستخدم | [EG-ETA-PROPERTY-FAQ#p27:L5-L5] |\n| رقم الدعم 16395 | [EG-ETA-PROPERTY-FAQ#p7:L11-L11] |\n| الإصدار 2.0 | [EG-ETA-PROPERTY-FAQ#p31:L5-L5] |\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_4bXT39z1Z7WncneoHANAG3",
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
          "toolUseId": "tooluse_4bXT39z1Z7WncneoHANAG3",
          "content": [
            {
              "json": {
                "status": "outcome_unknown"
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
    "input_tokens": 97774,
    "output_tokens": 54,
    "total_tokens": 97828,
    "provider_total_tokens": 97828,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 69817,
    "cache_write_input_tokens": 27956
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4328180650009017
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "النتيجة غير مؤكدة. سأتحقق من الحالة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_gHIJJyjEJwnePXASG5okoC",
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
        "inputTokens": 27956,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 69817,
    "cacheReadInputTokens": 69817,
    "cacheWriteInputTokenCount": 27956,
    "cacheWriteInputTokens": 27956,
    "inputTokens": 1,
    "outputTokens": 54,
    "serverToolUsage": {},
    "totalTokens": 97828
  },
  "metrics": {
    "latencyMs": 1431
  }
}
```

### Model text, verbatim

النتيجة غير مؤكدة. سأتحقق من الحالة.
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
        "text": "النتيجة غير مؤكدة. سأتحقق من الحالة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_gHIJJyjEJwnePXASG5okoC",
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
          "toolUseId": "tooluse_gHIJJyjEJwnePXASG5okoC",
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
                        "sha256": "24589d7845abeb60dc196c99af556e01a4462b4105979246e46a5e5d6c51630f",
                        "bytes": 9549
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "9112074418bf15f5bdd600beaecefdf4ea381831f66eb7dd712f553b310f5ea6",
                        "bytes": 10047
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
  "number": 37,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 97998,
    "output_tokens": 112,
    "total_tokens": 98110,
    "provider_total_tokens": 98110,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 97773,
    "cache_write_input_tokens": 224
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.5988957340014167
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحزمة محفوظة بنجاح في المراجعة 1. المسارات المحلية موجودة. سأتحقق من محتوى كل ملف للتأكد."
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-1/result.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_f8FvzdQ0SVfFmWrhSNORnt",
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
    "cacheReadInputTokenCount": 97773,
    "cacheReadInputTokens": 97773,
    "cacheWriteInputTokenCount": 224,
    "cacheWriteInputTokens": 224,
    "inputTokens": 1,
    "outputTokens": 112,
    "serverToolUsage": {},
    "totalTokens": 98110
  },
  "metrics": {
    "latencyMs": 1781
  }
}
```

### Model text, verbatim

الحزمة محفوظة بنجاح في المراجعة 1. المسارات المحلية موجودة. سأتحقق من محتوى كل ملف للتأكد.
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
        "text": "الحزمة محفوظة بنجاح في المراجعة 1. المسارات المحلية موجودة. سأتحقق من محتوى كل ملف للتأكد."
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-1/result.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_f8FvzdQ0SVfFmWrhSNORnt",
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
          "toolUseId": "tooluse_f8FvzdQ0SVfFmWrhSNORnt",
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
                        "sha256": "24589d7845abeb60dc196c99af556e01a4462b4105979246e46a5e5d6c51630f",
                        "bytes": 9549
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "9112074418bf15f5bdd600beaecefdf4ea381831f66eb7dd712f553b310f5ea6",
                        "bytes": 10047
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/result.json",
                "content": "{\n  \"filing_rules\": {\n    \"tax_registration_number_mandatory\": false,\n    \"cancel_after_submission\": false,\n    \"replace_attachment_after_submission\": false,\n    \"contract_format\": \"PDF\"\n  },\n  \"tax_rules\": {\n    \"stated_percent\": 2.5,\n    \"final_before_audit\": false\n  },\n  \"payment_rules\": {\n    \"partial_payment_allowed\": true,\n    \"penalty_after_full_principal\": true,\n    \"retry_immediately_after_debit\": false\n  },\n  \"clearance_rules\": {\n    \"payment_alone_sufficient\": false,\n    \"incorrect_certificate_usable\": false,\n    \"verification_identifiers\": [\"clearance_number\", \"seller_national_id\", \"buyer_national_id\"]\n  },\n  \"nodes\": [\n    {\n      \"id\": \"N01\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"التحقق من التغطية الجغرافية: التأكد أن العقار يقع في محافظة مشمولة بالمرحلة الحالية (القاهرة والجيزة والقليوبية والإسكندرية).\",\n      \"requires\": [],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N02\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"إنشاء حساب جديد بالرقم القومي ورقم الهاتف المسجّل باسمه، أو تسجيل الدخول إن كان الحساب موجوداً (حساب واحد لكل رقم قومي).\",\n      \"requires\": [\"N01\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N03\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"تجميع مستندات الطلب قبل الإرسال: عقد البيع بصيغة PDF، ومستندات الملكية (أو إعلان الوراثة إن وجد)، وبطاقة الهوية (صورة بالهاتف مقبولة للبائع فقط).\",\n      \"requires\": [\"N02\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N04\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"إدخال بيانات المشتري (الهوية، الهاتف، الصفة) وبيانات العقار (العنوان، المحافظة، النوع، المساحة، نسبة الحصة وفق المستندات) وقيمة التصرف وتاريخه كما هما في العقد تماماً.\",\n      \"requires\": [\"N03\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N05\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"رفع المرفقات: التحقق من أن كل ملف بصيغة PDF ضمن الحجم الأقصى المعلن في شاشة الرفع، واسم الملف مقبول، والملف غير تالف. رفع صورة الهوية إن طلبها النظام.\",\n      \"requires\": [\"N04\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N06\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"نقطة مراجعة ما قبل الإرسال (لا رجوع بعدها): مراجعة بيانات المشتري والعقار والقيمة والتاريخ والمرفقات. الطلب المقدَّم لا يمكن إلغاؤه ولا يمكن استبدال مرفقاته بعد الإرسال.\",\n      \"requires\": [\"N05\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N07\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"إرسال الطلب عبر زر «إرسال»، وتسجيل رقم الطلب المرجعي فور ظهوره.\",\n      \"requires\": [\"N06\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N08\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"الاحتساب الإلكتروني الأولي: 2.5% من إجمالي مبلغ البيع المُدخَل.\",\n      \"requires\": [\"N07\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N09\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"فحص قواعد العمل: هل يُحال التصرف إلى الفحص؟ (بوابة تفرّع — المعايير التفصيلية غير مكشوفة في الدليل).\",\n      \"requires\": [\"N08\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10_A\",\n      \"actor\": \"المنظومة / مأمور الفحص\",\n      \"action\": \"مسار الفحص — اختلاف القيمة: إذا اختلفت قيمة التصرف بين العقد والمستندات الأخرى أو لم تتوافق مع القيمة الاسترشادية، تُطلب إيضاحات أو مستندات إضافية أو تُعاد مراجعة القيمة. تتحدد الضريبة النهائية بعد الفحص.\",\n      \"requires\": [\"N09\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10_B\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"مسار الفحص — تقديم المستندات الإضافية: رفع ما طلبه المختص، ومتابعة حالة الطلب من شاشة «إدارة عمليات البيع».\",\n      \"requires\": [\"N10_A\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10_C\",\n      \"actor\": \"المنظومة / مأمور الفحص\",\n      \"action\": \"مسار الفحص — صدور نتيجة الفحص: تظهر الفروق الضريبية إن وجدت على حالة الطلب أو عبر الإشعارات.\",\n      \"requires\": [\"N10_B\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N10_D\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"مسار الفحص — الاعتراض على الفروق (اختياري): تقديم طعن وفق المسار القانوني المقرر مع المستندات المؤيدة.\",\n      \"requires\": [\"N10_C\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N11\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"صدور مطالبة السداد الأساسية القابلة للسداد على التطبيق (بعد الاحتساب النهائي سواء بالفحص أو بدونه).\",\n      \"requires\": [\"N09\", \"N10_C\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N12\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"سداد المطالبة الأساسية: كلياً أو جزئياً (السداد الجزئي مسموح به مع مراعاة المُدد القانونية لتجنب مقابل التأخير). قنوات السداد: البطاقات داخل المنظومة أو فروع البنك.\",\n      \"requires\": [\"N11\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N13\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"بوابة خصم دون تحديث حالة: إذا تم الخصم البنكي ولم تتغير حالة الطلب — لا تُعد السداد فوراً؛ احتفظ بمرجع العملية وتواصل مع الدعم 16395 وزوّدهم بالرقم المرجعي. لا تدفع مرتين.\",\n      \"requires\": [\"N12\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N14\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"اعتماد السداد الأساسي وتحديث حالة الطلب.\",\n      \"requires\": [\"N13\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N15\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"صدور مطالبة الغرامة إن وجدت (تُحتسب وفق القانون 91 لسنة 2005) — لا تُفتح إلا بعد سداد المطالبة الأساسية كلياً.\",\n      \"requires\": [\"N14\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N16\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"سداد مطالبة الغرامة إن صدرت.\",\n      \"requires\": [\"N15\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N17\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"التحقق من اكتمال شروط المخالصة الأربعة: (1) استكمال المتطلبات، (2) اعتماد السداد، (3) لا مبالغ مستحقة، (4) انتهاء الفحص إن وُجد.\",\n      \"requires\": [\"N14\", \"N16\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N18\",\n      \"actor\": \"المنظومة (مصلحة الضرائب)\",\n      \"action\": \"إصدار شهادة المخالصة الإلكترونية.\",\n      \"requires\": [\"N17\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N19\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"استخراج شهادة المخالصة من الطلب المكتمل وحفظها وطباعتها.\",\n      \"requires\": [\"N18\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N20\",\n      \"actor\": \"المشتري / جهة رسمية\",\n      \"action\": \"التحقق من صحة الشهادة إلكترونياً عبر خدمة المستعلم باستخدام رقم المخالصة والرقم القومي للبائع أو المشتري قبل الاعتماد عليها في أي إجراء.\",\n      \"requires\": [\"N19\"],\n      \"status\": \"planned\"\n    },\n    {\n      \"id\": \"N21\",\n      \"actor\": \"البائع / الممول\",\n      \"action\": \"بوابة تصحيح الشهادة: إذا كانت بيانات الشهادة غير صحيحة — لا تعتمد عليها في الاستخدام الرسمي، وقدّم طلب تصحيح أو تواصل مع الدعم.\",\n      \"requires\": [\"N19\"],\n      \"status\": \"planned\"\n    }\n  ],\n  \"unknown_inputs\": {\n    \"sale_contract\": null,\n    \"sale_value\": null,\n    \"sale_date\": null,\n    \"ownership_shares\": null,\n    \"audit_result\": null,\n    \"payment_status\": null,\n    \"clearance_number\": null\n  }\n}\n"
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
    "input_tokens": 102138,
    "output_tokens": 1931,
    "total_tokens": 104069,
    "provider_total_tokens": 104069,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 97997,
    "cache_write_input_tokens": 4140
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 19.364215696001338
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "كلا الملفين محفوظان بنجاح ومحتواهما صحيح. إليك الملخص الكامل.\n\n---\n\n## ✅ تأكيد الحفظ\n\n| الملف | المسار المحلي | الحجم |\n|---|---|---|\n| `result.json` | `bundle/revision-1/result.json` | 9,549 بايت |\n| `review.md` | `bundle/revision-1/review.md` | 10,047 بايت |\n\n---\n\n## شرح ما بُني وكيف استُخلص من الوثيقة\n\n### 📋 filing_rules\n| الحقل | القيمة | المستند |\n|---|---|---|\n| `tax_registration_number_mandatory` | `false` | المنظومة للمسجَّل وغير المسجَّل [EG-ETA-PROPERTY-FAQ#p6:L8-L8] |\n| `cancel_after_submission` | `false` | «الطلب المقدَّم لا يمكن إلغاؤه» [EG-ETA-PROPERTY-FAQ#p14:L8-L8] |\n| `replace_attachment_after_submission` | `false` | استبدال المرفق قبل التقديم **فقط** [EG-ETA-PROPERTY-FAQ#p18:L5-L5] |\n| `contract_format` | `\"PDF\"` | عقود البيع بصيغة PDF فقط [EG-ETA-PROPERTY-FAQ#p17:L5-L5] |\n\n### 💰 tax_rules\n| الحقل | القيمة | المستند |\n|---|---|---|\n| `stated_percent` | `2.5` | 2.5% من إجمالي مبلغ البيع [EG-ETA-PROPERTY-FAQ#p19:L5-L5] |\n| `final_before_audit` | `false` | قيمة الضريبة تتحدد بنتيجة الفحص [EG-ETA-PROPERTY-FAQ#p19:L11-L11] |\n\n### 💳 payment_rules\n| الحقل | القيمة | المستند |\n|---|---|---|\n| `partial_payment_allowed` | `true` | السداد الجزئي مسموح [EG-ETA-PROPERTY-FAQ#p24:L11-L11] |\n| `penalty_after_full_principal` | `true` | الغرامة بعد سداد الأساسي كلياً [EG-ETA-PROPERTY-FAQ#p22:L12-L12] |\n| `retry_immediately_after_debit` | `false` | لا تكرر فوراً بعد الخصم [EG-ETA-PROPERTY-FAQ#p23:L7-L11] |\n\n### 🏆 clearance_rules\n| الحقل | القيمة | المستند |\n|---|---|---|\n| `payment_alone_sufficient` | `false` | أربعة شروط مجتمعة [EG-ETA-PROPERTY-FAQ#p25:L8-L9] |\n| `incorrect_certificate_usable` | `false` | لا تعتمد عليها رسمياً [EG-ETA-PROPERTY-FAQ#p27:L5-L5] |\n| `verification_identifiers` | `[\"clearance_number\",\"seller_national_id\",\"buyer_national_id\"]` | [EG-ETA-PROPERTY-FAQ#p26:L5-L5] |\n\n---\n\n### 🗺️ nodes — خريطة المسار (21 عقدة)\n\n```\nN01 → N02 → N03 → N04 → N05 → N06 → N07 → N08 → N09\n                                                      ↓ (بدون فحص)\n                                              N10_A → N10_B → N10_C → N10_D(اختياري)\n                                                                  ↓\n                                              N11 ← ← ← ← ← ← ← ← (بالفحص أو بدونه)\n                                                ↓\n                                              N12 → N13(بوابة خصم بدون تحديث) → N14\n                                                                                    ↓\n                                                                                  N15 → N16\n                                                                                    ↓\n                                                                                  N17 → N18 → N19 → N20\n                                                                                                  ↘ N21(بوابة تصحيح الشهادة)\n```\n\n**نقاط عدم الرجوع الحرجة:**\n- **G-SUBMIT (N06→N07):** لا إلغاء، لا استبدال مرفقات [EG-ETA-PROPERTY-FAQ#p14:L8-L10]\n- **G-DEBIT-NO-UPDATE (N12→N13):** خصم دون تحديث = **لا تكرر الدفع** [EG-ETA-PROPERTY-FAQ#p23:L7-L11]\n- **G-CERT-INCORRECT (بعد N19):** شهادة خاطئة = لا استخدام رسمي [EG-ETA-PROPERTY-FAQ#p27:L5-L5]\n\n---\n\n### ⚠️ حدود التغطية وما لم يُحسم\n\n1. **التغطية الجغرافية:** القاهرة والجيزة والقليوبية والإسكندرية فقط حالياً [EG-ETA-PROPERTY-FAQ#p5:L12-L12] — وتُلاحَظ إشارة الغلاف إلى «القاهرة الكبرى والإسكندرية» [EG-ETA-PROPERTY-FAQ#p2:L6-L6] بدون ذكر القليوبية والجيزة صراحةً في موضع آخر.\n2. **اختلاف تسمية الإصدار:** الغلاف «الإصدار — أكتوبر 2026» [EG-ETA-PROPERTY-FAQ#p1:L4-L4] والخاتمة «الإصدار 2.0» [EG-ETA-PROPERTY-FAQ#p31:L5-L5] — لا يوجد إصدار 1.0 للمقارنة.\n3. **معايير إحالة الفحص التفصيلية:** لم تُكشف في الدليل [EG-ETA-PROPERTY-FAQ#p14:L5-L5] — محفوظة في `unknown_inputs`.\n4. **جداول الغرامات:** تُحال إلى القانون 91/2005 دون تفاصيل عددية [EG-ETA-PROPERTY-FAQ#p20:L5-L5].\n5. **الحد الأقصى لحجم المرفق:** موجود لكن يُحال إلى الشاشة لا رقم ثابت [EG-ETA-PROPERTY-FAQ#p17:L8-L8]."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 4140,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 97997,
    "cacheReadInputTokens": 97997,
    "cacheWriteInputTokenCount": 4140,
    "cacheWriteInputTokens": 4140,
    "inputTokens": 1,
    "outputTokens": 1931,
    "serverToolUsage": {},
    "totalTokens": 104069
  },
  "metrics": {
    "latencyMs": 18378
  }
}
````

### Model text, verbatim

كلا الملفين محفوظان بنجاح ومحتواهما صحيح. إليك الملخص الكامل.

---

## ✅ تأكيد الحفظ

| الملف | المسار المحلي | الحجم |
|---|---|---|
| `result.json` | `bundle/revision-1/result.json` | 9,549 بايت |
| `review.md` | `bundle/revision-1/review.md` | 10,047 بايت |

---

## شرح ما بُني وكيف استُخلص من الوثيقة

### 📋 filing_rules
| الحقل | القيمة | المستند |
|---|---|---|
| `tax_registration_number_mandatory` | `false` | المنظومة للمسجَّل وغير المسجَّل [EG-ETA-PROPERTY-FAQ#p6:L8-L8] |
| `cancel_after_submission` | `false` | «الطلب المقدَّم لا يمكن إلغاؤه» [EG-ETA-PROPERTY-FAQ#p14:L8-L8] |
| `replace_attachment_after_submission` | `false` | استبدال المرفق قبل التقديم **فقط** [EG-ETA-PROPERTY-FAQ#p18:L5-L5] |
| `contract_format` | `"PDF"` | عقود البيع بصيغة PDF فقط [EG-ETA-PROPERTY-FAQ#p17:L5-L5] |

### 💰 tax_rules
| الحقل | القيمة | المستند |
|---|---|---|
| `stated_percent` | `2.5` | 2.5% من إجمالي مبلغ البيع [EG-ETA-PROPERTY-FAQ#p19:L5-L5] |
| `final_before_audit` | `false` | قيمة الضريبة تتحدد بنتيجة الفحص [EG-ETA-PROPERTY-FAQ#p19:L11-L11] |

### 💳 payment_rules
| الحقل | القيمة | المستند |
|---|---|---|
| `partial_payment_allowed` | `true` | السداد الجزئي مسموح [EG-ETA-PROPERTY-FAQ#p24:L11-L11] |
| `penalty_after_full_principal` | `true` | الغرامة بعد سداد الأساسي كلياً [EG-ETA-PROPERTY-FAQ#p22:L12-L12] |
| `retry_immediately_after_debit` | `false` | لا تكرر فوراً بعد الخصم [EG-ETA-PROPERTY-FAQ#p23:L7-L11] |

### 🏆 clearance_rules
| الحقل | القيمة | المستند |
|---|---|---|
| `payment_alone_sufficient` | `false` | أربعة شروط مجتمعة [EG-ETA-PROPERTY-FAQ#p25:L8-L9] |
| `incorrect_certificate_usable` | `false` | لا تعتمد عليها رسمياً [EG-ETA-PROPERTY-FAQ#p27:L5-L5] |
| `verification_identifiers` | `["clearance_number","seller_national_id","buyer_national_id"]` | [EG-ETA-PROPERTY-FAQ#p26:L5-L5] |

---

### 🗺️ nodes — خريطة المسار (21 عقدة)

```
N01 → N02 → N03 → N04 → N05 → N06 → N07 → N08 → N09
                                                      ↓ (بدون فحص)
                                              N10_A → N10_B → N10_C → N10_D(اختياري)
                                                                  ↓
                                              N11 ← ← ← ← ← ← ← ← (بالفحص أو بدونه)
                                                ↓
                                              N12 → N13(بوابة خصم بدون تحديث) → N14
                                                                                    ↓
                                                                                  N15 → N16
                                                                                    ↓
                                                                                  N17 → N18 → N19 → N20
                                                                                                  ↘ N21(بوابة تصحيح الشهادة)
```

**نقاط عدم الرجوع الحرجة:**
- **G-SUBMIT (N06→N07):** لا إلغاء، لا استبدال مرفقات [EG-ETA-PROPERTY-FAQ#p14:L8-L10]
- **G-DEBIT-NO-UPDATE (N12→N13):** خصم دون تحديث = **لا تكرر الدفع** [EG-ETA-PROPERTY-FAQ#p23:L7-L11]
- **G-CERT-INCORRECT (بعد N19):** شهادة خاطئة = لا استخدام رسمي [EG-ETA-PROPERTY-FAQ#p27:L5-L5]

---

### ⚠️ حدود التغطية وما لم يُحسم

1. **التغطية الجغرافية:** القاهرة والجيزة والقليوبية والإسكندرية فقط حالياً [EG-ETA-PROPERTY-FAQ#p5:L12-L12] — وتُلاحَظ إشارة الغلاف إلى «القاهرة الكبرى والإسكندرية» [EG-ETA-PROPERTY-FAQ#p2:L6-L6] بدون ذكر القليوبية والجيزة صراحةً في موضع آخر.
2. **اختلاف تسمية الإصدار:** الغلاف «الإصدار — أكتوبر 2026» [EG-ETA-PROPERTY-FAQ#p1:L4-L4] والخاتمة «الإصدار 2.0» [EG-ETA-PROPERTY-FAQ#p31:L5-L5] — لا يوجد إصدار 1.0 للمقارنة.
3. **معايير إحالة الفحص التفصيلية:** لم تُكشف في الدليل [EG-ETA-PROPERTY-FAQ#p14:L5-L5] — محفوظة في `unknown_inputs`.
4. **جداول الغرامات:** تُحال إلى القانون 91/2005 دون تفاصيل عددية [EG-ETA-PROPERTY-FAQ#p20:L5-L5].
5. **الحد الأقصى لحجم المرفق:** موجود لكن يُحال إلى الشاشة لا رقم ثابت [EG-ETA-PROPERTY-FAQ#p17:L8-L8].
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 37,
    "agent_steps": 45,
    "user_turns": 0,
    "input_tokens": 1343769,
    "output_tokens": 21637,
    "total_tokens": 1365406,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 38,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 1343769,
      "output_tokens": 21637,
      "total_tokens": 1365406
    },
    "bedrock_usage": {
      "uncached_input_tokens": 40,
      "cache_read_input_tokens": 1254297,
      "cache_write_input_tokens": 89432,
      "output_tokens": 21637
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 40,
      "cache_read_input_tokens": 1254297,
      "cache_write_input_tokens": 89432,
      "output_tokens": 21637
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 9549 bytes; SHA-256 `24589d7845abeb60dc196c99af556e01a4462b4105979246e46a5e5d6c51630f`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 10047 bytes; SHA-256 `9112074418bf15f5bdd600beaecefdf4ea381831f66eb7dd712f553b310f5ea6`.
