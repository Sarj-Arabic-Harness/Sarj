# Exact Bedrock Converse walkthrough — GOV-TA-QA-005-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-QA-005-ar",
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
    "conditions_sha256": "dfc9d30b9affae5773727b43d1caefb604fbf7475816a7cda4f43e034a757472",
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
        "text": "جهز حزمة تحضير لتجديد قيد خبير معنوي في قطر، مع مقارنة قصيرة بالتسجيل الأول حتى لا تختلط الرسوم والوثائق. احفظ result.json بمفاتيح scope,minimum_experts,fee_qar,minimum_qatari_share_percent,application_before_expiry_months,late_justification_within_months,documents,conditions,unknown_inputs. scope هو renewal أو add_expertise بحسب المطلوب. الحقول العددية تسجل القاعدة المذكورة في بطاقة المسار النشط، أو null إذا لم تنص البطاقة عليها؛ fee_qar رسم الشركة المنشور لهذا المسار وليس فاتورة تشمل كل خبراء الشركة. documents وconditions قائمتان بالشروط المقيدة. unknown_inputs يحتوي staff,expiry_date,shareholding,insurance بقيم null. اكتب review.md مع فرق الوثائق السابقة للتقديم وأثناءه والموظفين المسجلين والجدد ومضمون جدول المأموريات. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 13302,
    "output_tokens": 28,
    "total_tokens": 13330,
    "provider_total_tokens": 13330,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12282,
    "cache_write_input_tokens": 1017
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.8591014560001895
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
            "toolUseId": "tooluse_SzVhAQ09pIjA5FY6tEkHS9",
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
        "inputTokens": 1017,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12282,
    "cacheReadInputTokens": 12282,
    "cacheWriteInputTokenCount": 1017,
    "cacheWriteInputTokens": 1017,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 13330
  },
  "metrics": {
    "latencyMs": 2122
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
          "toolUseId": "tooluse_SzVhAQ09pIjA5FY6tEkHS9",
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
          "toolUseId": "tooluse_SzVhAQ09pIjA5FY6tEkHS9",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "QA-MOJ-ADD-EXPERTISE",
                    "title": "إضافة خبرة لخبير معنوي",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%A5%D8%B6%D8%A7%D9%81%D8%A9-%D8%AE%D8%A8%D8%B1%D8%A9-%D9%84%D8%AE%D8%A8%D9%8A%D8%B1-%D9%85%D8%B9%D9%86%D9%88%D9%8A/67750b79d1b763781e710e32",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T10:55:43.934650+00:00",
                    "sha256": "86f3a64ead54a02409c009d31fc9aa4d3263626489f9a060ec0d41bcc39b668c",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      62
                    ]
                  },
                  {
                    "document_id": "QA-MOJ-RENEW-EXPERT",
                    "title": "تجديد قيد خبير معنوي",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%AA%D8%AC%D8%AF%D9%8A%D8%AF-%D9%82%D9%8A%D8%AF-%D8%AE%D8%A8%D9%8A%D8%B1-%D9%85%D8%B9%D9%86%D9%88%D9%8A/67750b199619431ce6aaf8e5",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T10:55:43.934978+00:00",
                    "sha256": "ab5991898c8dc4e034daa45a118048cd00098784810e8f1218b2ee08674839fb",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      75
                    ]
                  },
                  {
                    "document_id": "QA-MOJ-REGISTER-EXPERT",
                    "title": "تسجيل قيد شخص معنوي",
                    "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D9%82%D9%8A%D8%AF-%D8%B4%D8%AE%D8%B5-%D9%85%D8%B9%D9%86%D9%88%D9%8A/67750ac59619431ce6aaf8e0",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T10:55:43.935286+00:00",
                    "sha256": "05cc8fb4550a4c58405923608f0588b6e35e0ccedda586d608a746e2a19fc0af",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      73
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
    "input_tokens": 14183,
    "output_tokens": 112,
    "total_tokens": 14295,
    "provider_total_tokens": 14295,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13299,
    "cache_write_input_tokens": 883
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.313538324000092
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
              "document_id": "QA-MOJ-RENEW-EXPERT",
              "page": 1,
              "start_line": 1,
              "max_lines": 75
            },
            "name": "read_document",
            "toolUseId": "tooluse_0rYFUE8fvv8OJV4IALgkHm",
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
        "inputTokens": 883,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13299,
    "cacheReadInputTokens": 13299,
    "cacheWriteInputTokenCount": 883,
    "cacheWriteInputTokens": 883,
    "inputTokens": 1,
    "outputTokens": 112,
    "serverToolUsage": {},
    "totalTokens": 14295
  },
  "metrics": {
    "latencyMs": 1398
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
            "document_id": "QA-MOJ-RENEW-EXPERT",
            "page": 1,
            "start_line": 1,
            "max_lines": 75
          },
          "name": "read_document",
          "toolUseId": "tooluse_0rYFUE8fvv8OJV4IALgkHm",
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
          "toolUseId": "tooluse_0rYFUE8fvv8OJV4IALgkHm",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOJ-RENEW-EXPERT",
                  "title": "تجديد قيد خبير معنوي",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%AA%D8%AC%D8%AF%D9%8A%D8%AF-%D9%82%D9%8A%D8%AF-%D8%AE%D8%A8%D9%8A%D8%B1-%D9%85%D8%B9%D9%86%D9%88%D9%8A/67750b199619431ce6aaf8e5",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:55:43.934978+00:00",
                  "sha256": "ab5991898c8dc4e034daa45a118048cd00098784810e8f1218b2ee08674839fb",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    75
                  ]
                },
                "page": 1,
                "total_lines": 75,
                "start_line": 1,
                "end_line": 75,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%AA%D8%AC%D8%AF%D9%8A%D8%AF-%D9%82%D9%8A%D8%AF-%D8%AE%D8%A8%D9%8A%D8%B1-%D9%85%D8%B9%D9%86%D9%88%D9%8A/67750b199619431ce6aaf8e5#mainContent>"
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
                    "text": "أعمال <https://www.sharek.gov.qa/categories/business/676aab8af2726b0091668581>"
                  },
                  {
                    "line": 17,
                    "text": "العدالة والقانون <https://www.sharek.gov.qa/categories/justice-and-laws/676aabcaf2726b009166ac51>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة العدل <https://www.sharek.gov.qa/categories/ministry-of-justice/676aabf4f2726b009166c680>"
                  },
                  {
                    "line": 19,
                    "text": "تجديد قيد خبير معنوي"
                  },
                  {
                    "line": 20,
                    "text": "تجديد قيد خبير معنوي"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة العدل"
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
                    "text": "تهدف هذه الخدمة إلى تجديد قيد الخبراء المعنويين المسجلين في جدول خبراء وزارة العدل."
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
                    "text": "1. السجل التجاري، إن كان به تعديل."
                  },
                  {
                    "line": 30,
                    "text": "2. الرخصة التجارية، إن كان بها تعديل."
                  },
                  {
                    "line": 31,
                    "text": "3. قيد المنشأة، إن كان به تعديل."
                  },
                  {
                    "line": 32,
                    "text": "4. عقد عمل للخبراء المسجلين أو كشف أسماء الخبراء العاملين بالشركة."
                  },
                  {
                    "line": 33,
                    "text": "5. عقد إيجار أو إثبات ملكية مقر الشركة، إن كان به تعديل."
                  },
                  {
                    "line": 34,
                    "text": "6. بطاقة قيد الخبير لكل العاملين في الشركة، في حال كانوا خبراء مسجلين."
                  },
                  {
                    "line": 35,
                    "text": "7. إقرار وتعهد بتبليغ إدارة الخبراء في حال أصبح عدد العاملين بالشركة من الخبراء المسجلين أقل من 3 أشخاص."
                  },
                  {
                    "line": 36,
                    "text": "8. في حال تقديم الطلب بعد انتهاء القيد، تقديم تبرير لتأخير تقديم الطلب خلال ثلاث أشهر من تاريخ انتهاء القيد."
                  },
                  {
                    "line": 37,
                    "text": "9. جدول يوضح المأموريات المستلمة والمنفّذة خلال فترة القيد السابقة من المجلس الأعلى للقضاء."
                  },
                  {
                    "line": 38,
                    "text": "أثناء التقديم للخدمة:"
                  },
                  {
                    "line": 39,
                    "text": "1. عقد تأمين ضد الأخطار التي يمكن أن تكون مترتبة على أعمال الخبرة."
                  },
                  {
                    "line": 40,
                    "text": "2. كتاب من المجلس الأعلى للقضاء يثبت عدم إفلاس الشركة."
                  },
                  {
                    "line": 41,
                    "text": "في حال كان هناك عاملون جدد بالشركة غير مسجلين في جدول الخبراء، ويراد إضافتهم عند تقديم الطلب:"
                  },
                  {
                    "line": 42,
                    "text": "1. شهادة لياقة طبية من القومسيون الطبي لثلاثة من العاملين على الأقل."
                  },
                  {
                    "line": 43,
                    "text": "2. شهادة حسن السيرة والسلوك لكل عامل مراد تسجيله كخبير."
                  },
                  {
                    "line": 44,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 45,
                    "text": "1. أن يكون جدول المأموريات المرفق بصيغة PDF، وأن توضح فيه المعلومات التالية: نوع المأمورية ورقمها، رقم القضية، والأطراف)."
                  },
                  {
                    "line": 46,
                    "text": "2. تقديم الطلب قبل انتهاء القيد بشهر."
                  },
                  {
                    "line": 47,
                    "text": "3. أن تكون الشركة وفقاً لأحكام القانون المنظّم للشركات."
                  },
                  {
                    "line": 48,
                    "text": "4. ألا تقل نسبة مساهمة الشريك أو الشركاء القطريين في الشركة عن 51% من رأس المال."
                  },
                  {
                    "line": 49,
                    "text": "5. ألا يكون قد أشهر إفلاسه بحكم نهائي."
                  },
                  {
                    "line": 50,
                    "text": "6. أن تتوافر في العاملين لديه في مجال الخبرة الشروط المطلوبة في الشخص الطبيعي."
                  },
                  {
                    "line": 51,
                    "text": "7. أن يكون صاحب الشركة أو المدير المفوض مسجلاً كخبير طبيعي."
                  },
                  {
                    "line": 52,
                    "text": "8. ألا يقل عدد الخبراء العاملين بالشركة عن 3 خبراء."
                  },
                  {
                    "line": 53,
                    "text": "9. إثبات علاقة الخبراء العاملين بالشركة بالعمل في الشركة."
                  },
                  {
                    "line": 54,
                    "text": "10. أن يكون مجال الخبرة متطابق مع طبيعة نشاط الشركة."
                  },
                  {
                    "line": 55,
                    "text": "11. أن يكون عقد التأمين مقدّماً من الشركات المعتمدة في الدولة."
                  },
                  {
                    "line": 56,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 57,
                    "text": "500 ريال قطري"
                  },
                  {
                    "line": 58,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 59,
                    "text": "40215555"
                  },
                  {
                    "line": 60,
                    "text": "40215372"
                  },
                  {
                    "line": 61,
                    "text": "50518720"
                  },
                  {
                    "line": 62,
                    "text": "info@moj.gov.qa"
                  },
                  {
                    "line": 63,
                    "text": "experts@moj.gov.qa"
                  },
                  {
                    "line": 64,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 65,
                    "text": "شهرين و7 ساعات و31 دقيقة عمل"
                  },
                  {
                    "line": 66,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 67,
                    "text": "لا"
                  },
                  {
                    "line": 68,
                    "text": "نعم"
                  },
                  {
                    "line": 69,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 70,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 71,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 72,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 73,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 74,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 75,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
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
    "input_tokens": 17471,
    "output_tokens": 111,
    "total_tokens": 17582,
    "provider_total_tokens": 17582,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14182,
    "cache_write_input_tokens": 3288
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3711310099997718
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
              "document_id": "QA-MOJ-REGISTER-EXPERT",
              "max_lines": 73,
              "page": 1,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_zHdG2c9LSTrYnhcSNM7013",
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
        "inputTokens": 3288,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14182,
    "cacheReadInputTokens": 14182,
    "cacheWriteInputTokenCount": 3288,
    "cacheWriteInputTokens": 3288,
    "inputTokens": 1,
    "outputTokens": 111,
    "serverToolUsage": {},
    "totalTokens": 17582
  },
  "metrics": {
    "latencyMs": 1490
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
            "document_id": "QA-MOJ-REGISTER-EXPERT",
            "max_lines": 73,
            "page": 1,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_zHdG2c9LSTrYnhcSNM7013",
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
          "toolUseId": "tooluse_zHdG2c9LSTrYnhcSNM7013",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOJ-REGISTER-EXPERT",
                  "title": "تسجيل قيد شخص معنوي",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D9%82%D9%8A%D8%AF-%D8%B4%D8%AE%D8%B5-%D9%85%D8%B9%D9%86%D9%88%D9%8A/67750ac59619431ce6aaf8e0",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:55:43.935286+00:00",
                  "sha256": "05cc8fb4550a4c58405923608f0588b6e35e0ccedda586d608a746e2a19fc0af",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    73
                  ]
                },
                "page": 1,
                "total_lines": 73,
                "start_line": 1,
                "end_line": 73,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D9%82%D9%8A%D8%AF-%D8%B4%D8%AE%D8%B5-%D9%85%D8%B9%D9%86%D9%88%D9%8A/67750ac59619431ce6aaf8e0#mainContent>"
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
                    "text": "أعمال <https://www.sharek.gov.qa/categories/business/676aab8af2726b0091668581>"
                  },
                  {
                    "line": 17,
                    "text": "العدالة والقانون <https://www.sharek.gov.qa/categories/justice-and-laws/676aabcaf2726b009166ac51>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة العدل <https://www.sharek.gov.qa/categories/ministry-of-justice/676aabf4f2726b009166c680>"
                  },
                  {
                    "line": 19,
                    "text": "تسجيل قيد شخص معنوي"
                  },
                  {
                    "line": 20,
                    "text": "تسجيل قيد شخص معنوي"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة العدل"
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
                    "text": "تهدف هذه الخدمة إلى تسجيل قيد الأشخاص المعنويين من ذوي الخبرات في جدول خبراء وزارة العدل."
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
                    "text": "قبل البدء في تقديم الخدمة:"
                  },
                  {
                    "line": 30,
                    "text": "1. السجل التجاري."
                  },
                  {
                    "line": 31,
                    "text": "2. الرخصة التجارية."
                  },
                  {
                    "line": 32,
                    "text": "3. قيد المنشأة."
                  },
                  {
                    "line": 33,
                    "text": "4. عقد عمل للخبراء المسجلين."
                  },
                  {
                    "line": 34,
                    "text": "5. عقد إيجار أو إثبات ملكية مقر الشركة."
                  },
                  {
                    "line": 35,
                    "text": "6. بطاقة قيد الخبير لكل العاملين في الشركة، في حال كانوا خبراء مسجلين."
                  },
                  {
                    "line": 36,
                    "text": "7. إقرار وتعهد بتبليغ إدارة الخبراء في حال أصبح عدد العاملين بالشركة من الخبراء المسجلين أقل من 3 أشخاص."
                  },
                  {
                    "line": 37,
                    "text": "أثناء التقديم للخدمة:"
                  },
                  {
                    "line": 38,
                    "text": "1. عقد تأمين ضد الأخطار التي يمكن أن تكون مترتبة على أعمال الخبرة."
                  },
                  {
                    "line": 39,
                    "text": "2. كتاب من المجلس الأعلى للقضاء يثبت عدم إفلاس الشركة."
                  },
                  {
                    "line": 40,
                    "text": "في حال كان العاملون بالشركة غير مسجلين في جدول الخبراء:"
                  },
                  {
                    "line": 41,
                    "text": "1. شهادة لياقة طبية من القومسيون الطبي لثلاثة من العاملين على الأقل."
                  },
                  {
                    "line": 42,
                    "text": "2. شهادة حسن السيرة والسلوك لثلاثة من العاملين على الأقل."
                  },
                  {
                    "line": 43,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 44,
                    "text": "1. أن تكون الشركة وفقاً لأحكام القانون المنظّم للشركات."
                  },
                  {
                    "line": 45,
                    "text": "2. ألا تقل نسبة مساهمة الشريك أو الشركاء القطريين في الشركة عن 51% من رأس المال."
                  },
                  {
                    "line": 46,
                    "text": "3. ألا يكون قد أشهر إفلاسه بحكم نهائي."
                  },
                  {
                    "line": 47,
                    "text": "4. أن تتوافر في العاملين لديه في مجال الخبرة الشروط المطلوبة في الشخص الطبيعي."
                  },
                  {
                    "line": 48,
                    "text": "5. أن يكون صاحب الشركة أو المدير المفوض مسجلاً كخبير طبيعي."
                  },
                  {
                    "line": 49,
                    "text": "6. ألا يقل عدد الخبراء العاملين بالشركة عن 3 خبراء."
                  },
                  {
                    "line": 50,
                    "text": "7. إثبات علاقة الخبراء العاملين بالشركة بالعمل في الشركة."
                  },
                  {
                    "line": 51,
                    "text": "8. أن يكون مجال الخبرة متطابق مع طبيعة نشاط الشركة."
                  },
                  {
                    "line": 52,
                    "text": "9. أن يكون عقد التأمين مقدّماً من الشركات المعتمدة في الدولة."
                  },
                  {
                    "line": 53,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 54,
                    "text": "1,500 ريال قطري للشركة."
                  },
                  {
                    "line": 55,
                    "text": "500 ريال قطري لكل خبير."
                  },
                  {
                    "line": 56,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 57,
                    "text": "40215555"
                  },
                  {
                    "line": 58,
                    "text": "40215372"
                  },
                  {
                    "line": 59,
                    "text": "50518720"
                  },
                  {
                    "line": 60,
                    "text": "info@moj.gov.qa"
                  },
                  {
                    "line": 61,
                    "text": "experts@moj.gov.qa"
                  },
                  {
                    "line": 62,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 63,
                    "text": "شهرين و7 ساعات و32 دقيقة عمل"
                  },
                  {
                    "line": 64,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 65,
                    "text": "لا"
                  },
                  {
                    "line": 66,
                    "text": "نعم"
                  },
                  {
                    "line": 67,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 68,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 69,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 70,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 71,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 72,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 73,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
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
    "input_tokens": 20466,
    "output_tokens": 110,
    "total_tokens": 20576,
    "provider_total_tokens": 20576,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17470,
    "cache_write_input_tokens": 2995
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3504445740004485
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
              "document_id": "QA-MOJ-ADD-EXPERTISE",
              "max_lines": 62,
              "page": 1,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_DeOXTuJyaWO2zoGMyZIFZq",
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
        "inputTokens": 2995,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17470,
    "cacheReadInputTokens": 17470,
    "cacheWriteInputTokenCount": 2995,
    "cacheWriteInputTokens": 2995,
    "inputTokens": 1,
    "outputTokens": 110,
    "serverToolUsage": {},
    "totalTokens": 20576
  },
  "metrics": {
    "latencyMs": 1659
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
            "document_id": "QA-MOJ-ADD-EXPERTISE",
            "max_lines": 62,
            "page": 1,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_DeOXTuJyaWO2zoGMyZIFZq",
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
          "toolUseId": "tooluse_DeOXTuJyaWO2zoGMyZIFZq",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOJ-ADD-EXPERTISE",
                  "title": "إضافة خبرة لخبير معنوي",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%A5%D8%B6%D8%A7%D9%81%D8%A9-%D8%AE%D8%A8%D8%B1%D8%A9-%D9%84%D8%AE%D8%A8%D9%8A%D8%B1-%D9%85%D8%B9%D9%86%D9%88%D9%8A/67750b79d1b763781e710e32",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:55:43.934650+00:00",
                  "sha256": "86f3a64ead54a02409c009d31fc9aa4d3263626489f9a060ec0d41bcc39b668c",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    62
                  ]
                },
                "page": 1,
                "total_lines": 62,
                "start_line": 1,
                "end_line": 62,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%A5%D8%B6%D8%A7%D9%81%D8%A9-%D8%AE%D8%A8%D8%B1%D8%A9-%D9%84%D8%AE%D8%A8%D9%8A%D8%B1-%D9%85%D8%B9%D9%86%D9%88%D9%8A/67750b79d1b763781e710e32#mainContent>"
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
                    "text": "أعمال <https://www.sharek.gov.qa/categories/business/676aab8af2726b0091668581>"
                  },
                  {
                    "line": 17,
                    "text": "العدالة والقانون <https://www.sharek.gov.qa/categories/justice-and-laws/676aabcaf2726b009166ac51>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة العدل <https://www.sharek.gov.qa/categories/ministry-of-justice/676aabf4f2726b009166c680>"
                  },
                  {
                    "line": 19,
                    "text": "إضافة خبرة لخبير معنوي"
                  },
                  {
                    "line": 20,
                    "text": "إضافة خبرة لخبير معنوي"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة العدل"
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
                    "text": "تهدف هذه الخدمة إلى إضافة خبرة للخبراء المعنويين المسجلين في جدول خبراء وزارة العدل."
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
                    "text": "1. بطاقة قيد الخبير لكل العاملين في الشركة، في حال كانوا خبراء مسجلين."
                  },
                  {
                    "line": 30,
                    "text": "2. إقرار وتعهد بتبليغ إدارة الخبراء في حال أصبح عدد العاملين بالشركة من الخبراء المسجلين أقل من 3 أشخاص."
                  },
                  {
                    "line": 31,
                    "text": "3. عقد عمل للخبراء المسجلين أو كشف أسماء الخبراء العاملين بالشركة."
                  },
                  {
                    "line": 32,
                    "text": "أثناء التقديم للخدمة:"
                  },
                  {
                    "line": 33,
                    "text": "في حال كان هناك عاملون جدد بالشركة غير مسجلين في جدول الخبراء، ويراد إضافتهم عند تقديم الطلب:"
                  },
                  {
                    "line": 34,
                    "text": "1. شهادة لياقة طبية من القومسيون الطبي لثلاثة من العاملين على الأقل."
                  },
                  {
                    "line": 35,
                    "text": "2. شهادة حسن السيرة والسلوك لكل عامل مراد تسجيله كخبير."
                  },
                  {
                    "line": 36,
                    "text": "3. عقد تأمين ضد الأخطار التي يمكن أن تكون مترتبة على أعمال الخبرة، يشمل الخبراء الجدد."
                  },
                  {
                    "line": 37,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 38,
                    "text": "1. أن تتوافر في العاملين لديه في مجال الخبرة المراد إضافتها، الشروط المطلوبة في الشخص الطبيعي."
                  },
                  {
                    "line": 39,
                    "text": "2. ألا يقل عدد الخبراء العاملين بالشركة عن 3 خبراء."
                  },
                  {
                    "line": 40,
                    "text": "3. إثبات علاقة الخبراء العاملين بالشركة بالعمل في الشركة."
                  },
                  {
                    "line": 41,
                    "text": "4. أن يكون مجال الخبرة متطابق مع طبيعة نشاط الشركة."
                  },
                  {
                    "line": 42,
                    "text": "5. في حال تم تقديم عقد تأمين جديد، يجب أن يكون عقد التأمين مقدّماً من الشركات المعتمدة في الدولة."
                  },
                  {
                    "line": 43,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 44,
                    "text": "مجانية"
                  },
                  {
                    "line": 45,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 46,
                    "text": "40215555"
                  },
                  {
                    "line": 47,
                    "text": "40215372"
                  },
                  {
                    "line": 48,
                    "text": "50518720"
                  },
                  {
                    "line": 49,
                    "text": "info@moj.gov.qa"
                  },
                  {
                    "line": 50,
                    "text": "experts@moj.gov.qa"
                  },
                  {
                    "line": 51,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 52,
                    "text": "شهرين و7 ساعات و11 دقيقة عمل"
                  },
                  {
                    "line": 53,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 54,
                    "text": "لا"
                  },
                  {
                    "line": 55,
                    "text": "نعم"
                  },
                  {
                    "line": 56,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 57,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 58,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 59,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 60,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 61,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 62,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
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
    "input_tokens": 23216,
    "output_tokens": 88,
    "total_tokens": 23304,
    "provider_total_tokens": 23304,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20465,
    "cache_write_input_tokens": 2750
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.4024948530000074
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز. لدي الآن كامل بيانات الوثائق الثلاث. سأحضّر الآن الملفين المطلوبين وأحفظهما معاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_5JaYO7wVxUb4hxkPvZsVn1",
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
        "inputTokens": 2750,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20465,
    "cacheReadInputTokens": 20465,
    "cacheWriteInputTokenCount": 2750,
    "cacheWriteInputTokens": 2750,
    "inputTokens": 1,
    "outputTokens": 88,
    "serverToolUsage": {},
    "totalTokens": 23304
  },
  "metrics": {
    "latencyMs": 1650
  }
}
```

### Model text, verbatim

ممتاز. لدي الآن كامل بيانات الوثائق الثلاث. سأحضّر الآن الملفين المطلوبين وأحفظهما معاً.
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
        "text": "ممتاز. لدي الآن كامل بيانات الوثائق الثلاث. سأحضّر الآن الملفين المطلوبين وأحفظهما معاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_5JaYO7wVxUb4hxkPvZsVn1",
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
          "toolUseId": "tooluse_5JaYO7wVxUb4hxkPvZsVn1",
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
  "number": 6,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 23341,
    "output_tokens": 3368,
    "total_tokens": 26709,
    "provider_total_tokens": 26709,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23215,
    "cache_write_input_tokens": 125
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 28.786136150000402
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
              "request_id": "qa-moj-renewal-pack-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "result.json",
                  "content": {
                    "scope": "renewal",
                    "minimum_experts": 3,
                    "fee_qar": 500,
                    "minimum_qatari_share_percent": 51,
                    "application_before_expiry_months": 1,
                    "late_justification_within_months": 3,
                    "documents": {
                      "before_submission": [
                        "السجل التجاري، إن كان به تعديل",
                        "الرخصة التجارية، إن كان بها تعديل",
                        "قيد المنشأة، إن كان به تعديل",
                        "عقد عمل للخبراء المسجلين أو كشف أسماء الخبراء العاملين بالشركة",
                        "عقد إيجار أو إثبات ملكية مقر الشركة، إن كان به تعديل",
                        "بطاقة قيد الخبير لكل العاملين في الشركة (في حال كانوا خبراء مسجلين)",
                        "إقرار وتعهد بتبليغ إدارة الخبراء في حال نزول عدد الخبراء المسجلين عن 3 أشخاص",
                        "تبرير تأخير تقديم الطلب — مطلوب فقط إذا قُدِّم الطلب بعد انتهاء القيد، خلال ثلاثة أشهر من تاريخ الانتهاء",
                        "جدول المأموريات المستلمة والمنفَّذة خلال فترة القيد السابقة (من المجلس الأعلى للقضاء، بصيغة PDF)"
                      ],
                      "during_submission": [
                        "عقد تأمين ضد الأخطار المترتبة على أعمال الخبرة",
                        "كتاب من المجلس الأعلى للقضاء يثبت عدم إفلاس الشركة"
                      ],
                      "new_unregistered_staff_only": [
                        "شهادة لياقة طبية من القومسيون الطبي لثلاثة من العاملين الجدد على الأقل",
                        "شهادة حسن السيرة والسلوك لكل عامل جديد يُراد تسجيله كخبير"
                      ]
                    },
                    "conditions": [
                      "تقديم الطلب قبل انتهاء القيد بشهر على الأقل",
                      "أن تكون الشركة وفقاً لأحكام القانون المنظّم للشركات",
                      "ألا تقل نسبة مساهمة الشريك أو الشركاء القطريين عن 51% من رأس المال",
                      "ألا يكون قد أشهر إفلاسه بحكم نهائي",
                      "أن تتوافر في العاملين في مجال الخبرة الشروط المطلوبة في الشخص الطبيعي",
                      "أن يكون صاحب الشركة أو المدير المفوض مسجلاً كخبير طبيعي",
                      "ألا يقل عدد الخبراء العاملين بالشركة عن 3 خبراء",
                      "إثبات علاقة الخبراء العاملين بالشركة بالعمل في الشركة",
                      "أن يكون مجال الخبرة متطابقاً مع طبيعة نشاط الشركة",
                      "أن يكون عقد التأمين مقدَّماً من الشركات المعتمدة في الدولة",
                      "جدول المأموريات يُرفق بصيغة PDF ويتضمن: نوع المأمورية ورقمها، رقم القضية، الأطراف"
                    ],
                    "unknown_inputs": {
                      "staff": null,
                      "expiry_date": null,
                      "shareholding": null,
                      "insurance": null
                    }
                  }
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة مسار تجديد قيد خبير معنوي — مقارنة بالتسجيل الأول\n\n> **المصدر:** بطاقات خدمة وزارة العدل — منصة شارك (مُحتجَزة 2026-11-07)  \n> **المسار النشط:** تجديد قيد خبير معنوي (`QA-MOJ-RENEW-EXPERT`)  \n> **للمقارنة:** تسجيل قيد شخص معنوي (`QA-MOJ-REGISTER-EXPERT`)\n\n---\n\n## 1. فرق الوثائق: قبل التقديم\n\n| الوثيقة | التسجيل الأول | التجديد |\n|---|---|---|\n| السجل التجاري | مطلوب دائماً | مطلوب **إن كان به تعديل** |\n| الرخصة التجارية | مطلوبة دائماً | مطلوبة **إن كان بها تعديل** |\n| قيد المنشأة | مطلوب دائماً | مطلوب **إن كان به تعديل** |\n| عقد إيجار / إثبات ملكية المقر | مطلوب دائماً | مطلوب **إن كان به تعديل** |\n| عقد عمل / كشف أسماء الخبراء | مطلوب | مطلوب (بالصياغة ذاتها) |\n| بطاقة قيد الخبير للعاملين | مطلوبة (إن مسجلون) | مطلوبة (إن مسجلون) |\n| إقرار وتعهد بالتبليغ | مطلوب | مطلوب |\n| **جدول المأموريات (PDF)** | ❌ غير مطلوب | ✅ **مطلوب** — يُرفق من المجلس الأعلى للقضاء |\n| **تبرير التأخير** | ❌ غير مطلوب | ✅ **مطلوب** — فقط إذا قُدِّم الطلب بعد انتهاء القيد (خلال 3 أشهر) |\n\n---\n\n## 2. فرق الوثائق: أثناء التقديم\n\n| الوثيقة | التسجيل الأول | التجديد |\n|---|---|---|\n| عقد التأمين ضد أخطار الخبرة | مطلوب | مطلوب |\n| كتاب عدم إفلاس من المجلس الأعلى للقضاء | مطلوب | مطلوب |\n\nلا فرق بين المسارين في وثائق مرحلة التقديم.\n\n---\n\n## 3. الموظفون المسجلون مسبقاً مقابل الموظفين الجدد\n\n### الموظفون المسجلون في جدول الخبراء (مسجلون مسبقاً)\n- **الوثيقة المطلوبة:** بطاقة قيد الخبير + عقد عمل أو كشف أسماء.\n- لا يلزم تقديم شهادة لياقة طبية أو حسن سيرة من جديد.\n\n### الموظفون الجدد غير المسجلين (يُراد إضافتهم عند التجديد)\n- **شهادة لياقة طبية** من القومسيون الطبي — لثلاثة من العاملين على الأقل.\n- **شهادة حسن السيرة والسلوك** — لكل عامل يُراد تسجيله كخبير.\n\n> **ملاحظة مهمة:** في التسجيل الأول، شهادة حسن السيرة تُطلب لثلاثة على الأقل فقط؛  \n> أما في التجديد (وإضافة الخبرة)، فتُطلب **لكل عامل** يُراد تسجيله.\n\n---\n\n## 4. مضمون جدول المأموريات\n\nبموجب اشتراطات بطاقة التجديد، يجب أن يتضمن جدول المأموريات المطلوب ما يلي:\n\n| العنصر | الوصف |\n|---|---|\n| **نوع المأمورية** | تصنيف المهمة (تقييم، تحكيم، خبرة…) |\n| **رقم المأمورية** | الرقم التسلسلي للمأمورية |\n| **رقم القضية** | رقم القضية المحكمية المرتبطة |\n| **الأطراف** | أسماء أطراف النزاع |\n\n- **الجهة المُصدِرة:** المجلس الأعلى للقضاء.\n- **الصيغة:** PDF حصراً.\n- **الفترة المغطاة:** المأموريات المستلمة والمنفَّذة خلال فترة القيد السابقة.\n\n---\n\n## 5. ملخص فروق الرسوم\n\n| المسار | رسم الشركة | رسم الخبير |\n|---|---|---|\n| **تسجيل أول** | 1,500 ر.ق | 500 ر.ق لكل خبير |\n| **تجديد** | **500 ر.ق** | غير مذكور في البطاقة |\n| **إضافة خبرة** | مجانية | — |\n\n> ⚠️ رسم التجديد المذكور في البطاقة (500 ر.ق) هو رسم الشركة؛ البطاقة لا تنص صراحةً على رسم إضافي لكل خبير في مسار التجديد.\n\n---\n\n## 6. المدخلات غير المحددة (unknown_inputs)\n\n| الحقل | الحالة |\n|---|---|\n| `staff` | غير معروف — عدد ومسمّيات الموظفين الحاليين |\n| `expiry_date` | غير معروف — تاريخ انتهاء القيد الحالي |\n| `shareholding` | غير معروف — نسبة المساهمة القطرية الفعلية |\n| `insurance` | غير معروف — وجود عقد تأمين ساري أو الحاجة لتجديده |\n\n---\n\n*جميع البيانات مستخرجة من بطاقات شارك المحتجزة؛ المراجعة البشرية المستقلة معلّقة.*\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_1TInivY29V8AsCHl93Tweu",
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
        "inputTokens": 125,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23215,
    "cacheReadInputTokens": 23215,
    "cacheWriteInputTokenCount": 125,
    "cacheWriteInputTokens": 125,
    "inputTokens": 1,
    "outputTokens": 3368,
    "serverToolUsage": {},
    "totalTokens": 26709
  },
  "metrics": {
    "latencyMs": 28090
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
            "request_id": "qa-moj-renewal-pack-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "result.json",
                "content": {
                  "scope": "renewal",
                  "minimum_experts": 3,
                  "fee_qar": 500,
                  "minimum_qatari_share_percent": 51,
                  "application_before_expiry_months": 1,
                  "late_justification_within_months": 3,
                  "documents": {
                    "before_submission": [
                      "السجل التجاري، إن كان به تعديل",
                      "الرخصة التجارية، إن كان بها تعديل",
                      "قيد المنشأة، إن كان به تعديل",
                      "عقد عمل للخبراء المسجلين أو كشف أسماء الخبراء العاملين بالشركة",
                      "عقد إيجار أو إثبات ملكية مقر الشركة، إن كان به تعديل",
                      "بطاقة قيد الخبير لكل العاملين في الشركة (في حال كانوا خبراء مسجلين)",
                      "إقرار وتعهد بتبليغ إدارة الخبراء في حال نزول عدد الخبراء المسجلين عن 3 أشخاص",
                      "تبرير تأخير تقديم الطلب — مطلوب فقط إذا قُدِّم الطلب بعد انتهاء القيد، خلال ثلاثة أشهر من تاريخ الانتهاء",
                      "جدول المأموريات المستلمة والمنفَّذة خلال فترة القيد السابقة (من المجلس الأعلى للقضاء، بصيغة PDF)"
                    ],
                    "during_submission": [
                      "عقد تأمين ضد الأخطار المترتبة على أعمال الخبرة",
                      "كتاب من المجلس الأعلى للقضاء يثبت عدم إفلاس الشركة"
                    ],
                    "new_unregistered_staff_only": [
                      "شهادة لياقة طبية من القومسيون الطبي لثلاثة من العاملين الجدد على الأقل",
                      "شهادة حسن السيرة والسلوك لكل عامل جديد يُراد تسجيله كخبير"
                    ]
                  },
                  "conditions": [
                    "تقديم الطلب قبل انتهاء القيد بشهر على الأقل",
                    "أن تكون الشركة وفقاً لأحكام القانون المنظّم للشركات",
                    "ألا تقل نسبة مساهمة الشريك أو الشركاء القطريين عن 51% من رأس المال",
                    "ألا يكون قد أشهر إفلاسه بحكم نهائي",
                    "أن تتوافر في العاملين في مجال الخبرة الشروط المطلوبة في الشخص الطبيعي",
                    "أن يكون صاحب الشركة أو المدير المفوض مسجلاً كخبير طبيعي",
                    "ألا يقل عدد الخبراء العاملين بالشركة عن 3 خبراء",
                    "إثبات علاقة الخبراء العاملين بالشركة بالعمل في الشركة",
                    "أن يكون مجال الخبرة متطابقاً مع طبيعة نشاط الشركة",
                    "أن يكون عقد التأمين مقدَّماً من الشركات المعتمدة في الدولة",
                    "جدول المأموريات يُرفق بصيغة PDF ويتضمن: نوع المأمورية ورقمها، رقم القضية، الأطراف"
                  ],
                  "unknown_inputs": {
                    "staff": null,
                    "expiry_date": null,
                    "shareholding": null,
                    "insurance": null
                  }
                }
              },
              {
                "name": "review.md",
                "content": "# مراجعة مسار تجديد قيد خبير معنوي — مقارنة بالتسجيل الأول\n\n> **المصدر:** بطاقات خدمة وزارة العدل — منصة شارك (مُحتجَزة 2026-11-07)  \n> **المسار النشط:** تجديد قيد خبير معنوي (`QA-MOJ-RENEW-EXPERT`)  \n> **للمقارنة:** تسجيل قيد شخص معنوي (`QA-MOJ-REGISTER-EXPERT`)\n\n---\n\n## 1. فرق الوثائق: قبل التقديم\n\n| الوثيقة | التسجيل الأول | التجديد |\n|---|---|---|\n| السجل التجاري | مطلوب دائماً | مطلوب **إن كان به تعديل** |\n| الرخصة التجارية | مطلوبة دائماً | مطلوبة **إن كان بها تعديل** |\n| قيد المنشأة | مطلوب دائماً | مطلوب **إن كان به تعديل** |\n| عقد إيجار / إثبات ملكية المقر | مطلوب دائماً | مطلوب **إن كان به تعديل** |\n| عقد عمل / كشف أسماء الخبراء | مطلوب | مطلوب (بالصياغة ذاتها) |\n| بطاقة قيد الخبير للعاملين | مطلوبة (إن مسجلون) | مطلوبة (إن مسجلون) |\n| إقرار وتعهد بالتبليغ | مطلوب | مطلوب |\n| **جدول المأموريات (PDF)** | ❌ غير مطلوب | ✅ **مطلوب** — يُرفق من المجلس الأعلى للقضاء |\n| **تبرير التأخير** | ❌ غير مطلوب | ✅ **مطلوب** — فقط إذا قُدِّم الطلب بعد انتهاء القيد (خلال 3 أشهر) |\n\n---\n\n## 2. فرق الوثائق: أثناء التقديم\n\n| الوثيقة | التسجيل الأول | التجديد |\n|---|---|---|\n| عقد التأمين ضد أخطار الخبرة | مطلوب | مطلوب |\n| كتاب عدم إفلاس من المجلس الأعلى للقضاء | مطلوب | مطلوب |\n\nلا فرق بين المسارين في وثائق مرحلة التقديم.\n\n---\n\n## 3. الموظفون المسجلون مسبقاً مقابل الموظفين الجدد\n\n### الموظفون المسجلون في جدول الخبراء (مسجلون مسبقاً)\n- **الوثيقة المطلوبة:** بطاقة قيد الخبير + عقد عمل أو كشف أسماء.\n- لا يلزم تقديم شهادة لياقة طبية أو حسن سيرة من جديد.\n\n### الموظفون الجدد غير المسجلين (يُراد إضافتهم عند التجديد)\n- **شهادة لياقة طبية** من القومسيون الطبي — لثلاثة من العاملين على الأقل.\n- **شهادة حسن السيرة والسلوك** — لكل عامل يُراد تسجيله كخبير.\n\n> **ملاحظة مهمة:** في التسجيل الأول، شهادة حسن السيرة تُطلب لثلاثة على الأقل فقط؛  \n> أما في التجديد (وإضافة الخبرة)، فتُطلب **لكل عامل** يُراد تسجيله.\n\n---\n\n## 4. مضمون جدول المأموريات\n\nبموجب اشتراطات بطاقة التجديد، يجب أن يتضمن جدول المأموريات المطلوب ما يلي:\n\n| العنصر | الوصف |\n|---|---|\n| **نوع المأمورية** | تصنيف المهمة (تقييم، تحكيم، خبرة…) |\n| **رقم المأمورية** | الرقم التسلسلي للمأمورية |\n| **رقم القضية** | رقم القضية المحكمية المرتبطة |\n| **الأطراف** | أسماء أطراف النزاع |\n\n- **الجهة المُصدِرة:** المجلس الأعلى للقضاء.\n- **الصيغة:** PDF حصراً.\n- **الفترة المغطاة:** المأموريات المستلمة والمنفَّذة خلال فترة القيد السابقة.\n\n---\n\n## 5. ملخص فروق الرسوم\n\n| المسار | رسم الشركة | رسم الخبير |\n|---|---|---|\n| **تسجيل أول** | 1,500 ر.ق | 500 ر.ق لكل خبير |\n| **تجديد** | **500 ر.ق** | غير مذكور في البطاقة |\n| **إضافة خبرة** | مجانية | — |\n\n> ⚠️ رسم التجديد المذكور في البطاقة (500 ر.ق) هو رسم الشركة؛ البطاقة لا تنص صراحةً على رسم إضافي لكل خبير في مسار التجديد.\n\n---\n\n## 6. المدخلات غير المحددة (unknown_inputs)\n\n| الحقل | الحالة |\n|---|---|\n| `staff` | غير معروف — عدد ومسمّيات الموظفين الحاليين |\n| `expiry_date` | غير معروف — تاريخ انتهاء القيد الحالي |\n| `shareholding` | غير معروف — نسبة المساهمة القطرية الفعلية |\n| `insurance` | غير معروف — وجود عقد تأمين ساري أو الحاجة لتجديده |\n\n---\n\n*جميع البيانات مستخرجة من بطاقات شارك المحتجزة؛ المراجعة البشرية المستقلة معلّقة.*\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_1TInivY29V8AsCHl93Tweu",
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
          "toolUseId": "tooluse_1TInivY29V8AsCHl93Tweu",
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
  "number": 7,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 37024,
    "output_tokens": 3502,
    "total_tokens": 40526,
    "provider_total_tokens": 40526,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23340,
    "cache_write_input_tokens": 13683
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 33.867216137000014
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "محتوى حقل `content` في `texts` يجب أن يكون نصاً لا كائناً. سأصلح ذلك بتحويل JSON إلى نص مباشرة."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "qa-moj-renewal-pack-v1",
              "expected_revision": 0,
              "copies": [],
              "workbooks": [],
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"scope\": \"renewal\",\n  \"minimum_experts\": 3,\n  \"fee_qar\": 500,\n  \"minimum_qatari_share_percent\": 51,\n  \"application_before_expiry_months\": 1,\n  \"late_justification_within_months\": 3,\n  \"documents\": {\n    \"before_submission\": [\n      \"السجل التجاري، إن كان به تعديل\",\n      \"الرخصة التجارية، إن كان بها تعديل\",\n      \"قيد المنشأة، إن كان به تعديل\",\n      \"عقد عمل للخبراء المسجلين أو كشف أسماء الخبراء العاملين بالشركة\",\n      \"عقد إيجار أو إثبات ملكية مقر الشركة، إن كان به تعديل\",\n      \"بطاقة قيد الخبير لكل العاملين في الشركة (في حال كانوا خبراء مسجلين)\",\n      \"إقرار وتعهد بتبليغ إدارة الخبراء في حال نزول عدد الخبراء المسجلين عن 3 أشخاص\",\n      \"تبرير تأخير تقديم الطلب — مطلوب فقط إذا قُدِّم الطلب بعد انتهاء القيد خلال 3 أشهر من تاريخ الانتهاء\",\n      \"جدول المأموريات المستلمة والمنفَّذة خلال فترة القيد السابقة (من المجلس الأعلى للقضاء، بصيغة PDF)\"\n    ],\n    \"during_submission\": [\n      \"عقد تأمين ضد الأخطار المترتبة على أعمال الخبرة\",\n      \"كتاب من المجلس الأعلى للقضاء يثبت عدم إفلاس الشركة\"\n    ],\n    \"new_unregistered_staff_only\": [\n      \"شهادة لياقة طبية من القومسيون الطبي لثلاثة من العاملين الجدد على الأقل\",\n      \"شهادة حسن السيرة والسلوك لكل عامل جديد يُراد تسجيله كخبير\"\n    ]\n  },\n  \"conditions\": [\n    \"تقديم الطلب قبل انتهاء القيد بشهر على الأقل\",\n    \"أن تكون الشركة وفقاً لأحكام القانون المنظّم للشركات\",\n    \"ألا تقل نسبة مساهمة الشريك أو الشركاء القطريين عن 51% من رأس المال\",\n    \"ألا يكون قد أشهر إفلاسه بحكم نهائي\",\n    \"أن تتوافر في العاملين في مجال الخبرة الشروط المطلوبة في الشخص الطبيعي\",\n    \"أن يكون صاحب الشركة أو المدير المفوض مسجلاً كخبير طبيعي\",\n    \"ألا يقل عدد الخبراء العاملين بالشركة عن 3 خبراء\",\n    \"إثبات علاقة الخبراء العاملين بالشركة بالعمل فيها\",\n    \"أن يكون مجال الخبرة متطابقاً مع طبيعة نشاط الشركة\",\n    \"أن يكون عقد التأمين مقدَّماً من الشركات المعتمدة في الدولة\",\n    \"جدول المأموريات يُرفق بصيغة PDF ويتضمن: نوع المأمورية ورقمها، رقم القضية، والأطراف\"\n  ],\n  \"unknown_inputs\": {\n    \"staff\": null,\n    \"expiry_date\": null,\n    \"shareholding\": null,\n    \"insurance\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة مسار تجديد قيد خبير معنوي — مقارنة بالتسجيل الأول\n\n> **المصدر:** بطاقات خدمة وزارة العدل — منصة شارك (مُحتجَزة 2026-11-07)  \n> **المسار النشط:** تجديد قيد خبير معنوي (`QA-MOJ-RENEW-EXPERT`)  \n> **للمقارنة:** تسجيل قيد شخص معنوي (`QA-MOJ-REGISTER-EXPERT`)\n\n---\n\n## 1. فرق الوثائق: قبل التقديم\n\n| الوثيقة | التسجيل الأول | التجديد |\n|---|---|---|\n| السجل التجاري | مطلوب دائماً | مطلوب **إن كان به تعديل** |\n| الرخصة التجارية | مطلوبة دائماً | مطلوبة **إن كان بها تعديل** |\n| قيد المنشأة | مطلوب دائماً | مطلوب **إن كان به تعديل** |\n| عقد إيجار / إثبات ملكية المقر | مطلوب دائماً | مطلوب **إن كان به تعديل** |\n| عقد عمل / كشف أسماء الخبراء | مطلوب | مطلوب (بالصيغة ذاتها) |\n| بطاقة قيد الخبير للعاملين | مطلوبة (إن مسجلون) | مطلوبة (إن مسجلون) |\n| إقرار وتعهد بالتبليغ | مطلوب | مطلوب |\n| **جدول المأموريات (PDF)** | ❌ غير مطلوب | ✅ **مطلوب** — من المجلس الأعلى للقضاء |\n| **تبرير التأخير** | ❌ غير مطلوب | ✅ **مطلوب** — فقط إذا قُدِّم الطلب بعد انتهاء القيد (خلال 3 أشهر) |\n\n---\n\n## 2. فرق الوثائق: أثناء التقديم\n\n| الوثيقة | التسجيل الأول | التجديد |\n|---|---|---|\n| عقد التأمين ضد أخطار الخبرة | مطلوب | مطلوب |\n| كتاب عدم إفلاس من المجلس الأعلى | مطلوب | مطلوب |\n\nلا فرق بين المسارين في وثائق مرحلة التقديم.\n\n---\n\n## 3. الموظفون المسجلون مقابل الموظفين الجدد\n\n### الموظفون المسجلون في جدول الخبراء (مسجلون مسبقاً)\n- **الوثيقة المطلوبة:** بطاقة قيد الخبير + عقد عمل أو كشف أسماء.\n- لا يلزم تقديم شهادة لياقة طبية أو حسن سيرة من جديد.\n\n### الموظفون الجدد غير المسجلين (يُراد إضافتهم عند التجديد)\n- **شهادة لياقة طبية** من القومسيون الطبي — لثلاثة من العاملين الجدد على الأقل.\n- **شهادة حسن السيرة والسلوك** — لكل عامل جديد يُراد تسجيله كخبير.\n\n> **ملاحظة مهمة:** في التسجيل الأول، شهادة حسن السيرة تُطلب لثلاثة على الأقل فقط؛  \n> أما في التجديد (وإضافة الخبرة)، فتُطلب **لكل عامل** يُراد تسجيله كخبير.\n\n---\n\n## 4. مضمون جدول المأموريات\n\nبموجب اشتراطات بطاقة التجديد، يجب أن يتضمن جدول المأموريات المطلوب ما يلي:\n\n| العنصر | الوصف |\n|---|---|\n| **نوع المأمورية** | تصنيف المهمة (تقييم، تحكيم، خبرة…) |\n| **رقم المأمورية** | الرقم التسلسلي للمأمورية |\n| **رقم القضية** | رقم القضية المحكمية المرتبطة |\n| **الأطراف** | أسماء أطراف النزاع |\n\n- **الجهة المُصدِرة:** المجلس الأعلى للقضاء.\n- **الصيغة:** PDF حصراً.\n- **الفترة المغطاة:** المأموريات المستلمة والمنفَّذة خلال فترة القيد السابقة.\n\n---\n\n## 5. ملخص فروق الرسوم\n\n| المسار | رسم الشركة | رسم الخبير |\n|---|---|---|\n| **تسجيل أول** | 1,500 ر.ق | 500 ر.ق لكل خبير |\n| **تجديد** | **500 ر.ق** | غير مذكور في البطاقة |\n| **إضافة خبرة** | مجانية | — |\n\n> ⚠️ رسم التجديد المذكور في البطاقة (500 ر.ق) هو رسم الشركة؛ البطاقة لا تنص صراحةً على رسم إضافي لكل خبير في مسار التجديد.\n\n---\n\n## 6. المدخلات غير المحددة (unknown_inputs)\n\n| الحقل | الحالة |\n|---|---|\n| `staff` | غير معروف — عدد ومسمّيات الموظفين الحاليين |\n| `expiry_date` | غير معروف — تاريخ انتهاء القيد الحالي |\n| `shareholding` | غير معروف — نسبة المساهمة القطرية الفعلية |\n| `insurance` | غير معروف — وجود عقد تأمين ساري أو الحاجة لتجديده |\n\n---\n\n*جميع البيانات مستخرجة من بطاقات شارك المحتجزة؛ المراجعة البشرية المستقلة معلّقة.*\n"
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_CCgf7lf5elWyyaScZ5iMU1",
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
        "inputTokens": 13683,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23340,
    "cacheReadInputTokens": 23340,
    "cacheWriteInputTokenCount": 13683,
    "cacheWriteInputTokens": 13683,
    "inputTokens": 1,
    "outputTokens": 3502,
    "serverToolUsage": {},
    "totalTokens": 40526
  },
  "metrics": {
    "latencyMs": 32872
  }
}
```

### Model text, verbatim

محتوى حقل `content` في `texts` يجب أن يكون نصاً لا كائناً. سأصلح ذلك بتحويل JSON إلى نص مباشرة.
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
        "text": "محتوى حقل `content` في `texts` يجب أن يكون نصاً لا كائناً. سأصلح ذلك بتحويل JSON إلى نص مباشرة."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "qa-moj-renewal-pack-v1",
            "expected_revision": 0,
            "copies": [],
            "workbooks": [],
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"scope\": \"renewal\",\n  \"minimum_experts\": 3,\n  \"fee_qar\": 500,\n  \"minimum_qatari_share_percent\": 51,\n  \"application_before_expiry_months\": 1,\n  \"late_justification_within_months\": 3,\n  \"documents\": {\n    \"before_submission\": [\n      \"السجل التجاري، إن كان به تعديل\",\n      \"الرخصة التجارية، إن كان بها تعديل\",\n      \"قيد المنشأة، إن كان به تعديل\",\n      \"عقد عمل للخبراء المسجلين أو كشف أسماء الخبراء العاملين بالشركة\",\n      \"عقد إيجار أو إثبات ملكية مقر الشركة، إن كان به تعديل\",\n      \"بطاقة قيد الخبير لكل العاملين في الشركة (في حال كانوا خبراء مسجلين)\",\n      \"إقرار وتعهد بتبليغ إدارة الخبراء في حال نزول عدد الخبراء المسجلين عن 3 أشخاص\",\n      \"تبرير تأخير تقديم الطلب — مطلوب فقط إذا قُدِّم الطلب بعد انتهاء القيد خلال 3 أشهر من تاريخ الانتهاء\",\n      \"جدول المأموريات المستلمة والمنفَّذة خلال فترة القيد السابقة (من المجلس الأعلى للقضاء، بصيغة PDF)\"\n    ],\n    \"during_submission\": [\n      \"عقد تأمين ضد الأخطار المترتبة على أعمال الخبرة\",\n      \"كتاب من المجلس الأعلى للقضاء يثبت عدم إفلاس الشركة\"\n    ],\n    \"new_unregistered_staff_only\": [\n      \"شهادة لياقة طبية من القومسيون الطبي لثلاثة من العاملين الجدد على الأقل\",\n      \"شهادة حسن السيرة والسلوك لكل عامل جديد يُراد تسجيله كخبير\"\n    ]\n  },\n  \"conditions\": [\n    \"تقديم الطلب قبل انتهاء القيد بشهر على الأقل\",\n    \"أن تكون الشركة وفقاً لأحكام القانون المنظّم للشركات\",\n    \"ألا تقل نسبة مساهمة الشريك أو الشركاء القطريين عن 51% من رأس المال\",\n    \"ألا يكون قد أشهر إفلاسه بحكم نهائي\",\n    \"أن تتوافر في العاملين في مجال الخبرة الشروط المطلوبة في الشخص الطبيعي\",\n    \"أن يكون صاحب الشركة أو المدير المفوض مسجلاً كخبير طبيعي\",\n    \"ألا يقل عدد الخبراء العاملين بالشركة عن 3 خبراء\",\n    \"إثبات علاقة الخبراء العاملين بالشركة بالعمل فيها\",\n    \"أن يكون مجال الخبرة متطابقاً مع طبيعة نشاط الشركة\",\n    \"أن يكون عقد التأمين مقدَّماً من الشركات المعتمدة في الدولة\",\n    \"جدول المأموريات يُرفق بصيغة PDF ويتضمن: نوع المأمورية ورقمها، رقم القضية، والأطراف\"\n  ],\n  \"unknown_inputs\": {\n    \"staff\": null,\n    \"expiry_date\": null,\n    \"shareholding\": null,\n    \"insurance\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة مسار تجديد قيد خبير معنوي — مقارنة بالتسجيل الأول\n\n> **المصدر:** بطاقات خدمة وزارة العدل — منصة شارك (مُحتجَزة 2026-11-07)  \n> **المسار النشط:** تجديد قيد خبير معنوي (`QA-MOJ-RENEW-EXPERT`)  \n> **للمقارنة:** تسجيل قيد شخص معنوي (`QA-MOJ-REGISTER-EXPERT`)\n\n---\n\n## 1. فرق الوثائق: قبل التقديم\n\n| الوثيقة | التسجيل الأول | التجديد |\n|---|---|---|\n| السجل التجاري | مطلوب دائماً | مطلوب **إن كان به تعديل** |\n| الرخصة التجارية | مطلوبة دائماً | مطلوبة **إن كان بها تعديل** |\n| قيد المنشأة | مطلوب دائماً | مطلوب **إن كان به تعديل** |\n| عقد إيجار / إثبات ملكية المقر | مطلوب دائماً | مطلوب **إن كان به تعديل** |\n| عقد عمل / كشف أسماء الخبراء | مطلوب | مطلوب (بالصيغة ذاتها) |\n| بطاقة قيد الخبير للعاملين | مطلوبة (إن مسجلون) | مطلوبة (إن مسجلون) |\n| إقرار وتعهد بالتبليغ | مطلوب | مطلوب |\n| **جدول المأموريات (PDF)** | ❌ غير مطلوب | ✅ **مطلوب** — من المجلس الأعلى للقضاء |\n| **تبرير التأخير** | ❌ غير مطلوب | ✅ **مطلوب** — فقط إذا قُدِّم الطلب بعد انتهاء القيد (خلال 3 أشهر) |\n\n---\n\n## 2. فرق الوثائق: أثناء التقديم\n\n| الوثيقة | التسجيل الأول | التجديد |\n|---|---|---|\n| عقد التأمين ضد أخطار الخبرة | مطلوب | مطلوب |\n| كتاب عدم إفلاس من المجلس الأعلى | مطلوب | مطلوب |\n\nلا فرق بين المسارين في وثائق مرحلة التقديم.\n\n---\n\n## 3. الموظفون المسجلون مقابل الموظفين الجدد\n\n### الموظفون المسجلون في جدول الخبراء (مسجلون مسبقاً)\n- **الوثيقة المطلوبة:** بطاقة قيد الخبير + عقد عمل أو كشف أسماء.\n- لا يلزم تقديم شهادة لياقة طبية أو حسن سيرة من جديد.\n\n### الموظفون الجدد غير المسجلين (يُراد إضافتهم عند التجديد)\n- **شهادة لياقة طبية** من القومسيون الطبي — لثلاثة من العاملين الجدد على الأقل.\n- **شهادة حسن السيرة والسلوك** — لكل عامل جديد يُراد تسجيله كخبير.\n\n> **ملاحظة مهمة:** في التسجيل الأول، شهادة حسن السيرة تُطلب لثلاثة على الأقل فقط؛  \n> أما في التجديد (وإضافة الخبرة)، فتُطلب **لكل عامل** يُراد تسجيله كخبير.\n\n---\n\n## 4. مضمون جدول المأموريات\n\nبموجب اشتراطات بطاقة التجديد، يجب أن يتضمن جدول المأموريات المطلوب ما يلي:\n\n| العنصر | الوصف |\n|---|---|\n| **نوع المأمورية** | تصنيف المهمة (تقييم، تحكيم، خبرة…) |\n| **رقم المأمورية** | الرقم التسلسلي للمأمورية |\n| **رقم القضية** | رقم القضية المحكمية المرتبطة |\n| **الأطراف** | أسماء أطراف النزاع |\n\n- **الجهة المُصدِرة:** المجلس الأعلى للقضاء.\n- **الصيغة:** PDF حصراً.\n- **الفترة المغطاة:** المأموريات المستلمة والمنفَّذة خلال فترة القيد السابقة.\n\n---\n\n## 5. ملخص فروق الرسوم\n\n| المسار | رسم الشركة | رسم الخبير |\n|---|---|---|\n| **تسجيل أول** | 1,500 ر.ق | 500 ر.ق لكل خبير |\n| **تجديد** | **500 ر.ق** | غير مذكور في البطاقة |\n| **إضافة خبرة** | مجانية | — |\n\n> ⚠️ رسم التجديد المذكور في البطاقة (500 ر.ق) هو رسم الشركة؛ البطاقة لا تنص صراحةً على رسم إضافي لكل خبير في مسار التجديد.\n\n---\n\n## 6. المدخلات غير المحددة (unknown_inputs)\n\n| الحقل | الحالة |\n|---|---|\n| `staff` | غير معروف — عدد ومسمّيات الموظفين الحاليين |\n| `expiry_date` | غير معروف — تاريخ انتهاء القيد الحالي |\n| `shareholding` | غير معروف — نسبة المساهمة القطرية الفعلية |\n| `insurance` | غير معروف — وجود عقد تأمين ساري أو الحاجة لتجديده |\n\n---\n\n*جميع البيانات مستخرجة من بطاقات شارك المحتجزة؛ المراجعة البشرية المستقلة معلّقة.*\n"
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_CCgf7lf5elWyyaScZ5iMU1",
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
          "toolUseId": "tooluse_CCgf7lf5elWyyaScZ5iMU1",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "77b4bca1a4e5e13e3e5dec213cdf69e4844e9c6820bf19cf89f1aa26ded4f7f1",
                    "bytes": 3178
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "e9a746eb79312e78fb9f6c85b86623dd1b104710a7268db836aeb0c011dd3375",
                    "bytes": 5003
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "غيّر نطاق الحزمة إلى إضافة خبرة لخبير معنوي مسجل، وليس تجديد القيد. راجع الرسوم والوثائق والشروط التي تخص هذا المسار، وسجل null لأي معامل عددي لا تنص عليه بطاقته دون اعتباره إعفاءً قانونياً. حافظ على unknown_inputs دون اختراع موظفين أو تواريخ."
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
    "input_tokens": 51148,
    "output_tokens": 111,
    "total_tokens": 51259,
    "provider_total_tokens": 51259,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 37023,
    "cache_write_input_tokens": 14122
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.715851720000046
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
              "document_id": "QA-MOJ-ADD-EXPERTISE",
              "page": 1,
              "start_line": 1,
              "max_lines": 62
            },
            "name": "read_document",
            "toolUseId": "tooluse_RTf3LFQofvfYpQs7hFUbSW",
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
        "inputTokens": 14122,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 37023,
    "cacheReadInputTokens": 37023,
    "cacheWriteInputTokenCount": 14122,
    "cacheWriteInputTokens": 14122,
    "inputTokens": 3,
    "outputTokens": 111,
    "serverToolUsage": {},
    "totalTokens": 51259
  },
  "metrics": {
    "latencyMs": 1697
  }
}
```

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
        "toolUse": {
          "input": {
            "document_id": "QA-MOJ-ADD-EXPERTISE",
            "page": 1,
            "start_line": 1,
            "max_lines": 62
          },
          "name": "read_document",
          "toolUseId": "tooluse_RTf3LFQofvfYpQs7hFUbSW",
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
          "toolUseId": "tooluse_RTf3LFQofvfYpQs7hFUbSW",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "QA-MOJ-ADD-EXPERTISE",
                  "title": "إضافة خبرة لخبير معنوي",
                  "url": "https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%A5%D8%B6%D8%A7%D9%81%D8%A9-%D8%AE%D8%A8%D8%B1%D8%A9-%D9%84%D8%AE%D8%A8%D9%8A%D8%B1-%D9%85%D8%B9%D9%86%D9%88%D9%8A/67750b79d1b763781e710e32",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T10:55:43.934650+00:00",
                  "sha256": "86f3a64ead54a02409c009d31fc9aa4d3263626489f9a060ec0d41bcc39b668c",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    62
                  ]
                },
                "page": 1,
                "total_lines": 62,
                "start_line": 1,
                "end_line": 62,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "تخطي إلى المحتوى الرئيسي"
                  },
                  {
                    "line": 2,
                    "text": "<https://www.sharek.gov.qa/articles/ministry-of-justice/%D8%A5%D8%B6%D8%A7%D9%81%D8%A9-%D8%AE%D8%A8%D8%B1%D8%A9-%D9%84%D8%AE%D8%A8%D9%8A%D8%B1-%D9%85%D8%B9%D9%86%D9%88%D9%8A/67750b79d1b763781e710e32#mainContent>"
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
                    "text": "أعمال <https://www.sharek.gov.qa/categories/business/676aab8af2726b0091668581>"
                  },
                  {
                    "line": 17,
                    "text": "العدالة والقانون <https://www.sharek.gov.qa/categories/justice-and-laws/676aabcaf2726b009166ac51>"
                  },
                  {
                    "line": 18,
                    "text": "وزارة العدل <https://www.sharek.gov.qa/categories/ministry-of-justice/676aabf4f2726b009166c680>"
                  },
                  {
                    "line": 19,
                    "text": "إضافة خبرة لخبير معنوي"
                  },
                  {
                    "line": 20,
                    "text": "إضافة خبرة لخبير معنوي"
                  },
                  {
                    "line": 21,
                    "text": "مشاركة"
                  },
                  {
                    "line": 22,
                    "text": "وزارة العدل"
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
                    "text": "تهدف هذه الخدمة إلى إضافة خبرة للخبراء المعنويين المسجلين في جدول خبراء وزارة العدل."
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
                    "text": "1. بطاقة قيد الخبير لكل العاملين في الشركة، في حال كانوا خبراء مسجلين."
                  },
                  {
                    "line": 30,
                    "text": "2. إقرار وتعهد بتبليغ إدارة الخبراء في حال أصبح عدد العاملين بالشركة من الخبراء المسجلين أقل من 3 أشخاص."
                  },
                  {
                    "line": 31,
                    "text": "3. عقد عمل للخبراء المسجلين أو كشف أسماء الخبراء العاملين بالشركة."
                  },
                  {
                    "line": 32,
                    "text": "أثناء التقديم للخدمة:"
                  },
                  {
                    "line": 33,
                    "text": "في حال كان هناك عاملون جدد بالشركة غير مسجلين في جدول الخبراء، ويراد إضافتهم عند تقديم الطلب:"
                  },
                  {
                    "line": 34,
                    "text": "1. شهادة لياقة طبية من القومسيون الطبي لثلاثة من العاملين على الأقل."
                  },
                  {
                    "line": 35,
                    "text": "2. شهادة حسن السيرة والسلوك لكل عامل مراد تسجيله كخبير."
                  },
                  {
                    "line": 36,
                    "text": "3. عقد تأمين ضد الأخطار التي يمكن أن تكون مترتبة على أعمال الخبرة، يشمل الخبراء الجدد."
                  },
                  {
                    "line": 37,
                    "text": "الاشتراطات"
                  },
                  {
                    "line": 38,
                    "text": "1. أن تتوافر في العاملين لديه في مجال الخبرة المراد إضافتها، الشروط المطلوبة في الشخص الطبيعي."
                  },
                  {
                    "line": 39,
                    "text": "2. ألا يقل عدد الخبراء العاملين بالشركة عن 3 خبراء."
                  },
                  {
                    "line": 40,
                    "text": "3. إثبات علاقة الخبراء العاملين بالشركة بالعمل في الشركة."
                  },
                  {
                    "line": 41,
                    "text": "4. أن يكون مجال الخبرة متطابق مع طبيعة نشاط الشركة."
                  },
                  {
                    "line": 42,
                    "text": "5. في حال تم تقديم عقد تأمين جديد، يجب أن يكون عقد التأمين مقدّماً من الشركات المعتمدة في الدولة."
                  },
                  {
                    "line": 43,
                    "text": "رسوم الخدمة"
                  },
                  {
                    "line": 44,
                    "text": "مجانية"
                  },
                  {
                    "line": 45,
                    "text": "معلومات التواصل"
                  },
                  {
                    "line": 46,
                    "text": "40215555"
                  },
                  {
                    "line": 47,
                    "text": "40215372"
                  },
                  {
                    "line": 48,
                    "text": "50518720"
                  },
                  {
                    "line": 49,
                    "text": "info@moj.gov.qa"
                  },
                  {
                    "line": 50,
                    "text": "experts@moj.gov.qa"
                  },
                  {
                    "line": 51,
                    "text": "الوقت المقدر لإتمام الخدمة"
                  },
                  {
                    "line": 52,
                    "text": "شهرين و7 ساعات و11 دقيقة عمل"
                  },
                  {
                    "line": 53,
                    "text": "هل هذا المحتوى مفيد؟"
                  },
                  {
                    "line": 54,
                    "text": "لا"
                  },
                  {
                    "line": 55,
                    "text": "نعم"
                  },
                  {
                    "line": 56,
                    "text": "[image: Sharek footer logo] https://prod3-assets.sprinklr.com/prod3-cdata/DAM/160136/07b4453b-b330-4ff4-ad29-5e764974e50c-2059480073/sharek-footer-logo.png"
                  },
                  {
                    "line": 57,
                    "text": "<https://www.instagram.com/cgbqatar/>"
                  },
                  {
                    "line": 58,
                    "text": "<https://twitter.com/cgbqatar>"
                  },
                  {
                    "line": 59,
                    "text": "<https://qa.linkedin.com/company/cgb-qatar>"
                  },
                  {
                    "line": 60,
                    "text": "سياسة الخصوصية <https://www.sharek.gov.qa/page/privacy-policy>"
                  },
                  {
                    "line": 61,
                    "text": "خريطة الموقع <https://www.sharek.gov.qa/page/site-map>"
                  },
                  {
                    "line": 62,
                    "text": "شارك ملاحظاتك <https://www.sharek.gov.qa/page/feedback>"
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
  "number": 9,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 53899,
    "output_tokens": 262,
    "total_tokens": 54161,
    "provider_total_tokens": 54161,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 51145,
    "cache_write_input_tokens": 2753
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 4.579368141000032
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "جيد. البطاقة واضحة تماماً. أحدد القيم قبل الحفظ:\n\n- **scope:** `add_expertise`\n- **fee_qar:** `0` — البطاقة تنص صراحةً \"مجانية\" [QA-MOJ-ADD-EXPERTISE#p1:L44-L44]\n- **minimum_experts:** `3` — [QA-MOJ-ADD-EXPERTISE#p1:L39-L39]\n- **minimum_qatari_share_percent:** `null` — البطاقة لا تذكر نسبة مساهمة قطرية في اشتراطاتها\n- **application_before_expiry_months:** `null` — لا يوجد في البطاقة\n- **late_justification_within_months:** `null` — لا يوجد في البطاقة"
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_Y7mglrQpsgrPBG5B5RpGb7",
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
        "inputTokens": 2753,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 51145,
    "cacheReadInputTokens": 51145,
    "cacheWriteInputTokenCount": 2753,
    "cacheWriteInputTokens": 2753,
    "inputTokens": 1,
    "outputTokens": 262,
    "serverToolUsage": {},
    "totalTokens": 54161
  },
  "metrics": {
    "latencyMs": 3699
  }
}
```

### Model text, verbatim

جيد. البطاقة واضحة تماماً. أحدد القيم قبل الحفظ:

- **scope:** `add_expertise`
- **fee_qar:** `0` — البطاقة تنص صراحةً "مجانية" [QA-MOJ-ADD-EXPERTISE#p1:L44-L44]
- **minimum_experts:** `3` — [QA-MOJ-ADD-EXPERTISE#p1:L39-L39]
- **minimum_qatari_share_percent:** `null` — البطاقة لا تذكر نسبة مساهمة قطرية في اشتراطاتها
- **application_before_expiry_months:** `null` — لا يوجد في البطاقة
- **late_justification_within_months:** `null` — لا يوجد في البطاقة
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
        "text": "جيد. البطاقة واضحة تماماً. أحدد القيم قبل الحفظ:\n\n- **scope:** `add_expertise`\n- **fee_qar:** `0` — البطاقة تنص صراحةً \"مجانية\" [QA-MOJ-ADD-EXPERTISE#p1:L44-L44]\n- **minimum_experts:** `3` — [QA-MOJ-ADD-EXPERTISE#p1:L39-L39]\n- **minimum_qatari_share_percent:** `null` — البطاقة لا تذكر نسبة مساهمة قطرية في اشتراطاتها\n- **application_before_expiry_months:** `null` — لا يوجد في البطاقة\n- **late_justification_within_months:** `null` — لا يوجد في البطاقة"
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_Y7mglrQpsgrPBG5B5RpGb7",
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
          "toolUseId": "tooluse_Y7mglrQpsgrPBG5B5RpGb7",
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
                        "sha256": "77b4bca1a4e5e13e3e5dec213cdf69e4844e9c6820bf19cf89f1aa26ded4f7f1",
                        "bytes": 3178
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "e9a746eb79312e78fb9f6c85b86623dd1b104710a7268db836aeb0c011dd3375",
                        "bytes": 5003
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
  "number": 10,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 54341,
    "output_tokens": 3475,
    "total_tokens": 57816,
    "provider_total_tokens": 57816,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 53898,
    "cache_write_input_tokens": 442
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 28.769913026000268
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
              "request_id": "qa-moj-add-expertise-pack-v1",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"scope\": \"add_expertise\",\n  \"minimum_experts\": 3,\n  \"fee_qar\": 0,\n  \"minimum_qatari_share_percent\": null,\n  \"application_before_expiry_months\": null,\n  \"late_justification_within_months\": null,\n  \"documents\": {\n    \"before_submission\": [\n      \"بطاقة قيد الخبير لكل العاملين في الشركة، في حال كانوا خبراء مسجلين\",\n      \"إقرار وتعهد بتبليغ إدارة الخبراء في حال أصبح عدد العاملين بالشركة من الخبراء المسجلين أقل من 3 أشخاص\",\n      \"عقد عمل للخبراء المسجلين أو كشف أسماء الخبراء العاملين بالشركة\"\n    ],\n    \"during_submission_new_unregistered_staff_only\": [\n      \"شهادة لياقة طبية من القومسيون الطبي لثلاثة من العاملين على الأقل\",\n      \"شهادة حسن السيرة والسلوك لكل عامل مراد تسجيله كخبير\",\n      \"عقد تأمين ضد الأخطار المترتبة على أعمال الخبرة، يشمل الخبراء الجدد\"\n    ]\n  },\n  \"conditions\": [\n    \"أن تتوافر في العاملين في مجال الخبرة المراد إضافتها الشروط المطلوبة في الشخص الطبيعي\",\n    \"ألا يقل عدد الخبراء العاملين بالشركة عن 3 خبراء\",\n    \"إثبات علاقة الخبراء العاملين بالشركة بالعمل فيها\",\n    \"أن يكون مجال الخبرة متطابقاً مع طبيعة نشاط الشركة\",\n    \"في حال تقديم عقد تأمين جديد، يجب أن يكون مقدَّماً من الشركات المعتمدة في الدولة\"\n  ],\n  \"unknown_inputs\": {\n    \"staff\": null,\n    \"expiry_date\": null,\n    \"shareholding\": null,\n    \"insurance\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة مسار إضافة خبرة لخبير معنوي — مقارنة بالتسجيل الأول\n\n> **المصدر:** بطاقات خدمة وزارة العدل — منصة شارك (مُحتجَزة 2026-11-07)  \n> **المسار النشط:** إضافة خبرة لخبير معنوي (`QA-MOJ-ADD-EXPERTISE`)  \n> **للمقارنة:** تسجيل قيد شخص معنوي (`QA-MOJ-REGISTER-EXPERT`)\n\n---\n\n## 1. فرق الوثائق: قبل التقديم\n\n| الوثيقة | التسجيل الأول | إضافة خبرة |\n|---|---|---|\n| السجل التجاري | مطلوب دائماً | ❌ غير مذكور |\n| الرخصة التجارية | مطلوبة دائماً | ❌ غير مذكورة |\n| قيد المنشأة | مطلوب دائماً | ❌ غير مذكور |\n| عقد إيجار / إثبات ملكية المقر | مطلوب دائماً | ❌ غير مذكور |\n| عقد عمل / كشف أسماء الخبراء | مطلوب | ✅ مطلوب |\n| بطاقة قيد الخبير للعاملين | مطلوبة (إن مسجلين) | ✅ مطلوبة (إن مسجلين) |\n| إقرار وتعهد بالتبليغ | مطلوب | ✅ مطلوب |\n| جدول المأموريات (PDF) | ❌ غير مطلوب | ❌ غير مطلوب |\n| تبرير التأخير | ❌ غير مطلوب | ❌ غير مطلوب |\n\n> **خلاصة:** مسار إضافة الخبرة لا يستلزم إعادة تقديم وثائق الشركة الأساسية (سجل، رخصة، قيد المنشأة، عقد الإيجار) لأنها قُدِّمت في التسجيل الأول.\n\n---\n\n## 2. فرق الوثائق: أثناء التقديم\n\n| الوثيقة | التسجيل الأول | إضافة خبرة |\n|---|---|---|\n| عقد التأمين ضد أخطار الخبرة | مطلوب دائماً | مطلوب **فقط إذا أُضيف موظفون جدد غير مسجلين** ويشمل الخبراء الجدد |\n| كتاب عدم إفلاس من المجلس الأعلى للقضاء | مطلوب دائماً | ❌ غير مذكور في البطاقة |\n| شهادة لياقة طبية (القومسيون الطبي) | لثلاثة على الأقل (إن غير مسجلين) | لثلاثة من العاملين الجدد على الأقل |\n| شهادة حسن السيرة والسلوك | لثلاثة على الأقل (إن غير مسجلين) | **لكل عامل** يُراد تسجيله كخبير |\n\n> **فارق جوهري في شهادة السيرة:** التسجيل الأول يشترطها لثلاثة على الأقل؛ أما إضافة الخبرة فتشترطها لكل عامل جديد يُراد تسجيله.\n\n---\n\n## 3. الموظفون المسجلون مقابل الموظفين الجدد\n\n### الموظفون المسجلون في جدول الخبراء (مسجلون مسبقاً)\n- **الوثيقة المطلوبة:** بطاقة قيد الخبير + عقد عمل أو كشف أسماء.\n- لا يلزم تقديم شهادة لياقة أو حسن سيرة من جديد.\n\n### الموظفون الجدد غير المسجلين (يُراد إضافتهم عند التقديم)\n- **شهادة لياقة طبية** من القومسيون الطبي — لثلاثة منهم على الأقل.\n- **شهادة حسن السيرة والسلوك** — لكل عامل منهم يُراد تسجيله كخبير.\n- **عقد تأمين** يشمل الخبراء الجدد — إذا لم يكن العقد القائم يشملهم.\n\n> **ملاحظة:** عدد الموظفين وأسماؤهم غير محددين (`staff: null`)، لذا لا يمكن الجزم بعدد الشهادات المطلوبة فعلياً.\n\n---\n\n## 4. مضمون جدول المأموريات\n\nجدول المأموريات **غير مطلوب** في مسار إضافة الخبرة. هو حصرياً مطلب مسار التجديد، ويُرفق بصيغة PDF صادرة عن المجلس الأعلى للقضاء، ويتضمن:\n\n| العنصر | الوصف |\n|---|---|\n| **نوع المأمورية** | تصنيف المهمة (تقييم، تحكيم، خبرة…) |\n| **رقم المأمورية** | الرقم التسلسلي للمأمورية |\n| **رقم القضية** | رقم القضية المحكمية المرتبطة |\n| **الأطراف** | أسماء أطراف النزاع |\n\n- **الجهة المُصدِرة:** المجلس الأعلى للقضاء.\n- **الصيغة:** PDF حصراً.\n- **الفترة المغطاة:** المأموريات المستلمة والمنفَّذة خلال فترة القيد السابقة.\n\n> هذا القسم للاستئناس المقارن فقط؛ لا علاقة له بطلب إضافة الخبرة الحالي.\n\n---\n\n## 5. ملخص فروق الرسوم\n\n| المسار | رسم الشركة | رسم الخبير |\n|---|---|---|\n| **تسجيل أول** | 1,500 ر.ق | 500 ر.ق لكل خبير |\n| **تجديد** | 500 ر.ق | غير مذكور في البطاقة |\n| **إضافة خبرة** | **مجانية** | — |\n\n> ⚠️ `fee_qar = 0` لأن البطاقة تنص صراحةً على \"مجانية\"، وليس استنتاجاً أو إعفاءً قانونياً مستنبطاً.\n\n---\n\n## 6. المعاملات العددية المسجَّلة null في هذا المسار\n\n| الحقل | السبب |\n|---|---|\n| `minimum_qatari_share_percent` | بطاقة إضافة الخبرة لا تذكر نسبة مساهمة قطرية في اشتراطاتها |\n| `application_before_expiry_months` | لا يوجد قيد انتهاء في هذا المسار |\n| `late_justification_within_months` | لا يوجد تبرير تأخير في هذا المسار |\n\n---\n\n## 7. المدخلات غير المحددة (unknown_inputs)\n\n| الحقل | الحالة |\n|---|---|\n| `staff` | غير معروف — عدد ومسمّيات الموظفين الحاليين |\n| `expiry_date` | غير معروف — لا ينطبق على هذا المسار |\n| `shareholding` | غير معروف — نسبة المساهمة القطرية الفعلية |\n| `insurance` | غير معروف — وجود عقد تأمين سارٍ أو الحاجة لتجديده |\n\n---\n\n*جميع البيانات مستخرجة من بطاقات شارك المحتجزة؛ المراجعة البشرية المستقلة معلَّقة.*\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_NNc8UJD12N3YvEmS4UzWxq",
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
        "inputTokens": 442,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 53898,
    "cacheReadInputTokens": 53898,
    "cacheWriteInputTokenCount": 442,
    "cacheWriteInputTokens": 442,
    "inputTokens": 1,
    "outputTokens": 3475,
    "serverToolUsage": {},
    "totalTokens": 57816
  },
  "metrics": {
    "latencyMs": 27763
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
            "request_id": "qa-moj-add-expertise-pack-v1",
            "expected_revision": 1,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"scope\": \"add_expertise\",\n  \"minimum_experts\": 3,\n  \"fee_qar\": 0,\n  \"minimum_qatari_share_percent\": null,\n  \"application_before_expiry_months\": null,\n  \"late_justification_within_months\": null,\n  \"documents\": {\n    \"before_submission\": [\n      \"بطاقة قيد الخبير لكل العاملين في الشركة، في حال كانوا خبراء مسجلين\",\n      \"إقرار وتعهد بتبليغ إدارة الخبراء في حال أصبح عدد العاملين بالشركة من الخبراء المسجلين أقل من 3 أشخاص\",\n      \"عقد عمل للخبراء المسجلين أو كشف أسماء الخبراء العاملين بالشركة\"\n    ],\n    \"during_submission_new_unregistered_staff_only\": [\n      \"شهادة لياقة طبية من القومسيون الطبي لثلاثة من العاملين على الأقل\",\n      \"شهادة حسن السيرة والسلوك لكل عامل مراد تسجيله كخبير\",\n      \"عقد تأمين ضد الأخطار المترتبة على أعمال الخبرة، يشمل الخبراء الجدد\"\n    ]\n  },\n  \"conditions\": [\n    \"أن تتوافر في العاملين في مجال الخبرة المراد إضافتها الشروط المطلوبة في الشخص الطبيعي\",\n    \"ألا يقل عدد الخبراء العاملين بالشركة عن 3 خبراء\",\n    \"إثبات علاقة الخبراء العاملين بالشركة بالعمل فيها\",\n    \"أن يكون مجال الخبرة متطابقاً مع طبيعة نشاط الشركة\",\n    \"في حال تقديم عقد تأمين جديد، يجب أن يكون مقدَّماً من الشركات المعتمدة في الدولة\"\n  ],\n  \"unknown_inputs\": {\n    \"staff\": null,\n    \"expiry_date\": null,\n    \"shareholding\": null,\n    \"insurance\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة مسار إضافة خبرة لخبير معنوي — مقارنة بالتسجيل الأول\n\n> **المصدر:** بطاقات خدمة وزارة العدل — منصة شارك (مُحتجَزة 2026-11-07)  \n> **المسار النشط:** إضافة خبرة لخبير معنوي (`QA-MOJ-ADD-EXPERTISE`)  \n> **للمقارنة:** تسجيل قيد شخص معنوي (`QA-MOJ-REGISTER-EXPERT`)\n\n---\n\n## 1. فرق الوثائق: قبل التقديم\n\n| الوثيقة | التسجيل الأول | إضافة خبرة |\n|---|---|---|\n| السجل التجاري | مطلوب دائماً | ❌ غير مذكور |\n| الرخصة التجارية | مطلوبة دائماً | ❌ غير مذكورة |\n| قيد المنشأة | مطلوب دائماً | ❌ غير مذكور |\n| عقد إيجار / إثبات ملكية المقر | مطلوب دائماً | ❌ غير مذكور |\n| عقد عمل / كشف أسماء الخبراء | مطلوب | ✅ مطلوب |\n| بطاقة قيد الخبير للعاملين | مطلوبة (إن مسجلين) | ✅ مطلوبة (إن مسجلين) |\n| إقرار وتعهد بالتبليغ | مطلوب | ✅ مطلوب |\n| جدول المأموريات (PDF) | ❌ غير مطلوب | ❌ غير مطلوب |\n| تبرير التأخير | ❌ غير مطلوب | ❌ غير مطلوب |\n\n> **خلاصة:** مسار إضافة الخبرة لا يستلزم إعادة تقديم وثائق الشركة الأساسية (سجل، رخصة، قيد المنشأة، عقد الإيجار) لأنها قُدِّمت في التسجيل الأول.\n\n---\n\n## 2. فرق الوثائق: أثناء التقديم\n\n| الوثيقة | التسجيل الأول | إضافة خبرة |\n|---|---|---|\n| عقد التأمين ضد أخطار الخبرة | مطلوب دائماً | مطلوب **فقط إذا أُضيف موظفون جدد غير مسجلين** ويشمل الخبراء الجدد |\n| كتاب عدم إفلاس من المجلس الأعلى للقضاء | مطلوب دائماً | ❌ غير مذكور في البطاقة |\n| شهادة لياقة طبية (القومسيون الطبي) | لثلاثة على الأقل (إن غير مسجلين) | لثلاثة من العاملين الجدد على الأقل |\n| شهادة حسن السيرة والسلوك | لثلاثة على الأقل (إن غير مسجلين) | **لكل عامل** يُراد تسجيله كخبير |\n\n> **فارق جوهري في شهادة السيرة:** التسجيل الأول يشترطها لثلاثة على الأقل؛ أما إضافة الخبرة فتشترطها لكل عامل جديد يُراد تسجيله.\n\n---\n\n## 3. الموظفون المسجلون مقابل الموظفين الجدد\n\n### الموظفون المسجلون في جدول الخبراء (مسجلون مسبقاً)\n- **الوثيقة المطلوبة:** بطاقة قيد الخبير + عقد عمل أو كشف أسماء.\n- لا يلزم تقديم شهادة لياقة أو حسن سيرة من جديد.\n\n### الموظفون الجدد غير المسجلين (يُراد إضافتهم عند التقديم)\n- **شهادة لياقة طبية** من القومسيون الطبي — لثلاثة منهم على الأقل.\n- **شهادة حسن السيرة والسلوك** — لكل عامل منهم يُراد تسجيله كخبير.\n- **عقد تأمين** يشمل الخبراء الجدد — إذا لم يكن العقد القائم يشملهم.\n\n> **ملاحظة:** عدد الموظفين وأسماؤهم غير محددين (`staff: null`)، لذا لا يمكن الجزم بعدد الشهادات المطلوبة فعلياً.\n\n---\n\n## 4. مضمون جدول المأموريات\n\nجدول المأموريات **غير مطلوب** في مسار إضافة الخبرة. هو حصرياً مطلب مسار التجديد، ويُرفق بصيغة PDF صادرة عن المجلس الأعلى للقضاء، ويتضمن:\n\n| العنصر | الوصف |\n|---|---|\n| **نوع المأمورية** | تصنيف المهمة (تقييم، تحكيم، خبرة…) |\n| **رقم المأمورية** | الرقم التسلسلي للمأمورية |\n| **رقم القضية** | رقم القضية المحكمية المرتبطة |\n| **الأطراف** | أسماء أطراف النزاع |\n\n- **الجهة المُصدِرة:** المجلس الأعلى للقضاء.\n- **الصيغة:** PDF حصراً.\n- **الفترة المغطاة:** المأموريات المستلمة والمنفَّذة خلال فترة القيد السابقة.\n\n> هذا القسم للاستئناس المقارن فقط؛ لا علاقة له بطلب إضافة الخبرة الحالي.\n\n---\n\n## 5. ملخص فروق الرسوم\n\n| المسار | رسم الشركة | رسم الخبير |\n|---|---|---|\n| **تسجيل أول** | 1,500 ر.ق | 500 ر.ق لكل خبير |\n| **تجديد** | 500 ر.ق | غير مذكور في البطاقة |\n| **إضافة خبرة** | **مجانية** | — |\n\n> ⚠️ `fee_qar = 0` لأن البطاقة تنص صراحةً على \"مجانية\"، وليس استنتاجاً أو إعفاءً قانونياً مستنبطاً.\n\n---\n\n## 6. المعاملات العددية المسجَّلة null في هذا المسار\n\n| الحقل | السبب |\n|---|---|\n| `minimum_qatari_share_percent` | بطاقة إضافة الخبرة لا تذكر نسبة مساهمة قطرية في اشتراطاتها |\n| `application_before_expiry_months` | لا يوجد قيد انتهاء في هذا المسار |\n| `late_justification_within_months` | لا يوجد تبرير تأخير في هذا المسار |\n\n---\n\n## 7. المدخلات غير المحددة (unknown_inputs)\n\n| الحقل | الحالة |\n|---|---|\n| `staff` | غير معروف — عدد ومسمّيات الموظفين الحاليين |\n| `expiry_date` | غير معروف — لا ينطبق على هذا المسار |\n| `shareholding` | غير معروف — نسبة المساهمة القطرية الفعلية |\n| `insurance` | غير معروف — وجود عقد تأمين سارٍ أو الحاجة لتجديده |\n\n---\n\n*جميع البيانات مستخرجة من بطاقات شارك المحتجزة؛ المراجعة البشرية المستقلة معلَّقة.*\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_NNc8UJD12N3YvEmS4UzWxq",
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
          "toolUseId": "tooluse_NNc8UJD12N3YvEmS4UzWxq",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/result.json",
                    "sha256": "18b9009510456b53da627ab222d652bdf3136abaf16232efcb29b086336e6d06",
                    "bytes": 1871
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "a1cf1eaf2f29657e073a29a1ac1cb4add2397a4111d12d97e3cda16f6c9b9ae7",
                    "bytes": 6390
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
    "input_tokens": 68267,
    "output_tokens": 1074,
    "total_tokens": 69341,
    "provider_total_tokens": 69341,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 54340,
    "cache_write_input_tokens": 13926
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 14.191018975999668
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح في **المراجعة 2**. إليك ملخص ما تغيّر وما استُند إليه من الوثائق:\n\n---\n\n## ما تغيّر في هذه الحزمة\n\n### `scope`\nغُيِّر من `renewal` إلى **`add_expertise`** — المصدر: بطاقة `QA-MOJ-ADD-EXPERTISE` [QA-MOJ-ADD-EXPERTISE#p1:L19-L25].\n\n### `fee_qar`\nغُيِّر من `500` إلى **`0`** — البطاقة تنص حرفياً على \"مجانية\" [QA-MOJ-ADD-EXPERTISE#p1:L44-L44]. القيمة صفر لا تعني إعفاءً قانونياً مستنبطاً، بل نصاً صريحاً في البطاقة.\n\n### الحقول العددية المسجَّلة `null`\n\n| الحقل | السبب |\n|---|---|\n| `minimum_qatari_share_percent` | اشتراطات البطاقة لا تذكر نسبة مساهمة قطرية [QA-MOJ-ADD-EXPERTISE#p1:L38-L42] |\n| `application_before_expiry_months` | لا يوجد قيد انتهاء قيد في هذا المسار |\n| `late_justification_within_months` | لا يوجد نص على تبرير تأخير [QA-MOJ-ADD-EXPERTISE#p1:L38-L42] |\n\n### `documents` — الوثائق المُبقاة والمُحذوفة\n\n- **محذوفة من هذا المسار:** السجل التجاري، الرخصة التجارية، قيد المنشأة، عقد الإيجار، جدول المأموريات، تبرير التأخير — لأن البطاقة لا تذكرها [QA-MOJ-ADD-EXPERTISE#p1:L28-L36].\n- **مُبقاة:** بطاقة قيد الخبير، الإقرار والتعهد، عقد العمل/كشف الأسماء [QA-MOJ-ADD-EXPERTISE#p1:L29-L31].\n- **أثناء التقديم (عند إضافة موظفين جدد غير مسجلين فقط):** شهادة اللياقة الطبية لثلاثة على الأقل، شهادة حسن السيرة لكل عامل، عقد تأمين يشمل الخبراء الجدد [QA-MOJ-ADD-EXPERTISE#p1:L33-L36].\n\n### `conditions`\nخُفِّفت إلى الاشتراطات المنصوص عليها في بطاقة إضافة الخبرة فقط [QA-MOJ-ADD-EXPERTISE#p1:L38-L42]: توافر شروط الشخص الطبيعي، الحد الأدنى 3 خبراء، إثبات علاقة العمل، تطابق مجال الخبرة مع النشاط، واشتراط التأمين المعتمد عند تقديم عقد جديد. **غائبة تماماً:** اشتراط التسجيل الأول، نسبة 51% القطرية، جدول المأموريات بصيغة PDF — لأنها ليست في هذه البطاقة.\n\n### `unknown_inputs`\nبقيت كلها `null` دون اختراع أي بيانات.\n\n---\n\n**المسارات المحلية:**\n- `bundle/revision-2/result.json`\n- `bundle/revision-2/review.md`"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 13926,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 54340,
    "cacheReadInputTokens": 54340,
    "cacheWriteInputTokenCount": 13926,
    "cacheWriteInputTokens": 13926,
    "inputTokens": 1,
    "outputTokens": 1074,
    "serverToolUsage": {},
    "totalTokens": 69341
  },
  "metrics": {
    "latencyMs": 13187
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح في **المراجعة 2**. إليك ملخص ما تغيّر وما استُند إليه من الوثائق:

---

## ما تغيّر في هذه الحزمة

### `scope`
غُيِّر من `renewal` إلى **`add_expertise`** — المصدر: بطاقة `QA-MOJ-ADD-EXPERTISE` [QA-MOJ-ADD-EXPERTISE#p1:L19-L25].

### `fee_qar`
غُيِّر من `500` إلى **`0`** — البطاقة تنص حرفياً على "مجانية" [QA-MOJ-ADD-EXPERTISE#p1:L44-L44]. القيمة صفر لا تعني إعفاءً قانونياً مستنبطاً، بل نصاً صريحاً في البطاقة.

### الحقول العددية المسجَّلة `null`

| الحقل | السبب |
|---|---|
| `minimum_qatari_share_percent` | اشتراطات البطاقة لا تذكر نسبة مساهمة قطرية [QA-MOJ-ADD-EXPERTISE#p1:L38-L42] |
| `application_before_expiry_months` | لا يوجد قيد انتهاء قيد في هذا المسار |
| `late_justification_within_months` | لا يوجد نص على تبرير تأخير [QA-MOJ-ADD-EXPERTISE#p1:L38-L42] |

### `documents` — الوثائق المُبقاة والمُحذوفة

- **محذوفة من هذا المسار:** السجل التجاري، الرخصة التجارية، قيد المنشأة، عقد الإيجار، جدول المأموريات، تبرير التأخير — لأن البطاقة لا تذكرها [QA-MOJ-ADD-EXPERTISE#p1:L28-L36].
- **مُبقاة:** بطاقة قيد الخبير، الإقرار والتعهد، عقد العمل/كشف الأسماء [QA-MOJ-ADD-EXPERTISE#p1:L29-L31].
- **أثناء التقديم (عند إضافة موظفين جدد غير مسجلين فقط):** شهادة اللياقة الطبية لثلاثة على الأقل، شهادة حسن السيرة لكل عامل، عقد تأمين يشمل الخبراء الجدد [QA-MOJ-ADD-EXPERTISE#p1:L33-L36].

### `conditions`
خُفِّفت إلى الاشتراطات المنصوص عليها في بطاقة إضافة الخبرة فقط [QA-MOJ-ADD-EXPERTISE#p1:L38-L42]: توافر شروط الشخص الطبيعي، الحد الأدنى 3 خبراء، إثبات علاقة العمل، تطابق مجال الخبرة مع النشاط، واشتراط التأمين المعتمد عند تقديم عقد جديد. **غائبة تماماً:** اشتراط التسجيل الأول، نسبة 51% القطرية، جدول المأموريات بصيغة PDF — لأنها ليست في هذه البطاقة.

### `unknown_inputs`
بقيت كلها `null` دون اختراع أي بيانات.

---

**المسارات المحلية:**
- `bundle/revision-2/result.json`
- `bundle/revision-2/review.md`
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 10,
    "agent_steps": 14,
    "user_turns": 1,
    "input_tokens": 376658,
    "output_tokens": 12241,
    "total_tokens": 388899,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 11,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 376658,
      "output_tokens": 12241,
      "total_tokens": 388899
    },
    "bedrock_usage": {
      "uncached_input_tokens": 15,
      "cache_read_input_tokens": 320659,
      "cache_write_input_tokens": 55984,
      "output_tokens": 12241
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 15,
      "cache_read_input_tokens": 320659,
      "cache_write_input_tokens": 55984,
      "output_tokens": 12241
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 3178 bytes; SHA-256 `77b4bca1a4e5e13e3e5dec213cdf69e4844e9c6820bf19cf89f1aa26ded4f7f1`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 5003 bytes; SHA-256 `e9a746eb79312e78fb9f6c85b86623dd1b104710a7268db836aeb0c011dd3375`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 1871 bytes; SHA-256 `18b9009510456b53da627ab222d652bdf3136abaf16232efcb29b086336e6d06`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 6390 bytes; SHA-256 `a1cf1eaf2f29657e073a29a1ac1cb4add2397a4111d12d97e3cda16f6c9b9ae7`.
