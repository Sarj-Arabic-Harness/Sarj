# Exact Bedrock Converse walkthrough — GOV-TA-SA-006-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-SA-006-ar",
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
    "conditions_sha256": "8d2f58f1c1f43496fca9383ea303b158060947e0a2931950d123bb8cae12988d",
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
        "text": "أعد دليلاً عملياً للمعلومات التي تثبتها بطاقتا إدارة الاعتراضات وإدارة المدد الإضافية للأراضي البيضاء. نريد تحديد خطوات استعراض ملف قائم والتمييز بينها وبين إنشاء طلب جديد أو صدور قرار فيه. احفظ result.json بمفاتيح objection,extension,contradictions,follow_up,unknown_inputs. objection يحتوي existing_case_required,active_account_required قيماً منطقية وfiling_deadline_days,decision_deadline_days أعداداً أو null إذا لم يرد حد. extension يحتوي existing_case_required,active_account_required قيماً منطقية وallowed_extension_days,decision_deadline_days أعداداً أو null. contradictions قائمة بالفروق داخل البطاقات، وfollow_up قائمة الاستفسارات الدقيقة قبل بناء دليل تقديم كامل. unknown_inputs يحتوي case_id,land,fee_decision,progress_report بقيم null. اكتب review.md يحفظ الخطوات المدعومة والجمهور المستهدف والقيود الزمنية دون تحويل وصف عام إلى إجراء غير موثق. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 13332,
    "output_tokens": 53,
    "total_tokens": 13385,
    "provider_total_tokens": 13385,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12705,
    "cache_write_input_tokens": 624
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8638509059996977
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
            "toolUseId": "tooluse_toyapaHsTJVlvE8Gjht9sS",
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
        "inputTokens": 624,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12705,
    "cacheReadInputTokens": 12705,
    "cacheWriteInputTokenCount": 624,
    "cacheWriteInputTokens": 624,
    "inputTokens": 3,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 13385
  },
  "metrics": {
    "latencyMs": 1150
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
        "text": "سأبدأ بفحص الوثائق المتاحة أولاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_toyapaHsTJVlvE8Gjht9sS",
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
          "toolUseId": "tooluse_toyapaHsTJVlvE8Gjht9sS",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "SA-MOMAH-OBJECTIONS",
                    "title": "إدارة الاعتراضات",
                    "url": "https://momah.gov.sa/ar/e-services/adart-alatradat",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-06T23:26:29.202232+00:00",
                    "sha256": "9e5ddfffc0593b0259ac019b796a81723bf29311640a06812368388cccda3de3",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      293
                    ]
                  },
                  {
                    "document_id": "SA-MOMAH-EXTENSIONS",
                    "title": "إدارة المدد الإضافية",
                    "url": "https://momah.gov.sa/ar/e-services/adart-almdd-aladafyt",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-06T23:26:29.710013+00:00",
                    "sha256": "2cb5bbed891c23ccaa276007d24e17661dba8363a4c68da29b769e1068902588",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      299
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
    "input_tokens": 13735,
    "output_tokens": 109,
    "total_tokens": 13844,
    "provider_total_tokens": 13844,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13329,
    "cache_write_input_tokens": 405
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8810635659997388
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
              "document_id": "SA-MOMAH-OBJECTIONS",
              "page": 1,
              "start_line": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_Tab1NrM9NGKNGHtQld1J0E",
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
        "inputTokens": 405,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13329,
    "cacheReadInputTokens": 13329,
    "cacheWriteInputTokenCount": 405,
    "cacheWriteInputTokens": 405,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 13844
  },
  "metrics": {
    "latencyMs": 1245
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
            "document_id": "SA-MOMAH-OBJECTIONS",
            "page": 1,
            "start_line": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_Tab1NrM9NGKNGHtQld1J0E",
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
          "toolUseId": "tooluse_Tab1NrM9NGKNGHtQld1J0E",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-OBJECTIONS",
                  "title": "إدارة الاعتراضات",
                  "url": "https://momah.gov.sa/ar/e-services/adart-alatradat",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:26:29.202232+00:00",
                  "sha256": "9e5ddfffc0593b0259ac019b796a81723bf29311640a06812368388cccda3de3",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    293
                  ]
                },
                "page": 1,
                "total_lines": 293,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "تجاوز إلى المحتوى الرئيسي <https://momah.gov.sa/ar/e-services/adart-alatradat#main-content>"
                  },
                  {
                    "line": 2,
                    "text": "﻿"
                  },
                  {
                    "line": 3,
                    "text": "موقع حكومي رسمي تابع لحكومة المملكة العربية السعوديةكيف تتحقق"
                  },
                  {
                    "line": 4,
                    "text": "الإعدادات"
                  },
                  {
                    "line": 5,
                    "text": "[image: Share on Facebook] https://momah.gov.sa/modules/custom/share_everywhere/img/facebook-share.svg"
                  },
                  {
                    "line": 6,
                    "text": "<https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-alatradat>"
                  },
                  {
                    "line": 7,
                    "text": "[image: Share on Twitter] https://momah.gov.sa/modules/custom/share_everywhere/img/twitter.svg"
                  },
                  {
                    "line": 8,
                    "text": "<https://twitter.com/intent/tweet?text=&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-alatradat>"
                  },
                  {
                    "line": 9,
                    "text": "[image: Share on LinkedIn] https://momah.gov.sa/modules/custom/share_everywhere/img/linkedin.svg"
                  },
                  {
                    "line": 10,
                    "text": "<https://www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-alatradat>"
                  },
                  {
                    "line": 11,
                    "text": "[image: Share via WhatsApp] https://momah.gov.sa/modules/custom/share_everywhere/img/whatsapp.svg"
                  },
                  {
                    "line": 12,
                    "text": "<whatsapp://send?text=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-alatradat>"
                  },
                  {
                    "line": 13,
                    "text": "[image: Copy site URL] https://momah.gov.sa/modules/custom/share_everywhere/img/copy-url.svg"
                  },
                  {
                    "line": 14,
                    "text": "طباعة"
                  },
                  {
                    "line": 15,
                    "text": "حفظ الصفحة"
                  },
                  {
                    "line": 16,
                    "text": "أدوات سهولة الوصول"
                  },
                  {
                    "line": 17,
                    "text": "روابط المواقع الالكترونية الرسمية السعودية تنتهي بgov.saجميع روابط المواقع الرسمية التابعة للجهات الحكومية في المملكة العربية السعودية تنتهي بـgov.sa"
                  },
                  {
                    "line": 18,
                    "text": "المواقع الالكترونية الحكومية تستخدم بروتوكولHTTPS للتشفير و الأمان.تحقق من الموقع يستخدم بروتكول HTTPS"
                  },
                  {
                    "line": 19,
                    "text": "مسجل لدى هيئة الحكومة الرقمية برقم:20260115074 <https://momah.gov.sa/ministry/raqmi>"
                  },
                  {
                    "line": 20,
                    "text": "[image: الرئيسية] https://momah.gov.sa/themes/custom/momrah-theme/logo.svg <https://momah.gov.sa/ar>"
                  },
                  {
                    "line": 21,
                    "text": "القائمة الرئيسية"
                  },
                  {
                    "line": 22,
                    "text": "الوزارة <https://momah.gov.sa/menu/ministry>"
                  },
                  {
                    "line": 23,
                    "text": "عن الوزارة"
                  },
                  {
                    "line": 24,
                    "text": "من نحن <https://momah.gov.sa/ar/about>"
                  },
                  {
                    "line": 25,
                    "text": "الهيكل التنظيمي <https://momah.gov.sa/ar/organizational-structure>"
                  },
                  {
                    "line": 26,
                    "text": "السيرة الذاتية لمعالي الوزير <https://momah.gov.sa/ar/ministercv>"
                  },
                  {
                    "line": 27,
                    "text": "المبادرات المساهمة في 2030 <https://momah.gov.sa/ar/initiatives>"
                  },
                  {
                    "line": 28,
                    "text": "البيانات والمشاركة"
                  },
                  {
                    "line": 29,
                    "text": "المشاركة الإلكترونية <https://momah.gov.sa/ar/node/16369>"
                  },
                  {
                    "line": 30,
                    "text": "البيانات المفتوحة <https://momah.gov.sa/ar/open-data>"
                  },
                  {
                    "line": 31,
                    "text": "مكتبة الدراسات <https://momah.gov.sa/ar/studies-library>"
                  },
                  {
                    "line": 32,
                    "text": "المصطلحات <https://momah.gov.sa/ar/dictionary>"
                  },
                  {
                    "line": 33,
                    "text": "الأنظمة والسياسات"
                  },
                  {
                    "line": 34,
                    "text": "الأنظمة واللوائح <https://momah.gov.sa/ar/regulations>"
                  },
                  {
                    "line": 35,
                    "text": "أمن المعلومات <https://momah.gov.sa/ar/node/3443>"
                  },
                  {
                    "line": 36,
                    "text": "سهولة الوصول <https://momah.gov.sa/ar/node/14819>"
                  },
                  {
                    "line": 37,
                    "text": "سياسة الإستخدام <https://momah.gov.sa/ar/node/14820>"
                  },
                  {
                    "line": 38,
                    "text": "خطط الكوارث <https://momah.gov.sa/ar/disaster-plans>"
                  },
                  {
                    "line": 39,
                    "text": "المنصات <https://momah.gov.sa/menu/programs>"
                  },
                  {
                    "line": 40,
                    "text": "بلدي <https://balady.gov.sa>"
                  },
                  {
                    "line": 41,
                    "text": "فرص <https://furas.momah.gov.sa/>"
                  },
                  {
                    "line": 42,
                    "text": "إتمام <https://etmam.momah.gov.sa/>"
                  },
                  {
                    "line": 43,
                    "text": "سكني <https://sakani.sa>"
                  },
                  {
                    "line": 44,
                    "text": "إيجار <https://momah.gov.sa/ar/node/17078>"
                  },
                  {
                    "line": 45,
                    "text": "التحفيز العقاري <https://lo.momah.gov.sa/>"
                  },
                  {
                    "line": 46,
                    "text": "مُـلاّك <https://mullak.rega.gov.sa/>"
                  },
                  {
                    "line": 47,
                    "text": "الإسكان التنموي <https://tanmawi.momah.gov.sa/>"
                  },
                  {
                    "line": 48,
                    "text": "البناء المستدام <https://mostadam.sa/ar>"
                  },
                  {
                    "line": 49,
                    "text": "فرز الوحدات العقارية <https://subdivision-services.rega.gov.sa/>"
                  },
                  {
                    "line": 50,
                    "text": "المعهد العقاري السعودي <https://momah.gov.sa/ar/node/16790>"
                  },
                  {
                    "line": 51,
                    "text": "مبادرة البناء الحديث <https://mc.momah.gov.sa/>"
                  },
                  {
                    "line": 52,
                    "text": "الخدمات الإلكترونية <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 53,
                    "text": "المركز الإعلامي <https://momah.gov.sa/menu/media-center>"
                  },
                  {
                    "line": 54,
                    "text": "أخبار الوزارة <https://momah.gov.sa/ar/news>"
                  },
                  {
                    "line": 55,
                    "text": "المجلة <https://momah.gov.sa/ar/housing-magazine>"
                  },
                  {
                    "line": 56,
                    "text": "الأدلة والهويات الاتصالية <https://momah.gov.sa/ar/identity>"
                  },
                  {
                    "line": 57,
                    "text": "الفعاليات <https://momah.gov.sa/ar/events-list>"
                  },
                  {
                    "line": 58,
                    "text": "الاعلانات <https://momah.gov.sa/ar/announcements>"
                  },
                  {
                    "line": 59,
                    "text": "الاستبيانات <https://momah.gov.sa/ar/surveys>"
                  },
                  {
                    "line": 60,
                    "text": "وسائل التواصل الاجتماعي <https://momah.gov.sa/ar/social-media>"
                  },
                  {
                    "line": 61,
                    "text": "نشرة الإسكان <https://momah.gov.sa/ar/housing-periodical>"
                  },
                  {
                    "line": 62,
                    "text": "تواصل معنا <https://momah.gov.sa/menu/contacts>"
                  },
                  {
                    "line": 63,
                    "text": "المساعدة والدعم <https://momah.gov.sa/ar/help-and-support>"
                  },
                  {
                    "line": 64,
                    "text": "دليل فروع الوزارة / الأمانات <https://momah.gov.sa/ar/branches>"
                  },
                  {
                    "line": 65,
                    "text": "الإبلاغ عن شبهة فساد <https://momah.gov.sa/report-corruption>"
                  },
                  {
                    "line": 66,
                    "text": "رأيك يهمنا <https://momah.gov.sa/form/your-opinion>"
                  },
                  {
                    "line": 67,
                    "text": "مركز الابتكار <https://momah.gov.sa/ar/innovationplatform>"
                  },
                  {
                    "line": 68,
                    "text": "الوظائف <https://momah.gov.sa/ar/node/14717>"
                  },
                  {
                    "line": 69,
                    "text": "تواصل مع معالي الوزير <https://momah.gov.sa/ar/node/15032>"
                  },
                  {
                    "line": 70,
                    "text": "الشراكات و التعاون الدولي <https://momah.gov.sa/form/partnerships-and-cooperation>"
                  },
                  {
                    "line": 71,
                    "text": "الاستعلام عن المعاملات <https://momah.gov.sa/ar/node/16900>"
                  },
                  {
                    "line": 72,
                    "text": "بحث"
                  },
                  {
                    "line": 73,
                    "text": "بحث"
                  },
                  {
                    "line": 74,
                    "text": "بحث"
                  },
                  {
                    "line": 75,
                    "text": "البحث المتقدم <https://momah.gov.sa/ar/content-search>"
                  },
                  {
                    "line": 76,
                    "text": "نتائج البحث"
                  },
                  {
                    "line": 77,
                    "text": "ترتيب حسب"
                  },
                  {
                    "line": 78,
                    "text": "تصفية"
                  },
                  {
                    "line": 79,
                    "text": "نوع المحتوى"
                  },
                  {
                    "line": 80,
                    "text": "news الأخبار"
                  },
                  {
                    "line": 81,
                    "text": "identities الأدلة والهويات الإتصالية"
                  },
                  {
                    "line": 82,
                    "text": "faq الأسئلة الشائعة"
                  },
                  {
                    "line": 83,
                    "text": "announcements الإعلانات"
                  },
                  {
                    "line": 84,
                    "text": "open_data البيانات المفتوحة"
                  },
                  {
                    "line": 85,
                    "text": "challenges التحديات"
                  },
                  {
                    "line": 86,
                    "text": "apps التطبيقات"
                  },
                  {
                    "line": 87,
                    "text": "e_services الخدمات الإلكترونية"
                  },
                  {
                    "line": 88,
                    "text": "curriculum_vitae السيرة الذاتية"
                  },
                  {
                    "line": 89,
                    "text": "disasters الطوارئ والكوارث"
                  },
                  {
                    "line": 90,
                    "text": "events الفعاليات"
                  },
                  {
                    "line": 91,
                    "text": "regulations اللوائح والاشتراطات"
                  },
                  {
                    "line": 92,
                    "text": "initiatives المبادرات"
                  },
                  {
                    "line": 93,
                    "text": "electronic_participation المشاركة الإلكترونية"
                  },
                  {
                    "line": 94,
                    "text": "programs برامج"
                  },
                  {
                    "line": 95,
                    "text": "branches دليل الفروع"
                  },
                  {
                    "line": 96,
                    "text": "partner شريك"
                  },
                  {
                    "line": 97,
                    "text": "page صفحة أساسية"
                  },
                  {
                    "line": 98,
                    "text": "request_open_data طلب بيانات مفتوحة"
                  },
                  {
                    "line": 99,
                    "text": "housing_magazine مجلة الإسكان"
                  },
                  {
                    "line": 100,
                    "text": "systems نظم وتطبيقات الوزارة"
                  },
                  {
                    "line": 101,
                    "text": "minister وزير"
                  },
                  {
                    "line": 102,
                    "text": "agency وكالات الوزارة"
                  },
                  {
                    "line": 103,
                    "text": "عمل تصفية"
                  },
                  {
                    "line": 104,
                    "text": "ازالة التصفية"
                  },
                  {
                    "line": 105,
                    "text": "اقتراحات"
                  },
                  {
                    "line": 106,
                    "text": "الأخبار <https://momah.gov.sa/ar/news>"
                  },
                  {
                    "line": 107,
                    "text": "الفعاليات <https://momah.gov.sa/ar/events-list>"
                  },
                  {
                    "line": 108,
                    "text": "الخدمات الإلكترونية <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 109,
                    "text": "اتفاقية مستوى الخدمة <https://momah.gov.sa/ar/node/3442>"
                  },
                  {
                    "line": 110,
                    "text": "English <https://momah.gov.sa/en/e-services/appeal-management>"
                  },
                  {
                    "line": 111,
                    "text": "Breadcrumb"
                  },
                  {
                    "line": 112,
                    "text": "الرئيسية <https://momah.gov.sa/ar>"
                  },
                  {
                    "line": 113,
                    "text": "الخدمات الإلكترونية <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 114,
                    "text": "إدارة الاعتراضات"
                  },
                  {
                    "line": 115,
                    "text": "إدارة الاعتراضات"
                  },
                  {
                    "line": 116,
                    "text": "ابدأ الخدمة <https://idlelands-services.momah.gov.sa/Home/index>"
                  },
                  {
                    "line": 117,
                    "text": "الاعتراضات"
                  },
                  {
                    "line": 118,
                    "text": "اعتراض على الرسوم"
                  },
                  {
                    "line": 119,
                    "text": "حالة الاعتراض"
                  },
                  {
                    "line": 120,
                    "text": "قرار الرسوم."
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
    "input_tokens": 17556,
    "output_tokens": 109,
    "total_tokens": 17665,
    "provider_total_tokens": 17665,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13734,
    "cache_write_input_tokens": 3821
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2280596750001678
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
              "document_id": "SA-MOMAH-OBJECTIONS",
              "max_lines": 120,
              "page": 1,
              "start_line": 121
            },
            "name": "read_document",
            "toolUseId": "tooluse_9YgXNBsMLBrsuDatK693CZ",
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
        "inputTokens": 3821,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13734,
    "cacheReadInputTokens": 13734,
    "cacheWriteInputTokenCount": 3821,
    "cacheWriteInputTokens": 3821,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 17665
  },
  "metrics": {
    "latencyMs": 1361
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
            "document_id": "SA-MOMAH-OBJECTIONS",
            "max_lines": 120,
            "page": 1,
            "start_line": 121
          },
          "name": "read_document",
          "toolUseId": "tooluse_9YgXNBsMLBrsuDatK693CZ",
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
          "toolUseId": "tooluse_9YgXNBsMLBrsuDatK693CZ",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-OBJECTIONS",
                  "title": "إدارة الاعتراضات",
                  "url": "https://momah.gov.sa/ar/e-services/adart-alatradat",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:26:29.202232+00:00",
                  "sha256": "9e5ddfffc0593b0259ac019b796a81723bf29311640a06812368388cccda3de3",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    293
                  ]
                },
                "page": 1,
                "total_lines": 293,
                "start_line": 121,
                "end_line": 240,
                "next_line": 241,
                "lines": [
                  {
                    "line": 121,
                    "text": "رسوم الأراضي البيضاء."
                  },
                  {
                    "line": 122,
                    "text": "تتيح الخدمة تقديم اعتراض على قرار فرض الرسم ومتابعة الاعتراض المقدم ورفع الوثائق الداعمة."
                  },
                  {
                    "line": 123,
                    "text": "[image: Share on Facebook] https://momah.gov.sa/modules/custom/share_everywhere/img/facebook-share.svg"
                  },
                  {
                    "line": 124,
                    "text": "<https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-alatradat>"
                  },
                  {
                    "line": 125,
                    "text": "[image: Share on Twitter] https://momah.gov.sa/modules/custom/share_everywhere/img/twitter.svg"
                  },
                  {
                    "line": 126,
                    "text": "<https://twitter.com/intent/tweet?text=&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-alatradat>"
                  },
                  {
                    "line": 127,
                    "text": "[image: Share on LinkedIn] https://momah.gov.sa/modules/custom/share_everywhere/img/linkedin.svg"
                  },
                  {
                    "line": 128,
                    "text": "<https://www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-alatradat>"
                  },
                  {
                    "line": 129,
                    "text": "[image: Share via WhatsApp] https://momah.gov.sa/modules/custom/share_everywhere/img/whatsapp.svg"
                  },
                  {
                    "line": 130,
                    "text": "<whatsapp://send?text=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-alatradat>"
                  },
                  {
                    "line": 131,
                    "text": "[image: Copy site URL] https://momah.gov.sa/modules/custom/share_everywhere/img/copy-url.svg"
                  },
                  {
                    "line": 132,
                    "text": "طباعة"
                  },
                  {
                    "line": 133,
                    "text": "حفظ الصفحة"
                  },
                  {
                    "line": 134,
                    "text": "خطوات التقديم على الخدمة"
                  },
                  {
                    "line": 135,
                    "text": "المتطلبات"
                  },
                  {
                    "line": 136,
                    "text": "الاشتراطات والغرامات"
                  },
                  {
                    "line": 137,
                    "text": "1. تسجيل الدخول عبر \"النفاذ الوطني الموحد\"."
                  },
                  {
                    "line": 138,
                    "text": "2. اختيار خدمة \"إدارة الاعتراضات\" من قائمة الخدمات."
                  },
                  {
                    "line": 139,
                    "text": "3. عرض قائمة الاعتراضات وتصفية النتائج باستخدام معايير البحث."
                  },
                  {
                    "line": 140,
                    "text": "4. اختيار الاعتراض المطلوب لاستعراض حالته وتفاصيله."
                  },
                  {
                    "line": 141,
                    "text": "منصة الأراضي البيضاء - ويب"
                  },
                  {
                    "line": 142,
                    "text": "لا يوجد اشتراطات أو غرامات"
                  },
                  {
                    "line": 143,
                    "text": "امتلاك حساب نشط على منصة الأراضي البيضاء"
                  },
                  {
                    "line": 144,
                    "text": "يلزم وجود اعتراض مقدم مسبقًا للاستفادة من إجراءات الخدمة.\""
                  },
                  {
                    "line": 145,
                    "text": "لا تتطلب هذه الخدمة أي مستندات."
                  },
                  {
                    "line": 146,
                    "text": "الجمهور المستهدف"
                  },
                  {
                    "line": 147,
                    "text": "ملاك الأراضي ووكلاؤهم والمفوَّضون عنهم"
                  },
                  {
                    "line": 148,
                    "text": "الوقت اللازم للتنفيذ"
                  },
                  {
                    "line": 149,
                    "text": "فوري"
                  },
                  {
                    "line": 150,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 151,
                    "text": "منصة الأراضي البيضاء - ويب"
                  },
                  {
                    "line": 152,
                    "text": "تاريخ إصدار الخدمة"
                  },
                  {
                    "line": 153,
                    "text": "29/04/2017"
                  },
                  {
                    "line": 154,
                    "text": "لغات تقديم الخدمة"
                  },
                  {
                    "line": 155,
                    "text": "إنجليزي, عربي"
                  },
                  {
                    "line": 156,
                    "text": "رسوم تقديم الخدمة"
                  },
                  {
                    "line": 157,
                    "text": "حاسبة الرسوم <https://momah.gov.sa/ar/e-services/%D9%85%D8%AC%D8%A7%D9%86%D9%8A%D8%A9>"
                  },
                  {
                    "line": 158,
                    "text": "قنوات الدفع"
                  },
                  {
                    "line": 159,
                    "text": "تحميل دليل المستخدم <https://momah.gov.sa/sites/default/files/2026-10/_%D8%A7%D9%95%D8%AF%D8%A7%D8%B1%D8%A9%20%D8%A7%D9%84%D8%A7%D8%B9%D8%AA%D8%B1%D8%A7%D8%B6%D8%A7%D8%AA.pdf>"
                  },
                  {
                    "line": 160,
                    "text": "خدمة العملاء"
                  },
                  {
                    "line": 161,
                    "text": "الهاتف"
                  },
                  {
                    "line": 162,
                    "text": "920022440 <tel:920022440>"
                  },
                  {
                    "line": 163,
                    "text": "البريد الالكتروني"
                  },
                  {
                    "line": 164,
                    "text": "lands@momah.gov.sa <mailto:lands@momah.gov.sa>"
                  },
                  {
                    "line": 165,
                    "text": "أوقات العمل"
                  },
                  {
                    "line": 166,
                    "text": "8:00 ص - 10:00 م على مدار الأسبوع"
                  },
                  {
                    "line": 167,
                    "text": "الخدمات الذاتية"
                  },
                  {
                    "line": 168,
                    "text": "24 ساعة"
                  },
                  {
                    "line": 169,
                    "text": "زمن الاستجابة"
                  },
                  {
                    "line": 170,
                    "text": "فوري"
                  },
                  {
                    "line": 171,
                    "text": "الشكاوى"
                  },
                  {
                    "line": 172,
                    "text": "رفع شكوى <https://momah.gov.sa/ar/contact>"
                  },
                  {
                    "line": 173,
                    "text": "بلاغ عن فساد إلى نزاهة <https://momah.gov.sa/ar/report-corruption>"
                  },
                  {
                    "line": 174,
                    "text": "يمكنك التعرف على الخدمات المتاحة، ومن خلالها استعراض تفاصيل كل خدمة أو الانتقال للبدء في التقديم على الخدمة ."
                  },
                  {
                    "line": 175,
                    "text": "خدمات ذات الصلة"
                  },
                  {
                    "line": 176,
                    "text": "عرض الكل <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 177,
                    "text": "يمكنك الاطلاع على الخدمات التابعة"
                  },
                  {
                    "line": 178,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 179,
                    "text": "إدارة الفواتير"
                  },
                  {
                    "line": 180,
                    "text": "تتيح الخدمة استعراض قرارات الرسوم والفواتير المرتبطة بالأراضي، ومعرفة حالة الفاتورة وتفاصيلها، مع…"
                  },
                  {
                    "line": 181,
                    "text": "إلكتروني"
                  },
                  {
                    "line": 182,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/adart-alfwatyr>ابدأ الخدمة <https://idlelands-services.momah.gov.sa/Home/index>"
                  },
                  {
                    "line": 183,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 184,
                    "text": "تقييم الأرض"
                  },
                  {
                    "line": 185,
                    "text": "تتيح الخدمة استعراض تفاصيل التقييم المعتمد للأرض، بما يشمل القيمة التقديرية والبيانات المرتبطة بها…"
                  },
                  {
                    "line": 186,
                    "text": "إلكتروني"
                  },
                  {
                    "line": 187,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/tqyym-alard>ابدأ الخدمة <https://idlelands-services.momah.gov.sa/Home/index>"
                  },
                  {
                    "line": 188,
                    "text": "[image: التعليقات والاقتراحات] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/mail-02.svg"
                  },
                  {
                    "line": 189,
                    "text": "التعليقات والاقتراحات"
                  },
                  {
                    "line": 190,
                    "text": "لأي استفسار أو ملاحظات حول الخدمات الحكومية، يرجى ملء المعلومات المطلوبة."
                  },
                  {
                    "line": 191,
                    "text": "اتصل بنا <https://momah.gov.sa/ar/contact>"
                  },
                  {
                    "line": 192,
                    "text": "لم يتم تقديم أي أصوات حتى الآن."
                  },
                  {
                    "line": 193,
                    "text": "<table>"
                  },
                  {
                    "line": 194,
                    "text": "<tr><td>0 25 50 75 100 0 حفظ</td><td>لم يتم تقديم أي أصوات حتى الآن.</td></tr>"
                  },
                  {
                    "line": 195,
                    "text": "</table>"
                  },
                  {
                    "line": 196,
                    "text": "قيم هذه الخدمة"
                  },
                  {
                    "line": 197,
                    "text": "تم إرسال ردك بنجاح!"
                  },
                  {
                    "line": 198,
                    "text": "أخبرنا عن رأيك في هذه الخدمة"
                  },
                  {
                    "line": 199,
                    "text": "يرجى عدم تضمين معلومات شخصية أو مالية. سيتم إرسال تعليقك وتسجيله لغرض تحسين الخدمات."
                  },
                  {
                    "line": 200,
                    "text": "إغلاق"
                  },
                  {
                    "line": 201,
                    "text": "كيف تقيم هذه الخدمة؟"
                  },
                  {
                    "line": 202,
                    "text": "قيم تجربتك من (1) ضعيف إلى (5) ممتاز"
                  },
                  {
                    "line": 203,
                    "text": "لم يتم تقديم أي أصوات حتى الآن."
                  },
                  {
                    "line": 204,
                    "text": "<table>"
                  },
                  {
                    "line": 205,
                    "text": "<tr><td>0 25 50 75 100 0 حفظ</td><td>لم يتم تقديم أي أصوات حتى الآن.</td></tr>"
                  },
                  {
                    "line": 206,
                    "text": "</table>"
                  },
                  {
                    "line": 207,
                    "text": "اخبرنا عن تجربتك في هذه الخدمة"
                  },
                  {
                    "line": 208,
                    "text": "إرسال"
                  },
                  {
                    "line": 209,
                    "text": "لمزيد من المعلومات يمكنك مراجعة بيان المشاركة الإلكترونية <https://momah.gov.sa/ar/e-participation> و قواعد الاشتراك. <https://momah.gov.sa/ar/node/3442>"
                  },
                  {
                    "line": 210,
                    "text": "تاريخ اخر تحديث:"
                  },
                  {
                    "line": 211,
                    "text": "08/10/2026 - 13:02"
                  },
                  {
                    "line": 212,
                    "text": "المملكة العربية السعودية"
                  },
                  {
                    "line": 213,
                    "text": "هل استفدت من المعلومات المقدمة في هذه الصفحة؟"
                  },
                  {
                    "line": 214,
                    "text": "yes نعم"
                  },
                  {
                    "line": 215,
                    "text": "no لا"
                  },
                  {
                    "line": 216,
                    "text": "من فضلك أخبرنا بالسبب(اختر من خيار واحد او أكثر)"
                  },
                  {
                    "line": 217,
                    "text": "Close X"
                  },
                  {
                    "line": 218,
                    "text": "1 وجدت الصفحة مفيدة وواضحة"
                  },
                  {
                    "line": 219,
                    "text": "1 تمكنت من الوصول للمعلومات بسهولة"
                  },
                  {
                    "line": 220,
                    "text": "1 صياغة المحتوى متقن في هذه الصفحة"
                  },
                  {
                    "line": 221,
                    "text": "1 تصفح الصفحة مريح وسهل"
                  },
                  {
                    "line": 222,
                    "text": "1 المحتوى ذو صلة"
                  },
                  {
                    "line": 223,
                    "text": "1 لقد كانت مكتوبة بشكل جيد"
                  },
                  {
                    "line": 224,
                    "text": "1 جعل التخطيط من السهل القراءة"
                  },
                  {
                    "line": 225,
                    "text": "1 شيء آخر"
                  },
                  {
                    "line": 226,
                    "text": "1 المحتوى غير مفهوم"
                  },
                  {
                    "line": 227,
                    "text": "1 لم أتمكن من إيجاد المعلومات المراد الحصول عليها"
                  },
                  {
                    "line": 228,
                    "text": "1 واجهتني مشكلة تقنية"
                  },
                  {
                    "line": 229,
                    "text": "1 وجدت صعوبة في القراءة عند تصفح هذه الصفحة"
                  },
                  {
                    "line": 230,
                    "text": "1 المحتوى غير ذي صلة"
                  },
                  {
                    "line": 231,
                    "text": "1 المحتوى غير دقيق"
                  },
                  {
                    "line": 232,
                    "text": "1 المحتوى طويل جدًا"
                  },
                  {
                    "line": 233,
                    "text": "1 شيء آخر"
                  },
                  {
                    "line": 234,
                    "text": "انا"
                  },
                  {
                    "line": 235,
                    "text": "0 ذكر"
                  },
                  {
                    "line": 236,
                    "text": "1 أنثى"
                  },
                  {
                    "line": 237,
                    "text": "لمزيد من المعلومات يمكنك مراجعة بيان المشاركة الإلكترونية <https://momah.gov.sa/ar/e-participation> و إرسال"
                  },
                  {
                    "line": 238,
                    "text": "تعليق"
                  },
                  {
                    "line": 239,
                    "text": "Please do not include personal or financial information. Your comment will be sent and recorded for the purpose of improving services on the Balady platform."
                  },
                  {
                    "line": 240,
                    "text": "تعليق"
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
    "input_tokens": 21674,
    "output_tokens": 109,
    "total_tokens": 21783,
    "provider_total_tokens": 21783,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17555,
    "cache_write_input_tokens": 4118
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.315287036999962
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
              "document_id": "SA-MOMAH-OBJECTIONS",
              "max_lines": 53,
              "page": 1,
              "start_line": 241
            },
            "name": "read_document",
            "toolUseId": "tooluse_azTP68gNr0r27amPFN8SxP",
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
        "inputTokens": 4118,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17555,
    "cacheReadInputTokens": 17555,
    "cacheWriteInputTokenCount": 4118,
    "cacheWriteInputTokens": 4118,
    "inputTokens": 1,
    "outputTokens": 109,
    "serverToolUsage": {},
    "totalTokens": 21783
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
            "document_id": "SA-MOMAH-OBJECTIONS",
            "max_lines": 53,
            "page": 1,
            "start_line": 241
          },
          "name": "read_document",
          "toolUseId": "tooluse_azTP68gNr0r27amPFN8SxP",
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
          "toolUseId": "tooluse_azTP68gNr0r27amPFN8SxP",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-OBJECTIONS",
                  "title": "إدارة الاعتراضات",
                  "url": "https://momah.gov.sa/ar/e-services/adart-alatradat",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:26:29.202232+00:00",
                  "sha256": "9e5ddfffc0593b0259ac019b796a81723bf29311640a06812368388cccda3de3",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    293
                  ]
                },
                "page": 1,
                "total_lines": 293,
                "start_line": 241,
                "end_line": 293,
                "next_line": null,
                "lines": [
                  {
                    "line": 241,
                    "text": "إرسال"
                  },
                  {
                    "line": 242,
                    "text": "إغلاق"
                  },
                  {
                    "line": 243,
                    "text": "البوابة الإلكترونية"
                  },
                  {
                    "line": 244,
                    "text": "الأنظمة واللوائح وما في حكمها <https://momah.gov.sa/ar/regulations>"
                  },
                  {
                    "line": 245,
                    "text": "سياسة استخدام البيانات المفتوحة <https://momah.gov.sa/ar/node/3445>"
                  },
                  {
                    "line": 246,
                    "text": "سياسة حق الحصول على المعلومة <https://momah.gov.sa/ar/node/3446>"
                  },
                  {
                    "line": 247,
                    "text": "إشعار الخصوصية <https://momah.gov.sa/ar/node/50>"
                  },
                  {
                    "line": 248,
                    "text": "اتفاقية مستوى الخدمة <https://momah.gov.sa/ar/node/3442>"
                  },
                  {
                    "line": 249,
                    "text": "سهولة الوصول <https://momah.gov.sa/ar/node/14819>"
                  },
                  {
                    "line": 250,
                    "text": "أمن المعلومات <https://momah.gov.sa/ar/node/3443>"
                  },
                  {
                    "line": 251,
                    "text": "ميثاق المستخدمين <https://momah.gov.sa/ar/customer-charter>"
                  },
                  {
                    "line": 252,
                    "text": "سياسة الاستخدام <https://momah.gov.sa/ar/node/14820>"
                  },
                  {
                    "line": 253,
                    "text": "روابط مهمة"
                  },
                  {
                    "line": 254,
                    "text": "رؤية المملكة العربية السعوديّة 2030 <https://www.vision2030.gov.sa/ar/>"
                  },
                  {
                    "line": 255,
                    "text": "هيئة الحكومة الرقمية <https://momah.gov.sa/raqmi>"
                  },
                  {
                    "line": 256,
                    "text": "المنصة الوطنية <https://www.my.gov.sa>"
                  },
                  {
                    "line": 257,
                    "text": "منصة البيانات المفتوحة <https://momah.gov.sa/opendata>"
                  },
                  {
                    "line": 258,
                    "text": "منصة المشاركة المجتمعية (تفاعل) <https://momah.gov.sa/eparticipation/platform>"
                  },
                  {
                    "line": 259,
                    "text": "منصة الخدمات المالية (اعتماد) <https://portal.etimad.sa/>"
                  },
                  {
                    "line": 260,
                    "text": "ميزانية الدولة <https://www.mof.gov.sa/budget/Pages/default.aspx>"
                  },
                  {
                    "line": 261,
                    "text": "إبلاغ عن فساد (نزاهة) <https://momah.gov.sa/ar/node/3448>"
                  },
                  {
                    "line": 262,
                    "text": "المركز السعودي للتنافسية والأعمال <https://business.sa>"
                  },
                  {
                    "line": 263,
                    "text": "الهيئة السعودية للمهندسين <https://www.saudieng.sa/English>"
                  },
                  {
                    "line": 264,
                    "text": "المساعدة والدعم"
                  },
                  {
                    "line": 265,
                    "text": "دليل فروع الوزارة / الأمانات <https://momah.gov.sa/ar/branches>"
                  },
                  {
                    "line": 266,
                    "text": "اتصل بنا <https://momah.gov.sa/ar/contact>"
                  },
                  {
                    "line": 267,
                    "text": "الأسئلة الشائعة <https://momah.gov.sa/ar/faqs>"
                  },
                  {
                    "line": 268,
                    "text": "الإبلاغ عن شبهة فساد <https://momah.gov.sa/report-corruption>"
                  },
                  {
                    "line": 269,
                    "text": "تواصل معنا"
                  },
                  {
                    "line": 270,
                    "text": "بلاغات البلدية940 <tel:940>"
                  },
                  {
                    "line": 271,
                    "text": "سكني199090 <tel:199090>"
                  },
                  {
                    "line": 272,
                    "text": "بلدي199040 <tel:199040>"
                  },
                  {
                    "line": 273,
                    "text": "تابعنا على"
                  },
                  {
                    "line": 274,
                    "text": "[image: facebook] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/facebook.svg <https://www.facebook.com/saudimomra>"
                  },
                  {
                    "line": 275,
                    "text": "[image: instagram] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/instagram.svg <https://www.instagram.com/saudimomrah/?igshid=NTc4MTIwNjQ2YQ%3D%3D>"
                  },
                  {
                    "line": 276,
                    "text": "[image: twitter] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/twitter.svg <https://x.com/Momah_SA>"
                  },
                  {
                    "line": 277,
                    "text": "<https://www.youtube.com/user/SaudiMOMRA>"
                  },
                  {
                    "line": 278,
                    "text": "[image: snapchat] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/snapchat.svg <https://www.snapchat.com/add/saudihousing>"
                  },
                  {
                    "line": 279,
                    "text": "تطبيق بلدي"
                  },
                  {
                    "line": 280,
                    "text": "[image: apple store] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/apple-store.png <https://apps.apple.com/sa/app/%D8%A8%D9%84%D8%AF%D9%8A/id1522185123>"
                  },
                  {
                    "line": 281,
                    "text": "[image: google play] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/google-play.png <https://play.google.com/store/apps/details?id=momra.balady.android&hl=ar&gl=US>"
                  },
                  {
                    "line": 282,
                    "text": "خريطة الموقع <https://momah.gov.sa/sitemap>"
                  },
                  {
                    "line": 283,
                    "text": "شروط الاستخدام <https://momah.gov.sa/ar/node/14820>"
                  },
                  {
                    "line": 284,
                    "text": "جميع الحقوق محفوظة - وزارة البلديات والإسكان © 2026"
                  },
                  {
                    "line": 285,
                    "text": "تم تطويره وصيانته بواسطة وزارة البلديات والإسكان"
                  },
                  {
                    "line": 286,
                    "text": "آخر تحديث: 2026/11/06"
                  },
                  {
                    "line": 287,
                    "text": "[image: 2026 Year of Artificial Intelligence] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/AiLogo.svg"
                  },
                  {
                    "line": 288,
                    "text": "[image: وزارة البلديات والإسكان] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/logo.png <https://momah.gov.sa/ar>"
                  },
                  {
                    "line": 289,
                    "text": "[image: Vision 2030] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/roya.png <https://www.vision2030.gov.sa/ar/>"
                  },
                  {
                    "line": 290,
                    "text": "[image: W3C XHTML 1.0 Validated] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/f1.png"
                  },
                  {
                    "line": 291,
                    "text": "[image: W3C CSS Validated] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/f2.png"
                  },
                  {
                    "line": 292,
                    "text": "[image: WAI-A WCAG 1.0] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/f3.png"
                  },
                  {
                    "line": 293,
                    "text": "[image: Ehsan] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/ehsan.svg <https://ehsan.sa/>"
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
    "input_tokens": 24065,
    "output_tokens": 135,
    "total_tokens": 24200,
    "provider_total_tokens": 24200,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21673,
    "cache_write_input_tokens": 2391
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.866436392000196
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أقرأ وثيقة المدد الإضافية كاملة."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "SA-MOMAH-EXTENSIONS",
              "max_lines": 120,
              "page": 1,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_OrNFFkUTtKgCchAwBp8lba",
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
        "inputTokens": 2391,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 21673,
    "cacheReadInputTokens": 21673,
    "cacheWriteInputTokenCount": 2391,
    "cacheWriteInputTokens": 2391,
    "inputTokens": 1,
    "outputTokens": 135,
    "serverToolUsage": {},
    "totalTokens": 24200
  },
  "metrics": {
    "latencyMs": 1904
  }
}
```

### Model text, verbatim

الآن أقرأ وثيقة المدد الإضافية كاملة.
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
        "text": "الآن أقرأ وثيقة المدد الإضافية كاملة."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "SA-MOMAH-EXTENSIONS",
            "max_lines": 120,
            "page": 1,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_OrNFFkUTtKgCchAwBp8lba",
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
          "toolUseId": "tooluse_OrNFFkUTtKgCchAwBp8lba",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-EXTENSIONS",
                  "title": "إدارة المدد الإضافية",
                  "url": "https://momah.gov.sa/ar/e-services/adart-almdd-aladafyt",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:26:29.710013+00:00",
                  "sha256": "2cb5bbed891c23ccaa276007d24e17661dba8363a4c68da29b769e1068902588",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    299
                  ]
                },
                "page": 1,
                "total_lines": 299,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "تجاوز إلى المحتوى الرئيسي <https://momah.gov.sa/ar/e-services/adart-almdd-aladafyt#main-content>"
                  },
                  {
                    "line": 2,
                    "text": "﻿"
                  },
                  {
                    "line": 3,
                    "text": "موقع حكومي رسمي تابع لحكومة المملكة العربية السعوديةكيف تتحقق"
                  },
                  {
                    "line": 4,
                    "text": "الإعدادات"
                  },
                  {
                    "line": 5,
                    "text": "[image: Share on Facebook] https://momah.gov.sa/modules/custom/share_everywhere/img/facebook-share.svg"
                  },
                  {
                    "line": 6,
                    "text": "<https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-almdd-aladafyt>"
                  },
                  {
                    "line": 7,
                    "text": "[image: Share on Twitter] https://momah.gov.sa/modules/custom/share_everywhere/img/twitter.svg"
                  },
                  {
                    "line": 8,
                    "text": "<https://twitter.com/intent/tweet?text=&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-almdd-aladafyt>"
                  },
                  {
                    "line": 9,
                    "text": "[image: Share on LinkedIn] https://momah.gov.sa/modules/custom/share_everywhere/img/linkedin.svg"
                  },
                  {
                    "line": 10,
                    "text": "<https://www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-almdd-aladafyt>"
                  },
                  {
                    "line": 11,
                    "text": "[image: Share via WhatsApp] https://momah.gov.sa/modules/custom/share_everywhere/img/whatsapp.svg"
                  },
                  {
                    "line": 12,
                    "text": "<whatsapp://send?text=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-almdd-aladafyt>"
                  },
                  {
                    "line": 13,
                    "text": "[image: Copy site URL] https://momah.gov.sa/modules/custom/share_everywhere/img/copy-url.svg"
                  },
                  {
                    "line": 14,
                    "text": "طباعة"
                  },
                  {
                    "line": 15,
                    "text": "حفظ الصفحة"
                  },
                  {
                    "line": 16,
                    "text": "أدوات سهولة الوصول"
                  },
                  {
                    "line": 17,
                    "text": "روابط المواقع الالكترونية الرسمية السعودية تنتهي بgov.saجميع روابط المواقع الرسمية التابعة للجهات الحكومية في المملكة العربية السعودية تنتهي بـgov.sa"
                  },
                  {
                    "line": 18,
                    "text": "المواقع الالكترونية الحكومية تستخدم بروتوكولHTTPS للتشفير و الأمان.تحقق من الموقع يستخدم بروتكول HTTPS"
                  },
                  {
                    "line": 19,
                    "text": "مسجل لدى هيئة الحكومة الرقمية برقم:20260115074 <https://momah.gov.sa/ministry/raqmi>"
                  },
                  {
                    "line": 20,
                    "text": "[image: الرئيسية] https://momah.gov.sa/themes/custom/momrah-theme/logo.svg <https://momah.gov.sa/ar>"
                  },
                  {
                    "line": 21,
                    "text": "القائمة الرئيسية"
                  },
                  {
                    "line": 22,
                    "text": "الوزارة <https://momah.gov.sa/menu/ministry>"
                  },
                  {
                    "line": 23,
                    "text": "عن الوزارة"
                  },
                  {
                    "line": 24,
                    "text": "من نحن <https://momah.gov.sa/ar/about>"
                  },
                  {
                    "line": 25,
                    "text": "الهيكل التنظيمي <https://momah.gov.sa/ar/organizational-structure>"
                  },
                  {
                    "line": 26,
                    "text": "السيرة الذاتية لمعالي الوزير <https://momah.gov.sa/ar/ministercv>"
                  },
                  {
                    "line": 27,
                    "text": "المبادرات المساهمة في 2030 <https://momah.gov.sa/ar/initiatives>"
                  },
                  {
                    "line": 28,
                    "text": "البيانات والمشاركة"
                  },
                  {
                    "line": 29,
                    "text": "المشاركة الإلكترونية <https://momah.gov.sa/ar/node/16369>"
                  },
                  {
                    "line": 30,
                    "text": "البيانات المفتوحة <https://momah.gov.sa/ar/open-data>"
                  },
                  {
                    "line": 31,
                    "text": "مكتبة الدراسات <https://momah.gov.sa/ar/studies-library>"
                  },
                  {
                    "line": 32,
                    "text": "المصطلحات <https://momah.gov.sa/ar/dictionary>"
                  },
                  {
                    "line": 33,
                    "text": "الأنظمة والسياسات"
                  },
                  {
                    "line": 34,
                    "text": "الأنظمة واللوائح <https://momah.gov.sa/ar/regulations>"
                  },
                  {
                    "line": 35,
                    "text": "أمن المعلومات <https://momah.gov.sa/ar/node/3443>"
                  },
                  {
                    "line": 36,
                    "text": "سهولة الوصول <https://momah.gov.sa/ar/node/14819>"
                  },
                  {
                    "line": 37,
                    "text": "سياسة الإستخدام <https://momah.gov.sa/ar/node/14820>"
                  },
                  {
                    "line": 38,
                    "text": "خطط الكوارث <https://momah.gov.sa/ar/disaster-plans>"
                  },
                  {
                    "line": 39,
                    "text": "المنصات <https://momah.gov.sa/menu/programs>"
                  },
                  {
                    "line": 40,
                    "text": "بلدي <https://balady.gov.sa>"
                  },
                  {
                    "line": 41,
                    "text": "فرص <https://furas.momah.gov.sa/>"
                  },
                  {
                    "line": 42,
                    "text": "إتمام <https://etmam.momah.gov.sa/>"
                  },
                  {
                    "line": 43,
                    "text": "سكني <https://sakani.sa>"
                  },
                  {
                    "line": 44,
                    "text": "إيجار <https://momah.gov.sa/ar/node/17078>"
                  },
                  {
                    "line": 45,
                    "text": "التحفيز العقاري <https://lo.momah.gov.sa/>"
                  },
                  {
                    "line": 46,
                    "text": "مُـلاّك <https://mullak.rega.gov.sa/>"
                  },
                  {
                    "line": 47,
                    "text": "الإسكان التنموي <https://tanmawi.momah.gov.sa/>"
                  },
                  {
                    "line": 48,
                    "text": "البناء المستدام <https://mostadam.sa/ar>"
                  },
                  {
                    "line": 49,
                    "text": "فرز الوحدات العقارية <https://subdivision-services.rega.gov.sa/>"
                  },
                  {
                    "line": 50,
                    "text": "المعهد العقاري السعودي <https://momah.gov.sa/ar/node/16790>"
                  },
                  {
                    "line": 51,
                    "text": "مبادرة البناء الحديث <https://mc.momah.gov.sa/>"
                  },
                  {
                    "line": 52,
                    "text": "الخدمات الإلكترونية <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 53,
                    "text": "المركز الإعلامي <https://momah.gov.sa/menu/media-center>"
                  },
                  {
                    "line": 54,
                    "text": "أخبار الوزارة <https://momah.gov.sa/ar/news>"
                  },
                  {
                    "line": 55,
                    "text": "المجلة <https://momah.gov.sa/ar/housing-magazine>"
                  },
                  {
                    "line": 56,
                    "text": "الأدلة والهويات الاتصالية <https://momah.gov.sa/ar/identity>"
                  },
                  {
                    "line": 57,
                    "text": "الفعاليات <https://momah.gov.sa/ar/events-list>"
                  },
                  {
                    "line": 58,
                    "text": "الاعلانات <https://momah.gov.sa/ar/announcements>"
                  },
                  {
                    "line": 59,
                    "text": "الاستبيانات <https://momah.gov.sa/ar/surveys>"
                  },
                  {
                    "line": 60,
                    "text": "وسائل التواصل الاجتماعي <https://momah.gov.sa/ar/social-media>"
                  },
                  {
                    "line": 61,
                    "text": "نشرة الإسكان <https://momah.gov.sa/ar/housing-periodical>"
                  },
                  {
                    "line": 62,
                    "text": "تواصل معنا <https://momah.gov.sa/menu/contacts>"
                  },
                  {
                    "line": 63,
                    "text": "المساعدة والدعم <https://momah.gov.sa/ar/help-and-support>"
                  },
                  {
                    "line": 64,
                    "text": "دليل فروع الوزارة / الأمانات <https://momah.gov.sa/ar/branches>"
                  },
                  {
                    "line": 65,
                    "text": "الإبلاغ عن شبهة فساد <https://momah.gov.sa/report-corruption>"
                  },
                  {
                    "line": 66,
                    "text": "رأيك يهمنا <https://momah.gov.sa/form/your-opinion>"
                  },
                  {
                    "line": 67,
                    "text": "مركز الابتكار <https://momah.gov.sa/ar/innovationplatform>"
                  },
                  {
                    "line": 68,
                    "text": "الوظائف <https://momah.gov.sa/ar/node/14717>"
                  },
                  {
                    "line": 69,
                    "text": "تواصل مع معالي الوزير <https://momah.gov.sa/ar/node/15032>"
                  },
                  {
                    "line": 70,
                    "text": "الشراكات و التعاون الدولي <https://momah.gov.sa/form/partnerships-and-cooperation>"
                  },
                  {
                    "line": 71,
                    "text": "الاستعلام عن المعاملات <https://momah.gov.sa/ar/node/16900>"
                  },
                  {
                    "line": 72,
                    "text": "بحث"
                  },
                  {
                    "line": 73,
                    "text": "بحث"
                  },
                  {
                    "line": 74,
                    "text": "بحث"
                  },
                  {
                    "line": 75,
                    "text": "البحث المتقدم <https://momah.gov.sa/ar/content-search>"
                  },
                  {
                    "line": 76,
                    "text": "نتائج البحث"
                  },
                  {
                    "line": 77,
                    "text": "ترتيب حسب"
                  },
                  {
                    "line": 78,
                    "text": "تصفية"
                  },
                  {
                    "line": 79,
                    "text": "نوع المحتوى"
                  },
                  {
                    "line": 80,
                    "text": "news الأخبار"
                  },
                  {
                    "line": 81,
                    "text": "identities الأدلة والهويات الإتصالية"
                  },
                  {
                    "line": 82,
                    "text": "faq الأسئلة الشائعة"
                  },
                  {
                    "line": 83,
                    "text": "announcements الإعلانات"
                  },
                  {
                    "line": 84,
                    "text": "open_data البيانات المفتوحة"
                  },
                  {
                    "line": 85,
                    "text": "challenges التحديات"
                  },
                  {
                    "line": 86,
                    "text": "apps التطبيقات"
                  },
                  {
                    "line": 87,
                    "text": "e_services الخدمات الإلكترونية"
                  },
                  {
                    "line": 88,
                    "text": "curriculum_vitae السيرة الذاتية"
                  },
                  {
                    "line": 89,
                    "text": "disasters الطوارئ والكوارث"
                  },
                  {
                    "line": 90,
                    "text": "events الفعاليات"
                  },
                  {
                    "line": 91,
                    "text": "regulations اللوائح والاشتراطات"
                  },
                  {
                    "line": 92,
                    "text": "initiatives المبادرات"
                  },
                  {
                    "line": 93,
                    "text": "electronic_participation المشاركة الإلكترونية"
                  },
                  {
                    "line": 94,
                    "text": "programs برامج"
                  },
                  {
                    "line": 95,
                    "text": "branches دليل الفروع"
                  },
                  {
                    "line": 96,
                    "text": "partner شريك"
                  },
                  {
                    "line": 97,
                    "text": "page صفحة أساسية"
                  },
                  {
                    "line": 98,
                    "text": "request_open_data طلب بيانات مفتوحة"
                  },
                  {
                    "line": 99,
                    "text": "housing_magazine مجلة الإسكان"
                  },
                  {
                    "line": 100,
                    "text": "systems نظم وتطبيقات الوزارة"
                  },
                  {
                    "line": 101,
                    "text": "minister وزير"
                  },
                  {
                    "line": 102,
                    "text": "agency وكالات الوزارة"
                  },
                  {
                    "line": 103,
                    "text": "عمل تصفية"
                  },
                  {
                    "line": 104,
                    "text": "ازالة التصفية"
                  },
                  {
                    "line": 105,
                    "text": "اقتراحات"
                  },
                  {
                    "line": 106,
                    "text": "الأخبار <https://momah.gov.sa/ar/news>"
                  },
                  {
                    "line": 107,
                    "text": "الفعاليات <https://momah.gov.sa/ar/events-list>"
                  },
                  {
                    "line": 108,
                    "text": "الخدمات الإلكترونية <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 109,
                    "text": "اتفاقية مستوى الخدمة <https://momah.gov.sa/ar/node/3442>"
                  },
                  {
                    "line": 110,
                    "text": "English <https://momah.gov.sa/en/e-services/grace-period-management>"
                  },
                  {
                    "line": 111,
                    "text": "Breadcrumb"
                  },
                  {
                    "line": 112,
                    "text": "الرئيسية <https://momah.gov.sa/ar>"
                  },
                  {
                    "line": 113,
                    "text": "الخدمات الإلكترونية <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 114,
                    "text": "إدارة المدد الإضافية"
                  },
                  {
                    "line": 115,
                    "text": "إدارة المدد الإضافية"
                  },
                  {
                    "line": 116,
                    "text": "ابدأ الخدمة <https://idlelands-services.momah.gov.sa/TimeLimitRequest/Index>"
                  },
                  {
                    "line": 117,
                    "text": "الأراضي البيضاء"
                  },
                  {
                    "line": 118,
                    "text": "مدة إضافية"
                  },
                  {
                    "line": 119,
                    "text": "تعديل المدة الإضافية"
                  },
                  {
                    "line": 120,
                    "text": "طلب مدة إضافية"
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
    "input_tokens": 27941,
    "output_tokens": 108,
    "total_tokens": 28049,
    "provider_total_tokens": 28049,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 24064,
    "cache_write_input_tokens": 3876
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2901636609999514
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
              "document_id": "SA-MOMAH-EXTENSIONS",
              "max_lines": 120,
              "page": 1,
              "start_line": 121
            },
            "name": "read_document",
            "toolUseId": "tooluse_b2VDppEvJt8Iv5SaCC5aeW",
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
        "inputTokens": 3876,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 24064,
    "cacheReadInputTokens": 24064,
    "cacheWriteInputTokenCount": 3876,
    "cacheWriteInputTokens": 3876,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 28049
  },
  "metrics": {
    "latencyMs": 1412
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
            "document_id": "SA-MOMAH-EXTENSIONS",
            "max_lines": 120,
            "page": 1,
            "start_line": 121
          },
          "name": "read_document",
          "toolUseId": "tooluse_b2VDppEvJt8Iv5SaCC5aeW",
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
          "toolUseId": "tooluse_b2VDppEvJt8Iv5SaCC5aeW",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-EXTENSIONS",
                  "title": "إدارة المدد الإضافية",
                  "url": "https://momah.gov.sa/ar/e-services/adart-almdd-aladafyt",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:26:29.710013+00:00",
                  "sha256": "2cb5bbed891c23ccaa276007d24e17661dba8363a4c68da29b769e1068902588",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    299
                  ]
                },
                "page": 1,
                "total_lines": 299,
                "start_line": 121,
                "end_line": 240,
                "next_line": 241,
                "lines": [
                  {
                    "line": 121,
                    "text": "رسوم الأراضي البيضاء"
                  },
                  {
                    "line": 122,
                    "text": "متابعة الطلبات"
                  },
                  {
                    "line": 123,
                    "text": "تتيح الخدمة تقديم طلب مدة إضافية لتطوير الأرض أو بنائها وفقاً للضوابط الفنية لتطوير الأراضي البيضاء ومتابعة طلبات المدد الإضافية المقدمة وتقارير نسب الإنجاز المطلوبة."
                  },
                  {
                    "line": 124,
                    "text": "اتفاقية مستوى الخدمة <https://sakani.sa/terms>"
                  },
                  {
                    "line": 125,
                    "text": "الخصوصية وشروط الاستخدام <https://idlelands.momah.gov.sa/ar/Privacy-policy>"
                  },
                  {
                    "line": 126,
                    "text": "[image: Share on Facebook] https://momah.gov.sa/modules/custom/share_everywhere/img/facebook-share.svg"
                  },
                  {
                    "line": 127,
                    "text": "<https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-almdd-aladafyt>"
                  },
                  {
                    "line": 128,
                    "text": "[image: Share on Twitter] https://momah.gov.sa/modules/custom/share_everywhere/img/twitter.svg"
                  },
                  {
                    "line": 129,
                    "text": "<https://twitter.com/intent/tweet?text=&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-almdd-aladafyt>"
                  },
                  {
                    "line": 130,
                    "text": "[image: Share on LinkedIn] https://momah.gov.sa/modules/custom/share_everywhere/img/linkedin.svg"
                  },
                  {
                    "line": 131,
                    "text": "<https://www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-almdd-aladafyt>"
                  },
                  {
                    "line": 132,
                    "text": "[image: Share via WhatsApp] https://momah.gov.sa/modules/custom/share_everywhere/img/whatsapp.svg"
                  },
                  {
                    "line": 133,
                    "text": "<whatsapp://send?text=https%3A%2F%2Fmomah.gov.sa%2Far%2Fe-services%2Fadart-almdd-aladafyt>"
                  },
                  {
                    "line": 134,
                    "text": "[image: Copy site URL] https://momah.gov.sa/modules/custom/share_everywhere/img/copy-url.svg"
                  },
                  {
                    "line": 135,
                    "text": "طباعة"
                  },
                  {
                    "line": 136,
                    "text": "حفظ الصفحة"
                  },
                  {
                    "line": 137,
                    "text": "خطوات التقديم على الخدمة"
                  },
                  {
                    "line": 138,
                    "text": "المتطلبات"
                  },
                  {
                    "line": 139,
                    "text": "الاشتراطات والغرامات"
                  },
                  {
                    "line": 140,
                    "text": "تسجيل الدخول عبر \"\"النفاذ الوطني الموحد\"\"."
                  },
                  {
                    "line": 141,
                    "text": "اختيار خدمة \"\"إدارة المدد الإضافية\"\" من قائمة الخدمات."
                  },
                  {
                    "line": 142,
                    "text": "استعراض قائمة طلبات المدد الإضافية وحالة كل طلب."
                  },
                  {
                    "line": 143,
                    "text": "استعراض تفاصيل الطلب أو طلب تعديل المدة، بحسب الحاجة.\""
                  },
                  {
                    "line": 144,
                    "text": "منصة الأراضي البيضاء - ويب"
                  },
                  {
                    "line": 145,
                    "text": "لا يوجد اشتراطات أو غرامات"
                  },
                  {
                    "line": 146,
                    "text": "امتلاك حساب نشط على منصة الأراضي البيضاء."
                  },
                  {
                    "line": 147,
                    "text": "وجود طلب مدة إضافية.\""
                  },
                  {
                    "line": 148,
                    "text": "امتلاك حساب نشط على منصة الأراضي البيضاء."
                  },
                  {
                    "line": 149,
                    "text": "وجود طلب مدة إضافية.\""
                  },
                  {
                    "line": 150,
                    "text": "الجمهور المستهدف"
                  },
                  {
                    "line": 151,
                    "text": "ملاك الأراضي ووكلاؤهم والمفوَّضون عنهم"
                  },
                  {
                    "line": 152,
                    "text": "الوقت اللازم للتنفيذ"
                  },
                  {
                    "line": 153,
                    "text": "فوراً"
                  },
                  {
                    "line": 154,
                    "text": "قنوات تقديم الخدمة"
                  },
                  {
                    "line": 155,
                    "text": "منصة الأراضي البيضاء - ويب"
                  },
                  {
                    "line": 156,
                    "text": "تاريخ إصدار الخدمة"
                  },
                  {
                    "line": 157,
                    "text": "01/05/2024"
                  },
                  {
                    "line": 158,
                    "text": "المنتج"
                  },
                  {
                    "line": 159,
                    "text": "الأراضي البيضاء"
                  },
                  {
                    "line": 160,
                    "text": "لغات تقديم الخدمة"
                  },
                  {
                    "line": 161,
                    "text": "إنجليزي, عربي"
                  },
                  {
                    "line": 162,
                    "text": "رسوم تقديم الخدمة"
                  },
                  {
                    "line": 163,
                    "text": "حاسبة الرسوم <https://momah.gov.sa/ar/e-services/%D9%85%D8%AC%D8%A7%D9%86%D9%8A%D8%A9>"
                  },
                  {
                    "line": 164,
                    "text": "قنوات الدفع"
                  },
                  {
                    "line": 165,
                    "text": "تحميل دليل المستخدم <https://momah.gov.sa/sites/default/files/2026-10/_%D8%A7%D9%95%D8%AF%D8%A7%D8%B1%D8%A9%20%D9%85%D9%87%D9%84%20%D8%A7%D9%84%D8%B3%D8%AF%D8%A7%D8%AF.pdf>"
                  },
                  {
                    "line": 166,
                    "text": "خدمة العملاء"
                  },
                  {
                    "line": 167,
                    "text": "الهاتف"
                  },
                  {
                    "line": 168,
                    "text": "920022440 <tel:920022440>"
                  },
                  {
                    "line": 169,
                    "text": "البريد الالكتروني"
                  },
                  {
                    "line": 170,
                    "text": "lands@momah.gov.sa <mailto:lands@momah.gov.sa>"
                  },
                  {
                    "line": 171,
                    "text": "أوقات العمل"
                  },
                  {
                    "line": 172,
                    "text": "8:00 ص - 10:00 م على مدار الأسبوع"
                  },
                  {
                    "line": 173,
                    "text": "الخدمات الذاتية"
                  },
                  {
                    "line": 174,
                    "text": "24/7 على مدار الساعة"
                  },
                  {
                    "line": 175,
                    "text": "زمن الاستجابة"
                  },
                  {
                    "line": 176,
                    "text": "فوري"
                  },
                  {
                    "line": 177,
                    "text": "الشكاوى"
                  },
                  {
                    "line": 178,
                    "text": "رفع شكوى <https://momah.gov.sa/ar/contact>"
                  },
                  {
                    "line": 179,
                    "text": "بلاغ عن فساد إلى نزاهة <https://momah.gov.sa/ar/report-corruption>"
                  },
                  {
                    "line": 180,
                    "text": "يمكنك التعرف على الخدمات المتاحة، ومن خلالها استعراض تفاصيل كل خدمة أو الانتقال للبدء في التقديم على الخدمة ."
                  },
                  {
                    "line": 181,
                    "text": "خدمات ذات الصلة"
                  },
                  {
                    "line": 182,
                    "text": "عرض الكل <https://momah.gov.sa/ar/e-services>"
                  },
                  {
                    "line": 183,
                    "text": "يمكنك الاطلاع على الخدمات التابعة"
                  },
                  {
                    "line": 184,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 185,
                    "text": "إدارة الاعتراضات"
                  },
                  {
                    "line": 186,
                    "text": "تتيح الخدمة تقديم اعتراض على قرار فرض الرسم ومتابعة الاعتراض المقدم ورفع الوثائق الداعمة."
                  },
                  {
                    "line": 187,
                    "text": "إلكتروني"
                  },
                  {
                    "line": 188,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/adart-alatradat>ابدأ الخدمة <https://idlelands-services.momah.gov.sa/Home/index>"
                  },
                  {
                    "line": 189,
                    "text": "[image] https://momah.gov.sa/themes/custom/momrah-theme/icon-serv-check-circle.svg"
                  },
                  {
                    "line": 190,
                    "text": "إدارة الفواتير"
                  },
                  {
                    "line": 191,
                    "text": "تتيح الخدمة استعراض قرارات الرسوم والفواتير المرتبطة بالأراضي، ومعرفة حالة الفاتورة وتفاصيلها، مع…"
                  },
                  {
                    "line": 192,
                    "text": "إلكتروني"
                  },
                  {
                    "line": 193,
                    "text": "التفاصيل <https://momah.gov.sa/ar/e-services/adart-alfwatyr>ابدأ الخدمة <https://idlelands-services.momah.gov.sa/Home/index>"
                  },
                  {
                    "line": 194,
                    "text": "[image: التعليقات والاقتراحات] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/mail-02.svg"
                  },
                  {
                    "line": 195,
                    "text": "التعليقات والاقتراحات"
                  },
                  {
                    "line": 196,
                    "text": "لأي استفسار أو ملاحظات حول الخدمات الحكومية، يرجى ملء المعلومات المطلوبة."
                  },
                  {
                    "line": 197,
                    "text": "اتصل بنا <https://momah.gov.sa/ar/contact>"
                  },
                  {
                    "line": 198,
                    "text": "لم يتم تقديم أي أصوات حتى الآن."
                  },
                  {
                    "line": 199,
                    "text": "<table>"
                  },
                  {
                    "line": 200,
                    "text": "<tr><td>0 25 50 75 100 0 حفظ</td><td>لم يتم تقديم أي أصوات حتى الآن.</td></tr>"
                  },
                  {
                    "line": 201,
                    "text": "</table>"
                  },
                  {
                    "line": 202,
                    "text": "قيم هذه الخدمة"
                  },
                  {
                    "line": 203,
                    "text": "تم إرسال ردك بنجاح!"
                  },
                  {
                    "line": 204,
                    "text": "أخبرنا عن رأيك في هذه الخدمة"
                  },
                  {
                    "line": 205,
                    "text": "يرجى عدم تضمين معلومات شخصية أو مالية. سيتم إرسال تعليقك وتسجيله لغرض تحسين الخدمات."
                  },
                  {
                    "line": 206,
                    "text": "إغلاق"
                  },
                  {
                    "line": 207,
                    "text": "كيف تقيم هذه الخدمة؟"
                  },
                  {
                    "line": 208,
                    "text": "قيم تجربتك من (1) ضعيف إلى (5) ممتاز"
                  },
                  {
                    "line": 209,
                    "text": "لم يتم تقديم أي أصوات حتى الآن."
                  },
                  {
                    "line": 210,
                    "text": "<table>"
                  },
                  {
                    "line": 211,
                    "text": "<tr><td>0 25 50 75 100 0 حفظ</td><td>لم يتم تقديم أي أصوات حتى الآن.</td></tr>"
                  },
                  {
                    "line": 212,
                    "text": "</table>"
                  },
                  {
                    "line": 213,
                    "text": "اخبرنا عن تجربتك في هذه الخدمة"
                  },
                  {
                    "line": 214,
                    "text": "إرسال"
                  },
                  {
                    "line": 215,
                    "text": "لمزيد من المعلومات يمكنك مراجعة بيان المشاركة الإلكترونية <https://momah.gov.sa/ar/e-participation> و قواعد الاشتراك. <https://momah.gov.sa/ar/node/3442>"
                  },
                  {
                    "line": 216,
                    "text": "تاريخ اخر تحديث:"
                  },
                  {
                    "line": 217,
                    "text": "08/10/2026 - 12:54"
                  },
                  {
                    "line": 218,
                    "text": "المملكة العربية السعودية"
                  },
                  {
                    "line": 219,
                    "text": "هل استفدت من المعلومات المقدمة في هذه الصفحة؟"
                  },
                  {
                    "line": 220,
                    "text": "yes نعم"
                  },
                  {
                    "line": 221,
                    "text": "no لا"
                  },
                  {
                    "line": 222,
                    "text": "من فضلك أخبرنا بالسبب(اختر من خيار واحد او أكثر)"
                  },
                  {
                    "line": 223,
                    "text": "Close X"
                  },
                  {
                    "line": 224,
                    "text": "1 وجدت الصفحة مفيدة وواضحة"
                  },
                  {
                    "line": 225,
                    "text": "1 تمكنت من الوصول للمعلومات بسهولة"
                  },
                  {
                    "line": 226,
                    "text": "1 صياغة المحتوى متقن في هذه الصفحة"
                  },
                  {
                    "line": 227,
                    "text": "1 تصفح الصفحة مريح وسهل"
                  },
                  {
                    "line": 228,
                    "text": "1 المحتوى ذو صلة"
                  },
                  {
                    "line": 229,
                    "text": "1 لقد كانت مكتوبة بشكل جيد"
                  },
                  {
                    "line": 230,
                    "text": "1 جعل التخطيط من السهل القراءة"
                  },
                  {
                    "line": 231,
                    "text": "1 شيء آخر"
                  },
                  {
                    "line": 232,
                    "text": "1 المحتوى غير مفهوم"
                  },
                  {
                    "line": 233,
                    "text": "1 لم أتمكن من إيجاد المعلومات المراد الحصول عليها"
                  },
                  {
                    "line": 234,
                    "text": "1 واجهتني مشكلة تقنية"
                  },
                  {
                    "line": 235,
                    "text": "1 وجدت صعوبة في القراءة عند تصفح هذه الصفحة"
                  },
                  {
                    "line": 236,
                    "text": "1 المحتوى غير ذي صلة"
                  },
                  {
                    "line": 237,
                    "text": "1 المحتوى غير دقيق"
                  },
                  {
                    "line": 238,
                    "text": "1 المحتوى طويل جدًا"
                  },
                  {
                    "line": 239,
                    "text": "1 شيء آخر"
                  },
                  {
                    "line": 240,
                    "text": "انا"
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
    "input_tokens": 32095,
    "output_tokens": 108,
    "total_tokens": 32203,
    "provider_total_tokens": 32203,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27940,
    "cache_write_input_tokens": 4154
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.365593450000233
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
              "document_id": "SA-MOMAH-EXTENSIONS",
              "max_lines": 59,
              "page": 1,
              "start_line": 241
            },
            "name": "read_document",
            "toolUseId": "tooluse_LmWu1jVriPhoxeQKyC6H5m",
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
        "inputTokens": 4154,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27940,
    "cacheReadInputTokens": 27940,
    "cacheWriteInputTokenCount": 4154,
    "cacheWriteInputTokens": 4154,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 32203
  },
  "metrics": {
    "latencyMs": 1483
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
            "document_id": "SA-MOMAH-EXTENSIONS",
            "max_lines": 59,
            "page": 1,
            "start_line": 241
          },
          "name": "read_document",
          "toolUseId": "tooluse_LmWu1jVriPhoxeQKyC6H5m",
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
          "toolUseId": "tooluse_LmWu1jVriPhoxeQKyC6H5m",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-MOMAH-EXTENSIONS",
                  "title": "إدارة المدد الإضافية",
                  "url": "https://momah.gov.sa/ar/e-services/adart-almdd-aladafyt",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-06T23:26:29.710013+00:00",
                  "sha256": "2cb5bbed891c23ccaa276007d24e17661dba8363a4c68da29b769e1068902588",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    299
                  ]
                },
                "page": 1,
                "total_lines": 299,
                "start_line": 241,
                "end_line": 299,
                "next_line": null,
                "lines": [
                  {
                    "line": 241,
                    "text": "0 ذكر"
                  },
                  {
                    "line": 242,
                    "text": "1 أنثى"
                  },
                  {
                    "line": 243,
                    "text": "لمزيد من المعلومات يمكنك مراجعة بيان المشاركة الإلكترونية <https://momah.gov.sa/ar/e-participation> و إرسال"
                  },
                  {
                    "line": 244,
                    "text": "تعليق"
                  },
                  {
                    "line": 245,
                    "text": "Please do not include personal or financial information. Your comment will be sent and recorded for the purpose of improving services on the Balady platform."
                  },
                  {
                    "line": 246,
                    "text": "تعليق"
                  },
                  {
                    "line": 247,
                    "text": "إرسال"
                  },
                  {
                    "line": 248,
                    "text": "إغلاق"
                  },
                  {
                    "line": 249,
                    "text": "البوابة الإلكترونية"
                  },
                  {
                    "line": 250,
                    "text": "الأنظمة واللوائح وما في حكمها <https://momah.gov.sa/ar/regulations>"
                  },
                  {
                    "line": 251,
                    "text": "سياسة استخدام البيانات المفتوحة <https://momah.gov.sa/ar/node/3445>"
                  },
                  {
                    "line": 252,
                    "text": "سياسة حق الحصول على المعلومة <https://momah.gov.sa/ar/node/3446>"
                  },
                  {
                    "line": 253,
                    "text": "إشعار الخصوصية <https://momah.gov.sa/ar/node/50>"
                  },
                  {
                    "line": 254,
                    "text": "اتفاقية مستوى الخدمة <https://momah.gov.sa/ar/node/3442>"
                  },
                  {
                    "line": 255,
                    "text": "سهولة الوصول <https://momah.gov.sa/ar/node/14819>"
                  },
                  {
                    "line": 256,
                    "text": "أمن المعلومات <https://momah.gov.sa/ar/node/3443>"
                  },
                  {
                    "line": 257,
                    "text": "ميثاق المستخدمين <https://momah.gov.sa/ar/customer-charter>"
                  },
                  {
                    "line": 258,
                    "text": "سياسة الاستخدام <https://momah.gov.sa/ar/node/14820>"
                  },
                  {
                    "line": 259,
                    "text": "روابط مهمة"
                  },
                  {
                    "line": 260,
                    "text": "رؤية المملكة العربية السعوديّة 2030 <https://www.vision2030.gov.sa/ar/>"
                  },
                  {
                    "line": 261,
                    "text": "هيئة الحكومة الرقمية <https://momah.gov.sa/raqmi>"
                  },
                  {
                    "line": 262,
                    "text": "المنصة الوطنية <https://www.my.gov.sa>"
                  },
                  {
                    "line": 263,
                    "text": "منصة البيانات المفتوحة <https://momah.gov.sa/opendata>"
                  },
                  {
                    "line": 264,
                    "text": "منصة المشاركة المجتمعية (تفاعل) <https://momah.gov.sa/eparticipation/platform>"
                  },
                  {
                    "line": 265,
                    "text": "منصة الخدمات المالية (اعتماد) <https://portal.etimad.sa/>"
                  },
                  {
                    "line": 266,
                    "text": "ميزانية الدولة <https://www.mof.gov.sa/budget/Pages/default.aspx>"
                  },
                  {
                    "line": 267,
                    "text": "إبلاغ عن فساد (نزاهة) <https://momah.gov.sa/ar/node/3448>"
                  },
                  {
                    "line": 268,
                    "text": "المركز السعودي للتنافسية والأعمال <https://business.sa>"
                  },
                  {
                    "line": 269,
                    "text": "الهيئة السعودية للمهندسين <https://www.saudieng.sa/English>"
                  },
                  {
                    "line": 270,
                    "text": "المساعدة والدعم"
                  },
                  {
                    "line": 271,
                    "text": "دليل فروع الوزارة / الأمانات <https://momah.gov.sa/ar/branches>"
                  },
                  {
                    "line": 272,
                    "text": "اتصل بنا <https://momah.gov.sa/ar/contact>"
                  },
                  {
                    "line": 273,
                    "text": "الأسئلة الشائعة <https://momah.gov.sa/ar/faqs>"
                  },
                  {
                    "line": 274,
                    "text": "الإبلاغ عن شبهة فساد <https://momah.gov.sa/report-corruption>"
                  },
                  {
                    "line": 275,
                    "text": "تواصل معنا"
                  },
                  {
                    "line": 276,
                    "text": "بلاغات البلدية940 <tel:940>"
                  },
                  {
                    "line": 277,
                    "text": "سكني199090 <tel:199090>"
                  },
                  {
                    "line": 278,
                    "text": "بلدي199040 <tel:199040>"
                  },
                  {
                    "line": 279,
                    "text": "تابعنا على"
                  },
                  {
                    "line": 280,
                    "text": "[image: facebook] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/facebook.svg <https://www.facebook.com/saudimomra>"
                  },
                  {
                    "line": 281,
                    "text": "[image: instagram] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/instagram.svg <https://www.instagram.com/saudimomrah/?igshid=NTc4MTIwNjQ2YQ%3D%3D>"
                  },
                  {
                    "line": 282,
                    "text": "[image: twitter] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/twitter.svg <https://x.com/Momah_SA>"
                  },
                  {
                    "line": 283,
                    "text": "<https://www.youtube.com/user/SaudiMOMRA>"
                  },
                  {
                    "line": 284,
                    "text": "[image: snapchat] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/icons/snapchat.svg <https://www.snapchat.com/add/saudihousing>"
                  },
                  {
                    "line": 285,
                    "text": "تطبيق بلدي"
                  },
                  {
                    "line": 286,
                    "text": "[image: apple store] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/apple-store.png <https://apps.apple.com/sa/app/%D8%A8%D9%84%D8%AF%D9%8A/id1522185123>"
                  },
                  {
                    "line": 287,
                    "text": "[image: google play] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/google-play.png <https://play.google.com/store/apps/details?id=momra.balady.android&hl=ar&gl=US>"
                  },
                  {
                    "line": 288,
                    "text": "خريطة الموقع <https://momah.gov.sa/sitemap>"
                  },
                  {
                    "line": 289,
                    "text": "شروط الاستخدام <https://momah.gov.sa/ar/node/14820>"
                  },
                  {
                    "line": 290,
                    "text": "جميع الحقوق محفوظة - وزارة البلديات والإسكان © 2026"
                  },
                  {
                    "line": 291,
                    "text": "تم تطويره وصيانته بواسطة وزارة البلديات والإسكان"
                  },
                  {
                    "line": 292,
                    "text": "آخر تحديث: 2026/11/06"
                  },
                  {
                    "line": 293,
                    "text": "[image: 2026 Year of Artificial Intelligence] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/AiLogo.svg"
                  },
                  {
                    "line": 294,
                    "text": "[image: وزارة البلديات والإسكان] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/logo.png <https://momah.gov.sa/ar>"
                  },
                  {
                    "line": 295,
                    "text": "[image: Vision 2030] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/roya.png <https://www.vision2030.gov.sa/ar/>"
                  },
                  {
                    "line": 296,
                    "text": "[image: W3C XHTML 1.0 Validated] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/f1.png"
                  },
                  {
                    "line": 297,
                    "text": "[image: W3C CSS Validated] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/f2.png"
                  },
                  {
                    "line": 298,
                    "text": "[image: WAI-A WCAG 1.0] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/f3.png"
                  },
                  {
                    "line": 299,
                    "text": "[image: Ehsan] https://momah.gov.sa/themes/custom/momrah-theme/assets/images/ehsan.svg <https://ehsan.sa/>"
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
  "number": 8,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 34643,
    "output_tokens": 68,
    "total_tokens": 34711,
    "provider_total_tokens": 34711,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 32094,
    "cache_write_input_tokens": 2548
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3684367459995883
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استوعبت كل المحتوى. الآن أفحص مساحة العمل ثم أحفظ الملفات."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_sUQaISp5fgFuTnNBdEd1YP",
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
        "inputTokens": 2548,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 32094,
    "cacheReadInputTokens": 32094,
    "cacheWriteInputTokenCount": 2548,
    "cacheWriteInputTokens": 2548,
    "inputTokens": 1,
    "outputTokens": 68,
    "serverToolUsage": {},
    "totalTokens": 34711
  },
  "metrics": {
    "latencyMs": 1512
  }
}
```

### Model text, verbatim

استوعبت كل المحتوى. الآن أفحص مساحة العمل ثم أحفظ الملفات.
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
        "text": "استوعبت كل المحتوى. الآن أفحص مساحة العمل ثم أحفظ الملفات."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_sUQaISp5fgFuTnNBdEd1YP",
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
          "toolUseId": "tooluse_sUQaISp5fgFuTnNBdEd1YP",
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
  "number": 9,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 34748,
    "output_tokens": 6568,
    "total_tokens": 41316,
    "provider_total_tokens": 41316,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34642,
    "cache_write_input_tokens": 105
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 54.548976754999785
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المساحة فارغة. أحفظ الآن الحزمة الكاملة بملفَي `result.json` و`review.md`."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "white-land-guide-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": {\n  \"objection\": {\n    \"existing_case_required\": true,\n    \"active_account_required\": true,\n    \"filing_deadline_days\": null,\n    \"decision_deadline_days\": null,\n    \"_sources\": {\n      \"existing_case_required\": \"SA-MOMAH-OBJECTIONS#p1:L144\",\n      \"active_account_required\": \"SA-MOMAH-OBJECTIONS#p1:L143\",\n      \"filing_deadline_days\": \"لم يرد في النص\",\n      \"decision_deadline_days\": \"لم يرد في النص\"\n    }\n  },\n  \"extension\": {\n    \"existing_case_required\": true,\n    \"active_account_required\": true,\n    \"allowed_extension_days\": null,\n    \"decision_deadline_days\": null,\n    \"_sources\": {\n      \"existing_case_required\": \"SA-MOMAH-EXTENSIONS#p1:L147\",\n      \"active_account_required\": \"SA-MOMAH-EXTENSIONS#p1:L146\",\n      \"allowed_extension_days\": \"لم يرد في النص\",\n      \"decision_deadline_days\": \"لم يرد في النص\"\n    }\n  },\n  \"contradictions\": [\n    {\n      \"item\": \"صياغة شرط الوجود المسبق\",\n      \"objection_text\": \"يلزم وجود اعتراض مقدم مسبقاً للاستفادة من إجراءات الخدمة\",\n      \"extension_text\": \"وجود طلب مدة إضافية\",\n      \"note\": \"الصياغتان متوازيتان وليستا متناقضتين، لكن بطاقة المدد الإضافية كررت الشرط مرتين (السطران 147 و149) دون تفسير للتكرار\",\n      \"sources\": [\"SA-MOMAH-OBJECTIONS#p1:L144\", \"SA-MOMAH-EXTENSIONS#p1:L147\", \"SA-MOMAH-EXTENSIONS#p1:L149\"]\n    },\n    {\n      \"item\": \"وصف تبويب الخطوات\",\n      \"objection_text\": \"الخطوة 4 تنص على اختيار الاعتراض لاستعراض حالته وتفاصيله\",\n      \"extension_text\": \"الخطوة 4 تنص على استعراض تفاصيل الطلب أو طلب تعديل المدة، بحسب الحاجة\",\n      \"note\": \"بطاقة الاعتراضات تقصر الخطوة 4 على الاستعراض فقط، بينما تتيح بطاقة المدد الإضافية فعلاً إضافياً هو طلب التعديل ضمن نفس الخطوة؛ الاتساق مع العنوان الوظيفي لكل خدمة يبدو منطقياً لكنه غير مشروح\",\n      \"sources\": [\"SA-MOMAH-OBJECTIONS#p1:L140\", \"SA-MOMAH-EXTENSIONS#p1:L143\"]\n    },\n    {\n      \"item\": \"تاريخ إصدار الخدمة\",\n      \"objection_issue_date\": \"29/04/2017\",\n      \"extension_issue_date\": \"01/05/2024\",\n      \"note\": \"الفارق سبع سنوات قد يعني اختلافاً في نضج الإجراءات وقد يفسر غياب مدد محددة في بطاقة الاعتراضات\",\n      \"sources\": [\"SA-MOMAH-OBJECTIONS#p1:L153\", \"SA-MOMAH-EXTENSIONS#p1:L157\"]\n    },\n    {\n      \"item\": \"عبارة الوقت اللازم للتنفيذ\",\n      \"objection_text\": \"فوري\",\n      \"extension_text\": \"فوراً\",\n      \"note\": \"فرق لغوي شكلي لا جوهري، لكنه يكشف غياب توحيد النصوص بين البطاقتين\",\n      \"sources\": [\"SA-MOMAH-OBJECTIONS#p1:L149\", \"SA-MOMAH-EXTENSIONS#p1:L153\"]\n    },\n    {\n      \"item\": \"الخدمات المرتبطة المذكورة\",\n      \"objection_related\": [\"إدارة الفواتير\", \"تقييم الأرض\"],\n      \"extension_related\": [\"إدارة الاعتراضات\", \"إدارة الفواتير\"],\n      \"note\": \"خدمة تقييم الأرض ترد مرتبطة بالاعتراضات فقط لا بالمدد الإضافية، وإدارة الاعتراضات ترد مرتبطة بالمدد الإضافية دون العكس\",\n      \"sources\": [\"SA-MOMAH-OBJECTIONS#p1:L179-L187\", \"SA-MOMAH-EXTENSIONS#p1:L185-L193\"]\n    }\n  ],\n  \"follow_up\": [\n    \"ما هي المدة المتاحة لتقديم الاعتراض بعد صدور قرار فرض الرسم؟ (filing_deadline_days غير مذكور في البطاقة)\",\n    \"ما هي المدة التي تلتزم فيها الجهة بإصدار قرار على الاعتراض المقدم؟ (decision_deadline_days غير مذكور)\",\n    \"كم تمتد المدة الإضافية المسموح بها لتطوير الأرض أو البناء؟ (allowed_extension_days غير مذكور)\",\n    \"هل يمكن تقديم اعتراض وطلب مدة إضافية في آنٍ واحد، أم أن أحدهما شرط للآخر؟\",\n    \"ما المقصود بـ'طلب تعديل المدة' في الخطوة 4 من بطاقة المدد الإضافية: هل هو رفع تقرير إنجاز أم تمديد المدة؟\",\n    \"ما المستندات المطلوبة لتقديم طلب مدة إضافية ابتداءً (لا للاستعراض فحسب)؟ (البطاقة تصف الاستعراض والتعديل ولا تذكر التقديم الابتدائي)\",\n    \"ما شروط الضوابط الفنية لتطوير الأراضي البيضاء المشار إليها في وصف خدمة المدد الإضافية؟\",\n    \"هل يختلف الإجراء بالنسبة للوكيل أو المفوَّض عن مالك الأرض؟ وما المستندات الإضافية المطلوبة منهم؟\",\n    \"ما المقصود تحديداً بـ'تقارير نسب الإنجاز المطلوبة' المذكورة في وصف خدمة المدد الإضافية؟\",\n    \"هل تُصدر رسوم إضافية عند تقديم طلب المدة الإضافية أو الاعتراض؟ (رسوم التقديم غير مبيَّنة في كلتا البطاقتين)\"\n  ],\n  \"unknown_inputs\": {\n    \"case_id\": null,\n    \"land\": null,\n    \"fee_decision\": null,\n    \"progress_report\": null\n  }\n}\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# دليل استعراض ملف الأراضي البيضاء\\n## إدارة الاعتراضات وإدارة المدد الإضافية\\n\\n> **المصدر**: وزارة البلديات والإسكان — بطاقتا الخدمتين  \\n> **التقاط**: 2026-11-06 (UTC) — التاريخ لا يُعبّر عن تاريخ سريان  \\n> **مراجعة بشرية معلّقة**: الاستخراج لم يستكمل مراجعة مستقلة\\n\\n---\\n\\n## 1. الجمهور المستهدف\\n\\nكلتا الخدمتين موجَّهتان لـ: **ملاك الأراضي ووكلاؤهم والمفوَّضون عنهم**  \\n[SA-MOMAH-OBJECTIONS#p1:L147] [SA-MOMAH-EXTENSIONS#p1:L151]\\n\\n---\\n\\n## 2. خدمة إدارة الاعتراضات\\n\\n### 2.1 وصف الخدمة (نص حرفي)\\n> \\\"تتيح الخدمة تقديم اعتراض على قرار فرض الرسم ومتابعة الاعتراض المقدم ورفع الوثائق الداعمة.\\\"\\n\\n[SA-MOMAH-OBJECTIONS#p1:L122]\\n\\n### 2.2 الشروط الأساسية\\n| الشرط | مثبَت؟ | المرجع |\\n|-------|--------|--------|\\n| حساب نشط على منصة الأراضي البيضاء | ✅ نعم | [SA-MOMAH-OBJECTIONS#p1:L143] |\\n| وجود اعتراض مقدم مسبقاً | ✅ نعم | [SA-MOMAH-OBJECTIONS#p1:L144] |\\n| مستندات خاصة للتقديم | ❌ لا يوجد | [SA-MOMAH-OBJECTIONS#p1:L145] |\\n| اشتراطات أو غرامات | ❌ لا يوجد | [SA-MOMAH-OBJECTIONS#p1:L142] |\\n\\n### 2.3 خطوات استعراض الملف القائم\\nهذه الخطوات الأربع هي ما تصفه البطاقة صراحةً:\\n\\n1. تسجيل الدخول عبر **النفاذ الوطني الموحد** [SA-MOMAH-OBJECTIONS#p1:L137]\\n2. اختيار خدمة **إدارة الاعتراضات** من قائمة الخدمات [SA-MOMAH-OBJECTIONS#p1:L138]\\n3. عرض قائمة الاعتراضات وتصفية النتائج باستخدام معايير البحث [SA-MOMAH-OBJECTIONS#p1:L139]\\n4. اختيار الاعتراض المطلوب **لاستعراض حالته وتفاصيله** [SA-MOMAH-OBJECTIONS#p1:L140]\\n\\n> ⚠️ **تنبيه**: الخطوات أعلاه تصف الاستعراض فقط. تقديم اعتراض جديد أو رفع وثائق داعمة إجراءان يذكرهما وصف الخدمة [SA-MOMAH-OBJECTIONS#p1:L122] لكن البطاقة لا تُفصّل خطواتهما. لا يجوز استنتاج خطوات التقديم من هذه البطاقة.\\n\\n### 2.4 تبويبات الخدمة المُعلَنة\\nالبطاقة تذكر ثلاثة تبويبات داخل المنصة دون تفصيل إجراءاتها:\\n- **الاعتراضات** [SA-MOMAH-OBJECTIONS#p1:L117]\\n- **اعتراض على الرسوم** [SA-MOMAH-OBJECTIONS#p1:L118]\\n- **حالة الاعتراض** [SA-MOMAH-OBJECTIONS#p1:L119]\\n- **قرار الرسوم** [SA-MOMAH-OBJECTIONS#p1:L120] / **رسوم الأراضي البيضاء** [SA-MOMAH-OBJECTIONS#p1:L121]\\n\\n### 2.5 القيود الزمنية\\n- **زمن الاستجابة**: فوري [SA-MOMAH-OBJECTIONS#p1:L170]\\n- **مهلة تقديم الاعتراض**: **غير مذكورة** في البطاقة\\n- **مهلة إصدار القرار**: **غير مذكورة** في البطاقة\\n\\n### 2.6 قناة التقديم وساعات العمل\\n- القناة: **منصة الأراضي البيضاء - ويب** [SA-MOMAH-OBJECTIONS#p1:L151]\\n- رابط الخدمة: `https://idlelands-services.momah.gov.sa/Home/index` [SA-MOMAH-OBJECTIONS#p1:L116]\\n- خدمة العملاء: **8:00 ص – 10:00 م على مدار الأسبوع** [SA-MOMAH-OBJECTIONS#p1:L166]\\n- الخدمة الذاتية: **24 ساعة** [SA-MOMAH-OBJECTIONS#p1:L168]\\n- الهاتف: 920022440 | البريد: lands@momah.gov.sa [SA-MOMAH-OBJECTIONS#p1:L162-L164]\\n- تاريخ إصدار الخدمة: **29/04/2017** [SA-MOMAH-OBJECTIONS#p1:L153]\\n\\n---\\n\\n## 3. خدمة إدارة المدد الإضافية\\n\\n### 3.1 وصف الخدمة (نص حرفي)\\n> \\\"تتيح الخدمة تقديم طلب مدة إضافية لتطوير الأرض أو بنائها وفقاً للضوابط الفنية لتطوير الأراضي البيضاء ومتابعة طلبات المدد الإضافية المقدمة وتقارير نسب الإنجاز المطلوبة.\\\"\\n\\n[SA-MOMAH-EXTENSIONS#p1:L123]\\n\\n### 3.2 الشروط الأساسية\\n| الشرط | مثبَت؟ | المرجع |\\n|-------|--------|--------|\\n| حساب نشط على منصة الأراضي البيضاء | ✅ نعم | [SA-MOMAH-EXTENSIONS#p1:L146] |\\n| وجود طلب مدة إضافية | ✅ نعم | [SA-MOMAH-EXTENSIONS#p1:L147] |\\n| اشتراطات أو غرامات | ❌ لا يوجد | [SA-MOMAH-EXTENSIONS#p1:L145] |\\n\\n### 3.3 خطوات استعراض الملف القائم\\nهذه الخطوات الأربع هي ما تصفه البطاقة صراحةً:\\n\\n1. تسجيل الدخول عبر **النفاذ الوطني الموحد** [SA-MOMAH-EXTENSIONS#p1:L140]\\n2. اختيار خدمة **إدارة المدد الإضافية** من قائمة الخدمات [SA-MOMAH-EXTENSIONS#p1:L141]\\n3. استعراض قائمة طلبات المدد الإضافية وحالة كل طلب [SA-MOMAH-EXTENSIONS#p1:L142]\\n4. استعراض تفاصيل الطلب أو **طلب تعديل المدة**، بحسب الحاجة [SA-MOMAH-EXTENSIONS#p1:L143]\\n\\n> ⚠️ **تنبيه**: الخطوة 4 في هذه الخدمة تتضمن فعلاً إضافياً هو طلب تعديل المدة، وهو ما لا يقابله شيء في بطاقة الاعتراضات. المفهوم \\\"بحسب الحاجة\\\" غير مُفصَّل في البطاقة.\\n\\n### 3.4 تبويبات الخدمة المُعلَنة\\n- **الأراضي البيضاء** [SA-MOMAH-EXTENSIONS#p1:L117]\\n- **مدة إضافية** [SA-MOMAH-EXTENSIONS#p1:L118]\\n- **تعديل المدة الإضافية** [SA-MOMAH-EXTENSIONS#p1:L119]\\n- **طلب مدة إضافية** [SA-MOMAH-EXTENSIONS#p1:L120]\\n- **رسوم الأراضي البيضاء** [SA-MOMAH-EXTENSIONS#p1:L121]\\n- **متابعة الطلبات** [SA-MOMAH-EXTENSIONS#p1:L122]\\n\\n### 3.5 القيود الزمنية\\n- **زمن الاستجابة**: فوري [SA-MOMAH-EXTENSIONS#p1:L176]\\n- **عدد أيام المدة الإضافية المتاحة**: **غير مذكور** في البطاقة\\n- **مهلة إصدار القرار على الطلب**: **غير مذكورة** في البطاقة\\n\\n### 3.6 قناة التقديم وساعات العمل\\n- القناة: **منصة الأراضي البيضاء - ويب** [SA-MOMAH-EXTENSIONS#p1:L155]\\n- رابط الخدمة: `https://idlelands-services.momah.gov.sa/TimeLimitRequest/Index` [SA-MOMAH-EXTENSIONS#p1:L116]\\n- خدمة العملاء: **8:00 ص – 10:00 م على مدار الأسبوع** [SA-MOMAH-EXTENSIONS#p1:L172]\\n- الخدمة الذاتية: **24/7 على مدار الساعة** [SA-MOMAH-EXTENSIONS#p1:L174]\\n- الهاتف: 920022440 | البريد: lands@momah.gov.sa [SA-MOMAH-EXTENSIONS#p1:L168-L170]\\n- تاريخ إصدار الخدمة: **01/05/2024** [SA-MOMAH-EXTENSIONS#p1:L157]\\n\\n---\\n\\n## 4. مقارنة الخطوات بين الخدمتين\\n\\n| الخطوة | إدارة الاعتراضات | إدارة المدد الإضافية |\\n|--------|------------------|----------------------|\\n| 1 | تسجيل الدخول (نفاذ وطني) | تسجيل الدخول (نفاذ وطني) |\\n| 2 | اختيار الخدمة من القائمة | اختيار الخدمة من القائمة |\\n| 3 | عرض القائمة وتصفيتها | استعراض القائمة وحالة كل طلب |\\n| 4 | استعراض الحالة والتفاصيل فقط | استعراض التفاصيل **أو** طلب تعديل المدة |\\n\\nالمصادر: [SA-MOMAH-OBJECTIONS#p1:L137-L140] [SA-MOMAH-EXTENSIONS#p1:L140-L143]\\n\\n> **ملاحظة التمييز**: خطوات الاستعراض (1–3) متطابقة بنيوياً. الفارق في الخطوة 4: بطاقة الاعتراضات تحصره في القراءة، بينما تتيح بطاقة المدد الإضافية إجراءً تعديلياً. كلتا البطاقتين لا تفصّلان خطوات التقديم الابتدائي أو خطوات إصدار القرار من جانب الجهة.\\n\\n---\\n\\n## 5. ما ثبت وما لم يثبت\\n\\n### ثابت بنص صريح\\n- الحاجة إلى حساب نشط على المنصة في كلتيهما\\n- الحاجة إلى ملف مسبق (اعتراض أو طلب مدة) قبل الاستعراض\\n- غياب الاشتراطات والغرامات في كلتيهما\\n- غياب رسوم التقديم المحددة (الإحالة إلى حاسبة رسوم)\\n- أن الجمهور المستهدف هو الملاك ووكلاؤهم والمفوَّضون\\n- زمن الاستجابة فوري لكلتيهما\\n\\n### غير ثابت (يستلزم مصدراً آخر)\\n- مهل التقديم والبت بالأعداد\\n- عدد أيام المدة الإضافية المسموح بها\\n- إجراءات التقديم الابتدائي للاعتراض أو طلب المدة\\n- إجراءات إصدار القرار من جانب الجهة\\n- شروط الضوابط الفنية لتطوير الأراضي البيضاء\\n- آلية تقارير نسب الإنجاز\\n\\n---\\n\\n## 6. خدمات ذات صلة مُعلَنة في البطاقتين\\n- **إدارة الفواتير**: مرتبطة بكلتيهما [SA-MOMAH-OBJECTIONS#p1:L179-L182] [SA-MOMAH-EXTENSIONS#p1:L190-L193]\\n- **تقييم الأرض**: مرتبطة بالاعتراضات فقط [SA-MOMAH-OBJECTIONS#p1:L184-L187]\\n- **إدارة الاعتراضات**: مذكورة كخدمة ذات صلة بالمدد الإضافية [SA-MOMAH-EXTENSIONS#p1:L185-L188]\\n\\n---\\n\\n*آخر تحديث للبطاقتين: 08/10/2026* — [SA-MOMAH-OBJECTIONS#p1:L211] [SA-MOMAH-EXTENSIONS#p1:L217]\\n\"\n  }\n]\n",
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_y9hckw273kOgCVfyFZcRXt",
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
        "inputTokens": 105,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34642,
    "cacheReadInputTokens": 34642,
    "cacheWriteInputTokenCount": 105,
    "cacheWriteInputTokens": 105,
    "inputTokens": 1,
    "outputTokens": 6568,
    "serverToolUsage": {},
    "totalTokens": 41316
  },
  "metrics": {
    "latencyMs": 53687
  }
}
```

### Model text, verbatim

المساحة فارغة. أحفظ الآن الحزمة الكاملة بملفَي `result.json` و`review.md`.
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
        "text": "المساحة فارغة. أحفظ الآن الحزمة الكاملة بملفَي `result.json` و`review.md`."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "white-land-guide-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"result.json\",\n    \"content\": {\n  \"objection\": {\n    \"existing_case_required\": true,\n    \"active_account_required\": true,\n    \"filing_deadline_days\": null,\n    \"decision_deadline_days\": null,\n    \"_sources\": {\n      \"existing_case_required\": \"SA-MOMAH-OBJECTIONS#p1:L144\",\n      \"active_account_required\": \"SA-MOMAH-OBJECTIONS#p1:L143\",\n      \"filing_deadline_days\": \"لم يرد في النص\",\n      \"decision_deadline_days\": \"لم يرد في النص\"\n    }\n  },\n  \"extension\": {\n    \"existing_case_required\": true,\n    \"active_account_required\": true,\n    \"allowed_extension_days\": null,\n    \"decision_deadline_days\": null,\n    \"_sources\": {\n      \"existing_case_required\": \"SA-MOMAH-EXTENSIONS#p1:L147\",\n      \"active_account_required\": \"SA-MOMAH-EXTENSIONS#p1:L146\",\n      \"allowed_extension_days\": \"لم يرد في النص\",\n      \"decision_deadline_days\": \"لم يرد في النص\"\n    }\n  },\n  \"contradictions\": [\n    {\n      \"item\": \"صياغة شرط الوجود المسبق\",\n      \"objection_text\": \"يلزم وجود اعتراض مقدم مسبقاً للاستفادة من إجراءات الخدمة\",\n      \"extension_text\": \"وجود طلب مدة إضافية\",\n      \"note\": \"الصياغتان متوازيتان وليستا متناقضتين، لكن بطاقة المدد الإضافية كررت الشرط مرتين (السطران 147 و149) دون تفسير للتكرار\",\n      \"sources\": [\"SA-MOMAH-OBJECTIONS#p1:L144\", \"SA-MOMAH-EXTENSIONS#p1:L147\", \"SA-MOMAH-EXTENSIONS#p1:L149\"]\n    },\n    {\n      \"item\": \"وصف تبويب الخطوات\",\n      \"objection_text\": \"الخطوة 4 تنص على اختيار الاعتراض لاستعراض حالته وتفاصيله\",\n      \"extension_text\": \"الخطوة 4 تنص على استعراض تفاصيل الطلب أو طلب تعديل المدة، بحسب الحاجة\",\n      \"note\": \"بطاقة الاعتراضات تقصر الخطوة 4 على الاستعراض فقط، بينما تتيح بطاقة المدد الإضافية فعلاً إضافياً هو طلب التعديل ضمن نفس الخطوة؛ الاتساق مع العنوان الوظيفي لكل خدمة يبدو منطقياً لكنه غير مشروح\",\n      \"sources\": [\"SA-MOMAH-OBJECTIONS#p1:L140\", \"SA-MOMAH-EXTENSIONS#p1:L143\"]\n    },\n    {\n      \"item\": \"تاريخ إصدار الخدمة\",\n      \"objection_issue_date\": \"29/04/2017\",\n      \"extension_issue_date\": \"01/05/2024\",\n      \"note\": \"الفارق سبع سنوات قد يعني اختلافاً في نضج الإجراءات وقد يفسر غياب مدد محددة في بطاقة الاعتراضات\",\n      \"sources\": [\"SA-MOMAH-OBJECTIONS#p1:L153\", \"SA-MOMAH-EXTENSIONS#p1:L157\"]\n    },\n    {\n      \"item\": \"عبارة الوقت اللازم للتنفيذ\",\n      \"objection_text\": \"فوري\",\n      \"extension_text\": \"فوراً\",\n      \"note\": \"فرق لغوي شكلي لا جوهري، لكنه يكشف غياب توحيد النصوص بين البطاقتين\",\n      \"sources\": [\"SA-MOMAH-OBJECTIONS#p1:L149\", \"SA-MOMAH-EXTENSIONS#p1:L153\"]\n    },\n    {\n      \"item\": \"الخدمات المرتبطة المذكورة\",\n      \"objection_related\": [\"إدارة الفواتير\", \"تقييم الأرض\"],\n      \"extension_related\": [\"إدارة الاعتراضات\", \"إدارة الفواتير\"],\n      \"note\": \"خدمة تقييم الأرض ترد مرتبطة بالاعتراضات فقط لا بالمدد الإضافية، وإدارة الاعتراضات ترد مرتبطة بالمدد الإضافية دون العكس\",\n      \"sources\": [\"SA-MOMAH-OBJECTIONS#p1:L179-L187\", \"SA-MOMAH-EXTENSIONS#p1:L185-L193\"]\n    }\n  ],\n  \"follow_up\": [\n    \"ما هي المدة المتاحة لتقديم الاعتراض بعد صدور قرار فرض الرسم؟ (filing_deadline_days غير مذكور في البطاقة)\",\n    \"ما هي المدة التي تلتزم فيها الجهة بإصدار قرار على الاعتراض المقدم؟ (decision_deadline_days غير مذكور)\",\n    \"كم تمتد المدة الإضافية المسموح بها لتطوير الأرض أو البناء؟ (allowed_extension_days غير مذكور)\",\n    \"هل يمكن تقديم اعتراض وطلب مدة إضافية في آنٍ واحد، أم أن أحدهما شرط للآخر؟\",\n    \"ما المقصود بـ'طلب تعديل المدة' في الخطوة 4 من بطاقة المدد الإضافية: هل هو رفع تقرير إنجاز أم تمديد المدة؟\",\n    \"ما المستندات المطلوبة لتقديم طلب مدة إضافية ابتداءً (لا للاستعراض فحسب)؟ (البطاقة تصف الاستعراض والتعديل ولا تذكر التقديم الابتدائي)\",\n    \"ما شروط الضوابط الفنية لتطوير الأراضي البيضاء المشار إليها في وصف خدمة المدد الإضافية؟\",\n    \"هل يختلف الإجراء بالنسبة للوكيل أو المفوَّض عن مالك الأرض؟ وما المستندات الإضافية المطلوبة منهم؟\",\n    \"ما المقصود تحديداً بـ'تقارير نسب الإنجاز المطلوبة' المذكورة في وصف خدمة المدد الإضافية؟\",\n    \"هل تُصدر رسوم إضافية عند تقديم طلب المدة الإضافية أو الاعتراض؟ (رسوم التقديم غير مبيَّنة في كلتا البطاقتين)\"\n  ],\n  \"unknown_inputs\": {\n    \"case_id\": null,\n    \"land\": null,\n    \"fee_decision\": null,\n    \"progress_report\": null\n  }\n}\n\"\n  },\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# دليل استعراض ملف الأراضي البيضاء\\n## إدارة الاعتراضات وإدارة المدد الإضافية\\n\\n> **المصدر**: وزارة البلديات والإسكان — بطاقتا الخدمتين  \\n> **التقاط**: 2026-11-06 (UTC) — التاريخ لا يُعبّر عن تاريخ سريان  \\n> **مراجعة بشرية معلّقة**: الاستخراج لم يستكمل مراجعة مستقلة\\n\\n---\\n\\n## 1. الجمهور المستهدف\\n\\nكلتا الخدمتين موجَّهتان لـ: **ملاك الأراضي ووكلاؤهم والمفوَّضون عنهم**  \\n[SA-MOMAH-OBJECTIONS#p1:L147] [SA-MOMAH-EXTENSIONS#p1:L151]\\n\\n---\\n\\n## 2. خدمة إدارة الاعتراضات\\n\\n### 2.1 وصف الخدمة (نص حرفي)\\n> \\\"تتيح الخدمة تقديم اعتراض على قرار فرض الرسم ومتابعة الاعتراض المقدم ورفع الوثائق الداعمة.\\\"\\n\\n[SA-MOMAH-OBJECTIONS#p1:L122]\\n\\n### 2.2 الشروط الأساسية\\n| الشرط | مثبَت؟ | المرجع |\\n|-------|--------|--------|\\n| حساب نشط على منصة الأراضي البيضاء | ✅ نعم | [SA-MOMAH-OBJECTIONS#p1:L143] |\\n| وجود اعتراض مقدم مسبقاً | ✅ نعم | [SA-MOMAH-OBJECTIONS#p1:L144] |\\n| مستندات خاصة للتقديم | ❌ لا يوجد | [SA-MOMAH-OBJECTIONS#p1:L145] |\\n| اشتراطات أو غرامات | ❌ لا يوجد | [SA-MOMAH-OBJECTIONS#p1:L142] |\\n\\n### 2.3 خطوات استعراض الملف القائم\\nهذه الخطوات الأربع هي ما تصفه البطاقة صراحةً:\\n\\n1. تسجيل الدخول عبر **النفاذ الوطني الموحد** [SA-MOMAH-OBJECTIONS#p1:L137]\\n2. اختيار خدمة **إدارة الاعتراضات** من قائمة الخدمات [SA-MOMAH-OBJECTIONS#p1:L138]\\n3. عرض قائمة الاعتراضات وتصفية النتائج باستخدام معايير البحث [SA-MOMAH-OBJECTIONS#p1:L139]\\n4. اختيار الاعتراض المطلوب **لاستعراض حالته وتفاصيله** [SA-MOMAH-OBJECTIONS#p1:L140]\\n\\n> ⚠️ **تنبيه**: الخطوات أعلاه تصف الاستعراض فقط. تقديم اعتراض جديد أو رفع وثائق داعمة إجراءان يذكرهما وصف الخدمة [SA-MOMAH-OBJECTIONS#p1:L122] لكن البطاقة لا تُفصّل خطواتهما. لا يجوز استنتاج خطوات التقديم من هذه البطاقة.\\n\\n### 2.4 تبويبات الخدمة المُعلَنة\\nالبطاقة تذكر ثلاثة تبويبات داخل المنصة دون تفصيل إجراءاتها:\\n- **الاعتراضات** [SA-MOMAH-OBJECTIONS#p1:L117]\\n- **اعتراض على الرسوم** [SA-MOMAH-OBJECTIONS#p1:L118]\\n- **حالة الاعتراض** [SA-MOMAH-OBJECTIONS#p1:L119]\\n- **قرار الرسوم** [SA-MOMAH-OBJECTIONS#p1:L120] / **رسوم الأراضي البيضاء** [SA-MOMAH-OBJECTIONS#p1:L121]\\n\\n### 2.5 القيود الزمنية\\n- **زمن الاستجابة**: فوري [SA-MOMAH-OBJECTIONS#p1:L170]\\n- **مهلة تقديم الاعتراض**: **غير مذكورة** في البطاقة\\n- **مهلة إصدار القرار**: **غير مذكورة** في البطاقة\\n\\n### 2.6 قناة التقديم وساعات العمل\\n- القناة: **منصة الأراضي البيضاء - ويب** [SA-MOMAH-OBJECTIONS#p1:L151]\\n- رابط الخدمة: `https://idlelands-services.momah.gov.sa/Home/index` [SA-MOMAH-OBJECTIONS#p1:L116]\\n- خدمة العملاء: **8:00 ص – 10:00 م على مدار الأسبوع** [SA-MOMAH-OBJECTIONS#p1:L166]\\n- الخدمة الذاتية: **24 ساعة** [SA-MOMAH-OBJECTIONS#p1:L168]\\n- الهاتف: 920022440 | البريد: lands@momah.gov.sa [SA-MOMAH-OBJECTIONS#p1:L162-L164]\\n- تاريخ إصدار الخدمة: **29/04/2017** [SA-MOMAH-OBJECTIONS#p1:L153]\\n\\n---\\n\\n## 3. خدمة إدارة المدد الإضافية\\n\\n### 3.1 وصف الخدمة (نص حرفي)\\n> \\\"تتيح الخدمة تقديم طلب مدة إضافية لتطوير الأرض أو بنائها وفقاً للضوابط الفنية لتطوير الأراضي البيضاء ومتابعة طلبات المدد الإضافية المقدمة وتقارير نسب الإنجاز المطلوبة.\\\"\\n\\n[SA-MOMAH-EXTENSIONS#p1:L123]\\n\\n### 3.2 الشروط الأساسية\\n| الشرط | مثبَت؟ | المرجع |\\n|-------|--------|--------|\\n| حساب نشط على منصة الأراضي البيضاء | ✅ نعم | [SA-MOMAH-EXTENSIONS#p1:L146] |\\n| وجود طلب مدة إضافية | ✅ نعم | [SA-MOMAH-EXTENSIONS#p1:L147] |\\n| اشتراطات أو غرامات | ❌ لا يوجد | [SA-MOMAH-EXTENSIONS#p1:L145] |\\n\\n### 3.3 خطوات استعراض الملف القائم\\nهذه الخطوات الأربع هي ما تصفه البطاقة صراحةً:\\n\\n1. تسجيل الدخول عبر **النفاذ الوطني الموحد** [SA-MOMAH-EXTENSIONS#p1:L140]\\n2. اختيار خدمة **إدارة المدد الإضافية** من قائمة الخدمات [SA-MOMAH-EXTENSIONS#p1:L141]\\n3. استعراض قائمة طلبات المدد الإضافية وحالة كل طلب [SA-MOMAH-EXTENSIONS#p1:L142]\\n4. استعراض تفاصيل الطلب أو **طلب تعديل المدة**، بحسب الحاجة [SA-MOMAH-EXTENSIONS#p1:L143]\\n\\n> ⚠️ **تنبيه**: الخطوة 4 في هذه الخدمة تتضمن فعلاً إضافياً هو طلب تعديل المدة، وهو ما لا يقابله شيء في بطاقة الاعتراضات. المفهوم \\\"بحسب الحاجة\\\" غير مُفصَّل في البطاقة.\\n\\n### 3.4 تبويبات الخدمة المُعلَنة\\n- **الأراضي البيضاء** [SA-MOMAH-EXTENSIONS#p1:L117]\\n- **مدة إضافية** [SA-MOMAH-EXTENSIONS#p1:L118]\\n- **تعديل المدة الإضافية** [SA-MOMAH-EXTENSIONS#p1:L119]\\n- **طلب مدة إضافية** [SA-MOMAH-EXTENSIONS#p1:L120]\\n- **رسوم الأراضي البيضاء** [SA-MOMAH-EXTENSIONS#p1:L121]\\n- **متابعة الطلبات** [SA-MOMAH-EXTENSIONS#p1:L122]\\n\\n### 3.5 القيود الزمنية\\n- **زمن الاستجابة**: فوري [SA-MOMAH-EXTENSIONS#p1:L176]\\n- **عدد أيام المدة الإضافية المتاحة**: **غير مذكور** في البطاقة\\n- **مهلة إصدار القرار على الطلب**: **غير مذكورة** في البطاقة\\n\\n### 3.6 قناة التقديم وساعات العمل\\n- القناة: **منصة الأراضي البيضاء - ويب** [SA-MOMAH-EXTENSIONS#p1:L155]\\n- رابط الخدمة: `https://idlelands-services.momah.gov.sa/TimeLimitRequest/Index` [SA-MOMAH-EXTENSIONS#p1:L116]\\n- خدمة العملاء: **8:00 ص – 10:00 م على مدار الأسبوع** [SA-MOMAH-EXTENSIONS#p1:L172]\\n- الخدمة الذاتية: **24/7 على مدار الساعة** [SA-MOMAH-EXTENSIONS#p1:L174]\\n- الهاتف: 920022440 | البريد: lands@momah.gov.sa [SA-MOMAH-EXTENSIONS#p1:L168-L170]\\n- تاريخ إصدار الخدمة: **01/05/2024** [SA-MOMAH-EXTENSIONS#p1:L157]\\n\\n---\\n\\n## 4. مقارنة الخطوات بين الخدمتين\\n\\n| الخطوة | إدارة الاعتراضات | إدارة المدد الإضافية |\\n|--------|------------------|----------------------|\\n| 1 | تسجيل الدخول (نفاذ وطني) | تسجيل الدخول (نفاذ وطني) |\\n| 2 | اختيار الخدمة من القائمة | اختيار الخدمة من القائمة |\\n| 3 | عرض القائمة وتصفيتها | استعراض القائمة وحالة كل طلب |\\n| 4 | استعراض الحالة والتفاصيل فقط | استعراض التفاصيل **أو** طلب تعديل المدة |\\n\\nالمصادر: [SA-MOMAH-OBJECTIONS#p1:L137-L140] [SA-MOMAH-EXTENSIONS#p1:L140-L143]\\n\\n> **ملاحظة التمييز**: خطوات الاستعراض (1–3) متطابقة بنيوياً. الفارق في الخطوة 4: بطاقة الاعتراضات تحصره في القراءة، بينما تتيح بطاقة المدد الإضافية إجراءً تعديلياً. كلتا البطاقتين لا تفصّلان خطوات التقديم الابتدائي أو خطوات إصدار القرار من جانب الجهة.\\n\\n---\\n\\n## 5. ما ثبت وما لم يثبت\\n\\n### ثابت بنص صريح\\n- الحاجة إلى حساب نشط على المنصة في كلتيهما\\n- الحاجة إلى ملف مسبق (اعتراض أو طلب مدة) قبل الاستعراض\\n- غياب الاشتراطات والغرامات في كلتيهما\\n- غياب رسوم التقديم المحددة (الإحالة إلى حاسبة رسوم)\\n- أن الجمهور المستهدف هو الملاك ووكلاؤهم والمفوَّضون\\n- زمن الاستجابة فوري لكلتيهما\\n\\n### غير ثابت (يستلزم مصدراً آخر)\\n- مهل التقديم والبت بالأعداد\\n- عدد أيام المدة الإضافية المسموح بها\\n- إجراءات التقديم الابتدائي للاعتراض أو طلب المدة\\n- إجراءات إصدار القرار من جانب الجهة\\n- شروط الضوابط الفنية لتطوير الأراضي البيضاء\\n- آلية تقارير نسب الإنجاز\\n\\n---\\n\\n## 6. خدمات ذات صلة مُعلَنة في البطاقتين\\n- **إدارة الفواتير**: مرتبطة بكلتيهما [SA-MOMAH-OBJECTIONS#p1:L179-L182] [SA-MOMAH-EXTENSIONS#p1:L190-L193]\\n- **تقييم الأرض**: مرتبطة بالاعتراضات فقط [SA-MOMAH-OBJECTIONS#p1:L184-L187]\\n- **إدارة الاعتراضات**: مذكورة كخدمة ذات صلة بالمدد الإضافية [SA-MOMAH-EXTENSIONS#p1:L185-L188]\\n\\n---\\n\\n*آخر تحديث للبطاقتين: 08/10/2026* — [SA-MOMAH-OBJECTIONS#p1:L211] [SA-MOMAH-EXTENSIONS#p1:L217]\\n\"\n  }\n]\n",
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_y9hckw273kOgCVfyFZcRXt",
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
          "toolUseId": "tooluse_y9hckw273kOgCVfyFZcRXt",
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
    "input_tokens": 41413,
    "output_tokens": 6430,
    "total_tokens": 47843,
    "provider_total_tokens": 47843,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 34747,
    "cache_write_input_tokens": 6665
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 48.08820135299993
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن محتوى result.json يحتوي على علامة اقتباس في نهايته تسبب مشكلة. سأعيد الصياغة بمحتوى JSON نظيف."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "white-land-guide-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"objection\": {\n    \"existing_case_required\": true,\n    \"active_account_required\": true,\n    \"filing_deadline_days\": null,\n    \"decision_deadline_days\": null,\n    \"_sources\": {\n      \"existing_case_required\": \"SA-MOMAH-OBJECTIONS#p1:L144\",\n      \"active_account_required\": \"SA-MOMAH-OBJECTIONS#p1:L143\",\n      \"filing_deadline_days\": \"not_in_source\",\n      \"decision_deadline_days\": \"not_in_source\"\n    }\n  },\n  \"extension\": {\n    \"existing_case_required\": true,\n    \"active_account_required\": true,\n    \"allowed_extension_days\": null,\n    \"decision_deadline_days\": null,\n    \"_sources\": {\n      \"existing_case_required\": \"SA-MOMAH-EXTENSIONS#p1:L147\",\n      \"active_account_required\": \"SA-MOMAH-EXTENSIONS#p1:L146\",\n      \"allowed_extension_days\": \"not_in_source\",\n      \"decision_deadline_days\": \"not_in_source\"\n    }\n  },\n  \"contradictions\": [\n    {\n      \"item\": \"صياغة شرط الوجود المسبق\",\n      \"objection_text\": \"يلزم وجود اعتراض مقدم مسبقاً للاستفادة من إجراءات الخدمة\",\n      \"extension_text\": \"وجود طلب مدة إضافية\",\n      \"note\": \"الصياغتان متوازيتان لا متناقضتان، لكن بطاقة المدد الإضافية كررت الشرط مرتين في السطرين 147 و149 دون تفسير\",\n      \"sources\": [\"SA-MOMAH-OBJECTIONS#p1:L144\", \"SA-MOMAH-EXTENSIONS#p1:L147\", \"SA-MOMAH-EXTENSIONS#p1:L149\"]\n    },\n    {\n      \"item\": \"نطاق الخطوة الرابعة\",\n      \"objection_text\": \"اختيار الاعتراض المطلوب لاستعراض حالته وتفاصيله\",\n      \"extension_text\": \"استعراض تفاصيل الطلب أو طلب تعديل المدة، بحسب الحاجة\",\n      \"note\": \"بطاقة الاعتراضات تحصر الخطوة 4 في الاستعراض فقط، بينما تتيح بطاقة المدد الإضافية فعلاً تعديلياً إضافياً ضمن نفس الخطوة\",\n      \"sources\": [\"SA-MOMAH-OBJECTIONS#p1:L140\", \"SA-MOMAH-EXTENSIONS#p1:L143\"]\n    },\n    {\n      \"item\": \"تاريخ إصدار الخدمة\",\n      \"objection_issue_date\": \"29/04/2017\",\n      \"extension_issue_date\": \"01/05/2024\",\n      \"note\": \"فارق سبع سنوات قد يفسر غياب مدد محددة في بطاقة الاعتراضات الأقدم\",\n      \"sources\": [\"SA-MOMAH-OBJECTIONS#p1:L153\", \"SA-MOMAH-EXTENSIONS#p1:L157\"]\n    },\n    {\n      \"item\": \"صيغة وقت التنفيذ\",\n      \"objection_text\": \"فوري\",\n      \"extension_text\": \"فوراً\",\n      \"note\": \"فرق لغوي شكلي يكشف غياب توحيد نصوص البطاقتين\",\n      \"sources\": [\"SA-MOMAH-OBJECTIONS#p1:L149\", \"SA-MOMAH-EXTENSIONS#p1:L153\"]\n    },\n    {\n      \"item\": \"الخدمات ذات الصلة المُعلَنة\",\n      \"objection_related\": [\"إدارة الفواتير\", \"تقييم الأرض\"],\n      \"extension_related\": [\"إدارة الاعتراضات\", \"إدارة الفواتير\"],\n      \"note\": \"تقييم الأرض مرتبطة بالاعتراضات فقط، وإدارة الاعتراضات مرتبطة بالمدد الإضافية دون العكس\",\n      \"sources\": [\"SA-MOMAH-OBJECTIONS#p1:L179-L187\", \"SA-MOMAH-EXTENSIONS#p1:L185-L193\"]\n    }\n  ],\n  \"follow_up\": [\n    \"ما المدة المتاحة لتقديم الاعتراض بعد صدور قرار فرض الرسم؟ (filing_deadline_days غير مذكور)\",\n    \"ما المدة التي تلتزم فيها الجهة بإصدار قرار على الاعتراض؟ (decision_deadline_days غير مذكور)\",\n    \"كم تمتد المدة الإضافية المسموح بها لتطوير الأرض أو بنائها؟ (allowed_extension_days غير مذكور)\",\n    \"هل يمكن تقديم اعتراض وطلب مدة إضافية معاً أم أن أحدهما شرط للآخر؟\",\n    \"ما المقصود بطلب تعديل المدة في الخطوة 4: رفع تقرير إنجاز أم تمديد المدة؟\",\n    \"ما المستندات المطلوبة لتقديم طلب مدة إضافية ابتداءً لا للاستعراض فحسب؟\",\n    \"ما الضوابط الفنية لتطوير الأراضي البيضاء المشار إليها في الوصف؟\",\n    \"هل يختلف الإجراء للوكيل أو المفوَّض عن المالك وما المستندات الإضافية؟\",\n    \"ما المقصود بتقارير نسب الإنجاز المطلوبة المذكورة في وصف خدمة المدد الإضافية؟\",\n    \"هل ثمة رسوم عند تقديم طلب مدة إضافية أو اعتراض؟ (غير مبيَّن في البطاقتين)\"\n  ],\n  \"unknown_inputs\": {\n    \"case_id\": null,\n    \"land\": null,\n    \"fee_decision\": null,\n    \"progress_report\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# دليل استعراض ملف الأراضي البيضاء\n## إدارة الاعتراضات وإدارة المدد الإضافية\n\n> **المصدر**: وزارة البلديات والإسكان — بطاقتا الخدمتين  \n> **التقاط**: 2026-11-06 UTC — التاريخ لا يعبّر عن تاريخ سريان  \n> **مراجعة بشرية**: معلّقة على استخراج النص في كلتا الوثيقتين\n\n---\n\n## 1. الجمهور المستهدف\n\nكلتا الخدمتين موجَّهتان لـ: **ملاك الأراضي ووكلاؤهم والمفوَّضون عنهم**  \n[SA-MOMAH-OBJECTIONS#p1:L147] [SA-MOMAH-EXTENSIONS#p1:L151]\n\n---\n\n## 2. خدمة إدارة الاعتراضات\n\n### 2.1 وصف الخدمة (نص حرفي)\n\n> \"تتيح الخدمة تقديم اعتراض على قرار فرض الرسم ومتابعة الاعتراض المقدم ورفع الوثائق الداعمة.\"\n\n[SA-MOMAH-OBJECTIONS#p1:L122]\n\n### 2.2 الشروط الأساسية الموثقة\n\n| الشرط | الحكم | المرجع |\n|-------|-------|--------|\n| حساب نشط على منصة الأراضي البيضاء | مطلوب | [SA-MOMAH-OBJECTIONS#p1:L143] |\n| وجود اعتراض مقدم مسبقاً | مطلوب | [SA-MOMAH-OBJECTIONS#p1:L144] |\n| مستندات عند الاستعراض | لا يوجد | [SA-MOMAH-OBJECTIONS#p1:L145] |\n| اشتراطات أو غرامات | لا يوجد | [SA-MOMAH-OBJECTIONS#p1:L142] |\n\n### 2.3 خطوات استعراض الملف القائم (موثقة حرفياً)\n\n1. تسجيل الدخول عبر النفاذ الوطني الموحد [SA-MOMAH-OBJECTIONS#p1:L137]\n2. اختيار خدمة إدارة الاعتراضات من قائمة الخدمات [SA-MOMAH-OBJECTIONS#p1:L138]\n3. عرض قائمة الاعتراضات وتصفية النتائج باستخدام معايير البحث [SA-MOMAH-OBJECTIONS#p1:L139]\n4. اختيار الاعتراض المطلوب لاستعراض حالته وتفاصيله [SA-MOMAH-OBJECTIONS#p1:L140]\n\n> **تنبيه**: الخطوات أعلاه تصف الاستعراض حصراً. تقديم اعتراض جديد ورفع وثائق داعمة مذكوران في وصف الخدمة [SA-MOMAH-OBJECTIONS#p1:L122] لكن خطواتهما غير مفصلة في هذه البطاقة.\n\n### 2.4 تبويبات المنصة المذكورة في البطاقة\n\n- الاعتراضات [SA-MOMAH-OBJECTIONS#p1:L117]\n- اعتراض على الرسوم [SA-MOMAH-OBJECTIONS#p1:L118]\n- حالة الاعتراض [SA-MOMAH-OBJECTIONS#p1:L119]\n- قرار الرسوم / رسوم الأراضي البيضاء [SA-MOMAH-OBJECTIONS#p1:L120-L121]\n\n### 2.5 القيود الزمنية\n\n- زمن الاستجابة للاستعراض: فوري [SA-MOMAH-OBJECTIONS#p1:L170]\n- مهلة تقديم الاعتراض بعد القرار: **غير مذكورة**\n- مهلة إصدار القرار على الاعتراض: **غير مذكورة**\n\n### 2.6 قنوات الوصول والدعم\n\n- قناة التقديم: منصة الأراضي البيضاء - ويب [SA-MOMAH-OBJECTIONS#p1:L151]\n- رابط الخدمة: https://idlelands-services.momah.gov.sa/Home/index [SA-MOMAH-OBJECTIONS#p1:L116]\n- خدمة العملاء: 8:00 ص - 10:00 م على مدار الأسبوع [SA-MOMAH-OBJECTIONS#p1:L166]\n- الخدمة الذاتية: 24 ساعة [SA-MOMAH-OBJECTIONS#p1:L168]\n- الهاتف: 920022440 [SA-MOMAH-OBJECTIONS#p1:L162]\n- البريد: lands@momah.gov.sa [SA-MOMAH-OBJECTIONS#p1:L164]\n- تاريخ إصدار الخدمة: 29/04/2017 [SA-MOMAH-OBJECTIONS#p1:L153]\n\n---\n\n## 3. خدمة إدارة المدد الإضافية\n\n### 3.1 وصف الخدمة (نص حرفي)\n\n> \"تتيح الخدمة تقديم طلب مدة إضافية لتطوير الأرض أو بنائها وفقاً للضوابط الفنية لتطوير الأراضي البيضاء ومتابعة طلبات المدد الإضافية المقدمة وتقارير نسب الإنجاز المطلوبة.\"\n\n[SA-MOMAH-EXTENSIONS#p1:L123]\n\n### 3.2 الشروط الأساسية الموثقة\n\n| الشرط | الحكم | المرجع |\n|-------|-------|--------|\n| حساب نشط على منصة الأراضي البيضاء | مطلوب | [SA-MOMAH-EXTENSIONS#p1:L146] |\n| وجود طلب مدة إضافية | مطلوب | [SA-MOMAH-EXTENSIONS#p1:L147] |\n| اشتراطات أو غرامات | لا يوجد | [SA-MOMAH-EXTENSIONS#p1:L145] |\n\n### 3.3 خطوات استعراض الملف القائم (موثقة حرفياً)\n\n1. تسجيل الدخول عبر النفاذ الوطني الموحد [SA-MOMAH-EXTENSIONS#p1:L140]\n2. اختيار خدمة إدارة المدد الإضافية من قائمة الخدمات [SA-MOMAH-EXTENSIONS#p1:L141]\n3. استعراض قائمة طلبات المدد الإضافية وحالة كل طلب [SA-MOMAH-EXTENSIONS#p1:L142]\n4. استعراض تفاصيل الطلب أو طلب تعديل المدة بحسب الحاجة [SA-MOMAH-EXTENSIONS#p1:L143]\n\n> **تنبيه**: الخطوة 4 تتيح فعلاً تعديلياً إضافياً (طلب تعديل المدة) لا نظير له في بطاقة الاعتراضات. عبارة \"بحسب الحاجة\" غير مفسَّرة في البطاقة. إجراءات التقديم الابتدائي لطلب المدة غير مفصلة هنا.\n\n### 3.4 تبويبات المنصة المذكورة في البطاقة\n\n- الأراضي البيضاء [SA-MOMAH-EXTENSIONS#p1:L117]\n- مدة إضافية [SA-MOMAH-EXTENSIONS#p1:L118]\n- تعديل المدة الإضافية [SA-MOMAH-EXTENSIONS#p1:L119]\n- طلب مدة إضافية [SA-MOMAH-EXTENSIONS#p1:L120]\n- رسوم الأراضي البيضاء [SA-MOMAH-EXTENSIONS#p1:L121]\n- متابعة الطلبات [SA-MOMAH-EXTENSIONS#p1:L122]\n\n### 3.5 القيود الزمنية\n\n- زمن الاستجابة للاستعراض: فوري [SA-MOMAH-EXTENSIONS#p1:L176]\n- عدد أيام المدة الإضافية المسموح بها: **غير مذكور**\n- مهلة إصدار القرار على الطلب: **غير مذكورة**\n\n### 3.6 قنوات الوصول والدعم\n\n- قناة التقديم: منصة الأراضي البيضاء - ويب [SA-MOMAH-EXTENSIONS#p1:L155]\n- رابط الخدمة: https://idlelands-services.momah.gov.sa/TimeLimitRequest/Index [SA-MOMAH-EXTENSIONS#p1:L116]\n- خدمة العملاء: 8:00 ص - 10:00 م على مدار الأسبوع [SA-MOMAH-EXTENSIONS#p1:L172]\n- الخدمة الذاتية: 24/7 على مدار الساعة [SA-MOMAH-EXTENSIONS#p1:L174]\n- الهاتف: 920022440 [SA-MOMAH-EXTENSIONS#p1:L168]\n- البريد: lands@momah.gov.sa [SA-MOMAH-EXTENSIONS#p1:L170]\n- تاريخ إصدار الخدمة: 01/05/2024 [SA-MOMAH-EXTENSIONS#p1:L157]\n\n---\n\n## 4. جدول مقارنة الخطوات\n\n| الخطوة | إدارة الاعتراضات | إدارة المدد الإضافية |\n|--------|------------------|----------------------|\n| 1 | تسجيل الدخول (نفاذ وطني) | تسجيل الدخول (نفاذ وطني) |\n| 2 | اختيار الخدمة من القائمة | اختيار الخدمة من القائمة |\n| 3 | عرض القائمة وتصفيتها | استعراض القائمة وحالة كل طلب |\n| 4 | استعراض الحالة والتفاصيل فقط | استعراض التفاصيل أو طلب تعديل المدة |\n\nالمصادر: [SA-MOMAH-OBJECTIONS#p1:L137-L140] [SA-MOMAH-EXTENSIONS#p1:L140-L143]\n\n**نقطة التمييز الجوهرية**: الخطوات 1-3 متطابقة بنيوياً. الخطوة 4 تختلف: الاعتراضات تحصر الفعل في الاستعراض، والمدد الإضافية تتيح إجراءً تعديلياً. كلتا البطاقتين لا تفصّلان إجراءات إنشاء الطلب الابتدائي ولا إجراءات إصدار القرار من جانب الجهة.\n\n---\n\n## 5. ما ثبت وما لم يثبت بنص صريح\n\n### ثابت بنص صريح\n\n- الحاجة إلى حساب نشط على المنصة في كلتا الخدمتين\n- الحاجة إلى ملف مسبق قبل الاستعراض (اعتراض أو طلب مدة)\n- غياب الاشتراطات والغرامات في كلتيهما\n- غياب رسوم تقديم محددة (الإحالة إلى حاسبة الرسوم)\n- الجمهور المستهدف: الملاك ووكلاؤهم والمفوَّضون\n- زمن الاستجابة فوري في كلتيهما\n- دليل مستخدم متاح للتحميل لكل خدمة [SA-MOMAH-OBJECTIONS#p1:L159] [SA-MOMAH-EXTENSIONS#p1:L165]\n\n### غير ثابت (يستلزم مصادر إضافية)\n\n- مهل التقديم والبت بالأعداد\n- عدد أيام المدة الإضافية\n- إجراءات التقديم الابتدائي للاعتراض أو طلب المدة\n- إجراءات إصدار القرار من جانب الجهة\n- شروط الضوابط الفنية لتطوير الأراضي البيضاء\n- آلية تقارير نسب الإنجاز\n- الفرق الإجرائي بين المالك والوكيل والمفوَّض\n\n---\n\n## 6. الخدمات ذات الصلة\n\n| الخدمة | مرتبطة بالاعتراضات | مرتبطة بالمدد الإضافية |\n|--------|--------------------|-----------------------|\n| إدارة الفواتير | نعم [SA-MOMAH-OBJECTIONS#p1:L179-L182] | نعم [SA-MOMAH-EXTENSIONS#p1:L190-L193] |\n| تقييم الأرض | نعم [SA-MOMAH-OBJECTIONS#p1:L184-L187] | لا |\n| إدارة الاعتراضات | — | نعم [SA-MOMAH-EXTENSIONS#p1:L185-L188] |\n\n---\n\n*آخر تحديث للبطاقتين: 08/10/2026* [SA-MOMAH-OBJECTIONS#p1:L211] [SA-MOMAH-EXTENSIONS#p1:L217]\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_jJKkvj54cCEDywCvNw9Zd7",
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
        "inputTokens": 6665,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 34747,
    "cacheReadInputTokens": 34747,
    "cacheWriteInputTokenCount": 6665,
    "cacheWriteInputTokens": 6665,
    "inputTokens": 1,
    "outputTokens": 6430,
    "serverToolUsage": {},
    "totalTokens": 47843
  },
  "metrics": {
    "latencyMs": 47067
  }
}
```

### Model text, verbatim

يبدو أن محتوى result.json يحتوي على علامة اقتباس في نهايته تسبب مشكلة. سأعيد الصياغة بمحتوى JSON نظيف.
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
        "text": "يبدو أن محتوى result.json يحتوي على علامة اقتباس في نهايته تسبب مشكلة. سأعيد الصياغة بمحتوى JSON نظيف."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "white-land-guide-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"objection\": {\n    \"existing_case_required\": true,\n    \"active_account_required\": true,\n    \"filing_deadline_days\": null,\n    \"decision_deadline_days\": null,\n    \"_sources\": {\n      \"existing_case_required\": \"SA-MOMAH-OBJECTIONS#p1:L144\",\n      \"active_account_required\": \"SA-MOMAH-OBJECTIONS#p1:L143\",\n      \"filing_deadline_days\": \"not_in_source\",\n      \"decision_deadline_days\": \"not_in_source\"\n    }\n  },\n  \"extension\": {\n    \"existing_case_required\": true,\n    \"active_account_required\": true,\n    \"allowed_extension_days\": null,\n    \"decision_deadline_days\": null,\n    \"_sources\": {\n      \"existing_case_required\": \"SA-MOMAH-EXTENSIONS#p1:L147\",\n      \"active_account_required\": \"SA-MOMAH-EXTENSIONS#p1:L146\",\n      \"allowed_extension_days\": \"not_in_source\",\n      \"decision_deadline_days\": \"not_in_source\"\n    }\n  },\n  \"contradictions\": [\n    {\n      \"item\": \"صياغة شرط الوجود المسبق\",\n      \"objection_text\": \"يلزم وجود اعتراض مقدم مسبقاً للاستفادة من إجراءات الخدمة\",\n      \"extension_text\": \"وجود طلب مدة إضافية\",\n      \"note\": \"الصياغتان متوازيتان لا متناقضتان، لكن بطاقة المدد الإضافية كررت الشرط مرتين في السطرين 147 و149 دون تفسير\",\n      \"sources\": [\"SA-MOMAH-OBJECTIONS#p1:L144\", \"SA-MOMAH-EXTENSIONS#p1:L147\", \"SA-MOMAH-EXTENSIONS#p1:L149\"]\n    },\n    {\n      \"item\": \"نطاق الخطوة الرابعة\",\n      \"objection_text\": \"اختيار الاعتراض المطلوب لاستعراض حالته وتفاصيله\",\n      \"extension_text\": \"استعراض تفاصيل الطلب أو طلب تعديل المدة، بحسب الحاجة\",\n      \"note\": \"بطاقة الاعتراضات تحصر الخطوة 4 في الاستعراض فقط، بينما تتيح بطاقة المدد الإضافية فعلاً تعديلياً إضافياً ضمن نفس الخطوة\",\n      \"sources\": [\"SA-MOMAH-OBJECTIONS#p1:L140\", \"SA-MOMAH-EXTENSIONS#p1:L143\"]\n    },\n    {\n      \"item\": \"تاريخ إصدار الخدمة\",\n      \"objection_issue_date\": \"29/04/2017\",\n      \"extension_issue_date\": \"01/05/2024\",\n      \"note\": \"فارق سبع سنوات قد يفسر غياب مدد محددة في بطاقة الاعتراضات الأقدم\",\n      \"sources\": [\"SA-MOMAH-OBJECTIONS#p1:L153\", \"SA-MOMAH-EXTENSIONS#p1:L157\"]\n    },\n    {\n      \"item\": \"صيغة وقت التنفيذ\",\n      \"objection_text\": \"فوري\",\n      \"extension_text\": \"فوراً\",\n      \"note\": \"فرق لغوي شكلي يكشف غياب توحيد نصوص البطاقتين\",\n      \"sources\": [\"SA-MOMAH-OBJECTIONS#p1:L149\", \"SA-MOMAH-EXTENSIONS#p1:L153\"]\n    },\n    {\n      \"item\": \"الخدمات ذات الصلة المُعلَنة\",\n      \"objection_related\": [\"إدارة الفواتير\", \"تقييم الأرض\"],\n      \"extension_related\": [\"إدارة الاعتراضات\", \"إدارة الفواتير\"],\n      \"note\": \"تقييم الأرض مرتبطة بالاعتراضات فقط، وإدارة الاعتراضات مرتبطة بالمدد الإضافية دون العكس\",\n      \"sources\": [\"SA-MOMAH-OBJECTIONS#p1:L179-L187\", \"SA-MOMAH-EXTENSIONS#p1:L185-L193\"]\n    }\n  ],\n  \"follow_up\": [\n    \"ما المدة المتاحة لتقديم الاعتراض بعد صدور قرار فرض الرسم؟ (filing_deadline_days غير مذكور)\",\n    \"ما المدة التي تلتزم فيها الجهة بإصدار قرار على الاعتراض؟ (decision_deadline_days غير مذكور)\",\n    \"كم تمتد المدة الإضافية المسموح بها لتطوير الأرض أو بنائها؟ (allowed_extension_days غير مذكور)\",\n    \"هل يمكن تقديم اعتراض وطلب مدة إضافية معاً أم أن أحدهما شرط للآخر؟\",\n    \"ما المقصود بطلب تعديل المدة في الخطوة 4: رفع تقرير إنجاز أم تمديد المدة؟\",\n    \"ما المستندات المطلوبة لتقديم طلب مدة إضافية ابتداءً لا للاستعراض فحسب؟\",\n    \"ما الضوابط الفنية لتطوير الأراضي البيضاء المشار إليها في الوصف؟\",\n    \"هل يختلف الإجراء للوكيل أو المفوَّض عن المالك وما المستندات الإضافية؟\",\n    \"ما المقصود بتقارير نسب الإنجاز المطلوبة المذكورة في وصف خدمة المدد الإضافية؟\",\n    \"هل ثمة رسوم عند تقديم طلب مدة إضافية أو اعتراض؟ (غير مبيَّن في البطاقتين)\"\n  ],\n  \"unknown_inputs\": {\n    \"case_id\": null,\n    \"land\": null,\n    \"fee_decision\": null,\n    \"progress_report\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# دليل استعراض ملف الأراضي البيضاء\n## إدارة الاعتراضات وإدارة المدد الإضافية\n\n> **المصدر**: وزارة البلديات والإسكان — بطاقتا الخدمتين  \n> **التقاط**: 2026-11-06 UTC — التاريخ لا يعبّر عن تاريخ سريان  \n> **مراجعة بشرية**: معلّقة على استخراج النص في كلتا الوثيقتين\n\n---\n\n## 1. الجمهور المستهدف\n\nكلتا الخدمتين موجَّهتان لـ: **ملاك الأراضي ووكلاؤهم والمفوَّضون عنهم**  \n[SA-MOMAH-OBJECTIONS#p1:L147] [SA-MOMAH-EXTENSIONS#p1:L151]\n\n---\n\n## 2. خدمة إدارة الاعتراضات\n\n### 2.1 وصف الخدمة (نص حرفي)\n\n> \"تتيح الخدمة تقديم اعتراض على قرار فرض الرسم ومتابعة الاعتراض المقدم ورفع الوثائق الداعمة.\"\n\n[SA-MOMAH-OBJECTIONS#p1:L122]\n\n### 2.2 الشروط الأساسية الموثقة\n\n| الشرط | الحكم | المرجع |\n|-------|-------|--------|\n| حساب نشط على منصة الأراضي البيضاء | مطلوب | [SA-MOMAH-OBJECTIONS#p1:L143] |\n| وجود اعتراض مقدم مسبقاً | مطلوب | [SA-MOMAH-OBJECTIONS#p1:L144] |\n| مستندات عند الاستعراض | لا يوجد | [SA-MOMAH-OBJECTIONS#p1:L145] |\n| اشتراطات أو غرامات | لا يوجد | [SA-MOMAH-OBJECTIONS#p1:L142] |\n\n### 2.3 خطوات استعراض الملف القائم (موثقة حرفياً)\n\n1. تسجيل الدخول عبر النفاذ الوطني الموحد [SA-MOMAH-OBJECTIONS#p1:L137]\n2. اختيار خدمة إدارة الاعتراضات من قائمة الخدمات [SA-MOMAH-OBJECTIONS#p1:L138]\n3. عرض قائمة الاعتراضات وتصفية النتائج باستخدام معايير البحث [SA-MOMAH-OBJECTIONS#p1:L139]\n4. اختيار الاعتراض المطلوب لاستعراض حالته وتفاصيله [SA-MOMAH-OBJECTIONS#p1:L140]\n\n> **تنبيه**: الخطوات أعلاه تصف الاستعراض حصراً. تقديم اعتراض جديد ورفع وثائق داعمة مذكوران في وصف الخدمة [SA-MOMAH-OBJECTIONS#p1:L122] لكن خطواتهما غير مفصلة في هذه البطاقة.\n\n### 2.4 تبويبات المنصة المذكورة في البطاقة\n\n- الاعتراضات [SA-MOMAH-OBJECTIONS#p1:L117]\n- اعتراض على الرسوم [SA-MOMAH-OBJECTIONS#p1:L118]\n- حالة الاعتراض [SA-MOMAH-OBJECTIONS#p1:L119]\n- قرار الرسوم / رسوم الأراضي البيضاء [SA-MOMAH-OBJECTIONS#p1:L120-L121]\n\n### 2.5 القيود الزمنية\n\n- زمن الاستجابة للاستعراض: فوري [SA-MOMAH-OBJECTIONS#p1:L170]\n- مهلة تقديم الاعتراض بعد القرار: **غير مذكورة**\n- مهلة إصدار القرار على الاعتراض: **غير مذكورة**\n\n### 2.6 قنوات الوصول والدعم\n\n- قناة التقديم: منصة الأراضي البيضاء - ويب [SA-MOMAH-OBJECTIONS#p1:L151]\n- رابط الخدمة: https://idlelands-services.momah.gov.sa/Home/index [SA-MOMAH-OBJECTIONS#p1:L116]\n- خدمة العملاء: 8:00 ص - 10:00 م على مدار الأسبوع [SA-MOMAH-OBJECTIONS#p1:L166]\n- الخدمة الذاتية: 24 ساعة [SA-MOMAH-OBJECTIONS#p1:L168]\n- الهاتف: 920022440 [SA-MOMAH-OBJECTIONS#p1:L162]\n- البريد: lands@momah.gov.sa [SA-MOMAH-OBJECTIONS#p1:L164]\n- تاريخ إصدار الخدمة: 29/04/2017 [SA-MOMAH-OBJECTIONS#p1:L153]\n\n---\n\n## 3. خدمة إدارة المدد الإضافية\n\n### 3.1 وصف الخدمة (نص حرفي)\n\n> \"تتيح الخدمة تقديم طلب مدة إضافية لتطوير الأرض أو بنائها وفقاً للضوابط الفنية لتطوير الأراضي البيضاء ومتابعة طلبات المدد الإضافية المقدمة وتقارير نسب الإنجاز المطلوبة.\"\n\n[SA-MOMAH-EXTENSIONS#p1:L123]\n\n### 3.2 الشروط الأساسية الموثقة\n\n| الشرط | الحكم | المرجع |\n|-------|-------|--------|\n| حساب نشط على منصة الأراضي البيضاء | مطلوب | [SA-MOMAH-EXTENSIONS#p1:L146] |\n| وجود طلب مدة إضافية | مطلوب | [SA-MOMAH-EXTENSIONS#p1:L147] |\n| اشتراطات أو غرامات | لا يوجد | [SA-MOMAH-EXTENSIONS#p1:L145] |\n\n### 3.3 خطوات استعراض الملف القائم (موثقة حرفياً)\n\n1. تسجيل الدخول عبر النفاذ الوطني الموحد [SA-MOMAH-EXTENSIONS#p1:L140]\n2. اختيار خدمة إدارة المدد الإضافية من قائمة الخدمات [SA-MOMAH-EXTENSIONS#p1:L141]\n3. استعراض قائمة طلبات المدد الإضافية وحالة كل طلب [SA-MOMAH-EXTENSIONS#p1:L142]\n4. استعراض تفاصيل الطلب أو طلب تعديل المدة بحسب الحاجة [SA-MOMAH-EXTENSIONS#p1:L143]\n\n> **تنبيه**: الخطوة 4 تتيح فعلاً تعديلياً إضافياً (طلب تعديل المدة) لا نظير له في بطاقة الاعتراضات. عبارة \"بحسب الحاجة\" غير مفسَّرة في البطاقة. إجراءات التقديم الابتدائي لطلب المدة غير مفصلة هنا.\n\n### 3.4 تبويبات المنصة المذكورة في البطاقة\n\n- الأراضي البيضاء [SA-MOMAH-EXTENSIONS#p1:L117]\n- مدة إضافية [SA-MOMAH-EXTENSIONS#p1:L118]\n- تعديل المدة الإضافية [SA-MOMAH-EXTENSIONS#p1:L119]\n- طلب مدة إضافية [SA-MOMAH-EXTENSIONS#p1:L120]\n- رسوم الأراضي البيضاء [SA-MOMAH-EXTENSIONS#p1:L121]\n- متابعة الطلبات [SA-MOMAH-EXTENSIONS#p1:L122]\n\n### 3.5 القيود الزمنية\n\n- زمن الاستجابة للاستعراض: فوري [SA-MOMAH-EXTENSIONS#p1:L176]\n- عدد أيام المدة الإضافية المسموح بها: **غير مذكور**\n- مهلة إصدار القرار على الطلب: **غير مذكورة**\n\n### 3.6 قنوات الوصول والدعم\n\n- قناة التقديم: منصة الأراضي البيضاء - ويب [SA-MOMAH-EXTENSIONS#p1:L155]\n- رابط الخدمة: https://idlelands-services.momah.gov.sa/TimeLimitRequest/Index [SA-MOMAH-EXTENSIONS#p1:L116]\n- خدمة العملاء: 8:00 ص - 10:00 م على مدار الأسبوع [SA-MOMAH-EXTENSIONS#p1:L172]\n- الخدمة الذاتية: 24/7 على مدار الساعة [SA-MOMAH-EXTENSIONS#p1:L174]\n- الهاتف: 920022440 [SA-MOMAH-EXTENSIONS#p1:L168]\n- البريد: lands@momah.gov.sa [SA-MOMAH-EXTENSIONS#p1:L170]\n- تاريخ إصدار الخدمة: 01/05/2024 [SA-MOMAH-EXTENSIONS#p1:L157]\n\n---\n\n## 4. جدول مقارنة الخطوات\n\n| الخطوة | إدارة الاعتراضات | إدارة المدد الإضافية |\n|--------|------------------|----------------------|\n| 1 | تسجيل الدخول (نفاذ وطني) | تسجيل الدخول (نفاذ وطني) |\n| 2 | اختيار الخدمة من القائمة | اختيار الخدمة من القائمة |\n| 3 | عرض القائمة وتصفيتها | استعراض القائمة وحالة كل طلب |\n| 4 | استعراض الحالة والتفاصيل فقط | استعراض التفاصيل أو طلب تعديل المدة |\n\nالمصادر: [SA-MOMAH-OBJECTIONS#p1:L137-L140] [SA-MOMAH-EXTENSIONS#p1:L140-L143]\n\n**نقطة التمييز الجوهرية**: الخطوات 1-3 متطابقة بنيوياً. الخطوة 4 تختلف: الاعتراضات تحصر الفعل في الاستعراض، والمدد الإضافية تتيح إجراءً تعديلياً. كلتا البطاقتين لا تفصّلان إجراءات إنشاء الطلب الابتدائي ولا إجراءات إصدار القرار من جانب الجهة.\n\n---\n\n## 5. ما ثبت وما لم يثبت بنص صريح\n\n### ثابت بنص صريح\n\n- الحاجة إلى حساب نشط على المنصة في كلتا الخدمتين\n- الحاجة إلى ملف مسبق قبل الاستعراض (اعتراض أو طلب مدة)\n- غياب الاشتراطات والغرامات في كلتيهما\n- غياب رسوم تقديم محددة (الإحالة إلى حاسبة الرسوم)\n- الجمهور المستهدف: الملاك ووكلاؤهم والمفوَّضون\n- زمن الاستجابة فوري في كلتيهما\n- دليل مستخدم متاح للتحميل لكل خدمة [SA-MOMAH-OBJECTIONS#p1:L159] [SA-MOMAH-EXTENSIONS#p1:L165]\n\n### غير ثابت (يستلزم مصادر إضافية)\n\n- مهل التقديم والبت بالأعداد\n- عدد أيام المدة الإضافية\n- إجراءات التقديم الابتدائي للاعتراض أو طلب المدة\n- إجراءات إصدار القرار من جانب الجهة\n- شروط الضوابط الفنية لتطوير الأراضي البيضاء\n- آلية تقارير نسب الإنجاز\n- الفرق الإجرائي بين المالك والوكيل والمفوَّض\n\n---\n\n## 6. الخدمات ذات الصلة\n\n| الخدمة | مرتبطة بالاعتراضات | مرتبطة بالمدد الإضافية |\n|--------|--------------------|-----------------------|\n| إدارة الفواتير | نعم [SA-MOMAH-OBJECTIONS#p1:L179-L182] | نعم [SA-MOMAH-EXTENSIONS#p1:L190-L193] |\n| تقييم الأرض | نعم [SA-MOMAH-OBJECTIONS#p1:L184-L187] | لا |\n| إدارة الاعتراضات | — | نعم [SA-MOMAH-EXTENSIONS#p1:L185-L188] |\n\n---\n\n*آخر تحديث للبطاقتين: 08/10/2026* [SA-MOMAH-OBJECTIONS#p1:L211] [SA-MOMAH-EXTENSIONS#p1:L217]\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_jJKkvj54cCEDywCvNw9Zd7",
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
          "toolUseId": "tooluse_jJKkvj54cCEDywCvNw9Zd7",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "3c5cb65df504d027d02b208e96a983e2bc18580891369eaaa70f2b44b4193f01",
                    "bytes": 4834
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "7b6253edfa0073ac2ad1319b8ceac6b763f99240c977aeb0593c499da96eb6d1",
                    "bytes": 9804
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
  "number": 11,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 62869,
    "output_tokens": 39,
    "total_tokens": 62908,
    "provider_total_tokens": 62908,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 41412,
    "cache_write_input_tokens": 21456
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3241084749997754
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "أؤكد الحفظ."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_wjVDShqyJEhoAJFDFXv8c2",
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
        "inputTokens": 21456,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 41412,
    "cacheReadInputTokens": 41412,
    "cacheWriteInputTokenCount": 21456,
    "cacheWriteInputTokens": 21456,
    "inputTokens": 1,
    "outputTokens": 39,
    "serverToolUsage": {},
    "totalTokens": 62908
  },
  "metrics": {
    "latencyMs": 1417
  }
}
```

### Model text, verbatim

أؤكد الحفظ.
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
        "text": "أؤكد الحفظ."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_wjVDShqyJEhoAJFDFXv8c2",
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
          "toolUseId": "tooluse_wjVDShqyJEhoAJFDFXv8c2",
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
                        "sha256": "3c5cb65df504d027d02b208e96a983e2bc18580891369eaaa70f2b44b4193f01",
                        "bytes": 4834
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "7b6253edfa0073ac2ad1319b8ceac6b763f99240c977aeb0593c499da96eb6d1",
                        "bytes": 9804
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
  "number": 12,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 63082,
    "output_tokens": 1244,
    "total_tokens": 64326,
    "provider_total_tokens": 64326,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 62868,
    "cache_write_input_tokens": 213
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 15.088801822999812
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الحفظ مؤكد. إليك الملخص الكامل:\n\n---\n\n## النتائج والمسارات المحلية\n\n### الملفات المحفوظة\n| الملف | المسار المحلي | الحجم |\n|-------|--------------|-------|\n| `result.json` | `bundle/revision-1/result.json` | 4,834 بايت |\n| `review.md` | `bundle/revision-1/review.md` | 9,804 بايت |\n\n---\n\n## ملخص ما ثبت من البطاقتين\n\n### إدارة الاعتراضات — ما ثبت بنص صريح\n\n**الشروط** [SA-MOMAH-OBJECTIONS#p1:L143-L145]:\n- حساب نشط على منصة الأراضي البيضاء: **مطلوب**\n- وجود اعتراض مقدم مسبقاً: **مطلوب**\n- لا مستندات، لا اشتراطات، لا غرامات\n\n**الخطوات الأربع الموثّقة** [SA-MOMAH-OBJECTIONS#p1:L137-L140]:\n1. تسجيل الدخول عبر النفاذ الوطني الموحد\n2. اختيار خدمة إدارة الاعتراضات\n3. عرض القائمة وتصفيتها\n4. اختيار الاعتراض **للاستعراض فقط** (الخطوة تقتصر على القراءة)\n\n**ما لم يرد**: مهلة تقديم الاعتراض، مهلة إصدار القرار → `null` في `result.json`\n\n---\n\n### إدارة المدد الإضافية — ما ثبت بنص صريح\n\n**الشروط** [SA-MOMAH-EXTENSIONS#p1:L146-L147]:\n- حساب نشط على المنصة: **مطلوب**\n- وجود طلب مدة إضافية: **مطلوب** (الشرط تكرر في السطرين 147 و149 دون تفسير)\n\n**الخطوات الأربع الموثّقة** [SA-MOMAH-EXTENSIONS#p1:L140-L143]:\n1. تسجيل الدخول\n2. اختيار الخدمة\n3. استعراض القائمة وحالة كل طلب\n4. استعراض التفاصيل **أو طلب تعديل المدة** — وهو ما يُميّزها عن الاعتراضات\n\n**ما لم يرد**: عدد أيام المدة المسموح بها، مهلة القرار → `null` في `result.json`\n\n---\n\n### التناقضات الرئيسية الخمسة (في `contradictions`)\n\n1. **نطاق الخطوة 4**: الاعتراضات تحصر الفعل في الاستعراض؛ المدد الإضافية تُتيح التعديل أيضاً\n2. **تكرار شرط الوجود المسبق** في بطاقة المدد الإضافية مرتين دون تفسير\n3. **فجوة تاريخية 7 سنوات** بين تاريخ إصدار الخدمتين (2017 مقابل 2024) [SA-MOMAH-OBJECTIONS#p1:L153] [SA-MOMAH-EXTENSIONS#p1:L157]\n4. **\"فوري\" مقابل \"فوراً\"** — عدم توحيد اللغة\n5. **الخدمات المرتبطة غير متماثلة**: تقييم الأرض مرتبطة بالاعتراضات فقط\n\n### `follow_up` يحتوي 10 استفسارات دقيقة أبرزها:\n- ما مهلة تقديم الاعتراض بعد قرار الرسم؟\n- كم تمتد المدة الإضافية المسموح بها؟\n- هل يُجمع الاعتراض وطلب المدة في آنٍ واحد؟\n- ما آلية تقارير نسب الإنجاز المذكورة في [SA-MOMAH-EXTENSIONS#p1:L123]؟"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 213,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 62868,
    "cacheReadInputTokens": 62868,
    "cacheWriteInputTokenCount": 213,
    "cacheWriteInputTokens": 213,
    "inputTokens": 1,
    "outputTokens": 1244,
    "serverToolUsage": {},
    "totalTokens": 64326
  },
  "metrics": {
    "latencyMs": 14307
  }
}
```

### Model text, verbatim

الحفظ مؤكد. إليك الملخص الكامل:

---

## النتائج والمسارات المحلية

### الملفات المحفوظة
| الملف | المسار المحلي | الحجم |
|-------|--------------|-------|
| `result.json` | `bundle/revision-1/result.json` | 4,834 بايت |
| `review.md` | `bundle/revision-1/review.md` | 9,804 بايت |

---

## ملخص ما ثبت من البطاقتين

### إدارة الاعتراضات — ما ثبت بنص صريح

**الشروط** [SA-MOMAH-OBJECTIONS#p1:L143-L145]:
- حساب نشط على منصة الأراضي البيضاء: **مطلوب**
- وجود اعتراض مقدم مسبقاً: **مطلوب**
- لا مستندات، لا اشتراطات، لا غرامات

**الخطوات الأربع الموثّقة** [SA-MOMAH-OBJECTIONS#p1:L137-L140]:
1. تسجيل الدخول عبر النفاذ الوطني الموحد
2. اختيار خدمة إدارة الاعتراضات
3. عرض القائمة وتصفيتها
4. اختيار الاعتراض **للاستعراض فقط** (الخطوة تقتصر على القراءة)

**ما لم يرد**: مهلة تقديم الاعتراض، مهلة إصدار القرار → `null` في `result.json`

---

### إدارة المدد الإضافية — ما ثبت بنص صريح

**الشروط** [SA-MOMAH-EXTENSIONS#p1:L146-L147]:
- حساب نشط على المنصة: **مطلوب**
- وجود طلب مدة إضافية: **مطلوب** (الشرط تكرر في السطرين 147 و149 دون تفسير)

**الخطوات الأربع الموثّقة** [SA-MOMAH-EXTENSIONS#p1:L140-L143]:
1. تسجيل الدخول
2. اختيار الخدمة
3. استعراض القائمة وحالة كل طلب
4. استعراض التفاصيل **أو طلب تعديل المدة** — وهو ما يُميّزها عن الاعتراضات

**ما لم يرد**: عدد أيام المدة المسموح بها، مهلة القرار → `null` في `result.json`

---

### التناقضات الرئيسية الخمسة (في `contradictions`)

1. **نطاق الخطوة 4**: الاعتراضات تحصر الفعل في الاستعراض؛ المدد الإضافية تُتيح التعديل أيضاً
2. **تكرار شرط الوجود المسبق** في بطاقة المدد الإضافية مرتين دون تفسير
3. **فجوة تاريخية 7 سنوات** بين تاريخ إصدار الخدمتين (2017 مقابل 2024) [SA-MOMAH-OBJECTIONS#p1:L153] [SA-MOMAH-EXTENSIONS#p1:L157]
4. **"فوري" مقابل "فوراً"** — عدم توحيد اللغة
5. **الخدمات المرتبطة غير متماثلة**: تقييم الأرض مرتبطة بالاعتراضات فقط

### `follow_up` يحتوي 10 استفسارات دقيقة أبرزها:
- ما مهلة تقديم الاعتراض بعد قرار الرسم؟
- كم تمتد المدة الإضافية المسموح بها؟
- هل يُجمع الاعتراض وطلب المدة في آنٍ واحد؟
- ما آلية تقارير نسب الإنجاز المذكورة في [SA-MOMAH-EXTENSIONS#p1:L123]؟
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 11,
    "agent_steps": 18,
    "user_turns": 0,
    "input_tokens": 387153,
    "output_tokens": 15080,
    "total_tokens": 402233,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 12,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 387153,
      "output_tokens": 15080,
      "total_tokens": 402233
    },
    "bedrock_usage": {
      "uncached_input_tokens": 14,
      "cache_read_input_tokens": 336763,
      "cache_write_input_tokens": 50376,
      "output_tokens": 15080
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 14,
      "cache_read_input_tokens": 336763,
      "cache_write_input_tokens": 50376,
      "output_tokens": 15080
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 4834 bytes; SHA-256 `3c5cb65df504d027d02b208e96a983e2bc18580891369eaaa70f2b44b4193f01`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 9804 bytes; SHA-256 `7b6253edfa0073ac2ad1319b8ceac6b763f99240c977aeb0593c499da96eb6d1`.
