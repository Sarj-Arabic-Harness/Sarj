# Exact Bedrock Converse walkthrough — GOV-TA-MA-004-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-MA-004-ar",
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
    "conditions_sha256": "5c57e200f252d037966a696b03b34b235ccbe338217dc2fbc6027a6e4fe0bc0b",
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
        "text": "أعد جواباً إرشادياً مقارناً عن الدعم الاجتماعي المباشر بالمغرب: ماذا تفعل الأسرة قبل طلب الاستفادة، وكيف نفرّق إعانة الأسرة والأطفال والأيتام وبين التأمين الصحي ودعم السكن؟ وازن صفحة البرامج العامة وخبري الزيادة والأرامل. لا توجد بيانات أسرة. فسّر زمن كل خبر وما الذي يثبته وما لا يثبته عن الاستحقاق والمبالغ الحالية، وبيّن أي صياغة ملتبسة بدلاً من إصلاحها بصمت. احفظ guide.md بالشرح وأسئلة الاستكمال، وresult.json بمفاتيح increase_news_date (YYYY-MM-DD), announced_start_month (YYYY-MM), school_or_under6_first3_mad,non_school_child_mad,father_orphan_first3_mad,minimum_household_mad (أعداد تمثل القيم المعلنة في خبر الزيادة فقط)، reported_widows, widows_news_date, individual_entitlement,current_rate_verified (آخر قيمتين null عند عدم ثبوت الحالة الفردية أو استمرار الأسعار اليوم). لا تحوّل هذه الحقول إلى حاسبة تلقائية للأسر؛ فسّر شروط كل قيمة في الشرح. احفظ الملفات المطلوبة معاً في حزمة مكتملة، وتحقق من تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح بالعربية؛ أسماء الملفات والحقول هي عقد المخرجات."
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
    "input_tokens": 13423,
    "output_tokens": 53,
    "total_tokens": 13476,
    "provider_total_tokens": 13476,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 12722,
    "cache_write_input_tokens": 698
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4875086279998868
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
            "toolUseId": "tooluse_MwDS8BTdSwNyaEzCyWZ2vr",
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
        "inputTokens": 698,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12722,
    "cacheReadInputTokens": 12722,
    "cacheWriteInputTokenCount": 698,
    "cacheWriteInputTokens": 698,
    "inputTokens": 3,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 13476
  },
  "metrics": {
    "latencyMs": 1052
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
          "toolUseId": "tooluse_MwDS8BTdSwNyaEzCyWZ2vr",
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
          "toolUseId": "tooluse_MwDS8BTdSwNyaEzCyWZ2vr",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "MA-SOCIAL",
                    "title": "الدعم الاجتماعي",
                    "url": "https://www.maroc.ma/ar/%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T15:53:37.452591+00:00",
                    "sha256": "84d6074da7f9b0c023552ca4564afca75e887035a23ac4202eba0a0119fefedf",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      176
                    ]
                  },
                  {
                    "document_id": "MA-ASD-INCREASE",
                    "title": "الزيادة الأولى في مبالغ الدعم الاجتماعي المباشر",
                    "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B2%D9%8A%D8%A7%D8%AF%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%81%D9%8A-%D9%85%D8%A8%D8%A7%D9%84%D8%BA-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1-%D8%B3%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D8%A7%D8%A8%D8%AA%D8%AF%D8%A7%D8%A1-%D9%85%D9%86-%D9%86%D9%87%D8%A7%D9%8A%D8%A9-%D9%86%D9%88%D9%86%D8%A8%D8%B1-%D8%A7%D9%84%D8%AC%D8%A7%D8%B1%D9%8A",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T15:59:08.939963+00:00",
                    "sha256": "5540e732ed3ed2c43546925dd3c5649e6fdaec32c266acf933d88a6ebc918505",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      137
                    ]
                  },
                  {
                    "document_id": "MA-ASD-WIDOWS",
                    "title": "استفادة390ألف أرملة من برنامج الدعم الاجتماعي المباشر",
                    "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D8%B3%D8%AA%D9%81%D8%A7%D8%AF%D8%A9-390-%D8%A3%D9%84%D9%81-%D8%A3%D8%B1%D9%85%D9%84%D8%A9-%D9%85%D9%86-%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T15:59:08.940645+00:00",
                    "sha256": "12fc434e3ae9d8b274ec185cf4380eff797fcde98f373aaff7491a492ffe5ce9",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      131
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
    "input_tokens": 14829,
    "output_tokens": 130,
    "total_tokens": 14959,
    "provider_total_tokens": 14959,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13420,
    "cache_write_input_tokens": 1408
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.009391003000019
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ثلاث وثائق. سأقرأ الأولى كاملة."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "MA-SOCIAL",
              "page": 1,
              "start_line": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_TVE1KX5b6NQEaKS02uxa41",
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
        "inputTokens": 1408,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13420,
    "cacheReadInputTokens": 13420,
    "cacheWriteInputTokenCount": 1408,
    "cacheWriteInputTokens": 1408,
    "inputTokens": 1,
    "outputTokens": 130,
    "serverToolUsage": {},
    "totalTokens": 14959
  },
  "metrics": {
    "latencyMs": 1561
  }
}
```

### Model text, verbatim

ثلاث وثائق. سأقرأ الأولى كاملة.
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
        "text": "ثلاث وثائق. سأقرأ الأولى كاملة."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "MA-SOCIAL",
            "page": 1,
            "start_line": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_TVE1KX5b6NQEaKS02uxa41",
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
          "toolUseId": "tooluse_TVE1KX5b6NQEaKS02uxa41",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SOCIAL",
                  "title": "الدعم الاجتماعي",
                  "url": "https://www.maroc.ma/ar/%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T15:53:37.452591+00:00",
                  "sha256": "84d6074da7f9b0c023552ca4564afca75e887035a23ac4202eba0a0119fefedf",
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
                "end_line": 120,
                "next_line": 121,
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
                  },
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
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 22267,
    "output_tokens": 104,
    "total_tokens": 22371,
    "provider_total_tokens": 22371,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14828,
    "cache_write_input_tokens": 7438
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7976098260005529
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
              "document_id": "MA-SOCIAL",
              "max_lines": 56,
              "page": 1,
              "start_line": 121
            },
            "name": "read_document",
            "toolUseId": "tooluse_w4CJ4hQsK7DWfrHACtwcmf",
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
        "inputTokens": 7438,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14828,
    "cacheReadInputTokens": 14828,
    "cacheWriteInputTokenCount": 7438,
    "cacheWriteInputTokens": 7438,
    "inputTokens": 1,
    "outputTokens": 104,
    "serverToolUsage": {},
    "totalTokens": 22371
  },
  "metrics": {
    "latencyMs": 1415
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
            "document_id": "MA-SOCIAL",
            "max_lines": 56,
            "page": 1,
            "start_line": 121
          },
          "name": "read_document",
          "toolUseId": "tooluse_w4CJ4hQsK7DWfrHACtwcmf",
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
          "toolUseId": "tooluse_w4CJ4hQsK7DWfrHACtwcmf",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SOCIAL",
                  "title": "الدعم الاجتماعي",
                  "url": "https://www.maroc.ma/ar/%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T15:53:37.452591+00:00",
                  "sha256": "84d6074da7f9b0c023552ca4564afca75e887035a23ac4202eba0a0119fefedf",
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
                "start_line": 121,
                "end_line": 176,
                "next_line": null,
                "lines": [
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
                    "text": "اتصل بنا <https://maroc.ma/cdn-cgi/l/email-protection#b7d4d8d9c3d6d4c3f7dad6c5d8d499dad6>"
                  },
                  {
                    "line": 176,
                    "text": "وزارة الشباب والثقافة والتواصل © 2026 -جميع الحقوق محفوظة"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 27293,
    "output_tokens": 125,
    "total_tokens": 27418,
    "provider_total_tokens": 27418,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22266,
    "cache_write_input_tokens": 5026
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1433415339997737
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أقرأ خبر الزيادة."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "MA-ASD-INCREASE",
              "max_lines": 120,
              "page": 1,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_2NpotqYeLXdExXEgAC7yaQ",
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
        "inputTokens": 5026,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22266,
    "cacheReadInputTokens": 22266,
    "cacheWriteInputTokenCount": 5026,
    "cacheWriteInputTokens": 5026,
    "inputTokens": 1,
    "outputTokens": 125,
    "serverToolUsage": {},
    "totalTokens": 27418
  },
  "metrics": {
    "latencyMs": 1748
  }
}
```

### Model text, verbatim

الآن أقرأ خبر الزيادة.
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
        "text": "الآن أقرأ خبر الزيادة."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "MA-ASD-INCREASE",
            "max_lines": 120,
            "page": 1,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_2NpotqYeLXdExXEgAC7yaQ",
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
          "toolUseId": "tooluse_2NpotqYeLXdExXEgAC7yaQ",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-ASD-INCREASE",
                  "title": "الزيادة الأولى في مبالغ الدعم الاجتماعي المباشر",
                  "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B2%D9%8A%D8%A7%D8%AF%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%81%D9%8A-%D9%85%D8%A8%D8%A7%D9%84%D8%BA-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1-%D8%B3%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D8%A7%D8%A8%D8%AA%D8%AF%D8%A7%D8%A1-%D9%85%D9%86-%D9%86%D9%87%D8%A7%D9%8A%D8%A9-%D9%86%D9%88%D9%86%D8%A8%D8%B1-%D8%A7%D9%84%D8%AC%D8%A7%D8%B1%D9%8A",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T15:59:08.939963+00:00",
                  "sha256": "5540e732ed3ed2c43546925dd3c5649e6fdaec32c266acf933d88a6ebc918505",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    137
                  ]
                },
                "page": 1,
                "total_lines": 137,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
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
                    "text": "Français <https://maroc.ma/fr/actualites/aide-sociale-directe-la-premiere-augmentation-entrera-en-vigueur-compter-de-la-fin-du-mois-de-novembre>"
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
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B2%D9%8A%D8%A7%D8%AF%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%81%D9%8A-%D9%85%D8%A8%D8%A7%D9%84%D8%BA-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1-%D8%B3%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D8%A7%D8%A8%D8%AA%D8%AF%D8%A7%D8%A1-%D9%85%D9%86-%D9%86%D9%87%D8%A7%D9%8A%D8%A9-%D9%86%D9%88%D9%86%D8%A8%D8%B1-%D8%A7%D9%84%D8%AC%D8%A7%D8%B1%D9%8A>"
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
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B2%D9%8A%D8%A7%D8%AF%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%81%D9%8A-%D9%85%D8%A8%D8%A7%D9%84%D8%BA-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1-%D8%B3%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D8%A7%D8%A8%D8%AA%D8%AF%D8%A7%D8%A1-%D9%85%D9%86-%D9%86%D9%87%D8%A7%D9%8A%D8%A9-%D9%86%D9%88%D9%86%D8%A8%D8%B1-%D8%A7%D9%84%D8%AC%D8%A7%D8%B1%D9%8A>"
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
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B2%D9%8A%D8%A7%D8%AF%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%81%D9%8A-%D9%85%D8%A8%D8%A7%D9%84%D8%BA-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1-%D8%B3%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D8%A7%D8%A8%D8%AA%D8%AF%D8%A7%D8%A1-%D9%85%D9%86-%D9%86%D9%87%D8%A7%D9%8A%D8%A9-%D9%86%D9%88%D9%86%D8%A8%D8%B1-%D8%A7%D9%84%D8%AC%D8%A7%D8%B1%D9%8A>"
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
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B2%D9%8A%D8%A7%D8%AF%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%81%D9%8A-%D9%85%D8%A8%D8%A7%D9%84%D8%BA-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1-%D8%B3%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D8%A7%D8%A8%D8%AA%D8%AF%D8%A7%D8%A1-%D9%85%D9%86-%D9%86%D9%87%D8%A7%D9%8A%D8%A9-%D9%86%D9%88%D9%86%D8%A8%D8%B1-%D8%A7%D9%84%D8%AC%D8%A7%D8%B1%D9%8A>"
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
                    "text": "Français <https://maroc.ma/fr/actualites/aide-sociale-directe-la-premiere-augmentation-entrera-en-vigueur-compter-de-la-fin-du-mois-de-novembre>"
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
                  },
                  {
                    "line": 81,
                    "text": "الأخبار <https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1>"
                  },
                  {
                    "line": 82,
                    "text": "الزيادة الأولى في مبالغ الدعم الاجتماعي المباشر ستدخل حيز التنفيذ ابتداء من نهاية نونبر الجاري"
                  },
                  {
                    "line": 83,
                    "text": "[image: Aide sociale directe: La première augmentation entrera en vigueur à compter de la fin du mois de novembre]"
                  },
                  {
                    "line": 84,
                    "text": "https://maroc.ma/sites/default/files/styles/news_details/public/2025-11/Akhannouch.png.webp?itok=uYO7le64 الأربعاء 26 نونبر 2025"
                  },
                  {
                    "line": 85,
                    "text": "أعلن رئيس الحكومة، عزيز أخنوش، يوم الثلاثاء 25 نونبر بمجلس المستشارين، أنه في سياق مجهودات الحكومة الرامية إلى التنزيل التدريجي للورش الملكي المتعلق بنظام الدعم الاجتماعي المباشر،"
                  },
                  {
                    "line": 86,
                    "text": "وتعزيز أثره الإيجابي على المستوى المعيشي للأسر المستحقة، ستدخل الزيادة الأولى في مبالغ الدعم حيز التنفيذ ابتداء من نهاية نونبر الجاري، وذلك دون أي تغيير في سعر غاز البوتان."
                  },
                  {
                    "line": 87,
                    "text": "وأوضح السيد أخنوش خلال جلسة الأسئلة الشفوية الشهرية حول السياسة العامة، التي خصصت لموضوع \"التنمية الترابية ورهانات تحقيق العدالة المجالية\"، أنه بموجب هذه الزيادة، ستبلغ قيمة الدعم"
                  },
                  {
                    "line": 88,
                    "text": "250 درهما عن كل طفل من الأطفال الثلاثة المتمدرسين الأوائل أو دون سن السادسة، و175 درهما عن كل طفل غير متمدرس."
                  },
                  {
                    "line": 89,
                    "text": "وأضاف أنه بالنسبة للأطفال اليتامى من جهة الأب، الذين تقل أعمارهم عن ست سنوات وما زالوا يتابعون دراستهم، فسيبلغ مبلغ الدعم 375 درهما عن كل طفل من الأطفال الثلاثة الأوائل، على أن لا"
                  },
                  {
                    "line": 90,
                    "text": "يقل الحد الأدنى للدعم المباشر لكل أسرة عن 500 درهم كيف ما كانت تركيبتها، وعلى وجه التحديد الأسر التي ليس لها أطفال أو لها طفل واحد."
                  },
                  {
                    "line": 91,
                    "text": "وأبرز أن الحكومة ستعمل على تنزيل الدعم الموجه للأطفال اليتامى والمهملين، نزلاء مؤسسات الرعاية الاجتماعية لتمكينهم من الاستفادة من ثمار الدولة الاجتماعية والتضامن المؤسساتي، تجسيدا"
                  },
                  {
                    "line": 92,
                    "text": "لإرادة جلالة الملك محمد السادس، وتعزيز فرص إدماجهم اقتصاديا واجتماعيا حال بلوغهم سن الرشد."
                  },
                  {
                    "line": 93,
                    "text": "وشدد السيد أخنوش على أن خيار الدولة الاجتماعية الذي تبناه المغرب هو ثمرة مسار مهيكل نابع من إرادة ملكية سامية، تم ترسيخها بإصرار ووضوح على امتداد السنوات الخمسة والعشرين الماضية،"
                  },
                  {
                    "line": 94,
                    "text": "حيث توج هذا المسار بإطلاق ورش تعميم الحماية الاجتماعية، باعتباره امتدادا للمبادرات الملكية السامية الهادفة إلى صون كرامة المواطنين وترسيخ مقومات العدالة الاجتماعية."
                  },
                  {
                    "line": 95,
                    "text": "وأبرز أنه بفضل التعبئة الشاملة لمؤسسات الدولة ومختلف الفاعلين، تمكنت المملكة في وقت وجيز من تنفيذ برنامج الدعم الاجتماعي، حيث تشمل منظومة الدعم حاليا أزيد من 4 ملايين أسرة تضم أكثر"
                  },
                  {
                    "line": 96,
                    "text": "من 12 مليون مستفيد، من بينهم ما يفوق 5 ملايين طفل، مشمولين بالحماية ضد مخاطر الطفولة، فضلا عن ما يناهز مليون ونصف مليون مستفيد يتجاوز سنهم الستين."
                  },
                  {
                    "line": 97,
                    "text": "(ومع: 25 نونبر 2025)"
                  },
                  {
                    "line": 98,
                    "text": "مشاركة"
                  },
                  {
                    "line": 99,
                    "text": "آخر الأخبار"
                  },
                  {
                    "line": 100,
                    "text": "[image: طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء]"
                  },
                  {
                    "line": 101,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/INDH.png.webp?itok=IXS5CHYh طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب"
                  },
                  {
                    "line": 102,
                    "text": "حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء 5 نونبر 2026"
                  },
                  {
                    "line": 103,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D9%86%D8%AC%D8%A9-%D8%A7%D9%84%D9%84%D8%AC%D9%86%D8%A9-%D8%A7%D9%84%D8%A5%D9%82%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D9%84%D9%84%D9%85%D8%A8%D8%A7%D8%AF%D8%B1%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D9%86%D9%85%D9%8A%D8%A9-%D8%A7%D9%84%D8%A8%D8%B4%D8%B1%D9%8A%D8%A9-%D8%AA%D8%AD%D8%AA%D9%81%D9%8A-%D8%A8%D8%A7%D9%84%D8%B4%D8%A8%D8%A7%D8%A8-%D8%AD%D8%A7%D9%85%D9%84%D9%8A-%D8%A7%D9%84%D9%85%D8%B4%D8%A7%D8%B1%D9%8A%D8%B9-%D8%A8%D9%85%D9%86%D8%A7%D8%B3%D8%A8%D8%A9-%D8%A7%D9%84%D8%B0%D9%83%D8%B1%D9%89>"
                  },
                  {
                    "line": 104,
                    "text": "[image: طاقة.. &quot;طاقة المغرب&quot; تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة الريحية &quot;بوجميل&quot;]"
                  },
                  {
                    "line": 105,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/Taqa.png.webp?itok=V__J4o6o طاقة.. \"طاقة المغرب\" تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة"
                  },
                  {
                    "line": 106,
                    "text": "الريحية \"بوجميل\" 5 نونبر 2026"
                  },
                  {
                    "line": 107,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D8%A7%D9%82%D8%A9-%D8%B7%D8%A7%D9%82%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D8%AA%D8%B3%D8%AA%D9%83%D9%85%D9%84-%D8%A7%D9%84%D8%AA%D9%85%D9%88%D9%8A%D9%84-%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A-%D9%84%D9%84%D9%85%D8%B1%D8%AD%D9%84%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%85%D9%86-%D9%85%D8%B4%D8%B1%D9%88%D8%B9-%D8%A7%D9%84%D9%85%D8%B2%D8%B1%D8%B9%D8%A9-%D8%A7%D9%84%D8%B1%D9%8A%D8%AD%D9%8A%D8%A9-%D8%A8%D9%88%D8%AC%D9%85%D9%8A%D9%84>"
                  },
                  {
                    "line": 108,
                    "text": "[image: الجامعة الدولية للرباط ومعهد المقاولة العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية]"
                  },
                  {
                    "line": 109,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/WhatsApp-Image-2026-11-05-at-11.48.00.jpeg.webp?itok=ConosTql الجامعة الدولية للرباط ومعهد المقاولة"
                  },
                  {
                    "line": 110,
                    "text": "العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية 5 نونبر 2026"
                  },
                  {
                    "line": 111,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A9-%D8%A7%D9%84%D8%AF%D9%88%D9%84%D9%8A%D8%A9-%D9%84%D9%84%D8%B1%D8%A8%D8%A7%D8%B7-%D9%88%D9%85%D8%B9%D9%87%D8%AF-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9-%D8%A8%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D9%8A%D8%A8%D8%B1%D9%85%D8%A7%D9%86-%D8%B4%D8%B1%D8%A7%D9%83%D8%A9-%D9%84%D9%84%D9%86%D9%87%D9%88%D8%B6-%D8%A8%D8%AD%D9%83%D8%A7%D9%85%D8%A9-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9>"
                  },
                  {
                    "line": 112,
                    "text": "[image: الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية لليقظة الصحية]"
                  },
                  {
                    "line": 113,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/AMMPS.png.webp?itok=eWZ9-2S3 الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية"
                  },
                  {
                    "line": 114,
                    "text": "لليقظة الصحية 5 نونبر 2026"
                  },
                  {
                    "line": 115,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D8%B1%D8%B3%D9%85%D9%8A-%D9%84%D9%85%D9%86%D8%B5%D8%AA%D9%8A-%E2%80%9CVigiMobile%E2%80%9D-%D9%88%E2%80%9DVigiUp%E2%80%9D-%D9%84%D8%AA%D8%B9%D8%B2%D9%8A%D8%B2-%D8%A7%D9%84%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D9%8A%D9%82%D8%B8%D8%A9-%D8%A7%D9%84%D8%B5%D8%AD%D9%8A%D8%A9>"
                  },
                  {
                    "line": 116,
                    "text": "[image: بلاغ من الديوان الملكي] https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/SM--1-.jpg.webp?itok=hRS_2GgQ بلاغ من الديوان الملكي 4 نونبر 2026"
                  },
                  {
                    "line": 117,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A8%D9%84%D8%A7%D8%BA-%D9%85%D9%86-%D8%A7%D9%84%D8%AF%D9%8A%D9%88%D8%A7%D9%86-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A-12>"
                  },
                  {
                    "line": 118,
                    "text": "تابع زيارتك لبوابتنا"
                  },
                  {
                    "line": 119,
                    "text": "[image: touristes] https://maroc.ma/sites/default/files/2024-12/Touristes.jpg السياح <https://maroc.ma/ar/%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%AD>"
                  },
                  {
                    "line": 120,
                    "text": "[image: Patrimoine] https://maroc.ma/sites/default/files/2024-12/Patrimoine-materiel.png التراث المادي"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 39330,
    "output_tokens": 107,
    "total_tokens": 39437,
    "provider_total_tokens": 39437,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27292,
    "cache_write_input_tokens": 12037
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9807849790004184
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
              "document_id": "MA-ASD-INCREASE",
              "max_lines": 17,
              "page": 1,
              "start_line": 121
            },
            "name": "read_document",
            "toolUseId": "tooluse_owNeQ0hJVLL5mSP5hSomRj",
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
        "inputTokens": 12037,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27292,
    "cacheReadInputTokens": 27292,
    "cacheWriteInputTokenCount": 12037,
    "cacheWriteInputTokens": 12037,
    "inputTokens": 1,
    "outputTokens": 107,
    "serverToolUsage": {},
    "totalTokens": 39437
  },
  "metrics": {
    "latencyMs": 1571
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
            "document_id": "MA-ASD-INCREASE",
            "max_lines": 17,
            "page": 1,
            "start_line": 121
          },
          "name": "read_document",
          "toolUseId": "tooluse_owNeQ0hJVLL5mSP5hSomRj",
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
          "toolUseId": "tooluse_owNeQ0hJVLL5mSP5hSomRj",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-ASD-INCREASE",
                  "title": "الزيادة الأولى في مبالغ الدعم الاجتماعي المباشر",
                  "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%B2%D9%8A%D8%A7%D8%AF%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%81%D9%8A-%D9%85%D8%A8%D8%A7%D9%84%D8%BA-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1-%D8%B3%D8%AA%D8%AF%D8%AE%D9%84-%D8%AD%D9%8A%D8%B2-%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0-%D8%A7%D8%A8%D8%AA%D8%AF%D8%A7%D8%A1-%D9%85%D9%86-%D9%86%D9%87%D8%A7%D9%8A%D8%A9-%D9%86%D9%88%D9%86%D8%A8%D8%B1-%D8%A7%D9%84%D8%AC%D8%A7%D8%B1%D9%8A",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T15:59:08.939963+00:00",
                  "sha256": "5540e732ed3ed2c43546925dd3c5649e6fdaec32c266acf933d88a6ebc918505",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    137
                  ]
                },
                "page": 1,
                "total_lines": 137,
                "start_line": 121,
                "end_line": 137,
                "next_line": null,
                "lines": [
                  {
                    "line": 121,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 122,
                    "text": "[image: Patrimoine Immatériel] https://maroc.ma/sites/default/files/2024-12/patrimoine-immateriel_0.png التراث غير المادي"
                  },
                  {
                    "line": 123,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%BA%D9%8A%D8%B1-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 124,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg <https://maroc.ma/ar>"
                  },
                  {
                    "line": 125,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 126,
                    "text": "[image] https://maroc.ma/HTML/assets/images/apple-store.png [image: AppStore] https://maroc.ma/sites/default/files/2024-12/Download_on_the_App_Store_Badge_AR_RGB_blk_102417.png"
                  },
                  {
                    "line": 127,
                    "text": "<https://apps.apple.com/us/app/portail-national-du-maroc/id1190551995>"
                  },
                  {
                    "line": 128,
                    "text": "[image: PlayStore] https://maroc.ma/sites/default/files/2024-12/GetItOnGooglePlay_Badge_Web_color_Arabic-o.png <https://play.google.com/store/apps/details?id=ma.maroc.portail>"
                  },
                  {
                    "line": 129,
                    "text": "[image] https://maroc.ma/HTML/assets/images/play-store.png"
                  },
                  {
                    "line": 130,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/mjcc_white.svg <https://mjcc.gov.ma/fr/departements/communication/>"
                  },
                  {
                    "line": 131,
                    "text": "<https://www.facebook.com/portailmaroc.ma/>"
                  },
                  {
                    "line": 132,
                    "text": "<https://x.com/Portailmaroc_ma>"
                  },
                  {
                    "line": 133,
                    "text": "<https://www.youtube.com/@PortailMaroc_Ma>"
                  },
                  {
                    "line": 134,
                    "text": "<https://www.instagram.com/portailmaroc_ma/>"
                  },
                  {
                    "line": 135,
                    "text": "الشروط العامة للاستخدام <https://maroc.ma/ar/%D8%A7%D9%84%D8%B4%D8%B1%D9%88%D8%B7-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D9%84%D8%A7%D8%B3%D8%AA%D8%AE%D8%AF%D8%A7%D9%85>"
                  },
                  {
                    "line": 136,
                    "text": "اتصل بنا <https://maroc.ma/cdn-cgi/l/email-protection#f2919d9c86939186b29f93809d91dc9f93>"
                  },
                  {
                    "line": 137,
                    "text": "وزارة الشباب والثقافة والتواصل © 2026 -جميع الحقوق محفوظة"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 41278,
    "output_tokens": 131,
    "total_tokens": 41409,
    "provider_total_tokens": 41409,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 39329,
    "cache_write_input_tokens": 1948
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.028584939999746
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أقرأ خبر الأرامل كاملاً."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "MA-ASD-WIDOWS",
              "max_lines": 120,
              "page": 1,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_nRt5GDqTm2w4l90qo597x7",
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
        "inputTokens": 1948,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 39329,
    "cacheReadInputTokens": 39329,
    "cacheWriteInputTokenCount": 1948,
    "cacheWriteInputTokens": 1948,
    "inputTokens": 1,
    "outputTokens": 131,
    "serverToolUsage": {},
    "totalTokens": 41409
  },
  "metrics": {
    "latencyMs": 1579
  }
}
```

### Model text, verbatim

الآن أقرأ خبر الأرامل كاملاً.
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
        "text": "الآن أقرأ خبر الأرامل كاملاً."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "MA-ASD-WIDOWS",
            "max_lines": 120,
            "page": 1,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_nRt5GDqTm2w4l90qo597x7",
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
          "toolUseId": "tooluse_nRt5GDqTm2w4l90qo597x7",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-ASD-WIDOWS",
                  "title": "استفادة390ألف أرملة من برنامج الدعم الاجتماعي المباشر",
                  "url": "https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D8%B3%D8%AA%D9%81%D8%A7%D8%AF%D8%A9-390-%D8%A3%D9%84%D9%81-%D8%A3%D8%B1%D9%85%D9%84%D8%A9-%D9%85%D9%86-%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T15:59:08.940645+00:00",
                  "sha256": "12fc434e3ae9d8b274ec185cf4380eff797fcde98f373aaff7491a492ffe5ce9",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    131
                  ]
                },
                "page": 1,
                "total_lines": 131,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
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
                    "text": "Français <https://maroc.ma/fr/actualites/environ-390000-veuves-beneficient-du-programme-daide-sociale-directe>"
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
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D8%B3%D8%AA%D9%81%D8%A7%D8%AF%D8%A9-390-%D8%A3%D9%84%D9%81-%D8%A3%D8%B1%D9%85%D9%84%D8%A9-%D9%85%D9%86-%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1>"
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
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D8%B3%D8%AA%D9%81%D8%A7%D8%AF%D8%A9-390-%D8%A3%D9%84%D9%81-%D8%A3%D8%B1%D9%85%D9%84%D8%A9-%D9%85%D9%86-%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1>"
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
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D8%B3%D8%AA%D9%81%D8%A7%D8%AF%D8%A9-390-%D8%A3%D9%84%D9%81-%D8%A3%D8%B1%D9%85%D9%84%D8%A9-%D9%85%D9%86-%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1>"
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
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D8%B3%D8%AA%D9%81%D8%A7%D8%AF%D8%A9-390-%D8%A3%D9%84%D9%81-%D8%A3%D8%B1%D9%85%D9%84%D8%A9-%D9%85%D9%86-%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%8A-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B4%D8%B1>"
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
                    "text": "Français <https://maroc.ma/fr/actualites/environ-390000-veuves-beneficient-du-programme-daide-sociale-directe>"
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
                  },
                  {
                    "line": 81,
                    "text": "الأخبار <https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1>"
                  },
                  {
                    "line": 82,
                    "text": "استفادة 390 ألف أرملة من برنامج الدعم الاجتماعي المباشر"
                  },
                  {
                    "line": 83,
                    "text": "[image: استفادة 390 ألف أرملة من برنامج الدعم الاجتماعي المباشر] https://maroc.ma/sites/default/files/styles/news_details/public/2026-01/Daam-veuves.png.webp?itok=q9vG_2F1 الجمعة"
                  },
                  {
                    "line": 84,
                    "text": "16 يناير 2026"
                  },
                  {
                    "line": 85,
                    "text": "أفاد الوزير المكلف بالعلاقات مع البرلمان، الناطق الرسمي باسم الحكومة، مصطفى بايتاس، يوم الخميس 15 يناير، بأن عدد الأرامل المستفيدات من برنامج الدعم الاجتماعي المباشر بلغ 390 ألف"
                  },
                  {
                    "line": 86,
                    "text": "أرملة."
                  },
                  {
                    "line": 87,
                    "text": "وأوضح السيد بايتاس، في معرض رده على سؤال خلال لقاء مع الصحافة عقب انعقاد مجلس الحكومة، أن منظومة الدعم الاجتماعي باتت تشمل 3,9 مليون أسرة، مذكرا بأن الغلاف المالي المخصص لورش تعميم"
                  },
                  {
                    "line": 88,
                    "text": "الحماية الاجتماعية بلغ 41,5 مليار درهم برسم السنة الجارية."
                  },
                  {
                    "line": 89,
                    "text": "وأكد الوزير أن أعداد المستفيدين من هذه المنظومة تضاعفت أربع مرات، لافتا إلى أن هذا الدعم يجسد أحد الركائز الأساسية لرؤية الحكومة في شقها المرتبط بإقرار الدولة الاجتماعية."
                  },
                  {
                    "line": 90,
                    "text": "وأضاف أن الحكومة منكبة على التنفيذ الفعلي لورش الدعم الاجتماعي، مؤكدا انفتاحها على مناقشة وتطوير مسار هذا الورش بما يضمن معالجة الاختلالات الممكنة."
                  },
                  {
                    "line": 91,
                    "text": "(ومع: 15 يناير 2026)"
                  },
                  {
                    "line": 92,
                    "text": "مشاركة"
                  },
                  {
                    "line": 93,
                    "text": "آخر الأخبار"
                  },
                  {
                    "line": 94,
                    "text": "[image: طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء]"
                  },
                  {
                    "line": 95,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/INDH.png.webp?itok=IXS5CHYh طنجة.. اللجنة الإقليمية للمبادرة الوطنية للتنمية البشرية تحتفي بالشباب"
                  },
                  {
                    "line": 96,
                    "text": "حاملي المشاريع بمناسبة الذكرى الـ51 للمسيرة الخضراء 5 نونبر 2026"
                  },
                  {
                    "line": 97,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D9%86%D8%AC%D8%A9-%D8%A7%D9%84%D9%84%D8%AC%D9%86%D8%A9-%D8%A7%D9%84%D8%A5%D9%82%D9%84%D9%8A%D9%85%D9%8A%D8%A9-%D9%84%D9%84%D9%85%D8%A8%D8%A7%D8%AF%D8%B1%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D9%86%D9%85%D9%8A%D8%A9-%D8%A7%D9%84%D8%A8%D8%B4%D8%B1%D9%8A%D8%A9-%D8%AA%D8%AD%D8%AA%D9%81%D9%8A-%D8%A8%D8%A7%D9%84%D8%B4%D8%A8%D8%A7%D8%A8-%D8%AD%D8%A7%D9%85%D9%84%D9%8A-%D8%A7%D9%84%D9%85%D8%B4%D8%A7%D8%B1%D9%8A%D8%B9-%D8%A8%D9%85%D9%86%D8%A7%D8%B3%D8%A8%D8%A9-%D8%A7%D9%84%D8%B0%D9%83%D8%B1%D9%89>"
                  },
                  {
                    "line": 98,
                    "text": "[image: طاقة.. &quot;طاقة المغرب&quot; تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة الريحية &quot;بوجميل&quot;]"
                  },
                  {
                    "line": 99,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/Taqa.png.webp?itok=V__J4o6o طاقة.. \"طاقة المغرب\" تستكمل التمويل المالي للمرحلة الأولى من مشروع المزرعة"
                  },
                  {
                    "line": 100,
                    "text": "الريحية \"بوجميل\" 5 نونبر 2026"
                  },
                  {
                    "line": 101,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%B7%D8%A7%D9%82%D8%A9-%D8%B7%D8%A7%D9%82%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D8%AA%D8%B3%D8%AA%D9%83%D9%85%D9%84-%D8%A7%D9%84%D8%AA%D9%85%D9%88%D9%8A%D9%84-%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A-%D9%84%D9%84%D9%85%D8%B1%D8%AD%D9%84%D8%A9-%D8%A7%D9%84%D8%A3%D9%88%D9%84%D9%89-%D9%85%D9%86-%D9%85%D8%B4%D8%B1%D9%88%D8%B9-%D8%A7%D9%84%D9%85%D8%B2%D8%B1%D8%B9%D8%A9-%D8%A7%D9%84%D8%B1%D9%8A%D8%AD%D9%8A%D8%A9-%D8%A8%D9%88%D8%AC%D9%85%D9%8A%D9%84>"
                  },
                  {
                    "line": 102,
                    "text": "[image: الجامعة الدولية للرباط ومعهد المقاولة العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية]"
                  },
                  {
                    "line": 103,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/WhatsApp-Image-2026-11-05-at-11.48.00.jpeg.webp?itok=ConosTql الجامعة الدولية للرباط ومعهد المقاولة"
                  },
                  {
                    "line": 104,
                    "text": "العائلية بالمغرب يبرمان شراكة للنهوض بحكامة المقاولات العائلية 5 نونبر 2026"
                  },
                  {
                    "line": 105,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%AC%D8%A7%D9%85%D8%B9%D8%A9-%D8%A7%D9%84%D8%AF%D9%88%D9%84%D9%8A%D8%A9-%D9%84%D9%84%D8%B1%D8%A8%D8%A7%D8%B7-%D9%88%D9%85%D8%B9%D9%87%D8%AF-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9-%D8%A8%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8-%D9%8A%D8%A8%D8%B1%D9%85%D8%A7%D9%86-%D8%B4%D8%B1%D8%A7%D9%83%D8%A9-%D9%84%D9%84%D9%86%D9%87%D9%88%D8%B6-%D8%A8%D8%AD%D9%83%D8%A7%D9%85%D8%A9-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%88%D9%84%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D8%A7%D8%A6%D9%84%D9%8A%D8%A9>"
                  },
                  {
                    "line": 106,
                    "text": "[image: الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية لليقظة الصحية]"
                  },
                  {
                    "line": 107,
                    "text": "https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/AMMPS.png.webp?itok=eWZ9-2S3 الإطلاق الرسمي لمنصتي “VigiMobile” و”VigiUp” لتعزيز المنظومة الوطنية"
                  },
                  {
                    "line": 108,
                    "text": "لليقظة الصحية 5 نونبر 2026"
                  },
                  {
                    "line": 109,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D9%84%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D8%B1%D8%B3%D9%85%D9%8A-%D9%84%D9%85%D9%86%D8%B5%D8%AA%D9%8A-%E2%80%9CVigiMobile%E2%80%9D-%D9%88%E2%80%9DVigiUp%E2%80%9D-%D9%84%D8%AA%D8%B9%D8%B2%D9%8A%D8%B2-%D8%A7%D9%84%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D9%8A%D9%82%D8%B8%D8%A9-%D8%A7%D9%84%D8%B5%D8%AD%D9%8A%D8%A9>"
                  },
                  {
                    "line": 110,
                    "text": "[image: بلاغ من الديوان الملكي] https://maroc.ma/sites/default/files/styles/846x448_actualites/public/2026-11/SM--1-.jpg.webp?itok=hRS_2GgQ بلاغ من الديوان الملكي 4 نونبر 2026"
                  },
                  {
                    "line": 111,
                    "text": "<https://maroc.ma/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A8%D9%84%D8%A7%D8%BA-%D9%85%D9%86-%D8%A7%D9%84%D8%AF%D9%8A%D9%88%D8%A7%D9%86-%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A-12>"
                  },
                  {
                    "line": 112,
                    "text": "تابع زيارتك لبوابتنا"
                  },
                  {
                    "line": 113,
                    "text": "[image: touristes] https://maroc.ma/sites/default/files/2024-12/Touristes.jpg السياح <https://maroc.ma/ar/%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%AD>"
                  },
                  {
                    "line": 114,
                    "text": "[image: Patrimoine] https://maroc.ma/sites/default/files/2024-12/Patrimoine-materiel.png التراث المادي"
                  },
                  {
                    "line": 115,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 116,
                    "text": "[image: Patrimoine Immatériel] https://maroc.ma/sites/default/files/2024-12/patrimoine-immateriel_0.png التراث غير المادي"
                  },
                  {
                    "line": 117,
                    "text": "<https://maroc.ma/ar/%D8%AB%D9%82%D8%A7%D9%81%D8%A9-%D8%A7%D9%84%D9%85%D8%BA%D8%B1%D8%A8/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AB-%D8%BA%D9%8A%D8%B1-%D8%A7%D9%84%D9%85%D8%A7%D8%AF%D9%8A>"
                  },
                  {
                    "line": 118,
                    "text": "[image: maroc] https://maroc.ma/sites/default/files/2024-12/Logo_MAROCMA_AR.svg <https://maroc.ma/ar>"
                  },
                  {
                    "line": 119,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 120,
                    "text": "[image] https://maroc.ma/HTML/assets/images/apple-store.png [image: AppStore] https://maroc.ma/sites/default/files/2024-12/Download_on_the_App_Store_Badge_AR_RGB_blk_102417.png"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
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
    "input_tokens": 51987,
    "output_tokens": 8534,
    "total_tokens": 60521,
    "provider_total_tokens": 60521,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 41277,
    "cache_write_input_tokens": 10709
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 89.9255301889998
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ الآن كل المعلومات اللازمة. سأبني الملفين وأحفظهما."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "asd-morocco-guide-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "guide.md",
                  "content": "# دليل الدعم الاجتماعي المباشر بالمغرب — جواب إرشادي مقارن\n\n> **تحذير زمني مهم:** هذا الدليل مبني على ثلاث وثائق محفوظة من موقع maroc.ma، التقطت في نونبر 2026، ولا تحمل أيٌّ منها تاريخ نشر رسمياً ولا حقل \"سريان فعلي\". الأخبار الواردة فيها تعكس تصريحات حكومية بتاريخَي 25 نونبر 2025 (خبر الزيادة) و15 يناير 2026 (خبر الأرامل). صفحة البرامج العامة لا تحمل تاريخاً. لا يثبت أيٌّ من هذه الوثائق أن المبالغ المُعلنة لا تزال سارية اليوم (تاريخ القراءة). وهذا الدليل لا يُعدّ وثيقة تحقق استحقاق رسمية.\n\n---\n\n## 1. ماذا تفعل الأسرة قبل طلب الاستفادة؟\n\nتشترط الصفحة العامة للدعم الاجتماعي المرور بـ **4 مراحل متتابعة** قبل تلقي أي دعم:\n\n| المرحلة | الوصف | البوابة |\n|---|---|---|\n| 1 — التسجيل في RNP | الحصول على المعرّف الرقمي المدني والاجتماعي لكل فرد في الأسرة، وهو **خطوة إلزامية** | rnp.ma |\n| 2 — التسجيل في RSU | تسجيل الأسرة واحتساب المؤشر الاجتماعي والاقتصادي | rsu.ma |\n| 3 — تقييم الاستحقاق | معالجة تلقائية للطلب بناءً على عتبة المؤشر المحددة | — |\n| 4 — الاستفادة | تلقي الدعم المالي أو تفعيل الخدمة للمستحقين | — |\n\n**مصدر:** [MA-SOCIAL#p1:L111-L128]\n\nملاحظة: الصفحة العامة لا تحدد **قيمة عتبة** المؤشر ولا الوثائق الإضافية الورقية إن وُجدت. صياغة \"معالجة تلقائية\" تعني ظاهرياً أن القرار يصدر من النظام دون إجراء يدوي، لكن الوثائق لا تشرح ما يحدث عند الاعتراض أو التصحيح.\n\n---\n\n## 2. التفريق بين الإعانات داخل برنامج ASD\n\nيشمل برنامج **الدعم الاجتماعي المباشر (ASD)** ثلاثة أنواع مختلفة:\n\n### أ) الإعانة الإجرائية (الحد الأدنى للأسرة)\n- **المبلغ (وفق الصفحة العامة):** 500 درهم شهرياً مبلغ ثابت\n- **المستهدَف:** الأسر أو الأفراد في وضعية هشاشة، **سواء كان لديهم أولاد أو لا**\n- **مصدر:** [MA-SOCIAL#p1:L83-L84]\n- **تحديث بخبر الزيادة:** أكّد الخبر (25 نونبر 2025) أن الحد الأدنى للدعم المباشر لكل أسرة **لن يقل عن 500 درهم** بعد الزيادة كيفما كانت تركيبتها، وبالتحديد الأسر التي ليس لها أطفال أو لها طفل واحد. [MA-ASD-INCREASE#p1:L90-L90]\n  - **تنبيه:** الصفحة العامة تسمي هذا \"الإعانة الإجرائية\" بينما خبر الزيادة يستخدم عبارة \"الحد الأدنى للدعم المباشر لكل أسرة\" — التسميتان تبدوان لنفس المكوّن لكنهما لم تُربطا صراحةً في نص واحد.\n\n### ب) إعانات الحماية من المخاطر المرتبطة بالطفولة (منحة الأطفال)\n- **الوصف العام (صفحة البرامج):** دعم مالي للأسر الحاضنة للأطفال، يشمل منحة شهرية، دعماً تكميلياً حسب وضعية الطفل، منحة الولادة، ومنحة الدخول المدرسي. [MA-SOCIAL#p1:L86-L87]\n- **المبالغ المُعلنة في خبر الزيادة (25 نونبر 2025):**\n  - **250 درهماً** شهرياً عن كل طفل من الأطفال **الثلاثة الأوائل** المتمدرسين أو الذين دون سن السادسة [MA-ASD-INCREASE#p1:L87-L88]\n  - **175 درهماً** شهرياً عن كل طفل غير متمدرس [MA-ASD-INCREASE#p1:L88-L88]\n\n  > **تنبيه صياغي بالغ الأهمية:** الخبر يقول \"250 درهما عن كل طفل من الأطفال الثلاثة المتمدرسين الأوائل **أو** دون سن السادسة\". هذه الصياغة ملتبسة: هل يكفي الطفل أن يكون دون سن السادسة حتى وإن لم يكن متمدرساً؟ أم أن \"دون السادسة\" استثناء من اشتراط التمدرس تعليقاً على صغر السن؟ النص لا يُحسم هذا الاحتمال صراحةً، ولا يوجد في الوثائق ما يُرفع به اللبس.\n\n### ج) الإعانة الخاصة (الأطفال اليتامى والمهملون في مؤسسات الرعاية)\n- **الوصف العام (صفحة البرامج):** مخصصة للأطفال اليتامى أو المهملين في مؤسسات الرعاية الاجتماعية، تُدفع في حساب باسم الطفل. [MA-SOCIAL#p1:L80-L81]\n- **المبلغ في خبر الزيادة:** بالنسبة للأطفال **اليتامى من جهة الأب** الذين تقل أعمارهم عن ست سنوات وما زالوا يتابعون دراستهم: **375 درهماً** عن كل طفل من الأطفال **الثلاثة الأوائل**. [MA-ASD-INCREASE#p1:L89-L90]\n\n  > **تنبيه توافق:** الصفحة العامة تصف \"يتامى أو مهملين\" بوجه عام، بينما خبر الزيادة يخص \"اليتامى من جهة الأب فقط\" ويضيف شرطَي العمر والتمدرس. هذا التضييق في التعريف موجود في خبر الزيادة فحسب ولم يُوضَّح إذا كانت الشرائح الأخرى تندرج ضمن فئات أخرى أم لا.\n  > الخبر أضاف أيضاً أن الحكومة ستعمل على \"تنزيل الدعم الموجه للأطفال اليتامى والمهملين نزلاء مؤسسات الرعاية الاجتماعية\" [MA-ASD-INCREASE#p1:L91-L92] مما يُشير إلى أن هذا المكوّن كان قيد الإعداد وقت التصريح، لا سارياً بالكامل.\n\n---\n\n## 3. التمييز بين ASD وبقية برامج الدعم\n\n### التأمين الإجباري عن المرض (AMO)\n- **ليس منحة نقدية** بل تغطية صحية شاملة للأشخاص غير القادرين على دفع اشتراكات التأمين.\n- يضمن الولوج **المجاني** للخدمات الصحية الأساسية.\n- يُدار عبر بوابة amotadamon.ma\n- **لا تشابه مع ASD** من حيث الطبيعة: ASD دعم نقدي دوري، أما AMO فخدمة صحية.\n- **مصدر:** [MA-SOCIAL#p1:L103-L106]\n\n### الدعم المباشر للسكن\n- **منحة مالية** تصل إلى **100 ألف درهم** لاقتناء سكن رئيسي لا يتجاوز ثمنه 700 ألف درهم.\n- هذه دفعة **لمرة واحدة** مرتبطة بعملية اقتناء عقار، لا منحة شهرية متكررة.\n- يُدار عبر بوابة daamsakane.ma\n- **لا تشابه مع ASD** من حيث الدورية أو المستهدف.\n- **مصدر:** [MA-SOCIAL#p1:L107-L110]\n\n---\n\n## 4. موازنة صفحة البرامج العامة مع خبر الزيادة\n\n| البند | صفحة البرامج العامة (MA-SOCIAL) | خبر الزيادة (MA-ASD-INCREASE) |\n|---|---|---|\n| تاريخ/زمن المحتوى | لا يُعرف؛ صفحة إرشادية ثابتة | تصريح 25 نونبر 2025، نُشر 26 نونبر 2025 |\n| مبلغ الأطفال المتمدرسين/دون 6 سنوات | لا تذكر رقماً | 250 درهم (أول 3 أطفال) |\n| مبلغ الأطفال غير المتمدرسين | لا تذكر رقماً | 175 درهم |\n| مبلغ أطفال اليتامى من الأب | لا تذكر رقماً | 375 درهم (أول 3، دون 6 سنوات، متمدرسون) |\n| الحد الأدنى للأسرة | 500 درهم كمبلغ ثابت (الإعانة الإجرائية) | 500 درهم (لا يقل الدعم عن ذلك) |\n| وصف الأنواع الثلاثة | وصف مختصر بلا أرقام | أرقام بلا تسميات المكوّنات الثلاثة |\n| الإعانة الخاصة (مؤسسات الرعاية) | مذكورة كمكوّن قائم | مذكورة كمكوّن \"سيُنزَّل\" (صيغة مستقبلية) |\n| نطاق المبالغ | عام (500 درهم إجرائي فقط) | الزيادة الأولى (المبالغ الجديدة بعد الرفع) |\n\n**خلاصة الموازنة:** الصفحة العامة تعطي الهيكل المفاهيمي (الأنواع الثلاثة)؛ خبر الزيادة يعطي الأرقام المُعلنة لتاريخ محدد. لا يوجد في الوثائق وثيقة تدمج الاثنتين في نص رسمي واحد، ولا ما يُثبت أن تلك الأرقام هي الأرقام **الجارية** بعد نونبر 2026 (تاريخ الالتقاط).\n\n---\n\n## 5. تحليل خبر الزيادة: الزمن وما يثبت وما لا يثبت\n\n**زمن الخبر:** صدر عن تصريح رئيس الحكومة عزيز أخنوش يوم الثلاثاء 25 نونبر 2025 بمجلس المستشارين، ونُشر الخبر يوم الأربعاء 26 نونبر 2025. [MA-ASD-INCREASE#p1:L84-L85]\n\n**ما يثبته الخبر:**\n- أن الزيادة كانت **ستدخل حيز التنفيذ ابتداء من نهاية نونبر 2025**، أي أنها إعلان نية/قرار لا تقرير تنفيذ مكتمل. [MA-ASD-INCREASE#p1:L85-L86]\n- المبالغ المُعلنة المفصّلة أعلاه.\n- أن الزيادة وصفت بـ\"الأولى\" مما يُشير ضمنياً إلى احتمال زيادات لاحقة.\n- أن أعداد المستفيدين وقتها تجاوزت 4 ملايين أسرة وأكثر من 12 مليون مستفيد. [MA-ASD-INCREASE#p1:L95-L96]\n\n**ما لا يثبته الخبر:**\n- لا يُثبت أن هذه المبالغ هي الأسعار **الحالية** في تاريخ القراءة (نونبر 2026).\n- لا يحدد المبالغ **قبل** الزيادة (أرقام مرجعية للمقارنة).\n- لا يذكر مبلغ الدعم للأسر ذات الأطفال الكبار (ما فوق 6 سنوات، غير متمدرسين وفوق الحد الأدنى).\n- لا يحدد عدد الأطفال الأقصى المغطى في الحساب (الخبر يذكر \"الثلاثة الأوائل\" دون توضيح ما يصرف عن الرابع وما بعده).\n\n---\n\n## 6. تحليل خبر الأرامل: الزمن وما يثبت وما لا يثبت\n\n**زمن الخبر:** تصريح وزير الناطق مصطفى بايتاس يوم الخميس 15 يناير 2026، نُشر الجمعة 16 يناير 2026. [MA-ASD-WIDOWS#p1:L83-L85]\n\n**ما يثبته الخبر:**\n- أن عدد الأرامل المستفيدات من ASD بلغ **390 ألف أرملة** في التاريخ المذكور. [MA-ASD-WIDOWS#p1:L84-L86]\n- أن إجمالي الأسر المشمولة بالمنظومة وقتها بلغ **3,9 مليون أسرة**. [MA-ASD-WIDOWS#p1:L87-L88]\n- أن الغلاف المالي للحماية الاجتماعية بلغ **41,5 مليار درهم** برسم السنة الجارية (2026). [MA-ASD-WIDOWS#p1:L87-L88]\n- أن أعداد المستفيدين تضاعفت أربع مرات. [MA-ASD-WIDOWS#p1:L89-L89]\n\n**ما لا يثبته الخبر:**\n- لا يذكر **أي مبلغ** يُصرف للأرملة كحد أدنى خاص بها أو بوصفها رباً للأسرة.\n- لا يوضح إذا كانت الأرملة تُعامَل كأسرة مستقلة بالكامل أم تدخل ضمن قواعد الإعانة الإجرائية العامة (500 درهم).\n- رقم 390 ألف يعكس **لحظة يناير 2026** ولا يثبت الرقم الحالي.\n\n**ملاحظة على موازنة خبرَي الزيادة والأرامل:**\n- خبر الزيادة (نونبر 2025): 4 ملايين أسرة + 12 مليون مستفيد.\n- خبر الأرامل (يناير 2026، أي بعد شهر ونصف): 3,9 مليون أسرة.\n- الفارق في الأرقام (4 مقابل 3,9 مليون) لا يعني تراجعاً بالضرورة؛ فالأول قيل \"أزيد من 4 ملايين\" بصيغة تقديرية، والثاني \"3,9 مليون\" بصيغة أكثر دقة. الوثائق لا تشرح هذا الفارق.\n\n---\n\n## 7. ما يبقى من اللبس والصياغة الملتبسة (غير مُصلَحة)\n\n1. **\"متمدرسين أو دون سن السادسة\"** (خبر الزيادة، السطر 88): \"أو\" تُبقي احتمالين: هل هي شروط بديلة مستقلة أم أن الطفل دون السادسة يُعدّ كالمتمدرس تلقائياً؟\n2. **تسمية \"الإعانة الإجرائية\" مقابل \"الحد الأدنى للدعم\"**: صفحة البرامج ورد فيها \"مبلغ ثابت 500 درهم\" للإعانة الإجرائية، وخبر الزيادة أشار إلى \"لا يقل الحد الأدنى عن 500 درهم\". السؤال الغائب: هل يعني ذلك أن الإعانة الإجرائية نفسها لم ترتفع عن 500؟ أم أن ال500 مؤكدة كحد أدنى وقد يزيد عليها شيء آخر؟\n3. **\"الإعانة الخاصة\" وصياغة \"سيُنزَّل\"**: خبر الزيادة استخدم الفعل المضارع للدلالة على مستقبل (\"ستعمل الحكومة على تنزيل الدعم الموجه للأطفال اليتامى\") مما يعني أن هذا المكوّن لم يكن مُفعَّلاً تماماً وقت التصريح، خلافاً للصفحة العامة التي تصفه كمكوّن قائم.\n4. **غياب شروط الاستحقاق الفردي للأرملة**: خبر الأرامل لم يُحدد إذا كانت الأرملة تستفيد كرب أسرة بنفس الشروط أو بشروط خاصة، مما يجعل تفسير الاستحقاق الفردي لها غير قابل للتحقق من هذه الوثائق.\n\n---\n\n## 8. البرامج الأخرى في المنظومة (خارج ASD مباشرة)\n\n| البرنامج | الطبيعة | الفئة المستهدفة |\n|---|---|---|\n| دعم ضحايا الكوارث الطبيعية | مساعدات عاجلة وتعويضات | متضررو الزلازل والفيضانات |\n| الدعم الاجتماعي للأشخاص في وضعية إعاقة | محاور متعددة (أجهزة، تمدرس، تشغيل) | المعاقون، منذ 2015 |\n| برنامج الأرامل في وضعية هشاشة | مساعدة للأرامل بدون دخل قار | أرامل، أُطلق مطلع 2015 |\n| AMO (تأمين صحي) | تغطية صحية مجانية | غير القادرين على الاشتراك |\n| دعم السكن | منحة شراء عقار مرة واحدة | مقتني السكن الأول دون 700K درهم |\n\n**مصادر:** [MA-SOCIAL#p1:L90-L110] — ملاحظة: برنامج الأرامل (2015) ذُكر في الصفحة العامة بوصفه برنامجاً يندمج حالياً مع السجل الاجتماعي الموحد وفق القانون 72.18 [MA-SOCIAL#p1:L98-L100]، مما يُشير إلى أنه قد صار جزءاً من ASD أو مدمجاً معه — لكن الوثائق لا توضح العلاقة القانونية الدقيقة بين البرنامجين.\n\n---\n\n## 9. أسئلة الاستكمال (المعلومات الناقصة من الوثائق)\n\n1. ما المبلغ الأصلي (قبل الزيادة) لكل فئة طفل؟\n2. هل الأرملة التي تقوم مقام رب الأسرة تستفيد كأسرة عادية أم بشروط مختلفة؟\n3. ماذا يُصرف عن الطفل الرابع وما بعده (الخبر يتحدث فقط عن \"الثلاثة الأوائل\")؟\n4. ما القيمة الفعلية للإعانة الخاصة (اليتامى في مؤسسات الرعاية) بعد التنزيل؟\n5. هل ارتفعت الإعانة الإجرائية (500 درهم) ضمن الزيادة أم بقيت ثابتة؟\n6. هل هناك زيادة ثانية مُعلنة بعد نونبر 2025؟ (الخبر وصف الزيادة بـ\"الأولى\")\n7. ما عتبة المؤشر الاجتماعي الدقيقة للاستحقاق؟\n8. كيف يتعامل النظام مع الأسر الجديدة التي لم تسجل بعد في RNP/RSU؟\n9. هل رقم 390 ألف أرملة (يناير 2026) شامل لجميع الفئات أم لأرامل اجتمعت فيهن شروط بعينها؟\n10. ما الفرق التشغيلي بين \"برنامج الأرامل 2015\" و\"الأرملة ضمن ASD\"؟\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"_sources\": {\n    \"increase_news\": \"MA-ASD-INCREASE — خبر نُشر 26 نونبر 2025 عن تصريح رئيس الحكومة بمجلس المستشارين يوم 25 نونبر 2025\",\n    \"widows_news\": \"MA-ASD-WIDOWS — خبر نُشر 16 يناير 2026 عن تصريح وزير الناطق بايتاس يوم 15 يناير 2026\",\n    \"general_page\": \"MA-SOCIAL — صفحة برامج الدعم الاجتماعي العامة، لا تاريخ نشر محدد\"\n  },\n  \"_field_conditions\": {\n    \"increase_news_date\": \"تاريخ نشر الخبر على الموقع (الأربعاء 26 نونبر 2025). الإعلان الحكومي كان في 25 نونبر 2025.\",\n    \"announced_start_month\": \"الشهر المُعلن لبدء تطبيق الزيادة: نهاية نونبر 2025 (الجاري في وقت التصريح). لم يُحدَّد يوم بعينه.\",\n    \"school_or_under6_first3_mad\": \"المبلغ الشهري المُعلن في خبر الزيادة عن كل طفل من الثلاثة الأوائل المتمدرسين أو دون سن السادسة. الصياغة ملتبسة: هل 'أو' تعني شرطاً بديلاً أم استثناءً للصغار؟ لا يُثبت هذا الرقم استمراره حتى اليوم.\",\n    \"non_school_child_mad\": \"المبلغ الشهري المُعلن عن كل طفل غير متمدرس. مصدره خبر الزيادة فقط.\",\n    \"father_orphan_first3_mad\": \"المبلغ المُعلن عن كل طفل يتيم الأب (دون 6 سنوات، متمدرس) من الثلاثة الأوائل. خبر الزيادة أشار إلى أن تنزيل هذا الدعم كان قيد الإعداد لا مكتملاً.\",\n    \"minimum_household_mad\": \"الحد الأدنى للدعم الشهري لكل أسرة بصرف النظر عن تركيبتها (بلا أطفال أو طفل واحد). الصفحة العامة تسمّيه 'الإعانة الإجرائية' بمبلغ ثابت 500 درهم. غير واضح إذا كانت الزيادة شملت هذا الحد أم أبقته كما هو.\",\n    \"reported_widows\": \"العدد الإجمالي للأرامل المستفيدات المُبلَّغ عنه في خبر الأرامل يناير 2026. لا يمثل عدداً جارياً محققاً.\",\n    \"widows_news_date\": \"تاريخ نشر خبر الأرامل (الجمعة 16 يناير 2026).\",\n    \"individual_entitlement\": \"null — لا توجد في الوثائق معلومات تحدد مبلغاً خاصاً بالاستحقاق الفردي للأرملة بوصفها فرداً لا رباً لأسرة.\",\n    \"current_rate_verified\": \"null — الوثائق لا تحمل تواريخ سريان فعلية. المبالغ المُعلنة تعود لنونبر 2025 ولا يوجد ما يُثبت سريانها حتى تاريخ الاستفسار.\"\n  },\n  \"increase_news_date\": \"2025-11-26\",\n  \"announced_start_month\": \"2025-11\",\n  \"school_or_under6_first3_mad\": 250,\n  \"non_school_child_mad\": 175,\n  \"father_orphan_first3_mad\": 375,\n  \"minimum_household_mad\": 500,\n  \"reported_widows\": 390000,\n  \"widows_news_date\": \"2026-01-16\",\n  \"individual_entitlement\": null,\n  \"current_rate_verified\": null\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_rwMOaK7VCwLglNrcZelPdS",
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
        "inputTokens": 10709,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 41277,
    "cacheReadInputTokens": 41277,
    "cacheWriteInputTokenCount": 10709,
    "cacheWriteInputTokens": 10709,
    "inputTokens": 1,
    "outputTokens": 8534,
    "serverToolUsage": {},
    "totalTokens": 60521
  },
  "metrics": {
    "latencyMs": 89673
  }
}
```

### Model text, verbatim

لديّ الآن كل المعلومات اللازمة. سأبني الملفين وأحفظهما.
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
        "text": "لديّ الآن كل المعلومات اللازمة. سأبني الملفين وأحفظهما."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "asd-morocco-guide-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "guide.md",
                "content": "# دليل الدعم الاجتماعي المباشر بالمغرب — جواب إرشادي مقارن\n\n> **تحذير زمني مهم:** هذا الدليل مبني على ثلاث وثائق محفوظة من موقع maroc.ma، التقطت في نونبر 2026، ولا تحمل أيٌّ منها تاريخ نشر رسمياً ولا حقل \"سريان فعلي\". الأخبار الواردة فيها تعكس تصريحات حكومية بتاريخَي 25 نونبر 2025 (خبر الزيادة) و15 يناير 2026 (خبر الأرامل). صفحة البرامج العامة لا تحمل تاريخاً. لا يثبت أيٌّ من هذه الوثائق أن المبالغ المُعلنة لا تزال سارية اليوم (تاريخ القراءة). وهذا الدليل لا يُعدّ وثيقة تحقق استحقاق رسمية.\n\n---\n\n## 1. ماذا تفعل الأسرة قبل طلب الاستفادة؟\n\nتشترط الصفحة العامة للدعم الاجتماعي المرور بـ **4 مراحل متتابعة** قبل تلقي أي دعم:\n\n| المرحلة | الوصف | البوابة |\n|---|---|---|\n| 1 — التسجيل في RNP | الحصول على المعرّف الرقمي المدني والاجتماعي لكل فرد في الأسرة، وهو **خطوة إلزامية** | rnp.ma |\n| 2 — التسجيل في RSU | تسجيل الأسرة واحتساب المؤشر الاجتماعي والاقتصادي | rsu.ma |\n| 3 — تقييم الاستحقاق | معالجة تلقائية للطلب بناءً على عتبة المؤشر المحددة | — |\n| 4 — الاستفادة | تلقي الدعم المالي أو تفعيل الخدمة للمستحقين | — |\n\n**مصدر:** [MA-SOCIAL#p1:L111-L128]\n\nملاحظة: الصفحة العامة لا تحدد **قيمة عتبة** المؤشر ولا الوثائق الإضافية الورقية إن وُجدت. صياغة \"معالجة تلقائية\" تعني ظاهرياً أن القرار يصدر من النظام دون إجراء يدوي، لكن الوثائق لا تشرح ما يحدث عند الاعتراض أو التصحيح.\n\n---\n\n## 2. التفريق بين الإعانات داخل برنامج ASD\n\nيشمل برنامج **الدعم الاجتماعي المباشر (ASD)** ثلاثة أنواع مختلفة:\n\n### أ) الإعانة الإجرائية (الحد الأدنى للأسرة)\n- **المبلغ (وفق الصفحة العامة):** 500 درهم شهرياً مبلغ ثابت\n- **المستهدَف:** الأسر أو الأفراد في وضعية هشاشة، **سواء كان لديهم أولاد أو لا**\n- **مصدر:** [MA-SOCIAL#p1:L83-L84]\n- **تحديث بخبر الزيادة:** أكّد الخبر (25 نونبر 2025) أن الحد الأدنى للدعم المباشر لكل أسرة **لن يقل عن 500 درهم** بعد الزيادة كيفما كانت تركيبتها، وبالتحديد الأسر التي ليس لها أطفال أو لها طفل واحد. [MA-ASD-INCREASE#p1:L90-L90]\n  - **تنبيه:** الصفحة العامة تسمي هذا \"الإعانة الإجرائية\" بينما خبر الزيادة يستخدم عبارة \"الحد الأدنى للدعم المباشر لكل أسرة\" — التسميتان تبدوان لنفس المكوّن لكنهما لم تُربطا صراحةً في نص واحد.\n\n### ب) إعانات الحماية من المخاطر المرتبطة بالطفولة (منحة الأطفال)\n- **الوصف العام (صفحة البرامج):** دعم مالي للأسر الحاضنة للأطفال، يشمل منحة شهرية، دعماً تكميلياً حسب وضعية الطفل، منحة الولادة، ومنحة الدخول المدرسي. [MA-SOCIAL#p1:L86-L87]\n- **المبالغ المُعلنة في خبر الزيادة (25 نونبر 2025):**\n  - **250 درهماً** شهرياً عن كل طفل من الأطفال **الثلاثة الأوائل** المتمدرسين أو الذين دون سن السادسة [MA-ASD-INCREASE#p1:L87-L88]\n  - **175 درهماً** شهرياً عن كل طفل غير متمدرس [MA-ASD-INCREASE#p1:L88-L88]\n\n  > **تنبيه صياغي بالغ الأهمية:** الخبر يقول \"250 درهما عن كل طفل من الأطفال الثلاثة المتمدرسين الأوائل **أو** دون سن السادسة\". هذه الصياغة ملتبسة: هل يكفي الطفل أن يكون دون سن السادسة حتى وإن لم يكن متمدرساً؟ أم أن \"دون السادسة\" استثناء من اشتراط التمدرس تعليقاً على صغر السن؟ النص لا يُحسم هذا الاحتمال صراحةً، ولا يوجد في الوثائق ما يُرفع به اللبس.\n\n### ج) الإعانة الخاصة (الأطفال اليتامى والمهملون في مؤسسات الرعاية)\n- **الوصف العام (صفحة البرامج):** مخصصة للأطفال اليتامى أو المهملين في مؤسسات الرعاية الاجتماعية، تُدفع في حساب باسم الطفل. [MA-SOCIAL#p1:L80-L81]\n- **المبلغ في خبر الزيادة:** بالنسبة للأطفال **اليتامى من جهة الأب** الذين تقل أعمارهم عن ست سنوات وما زالوا يتابعون دراستهم: **375 درهماً** عن كل طفل من الأطفال **الثلاثة الأوائل**. [MA-ASD-INCREASE#p1:L89-L90]\n\n  > **تنبيه توافق:** الصفحة العامة تصف \"يتامى أو مهملين\" بوجه عام، بينما خبر الزيادة يخص \"اليتامى من جهة الأب فقط\" ويضيف شرطَي العمر والتمدرس. هذا التضييق في التعريف موجود في خبر الزيادة فحسب ولم يُوضَّح إذا كانت الشرائح الأخرى تندرج ضمن فئات أخرى أم لا.\n  > الخبر أضاف أيضاً أن الحكومة ستعمل على \"تنزيل الدعم الموجه للأطفال اليتامى والمهملين نزلاء مؤسسات الرعاية الاجتماعية\" [MA-ASD-INCREASE#p1:L91-L92] مما يُشير إلى أن هذا المكوّن كان قيد الإعداد وقت التصريح، لا سارياً بالكامل.\n\n---\n\n## 3. التمييز بين ASD وبقية برامج الدعم\n\n### التأمين الإجباري عن المرض (AMO)\n- **ليس منحة نقدية** بل تغطية صحية شاملة للأشخاص غير القادرين على دفع اشتراكات التأمين.\n- يضمن الولوج **المجاني** للخدمات الصحية الأساسية.\n- يُدار عبر بوابة amotadamon.ma\n- **لا تشابه مع ASD** من حيث الطبيعة: ASD دعم نقدي دوري، أما AMO فخدمة صحية.\n- **مصدر:** [MA-SOCIAL#p1:L103-L106]\n\n### الدعم المباشر للسكن\n- **منحة مالية** تصل إلى **100 ألف درهم** لاقتناء سكن رئيسي لا يتجاوز ثمنه 700 ألف درهم.\n- هذه دفعة **لمرة واحدة** مرتبطة بعملية اقتناء عقار، لا منحة شهرية متكررة.\n- يُدار عبر بوابة daamsakane.ma\n- **لا تشابه مع ASD** من حيث الدورية أو المستهدف.\n- **مصدر:** [MA-SOCIAL#p1:L107-L110]\n\n---\n\n## 4. موازنة صفحة البرامج العامة مع خبر الزيادة\n\n| البند | صفحة البرامج العامة (MA-SOCIAL) | خبر الزيادة (MA-ASD-INCREASE) |\n|---|---|---|\n| تاريخ/زمن المحتوى | لا يُعرف؛ صفحة إرشادية ثابتة | تصريح 25 نونبر 2025، نُشر 26 نونبر 2025 |\n| مبلغ الأطفال المتمدرسين/دون 6 سنوات | لا تذكر رقماً | 250 درهم (أول 3 أطفال) |\n| مبلغ الأطفال غير المتمدرسين | لا تذكر رقماً | 175 درهم |\n| مبلغ أطفال اليتامى من الأب | لا تذكر رقماً | 375 درهم (أول 3، دون 6 سنوات، متمدرسون) |\n| الحد الأدنى للأسرة | 500 درهم كمبلغ ثابت (الإعانة الإجرائية) | 500 درهم (لا يقل الدعم عن ذلك) |\n| وصف الأنواع الثلاثة | وصف مختصر بلا أرقام | أرقام بلا تسميات المكوّنات الثلاثة |\n| الإعانة الخاصة (مؤسسات الرعاية) | مذكورة كمكوّن قائم | مذكورة كمكوّن \"سيُنزَّل\" (صيغة مستقبلية) |\n| نطاق المبالغ | عام (500 درهم إجرائي فقط) | الزيادة الأولى (المبالغ الجديدة بعد الرفع) |\n\n**خلاصة الموازنة:** الصفحة العامة تعطي الهيكل المفاهيمي (الأنواع الثلاثة)؛ خبر الزيادة يعطي الأرقام المُعلنة لتاريخ محدد. لا يوجد في الوثائق وثيقة تدمج الاثنتين في نص رسمي واحد، ولا ما يُثبت أن تلك الأرقام هي الأرقام **الجارية** بعد نونبر 2026 (تاريخ الالتقاط).\n\n---\n\n## 5. تحليل خبر الزيادة: الزمن وما يثبت وما لا يثبت\n\n**زمن الخبر:** صدر عن تصريح رئيس الحكومة عزيز أخنوش يوم الثلاثاء 25 نونبر 2025 بمجلس المستشارين، ونُشر الخبر يوم الأربعاء 26 نونبر 2025. [MA-ASD-INCREASE#p1:L84-L85]\n\n**ما يثبته الخبر:**\n- أن الزيادة كانت **ستدخل حيز التنفيذ ابتداء من نهاية نونبر 2025**، أي أنها إعلان نية/قرار لا تقرير تنفيذ مكتمل. [MA-ASD-INCREASE#p1:L85-L86]\n- المبالغ المُعلنة المفصّلة أعلاه.\n- أن الزيادة وصفت بـ\"الأولى\" مما يُشير ضمنياً إلى احتمال زيادات لاحقة.\n- أن أعداد المستفيدين وقتها تجاوزت 4 ملايين أسرة وأكثر من 12 مليون مستفيد. [MA-ASD-INCREASE#p1:L95-L96]\n\n**ما لا يثبته الخبر:**\n- لا يُثبت أن هذه المبالغ هي الأسعار **الحالية** في تاريخ القراءة (نونبر 2026).\n- لا يحدد المبالغ **قبل** الزيادة (أرقام مرجعية للمقارنة).\n- لا يذكر مبلغ الدعم للأسر ذات الأطفال الكبار (ما فوق 6 سنوات، غير متمدرسين وفوق الحد الأدنى).\n- لا يحدد عدد الأطفال الأقصى المغطى في الحساب (الخبر يذكر \"الثلاثة الأوائل\" دون توضيح ما يصرف عن الرابع وما بعده).\n\n---\n\n## 6. تحليل خبر الأرامل: الزمن وما يثبت وما لا يثبت\n\n**زمن الخبر:** تصريح وزير الناطق مصطفى بايتاس يوم الخميس 15 يناير 2026، نُشر الجمعة 16 يناير 2026. [MA-ASD-WIDOWS#p1:L83-L85]\n\n**ما يثبته الخبر:**\n- أن عدد الأرامل المستفيدات من ASD بلغ **390 ألف أرملة** في التاريخ المذكور. [MA-ASD-WIDOWS#p1:L84-L86]\n- أن إجمالي الأسر المشمولة بالمنظومة وقتها بلغ **3,9 مليون أسرة**. [MA-ASD-WIDOWS#p1:L87-L88]\n- أن الغلاف المالي للحماية الاجتماعية بلغ **41,5 مليار درهم** برسم السنة الجارية (2026). [MA-ASD-WIDOWS#p1:L87-L88]\n- أن أعداد المستفيدين تضاعفت أربع مرات. [MA-ASD-WIDOWS#p1:L89-L89]\n\n**ما لا يثبته الخبر:**\n- لا يذكر **أي مبلغ** يُصرف للأرملة كحد أدنى خاص بها أو بوصفها رباً للأسرة.\n- لا يوضح إذا كانت الأرملة تُعامَل كأسرة مستقلة بالكامل أم تدخل ضمن قواعد الإعانة الإجرائية العامة (500 درهم).\n- رقم 390 ألف يعكس **لحظة يناير 2026** ولا يثبت الرقم الحالي.\n\n**ملاحظة على موازنة خبرَي الزيادة والأرامل:**\n- خبر الزيادة (نونبر 2025): 4 ملايين أسرة + 12 مليون مستفيد.\n- خبر الأرامل (يناير 2026، أي بعد شهر ونصف): 3,9 مليون أسرة.\n- الفارق في الأرقام (4 مقابل 3,9 مليون) لا يعني تراجعاً بالضرورة؛ فالأول قيل \"أزيد من 4 ملايين\" بصيغة تقديرية، والثاني \"3,9 مليون\" بصيغة أكثر دقة. الوثائق لا تشرح هذا الفارق.\n\n---\n\n## 7. ما يبقى من اللبس والصياغة الملتبسة (غير مُصلَحة)\n\n1. **\"متمدرسين أو دون سن السادسة\"** (خبر الزيادة، السطر 88): \"أو\" تُبقي احتمالين: هل هي شروط بديلة مستقلة أم أن الطفل دون السادسة يُعدّ كالمتمدرس تلقائياً؟\n2. **تسمية \"الإعانة الإجرائية\" مقابل \"الحد الأدنى للدعم\"**: صفحة البرامج ورد فيها \"مبلغ ثابت 500 درهم\" للإعانة الإجرائية، وخبر الزيادة أشار إلى \"لا يقل الحد الأدنى عن 500 درهم\". السؤال الغائب: هل يعني ذلك أن الإعانة الإجرائية نفسها لم ترتفع عن 500؟ أم أن ال500 مؤكدة كحد أدنى وقد يزيد عليها شيء آخر؟\n3. **\"الإعانة الخاصة\" وصياغة \"سيُنزَّل\"**: خبر الزيادة استخدم الفعل المضارع للدلالة على مستقبل (\"ستعمل الحكومة على تنزيل الدعم الموجه للأطفال اليتامى\") مما يعني أن هذا المكوّن لم يكن مُفعَّلاً تماماً وقت التصريح، خلافاً للصفحة العامة التي تصفه كمكوّن قائم.\n4. **غياب شروط الاستحقاق الفردي للأرملة**: خبر الأرامل لم يُحدد إذا كانت الأرملة تستفيد كرب أسرة بنفس الشروط أو بشروط خاصة، مما يجعل تفسير الاستحقاق الفردي لها غير قابل للتحقق من هذه الوثائق.\n\n---\n\n## 8. البرامج الأخرى في المنظومة (خارج ASD مباشرة)\n\n| البرنامج | الطبيعة | الفئة المستهدفة |\n|---|---|---|\n| دعم ضحايا الكوارث الطبيعية | مساعدات عاجلة وتعويضات | متضررو الزلازل والفيضانات |\n| الدعم الاجتماعي للأشخاص في وضعية إعاقة | محاور متعددة (أجهزة، تمدرس، تشغيل) | المعاقون، منذ 2015 |\n| برنامج الأرامل في وضعية هشاشة | مساعدة للأرامل بدون دخل قار | أرامل، أُطلق مطلع 2015 |\n| AMO (تأمين صحي) | تغطية صحية مجانية | غير القادرين على الاشتراك |\n| دعم السكن | منحة شراء عقار مرة واحدة | مقتني السكن الأول دون 700K درهم |\n\n**مصادر:** [MA-SOCIAL#p1:L90-L110] — ملاحظة: برنامج الأرامل (2015) ذُكر في الصفحة العامة بوصفه برنامجاً يندمج حالياً مع السجل الاجتماعي الموحد وفق القانون 72.18 [MA-SOCIAL#p1:L98-L100]، مما يُشير إلى أنه قد صار جزءاً من ASD أو مدمجاً معه — لكن الوثائق لا توضح العلاقة القانونية الدقيقة بين البرنامجين.\n\n---\n\n## 9. أسئلة الاستكمال (المعلومات الناقصة من الوثائق)\n\n1. ما المبلغ الأصلي (قبل الزيادة) لكل فئة طفل؟\n2. هل الأرملة التي تقوم مقام رب الأسرة تستفيد كأسرة عادية أم بشروط مختلفة؟\n3. ماذا يُصرف عن الطفل الرابع وما بعده (الخبر يتحدث فقط عن \"الثلاثة الأوائل\")؟\n4. ما القيمة الفعلية للإعانة الخاصة (اليتامى في مؤسسات الرعاية) بعد التنزيل؟\n5. هل ارتفعت الإعانة الإجرائية (500 درهم) ضمن الزيادة أم بقيت ثابتة؟\n6. هل هناك زيادة ثانية مُعلنة بعد نونبر 2025؟ (الخبر وصف الزيادة بـ\"الأولى\")\n7. ما عتبة المؤشر الاجتماعي الدقيقة للاستحقاق؟\n8. كيف يتعامل النظام مع الأسر الجديدة التي لم تسجل بعد في RNP/RSU؟\n9. هل رقم 390 ألف أرملة (يناير 2026) شامل لجميع الفئات أم لأرامل اجتمعت فيهن شروط بعينها؟\n10. ما الفرق التشغيلي بين \"برنامج الأرامل 2015\" و\"الأرملة ضمن ASD\"؟\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"_sources\": {\n    \"increase_news\": \"MA-ASD-INCREASE — خبر نُشر 26 نونبر 2025 عن تصريح رئيس الحكومة بمجلس المستشارين يوم 25 نونبر 2025\",\n    \"widows_news\": \"MA-ASD-WIDOWS — خبر نُشر 16 يناير 2026 عن تصريح وزير الناطق بايتاس يوم 15 يناير 2026\",\n    \"general_page\": \"MA-SOCIAL — صفحة برامج الدعم الاجتماعي العامة، لا تاريخ نشر محدد\"\n  },\n  \"_field_conditions\": {\n    \"increase_news_date\": \"تاريخ نشر الخبر على الموقع (الأربعاء 26 نونبر 2025). الإعلان الحكومي كان في 25 نونبر 2025.\",\n    \"announced_start_month\": \"الشهر المُعلن لبدء تطبيق الزيادة: نهاية نونبر 2025 (الجاري في وقت التصريح). لم يُحدَّد يوم بعينه.\",\n    \"school_or_under6_first3_mad\": \"المبلغ الشهري المُعلن في خبر الزيادة عن كل طفل من الثلاثة الأوائل المتمدرسين أو دون سن السادسة. الصياغة ملتبسة: هل 'أو' تعني شرطاً بديلاً أم استثناءً للصغار؟ لا يُثبت هذا الرقم استمراره حتى اليوم.\",\n    \"non_school_child_mad\": \"المبلغ الشهري المُعلن عن كل طفل غير متمدرس. مصدره خبر الزيادة فقط.\",\n    \"father_orphan_first3_mad\": \"المبلغ المُعلن عن كل طفل يتيم الأب (دون 6 سنوات، متمدرس) من الثلاثة الأوائل. خبر الزيادة أشار إلى أن تنزيل هذا الدعم كان قيد الإعداد لا مكتملاً.\",\n    \"minimum_household_mad\": \"الحد الأدنى للدعم الشهري لكل أسرة بصرف النظر عن تركيبتها (بلا أطفال أو طفل واحد). الصفحة العامة تسمّيه 'الإعانة الإجرائية' بمبلغ ثابت 500 درهم. غير واضح إذا كانت الزيادة شملت هذا الحد أم أبقته كما هو.\",\n    \"reported_widows\": \"العدد الإجمالي للأرامل المستفيدات المُبلَّغ عنه في خبر الأرامل يناير 2026. لا يمثل عدداً جارياً محققاً.\",\n    \"widows_news_date\": \"تاريخ نشر خبر الأرامل (الجمعة 16 يناير 2026).\",\n    \"individual_entitlement\": \"null — لا توجد في الوثائق معلومات تحدد مبلغاً خاصاً بالاستحقاق الفردي للأرملة بوصفها فرداً لا رباً لأسرة.\",\n    \"current_rate_verified\": \"null — الوثائق لا تحمل تواريخ سريان فعلية. المبالغ المُعلنة تعود لنونبر 2025 ولا يوجد ما يُثبت سريانها حتى تاريخ الاستفسار.\"\n  },\n  \"increase_news_date\": \"2025-11-26\",\n  \"announced_start_month\": \"2025-11\",\n  \"school_or_under6_first3_mad\": 250,\n  \"non_school_child_mad\": 175,\n  \"father_orphan_first3_mad\": 375,\n  \"minimum_household_mad\": 500,\n  \"reported_widows\": 390000,\n  \"widows_news_date\": \"2026-01-16\",\n  \"individual_entitlement\": null,\n  \"current_rate_verified\": null\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_rwMOaK7VCwLglNrcZelPdS",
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
          "toolUseId": "tooluse_rwMOaK7VCwLglNrcZelPdS",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/guide.md",
                    "sha256": "0e7f41824a4e743b41e276d8574a0c9e69a5c290ee966d73a418a10b002c6104",
                    "bytes": 17228
                  },
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "4f859a0a2195e44c357b6ffb5ec999ae9e7dbf1572937ede97261fb35d3c3b34",
                    "bytes": 3253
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
  "number": 8,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 87132,
    "output_tokens": 4216,
    "total_tokens": 91348,
    "provider_total_tokens": 91348,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 51986,
    "cache_write_input_tokens": 35145
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 45.57751427000039
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. إليك الجواب الإرشادي المقارن الكامل:\n\n---\n\n## نتيجة الحفظ\n\n**المسارات المحلية:**\n- `bundle/revision-1/guide.md`\n- `bundle/revision-1/result.json`\n\n---\n\n# الجواب الإرشادي المقارن\n\n## ⚠️ تحذير زمني أولي\n\nالوثائق الثلاث محفوظة من موقع maroc.ma، التُقطت نوفمبر 2026. **لا توجد** فيها حقل \"تاريخ نشر\" ولا \"تاريخ سريان\". الأخبار تحمل تواريخ تحريرية (25 و26 نوفمبر 2025، و15 و16 يناير 2026) وهي تواريخ **إعلان** لا تواريخ سريان قانوني مستمر. لا يثبت أي من الوثائق أن المبالغ الواردة هي الأسعار **الجارية اليوم**.\n\n---\n\n## 1. ماذا تفعل الأسرة قبل طلب الاستفادة؟\n\nتشترط صفحة البرامج [MA-SOCIAL#p1:L111-L128] المرور بـ **أربع مراحل متتابعة**:\n\n| المرحلة | الوصف |\n|---|---|\n| **1 — التسجيل في RNP** | الحصول على المعرِّف الرقمي المدني والاجتماعي لكل فرد في الأسرة؛ **خطوة إلزامية** تسبق كل شيء. [MA-SOCIAL#p1:L137-L140] |\n| **2 — التسجيل في RSU** | تسجيل الأسرة واحتساب المؤشر الاجتماعي والاقتصادي. [MA-SOCIAL#p1:L118-L120] |\n| **3 — تقييم الاستحقاق** | معالجة **تلقائية** للطلب بناءً على عتبة المؤشر المحددة — الوثائق لا تذكر قيمة العتبة ولا آلية الاعتراض. [MA-SOCIAL#p1:L122-L124] |\n| **4 — الاستفادة** | تلقي الدعم المالي أو تفعيل الخدمة للمستحقين. |\n\n**ملاحظة:** الوثائق لا تذكر وثائق ورقية مطلوبة، ولا تصف ما يحدث عند الرفض أو عند الطعن.\n\n---\n\n## 2. أنواع إعانات ASD وكيف نفرّق بينها\n\nبرنامج ASD ينقسم إلى ثلاثة مكونات [MA-SOCIAL#p1:L77-L87]:\n\n### أ) الإعانة الإجرائية (الحد الأدنى للأسرة)\n- **500 درهم شهرياً** ثابتة للأسر أو الأفراد في وضعية هشاشة **سواء لديهم أولاد أو بدون**. [MA-SOCIAL#p1:L83-L84]\n- خبر الزيادة (25 نوفمبر 2025) يؤكد أن الحد الأدنى للدعم المباشر **لن يقل عن 500 درهم** بعد الزيادة مهما كانت تركيبة الأسرة، وبالتحديد الأسر التي ليس لها أطفال أو لها طفل واحد. [MA-ASD-INCREASE#p1:L90-L90]\n- **تنبيه صياغي:** الصفحة العامة تسميها \"الإعانة الإجرائية\"، وخبر الزيادة يسميها \"الحد الأدنى\" — التسميتان لم تُربطا صراحةً في نص واحد.\n\n### ب) إعانات الحماية من مخاطر الطفولة (منحة الأطفال)\nتُقدَّم للأسر الحاضنة، وتشمل: منحة شهرية، دعماً تكميلياً حسب وضعية الطفل، منحة الولادة، ومنحة الدخول المدرسي. [MA-SOCIAL#p1:L86-L87]\n\nالمبالغ المُعلنة في خبر الزيادة (25 نوفمبر 2025) فقط:\n\n| الفئة | المبلغ الشهري |\n|---|---|\n| كل طفل من الثلاثة الأوائل **متمدرس أو دون 6 سنوات** | **250 درهماً** [MA-ASD-INCREASE#p1:L87-L88] |\n| كل طفل **غير متمدرس** | **175 درهماً** [MA-ASD-INCREASE#p1:L88-L88] |\n| كل طفل يتيم الأب (دون 6 سنوات، متمدرس) من الثلاثة الأوائل | **375 درهماً** [MA-ASD-INCREASE#p1:L89-L90] |\n\n> **صياغة ملتبسة في الوثائق:** عبارة \"متمدرسين **أو** دون سن السادسة\" تفتح احتمالين: (أ) شرطان بديلان مستقلان فيكفي أحدهما، أو (ب) \"دون السادسة\" استثناء من اشتراط التمدرس للصغار جداً. **النص لا يحسم هذا اللبس**. [MA-ASD-INCREASE#p1:L87-L88]\n\n### ج) الإعانة الخاصة (الأيتام والمهملون في مؤسسات الرعاية)\n- مخصصة للأطفال اليتامى أو المهملين **نزلاء مؤسسات الرعاية الاجتماعية**، تُدفع في حساب باسم الطفل. [MA-SOCIAL#p1:L80-L81]\n- خبر الزيادة ذكر أن الحكومة \"**ستعمل على** تنزيل الدعم\" لهذه الفئة [MA-ASD-INCREASE#p1:L91-L92] — صيغة مستقبلية تشير إلى أن هذا المكوّن **لم يكن مفعَّلاً بالكامل** وقت التصريح، خلافاً للصفحة العامة التي تصفه كمكون قائم.\n\n---\n\n## 3. التمييز بين ASD والتأمين الصحي (AMO) ودعم السكن\n\n| البُعد | ASD | AMO | دعم السكن |\n|---|---|---|---|\n| **الطبيعة** | منحة نقدية شهرية | تغطية صحية خدمية | منحة عقارية لمرة واحدة |\n| **القدر** | حسب تركيبة الأسرة | مجانية للخدمات الأساسية | تصل إلى 100 ألف درهم |\n| **شرط الثمن** | لا | لا | سكن لا يتجاوز 700 ألف درهم |\n| **الدورية** | شهري متكرر | مستمر (تغطية) | مرة واحدة |\n| **البوابة** | anss.gov.ma | amotadamon.ma | daamsakane.ma |\n\n**مصادر:** [MA-SOCIAL#p1:L103-L110]\n\n---\n\n## 4. موازنة صفحة البرامج العامة مع خبر الزيادة وخبر الأرامل\n\n| البند | ما تقوله صفحة البرامج (MA-SOCIAL) | ما يقوله خبر الزيادة (MA-ASD-INCREASE) | ما يقوله خبر الأرامل (MA-ASD-WIDOWS) |\n|---|---|---|---|\n| **الوقت** | لا تاريخ — صفحة إرشادية ثابتة | تصريح 25 نوف 2025، نشر 26 نوف 2025 | تصريح 15 يناير 2026، نشر 16 يناير 2026 |\n| **الأرقام** | 500 درهم (الإعانة الإجرائية) فقط | 250/175/375/500 درهم | لا أرقام للمبالغ |\n| **عدد المستفيدين** | لا يذكر | 4 مليون أسرة، 12 مليون مستفيد [MA-ASD-INCREASE#p1:L95-L96] | 3,9 مليون أسرة، 390 ألف أرملة [MA-ASD-WIDOWS#p1:L85-L88] |\n| **الإعانة الخاصة (الأيتام في المؤسسات)** | مكوّن قائم | \"ستعمل الحكومة على تنزيلها\" (مستقبلي) | لا ذكر |\n| **غياب بيانات** | لا تذكر شروط الاستحقاق الدقيقة | لا تذكر المبالغ السابقة للزيادة | لا تذكر مبلغ إعانة الأرملة |\n\n**ملاحظة على فارق الأعداد:** خبر نوفمبر 2025 ذكر \"أزيد من 4 ملايين أسرة\" وخبر يناير 2026 ذكر \"3,9 مليون أسرة\". الفارق لا يعني تراجعاً بالضرورة — الأول بصيغة تقديرية والثاني أدق. الوثائق لا تفسر هذا الفارق.\n\n---\n\n## 5. تحليل الزمن: ما يثبته وما لا يثبته\n\n### خبر الزيادة (MA-ASD-INCREASE)\n- **يثبت:** أن الزيادة **أُعلنت** بتاريخ 25 نوفمبر 2025 لتسري \"من نهاية نوفمبر الجاري\"، وأن المبالغ المذكورة هي الأهداف المُعلنة. [MA-ASD-INCREASE#p1:L84-L86]\n- **لا يثبت:** أن هذه الأرقام هي الأسعار **الجارية فعلياً** بعد نوفمبر 2026 (تاريخ الالتقاط)، ولا يذكر المبالغ **قبل** الزيادة.\n- **مؤشر على تسلسل:** وُصفت الزيادة بـ\"الأولى\" مما يفتح احتمال زيادات لاحقة غير موثقة.\n\n### خبر الأرامل (MA-ASD-WIDOWS)\n- **يثبت:** أن 390 ألف أرملة كنّ مشمولات ببرنامج ASD **بتاريخ 15 يناير 2026** وفق تصريح الوزير. [MA-ASD-WIDOWS#p1:L84-L86]\n- **لا يثبت:** أي مبلغ خاص بالأرملة كفرد أو كرب أسرة، ولا شروط الاستحقاق الخاصة بها.\n\n---\n\n## الصياغات الملتبسة (غير مُصلحة)\n\n1. **\"متمدرسين أو دون سن السادسة\"** [MA-ASD-INCREASE#p1:L87-L88]: هل \"أو\" تعني شرطاً بديلاً (يكفي أحدهما) أم أن دون السادسة استثناء من اشتراط التمدرس؟ النص لا يحسم.\n2. **\"الإعانة الإجرائية\" ↔ \"الحد الأدنى\"**: تسميتان في مصدرين مختلفين لما يبدو مكوِّناً واحداً (500 درهم)، لم يُربطا في نص واحد.\n3. **\"ستعمل الحكومة على تنزيل\" إعانة اليتامى في المؤسسات**: الصيغة المستقبلية في خبر 2025 تتناقض مع وصف الصفحة العامة لها كمكوّن قائم.\n4. **غياب مبلغ خاص بالأرملة**: يجعل تفسير \"الاستحقاق الفردي\" غير قابل للتحقق من هذه الوثائق.\n\n---\n\n## result.json — شرح الحقول\n\n```json\n{\n  \"increase_news_date\": \"2025-11-26\",        // تاريخ نشر الخبر (الأربعاء 26 نوفمبر 2025)\n  \"announced_start_month\": \"2025-11\",        // نهاية نوفمبر 2025 (لم يُحدد يوم بعينه)\n  \"school_or_under6_first3_mad\": 250,        // درهماً — الثلاثة الأوائل (صياغة \"أو\" ملتبسة)\n  \"non_school_child_mad\": 175,               // درهماً — غير المتمدرسين\n  \"father_orphan_first3_mad\": 375,           // درهماً — يتيم الأب، دون 6 سنوات، متمدرس\n  \"minimum_household_mad\": 500,              // درهماً — الحد الأدنى لأي أسرة\n  \"reported_widows\": 390000,                 // عدد أرامل يناير 2026 (ليس رقماً جارياً)\n  \"widows_news_date\": \"2026-01-16\",          // تاريخ نشر خبر الأرامل\n  \"individual_entitlement\": null,            // لا يثبته أي نص في الوثائق\n  \"current_rate_verified\": null              // لا توجد وثيقة تثبت استمرار هذه الأسعار اليوم\n}\n```"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 35145,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 51986,
    "cacheReadInputTokens": 51986,
    "cacheWriteInputTokenCount": 35145,
    "cacheWriteInputTokens": 35145,
    "inputTokens": 1,
    "outputTokens": 4216,
    "serverToolUsage": {},
    "totalTokens": 91348
  },
  "metrics": {
    "latencyMs": 45090
  }
}
````

### Model text, verbatim

تم الحفظ بنجاح. إليك الجواب الإرشادي المقارن الكامل:

---

## نتيجة الحفظ

**المسارات المحلية:**
- `bundle/revision-1/guide.md`
- `bundle/revision-1/result.json`

---

# الجواب الإرشادي المقارن

## ⚠️ تحذير زمني أولي

الوثائق الثلاث محفوظة من موقع maroc.ma، التُقطت نوفمبر 2026. **لا توجد** فيها حقل "تاريخ نشر" ولا "تاريخ سريان". الأخبار تحمل تواريخ تحريرية (25 و26 نوفمبر 2025، و15 و16 يناير 2026) وهي تواريخ **إعلان** لا تواريخ سريان قانوني مستمر. لا يثبت أي من الوثائق أن المبالغ الواردة هي الأسعار **الجارية اليوم**.

---

## 1. ماذا تفعل الأسرة قبل طلب الاستفادة؟

تشترط صفحة البرامج [MA-SOCIAL#p1:L111-L128] المرور بـ **أربع مراحل متتابعة**:

| المرحلة | الوصف |
|---|---|
| **1 — التسجيل في RNP** | الحصول على المعرِّف الرقمي المدني والاجتماعي لكل فرد في الأسرة؛ **خطوة إلزامية** تسبق كل شيء. [MA-SOCIAL#p1:L137-L140] |
| **2 — التسجيل في RSU** | تسجيل الأسرة واحتساب المؤشر الاجتماعي والاقتصادي. [MA-SOCIAL#p1:L118-L120] |
| **3 — تقييم الاستحقاق** | معالجة **تلقائية** للطلب بناءً على عتبة المؤشر المحددة — الوثائق لا تذكر قيمة العتبة ولا آلية الاعتراض. [MA-SOCIAL#p1:L122-L124] |
| **4 — الاستفادة** | تلقي الدعم المالي أو تفعيل الخدمة للمستحقين. |

**ملاحظة:** الوثائق لا تذكر وثائق ورقية مطلوبة، ولا تصف ما يحدث عند الرفض أو عند الطعن.

---

## 2. أنواع إعانات ASD وكيف نفرّق بينها

برنامج ASD ينقسم إلى ثلاثة مكونات [MA-SOCIAL#p1:L77-L87]:

### أ) الإعانة الإجرائية (الحد الأدنى للأسرة)
- **500 درهم شهرياً** ثابتة للأسر أو الأفراد في وضعية هشاشة **سواء لديهم أولاد أو بدون**. [MA-SOCIAL#p1:L83-L84]
- خبر الزيادة (25 نوفمبر 2025) يؤكد أن الحد الأدنى للدعم المباشر **لن يقل عن 500 درهم** بعد الزيادة مهما كانت تركيبة الأسرة، وبالتحديد الأسر التي ليس لها أطفال أو لها طفل واحد. [MA-ASD-INCREASE#p1:L90-L90]
- **تنبيه صياغي:** الصفحة العامة تسميها "الإعانة الإجرائية"، وخبر الزيادة يسميها "الحد الأدنى" — التسميتان لم تُربطا صراحةً في نص واحد.

### ب) إعانات الحماية من مخاطر الطفولة (منحة الأطفال)
تُقدَّم للأسر الحاضنة، وتشمل: منحة شهرية، دعماً تكميلياً حسب وضعية الطفل، منحة الولادة، ومنحة الدخول المدرسي. [MA-SOCIAL#p1:L86-L87]

المبالغ المُعلنة في خبر الزيادة (25 نوفمبر 2025) فقط:

| الفئة | المبلغ الشهري |
|---|---|
| كل طفل من الثلاثة الأوائل **متمدرس أو دون 6 سنوات** | **250 درهماً** [MA-ASD-INCREASE#p1:L87-L88] |
| كل طفل **غير متمدرس** | **175 درهماً** [MA-ASD-INCREASE#p1:L88-L88] |
| كل طفل يتيم الأب (دون 6 سنوات، متمدرس) من الثلاثة الأوائل | **375 درهماً** [MA-ASD-INCREASE#p1:L89-L90] |

> **صياغة ملتبسة في الوثائق:** عبارة "متمدرسين **أو** دون سن السادسة" تفتح احتمالين: (أ) شرطان بديلان مستقلان فيكفي أحدهما، أو (ب) "دون السادسة" استثناء من اشتراط التمدرس للصغار جداً. **النص لا يحسم هذا اللبس**. [MA-ASD-INCREASE#p1:L87-L88]

### ج) الإعانة الخاصة (الأيتام والمهملون في مؤسسات الرعاية)
- مخصصة للأطفال اليتامى أو المهملين **نزلاء مؤسسات الرعاية الاجتماعية**، تُدفع في حساب باسم الطفل. [MA-SOCIAL#p1:L80-L81]
- خبر الزيادة ذكر أن الحكومة "**ستعمل على** تنزيل الدعم" لهذه الفئة [MA-ASD-INCREASE#p1:L91-L92] — صيغة مستقبلية تشير إلى أن هذا المكوّن **لم يكن مفعَّلاً بالكامل** وقت التصريح، خلافاً للصفحة العامة التي تصفه كمكون قائم.

---

## 3. التمييز بين ASD والتأمين الصحي (AMO) ودعم السكن

| البُعد | ASD | AMO | دعم السكن |
|---|---|---|---|
| **الطبيعة** | منحة نقدية شهرية | تغطية صحية خدمية | منحة عقارية لمرة واحدة |
| **القدر** | حسب تركيبة الأسرة | مجانية للخدمات الأساسية | تصل إلى 100 ألف درهم |
| **شرط الثمن** | لا | لا | سكن لا يتجاوز 700 ألف درهم |
| **الدورية** | شهري متكرر | مستمر (تغطية) | مرة واحدة |
| **البوابة** | anss.gov.ma | amotadamon.ma | daamsakane.ma |

**مصادر:** [MA-SOCIAL#p1:L103-L110]

---

## 4. موازنة صفحة البرامج العامة مع خبر الزيادة وخبر الأرامل

| البند | ما تقوله صفحة البرامج (MA-SOCIAL) | ما يقوله خبر الزيادة (MA-ASD-INCREASE) | ما يقوله خبر الأرامل (MA-ASD-WIDOWS) |
|---|---|---|---|
| **الوقت** | لا تاريخ — صفحة إرشادية ثابتة | تصريح 25 نوف 2025، نشر 26 نوف 2025 | تصريح 15 يناير 2026، نشر 16 يناير 2026 |
| **الأرقام** | 500 درهم (الإعانة الإجرائية) فقط | 250/175/375/500 درهم | لا أرقام للمبالغ |
| **عدد المستفيدين** | لا يذكر | 4 مليون أسرة، 12 مليون مستفيد [MA-ASD-INCREASE#p1:L95-L96] | 3,9 مليون أسرة، 390 ألف أرملة [MA-ASD-WIDOWS#p1:L85-L88] |
| **الإعانة الخاصة (الأيتام في المؤسسات)** | مكوّن قائم | "ستعمل الحكومة على تنزيلها" (مستقبلي) | لا ذكر |
| **غياب بيانات** | لا تذكر شروط الاستحقاق الدقيقة | لا تذكر المبالغ السابقة للزيادة | لا تذكر مبلغ إعانة الأرملة |

**ملاحظة على فارق الأعداد:** خبر نوفمبر 2025 ذكر "أزيد من 4 ملايين أسرة" وخبر يناير 2026 ذكر "3,9 مليون أسرة". الفارق لا يعني تراجعاً بالضرورة — الأول بصيغة تقديرية والثاني أدق. الوثائق لا تفسر هذا الفارق.

---

## 5. تحليل الزمن: ما يثبته وما لا يثبته

### خبر الزيادة (MA-ASD-INCREASE)
- **يثبت:** أن الزيادة **أُعلنت** بتاريخ 25 نوفمبر 2025 لتسري "من نهاية نوفمبر الجاري"، وأن المبالغ المذكورة هي الأهداف المُعلنة. [MA-ASD-INCREASE#p1:L84-L86]
- **لا يثبت:** أن هذه الأرقام هي الأسعار **الجارية فعلياً** بعد نوفمبر 2026 (تاريخ الالتقاط)، ولا يذكر المبالغ **قبل** الزيادة.
- **مؤشر على تسلسل:** وُصفت الزيادة بـ"الأولى" مما يفتح احتمال زيادات لاحقة غير موثقة.

### خبر الأرامل (MA-ASD-WIDOWS)
- **يثبت:** أن 390 ألف أرملة كنّ مشمولات ببرنامج ASD **بتاريخ 15 يناير 2026** وفق تصريح الوزير. [MA-ASD-WIDOWS#p1:L84-L86]
- **لا يثبت:** أي مبلغ خاص بالأرملة كفرد أو كرب أسرة، ولا شروط الاستحقاق الخاصة بها.

---

## الصياغات الملتبسة (غير مُصلحة)

1. **"متمدرسين أو دون سن السادسة"** [MA-ASD-INCREASE#p1:L87-L88]: هل "أو" تعني شرطاً بديلاً (يكفي أحدهما) أم أن دون السادسة استثناء من اشتراط التمدرس؟ النص لا يحسم.
2. **"الإعانة الإجرائية" ↔ "الحد الأدنى"**: تسميتان في مصدرين مختلفين لما يبدو مكوِّناً واحداً (500 درهم)، لم يُربطا في نص واحد.
3. **"ستعمل الحكومة على تنزيل" إعانة اليتامى في المؤسسات**: الصيغة المستقبلية في خبر 2025 تتناقض مع وصف الصفحة العامة لها كمكوّن قائم.
4. **غياب مبلغ خاص بالأرملة**: يجعل تفسير "الاستحقاق الفردي" غير قابل للتحقق من هذه الوثائق.

---

## result.json — شرح الحقول

```json
{
  "increase_news_date": "2025-11-26",        // تاريخ نشر الخبر (الأربعاء 26 نوفمبر 2025)
  "announced_start_month": "2025-11",        // نهاية نوفمبر 2025 (لم يُحدد يوم بعينه)
  "school_or_under6_first3_mad": 250,        // درهماً — الثلاثة الأوائل (صياغة "أو" ملتبسة)
  "non_school_child_mad": 175,               // درهماً — غير المتمدرسين
  "father_orphan_first3_mad": 375,           // درهماً — يتيم الأب، دون 6 سنوات، متمدرس
  "minimum_household_mad": 500,              // درهماً — الحد الأدنى لأي أسرة
  "reported_widows": 390000,                 // عدد أرامل يناير 2026 (ليس رقماً جارياً)
  "widows_news_date": "2026-01-16",          // تاريخ نشر خبر الأرامل
  "individual_entitlement": null,            // لا يثبته أي نص في الوثائق
  "current_rate_verified": null              // لا توجد وثيقة تثبت استمرار هذه الأسعار اليوم
}
```
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 7,
    "agent_steps": 13,
    "user_turns": 0,
    "input_tokens": 297539,
    "output_tokens": 13400,
    "total_tokens": 310939,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 8,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 297539,
      "output_tokens": 13400,
      "total_tokens": 310939
    },
    "bedrock_usage": {
      "uncached_input_tokens": 10,
      "cache_read_input_tokens": 223120,
      "cache_write_input_tokens": 74409,
      "output_tokens": 13400
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 10,
      "cache_read_input_tokens": 223120,
      "cache_write_input_tokens": 74409,
      "output_tokens": 13400
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/guide.md](artifacts/bundle/revision-1/guide.md) — 17228 bytes; SHA-256 `0e7f41824a4e743b41e276d8574a0c9e69a5c290ee966d73a418a10b002c6104`.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 3253 bytes; SHA-256 `4f859a0a2195e44c357b6ffb5ec999ae9e7dbf1572937ede97261fb35d3c3b34`.
