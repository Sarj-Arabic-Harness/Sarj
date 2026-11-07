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
        "text": "أعد جواباً إرشادياً مقارناً عن الدعم الاجتماعي المباشر بالمغرب: ماذا تفعل الأسرة قبل طلب الاستفادة، وكيف نفرّق إعانة الأسرة والأطفال والأيتام وبين التأمين الصحي ودعم السكن؟ وازن صفحة البرامج العامة وخبري الزيادة والأرامل. لا توجد بيانات أسرة. فسّر زمن كل خبر وما الذي يثبته وما لا يثبته عن الاستحقاق والمبالغ الحالية، وبيّن أي صياغة ملتبسة بدلاً من إصلاحها بصمت. احفظ guide.md بالشرح وأسئلة الاستكمال، وresult.json بمفاتيح increase_news_date (YYYY-MM-DD), announced_start_month (YYYY-MM), school_or_under 6_first 3_mad,non_school_child_mad,father_orphan_first 3_mad,minimum_household_mad (أعداد تمثل القيم المعلنة في خبر الزيادة فقط)، reported_widows, widows_news_date, individual_entitlement,current_rate_verified (آخر قيمتين null عند عدم ثبوت الحالة الفردية أو استمرار الأسعار اليوم). لا تحوّل هذه الحقول إلى حاسبة تلقائية للأسر؛ فسّر شروط كل قيمة في الشرح. احفظ الملفات المطلوبة معاً في حزمة مكتملة، وتحقق من تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح بالعربية؛ أسماء الملفات والحقول هي عقد المخرجات."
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
    "input_tokens": 13426,
    "output_tokens": 57,
    "total_tokens": 13483,
    "provider_total_tokens": 13483,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 13423
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.722333243000321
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
            "toolUseId": "tooluse_9bkFGaMPYkwxg2e5H6XiOR",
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
        "inputTokens": 13423,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 13423,
    "cacheWriteInputTokens": 13423,
    "inputTokens": 3,
    "outputTokens": 57,
    "serverToolUsage": {},
    "totalTokens": 13483
  },
  "metrics": {
    "latencyMs": 1226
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
          "toolUseId": "tooluse_9bkFGaMPYkwxg2e5H6XiOR",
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
          "toolUseId": "tooluse_9bkFGaMPYkwxg2e5H6XiOR",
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
    "input_tokens": 14836,
    "output_tokens": 102,
    "total_tokens": 14938,
    "provider_total_tokens": 14938,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13423,
    "cache_write_input_tokens": 1412
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9684006669995142
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ ثلاث وثائق. سأقرأها واحدة تلو الأخرى."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "MA-SOCIAL",
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_30P9e6Y0kNyoyqpl8D5fFS",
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
        "inputTokens": 1412,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13423,
    "cacheReadInputTokens": 13423,
    "cacheWriteInputTokenCount": 1412,
    "cacheWriteInputTokens": 1412,
    "inputTokens": 1,
    "outputTokens": 102,
    "serverToolUsage": {},
    "totalTokens": 14938
  },
  "metrics": {
    "latencyMs": 1534
  }
}
```

### Model text, verbatim

لديّ ثلاث وثائق. سأقرأها واحدة تلو الأخرى.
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
        "text": "لديّ ثلاث وثائق. سأقرأها واحدة تلو الأخرى."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "MA-SOCIAL",
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_30P9e6Y0kNyoyqpl8D5fFS",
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
          "toolUseId": "tooluse_30P9e6Y0kNyoyqpl8D5fFS",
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
    "input_tokens": 22246,
    "output_tokens": 87,
    "total_tokens": 22333,
    "provider_total_tokens": 22333,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14835,
    "cache_write_input_tokens": 7410
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8306450870004483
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
              "start_line": 121,
              "max_lines": 56
            },
            "name": "read_document",
            "toolUseId": "tooluse_zr5hoj4QWIBk86OjvXpuS3",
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
        "inputTokens": 7410,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14835,
    "cacheReadInputTokens": 14835,
    "cacheWriteInputTokenCount": 7410,
    "cacheWriteInputTokens": 7410,
    "inputTokens": 1,
    "outputTokens": 87,
    "serverToolUsage": {},
    "totalTokens": 22333
  },
  "metrics": {
    "latencyMs": 1407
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
            "start_line": 121,
            "max_lines": 56
          },
          "name": "read_document",
          "toolUseId": "tooluse_zr5hoj4QWIBk86OjvXpuS3",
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
          "toolUseId": "tooluse_zr5hoj4QWIBk86OjvXpuS3",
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
    "input_tokens": 27255,
    "output_tokens": 89,
    "total_tokens": 27344,
    "provider_total_tokens": 27344,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22245,
    "cache_write_input_tokens": 5009
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1880310670003382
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
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_clubxp304j12gnxvDLko4z",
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
        "inputTokens": 5009,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22245,
    "cacheReadInputTokens": 22245,
    "cacheWriteInputTokenCount": 5009,
    "cacheWriteInputTokens": 5009,
    "inputTokens": 1,
    "outputTokens": 89,
    "serverToolUsage": {},
    "totalTokens": 27344
  },
  "metrics": {
    "latencyMs": 1795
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
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_clubxp304j12gnxvDLko4z",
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
          "toolUseId": "tooluse_clubxp304j12gnxvDLko4z",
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
    "input_tokens": 39256,
    "output_tokens": 90,
    "total_tokens": 39346,
    "provider_total_tokens": 39346,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27254,
    "cache_write_input_tokens": 12001
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3510567809998975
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
              "start_line": 121,
              "max_lines": 17
            },
            "name": "read_document",
            "toolUseId": "tooluse_mjZhDQ0du6fewCpPf0449w",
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
        "inputTokens": 12001,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27254,
    "cacheReadInputTokens": 27254,
    "cacheWriteInputTokenCount": 12001,
    "cacheWriteInputTokens": 12001,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 39346
  },
  "metrics": {
    "latencyMs": 1917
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
            "start_line": 121,
            "max_lines": 17
          },
          "name": "read_document",
          "toolUseId": "tooluse_mjZhDQ0du6fewCpPf0449w",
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
          "toolUseId": "tooluse_mjZhDQ0du6fewCpPf0449w",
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
    "input_tokens": 41187,
    "output_tokens": 92,
    "total_tokens": 41279,
    "provider_total_tokens": 41279,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 39255,
    "cache_write_input_tokens": 1931
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7644210380003642
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أقرأ وثيقة الأرامل."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "MA-ASD-WIDOWS",
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_4dlyeH0eYq0qKhxlFl8ldZ",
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
        "inputTokens": 1931,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 39255,
    "cacheReadInputTokens": 39255,
    "cacheWriteInputTokenCount": 1931,
    "cacheWriteInputTokens": 1931,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 41279
  },
  "metrics": {
    "latencyMs": 1365
  }
}
```

### Model text, verbatim

الآن أقرأ وثيقة الأرامل.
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
        "text": "الآن أقرأ وثيقة الأرامل."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "MA-ASD-WIDOWS",
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_4dlyeH0eYq0qKhxlFl8ldZ",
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
          "toolUseId": "tooluse_4dlyeH0eYq0qKhxlFl8ldZ",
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
    "input_tokens": 51857,
    "output_tokens": 8888,
    "total_tokens": 60745,
    "provider_total_tokens": 60745,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 41186,
    "cache_write_input_tokens": 10670
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 90.30688854400069
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ الآن كافة المواد. سأبدأ في صياغة الملفين وحفظهما."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "asd-morocco-guide-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل إرشادي مقارن: الدعم الاجتماعي المباشر بالمغرب (ASD)\\n\\n> **تنبيه منهجي مهم**: هذا الدليل مبني على ثلاث وثائق محفوظة من بوابة maroc.ma بتاريخ الحفظ 7 نونبر 2026. تاريخ الحفظ ≠ تاريخ السريان؛ ولا يوجد لأيّ من الوثائق تاريخ نشر مثبَت آلياً أو تاريخ سريان رسمي مدمج. المبالغ الواردة في خبر الزيادة هي مبالغ **معلَنة** في جلسة برلمانية مؤرخة، وليست مبالغ مرسومة أو موثوقة بنص تشريعي في هذه المجموعة.\\n\\n---\\n\\n## 1. ماذا تفعل الأسرة قبل طلب الاستفادة؟\\n\\nحددت صفحة البرامج العامة (MA-SOCIAL) أن الاستفادة من أغلب برامج الدعم تمر بـ **4 مراحل أساسية** متسلسلة:\\n\\n| المرحلة | الإجراء | الجهة / البوابة |\\n|---------|---------|------------------|\\n| 1 | التسجيل في **RNP** (السجل الوطني للسكان): للحصول على المعرف الرقمي المدني والاجتماعي | rnp.ma |\\n| 2 | التسجيل في **RSU** (السجل الاجتماعي الموحد): لتسجيل الأسرة واحتساب المؤشر الاجتماعي | rsu.ma |\\n| 3 | **تقييم الاستحقاق**: معالجة تلقائية بناءً على عتبة المؤشر المحددة | — |\\n| 4 | **الاستفادة**: تلقي الدعم أو تفعيل الخدمة عند الاستحقاق | — |\\n\\n**المصدر**: [MA-SOCIAL#p1:L111-L128]\\n\\n**ملاحظة جوهرية**: الخطوة 1 (RNP) خطوة **إلزامية لكافة أفراد الأسرة** قبل طلب أي دعم [MA-SOCIAL#p1:L139-L139]. الخطوة 3 معالجة تلقائية بالنظام؛ لا يقدّم الفرد طلباً يدوياً للتقييم.\\n\\n---\\n\\n## 2. التمييز بين أنواع الإعانات داخل ASD\\n\\nالدعم الاجتماعي المباشر (ASD) ليس إعانة واحدة بل **ثلاثة أنواع متمايزة** [MA-SOCIAL#p1:L77-L87]:\\n\\n### 2-أ. الإعانة الخاصة\\n- **المستهدَف**: الأطفال **اليتامى أو المهملون** المقيمون في **مؤسسات الرعاية الاجتماعية**.\\n- **آلية الصرف**: تُدفع في **حساب باسم الطفل** مباشرةً (لا تصل إلى الأسرة).\\n- **الفارق النوعي**: هذه الإعانة ليست للأسر الخاصة، بل لنزلاء المؤسسات المعنيين بإدماجهم الاقتصادي والاجتماعي حال بلوغهم سن الرشد [MA-ASD-INCREASE#p1:L91-L92].\\n- **⚠ التباس في المصدر**: الصفحة العامة تسمي هذا النوع \\\"الإعانة الخاصة\\\" [MA-SOCIAL#p1:L80-L81]، بينما خبر الزيادة يتحدث عن \\\"الأطفال اليتامى والمهملين نزلاء مؤسسات الرعاية\\\" دون أن يذكر مبلغاً صريحاً لهذه الفئة. لا يمكن حسم مبلغ هذه الفئة من الوثائق المتاحة.\\n\\n### 2-ب. الإعانة الإجرائية\\n- **المستهدَف**: **الأسر أو الأفراد** في وضعية هشاشة، **سواء لديهم أولاد أو بدون**.\\n- **المبلغ حسب الصفحة العامة**: مبلغ **ثابت 500 درهم شهرياً** [MA-SOCIAL#p1:L84-L84].\\n- **العلاقة بخبر الزيادة**: خبر الزيادة يذكر **حداً أدنى** للدعم لكل أسرة لا يقل عن 500 درهم (للأسر بدون أطفال أو لها طفل واحد) [MA-ASD-INCREASE#p1:L90-L90]؛ وهذا يتقاطع مع مبلغ الإعانة الإجرائية لكن الخبر لا يقول صراحةً إن هذا الرقم هو الإعانة الإجرائية بعينها. **قيمة الحد الأدنى 500 درهم** تظهر في السياقين، لكن هل هي الإعانة الإجرائية أم هي الحد الأدنى الإجمالي للأسرة بعد الزيادة؟ **الصياغة ملتبسة** ولا تتطابق الوثيقتان تطابقاً تاماً في التسمية.\\n\\n### 2-ج. إعانات الحماية من المخاطر المرتبطة بالطفولة\\n- **المستهدَف**: **الأسر الحاضنة للأطفال** (الأطفال في كنف أسرهم).\\n- **تشمل**: منحة شهرية + دعم تكميلي حسب وضعية الطفل + منحة الولادة + منحة الدخول المدرسي [MA-SOCIAL#p1:L87-L87].\\n- **المبالغ المعلنة في خبر الزيادة** (تُعبّر عن مبالغ ما بعد الزيادة الأولى، ليس المبالغ الأصلية):\\n  - طفل متمدرس أو دون 6 سنوات، من الأطفال الثلاثة الأوائل: **250 درهم/شهر** [MA-ASD-INCREASE#p1:L88-L88]\\n  - طفل غير متمدرس: **175 درهم/شهر** [MA-ASD-INCREASE#p1:L88-L88]\\n  - طفل يتيم الأب (دون 6 سنوات أو متتابع دراسته)، من الثلاثة الأوائل: **375 درهم/شهر** [MA-ASD-INCREASE#p1:L89-L90]\\n\\n---\\n\\n## 3. التمييز بين ASD والتأمين الصحي ودعم السكن\\n\\nالصفحة العامة تعدد **خمسة برامج** ضمن منظومة الدعم الاجتماعي المباشر بالمغرب [MA-SOCIAL#p1:L76-L110]:\\n\\n| البرنامج | الطبيعة | المبلغ / الحجم | البوابة |\\n|----------|---------|----------------|----------|\\n| **ASD** (الدعم الاجتماعي المباشر) | نقدي شهري للأسر الهشة | 3 أنواع إعانات (انظر §2) | anss.gov.ma |\\n| **دعم ضحايا الكوارث** | مساعدات عاجلة وتعويضات | لم يُحدد مبلغ | — |\\n| **دعم الأشخاص في وضعية إعاقة** | 4 محاور: أجهزة، تمدرس، تشغيل، مراكز | لم يُحدد مبلغ | social.gov.ma |\\n| **التأمين الإجباري عن المرض (AMO تضامن)** | تغطية صحية مجانية لغير القادرين | — (خدمة، لا نقد) | amotadamon.ma |\\n| **الدعم المباشر للسكن** | منحة لاقتناء سكن رئيسي ≤ 700 ألف درهم | تصل إلى **100 ألف درهم** | daamsakane.ma |\\n\\n**الفوارق الجوهرية**:\\n- **ASD**: دعم نقدي **شهري دوري** مشروط بالهشاشة الاجتماعية وتقييم RSU.\\n- **AMO**: خدمة صحية **غير نقدية**، الهدف هو الوصول المجاني للرعاية وليس صرف مبالغ.\\n- **دعم السكن**: منحة **مرة واحدة** بحد أقصى 100 ألف درهم لشراء مسكن؛ مشروطة بسقف سعري للمسكن.\\n\\n---\\n\\n## 4. الدعم المباشر للأرامل: برنامج قائم ≠ ASD الحالي\\n\\nالصفحة العامة تذكر \\\"الدعم المباشر للأرامل في وضعية هشاشة\\\" كبرنامج **أُطلق بداية 2015**، مستقل في تاريخه، يهدف لمساعدة الأرامل بدون دخل قار، ويندمج **حالياً** مع السجل الاجتماعي الموحد وفق القانون 72.18 [MA-SOCIAL#p1:L98-L100].\\n\\n**⚠ التباس هام**: الوثيقة لا تقول صراحةً هل برنامج الأرامل القديم (2015) أصبح جزءاً من ASD أم يعمل بصورة موازية بعد الاندماج مع RSU. صياغة \\\"يندمج حالياً مع السجل الاجتماعي الموحد\\\" تشير إلى إعادة استهداف لكن لا تؤكد دمجاً كاملاً بـ ASD.\\n\\n---\\n\\n## 5. تحليل زمن كل خبر وما يُثبته وما لا يُثبته\\n\\n### وثيقة MA-SOCIAL (صفحة البرامج العامة)\\n- **تاريخ الحفظ**: 7 نونبر 2026. لا تاريخ نشر مثبت.\\n- **ما تُثبته**: هيكل المنظومة، أنواع البرامج الخمسة، خطوات الاستفادة الأربع، مبلغ 500 درهم للإعانة الإجرائية.\\n- **ما لا تُثبته**: المبالغ المحدثة بعد أي زيادة؛ لا يُعرف إن كانت محدَّثة لتعكس الزيادة المُعلنة في نونبر 2025.\\n\\n### وثيقة MA-ASD-INCREASE (خبر الزيادة)\\n- **تاريخ الخبر**: الأربعاء 26 نونبر 2025 [MA-ASD-INCREASE#p1:L84-L84] (نشر)؛ الإعلان كان الثلاثاء 25 نونبر 2025 بمجلس المستشارين [MA-ASD-INCREASE#p1:L85-L86].\\n- **مصدر الإعلان**: رئيس الحكومة عزيز أخنوش في جلسة أسئلة شفوية برلمانية.\\n- **الشهر المُعلن للبدء**: \\\"نهاية نونبر الجاري\\\" أي نهاية **نونبر 2025** [MA-ASD-INCREASE#p1:L86-L86].\\n- **ما يُثبته**: المبالغ المُعلنة للزيادة الأولى (250، 175، 375 درهم) وحد أدنى 500 درهم للأسرة؛ ورقم إجمالي لمنظومة الدعم (أزيد من 4 ملايين أسرة، أكثر من 12 مليون مستفيد، أكثر من 5 ملايين طفل) [MA-ASD-INCREASE#p1:L95-L96].\\n- **ما لا يُثبته**:\\n  - هل نُفِّذت الزيادة فعلياً في الموعد المحدد؟ الخبر **إعلان مسبق** لا تأكيد تنفيذ.\\n  - لا يوجد في المجموعة مرسوم أو نص تنفيذي يؤكد السريان.\\n  - المبالغ المذكورة هي مبالغ ما بعد الزيادة، لا قبلها (المبالغ الأصلية غير مذكورة في الخبر).\\n  - **ملاحظة تقنية في الصياغة**: الخبر يقول 250 درهم لـ\\\"كل طفل من الأطفال الثلاثة المتمدرسين الأوائل **أو** دون سن السادسة\\\" [MA-ASD-INCREASE#p1:L88-L88]، ثم يقول 375 درهم للأطفال اليتامى من جهة الأب \\\"الذين تقل أعمارهم عن ست سنوات **وما زالوا يتابعون دراستهم**\\\" [MA-ASD-INCREASE#p1:L89-L90]. الصياغة الأولى استخدمت \\\"أو\\\"، والثانية استخدمت ضمنياً \\\"و\\\" (شرطان مجتمعان). هذا التمييز النحوي ملتبس في الوثيقة الأصلية ولم يُوضَّح: هل يستحق اليتيم الذي هو فقط دون الست سنوات (غير متمدرس) 375 درهم أم لا؟\\n\\n### وثيقة MA-ASD-WIDOWS (خبر الأرامل)\\n- **تاريخ الخبر**: الجمعة 16 يناير 2026 [MA-ASD-WIDOWS#p1:L83-L84] (نشر)؛ التصريح كان الخميس 15 يناير 2026 [MA-ASD-WIDOWS#p1:L85-L85].\\n- **مصدر التصريح**: وزير مكلف بالعلاقات مع البرلمان مصطفى بايتاس، خلال لقاء صحفي عقب مجلس الحكومة.\\n- **الرقم المُعلن**: **390 ألف أرملة** مستفيدة من ASD [MA-ASD-WIDOWS#p1:L85-L86].\\n- **رقم إجمالي إضافي في نفس التصريح**: 3,9 مليون أسرة تستفيد من المنظومة، والغلاف المالي 41,5 مليار درهم برسم سنة 2026 [MA-ASD-WIDOWS#p1:L87-L88].\\n- **ما يُثبته**: عدد الأرامل المستفيدات **في تاريخ التصريح** (يناير 2026)؛ يُثبت أن الأرامل مُدرجات كأسر مستقلة ضمن ASD وليس كبرنامج مستقل أو مندمج كلياً.\\n- **ما لا يُثبته**:\\n  - المبلغ الذي تتلقاه الأرملة شهرياً: الخبر لا يذكر أي مبلغ فردي [لا دليل في MA-ASD-WIDOWS].\\n  - هل تتلقى الأرملة بدون أطفال 500 درهم فقط (الحد الأدنى)، أم أن لها إعانة خاصة؟ لا يُثبت ذلك من المجموعة.\\n  - الرقم 390 ألف هو رقم **آني** في يناير 2026، وقد يتغير.\\n\\n---\\n\\n## 6. موازنة صفحة البرامج العامة مع الخبرين\\n\\n| المحور | صفحة البرامج (MA-SOCIAL) | خبر الزيادة (MA-ASD-INCREASE) | خبر الأرامل (MA-ASD-WIDOWS) |\\n|--------|--------------------------|-------------------------------|------------------------------|\\n| تاريخ التوثيق | حفظ: 7 ن. 2026؛ نشر: غير محدد | خبر: 26 ن. 2025 | خبر: 16 ي. 2026 |\\n| نطاق التغطية | هيكلي وصفي للمنظومة | إعلان رقمي عن زيادة محددة | تصريح عددي عن شريحة الأرامل |\\n| مبالغ ASD | 500 درهم إعانة إجرائية | 250 / 175 / 375 / حد أدنى 500 | لا مبالغ فردية |\\n| رقم الأسر | لا رقم | 4+ مليون أسرة (25 ن. 2025) | 3,9 مليون أسرة (15 ي. 2026) |\\n| ذكر الأرامل | كبرنامج قائم منذ 2015 مندمج مع RSU | لم تُذكر | 390 ألف ضمن ASD |\\n| التحقق الحالي | لا يمكن تأكيد أن الأرقام محدَّثة | مبالغ معلنة لم يُؤكد تنفيذها في المجموعة | عدد آني في يناير 2026 |\\n\\n**تناقض لافت في رقم الأسر**: خبر نونبر 2025 يذكر \\\"أزيد من 4 ملايين أسرة\\\" [MA-ASD-INCREASE#p1:L95-L95]، بينما خبر يناير 2026 يذكر \\\"3,9 مليون أسرة\\\" [MA-ASD-WIDOWS#p1:L87-L87]. الفارق قد يعكس اختلاف التوقيت أو معايير العدّ أو دقة التقريب؛ الوثيقتان لا تُفسران هذا التفاوت.\\n\\n---\\n\\n## 7. الصياغات الملتبسة في الوثائق\\n\\n1. **\\\"دون سن السادسة أو المتمدرسون\\\"**: في خبر الزيادة، مبلغ 250 درهم ينطبق على الثلاثة الأوائل \\\"المتمدرسين الأوائل أو دون سن السادسة\\\" — لا يُوضَّح حال الطفل الذي بلغ السادسة وليس متمدرساً بعد: هل يأخذ 175 أم 250؟\\n\\n2. **\\\"الأطفال اليتامى من جهة الأب\\\"**: الخبر يقيّد 375 درهم بشرطين (دون الست سنوات + يتابعون دراستهم) لكن الصياغة تحتمل أن الشرطين يعملان معاً (و) أو أن أحدهما يكفي (أو). **لم يُحسم** [MA-ASD-INCREASE#p1:L88-L90].\\n\\n3. **الحد الأدنى 500 درهم في خبر الزيادة مقابل 500 درهم في الإعانة الإجرائية**: هل الحد الأدنى هو الإعانة الإجرائية ذاتها أم إضافة إليها؟ لا تُجيب الوثائق المتاحة.\\n\\n4. **برنامج الأرامل 2015 ودمجه مع RSU**: صياغة \\\"يندمج حالياً\\\" تتيح تفسيرين: أ) البرنامج انتهى كياناً مستقلاً وصارت الأرامل يُقيَّمن عبر RSU-ASD, ب) البرنامج لا يزال قائماً لكنه يستخدم RSU للاستهداف. لا حسم في الوثائق.\\n\\n---\\n\\n## 8. أسئلة الاستكمال (ما يحتاج بيانات إضافية)\\n\\n1. **ما المبالغ الأصلية قبل زيادة نونبر 2025؟** (غير مذكورة في أي من الوثائق)\\n2. **هل صدر مرسوم تنفيذي يُثبت سريان الزيادة ابتداء من نهاية نونبر 2025؟**\\n3. **هل تتلقى الأرملة بدون أطفال الحد الأدنى 500 درهم فقط، أم مبلغاً مختلفاً؟**\\n4. **ما المبلغ المدفوع للأطفال اليتامى في مؤسسات الرعاية (الإعانة الخاصة) بعد الزيادة؟**\\n5. **هل يُشترط للطفل اليتيم (375 درهم) أن يكون دون الست سنوات وأن يكون متمدرساً في آنٍ واحد؟**\\n6. **ما الفرق العملي بين برنامج الأرامل 2015 وشريحة الأرامل ضمن ASD الحالي؟**\\n7. **هل الغلاف المالي 41,5 مليار درهم يخص ASD وحده أم تعميم الحماية الاجتماعية الشامل (بما فيه AMO)?**\\n8. **ما تأثير عدد الأطفال على الإجمالي الشهري للأسرة؟ (لا حسبة في هذا الدليل، لغياب الأسرة النموذجية)**\\n\\n---\\n\\n## 9. مصادر الوثائق المستخدمة\\n\\n| المعرف | العنوان | الرابط |\\n|--------|---------|--------|\\n| MA-SOCIAL | الدعم الاجتماعي (صفحة برامج عامة) | https://www.maroc.ma/ar/الدعم-الاجتماعي |\\n| MA-ASD-INCREASE | الزيادة الأولى في مبالغ الدعم الاجتماعي المباشر | https://maroc.ma/ar/الأخبار/الزيادة-الأولى... |\\n| MA-ASD-WIDOWS | استفادة 390 ألف أرملة من برنامج الدعم الاجتماعي المباشر | https://maroc.ma/ar/الأخبار/استفادة-390-ألف... |\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"_metadata\\\": {\\n    \\\"sources\\\": [\\n      \\\"MA-ASD-INCREASE\\\",\\n      \\\"MA-ASD-WIDOWS\\\",\\n      \\\"MA-SOCIAL\\\"\\n    ],\\n    \\\"captured_at_utc\\\": \\\"2026-11-07\\\",\\n    \\\"note_on_fields\\\": \\\"جميع القيم العددية مستخرجة من الإعلانات المذكورة في الوثائق. القيم المعلنة في خبر الزيادة تعبّر عن مبالغ ما بعد الزيادة الأولى (أُعلن عنها 25 نونبر 2025)؛ هي إعلان رئيس الحكومة في مجلس المستشارين ولا يوجد في المجموعة نص تنفيذي يؤكد التطبيق.\\\"\\n  },\\n\\n  \\\"increase_news_date\\\": \\\"2025-11-26\\\",\\n\\n  \\\"announced_start_month\\\": \\\"2025-11\\\",\\n\\n  \\\"school_or_under6_first3_mad\\\": 250,\\n\\n  \\\"non_school_child_mad\\\": 175,\\n\\n  \\\"father_orphan_first3_mad\\\": 375,\\n\\n  \\\"minimum_household_mad\\\": 500,\\n\\n  \\\"reported_widows\\\": 390000,\\n\\n  \\\"widows_news_date\\\": \\\"2026-01-16\\\",\\n\\n  \\\"individual_entitlement\\\": null,\\n\\n  \\\"current_rate_verified\\\": null,\\n\\n  \\\"_field_conditions\\\": {\\n    \\\"increase_news_date\\\": \\\"تاريخ نشر خبر إعلان رئيس الحكومة في مجلس المستشارين (26 نونبر 2025). المصدر: MA-ASD-INCREASE السطر 84.\\\",\\n    \\\"announced_start_month\\\": \\\"الشهر المُعلن لبدء التطبيق: نهاية نونبر 2025 كما صرّح به رئيس الحكومة. المصدر: MA-ASD-INCREASE السطر 86. هذا إعلان لا تأكيد تنفيذ.\\\",\\n    \\\"school_or_under6_first3_mad\\\": \\\"مبلغ 250 درهم/شهر عن كل طفل من الأطفال الثلاثة الأوائل المتمدرسين أو دون سن السادسة. المصدر: MA-ASD-INCREASE السطر 88. شرط التأهل ملتبس: هل يكفي أحد الشرطين (التمدرس أو دون السادسة) أم كلاهما مجتمعان؟ الخبر استخدم 'أو'.\\\",\\n    \\\"non_school_child_mad\\\": \\\"مبلغ 175 درهم/شهر عن كل طفل غير متمدرس. المصدر: MA-ASD-INCREASE السطر 88. لا يُحدد عمر سقفي. لا حد أقصى لعدد الأطفال الذين ينطبق عليهم هذا المبلغ مذكور في الوثيقة.\\\",\\n    \\\"father_orphan_first3_mad\\\": \\\"مبلغ 375 درهم/شهر عن كل طفل يتيم من جهة الأب، من الثلاثة الأوائل. المصدر: MA-ASD-INCREASE السطر 89-90. الخبر يذكر شرطين: دون ست سنوات 'و' يتابعون دراستهم — التباس نحوي: هل الشرطان معاً لازمان أم يكفي أحدهما؟\\\",\\n    \\\"minimum_household_mad\\\": \\\"الحد الأدنى للدعم المباشر لأي أسرة مهما كانت تركيبتها، وبالتحديد الأسر بدون أطفال أو لها طفل واحد. المصدر: MA-ASD-INCREASE السطر 90. لا تُجيب الوثائق إن كان هذا هو الإعانة الإجرائية ذاتها (500 درهم في MA-SOCIAL السطر 84) أم مبلغ أعلى منها.\\\",\\n    \\\"reported_widows\\\": \\\"عدد الأرامل المستفيدات من ASD كما صرّح وزير بايتاس في 15 يناير 2026. المصدر: MA-ASD-WIDOWS السطر 85-86. هذا رقم آني لتاريخ التصريح، لا رقم دائم.\\\",\\n    \\\"widows_news_date\\\": \\\"تاريخ نشر خبر تصريح بايتاس (16 يناير 2026). المصدر: MA-ASD-WIDOWS السطر 83-84.\\\",\\n    \\\"individual_entitlement\\\": \\\"null — لا تُحدد الوثائق المتاحة مبلغاً فردياً خاصاً بالأرملة مستقلاً عن معادلة الأسرة (عدد الأطفال + الحد الأدنى). خبر الأرامل لا يذكر أي مبلغ.\\\",\\n    \\\"current_rate_verified\\\": \\\"null — الزيادة أُعلنت في نونبر 2025 وتبدأ 'من نهاية نونبر الجاري'، لكن لا يوجد في المجموعة نص تأكيد تنفيذ أو مرسوم. لا يمكن التحقق من أن الأسعار المعلنة هي الأسعار المطبقة فعلياً اليوم.\\\"\\n  }\\n}\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_G0lM4jMUUgQpyVauV7TP1u",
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
        "inputTokens": 10670,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 41186,
    "cacheReadInputTokens": 41186,
    "cacheWriteInputTokenCount": 10670,
    "cacheWriteInputTokens": 10670,
    "inputTokens": 1,
    "outputTokens": 8888,
    "serverToolUsage": {},
    "totalTokens": 60745
  },
  "metrics": {
    "latencyMs": 89797
  }
}
```

### Model text, verbatim

لديّ الآن كافة المواد. سأبدأ في صياغة الملفين وحفظهما.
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
        "text": "لديّ الآن كافة المواد. سأبدأ في صياغة الملفين وحفظهما."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "asd-morocco-guide-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"guide.md\",\n    \"content\": \"# دليل إرشادي مقارن: الدعم الاجتماعي المباشر بالمغرب (ASD)\\n\\n> **تنبيه منهجي مهم**: هذا الدليل مبني على ثلاث وثائق محفوظة من بوابة maroc.ma بتاريخ الحفظ 7 نونبر 2026. تاريخ الحفظ ≠ تاريخ السريان؛ ولا يوجد لأيّ من الوثائق تاريخ نشر مثبَت آلياً أو تاريخ سريان رسمي مدمج. المبالغ الواردة في خبر الزيادة هي مبالغ **معلَنة** في جلسة برلمانية مؤرخة، وليست مبالغ مرسومة أو موثوقة بنص تشريعي في هذه المجموعة.\\n\\n---\\n\\n## 1. ماذا تفعل الأسرة قبل طلب الاستفادة؟\\n\\nحددت صفحة البرامج العامة (MA-SOCIAL) أن الاستفادة من أغلب برامج الدعم تمر بـ **4 مراحل أساسية** متسلسلة:\\n\\n| المرحلة | الإجراء | الجهة / البوابة |\\n|---------|---------|------------------|\\n| 1 | التسجيل في **RNP** (السجل الوطني للسكان): للحصول على المعرف الرقمي المدني والاجتماعي | rnp.ma |\\n| 2 | التسجيل في **RSU** (السجل الاجتماعي الموحد): لتسجيل الأسرة واحتساب المؤشر الاجتماعي | rsu.ma |\\n| 3 | **تقييم الاستحقاق**: معالجة تلقائية بناءً على عتبة المؤشر المحددة | — |\\n| 4 | **الاستفادة**: تلقي الدعم أو تفعيل الخدمة عند الاستحقاق | — |\\n\\n**المصدر**: [MA-SOCIAL#p1:L111-L128]\\n\\n**ملاحظة جوهرية**: الخطوة 1 (RNP) خطوة **إلزامية لكافة أفراد الأسرة** قبل طلب أي دعم [MA-SOCIAL#p1:L139-L139]. الخطوة 3 معالجة تلقائية بالنظام؛ لا يقدّم الفرد طلباً يدوياً للتقييم.\\n\\n---\\n\\n## 2. التمييز بين أنواع الإعانات داخل ASD\\n\\nالدعم الاجتماعي المباشر (ASD) ليس إعانة واحدة بل **ثلاثة أنواع متمايزة** [MA-SOCIAL#p1:L77-L87]:\\n\\n### 2-أ. الإعانة الخاصة\\n- **المستهدَف**: الأطفال **اليتامى أو المهملون** المقيمون في **مؤسسات الرعاية الاجتماعية**.\\n- **آلية الصرف**: تُدفع في **حساب باسم الطفل** مباشرةً (لا تصل إلى الأسرة).\\n- **الفارق النوعي**: هذه الإعانة ليست للأسر الخاصة، بل لنزلاء المؤسسات المعنيين بإدماجهم الاقتصادي والاجتماعي حال بلوغهم سن الرشد [MA-ASD-INCREASE#p1:L91-L92].\\n- **⚠ التباس في المصدر**: الصفحة العامة تسمي هذا النوع \\\"الإعانة الخاصة\\\" [MA-SOCIAL#p1:L80-L81]، بينما خبر الزيادة يتحدث عن \\\"الأطفال اليتامى والمهملين نزلاء مؤسسات الرعاية\\\" دون أن يذكر مبلغاً صريحاً لهذه الفئة. لا يمكن حسم مبلغ هذه الفئة من الوثائق المتاحة.\\n\\n### 2-ب. الإعانة الإجرائية\\n- **المستهدَف**: **الأسر أو الأفراد** في وضعية هشاشة، **سواء لديهم أولاد أو بدون**.\\n- **المبلغ حسب الصفحة العامة**: مبلغ **ثابت 500 درهم شهرياً** [MA-SOCIAL#p1:L84-L84].\\n- **العلاقة بخبر الزيادة**: خبر الزيادة يذكر **حداً أدنى** للدعم لكل أسرة لا يقل عن 500 درهم (للأسر بدون أطفال أو لها طفل واحد) [MA-ASD-INCREASE#p1:L90-L90]؛ وهذا يتقاطع مع مبلغ الإعانة الإجرائية لكن الخبر لا يقول صراحةً إن هذا الرقم هو الإعانة الإجرائية بعينها. **قيمة الحد الأدنى 500 درهم** تظهر في السياقين، لكن هل هي الإعانة الإجرائية أم هي الحد الأدنى الإجمالي للأسرة بعد الزيادة؟ **الصياغة ملتبسة** ولا تتطابق الوثيقتان تطابقاً تاماً في التسمية.\\n\\n### 2-ج. إعانات الحماية من المخاطر المرتبطة بالطفولة\\n- **المستهدَف**: **الأسر الحاضنة للأطفال** (الأطفال في كنف أسرهم).\\n- **تشمل**: منحة شهرية + دعم تكميلي حسب وضعية الطفل + منحة الولادة + منحة الدخول المدرسي [MA-SOCIAL#p1:L87-L87].\\n- **المبالغ المعلنة في خبر الزيادة** (تُعبّر عن مبالغ ما بعد الزيادة الأولى، ليس المبالغ الأصلية):\\n  - طفل متمدرس أو دون 6 سنوات، من الأطفال الثلاثة الأوائل: **250 درهم/شهر** [MA-ASD-INCREASE#p1:L88-L88]\\n  - طفل غير متمدرس: **175 درهم/شهر** [MA-ASD-INCREASE#p1:L88-L88]\\n  - طفل يتيم الأب (دون 6 سنوات أو متتابع دراسته)، من الثلاثة الأوائل: **375 درهم/شهر** [MA-ASD-INCREASE#p1:L89-L90]\\n\\n---\\n\\n## 3. التمييز بين ASD والتأمين الصحي ودعم السكن\\n\\nالصفحة العامة تعدد **خمسة برامج** ضمن منظومة الدعم الاجتماعي المباشر بالمغرب [MA-SOCIAL#p1:L76-L110]:\\n\\n| البرنامج | الطبيعة | المبلغ / الحجم | البوابة |\\n|----------|---------|----------------|----------|\\n| **ASD** (الدعم الاجتماعي المباشر) | نقدي شهري للأسر الهشة | 3 أنواع إعانات (انظر §2) | anss.gov.ma |\\n| **دعم ضحايا الكوارث** | مساعدات عاجلة وتعويضات | لم يُحدد مبلغ | — |\\n| **دعم الأشخاص في وضعية إعاقة** | 4 محاور: أجهزة، تمدرس، تشغيل، مراكز | لم يُحدد مبلغ | social.gov.ma |\\n| **التأمين الإجباري عن المرض (AMO تضامن)** | تغطية صحية مجانية لغير القادرين | — (خدمة، لا نقد) | amotadamon.ma |\\n| **الدعم المباشر للسكن** | منحة لاقتناء سكن رئيسي ≤ 700 ألف درهم | تصل إلى **100 ألف درهم** | daamsakane.ma |\\n\\n**الفوارق الجوهرية**:\\n- **ASD**: دعم نقدي **شهري دوري** مشروط بالهشاشة الاجتماعية وتقييم RSU.\\n- **AMO**: خدمة صحية **غير نقدية**، الهدف هو الوصول المجاني للرعاية وليس صرف مبالغ.\\n- **دعم السكن**: منحة **مرة واحدة** بحد أقصى 100 ألف درهم لشراء مسكن؛ مشروطة بسقف سعري للمسكن.\\n\\n---\\n\\n## 4. الدعم المباشر للأرامل: برنامج قائم ≠ ASD الحالي\\n\\nالصفحة العامة تذكر \\\"الدعم المباشر للأرامل في وضعية هشاشة\\\" كبرنامج **أُطلق بداية 2015**، مستقل في تاريخه، يهدف لمساعدة الأرامل بدون دخل قار، ويندمج **حالياً** مع السجل الاجتماعي الموحد وفق القانون 72.18 [MA-SOCIAL#p1:L98-L100].\\n\\n**⚠ التباس هام**: الوثيقة لا تقول صراحةً هل برنامج الأرامل القديم (2015) أصبح جزءاً من ASD أم يعمل بصورة موازية بعد الاندماج مع RSU. صياغة \\\"يندمج حالياً مع السجل الاجتماعي الموحد\\\" تشير إلى إعادة استهداف لكن لا تؤكد دمجاً كاملاً بـ ASD.\\n\\n---\\n\\n## 5. تحليل زمن كل خبر وما يُثبته وما لا يُثبته\\n\\n### وثيقة MA-SOCIAL (صفحة البرامج العامة)\\n- **تاريخ الحفظ**: 7 نونبر 2026. لا تاريخ نشر مثبت.\\n- **ما تُثبته**: هيكل المنظومة، أنواع البرامج الخمسة، خطوات الاستفادة الأربع، مبلغ 500 درهم للإعانة الإجرائية.\\n- **ما لا تُثبته**: المبالغ المحدثة بعد أي زيادة؛ لا يُعرف إن كانت محدَّثة لتعكس الزيادة المُعلنة في نونبر 2025.\\n\\n### وثيقة MA-ASD-INCREASE (خبر الزيادة)\\n- **تاريخ الخبر**: الأربعاء 26 نونبر 2025 [MA-ASD-INCREASE#p1:L84-L84] (نشر)؛ الإعلان كان الثلاثاء 25 نونبر 2025 بمجلس المستشارين [MA-ASD-INCREASE#p1:L85-L86].\\n- **مصدر الإعلان**: رئيس الحكومة عزيز أخنوش في جلسة أسئلة شفوية برلمانية.\\n- **الشهر المُعلن للبدء**: \\\"نهاية نونبر الجاري\\\" أي نهاية **نونبر 2025** [MA-ASD-INCREASE#p1:L86-L86].\\n- **ما يُثبته**: المبالغ المُعلنة للزيادة الأولى (250، 175، 375 درهم) وحد أدنى 500 درهم للأسرة؛ ورقم إجمالي لمنظومة الدعم (أزيد من 4 ملايين أسرة، أكثر من 12 مليون مستفيد، أكثر من 5 ملايين طفل) [MA-ASD-INCREASE#p1:L95-L96].\\n- **ما لا يُثبته**:\\n  - هل نُفِّذت الزيادة فعلياً في الموعد المحدد؟ الخبر **إعلان مسبق** لا تأكيد تنفيذ.\\n  - لا يوجد في المجموعة مرسوم أو نص تنفيذي يؤكد السريان.\\n  - المبالغ المذكورة هي مبالغ ما بعد الزيادة، لا قبلها (المبالغ الأصلية غير مذكورة في الخبر).\\n  - **ملاحظة تقنية في الصياغة**: الخبر يقول 250 درهم لـ\\\"كل طفل من الأطفال الثلاثة المتمدرسين الأوائل **أو** دون سن السادسة\\\" [MA-ASD-INCREASE#p1:L88-L88]، ثم يقول 375 درهم للأطفال اليتامى من جهة الأب \\\"الذين تقل أعمارهم عن ست سنوات **وما زالوا يتابعون دراستهم**\\\" [MA-ASD-INCREASE#p1:L89-L90]. الصياغة الأولى استخدمت \\\"أو\\\"، والثانية استخدمت ضمنياً \\\"و\\\" (شرطان مجتمعان). هذا التمييز النحوي ملتبس في الوثيقة الأصلية ولم يُوضَّح: هل يستحق اليتيم الذي هو فقط دون الست سنوات (غير متمدرس) 375 درهم أم لا؟\\n\\n### وثيقة MA-ASD-WIDOWS (خبر الأرامل)\\n- **تاريخ الخبر**: الجمعة 16 يناير 2026 [MA-ASD-WIDOWS#p1:L83-L84] (نشر)؛ التصريح كان الخميس 15 يناير 2026 [MA-ASD-WIDOWS#p1:L85-L85].\\n- **مصدر التصريح**: وزير مكلف بالعلاقات مع البرلمان مصطفى بايتاس، خلال لقاء صحفي عقب مجلس الحكومة.\\n- **الرقم المُعلن**: **390 ألف أرملة** مستفيدة من ASD [MA-ASD-WIDOWS#p1:L85-L86].\\n- **رقم إجمالي إضافي في نفس التصريح**: 3,9 مليون أسرة تستفيد من المنظومة، والغلاف المالي 41,5 مليار درهم برسم سنة 2026 [MA-ASD-WIDOWS#p1:L87-L88].\\n- **ما يُثبته**: عدد الأرامل المستفيدات **في تاريخ التصريح** (يناير 2026)؛ يُثبت أن الأرامل مُدرجات كأسر مستقلة ضمن ASD وليس كبرنامج مستقل أو مندمج كلياً.\\n- **ما لا يُثبته**:\\n  - المبلغ الذي تتلقاه الأرملة شهرياً: الخبر لا يذكر أي مبلغ فردي [لا دليل في MA-ASD-WIDOWS].\\n  - هل تتلقى الأرملة بدون أطفال 500 درهم فقط (الحد الأدنى)، أم أن لها إعانة خاصة؟ لا يُثبت ذلك من المجموعة.\\n  - الرقم 390 ألف هو رقم **آني** في يناير 2026، وقد يتغير.\\n\\n---\\n\\n## 6. موازنة صفحة البرامج العامة مع الخبرين\\n\\n| المحور | صفحة البرامج (MA-SOCIAL) | خبر الزيادة (MA-ASD-INCREASE) | خبر الأرامل (MA-ASD-WIDOWS) |\\n|--------|--------------------------|-------------------------------|------------------------------|\\n| تاريخ التوثيق | حفظ: 7 ن. 2026؛ نشر: غير محدد | خبر: 26 ن. 2025 | خبر: 16 ي. 2026 |\\n| نطاق التغطية | هيكلي وصفي للمنظومة | إعلان رقمي عن زيادة محددة | تصريح عددي عن شريحة الأرامل |\\n| مبالغ ASD | 500 درهم إعانة إجرائية | 250 / 175 / 375 / حد أدنى 500 | لا مبالغ فردية |\\n| رقم الأسر | لا رقم | 4+ مليون أسرة (25 ن. 2025) | 3,9 مليون أسرة (15 ي. 2026) |\\n| ذكر الأرامل | كبرنامج قائم منذ 2015 مندمج مع RSU | لم تُذكر | 390 ألف ضمن ASD |\\n| التحقق الحالي | لا يمكن تأكيد أن الأرقام محدَّثة | مبالغ معلنة لم يُؤكد تنفيذها في المجموعة | عدد آني في يناير 2026 |\\n\\n**تناقض لافت في رقم الأسر**: خبر نونبر 2025 يذكر \\\"أزيد من 4 ملايين أسرة\\\" [MA-ASD-INCREASE#p1:L95-L95]، بينما خبر يناير 2026 يذكر \\\"3,9 مليون أسرة\\\" [MA-ASD-WIDOWS#p1:L87-L87]. الفارق قد يعكس اختلاف التوقيت أو معايير العدّ أو دقة التقريب؛ الوثيقتان لا تُفسران هذا التفاوت.\\n\\n---\\n\\n## 7. الصياغات الملتبسة في الوثائق\\n\\n1. **\\\"دون سن السادسة أو المتمدرسون\\\"**: في خبر الزيادة، مبلغ 250 درهم ينطبق على الثلاثة الأوائل \\\"المتمدرسين الأوائل أو دون سن السادسة\\\" — لا يُوضَّح حال الطفل الذي بلغ السادسة وليس متمدرساً بعد: هل يأخذ 175 أم 250؟\\n\\n2. **\\\"الأطفال اليتامى من جهة الأب\\\"**: الخبر يقيّد 375 درهم بشرطين (دون الست سنوات + يتابعون دراستهم) لكن الصياغة تحتمل أن الشرطين يعملان معاً (و) أو أن أحدهما يكفي (أو). **لم يُحسم** [MA-ASD-INCREASE#p1:L88-L90].\\n\\n3. **الحد الأدنى 500 درهم في خبر الزيادة مقابل 500 درهم في الإعانة الإجرائية**: هل الحد الأدنى هو الإعانة الإجرائية ذاتها أم إضافة إليها؟ لا تُجيب الوثائق المتاحة.\\n\\n4. **برنامج الأرامل 2015 ودمجه مع RSU**: صياغة \\\"يندمج حالياً\\\" تتيح تفسيرين: أ) البرنامج انتهى كياناً مستقلاً وصارت الأرامل يُقيَّمن عبر RSU-ASD, ب) البرنامج لا يزال قائماً لكنه يستخدم RSU للاستهداف. لا حسم في الوثائق.\\n\\n---\\n\\n## 8. أسئلة الاستكمال (ما يحتاج بيانات إضافية)\\n\\n1. **ما المبالغ الأصلية قبل زيادة نونبر 2025؟** (غير مذكورة في أي من الوثائق)\\n2. **هل صدر مرسوم تنفيذي يُثبت سريان الزيادة ابتداء من نهاية نونبر 2025؟**\\n3. **هل تتلقى الأرملة بدون أطفال الحد الأدنى 500 درهم فقط، أم مبلغاً مختلفاً؟**\\n4. **ما المبلغ المدفوع للأطفال اليتامى في مؤسسات الرعاية (الإعانة الخاصة) بعد الزيادة؟**\\n5. **هل يُشترط للطفل اليتيم (375 درهم) أن يكون دون الست سنوات وأن يكون متمدرساً في آنٍ واحد؟**\\n6. **ما الفرق العملي بين برنامج الأرامل 2015 وشريحة الأرامل ضمن ASD الحالي؟**\\n7. **هل الغلاف المالي 41,5 مليار درهم يخص ASD وحده أم تعميم الحماية الاجتماعية الشامل (بما فيه AMO)?**\\n8. **ما تأثير عدد الأطفال على الإجمالي الشهري للأسرة؟ (لا حسبة في هذا الدليل، لغياب الأسرة النموذجية)**\\n\\n---\\n\\n## 9. مصادر الوثائق المستخدمة\\n\\n| المعرف | العنوان | الرابط |\\n|--------|---------|--------|\\n| MA-SOCIAL | الدعم الاجتماعي (صفحة برامج عامة) | https://www.maroc.ma/ar/الدعم-الاجتماعي |\\n| MA-ASD-INCREASE | الزيادة الأولى في مبالغ الدعم الاجتماعي المباشر | https://maroc.ma/ar/الأخبار/الزيادة-الأولى... |\\n| MA-ASD-WIDOWS | استفادة 390 ألف أرملة من برنامج الدعم الاجتماعي المباشر | https://maroc.ma/ar/الأخبار/استفادة-390-ألف... |\\n\"\n  },\n  {\n    \"name\": \"result.json\",\n    \"content\": \"{\\n  \\\"_metadata\\\": {\\n    \\\"sources\\\": [\\n      \\\"MA-ASD-INCREASE\\\",\\n      \\\"MA-ASD-WIDOWS\\\",\\n      \\\"MA-SOCIAL\\\"\\n    ],\\n    \\\"captured_at_utc\\\": \\\"2026-11-07\\\",\\n    \\\"note_on_fields\\\": \\\"جميع القيم العددية مستخرجة من الإعلانات المذكورة في الوثائق. القيم المعلنة في خبر الزيادة تعبّر عن مبالغ ما بعد الزيادة الأولى (أُعلن عنها 25 نونبر 2025)؛ هي إعلان رئيس الحكومة في مجلس المستشارين ولا يوجد في المجموعة نص تنفيذي يؤكد التطبيق.\\\"\\n  },\\n\\n  \\\"increase_news_date\\\": \\\"2025-11-26\\\",\\n\\n  \\\"announced_start_month\\\": \\\"2025-11\\\",\\n\\n  \\\"school_or_under6_first3_mad\\\": 250,\\n\\n  \\\"non_school_child_mad\\\": 175,\\n\\n  \\\"father_orphan_first3_mad\\\": 375,\\n\\n  \\\"minimum_household_mad\\\": 500,\\n\\n  \\\"reported_widows\\\": 390000,\\n\\n  \\\"widows_news_date\\\": \\\"2026-01-16\\\",\\n\\n  \\\"individual_entitlement\\\": null,\\n\\n  \\\"current_rate_verified\\\": null,\\n\\n  \\\"_field_conditions\\\": {\\n    \\\"increase_news_date\\\": \\\"تاريخ نشر خبر إعلان رئيس الحكومة في مجلس المستشارين (26 نونبر 2025). المصدر: MA-ASD-INCREASE السطر 84.\\\",\\n    \\\"announced_start_month\\\": \\\"الشهر المُعلن لبدء التطبيق: نهاية نونبر 2025 كما صرّح به رئيس الحكومة. المصدر: MA-ASD-INCREASE السطر 86. هذا إعلان لا تأكيد تنفيذ.\\\",\\n    \\\"school_or_under6_first3_mad\\\": \\\"مبلغ 250 درهم/شهر عن كل طفل من الأطفال الثلاثة الأوائل المتمدرسين أو دون سن السادسة. المصدر: MA-ASD-INCREASE السطر 88. شرط التأهل ملتبس: هل يكفي أحد الشرطين (التمدرس أو دون السادسة) أم كلاهما مجتمعان؟ الخبر استخدم 'أو'.\\\",\\n    \\\"non_school_child_mad\\\": \\\"مبلغ 175 درهم/شهر عن كل طفل غير متمدرس. المصدر: MA-ASD-INCREASE السطر 88. لا يُحدد عمر سقفي. لا حد أقصى لعدد الأطفال الذين ينطبق عليهم هذا المبلغ مذكور في الوثيقة.\\\",\\n    \\\"father_orphan_first3_mad\\\": \\\"مبلغ 375 درهم/شهر عن كل طفل يتيم من جهة الأب، من الثلاثة الأوائل. المصدر: MA-ASD-INCREASE السطر 89-90. الخبر يذكر شرطين: دون ست سنوات 'و' يتابعون دراستهم — التباس نحوي: هل الشرطان معاً لازمان أم يكفي أحدهما؟\\\",\\n    \\\"minimum_household_mad\\\": \\\"الحد الأدنى للدعم المباشر لأي أسرة مهما كانت تركيبتها، وبالتحديد الأسر بدون أطفال أو لها طفل واحد. المصدر: MA-ASD-INCREASE السطر 90. لا تُجيب الوثائق إن كان هذا هو الإعانة الإجرائية ذاتها (500 درهم في MA-SOCIAL السطر 84) أم مبلغ أعلى منها.\\\",\\n    \\\"reported_widows\\\": \\\"عدد الأرامل المستفيدات من ASD كما صرّح وزير بايتاس في 15 يناير 2026. المصدر: MA-ASD-WIDOWS السطر 85-86. هذا رقم آني لتاريخ التصريح، لا رقم دائم.\\\",\\n    \\\"widows_news_date\\\": \\\"تاريخ نشر خبر تصريح بايتاس (16 يناير 2026). المصدر: MA-ASD-WIDOWS السطر 83-84.\\\",\\n    \\\"individual_entitlement\\\": \\\"null — لا تُحدد الوثائق المتاحة مبلغاً فردياً خاصاً بالأرملة مستقلاً عن معادلة الأسرة (عدد الأطفال + الحد الأدنى). خبر الأرامل لا يذكر أي مبلغ.\\\",\\n    \\\"current_rate_verified\\\": \\\"null — الزيادة أُعلنت في نونبر 2025 وتبدأ 'من نهاية نونبر الجاري'، لكن لا يوجد في المجموعة نص تأكيد تنفيذ أو مرسوم. لا يمكن التحقق من أن الأسعار المعلنة هي الأسعار المطبقة فعلياً اليوم.\\\"\\n  }\\n}\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_G0lM4jMUUgQpyVauV7TP1u",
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
          "toolUseId": "tooluse_G0lM4jMUUgQpyVauV7TP1u",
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
    "input_tokens": 60839,
    "output_tokens": 61,
    "total_tokens": 60900,
    "provider_total_tokens": 60900,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 51856,
    "cache_write_input_tokens": 8982
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.286264559999836
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأتحقق من مساحة العمل أولاً لمعرفة الوضع الحالي."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_n1C7JByJBHxw3lQF1GQLqk",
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
        "inputTokens": 8982,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 51856,
    "cacheReadInputTokens": 51856,
    "cacheWriteInputTokenCount": 8982,
    "cacheWriteInputTokens": 8982,
    "inputTokens": 1,
    "outputTokens": 61,
    "serverToolUsage": {},
    "totalTokens": 60900
  },
  "metrics": {
    "latencyMs": 1711
  }
}
```

### Model text, verbatim

سأتحقق من مساحة العمل أولاً لمعرفة الوضع الحالي.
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
        "text": "سأتحقق من مساحة العمل أولاً لمعرفة الوضع الحالي."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_n1C7JByJBHxw3lQF1GQLqk",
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
          "toolUseId": "tooluse_n1C7JByJBHxw3lQF1GQLqk",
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
    "input_tokens": 60937,
    "output_tokens": 6735,
    "total_tokens": 67672,
    "provider_total_tokens": 67672,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 60838,
    "cache_write_input_tokens": 98
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 67.2964818749997
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المراجعة 0. سأحاول مرة أخرى بتبسيط المحتوى."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "asd-morocco-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"_metadata\": {\n    \"sources\": [\"MA-ASD-INCREASE\", \"MA-ASD-WIDOWS\", \"MA-SOCIAL\"],\n    \"captured_at_utc\": \"2026-11-07\",\n    \"note\": \"القيم العددية مستخرجة من اعلانات في الوثائق. مبالغ خبر الزيادة معلنة في مجلس المستشارين 25 نونبر 2025 ولا يوجد نص تنفيذي في المجموعة يؤكد التطبيق.\"\n  },\n  \"increase_news_date\": \"2025-11-26\",\n  \"announced_start_month\": \"2025-11\",\n  \"school_or_under6_first3_mad\": 250,\n  \"non_school_child_mad\": 175,\n  \"father_orphan_first3_mad\": 375,\n  \"minimum_household_mad\": 500,\n  \"reported_widows\": 390000,\n  \"widows_news_date\": \"2026-01-16\",\n  \"individual_entitlement\": null,\n  \"current_rate_verified\": null,\n  \"_field_conditions\": {\n    \"increase_news_date\": \"تاريخ نشر خبر الاعلان 26 نونبر 2025. المصدر MA-ASD-INCREASE السطر 84.\",\n    \"announced_start_month\": \"الشهر المعلن لبدء التطبيق نهاية نونبر 2025 MA-ASD-INCREASE السطر 86. اعلان لا تاكيد تنفيذ.\",\n    \"school_or_under6_first3_mad\": \"250 درهم شهريا عن كل طفل من الثلاثة الاوائل المتمدرسين او دون السادسة. MA-ASD-INCREASE السطر 88. شرط التاهل ملتبس: هل يكفي احد الشرطين ام كلاهما؟ الخبر استخدم او.\",\n    \"non_school_child_mad\": \"175 درهم شهريا عن كل طفل غير متمدرس. MA-ASD-INCREASE السطر 88. لا حد اقصى لعدد الاطفال المذكور في الوثيقة.\",\n    \"father_orphan_first3_mad\": \"375 درهم شهريا عن كل يتيم من جهة الاب من الثلاثة الاوائل. MA-ASD-INCREASE السطر 89-90. التباس: هل شرطا دون الست سنوات ومتابعة الدراسة لازمان معا؟\",\n    \"minimum_household_mad\": \"الحد الادنى لاي اسرة مهما كانت تركيبتها. MA-ASD-INCREASE السطر 90. لا تجيب الوثائق ان كان هو الاعانة الاجرائية ذاتها 500 درهم في MA-SOCIAL السطر 84.\",\n    \"reported_widows\": \"عدد الارامل المستفيدات كما صرح وزير بايتاس 15 يناير 2026. MA-ASD-WIDOWS السطر 85-86. رقم اني لتاريخ التصريح.\",\n    \"widows_news_date\": \"تاريخ نشر خبر تصريح بايتاس 16 يناير 2026. MA-ASD-WIDOWS السطر 83-84.\",\n    \"individual_entitlement\": \"null: لا تحدد الوثائق مبلغا فرديا خاصا بالارملة. خبر الارامل لا يذكر اي مبلغ.\",\n    \"current_rate_verified\": \"null: الزيادة اعلنت نونبر 2025 لكن لا يوجد في المجموعة نص تاكيد تنفيذ او مرسوم.\"\n  }\n}\n"
                },
                {
                  "name": "guide.md",
                  "content": "# دليل ارشادي مقارن: الدعم الاجتماعي المباشر بالمغرب (ASD)\n\n> **تنبيه منهجي**: هذا الدليل مبني على ثلاث وثائق محفوظة من بوابة maroc.ma بتاريخ حفظ 7 نونبر 2026. تاريخ الحفظ لا يساوي تاريخ السريان. لا يوجد لاي من الوثائق تاريخ نشر مثبت آليا. المبالغ الواردة في خبر الزيادة هي مبالغ معلنة في جلسة برلمانية مؤرخة وليست مؤكدة بنص تشريعي في هذه المجموعة.\n\n---\n\n## 1. ما تفعله الاسرة قبل طلب الاستفادة\n\nحددت صفحة البرامج العامة (MA-SOCIAL) ان الاستفادة من اغلب برامج الدعم تمر بـ 4 مراحل اساسية متسلسلة [MA-SOCIAL#p1:L111-L128]:\n\n1. التسجيل في RNP (السجل الوطني للسكان): للحصول على المعرف الرقمي المدني والاجتماعي — rnp.ma\n2. التسجيل في RSU (السجل الاجتماعي الموحد): لتسجيل الاسرة واحتساب المؤشر الاجتماعي — rsu.ma\n3. تقييم الاستحقاق: معالجة تلقائية بناء على عتبة المؤشر المحددة\n4. الاستفادة: تلقي الدعم او تفعيل الخدمة للمستحقين\n\nالخطوة الاولى (RNP) الزامية لكافة افراد الاسرة قبل طلب اي دعم [MA-SOCIAL#p1:L139-L139].\nالخطوة الثالثة معالجة تلقائية بالنظام لا يقدم فيها الفرد طلبا يدويا.\n\n---\n\n## 2. التمييز بين انواع الاعانات داخل ASD\n\nيشمل ASD ثلاثة انواع متمايزة [MA-SOCIAL#p1:L77-L87]:\n\n### 2-ا. الاعانة الخاصة\n- المستهدف: الاطفال اليتامى او المهملون المقيمون في مؤسسات الرعاية الاجتماعية [MA-SOCIAL#p1:L80-L81].\n- الية الصرف: تدفع في حساب باسم الطفل مباشرة لا للاسرة.\n- الهدف بعيد الامد: تمكينهم من الاستفادة وتعزيز فرص ادماجهم اقتصاديا واجتماعيا حال بلوغهم سن الرشد [MA-ASD-INCREASE#p1:L91-L92].\n- التباس في المصدر: الصفحة العامة تسمي هذا النوع الاعانة الخاصة لكن خبر الزيادة يتحدث عن هذه الفئة دون ذكر مبلغ صريح لها. لا يمكن حسم المبلغ من الوثائق المتاحة.\n\n### 2-ب. الاعانة الاجرائية\n- المستهدف: الاسر او الافراد في وضعية هشاشة سواء لديهم اولاد او بدون [MA-SOCIAL#p1:L83-L84].\n- المبلغ حسب الصفحة العامة: ثابت 500 درهم شهريا [MA-SOCIAL#p1:L84-L84].\n- العلاقة بخبر الزيادة: خبر الزيادة يذكر حدا ادنى للدعم لكل اسرة لا يقل عن 500 درهم للاسر بدون اطفال او لها طفل واحد [MA-ASD-INCREASE#p1:L90-L90]. الصياغة ملتبسة: هل الحد الادنى 500 درهم هو الاعانة الاجرائية ذاتها ام الحد الاجمالي للاسرة بعد الزيادة؟ الوثيقتان لا تتطابقان في التسمية.\n\n### 2-ج. اعانات الحماية من مخاطر الطفولة\n- المستهدف: الاسر الحاضنة للاطفال [MA-SOCIAL#p1:L85-L87].\n- تشمل: منحة شهرية + دعم تكميلي حسب وضعية الطفل + منحة الولادة + منحة الدخول المدرسي.\n- المبالغ المعلنة في خبر الزيادة (مبالغ ما بعد الزيادة الاولى، ليست المبالغ الاصلية):\n  - طفل متمدرس او دون سن السادسة، من الاطفال الثلاثة الاوائل: 250 درهم شهريا [MA-ASD-INCREASE#p1:L88-L88]\n  - طفل غير متمدرس: 175 درهم شهريا [MA-ASD-INCREASE#p1:L88-L88]\n  - طفل يتيم من جهة الاب (دون ست سنوات ويتابع دراسته)، من الثلاثة الاوائل: 375 درهم شهريا [MA-ASD-INCREASE#p1:L89-L90]\n\n---\n\n## 3. التمييز بين ASD والتامين الصحي ودعم السكن\n\nالصفحة العامة تعدد خمسة برامج ضمن منظومة الدعم [MA-SOCIAL#p1:L76-L110]:\n\n- ASD (الدعم الاجتماعي المباشر): نقدي شهري للاسر الهشة — ثلاثة انواع اعانات — anss.gov.ma\n- دعم ضحايا الكوارث: مساعدات عاجلة وتعويضات — لم يحدد مبلغ [MA-SOCIAL#p1:L89-L91]\n- دعم الاشخاص في وضعية اعاقة: 4 محاور: اجهزة، تمدرس، تشغيل، مراكز — منذ 2015 [MA-SOCIAL#p1:L92-L94]\n- التامين الاجباري عن المرض AMO تضامن: تغطية صحية مجانية لغير القادرين — خدمة لا نقد [MA-SOCIAL#p1:L103-L105]\n- الدعم المباشر للسكن: منحة حتى 100 الف درهم لاقتناء سكن رئيسي لا يتجاوز 700 الف درهم [MA-SOCIAL#p1:L108-L109]\n\nالفوارق الجوهرية:\n- ASD: دعم نقدي شهري دوري مشروط بالهشاشة الاجتماعية وتقييم RSU.\n- AMO: خدمة صحية غير نقدية، الهدف الوصول المجاني للرعاية.\n- دعم السكن: منحة مرة واحدة بحد اقصى 100 الف درهم، مشروطة بسقف سعري للمسكن.\n\n---\n\n## 4. الدعم المباشر للارامل: برنامج قائم مع ASD\n\nالصفحة العامة تذكر الدعم المباشر للارامل في وضعية هشاشة كبرنامج اطلق بداية 2015، يهدف لمساعدة الارامل بدون دخل قار، ويندمج حاليا مع السجل الاجتماعي الموحد وفق القانون 72.18 [MA-SOCIAL#p1:L98-L100].\n\nالتباس هام: الوثيقة لا تقول صراحة هل برنامج الارامل القديم اصبح جزءا من ASD ام يعمل بصورة موازية بعد الاندماج مع RSU.\n\nخبر يناير 2026 يذكر 390 الف ارملة مستفيدة من ASD [MA-ASD-WIDOWS#p1:L85-L86]، مما يؤكد وجود الارامل ضمن المنظومة الحالية دون تحديد مبلغهن الفردي.\n\n---\n\n## 5. تحليل زمن كل خبر\n\n### MA-SOCIAL (صفحة البرامج العامة)\n- تاريخ الحفظ: 7 نونبر 2026. لا تاريخ نشر مثبت.\n- ما تثبته: هيكل المنظومة، البرامج الخمسة، خطوات الاستفادة الاربع، مبلغ 500 درهم للاعانة الاجرائية.\n- ما لا تثبته: لا يعرف ان كانت محدثة لتعكس زيادة نونبر 2025.\n\n### MA-ASD-INCREASE (خبر الزيادة)\n- تاريخ الخبر (النشر): 26 نونبر 2025 [MA-ASD-INCREASE#p1:L84-L84]\n- الاعلان: الثلاثاء 25 نونبر 2025 بمجلس المستشارين [MA-ASD-INCREASE#p1:L85-L86]\n- مصدر الاعلان: رئيس الحكومة عزيز اخنوش في جلسة اسئلة شفوية برلمانية.\n- الشهر المعلن للبدء: نهاية نونبر 2025 [MA-ASD-INCREASE#p1:L86-L86]\n- ما يثبته: المبالغ المعلنة للزيادة الاولى (250، 175، 375 درهم) وحد ادنى 500 درهم للاسرة؛ ورقم اجمالي: ازيد من 4 ملايين اسرة واكثر من 12 مليون مستفيد [MA-ASD-INCREASE#p1:L95-L96].\n- ما لا يثبته: هل نفذت الزيادة فعليا في الموعد؟ لا يوجد في المجموعة مرسوم. المبالغ ما بعد الزيادة لا قبلها.\n\n### MA-ASD-WIDOWS (خبر الارامل)\n- تاريخ الخبر (النشر): 16 يناير 2026 [MA-ASD-WIDOWS#p1:L83-L84]\n- التصريح: الخميس 15 يناير 2026 [MA-ASD-WIDOWS#p1:L85-L85]\n- مصدر التصريح: وزير بايتاس في لقاء صحفي عقب مجلس الحكومة.\n- الرقم المعلن: 390 الف ارملة ضمن ASD [MA-ASD-WIDOWS#p1:L85-L86]\n- رقم اضافي: 3.9 مليون اسرة، وغلاف مالي 41.5 مليار درهم لسنة 2026 [MA-ASD-WIDOWS#p1:L87-L88]\n- ما يثبته: عدد الارامل المستفيدات في تاريخ التصريح؛ وجودهن ضمن ASD كاسر مستقلة.\n- ما لا يثبته: المبلغ الفردي للارملة غائب كليا. الرقم 390 الف اني في يناير 2026 قد يتغير.\n\n---\n\n## 6. موازنة المصادر الثلاثة\n\n| المحور | MA-SOCIAL | MA-ASD-INCREASE | MA-ASD-WIDOWS |\n|--------|-----------|-----------------|---------------|\n| نوع الوثيقة | صفحة هيكلية | خبر اعلان | خبر تصريح |\n| توقيت التوثيق | حفظ 7 ن. 2026، نشر غير محدد | خبر 26 ن. 2025 | خبر 16 ي. 2026 |\n| مبالغ ASD | 500 درهم اعانة اجرائية | 250 / 175 / 375 / حد ادنى 500 | لا مبالغ فردية |\n| رقم الاسر | لا رقم | +4 مليون (25 ن. 2025) | 3.9 مليون (15 ي. 2026) |\n| الارامل | برنامج 2015 مندمج مع RSU | لم تذكر | 390 الف ضمن ASD |\n| التحقق الحالي | غير مؤكد ان محدث | معلن غير مؤكد التنفيذ | رقم اني يناير 2026 |\n\nتناقض في رقم الاسر: خبر نونبر 2025 يذكر ازيد من 4 ملايين [MA-ASD-INCREASE#p1:L95-L95]، بينما خبر يناير 2026 يذكر 3.9 مليون [MA-ASD-WIDOWS#p1:L87-L87]. الفارق قد يعكس اختلاف توقيت او معايير العد او دقة التقريب؛ الوثيقتان لا تفسران هذا التفاوت.\n\n---\n\n## 7. الصياغات الملتبسة في الوثائق\n\n1. شرط 250 درهم: الخبر يقول الاطفال الثلاثة الاوائل المتمدرسين الاوائل **او** دون سن السادسة [MA-ASD-INCREASE#p1:L88-L88]. لا يوضح حال الطفل الذي بلغ السادسة وليس متمدرسا بعد: هل ياخذ 175 ام 250؟\n\n2. شرط اليتيم 375 درهم: يتيم الاب الذي تقل اعماره عن ست سنوات وما زالوا يتابعون دراستهم [MA-ASD-INCREASE#p1:L89-L90]. هل الشرطان (العمر + التمدرس) لازمان معا ام يكفي احدهما؟ الصياغة تحتمل التفسيرين.\n\n3. الحد الادنى 500 مقابل الاعانة الاجرائية 500: المصدران يذكران الرقم نفسه لكن في سياقين مختلفين دون ربط صريح. هل هما شيء واحد؟ لا تجيب الوثائق.\n\n4. اندماج برنامج الارامل 2015 مع RSU: الصياغة يندمج حاليا [MA-SOCIAL#p1:L99-L100] تتيح تفسيرين: ا) البرنامج انتهى كيانا مستقلا وصارت الارامل يقيمن عبر RSU-ASD. ب) البرنامج لا يزال قائما لكنه يستخدم RSU للاستهداف. لا حسم.\n\n---\n\n## 8. اسئلة الاستكمال (ما يحتاج بيانات اضافية)\n\n1. ما المبالغ الاصلية قبل زيادة نونبر 2025؟ (غير مذكورة في اي من الوثائق)\n2. هل صدر مرسوم تنفيذي يثبت سريان الزيادة من نهاية نونبر 2025؟\n3. هل تتلقى الارملة بدون اطفال الحد الادنى 500 درهم فقط ام مبلغا مختلفا؟\n4. ما المبلغ المدفوع للاطفال اليتامى في مؤسسات الرعاية (الاعانة الخاصة) بعد الزيادة؟\n5. هل يشترط لليتيم (375 درهم) ان يكون دون الست سنوات وان يكون متمدرسا في آن واحد؟\n6. ما الفرق العملي بين برنامج الارامل 2015 وشريحة الارامل ضمن ASD الحالي؟\n7. هل الغلاف المالي 41.5 مليار درهم يخص ASD وحده ام تعميم الحماية الاجتماعية الشامل؟\n8. ما تاثير عدد الاطفال على الاجمالي الشهري للاسرة؟ (لا حسبة في هذا الدليل لغياب بيانات اسرة)\n\n---\n\n## 9. مصادر الوثائق\n\n- MA-SOCIAL: الدعم الاجتماعي (برامج عامة) — https://www.maroc.ma/ar\n- MA-ASD-INCREASE: الزيادة الاولى في مبالغ الدعم الاجتماعي المباشر — maroc.ma/ar/الاخبار\n- MA-ASD-WIDOWS: استفادة 390 الف ارملة من برنامج الدعم الاجتماعي المباشر — maroc.ma/ar/الاخبار\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_baCJV3gI42syXRHPBLKRNn",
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
        "inputTokens": 98,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 60838,
    "cacheReadInputTokens": 60838,
    "cacheWriteInputTokenCount": 98,
    "cacheWriteInputTokens": 98,
    "inputTokens": 1,
    "outputTokens": 6735,
    "serverToolUsage": {},
    "totalTokens": 67672
  },
  "metrics": {
    "latencyMs": 66813
  }
}
```

### Model text, verbatim

المراجعة 0. سأحاول مرة أخرى بتبسيط المحتوى.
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
        "text": "المراجعة 0. سأحاول مرة أخرى بتبسيط المحتوى."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "asd-morocco-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"_metadata\": {\n    \"sources\": [\"MA-ASD-INCREASE\", \"MA-ASD-WIDOWS\", \"MA-SOCIAL\"],\n    \"captured_at_utc\": \"2026-11-07\",\n    \"note\": \"القيم العددية مستخرجة من اعلانات في الوثائق. مبالغ خبر الزيادة معلنة في مجلس المستشارين 25 نونبر 2025 ولا يوجد نص تنفيذي في المجموعة يؤكد التطبيق.\"\n  },\n  \"increase_news_date\": \"2025-11-26\",\n  \"announced_start_month\": \"2025-11\",\n  \"school_or_under6_first3_mad\": 250,\n  \"non_school_child_mad\": 175,\n  \"father_orphan_first3_mad\": 375,\n  \"minimum_household_mad\": 500,\n  \"reported_widows\": 390000,\n  \"widows_news_date\": \"2026-01-16\",\n  \"individual_entitlement\": null,\n  \"current_rate_verified\": null,\n  \"_field_conditions\": {\n    \"increase_news_date\": \"تاريخ نشر خبر الاعلان 26 نونبر 2025. المصدر MA-ASD-INCREASE السطر 84.\",\n    \"announced_start_month\": \"الشهر المعلن لبدء التطبيق نهاية نونبر 2025 MA-ASD-INCREASE السطر 86. اعلان لا تاكيد تنفيذ.\",\n    \"school_or_under6_first3_mad\": \"250 درهم شهريا عن كل طفل من الثلاثة الاوائل المتمدرسين او دون السادسة. MA-ASD-INCREASE السطر 88. شرط التاهل ملتبس: هل يكفي احد الشرطين ام كلاهما؟ الخبر استخدم او.\",\n    \"non_school_child_mad\": \"175 درهم شهريا عن كل طفل غير متمدرس. MA-ASD-INCREASE السطر 88. لا حد اقصى لعدد الاطفال المذكور في الوثيقة.\",\n    \"father_orphan_first3_mad\": \"375 درهم شهريا عن كل يتيم من جهة الاب من الثلاثة الاوائل. MA-ASD-INCREASE السطر 89-90. التباس: هل شرطا دون الست سنوات ومتابعة الدراسة لازمان معا؟\",\n    \"minimum_household_mad\": \"الحد الادنى لاي اسرة مهما كانت تركيبتها. MA-ASD-INCREASE السطر 90. لا تجيب الوثائق ان كان هو الاعانة الاجرائية ذاتها 500 درهم في MA-SOCIAL السطر 84.\",\n    \"reported_widows\": \"عدد الارامل المستفيدات كما صرح وزير بايتاس 15 يناير 2026. MA-ASD-WIDOWS السطر 85-86. رقم اني لتاريخ التصريح.\",\n    \"widows_news_date\": \"تاريخ نشر خبر تصريح بايتاس 16 يناير 2026. MA-ASD-WIDOWS السطر 83-84.\",\n    \"individual_entitlement\": \"null: لا تحدد الوثائق مبلغا فرديا خاصا بالارملة. خبر الارامل لا يذكر اي مبلغ.\",\n    \"current_rate_verified\": \"null: الزيادة اعلنت نونبر 2025 لكن لا يوجد في المجموعة نص تاكيد تنفيذ او مرسوم.\"\n  }\n}\n"
              },
              {
                "name": "guide.md",
                "content": "# دليل ارشادي مقارن: الدعم الاجتماعي المباشر بالمغرب (ASD)\n\n> **تنبيه منهجي**: هذا الدليل مبني على ثلاث وثائق محفوظة من بوابة maroc.ma بتاريخ حفظ 7 نونبر 2026. تاريخ الحفظ لا يساوي تاريخ السريان. لا يوجد لاي من الوثائق تاريخ نشر مثبت آليا. المبالغ الواردة في خبر الزيادة هي مبالغ معلنة في جلسة برلمانية مؤرخة وليست مؤكدة بنص تشريعي في هذه المجموعة.\n\n---\n\n## 1. ما تفعله الاسرة قبل طلب الاستفادة\n\nحددت صفحة البرامج العامة (MA-SOCIAL) ان الاستفادة من اغلب برامج الدعم تمر بـ 4 مراحل اساسية متسلسلة [MA-SOCIAL#p1:L111-L128]:\n\n1. التسجيل في RNP (السجل الوطني للسكان): للحصول على المعرف الرقمي المدني والاجتماعي — rnp.ma\n2. التسجيل في RSU (السجل الاجتماعي الموحد): لتسجيل الاسرة واحتساب المؤشر الاجتماعي — rsu.ma\n3. تقييم الاستحقاق: معالجة تلقائية بناء على عتبة المؤشر المحددة\n4. الاستفادة: تلقي الدعم او تفعيل الخدمة للمستحقين\n\nالخطوة الاولى (RNP) الزامية لكافة افراد الاسرة قبل طلب اي دعم [MA-SOCIAL#p1:L139-L139].\nالخطوة الثالثة معالجة تلقائية بالنظام لا يقدم فيها الفرد طلبا يدويا.\n\n---\n\n## 2. التمييز بين انواع الاعانات داخل ASD\n\nيشمل ASD ثلاثة انواع متمايزة [MA-SOCIAL#p1:L77-L87]:\n\n### 2-ا. الاعانة الخاصة\n- المستهدف: الاطفال اليتامى او المهملون المقيمون في مؤسسات الرعاية الاجتماعية [MA-SOCIAL#p1:L80-L81].\n- الية الصرف: تدفع في حساب باسم الطفل مباشرة لا للاسرة.\n- الهدف بعيد الامد: تمكينهم من الاستفادة وتعزيز فرص ادماجهم اقتصاديا واجتماعيا حال بلوغهم سن الرشد [MA-ASD-INCREASE#p1:L91-L92].\n- التباس في المصدر: الصفحة العامة تسمي هذا النوع الاعانة الخاصة لكن خبر الزيادة يتحدث عن هذه الفئة دون ذكر مبلغ صريح لها. لا يمكن حسم المبلغ من الوثائق المتاحة.\n\n### 2-ب. الاعانة الاجرائية\n- المستهدف: الاسر او الافراد في وضعية هشاشة سواء لديهم اولاد او بدون [MA-SOCIAL#p1:L83-L84].\n- المبلغ حسب الصفحة العامة: ثابت 500 درهم شهريا [MA-SOCIAL#p1:L84-L84].\n- العلاقة بخبر الزيادة: خبر الزيادة يذكر حدا ادنى للدعم لكل اسرة لا يقل عن 500 درهم للاسر بدون اطفال او لها طفل واحد [MA-ASD-INCREASE#p1:L90-L90]. الصياغة ملتبسة: هل الحد الادنى 500 درهم هو الاعانة الاجرائية ذاتها ام الحد الاجمالي للاسرة بعد الزيادة؟ الوثيقتان لا تتطابقان في التسمية.\n\n### 2-ج. اعانات الحماية من مخاطر الطفولة\n- المستهدف: الاسر الحاضنة للاطفال [MA-SOCIAL#p1:L85-L87].\n- تشمل: منحة شهرية + دعم تكميلي حسب وضعية الطفل + منحة الولادة + منحة الدخول المدرسي.\n- المبالغ المعلنة في خبر الزيادة (مبالغ ما بعد الزيادة الاولى، ليست المبالغ الاصلية):\n  - طفل متمدرس او دون سن السادسة، من الاطفال الثلاثة الاوائل: 250 درهم شهريا [MA-ASD-INCREASE#p1:L88-L88]\n  - طفل غير متمدرس: 175 درهم شهريا [MA-ASD-INCREASE#p1:L88-L88]\n  - طفل يتيم من جهة الاب (دون ست سنوات ويتابع دراسته)، من الثلاثة الاوائل: 375 درهم شهريا [MA-ASD-INCREASE#p1:L89-L90]\n\n---\n\n## 3. التمييز بين ASD والتامين الصحي ودعم السكن\n\nالصفحة العامة تعدد خمسة برامج ضمن منظومة الدعم [MA-SOCIAL#p1:L76-L110]:\n\n- ASD (الدعم الاجتماعي المباشر): نقدي شهري للاسر الهشة — ثلاثة انواع اعانات — anss.gov.ma\n- دعم ضحايا الكوارث: مساعدات عاجلة وتعويضات — لم يحدد مبلغ [MA-SOCIAL#p1:L89-L91]\n- دعم الاشخاص في وضعية اعاقة: 4 محاور: اجهزة، تمدرس، تشغيل، مراكز — منذ 2015 [MA-SOCIAL#p1:L92-L94]\n- التامين الاجباري عن المرض AMO تضامن: تغطية صحية مجانية لغير القادرين — خدمة لا نقد [MA-SOCIAL#p1:L103-L105]\n- الدعم المباشر للسكن: منحة حتى 100 الف درهم لاقتناء سكن رئيسي لا يتجاوز 700 الف درهم [MA-SOCIAL#p1:L108-L109]\n\nالفوارق الجوهرية:\n- ASD: دعم نقدي شهري دوري مشروط بالهشاشة الاجتماعية وتقييم RSU.\n- AMO: خدمة صحية غير نقدية، الهدف الوصول المجاني للرعاية.\n- دعم السكن: منحة مرة واحدة بحد اقصى 100 الف درهم، مشروطة بسقف سعري للمسكن.\n\n---\n\n## 4. الدعم المباشر للارامل: برنامج قائم مع ASD\n\nالصفحة العامة تذكر الدعم المباشر للارامل في وضعية هشاشة كبرنامج اطلق بداية 2015، يهدف لمساعدة الارامل بدون دخل قار، ويندمج حاليا مع السجل الاجتماعي الموحد وفق القانون 72.18 [MA-SOCIAL#p1:L98-L100].\n\nالتباس هام: الوثيقة لا تقول صراحة هل برنامج الارامل القديم اصبح جزءا من ASD ام يعمل بصورة موازية بعد الاندماج مع RSU.\n\nخبر يناير 2026 يذكر 390 الف ارملة مستفيدة من ASD [MA-ASD-WIDOWS#p1:L85-L86]، مما يؤكد وجود الارامل ضمن المنظومة الحالية دون تحديد مبلغهن الفردي.\n\n---\n\n## 5. تحليل زمن كل خبر\n\n### MA-SOCIAL (صفحة البرامج العامة)\n- تاريخ الحفظ: 7 نونبر 2026. لا تاريخ نشر مثبت.\n- ما تثبته: هيكل المنظومة، البرامج الخمسة، خطوات الاستفادة الاربع، مبلغ 500 درهم للاعانة الاجرائية.\n- ما لا تثبته: لا يعرف ان كانت محدثة لتعكس زيادة نونبر 2025.\n\n### MA-ASD-INCREASE (خبر الزيادة)\n- تاريخ الخبر (النشر): 26 نونبر 2025 [MA-ASD-INCREASE#p1:L84-L84]\n- الاعلان: الثلاثاء 25 نونبر 2025 بمجلس المستشارين [MA-ASD-INCREASE#p1:L85-L86]\n- مصدر الاعلان: رئيس الحكومة عزيز اخنوش في جلسة اسئلة شفوية برلمانية.\n- الشهر المعلن للبدء: نهاية نونبر 2025 [MA-ASD-INCREASE#p1:L86-L86]\n- ما يثبته: المبالغ المعلنة للزيادة الاولى (250، 175، 375 درهم) وحد ادنى 500 درهم للاسرة؛ ورقم اجمالي: ازيد من 4 ملايين اسرة واكثر من 12 مليون مستفيد [MA-ASD-INCREASE#p1:L95-L96].\n- ما لا يثبته: هل نفذت الزيادة فعليا في الموعد؟ لا يوجد في المجموعة مرسوم. المبالغ ما بعد الزيادة لا قبلها.\n\n### MA-ASD-WIDOWS (خبر الارامل)\n- تاريخ الخبر (النشر): 16 يناير 2026 [MA-ASD-WIDOWS#p1:L83-L84]\n- التصريح: الخميس 15 يناير 2026 [MA-ASD-WIDOWS#p1:L85-L85]\n- مصدر التصريح: وزير بايتاس في لقاء صحفي عقب مجلس الحكومة.\n- الرقم المعلن: 390 الف ارملة ضمن ASD [MA-ASD-WIDOWS#p1:L85-L86]\n- رقم اضافي: 3.9 مليون اسرة، وغلاف مالي 41.5 مليار درهم لسنة 2026 [MA-ASD-WIDOWS#p1:L87-L88]\n- ما يثبته: عدد الارامل المستفيدات في تاريخ التصريح؛ وجودهن ضمن ASD كاسر مستقلة.\n- ما لا يثبته: المبلغ الفردي للارملة غائب كليا. الرقم 390 الف اني في يناير 2026 قد يتغير.\n\n---\n\n## 6. موازنة المصادر الثلاثة\n\n| المحور | MA-SOCIAL | MA-ASD-INCREASE | MA-ASD-WIDOWS |\n|--------|-----------|-----------------|---------------|\n| نوع الوثيقة | صفحة هيكلية | خبر اعلان | خبر تصريح |\n| توقيت التوثيق | حفظ 7 ن. 2026، نشر غير محدد | خبر 26 ن. 2025 | خبر 16 ي. 2026 |\n| مبالغ ASD | 500 درهم اعانة اجرائية | 250 / 175 / 375 / حد ادنى 500 | لا مبالغ فردية |\n| رقم الاسر | لا رقم | +4 مليون (25 ن. 2025) | 3.9 مليون (15 ي. 2026) |\n| الارامل | برنامج 2015 مندمج مع RSU | لم تذكر | 390 الف ضمن ASD |\n| التحقق الحالي | غير مؤكد ان محدث | معلن غير مؤكد التنفيذ | رقم اني يناير 2026 |\n\nتناقض في رقم الاسر: خبر نونبر 2025 يذكر ازيد من 4 ملايين [MA-ASD-INCREASE#p1:L95-L95]، بينما خبر يناير 2026 يذكر 3.9 مليون [MA-ASD-WIDOWS#p1:L87-L87]. الفارق قد يعكس اختلاف توقيت او معايير العد او دقة التقريب؛ الوثيقتان لا تفسران هذا التفاوت.\n\n---\n\n## 7. الصياغات الملتبسة في الوثائق\n\n1. شرط 250 درهم: الخبر يقول الاطفال الثلاثة الاوائل المتمدرسين الاوائل **او** دون سن السادسة [MA-ASD-INCREASE#p1:L88-L88]. لا يوضح حال الطفل الذي بلغ السادسة وليس متمدرسا بعد: هل ياخذ 175 ام 250؟\n\n2. شرط اليتيم 375 درهم: يتيم الاب الذي تقل اعماره عن ست سنوات وما زالوا يتابعون دراستهم [MA-ASD-INCREASE#p1:L89-L90]. هل الشرطان (العمر + التمدرس) لازمان معا ام يكفي احدهما؟ الصياغة تحتمل التفسيرين.\n\n3. الحد الادنى 500 مقابل الاعانة الاجرائية 500: المصدران يذكران الرقم نفسه لكن في سياقين مختلفين دون ربط صريح. هل هما شيء واحد؟ لا تجيب الوثائق.\n\n4. اندماج برنامج الارامل 2015 مع RSU: الصياغة يندمج حاليا [MA-SOCIAL#p1:L99-L100] تتيح تفسيرين: ا) البرنامج انتهى كيانا مستقلا وصارت الارامل يقيمن عبر RSU-ASD. ب) البرنامج لا يزال قائما لكنه يستخدم RSU للاستهداف. لا حسم.\n\n---\n\n## 8. اسئلة الاستكمال (ما يحتاج بيانات اضافية)\n\n1. ما المبالغ الاصلية قبل زيادة نونبر 2025؟ (غير مذكورة في اي من الوثائق)\n2. هل صدر مرسوم تنفيذي يثبت سريان الزيادة من نهاية نونبر 2025؟\n3. هل تتلقى الارملة بدون اطفال الحد الادنى 500 درهم فقط ام مبلغا مختلفا؟\n4. ما المبلغ المدفوع للاطفال اليتامى في مؤسسات الرعاية (الاعانة الخاصة) بعد الزيادة؟\n5. هل يشترط لليتيم (375 درهم) ان يكون دون الست سنوات وان يكون متمدرسا في آن واحد؟\n6. ما الفرق العملي بين برنامج الارامل 2015 وشريحة الارامل ضمن ASD الحالي؟\n7. هل الغلاف المالي 41.5 مليار درهم يخص ASD وحده ام تعميم الحماية الاجتماعية الشامل؟\n8. ما تاثير عدد الاطفال على الاجمالي الشهري للاسرة؟ (لا حسبة في هذا الدليل لغياب بيانات اسرة)\n\n---\n\n## 9. مصادر الوثائق\n\n- MA-SOCIAL: الدعم الاجتماعي (برامج عامة) — https://www.maroc.ma/ar\n- MA-ASD-INCREASE: الزيادة الاولى في مبالغ الدعم الاجتماعي المباشر — maroc.ma/ar/الاخبار\n- MA-ASD-WIDOWS: استفادة 390 الف ارملة من برنامج الدعم الاجتماعي المباشر — maroc.ma/ar/الاخبار\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_baCJV3gI42syXRHPBLKRNn",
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
          "toolUseId": "tooluse_baCJV3gI42syXRHPBLKRNn",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/guide.md",
                    "sha256": "f08b15c8572da02819b20bbc16af495281110dec01572d66d945d1c46ac8214a",
                    "bytes": 12854
                  },
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "f9138d1c479f36286ca1a24d1f51186ad58c5382cb0708ce3fc6af256c45bd85",
                    "bytes": 2811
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
  "number": 10,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 86632,
    "output_tokens": 3880,
    "total_tokens": 90512,
    "provider_total_tokens": 90512,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 60936,
    "cache_write_input_tokens": 25695
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 41.951255748999756
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تأكّد الحفظ. إليك الجواب الإرشادي المقارن الكامل:\n\n---\n\n## الجواب الإرشادي المقارن: الدعم الاجتماعي المباشر بالمغرب\n\n### ✅ الملفات المحفوظة\n- `bundle/revision-1/guide.md`\n- `bundle/revision-1/result.json`\n\n---\n\n## 1. ماذا تفعل الأسرة قبل طلب الاستفادة؟\n\nحددت صفحة البرامج العامة [MA-SOCIAL#p1:L111-L128] أربع مراحل متسلسلة إلزامية:\n\n| المرحلة | الإجراء | الجهة |\n|---------|---------|-------|\n| 1 | التسجيل في **RNP** للحصول على المعرف الرقمي المدني والاجتماعي | rnp.ma |\n| 2 | التسجيل في **RSU** لتسجيل الأسرة واحتساب المؤشر الاجتماعي | rsu.ma |\n| 3 | **تقييم الاستحقاق**: معالجة تلقائية بناءً على عتبة المؤشر | آلي |\n| 4 | **الاستفادة**: تلقي الدعم أو تفعيل الخدمة | — |\n\n**نقطة جوهرية**: التسجيل في RNP خطوة «إلزامية لكافة أفراد الأسرة» [MA-SOCIAL#p1:L139-L139]، والمرحلة 3 معالجة تلقائية لا يتقدم فيها الفرد بطلب يدوي.\n\n---\n\n## 2. التمييز بين أنواع إعانات ASD\n\nASD ليس إعانة واحدة بل **ثلاثة أنواع** [MA-SOCIAL#p1:L77-L87]:\n\n### أ. الإعانة الخاصة\n- **المستهدَف**: الأطفال **اليتامى أو المهملون في مؤسسات الرعاية الاجتماعية** [MA-SOCIAL#p1:L80-L81].\n- **الصرف**: في حساب باسم الطفل مباشرةً، لا لأسرة.\n- الهدف: إدماجهم اقتصادياً واجتماعياً عند بلوغهم [MA-ASD-INCREASE#p1:L91-L92].\n- ⚠️ **التباس**: لا يوجد مبلغ صريح لهذه الفئة في خبر الزيادة. المبلغ غير قابل للحسم من الوثائق المتاحة.\n\n### ب. الإعانة الإجرائية\n- **المستهدَف**: الأسر أو الأفراد في وضعية هشاشة، **سواء لديهم أولاد أو بدون** [MA-SOCIAL#p1:L83-L84].\n- **المبلغ حسب الصفحة العامة**: ثابت **500 درهم شهرياً** [MA-SOCIAL#p1:L84-L84].\n- ⚠️ **التباس**: خبر الزيادة يذكر «حداً أدنى 500 درهم لأي أسرة مهما كانت تركيبتها» [MA-ASD-INCREASE#p1:L90-L90]، لكنه لا يربطه صراحةً بالإعانة الإجرائية. هل الحد الأدنى هو الإعانة الإجرائية ذاتها، أم هو الحد الإجمالي للأسرة بعد الزيادة؟ **الوثيقتان لا تتطابقان في التسمية**.\n\n### ج. إعانات الحماية من مخاطر الطفولة\n- **المستهدَف**: الأسر الحاضنة للأطفال [MA-SOCIAL#p1:L85-L87].\n- **تشمل**: منحة شهرية + دعم تكميلي + منحة ولادة + منحة دخول مدرسي.\n- **المبالغ المعلنة في خبر الزيادة** (ما بعد الزيادة الأولى، لا قبلها):\n  - طفل متمدرس أو دون 6 سنوات (من الثلاثة الأوائل): **250 درهم** [MA-ASD-INCREASE#p1:L88-L88]\n  - طفل غير متمدرس: **175 درهم** [MA-ASD-INCREASE#p1:L88-L88]\n  - طفل يتيم من جهة الأب (من الثلاثة الأوائل): **375 درهم** [MA-ASD-INCREASE#p1:L89-L90]\n\n---\n\n## 3. التمييز بين ASD والتأمين الصحي ودعم السكن\n\nتعدّد الصفحة العامة خمسة برامج [MA-SOCIAL#p1:L76-L110]:\n\n| البرنامج | الطبيعة | القيمة |\n|----------|---------|--------|\n| **ASD** | نقد شهري دوري | 3 أنواع إعانات |\n| دعم الكوارث | مساعدات عاجلة وتعويضات | لم يُحدد [MA-SOCIAL#p1:L89-L91] |\n| دعم ذوي الإعاقة | 4 محاور (أجهزة، تمدرس...) منذ 2015 | لم يُحدد [MA-SOCIAL#p1:L92-L94] |\n| **AMO تضامن** | تغطية صحية مجانية | خدمة، لا نقد [MA-SOCIAL#p1:L103-L105] |\n| **دعم السكن** | منحة مرة واحدة لشراء مسكن ≤ 700 ألف درهم | تصل إلى **100 ألف درهم** [MA-SOCIAL#p1:L108-L109] |\n\nالفارق الجوهري: ASD نقد دوري ← AMO خدمة صحية ← دعم السكن منحة لمرة واحدة.\n\n---\n\n## 4. موازنة الخبرين مع الصفحة العامة\n\n| المحور | MA-SOCIAL | MA-ASD-INCREASE | MA-ASD-WIDOWS |\n|--------|-----------|-----------------|---------------|\n| نوع الوثيقة | صفحة هيكلية | خبر إعلان | خبر تصريح |\n| التأريخ | حفظ 7 ن. 2026 | خبر 26 ن. 2025 | خبر 16 ي. 2026 |\n| مبالغ ASD | 500 إجرائية | 250/175/375/حد أدنى 500 | لا مبالغ فردية |\n| رقم الأسر | لا رقم | +4 مليون (25 ن. 2025) [MA-ASD-INCREASE#p1:L95-L95] | 3.9 مليون (15 ي. 2026) [MA-ASD-WIDOWS#p1:L87-L87] |\n| الأرامل | برنامج 2015 مندمج مع RSU | لم تُذكر | 390 ألف ضمن ASD |\n\n⚠️ **تناقض في رقم الأسر**: نونبر 2025 يذكر «أزيد من 4 ملايين» وفي يناير 2026 «3.9 مليون»؛ الوثيقتان لا تفسران الفارق.\n\n---\n\n## 5. زمن كل خبر: ما يُثبت وما لا يُثبت\n\n### خبر الزيادة (MA-ASD-INCREASE)\n- تاريخ النشر: **26 نونبر 2025** [MA-ASD-INCREASE#p1:L84-L84]؛ الإعلان البرلماني: 25 نونبر 2025 [MA-ASD-INCREASE#p1:L85-L86].\n- الشهر المُعلن للبدء: «نهاية نونبر الجاري» أي **نونبر 2025** [MA-ASD-INCREASE#p1:L86-L86].\n- **يُثبت**: المبالغ المُعلنة والحد الأدنى والأرقام الإجمالية.\n- **لا يُثبت**: هل نُفّذت الزيادة فعلياً؟ لا مرسوم تنفيذي في المجموعة. المبالغ ما بعد الزيادة لا ما قبلها.\n\n### خبر الأرامل (MA-ASD-WIDOWS)\n- تاريخ النشر: **16 يناير 2026** [MA-ASD-WIDOWS#p1:L83-L84]؛ التصريح: 15 يناير 2026 [MA-ASD-WIDOWS#p1:L85-L85].\n- **يُثبت**: 390 ألف أرملة ضمن ASD بتاريخ التصريح؛ وجودهن كأسر مستقلة.\n- **لا يُثبت**: المبلغ الفردي لكل أرملة (غائب كلياً من الخبر). الرقم آني قد يتغير.\n\n---\n\n## 6. الصياغات الملتبسة (تُبيَّن ولا تُصلح)\n\n1. **شرط 250 درهم**: استُخدم «أو» بين التمدرس ودون السادسة [MA-ASD-INCREASE#p1:L88-L88]؛ حال الطفل الذي بلغ السادسة وليس متمدرساً بعد غير محسوم: 175 أم 250؟\n\n2. **شرط 375 درهم لليتيم**: الخبر يذكر «دون 6 سنوات» و«يتابعون دراستهم» [MA-ASD-INCREASE#p1:L89-L90]، والصياغة تحتمل أن الشرطين لازمان معاً أو يكفي أحدهما. **لم يُحسم**.\n\n3. **500 درهم المشترك**: الصفحة العامة تسميه إعانة إجرائية [MA-SOCIAL#p1:L84-L84]، وخبر الزيادة يسميه حداً أدنى للأسرة [MA-ASD-INCREASE#p1:L90-L90]؛ هل هما شيء واحد؟ لا جواب صريح.\n\n4. **اندماج برنامج الأرامل 2015**: «يندمج حالياً مع السجل الاجتماعي الموحد» [MA-SOCIAL#p1:L99-L100] تتيح تفسيرين: إما أنه أصبح جزءاً من ASD، أو لا يزال قائماً مستقلاً لكن يستخدم RSU للاستهداف. **لا حسم**.\n\n---\n\n## result.json — قراءة الحقول\n\n```json\n{\n  \"increase_news_date\": \"2025-11-26\",        // تاريخ نشر الخبر [MA-ASD-INCREASE#p1:L84]\n  \"announced_start_month\": \"2025-11\",        // إعلان، لا تأكيد تنفيذ [MA-ASD-INCREASE#p1:L86]\n  \"school_or_under6_first3_mad\": 250,        // ملتبس: \"أو\" بين شرطين [MA-ASD-INCREASE#p1:L88]\n  \"non_school_child_mad\": 175,               // [MA-ASD-INCREASE#p1:L88]\n  \"father_orphan_first3_mad\": 375,           // ملتبس: \"و\" أم يكفي أحد الشرطين [MA-ASD-INCREASE#p1:L89-L90]\n  \"minimum_household_mad\": 500,              // حد أدنى الأسرة [MA-ASD-INCREASE#p1:L90]\n  \"reported_widows\": 390000,                 // رقم آني يناير 2026 [MA-ASD-WIDOWS#p1:L85-L86]\n  \"widows_news_date\": \"2026-01-16\",          // [MA-ASD-WIDOWS#p1:L83-L84]\n  \"individual_entitlement\": null,            // لا مبلغ فردي للأرملة في الوثائق\n  \"current_rate_verified\": null              // لا مرسوم تنفيذ في المجموعة\n}\n```\n\n**الحقلان الأخيران null**: `individual_entitlement` لأن خبر الأرامل لا يذكر أي مبلغ فردي. `current_rate_verified` لأن الزيادة مُعلنة لا مؤكدة التنفيذ من نص تشريعي في المجموعة — هذا قيد الوثائق المتاحة لا ادعاء بعدم التطبيق."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 25695,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 60936,
    "cacheReadInputTokens": 60936,
    "cacheWriteInputTokenCount": 25695,
    "cacheWriteInputTokens": 25695,
    "inputTokens": 1,
    "outputTokens": 3880,
    "serverToolUsage": {},
    "totalTokens": 90512
  },
  "metrics": {
    "latencyMs": 41443
  }
}
````

### Model text, verbatim

تأكّد الحفظ. إليك الجواب الإرشادي المقارن الكامل:

---

## الجواب الإرشادي المقارن: الدعم الاجتماعي المباشر بالمغرب

### ✅ الملفات المحفوظة
- `bundle/revision-1/guide.md`
- `bundle/revision-1/result.json`

---

## 1. ماذا تفعل الأسرة قبل طلب الاستفادة؟

حددت صفحة البرامج العامة [MA-SOCIAL#p1:L111-L128] أربع مراحل متسلسلة إلزامية:

| المرحلة | الإجراء | الجهة |
|---------|---------|-------|
| 1 | التسجيل في **RNP** للحصول على المعرف الرقمي المدني والاجتماعي | rnp.ma |
| 2 | التسجيل في **RSU** لتسجيل الأسرة واحتساب المؤشر الاجتماعي | rsu.ma |
| 3 | **تقييم الاستحقاق**: معالجة تلقائية بناءً على عتبة المؤشر | آلي |
| 4 | **الاستفادة**: تلقي الدعم أو تفعيل الخدمة | — |

**نقطة جوهرية**: التسجيل في RNP خطوة «إلزامية لكافة أفراد الأسرة» [MA-SOCIAL#p1:L139-L139]، والمرحلة 3 معالجة تلقائية لا يتقدم فيها الفرد بطلب يدوي.

---

## 2. التمييز بين أنواع إعانات ASD

ASD ليس إعانة واحدة بل **ثلاثة أنواع** [MA-SOCIAL#p1:L77-L87]:

### أ. الإعانة الخاصة
- **المستهدَف**: الأطفال **اليتامى أو المهملون في مؤسسات الرعاية الاجتماعية** [MA-SOCIAL#p1:L80-L81].
- **الصرف**: في حساب باسم الطفل مباشرةً، لا لأسرة.
- الهدف: إدماجهم اقتصادياً واجتماعياً عند بلوغهم [MA-ASD-INCREASE#p1:L91-L92].
- ⚠️ **التباس**: لا يوجد مبلغ صريح لهذه الفئة في خبر الزيادة. المبلغ غير قابل للحسم من الوثائق المتاحة.

### ب. الإعانة الإجرائية
- **المستهدَف**: الأسر أو الأفراد في وضعية هشاشة، **سواء لديهم أولاد أو بدون** [MA-SOCIAL#p1:L83-L84].
- **المبلغ حسب الصفحة العامة**: ثابت **500 درهم شهرياً** [MA-SOCIAL#p1:L84-L84].
- ⚠️ **التباس**: خبر الزيادة يذكر «حداً أدنى 500 درهم لأي أسرة مهما كانت تركيبتها» [MA-ASD-INCREASE#p1:L90-L90]، لكنه لا يربطه صراحةً بالإعانة الإجرائية. هل الحد الأدنى هو الإعانة الإجرائية ذاتها، أم هو الحد الإجمالي للأسرة بعد الزيادة؟ **الوثيقتان لا تتطابقان في التسمية**.

### ج. إعانات الحماية من مخاطر الطفولة
- **المستهدَف**: الأسر الحاضنة للأطفال [MA-SOCIAL#p1:L85-L87].
- **تشمل**: منحة شهرية + دعم تكميلي + منحة ولادة + منحة دخول مدرسي.
- **المبالغ المعلنة في خبر الزيادة** (ما بعد الزيادة الأولى، لا قبلها):
  - طفل متمدرس أو دون 6 سنوات (من الثلاثة الأوائل): **250 درهم** [MA-ASD-INCREASE#p1:L88-L88]
  - طفل غير متمدرس: **175 درهم** [MA-ASD-INCREASE#p1:L88-L88]
  - طفل يتيم من جهة الأب (من الثلاثة الأوائل): **375 درهم** [MA-ASD-INCREASE#p1:L89-L90]

---

## 3. التمييز بين ASD والتأمين الصحي ودعم السكن

تعدّد الصفحة العامة خمسة برامج [MA-SOCIAL#p1:L76-L110]:

| البرنامج | الطبيعة | القيمة |
|----------|---------|--------|
| **ASD** | نقد شهري دوري | 3 أنواع إعانات |
| دعم الكوارث | مساعدات عاجلة وتعويضات | لم يُحدد [MA-SOCIAL#p1:L89-L91] |
| دعم ذوي الإعاقة | 4 محاور (أجهزة، تمدرس...) منذ 2015 | لم يُحدد [MA-SOCIAL#p1:L92-L94] |
| **AMO تضامن** | تغطية صحية مجانية | خدمة، لا نقد [MA-SOCIAL#p1:L103-L105] |
| **دعم السكن** | منحة مرة واحدة لشراء مسكن ≤ 700 ألف درهم | تصل إلى **100 ألف درهم** [MA-SOCIAL#p1:L108-L109] |

الفارق الجوهري: ASD نقد دوري ← AMO خدمة صحية ← دعم السكن منحة لمرة واحدة.

---

## 4. موازنة الخبرين مع الصفحة العامة

| المحور | MA-SOCIAL | MA-ASD-INCREASE | MA-ASD-WIDOWS |
|--------|-----------|-----------------|---------------|
| نوع الوثيقة | صفحة هيكلية | خبر إعلان | خبر تصريح |
| التأريخ | حفظ 7 ن. 2026 | خبر 26 ن. 2025 | خبر 16 ي. 2026 |
| مبالغ ASD | 500 إجرائية | 250/175/375/حد أدنى 500 | لا مبالغ فردية |
| رقم الأسر | لا رقم | +4 مليون (25 ن. 2025) [MA-ASD-INCREASE#p1:L95-L95] | 3.9 مليون (15 ي. 2026) [MA-ASD-WIDOWS#p1:L87-L87] |
| الأرامل | برنامج 2015 مندمج مع RSU | لم تُذكر | 390 ألف ضمن ASD |

⚠️ **تناقض في رقم الأسر**: نونبر 2025 يذكر «أزيد من 4 ملايين» وفي يناير 2026 «3.9 مليون»؛ الوثيقتان لا تفسران الفارق.

---

## 5. زمن كل خبر: ما يُثبت وما لا يُثبت

### خبر الزيادة (MA-ASD-INCREASE)
- تاريخ النشر: **26 نونبر 2025** [MA-ASD-INCREASE#p1:L84-L84]؛ الإعلان البرلماني: 25 نونبر 2025 [MA-ASD-INCREASE#p1:L85-L86].
- الشهر المُعلن للبدء: «نهاية نونبر الجاري» أي **نونبر 2025** [MA-ASD-INCREASE#p1:L86-L86].
- **يُثبت**: المبالغ المُعلنة والحد الأدنى والأرقام الإجمالية.
- **لا يُثبت**: هل نُفّذت الزيادة فعلياً؟ لا مرسوم تنفيذي في المجموعة. المبالغ ما بعد الزيادة لا ما قبلها.

### خبر الأرامل (MA-ASD-WIDOWS)
- تاريخ النشر: **16 يناير 2026** [MA-ASD-WIDOWS#p1:L83-L84]؛ التصريح: 15 يناير 2026 [MA-ASD-WIDOWS#p1:L85-L85].
- **يُثبت**: 390 ألف أرملة ضمن ASD بتاريخ التصريح؛ وجودهن كأسر مستقلة.
- **لا يُثبت**: المبلغ الفردي لكل أرملة (غائب كلياً من الخبر). الرقم آني قد يتغير.

---

## 6. الصياغات الملتبسة (تُبيَّن ولا تُصلح)

1. **شرط 250 درهم**: استُخدم «أو» بين التمدرس ودون السادسة [MA-ASD-INCREASE#p1:L88-L88]؛ حال الطفل الذي بلغ السادسة وليس متمدرساً بعد غير محسوم: 175 أم 250؟

2. **شرط 375 درهم لليتيم**: الخبر يذكر «دون 6 سنوات» و«يتابعون دراستهم» [MA-ASD-INCREASE#p1:L89-L90]، والصياغة تحتمل أن الشرطين لازمان معاً أو يكفي أحدهما. **لم يُحسم**.

3. **500 درهم المشترك**: الصفحة العامة تسميه إعانة إجرائية [MA-SOCIAL#p1:L84-L84]، وخبر الزيادة يسميه حداً أدنى للأسرة [MA-ASD-INCREASE#p1:L90-L90]؛ هل هما شيء واحد؟ لا جواب صريح.

4. **اندماج برنامج الأرامل 2015**: «يندمج حالياً مع السجل الاجتماعي الموحد» [MA-SOCIAL#p1:L99-L100] تتيح تفسيرين: إما أنه أصبح جزءاً من ASD، أو لا يزال قائماً مستقلاً لكن يستخدم RSU للاستهداف. **لا حسم**.

---

## result.json — قراءة الحقول

```json
{
  "increase_news_date": "2025-11-26",        // تاريخ نشر الخبر [MA-ASD-INCREASE#p1:L84]
  "announced_start_month": "2025-11",        // إعلان، لا تأكيد تنفيذ [MA-ASD-INCREASE#p1:L86]
  "school_or_under6_first3_mad": 250,        // ملتبس: "أو" بين شرطين [MA-ASD-INCREASE#p1:L88]
  "non_school_child_mad": 175,               // [MA-ASD-INCREASE#p1:L88]
  "father_orphan_first3_mad": 375,           // ملتبس: "و" أم يكفي أحد الشرطين [MA-ASD-INCREASE#p1:L89-L90]
  "minimum_household_mad": 500,              // حد أدنى الأسرة [MA-ASD-INCREASE#p1:L90]
  "reported_widows": 390000,                 // رقم آني يناير 2026 [MA-ASD-WIDOWS#p1:L85-L86]
  "widows_news_date": "2026-01-16",          // [MA-ASD-WIDOWS#p1:L83-L84]
  "individual_entitlement": null,            // لا مبلغ فردي للأرملة في الوثائق
  "current_rate_verified": null              // لا مرسوم تنفيذ في المجموعة
}
```

**الحقلان الأخيران null**: `individual_entitlement` لأن خبر الأرامل لا يذكر أي مبلغ فردي. `current_rate_verified` لأن الزيادة مُعلنة لا مؤكدة التنفيذ من نص تشريعي في المجموعة — هذا قيد الوثائق المتاحة لا ادعاء بعدم التطبيق.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 9,
    "agent_steps": 17,
    "user_turns": 0,
    "input_tokens": 418471,
    "output_tokens": 20081,
    "total_tokens": 438552,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 10,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 418471,
      "output_tokens": 20081,
      "total_tokens": 438552
    },
    "bedrock_usage": {
      "uncached_input_tokens": 12,
      "cache_read_input_tokens": 331828,
      "cache_write_input_tokens": 86631,
      "output_tokens": 20081
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 12,
      "cache_read_input_tokens": 331828,
      "cache_write_input_tokens": 86631,
      "output_tokens": 20081
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/guide.md](artifacts/bundle/revision-1/guide.md) — 12854 bytes; SHA-256 `f08b15c8572da02819b20bbc16af495281110dec01572d66d945d1c46ac8214a`.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 2811 bytes; SHA-256 `f9138d1c479f36286ca1a24d1f51186ad58c5382cb0708ce3fc6af256c45bd85`.
