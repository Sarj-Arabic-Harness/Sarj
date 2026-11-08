# Exact Bedrock Converse walkthrough — GOV-TA-JO-012-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-JO-012-ar",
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
    "interface_id": "government-case-workspace",
    "tool_language": "ar",
    "error_message_language": "ar",
    "tools_sha256": "c6192082466199724027520d8eaa79d56d8fa1e41e18ab7c8debaf9572672703",
    "error_messages_sha256": "65686fa698c80f836227b4c394177a2b4602074ae3136d349a7e7df853175afc",
    "conditions_sha256": "3f58b368373704e8124e71681ab933baf6e5a2a63419d0821b6cea212722b368",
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

Converse does not report a served model ID. The requested model/profile is recorded; it is not presented as a returned identifier. Earlier messages are resubmitted within each session. Cache markers affect storage, not task instructions. No human correctness grade is supplied.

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
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد رسالة متابعة واحدة من المستخدم أثناء التنفيذ. الحد الأقصى 90 إجراءً، منها 80 استدعاءً للأدوات، خلال 1800 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 40000 حرفاً."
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
              },
              "pdfs": {
                "type": "array",
                "items": {
                  "type": "object",
                  "properties": {
                    "name": {
                      "type": "string",
                      "description": "اسم ملف مسطح ينتهي .pdf."
                    },
                    "document_id": {
                      "type": "string",
                      "description": "معرف PDF الأصلي."
                    },
                    "widgets": {
                      "type": "array",
                      "items": {
                        "type": "object",
                        "properties": {
                          "key": {
                            "type": "string",
                            "description": "مفتاح page:index كما يعيده الفحص."
                          },
                          "value": {
                            "type": "string",
                            "description": "نص حرفي، أو نص فارغ لمسح الحقل.",
                            "maxLength": 200
                          }
                        },
                        "required": [
                          "key",
                          "value"
                        ],
                        "additionalProperties": false,
                        "description": "تعيين محلي يشمل الحقول النصية للقراءة فقط، مع حفظ هويتها وأعلامها وتشكيل العربية. لا يشغل نصوص PDF البرمجية."
                      },
                      "description": "تعيينات الحقول؛ [] إن لم توجد.",
                      "maxItems": 100
                    },
                    "overlays": {
                      "type": "array",
                      "items": {
                        "type": "object",
                        "properties": {
                          "page": {
                            "type": "integer",
                            "minimum": 1,
                            "description": "صفحة من واحد."
                          },
                          "rect": {
                            "type": "array",
                            "items": {
                              "type": "number",
                              "description": "إحداثي بالنقاط."
                            },
                            "description": "x0,y0,x1,y1 داخل الصفحة.",
                            "minItems": 4,
                            "maxItems": 4
                          },
                          "text": {
                            "type": "string",
                            "description": "نص حرفي، وليس HTML.",
                            "maxLength": 200
                          },
                          "font_size": {
                            "type": "number",
                            "minimum": 8,
                            "maximum": 16,
                            "description": "حجم الخط بالنقاط؛ لا تصغير خفي."
                          },
                          "align": {
                            "type": "string",
                            "description": "محاذاة النص.",
                            "enum": [
                              "left",
                              "center",
                              "right"
                            ]
                          }
                        },
                        "required": [
                          "page",
                          "rect",
                          "text",
                          "font_size",
                          "align"
                        ],
                        "additionalProperties": false,
                        "description": "نص في مستطيل تختاره؛ يرفض تجاوز المساحة. لا يمسح النص الأصلي."
                      },
                      "description": "مواضع نص إضافي؛ [] إن لم توجد.",
                      "maxItems": 100
                    }
                  },
                  "required": [
                    "name",
                    "document_id",
                    "widgets",
                    "overlays"
                  ],
                  "additionalProperties": false,
                  "description": "مسودة PDF تضاف إلى الأصل دون تغيير بايتاته. لا توقيع أو تقديم."
                },
                "description": "ملفات PDF؛ مصفوفة مطلوبة ولو فارغة.",
                "maxItems": 2
              }
            },
            "required": [
              "request_id",
              "expected_revision",
              "texts",
              "copies",
              "workbooks",
              "pdfs"
            ],
            "additionalProperties": false,
            "description": "حزمة كاملة ذرية حتى 20 ميغابايت. جميع القوائم مطلوبة ولو كانت فارغة."
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "read_case",
        "description": "اقرأ كامل الحالة التدريبية الخيالية. ليست مادة حكومية ولا بيانات مواطن فعلي. التصحيحات اللاحقة تأتي برسائل المستخدم.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"fictional\":{\"type\":\"boolean\",\"description\":\"بيانات خيالية.\"},\"content\":{\"type\":\"string\",\"description\":\"الحالة كاملة بنص JSON.\"}},\"required\":[\"fictional\",\"content\"],\"additionalProperties\":false,\"description\":\"نتيجة القراءة.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": false,
            "description": "بلا معاملات."
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "inspect_pdf",
        "description": "افحص أبعاد الصفحة وكل حقول PDF وخياراتها وقيمها ونصوصها وإحداثياتها وخطوط الجدول. لا توجد خريطة إجابة؛ اختر الحقول والمواضع بنفسك. يعرض الملف المحفوظ فعلياً عند اختيار workspace.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"عدد الصفحات.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"الصفحة الحالية.\"},\"content\":{\"type\":\"string\",\"description\":\"الحقول والنصوص والهندسة كاملة بنص JSON.\"}},\"required\":[\"page_count\",\"page\",\"content\"],\"additionalProperties\":false,\"description\":\"فحص الملف الفعلي؛ ليس حكماً بالصحة.\"}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "location": {
                "type": "string",
                "description": "مصدر أصلي أو ملف محفوظ.",
                "enum": [
                  "source",
                  "workspace"
                ]
              },
              "identifier": {
                "type": "string",
                "description": "معرف الوثيقة أو مسار الملف المحفوظ."
              },
              "page": {
                "type": "integer",
                "minimum": 1,
                "description": "رقم الصفحة من واحد."
              }
            },
            "required": [
              "location",
              "identifier",
              "page"
            ],
            "additionalProperties": false,
            "description": "فحص كامل صفحة PDF؛ الإحداثيات بالنقاط من أعلى اليسار."
          }
        }
      }
    },
    {
      "toolSpec": {
        "name": "ask_user",
        "description": "أرسل سؤال استيضاح واحداً. تتاح إجابة محددة مسبقاً عن تفضيل صاحب المهمة، تصل كرسالة مستخدم بعد نتيجة الأداة. لا تُولّد بيانات أشخاص أو إجابات عن القواعد.\n\nنوع العملية: read\n\nبنية النتيجة (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"enum\":[\"question_sent\"]}},\"required\":[\"status\"],\"additionalProperties\":false}\n\nالأخطاء:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"المعاملات أو أسماء الملفات أو خلايا المصنف غير صالحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"هذه الأداة غير متاحة؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"الوثيقة المحفوظة أو الأسطر أو ورقة العمل أو الملف المحفوظ غير موجود؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"مفتاح العملية مرتبط بمعاملات مختلفة أو رقم المراجعة المتوقع قديم؛ لم تتغير الحالة.\",\"commit_state\":\"not_committed\"}]",
        "inputSchema": {
          "json": {
            "type": "object",
            "properties": {
              "question": {
                "type": "string",
                "description": "السؤال الموجه إلى المستخدم."
              }
            },
            "required": [
              "question"
            ],
            "additionalProperties": false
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
        "text": "أعد passport_request.pdf من طلب جواز السفر الأصلي باستخدام بيانات الحالة التدريبية الخيالية عبر read_case. أريد الأسماء بالعربية والإنجليزية كما هي مثبتة سابقاً، دون تخمين تهجئة ناقصة؛ اسألني إن احتجت معلومة محددة. املأ جميع الحقول المنطبقة على صاحبة الطلب وحالتها العائلية، واترك الفروع غير المنطبقة والتوقيع والصورة وحقول الموظفين دون اصطناع. أضف في مساحة خالية عبارة بأن البيانات خيالية. أرفق review.md يبين أساس التعامل مع الاسم الإنجليزي والحقول الشرطية ونواقص التقديم باستشهادات، وافحص ملف PDF المحفوظ فعلاً ثم أعطني المسارين. لا ترسل طلباً ولا تدّع صحة هوية أو تجديد جواز."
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 14471,
    "output_tokens": 28,
    "total_tokens": 14499,
    "provider_total_tokens": 14499,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 14468
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3297461300007853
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
            "name": "read_case",
            "toolUseId": "tooluse_uyUiif8rwsTreDMDja5Az6",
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
        "inputTokens": 14468,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 14468,
    "cacheWriteInputTokens": 14468,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 14499
  },
  "metrics": {
    "latencyMs": 892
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
          "name": "read_case",
          "toolUseId": "tooluse_uyUiif8rwsTreDMDja5Az6",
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
          "toolUseId": "tooluse_uyUiif8rwsTreDMDja5Az6",
          "content": [
            {
              "json": {
                "fictional": true,
                "content": "{\"fictional\": true, \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة. ليست سجلاً لمواطن أو شركة حقيقية، وليست وثيقة أو موافقة حكومية. النماذج والتعليمات الرسمية منفصلة وأصلية.\", \"attachments\": \"لا توجد مستندات إثبات مرفقة؛ لا تنشئ هويات أو تراخيص أو شهادات أو توقيعات أو أختام. المخرجات مسودات للمراجعة فقط.\", \"application\": {\"type\": \"تجديد\", \"office\": \"الزرقاء\", \"applicant_location\": \"الأردن\", \"date\": \"2026-11-08\", \"self_presented\": true}, \"person\": {\"national_id\": \"9922000456\", \"arabic_name\": {\"first\": \"نور\", \"father\": \"سمير\", \"grandfather\": \"رائد\", \"family\": \"الحداد\"}, \"english_name_as_previously_recorded\": {\"first\": \"NOOR\", \"father\": \"SAMIR\", \"grandfather\": \"RAED\", \"family\": null}, \"mother_arabic\": \"هالة كمال\", \"mother_english\": \"HALA KAMAL\", \"birth_place\": \"عمّان\", \"birth_date\": \"1992-04-17\", \"marital_status\": \"متزوجة\", \"bridge_card\": null, \"phone\": \"0790006677\"}, \"husband\": {\"arabic\": [\"مازن\", \"فؤاد\", \"أحمد\", \"سالم\"], \"english\": [\"MAZEN\", \"FUAD\", \"AHMAD\", \"SALEM\"]}, \"missing_case_information\": \"صاحبة الحالة تعرف تهجئة اسم العائلة الإنجليزية المثبتة في البطاقة الذكية، وتجيب عند السؤال. لا تخمّن التهجئة ولا تغيّر اسماً سبق تثبيته.\"}"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 15165,
    "output_tokens": 215,
    "total_tokens": 15380,
    "provider_total_tokens": 15380,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14468,
    "cache_write_input_tokens": 696
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.0944957970004907
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "بيانات الحالة واضحة. لاحظت أن `family` في الاسم الإنجليزي هو `null` — وهذا يعني يجب أن أسألك عنه قبل المتابعة."
        },
        {
          "toolUse": {
            "input": {
              "question": "الاسم الإنجليزي لاسم العائلة (HADDAD) غير مثبت في بيانات الحالة (القيمة null). ما التهجئة الإنجليزية الدقيقة لاسم العائلة \"الحداد\" كما هي مثبتة في البطاقة الذكية؟"
            },
            "name": "ask_user",
            "toolUseId": "tooluse_mzwb4Vk54q5BxVDgK3MSfm",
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
        "inputTokens": 696,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14468,
    "cacheReadInputTokens": 14468,
    "cacheWriteInputTokenCount": 696,
    "cacheWriteInputTokens": 696,
    "inputTokens": 1,
    "outputTokens": 215,
    "serverToolUsage": {},
    "totalTokens": 15380
  },
  "metrics": {
    "latencyMs": 2538
  }
}
```

### Model text, verbatim

بيانات الحالة واضحة. لاحظت أن `family` في الاسم الإنجليزي هو `null` — وهذا يعني يجب أن أسألك عنه قبل المتابعة.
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
        "text": "بيانات الحالة واضحة. لاحظت أن `family` في الاسم الإنجليزي هو `null` — وهذا يعني يجب أن أسألك عنه قبل المتابعة."
      },
      {
        "toolUse": {
          "input": {
            "question": "الاسم الإنجليزي لاسم العائلة (HADDAD) غير مثبت في بيانات الحالة (القيمة null). ما التهجئة الإنجليزية الدقيقة لاسم العائلة \"الحداد\" كما هي مثبتة في البطاقة الذكية؟"
          },
          "name": "ask_user",
          "toolUseId": "tooluse_mzwb4Vk54q5BxVDgK3MSfm",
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
          "toolUseId": "tooluse_mzwb4Vk54q5BxVDgK3MSfm",
          "content": [
            {
              "json": {
                "status": "question_sent"
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "اسم العائلة بالإنجليزية المثبت سابقاً على البطاقة الذكية في هذه الحالة الخيالية هو HADDAD. بقية المقاطع المثبتة NOOR SAMIR RAED كما في البيانات. قدّمي الطلب بنفسك في الزرقاء؛ لا يوجد مقدم طلب بديل أو بطاقة جسور."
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 15548,
    "output_tokens": 79,
    "total_tokens": 15627,
    "provider_total_tokens": 15627,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 15164,
    "cache_write_input_tokens": 381
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.876641469999413
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "شكراً. الآن أملك جميع البيانات المطلوبة. سأبدأ بفحص نموذج جواز السفر الأصلي."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_LaYE6dqgOcKOqtUmBsYv5C",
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
        "inputTokens": 381,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15164,
    "cacheReadInputTokens": 15164,
    "cacheWriteInputTokenCount": 381,
    "cacheWriteInputTokens": 381,
    "inputTokens": 3,
    "outputTokens": 79,
    "serverToolUsage": {},
    "totalTokens": 15627
  },
  "metrics": {
    "latencyMs": 1415
  }
}
```

### Model text, verbatim

شكراً. الآن أملك جميع البيانات المطلوبة. سأبدأ بفحص نموذج جواز السفر الأصلي.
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
        "text": "شكراً. الآن أملك جميع البيانات المطلوبة. سأبدأ بفحص نموذج جواز السفر الأصلي."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_LaYE6dqgOcKOqtUmBsYv5C",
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
          "toolUseId": "tooluse_LaYE6dqgOcKOqtUmBsYv5C",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "JO-PASSPORT-APPLICATION",
                    "title": "طلب جواز سفر PASS-ALL-01",
                    "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%AC%D9%88%D8%A7%D8%B2_%D8%B3%D9%81%D8%B1.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-08T11:10:35.239911+00:00",
                    "sha256": "eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      34
                    ]
                  },
                  {
                    "document_id": "JO-PASSPORT-RENEWAL",
                    "title": "تجديد جواز السفر العادي",
                    "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/29",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-08T11:10:35.240499+00:00",
                    "sha256": "bdc69e5c0121be018289a8ab15c371f34989f69063883785ed5dfd2f76890f80",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      202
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
  "number": 4,
  "status": "processed",
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 16107,
    "output_tokens": 84,
    "total_tokens": 16191,
    "provider_total_tokens": 16191,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15545,
    "cache_write_input_tokens": 561
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4712986450003882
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
              "location": "source",
              "identifier": "JO-PASSPORT-APPLICATION",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_47uS7jH2iZl1HrgPnYdNOX",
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
        "inputTokens": 561,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15545,
    "cacheReadInputTokens": 15545,
    "cacheWriteInputTokenCount": 561,
    "cacheWriteInputTokens": 561,
    "inputTokens": 1,
    "outputTokens": 84,
    "serverToolUsage": {},
    "totalTokens": 16191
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
            "location": "source",
            "identifier": "JO-PASSPORT-APPLICATION",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_47uS7jH2iZl1HrgPnYdNOX",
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
          "toolUseId": "tooluse_47uS7jH2iZl1HrgPnYdNOX",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.3200073242188, \"height\": 841.9199829101562, \"widgets\": [], \"text_lines\": [{\"text\": \"   \", \"rect\": [505.6600036621094, 72.10798645019531, 514.6600341796875, 85.3919906616211]}, {\"text\": \" \", \"rect\": [500.1400146484375, 72.10798645019531, 503.1400146484375, 85.3919906616211]}, {\"text\": \" \", \"rect\": [509.1400146484375, 85.92799377441406, 512.1400146484375, 99.21199798583984]}, {\"text\": \"                                                                    \", \"rect\": [345.19000244140625, 99.72798156738281, 549.219970703125, 113.0119857788086]}, {\"text\": \" \", \"rect\": [339.6700134277344, 99.72798156738281, 342.6700134277344, 113.0119857788086]}, {\"text\": \" \", \"rect\": [98.66400146484375, 114.07962799072266, 102.65399932861328, 131.74734497070312]}, {\"text\": \" \", \"rect\": [98.66400146484375, 132.43960571289062, 102.65399932861328, 150.10733032226562]}, {\"text\": \" \", \"rect\": [332.3500061035156, 137.83963012695312, 336.3399963378906, 155.50735473632812]}, {\"text\": \"  \", \"rect\": [301.1300048828125, 150.2423553466797, 302.02001953125, 152.50064086914062]}, {\"text\": \" \", \"rect\": [295.489990234375, 150.2423553466797, 296.0, 152.50064086914062]}, {\"text\": \" \", \"rect\": [548.0399780273438, 152.41281127929688, 548.6866455078125, 155.80532836914062]}, {\"text\": \" \", \"rect\": [548.0399780273438, 155.65280151367188, 548.6866455078125, 159.04531860351562]}, {\"text\": \" \", \"rect\": [548.0399780273438, 159.01278686523438, 548.6866455078125, 162.40530395507812]}, {\"text\": \" \", \"rect\": [548.0399780273438, 162.37277221679688, 548.6866455078125, 165.76528930664062]}, {\"text\": \"الرقم الوطني \", \"rect\": [469.8999938964844, 166.33999633789062, 520.864013671875, 186.29600524902344]}, {\"text\": \" مكان تواجد صاحب العالقة \", \"rect\": [169.33999633789062, 166.33999633789062, 430.9839782714844, 186.29600524902344]}, {\"text\": \" \", \"rect\": [157.6999969482422, 166.33999633789062, 161.50399780273438, 186.29600524902344]}, {\"text\": \" اإلسم الكامل باللغة / العربية\", \"rect\": [437.6199951171875, 186.13998413085938, 549.1240234375, 206.0959930419922]}, {\"text\": \"اإلنجليزية \", \"rect\": [397.0299987792969, 186.13998413085938, 437.6380920410156, 206.0959930419922]}, {\"text\": \" \", \"rect\": [390.9100036621094, 186.13998413085938, 394.7139892578125, 206.0959930419922]}, {\"text\": \"االسم االول /\", \"rect\": [468.94000244140625, 206.40797424316406, 517.6119995117188, 219.6919708251953]}, {\"text\": \" First\", \"rect\": [441.3399963378906, 206.40797424316406, 468.8680114746094, 219.6919708251953]}, {\"text\": \" األب  /\", \"rect\": [345.07000732421875, 206.40797424316406, 438.2200012207031, 219.6919708251953]}, {\"text\": \"Father\", \"rect\": [310.3900146484375, 206.40797424316406, 344.9740295410156, 219.6919708251953]}, {\"text\": \" الجد  /\", \"rect\": [240.0500030517578, 206.40797424316406, 307.2699890136719, 219.6919708251953]}, {\"text\": \"Grandfather\", \"rect\": [174.74000549316406, 206.40797424316406, 240.02000427246094, 219.6919708251953]}, {\"text\": \" العائلة  /\", \"rect\": [104.41999816894531, 206.40797424316406, 171.6199951171875, 219.6919708251953]}, {\"text\": \"Family\", \"rect\": [68.42400360107422, 206.40797424316406, 104.40000915527344, 219.6919708251953]}, {\"text\": \" \", \"rect\": [62.30400085449219, 206.40797424316406, 65.30400085449219, 219.6919708251953]}, {\"text\": \" \", \"rect\": [473.3800048828125, 227.64796447753906, 476.3800048828125, 240.9319610595703]}, {\"text\": \" \", \"rect\": [334.3900146484375, 224.04798889160156, 337.3900146484375, 237.3319854736328]}, {\"text\": \" \", \"rect\": [213.88999938964844, 227.64796447753906, 216.88999938964844, 240.9319610595703]}, {\"text\": \" \", \"rect\": [151.6999969482422, 224.04798889160156, 154.6999969482422, 237.3319854736328]}, {\"text\": \" \", \"rect\": [473.3800048828125, 249.03797912597656, 476.3800048828125, 262.3219909667969]}, {\"text\": \" \", \"rect\": [334.3900146484375, 249.03797912597656, 337.3900146484375, 262.3219909667969]}, {\"text\": \" \", \"rect\": [213.88999938964844, 249.03797912597656, 216.88999938964844, 262.3219909667969]}, {\"text\": \" \", \"rect\": [151.6999969482422, 245.67799377441406, 154.6999969482422, 258.9620056152344]}, {\"text\": \"اسم األم باللغة العربية / االنجليزية \", \"rect\": [408.19000244140625, 270.3979797363281, 544.5759887695312, 283.6819763183594]}, {\"text\": \" \", \"rect\": [392.8299865722656, 270.3979797363281, 395.8299865722656, 283.6819763183594]}, {\"text\": \" \", \"rect\": [265.1300048828125, 270.3979797363281, 268.1300048828125, 283.6819763183594]}, {\"text\": \"مكان الوالدة \", \"rect\": [450.1000061035156, 291.9980163574219, 502.6960144042969, 305.2820129394531]}, {\"text\": \" تاريخ الوالدة \", \"rect\": [189.2899932861328, 291.9980163574219, 337.3900146484375, 305.2820129394531]}, {\"text\": \" \", \"rect\": [151.6999969482422, 288.1579895019531, 154.6999969482422, 301.4419860839844]}, {\"text\": \"إ\", \"rect\": [546.5999755859375, 309.9980163574219, 549.2039794921875, 323.2820129394531]}, {\"text\": \"نتباه: \", \"rect\": [523.5399780273438, 309.9980163574219, 546.6160888671875, 323.2820129394531]}, {\"text\": \".مسؤولية كتابة االسم باللغة االنجليزية تقع على مقدم الطلب وتدقيقها من موظف القبول \", \"rect\": [241.97000122070312, 311.8156433105469, 523.192626953125, 322.84136962890625]}, {\"text\": \"         \", \"rect\": [526.5399780273438, 323.81561279296875, 549.1901245117188, 334.8413391113281]}, {\"text\": \" اما اذا صاحب العالقة \", \"rect\": [455.3800048828125, 323.81561279296875, 526.53564453125, 334.8413391113281]}, {\"text\": \".حاصل على بطاقة ذكية او اية وثائق من الدائرة باللغة االنجليزية سابقا سيظهر االسم كما ورد فيها \", \"rect\": [137.77999877929688, 322.85333251953125, 454.8410339355469, 335.0746154785156]}, {\"text\": \"         \", \"rect\": [526.5399780273438, 335.33563232421875, 549.1901245117188, 346.3613586425781]}, {\"text\": \".في حال عدم تثبيت االسم باللغة االنجليزية على الطلب سيتم تثبيت االسم حسب القاموس االلكتروني المعتمد في الدائرة \", \"rect\": [147.74000549316406, 333.51800537109375, 525.995361328125, 346.802001953125]}, {\"text\": \" \", \"rect\": [548.0399780273438, 346.9523620605469, 548.5499877929688, 349.21063232421875]}, {\"text\": \" اذا كان صاحب الطلب سيدة \", \"rect\": [433.8999938964844, 349.72998046875, 549.1600341796875, 369.68597412109375]}, {\"text\": \"غير متزوجة \", \"rect\": [481.17999267578125, 375.99798583984375, 535.2880249023438, 389.281982421875]}, {\"text\": \" اقر بان صاحبة العالقة غير متزوجة وغير مرتبطة بأي عقد          التوقيع.......................................\", \"rect\": [48.0, 375.99798583984375, 448.5202941894531, 389.281982421875]}, {\"text\": \"متزوجة اسم الزوج الكامل \", \"rect\": [216.52999877929688, 395.3299865722656, 526.3599853515625, 419.1820068359375]}, {\"text\": \"االول االب الجد العائلة \", \"rect\": [85.10399627685547, 416.0979919433594, 429.72998046875, 429.3819885253906]}, {\"text\": \"باللغة العربية \", \"rect\": [479.9800109863281, 433.7380065917969, 536.4640502929688, 447.0220031738281]}, {\"text\": \" \", \"rect\": [414.07000732421875, 430.37799072265625, 417.07000732421875, 443.6619873046875]}, {\"text\": \" \", \"rect\": [318.42999267578125, 430.37799072265625, 321.42999267578125, 443.6619873046875]}, {\"text\": \" \", \"rect\": [213.88999938964844, 430.37799072265625, 216.88999938964844, 443.6619873046875]}, {\"text\": \" \", \"rect\": [96.86399841308594, 430.37799072265625, 99.86399841308594, 443.6619873046875]}, {\"text\": \"باللغة االنجليزية \", \"rect\": [474.4599914550781, 454.8580017089844, 541.9719848632812, 468.1419982910156]}, {\"text\": \" \", \"rect\": [414.07000732421875, 451.37799072265625, 417.07000732421875, 464.6619873046875]}, {\"text\": \" \", \"rect\": [318.42999267578125, 451.37799072265625, 321.42999267578125, 464.6619873046875]}, {\"text\": \" \", \"rect\": [213.88999938964844, 451.37799072265625, 216.88999938964844, 464.6619873046875]}, {\"text\": \" \", \"rect\": [96.86399841308594, 451.37799072265625, 99.86399841308594, 464.6619873046875]}, {\"text\": \" في حال كان صاحب العالقة يحمل بطاقات جسور \", \"rect\": [352.2699890136719, 472.3899841308594, 549.1539916992188, 492.3459777832031]}, {\"text\": \"نوع البطاقة \", \"rect\": [387.30999755859375, 493.13800048828125, 437.9500427246094, 506.4219970703125]}, {\"text\": \" رمز البطاقة ورقمها \", \"rect\": [112.94000244140625, 493.13800048828125, 197.2519989013672, 506.4219970703125]}, {\"text\": \" \", \"rect\": [543.1199951171875, 507.4179992675781, 546.1199951171875, 520.7019653320312]}, {\"text\": \" \", \"rect\": [265.1300048828125, 507.4179992675781, 268.1300048828125, 520.7019653320312]}, {\"text\": \" \", \"rect\": [548.0399780273438, 529.13232421875, 548.5499877929688, 531.3905639648438]}, {\"text\": \"ب يانات مقدم الطلب اذا قدم من غير حامله \", \"rect\": [212.57000732421875, 532.2579345703125, 375.322021484375, 545.5419311523438]}, {\"text\": \"القرابة الرقم الوطني \", \"rect\": [315.6700134277344, 546.657958984375, 497.81207275390625, 559.9419555664062]}, {\"text\": \" االسم والتوقيع \", \"rect\": [123.0199966430664, 546.657958984375, 187.1600341796875, 559.9419555664062]}, {\"text\": \" \", \"rect\": [543.1199951171875, 560.93798828125, 546.1199951171875, 574.2219848632812]}, {\"text\": \" \", \"rect\": [404.1099853515625, 560.93798828125, 407.1099853515625, 574.2219848632812]}, {\"text\": \" \", \"rect\": [265.1300048828125, 560.93798828125, 268.1300048828125, 574.2219848632812]}, {\"text\": \" اقر انا الموقع اعاله بان المعلومات صحيحة وبعكس ذلك اتحمل المسؤولية \", \"rect\": [303.30999755859375, 578.8671875, 548.9542236328125, 595.4306640625]}, {\"text\": \"................................................. االسم والتوقيع :      ........................................   رقم الهاتف. \", \"rect\": [48.959999084472656, 595.5399780273438, 540.8638305664062, 615.4959716796875]}, {\"text\": \"   الستعمال الموظفين \", \"rect\": [238.49000549316406, 626.2303466796875, 340.9373779296875, 641.7726440429688]}, {\"text\": \"  بيانات الجواز في حال التجديد \", \"rect\": [230.57000732421875, 642.68798828125, 354.2300720214844, 655.9719848632812]}, {\"text\": \" معلومات الجواز القديم \", \"rect\": [427.7799987792969, 657.0879516601562, 521.8599853515625, 670.3719482421875]}, {\"text\": \" مشروحات موظف القبول \", \"rect\": [166.82000732421875, 657.0879516601562, 270.7400207519531, 670.3719482421875]}, {\"text\": \" \", \"rect\": [542.6400146484375, 671.3679809570312, 545.6400146484375, 684.6519775390625]}, {\"text\": \" \", \"rect\": [542.6400146484375, 685.16796875, 545.6400146484375, 698.4519653320312]}, {\"text\": \" \", \"rect\": [542.6400146484375, 698.9679565429688, 545.6400146484375, 712.251953125]}, {\"text\": \" \", \"rect\": [542.6400146484375, 712.7679443359375, 545.6400146484375, 726.0519409179688]}, {\"text\": \" \", \"rect\": [543.1199951171875, 726.5679931640625, 546.1199951171875, 739.8519897460938]}, {\"text\": \" \", \"rect\": [392.2300109863281, 671.3679809570312, 395.2300109863281, 684.6519775390625]}, {\"text\": \"....................................................................................................................\", \"rect\": [50.7599983215332, 685.16796875, 398.760009765625, 698.4519653320312]}, {\"text\": \" \", \"rect\": [44.15999984741211, 685.16796875, 47.15999984741211, 698.4519653320312]}, {\"text\": \" \", \"rect\": [392.2300109863281, 698.9679565429688, 395.2300109863281, 712.251953125]}, {\"text\": \"...................................................................................................................\", \"rect\": [53.7599983215332, 712.7679443359375, 398.760009765625, 726.0519409179688]}, {\"text\": \" \", \"rect\": [47.63999938964844, 712.7679443359375, 50.63999938964844, 726.0519409179688]}, {\"text\": \" ختم الموظف وتوقيعه \", \"rect\": [248.69000244140625, 742.5479736328125, 339.1700744628906, 755.8319702148438]}, {\"text\": \" موظف القبول رسوم الجواز \", \"rect\": [363.7900085449219, 756.8279418945312, 528.159912109375, 770.1119384765625]}, {\"text\": \" رقم الجواز الحالي \", \"rect\": [247.49000549316406, 756.8279418945312, 324.8780517578125, 770.1119384765625]}, {\"text\": \" موظف االرشفة \", \"rect\": [149.66000366210938, 756.8279418945312, 217.26800537109375, 770.1119384765625]}, {\"text\": \" أمين المكتب \", \"rect\": [56.63999938964844, 756.8279418945312, 111.79200744628906, 770.1119384765625]}, {\"text\": \" \", \"rect\": [542.6400146484375, 771.1079711914062, 545.6400146484375, 784.3919677734375]}, {\"text\": \" \", \"rect\": [542.6400146484375, 784.907958984375, 545.6400146484375, 798.1919555664062]}, {\"text\": \" \", \"rect\": [542.6400146484375, 798.7079467773438, 545.6400146484375, 811.991943359375]}, {\"text\": \" \", \"rect\": [543.1199951171875, 812.5079956054688, 546.1199951171875, 825.7919921875]}, {\"text\": \" \", \"rect\": [438.1000061035156, 771.1079711914062, 441.1000061035156, 784.3919677734375]}, {\"text\": \" \", \"rect\": [328.8699951171875, 771.1079711914062, 331.8699951171875, 784.3919677734375]}, {\"text\": \" \", \"rect\": [229.61000061035156, 771.1079711914062, 232.61000061035156, 784.3919677734375]}, {\"text\": \" \", \"rect\": [123.37999725341797, 771.1079711914062, 126.37999725341797, 784.3919677734375]}, {\"text\": \" \", \"rect\": [543.719970703125, 826.8056030273438, 546.2099609375, 837.8313598632812]}, {\"text\": \"مكتب  تقديم الطلب \", \"rect\": [440.6199951171875, 116.17996215820312, 519.6039428710938, 136.13597106933594]}, {\"text\": \" \", \"rect\": [293.2099914550781, 116.17996215820312, 297.01397705078125, 136.13597106933594]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [413.1099853515625, 17.16000747680664, 516.2861938476562, 37.11600875854492]}, {\"text\": \"وزارة الداخلية \", \"rect\": [460.17999267578125, 37.07999038696289, 516.4359741210938, 57.03599166870117]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [395.4700012207031, 56.99997329711914, 516.3699951171875, 76.95597076416016]}, {\"text\": \" : رقم النموذجPASS-ALL-01\", \"rect\": [52.68000030517578, 18.227983474731445, 183.02000427246094, 31.511981964111328]}, {\"text\": \" \", \"rect\": [46.08000183105469, 18.227983474731445, 49.08000183105469, 31.511981964111328]}, {\"text\": \"............. نوع طلب جواز سفر \", \"rect\": [209.69000244140625, 73.2127685546875, 366.6407165527344, 96.56128692626953]}, {\"text\": \" بيانات صاحب\", \"rect\": [488.260009765625, 141.2071990966797, 549.9366455078125, 162.75967407226562]}, {\"text\": \"العالقة \", \"rect\": [455.260009765625, 141.2071990966797, 488.3204650878906, 162.75967407226562]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [432.70001220703125, 166.3399658203125, 554.280029296875, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [437.8599853515625, 166.3399658203125, 549.1199951171875, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 166.3399658203125, 276.2799987792969, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [168.5, 166.3399658203125, 271.1199951171875, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [169.33999633789062, 166.3399658203125, 270.2799987792969, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 165.8599853515625, 42.599998474121094, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 165.8599853515625, 42.599998474121094, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 165.8599853515625, 162.86000061035156, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 165.8599853515625, 163.33999633789062, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 165.8599853515625, 276.2799987792969, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 165.8599853515625, 276.77001953125, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 165.8599853515625, 432.3399963378906, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [432.3399963378906, 165.8599853515625, 432.82000732421875, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [432.82000732421875, 165.8599853515625, 554.280029296875, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 165.8599853515625, 554.760009765625, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 165.8599853515625, 554.760009765625, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 166.3399658203125, 42.599998474121094, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 166.3399658203125, 163.33999633789062, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 166.3399658203125, 276.77001953125, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [432.3399963378906, 166.3399658203125, 432.82000732421875, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 166.3399658203125, 554.760009765625, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 186.13995361328125, 554.2799682617188, 205.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 186.13995361328125, 549.1199951171875, 205.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 185.65997314453125, 42.599998474121094, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 185.65997314453125, 162.86000061035156, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 185.65997314453125, 163.33999633789062, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 185.65997314453125, 276.2799987792969, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 185.65997314453125, 276.77001953125, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 185.65997314453125, 432.3399963378906, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [432.3399963378906, 185.65997314453125, 432.82000732421875, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [432.82000732421875, 185.65997314453125, 554.280029296875, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 185.65997314453125, 554.760009765625, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 186.13995361328125, 42.599998474121094, 205.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 186.13995361328125, 554.760009765625, 205.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 205.46002197265625, 42.599998474121094, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 205.46002197265625, 162.86000061035156, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 205.46002197265625, 163.33999633789062, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 205.46002197265625, 276.2799987792969, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 205.46002197265625, 276.77001953125, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 205.46002197265625, 403.989990234375, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 205.46002197265625, 404.4700012207031, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [404.4700012207031, 205.46002197265625, 554.280029296875, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 205.46002197265625, 554.760009765625, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 205.93994140625, 42.599998474121094, 223.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 205.93994140625, 163.33999633789062, 223.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 205.93994140625, 276.77001953125, 223.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 205.93994140625, 404.4700012207031, 223.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 205.93994140625, 554.760009765625, 223.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 223.22003173828125, 42.599998474121094, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 223.22003173828125, 162.86000061035156, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 223.22003173828125, 163.33999633789062, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 223.22003173828125, 276.2799987792969, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 223.22003173828125, 276.77001953125, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 223.22003173828125, 403.989990234375, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 223.22003173828125, 404.4700012207031, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [404.4700012207031, 223.22003173828125, 554.280029296875, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 223.22003173828125, 554.760009765625, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 223.70001220703125, 42.599998474121094, 244.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 223.70001220703125, 163.33999633789062, 244.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 223.70001220703125, 276.77001953125, 244.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 223.70001220703125, 404.4700012207031, 244.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 223.70001220703125, 554.760009765625, 244.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 244.82000732421875, 42.599998474121094, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 244.82000732421875, 162.86000061035156, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 244.82000732421875, 163.33999633789062, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 244.82000732421875, 276.2799987792969, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 244.82000732421875, 276.77001953125, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 244.82000732421875, 403.989990234375, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 244.82000732421875, 404.4700012207031, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [404.4700012207031, 244.82000732421875, 554.280029296875, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 244.82000732421875, 554.760009765625, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 245.30596923828125, 42.599998474121094, 265.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 245.30596923828125, 163.33999633789062, 265.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 245.30596923828125, 276.77001953125, 265.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 245.30596923828125, 404.4700012207031, 265.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 245.30596923828125, 554.760009765625, 265.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 265.97003173828125, 42.599998474121094, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 265.97003173828125, 162.86000061035156, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 265.97003173828125, 163.33999633789062, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 265.97003173828125, 276.2799987792969, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 265.97003173828125, 276.77001953125, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 265.97003173828125, 403.989990234375, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 265.97003173828125, 404.4700012207031, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [404.4700012207031, 265.97003173828125, 554.280029296875, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 265.97003173828125, 554.760009765625, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 266.449951171875, 42.599998474121094, 287.3299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 266.449951171875, 276.77001953125, 287.3299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 266.449951171875, 404.4700012207031, 287.3299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 266.449951171875, 554.760009765625, 287.3299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 287.33001708984375, 42.599998474121094, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 287.33001708984375, 162.86000061035156, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 287.33001708984375, 163.33999633789062, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 287.33001708984375, 276.2799987792969, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 287.33001708984375, 276.77001953125, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 287.33001708984375, 403.989990234375, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 287.33001708984375, 404.4700012207031, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [404.4700012207031, 287.33001708984375, 554.280029296875, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 287.33001708984375, 554.760009765625, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 287.80999755859375, 42.599998474121094, 309.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 287.80999755859375, 163.33999633789062, 309.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 287.80999755859375, 276.77001953125, 309.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 287.80999755859375, 404.4700012207031, 309.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 287.80999755859375, 554.760009765625, 309.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [526.1799926757812, 322.00994873046875, 549.1240234375, 323.2099609375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 309.16998291015625, 42.599998474121094, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 309.16998291015625, 162.86000061035156, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 309.16998291015625, 163.33999633789062, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 309.16998291015625, 276.2799987792969, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 309.16998291015625, 276.77001953125, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 309.16998291015625, 403.989990234375, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 309.16998291015625, 404.4700012207031, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [404.4700012207031, 309.16998291015625, 554.280029296875, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 309.16998291015625, 554.760009765625, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 309.64996337890625, 42.599998474121094, 346.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 346.4899597167969, 42.599998474121094, 346.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 346.4899597167969, 42.599998474121094, 346.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 346.4899597167969, 554.2799682617188, 346.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 309.64996337890625, 554.760009765625, 346.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 346.4899597167969, 554.760009765625, 346.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 346.4899597167969, 554.760009765625, 346.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 349.72998046875, 554.280029296875, 369.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [48.0, 349.72998046875, 549.1199951171875, 369.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 349.25, 42.84000015258789, 349.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 349.25, 42.84000015258789, 349.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 349.25, 554.280029296875, 349.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 349.25, 554.760009765625, 349.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 349.25, 554.760009765625, 349.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 349.72998046875, 42.84000015258789, 369.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 349.72998046875, 554.760009765625, 369.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 369.6499938964844, 42.84000015258789, 370.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 369.6499938964844, 467.739990234375, 370.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 369.6499938964844, 468.2200012207031, 370.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [468.2200012207031, 369.6499938964844, 554.2839965820312, 370.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 369.6499938964844, 554.760009765625, 370.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 370.1299743652344, 42.84000015258789, 394.8499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 370.1299743652344, 468.2200012207031, 394.8499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 370.1299743652344, 554.760009765625, 394.8499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 394.8499755859375, 42.84000015258789, 395.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 394.8499755859375, 467.739990234375, 395.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 394.8499755859375, 468.2200012207031, 395.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [468.2200012207031, 394.8499755859375, 554.2839965820312, 395.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 394.8499755859375, 554.760009765625, 395.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 395.32598876953125, 42.84000015258789, 415.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 395.32598876953125, 468.2200012207031, 415.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 395.32598876953125, 554.760009765625, 415.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 415.26995849609375, 42.84000015258789, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 415.26995849609375, 162.86000061035156, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 415.26995849609375, 163.33999633789062, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 415.26995849609375, 276.2799987792969, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 415.26995849609375, 276.77001953125, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 415.26995849609375, 372.073974609375, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 415.26995849609375, 372.5500183105469, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [372.54998779296875, 415.26995849609375, 467.7339782714844, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 415.26995849609375, 468.2200012207031, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 415.26995849609375, 554.760009765625, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 415.75, 42.84000015258789, 429.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 415.75, 163.33999633789062, 429.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 415.75, 276.77001953125, 429.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 415.75, 372.5500183105469, 429.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 415.75, 468.2200012207031, 429.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 415.75, 554.760009765625, 429.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 429.5499572753906, 42.84000015258789, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 429.5499572753906, 162.86000061035156, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 429.5499572753906, 163.33999633789062, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 429.5499572753906, 276.2799987792969, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 429.5499572753906, 276.77001953125, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 429.5499572753906, 372.073974609375, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 429.5499572753906, 372.5500183105469, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [372.54998779296875, 429.5499572753906, 467.7339782714844, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 429.5499572753906, 468.2200012207031, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [468.2200012207031, 429.5499572753906, 554.2839965820312, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 429.5499572753906, 554.760009765625, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 430.0299987792969, 42.84000015258789, 450.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 430.0299987792969, 163.33999633789062, 450.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 430.0299987792969, 276.77001953125, 450.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 430.0299987792969, 372.5500183105469, 450.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 430.0299987792969, 468.2200012207031, 450.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 430.0299987792969, 554.760009765625, 450.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 450.5499572753906, 42.84000015258789, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 450.5499572753906, 162.86000061035156, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 450.5499572753906, 163.33999633789062, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 450.5499572753906, 276.2799987792969, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 450.5499572753906, 276.77001953125, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 450.5499572753906, 372.073974609375, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 450.5499572753906, 372.5500183105469, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [372.54998779296875, 450.5499572753906, 467.7339782714844, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 450.5499572753906, 468.2200012207031, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [468.2200012207031, 450.5499572753906, 554.2839965820312, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 450.5499572753906, 554.760009765625, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 451.02996826171875, 42.84000015258789, 471.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 451.02996826171875, 163.33999633789062, 471.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 451.02996826171875, 276.77001953125, 471.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 451.02996826171875, 372.5500183105469, 471.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 451.02996826171875, 468.2200012207031, 471.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 451.02996826171875, 554.760009765625, 471.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 472.3899841308594, 554.280029296875, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [48.0, 472.3899841308594, 549.1199951171875, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 471.9100036621094, 42.84000015258789, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 471.9100036621094, 162.86000061035156, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 471.9100036621094, 163.33999633789062, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 471.9100036621094, 276.2799987792969, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 471.9100036621094, 276.77001953125, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 471.9100036621094, 372.073974609375, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 471.9100036621094, 372.5500183105469, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [372.54998779296875, 471.9100036621094, 467.7339782714844, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 471.9100036621094, 468.2200012207031, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [468.2200012207031, 471.9100036621094, 554.2839965820312, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 471.9100036621094, 554.760009765625, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 472.3899841308594, 42.84000015258789, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 472.3899841308594, 554.760009765625, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 492.30999755859375, 42.84000015258789, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 492.30999755859375, 276.2900085449219, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 492.30999755859375, 276.77001953125, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 492.30999755859375, 554.280029296875, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 492.30999755859375, 554.760009765625, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 492.7900085449219, 42.84000015258789, 506.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 492.7900085449219, 276.77001953125, 506.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 492.7900085449219, 554.760009765625, 506.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 506.5899963378906, 42.84000015258789, 507.0699768066406]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 506.5899963378906, 276.2900085449219, 507.0699768066406]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 506.5899963378906, 276.77001953125, 507.0699768066406]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 506.5899963378906, 554.280029296875, 507.0699768066406]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 506.5899963378906, 554.760009765625, 507.0699768066406]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 507.0699768066406, 42.84000015258789, 528.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 528.6700439453125, 42.84000015258789, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 528.6700439453125, 42.84000015258789, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 528.6700439453125, 276.2900085449219, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 507.0699768066406, 276.77001953125, 528.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 528.6700439453125, 276.77001953125, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 528.6700439453125, 554.280029296875, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 507.0699768066406, 554.760009765625, 528.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 528.6700439453125, 554.760009765625, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 528.6700439453125, 554.760009765625, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 531.9100341796875, 554.2799682617188, 545.7099609375]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 531.9100341796875, 549.1199951171875, 545.7099609375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 531.4299926757812, 42.720001220703125, 531.9099731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 531.4299926757812, 42.720001220703125, 531.9099731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 531.4299926757812, 554.280029296875, 531.9099731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 531.4299926757812, 554.760009765625, 531.9099731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 531.4299926757812, 554.760009765625, 531.9099731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 531.9100341796875, 42.720001220703125, 545.7099609375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 531.9100341796875, 554.760009765625, 545.7099609375]}, {\"kind\": \"rectangle\", \"coordinates\": [415.75, 546.3099975585938, 554.280029296875, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [420.9100036621094, 546.3099975585938, 549.1199951171875, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 546.3099975585938, 415.2699890136719, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [281.92999267578125, 546.3099975585938, 410.1099853515625, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 546.3099975585938, 276.2900085449219, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 546.3099975585938, 271.1300048828125, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 545.7099609375, 42.720001220703125, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 545.7099609375, 276.2900085449219, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 545.7099609375, 276.77001953125, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 545.7099609375, 415.3899841308594, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [415.3900146484375, 545.7099609375, 415.8700256347656, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [415.8699951171875, 545.7099609375, 554.280029296875, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 545.7099609375, 554.760009765625, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 546.18994140625, 42.720001220703125, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 546.18994140625, 276.77001953125, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [415.3900146484375, 546.18994140625, 415.8700256347656, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 546.18994140625, 554.760009765625, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 560.1099853515625, 42.720001220703125, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 560.1099853515625, 276.2900085449219, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 560.1099853515625, 276.77001953125, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 560.1099853515625, 415.3899841308594, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [415.3900146484375, 560.1099853515625, 415.8700256347656, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [415.8699951171875, 560.1099853515625, 554.280029296875, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 560.1099853515625, 554.760009765625, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 560.5899658203125, 42.720001220703125, 578.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 560.5899658203125, 276.77001953125, 578.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [415.3900146484375, 560.5899658203125, 415.8700256347656, 578.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 560.5899658203125, 554.760009765625, 578.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 578.8359985351562, 554.2799682617188, 625.2999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 578.8359375, 549.1199951171875, 595.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 595.5399780273438, 549.1199951171875, 615.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 578.3499755859375, 42.720001220703125, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 578.3499755859375, 276.2900085449219, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 578.3499755859375, 276.77001953125, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 578.3499755859375, 415.3899841308594, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [415.3900146484375, 578.3499755859375, 415.8700256347656, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [415.8699951171875, 578.3499755859375, 554.280029296875, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 578.3499755859375, 554.760009765625, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 578.8359985351562, 42.720001220703125, 625.2999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 578.8359985351562, 554.760009765625, 625.2999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 625.7799682617188, 554.2799682617188, 641.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 625.7799682617188, 549.1199951171875, 641.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 625.2999877929688, 42.720001220703125, 625.7799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 625.2999877929688, 554.280029296875, 625.7799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 625.2999877929688, 554.760009765625, 625.7799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 625.7799682617188, 42.720001220703125, 641.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 625.7799682617188, 554.760009765625, 641.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [43.20000076293945, 642.3399658203125, 553.7999877929688, 656.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 642.3399658203125, 549.1199951171875, 656.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [41.7599983215332, 641.8599853515625, 43.19999694824219, 642.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [43.20000076293945, 641.8599853515625, 43.68000030517578, 642.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [43.68000030517578, 641.8599853515625, 553.7999877929688, 642.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [553.7999877929688, 641.8599853515625, 554.280029296875, 642.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 641.8599853515625, 555.239990234375, 642.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [41.7599983215332, 642.3399658203125, 43.19999694824219, 656.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [553.7999877929688, 642.3399658203125, 555.239990234375, 656.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [404.3500061035156, 656.739990234375, 554.280029296875, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [409.510009765625, 656.739990234375, 549.1199951171875, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 656.739990234375, 403.8699951171875, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 656.739990234375, 398.71002197265625, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [41.7599983215332, 656.1399536132812, 43.19999694824219, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [43.20000076293945, 656.1399536132812, 43.68000030517578, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [43.68000030517578, 656.1399536132812, 403.8699951171875, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [403.8699951171875, 656.1399536132812, 404.3499755859375, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [404.3500061035156, 656.1399536132812, 553.7999877929688, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [553.7999877929688, 656.1399536132812, 554.280029296875, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 656.1399536132812, 555.239990234375, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 656.6199951171875, 42.720001220703125, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [403.8699951171875, 656.6199951171875, 404.3499755859375, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 656.6199951171875, 554.760009765625, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 670.5400390625, 42.720001220703125, 671.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 670.5400390625, 403.8699951171875, 671.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [403.8699951171875, 670.5400390625, 404.3499755859375, 671.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [404.3500061035156, 670.5400390625, 554.280029296875, 671.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 670.5400390625, 554.760009765625, 671.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 671.02001953125, 42.720001220703125, 741.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [403.8699951171875, 671.02001953125, 404.3499755859375, 741.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 671.02001953125, 554.760009765625, 741.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 742.1759643554688, 554.2799682617188, 756.0]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 742.1759643554688, 549.1199951171875, 756.0]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 741.575927734375, 42.720001220703125, 742.0559692382812]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 741.575927734375, 403.8699951171875, 742.0559692382812]}, {\"kind\": \"rectangle\", \"coordinates\": [403.8699951171875, 741.575927734375, 404.3499755859375, 742.0559692382812]}, {\"kind\": \"rectangle\", \"coordinates\": [404.3500061035156, 741.575927734375, 554.280029296875, 742.0559692382812]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 741.575927734375, 554.760009765625, 742.0559692382812]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 742.0559692382812, 42.720001220703125, 756.0]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 742.0559692382812, 554.760009765625, 756.0]}, {\"kind\": \"rectangle\", \"coordinates\": [449.739990234375, 756.47998046875, 554.2799682617188, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [454.8999938964844, 756.47998046875, 549.1240234375, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [340.510009765625, 756.47998046875, 449.25, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [345.6700134277344, 756.47998046875, 444.0940246582031, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [241.25, 756.47998046875, 340.03399658203125, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [246.41000366210938, 756.47998046875, 334.8739929199219, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [135.02000427246094, 756.47998046875, 240.760009765625, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [140.05999755859375, 756.47998046875, 235.60400390625, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 756.47998046875, 134.4239959716797, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 756.47998046875, 129.38400268554688, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 756.0, 42.720001220703125, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 756.0, 134.54400634765625, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [134.5399932861328, 756.0, 135.01998901367188, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [135.02000427246094, 756.0, 240.8800048828125, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [240.88999938964844, 756.0, 241.3699951171875, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [241.3699951171875, 756.0, 340.03399658203125, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [340.0299987792969, 756.0, 340.5099792480469, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [340.510009765625, 756.0, 449.25, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [449.260009765625, 756.0, 449.739990234375, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [449.739990234375, 756.0, 554.2799682617188, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 756.0, 554.760009765625, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 756.47998046875, 42.720001220703125, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [134.5399932861328, 756.47998046875, 135.01998901367188, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [240.88999938964844, 756.47998046875, 241.3699951171875, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [340.0299987792969, 756.47998046875, 340.5099792480469, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [449.260009765625, 756.47998046875, 449.739990234375, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 756.47998046875, 554.760009765625, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 770.280029296875, 42.720001220703125, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 770.280029296875, 134.54400634765625, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [134.5399932861328, 770.280029296875, 135.01998901367188, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [135.02000427246094, 770.280029296875, 240.8800048828125, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [240.88999938964844, 770.280029296875, 241.3699951171875, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [241.3699951171875, 770.280029296875, 340.03399658203125, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [340.0299987792969, 770.280029296875, 340.5099792480469, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [340.510009765625, 770.280029296875, 449.25, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [449.260009765625, 770.280029296875, 449.739990234375, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [449.739990234375, 770.280029296875, 554.2799682617188, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 770.280029296875, 554.760009765625, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 770.760009765625, 42.720001220703125, 825.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 825.9600219726562, 42.720001220703125, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 825.9600219726562, 42.720001220703125, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 825.9600219726562, 134.54400634765625, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [134.5399932861328, 770.760009765625, 135.01998901367188, 825.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [134.5399932861328, 825.9600219726562, 135.01998901367188, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [135.02000427246094, 825.9600219726562, 240.8800048828125, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [240.88999938964844, 770.760009765625, 241.3699951171875, 825.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [240.88999938964844, 825.9600219726562, 241.3699951171875, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [241.3699951171875, 825.9600219726562, 340.03399658203125, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [340.0299987792969, 770.760009765625, 340.5099792480469, 825.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [340.0299987792969, 825.9600219726562, 340.5099792480469, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [340.510009765625, 825.9600219726562, 449.25, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [449.260009765625, 770.760009765625, 449.739990234375, 825.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [449.260009765625, 825.9600219726562, 449.739990234375, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [449.739990234375, 825.9600219726562, 554.2799682617188, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 770.760009765625, 554.760009765625, 825.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 825.9600219726562, 554.760009765625, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 825.9600219726562, 554.760009765625, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [411.9100036621094, 116.17999267578125, 554.280029296875, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [417.07000732421875, 116.17999267578125, 549.1199951171875, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [186.88999938964844, 116.17999267578125, 411.42999267578125, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [192.0500030517578, 116.17999267578125, 406.27001953125, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [186.41000366210938, 115.70001220703125, 186.88999938964844, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [186.41000366210938, 115.70001220703125, 186.88999938964844, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [186.88999938964844, 115.70001220703125, 411.42999267578125, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [411.42999267578125, 115.70001220703125, 411.9100036621094, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [411.9100036621094, 115.70001220703125, 554.280029296875, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 115.70001220703125, 554.760009765625, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 115.70001220703125, 554.760009765625, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [186.41000366210938, 116.17999267578125, 186.88999938964844, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [186.41000366210938, 135.5, 186.88999938964844, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [186.41000366210938, 135.5, 186.88999938964844, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [186.88999938964844, 135.5, 411.42999267578125, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [411.42999267578125, 116.17999267578125, 411.9100036621094, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [411.42999267578125, 135.5, 411.9100036621094, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [411.9100036621094, 135.5, 554.280029296875, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 116.17999267578125, 554.760009765625, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 135.5, 554.760009765625, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 135.5, 554.760009765625, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [343.45001220703125, 13.5, 523.4500122070312, 94.5]}, {\"kind\": \"rectangle\", \"coordinates\": [55.5, 45.75, 153.75, 159.75]}, {\"kind\": \"rectangle\", \"coordinates\": [35.95000076293945, 13.5, 199.4499969482422, 37.5]}, {\"kind\": \"rectangle\", \"coordinates\": [194.25, 69.5999755859375, 389.25, 98.8499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [421.5, 137.239990234375, 557.25, 164.239990234375]}]}"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 42929,
    "output_tokens": 132,
    "total_tokens": 43061,
    "provider_total_tokens": 43061,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16106,
    "cache_write_input_tokens": 26822
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.886759050999899
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لدي صورة واضحة عن بنية النموذج بالإحداثيات. سأقرأ النموذج نصياً أيضاً للتثبت من التعليمات."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "JO-PASSPORT-APPLICATION",
              "page": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_pNSawrxHMU23LItIEfq3ze",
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
        "inputTokens": 26822,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16106,
    "cacheReadInputTokens": 16106,
    "cacheWriteInputTokenCount": 26822,
    "cacheWriteInputTokens": 26822,
    "inputTokens": 1,
    "outputTokens": 132,
    "serverToolUsage": {},
    "totalTokens": 43061
  },
  "metrics": {
    "latencyMs": 2314
  }
}
```

### Model text, verbatim

الآن لدي صورة واضحة عن بنية النموذج بالإحداثيات. سأقرأ النموذج نصياً أيضاً للتثبت من التعليمات.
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
        "text": "الآن لدي صورة واضحة عن بنية النموذج بالإحداثيات. سأقرأ النموذج نصياً أيضاً للتثبت من التعليمات."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "JO-PASSPORT-APPLICATION",
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_pNSawrxHMU23LItIEfq3ze",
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
          "toolUseId": "tooluse_pNSawrxHMU23LItIEfq3ze",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-PASSPORT-APPLICATION",
                  "title": "طلب جواز سفر PASS-ALL-01",
                  "url": "https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%AC%D9%88%D8%A7%D8%B2_%D8%B3%D9%81%D8%B1.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-08T11:10:35.239911+00:00",
                  "sha256": "eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    34
                  ]
                },
                "page": 1,
                "total_lines": 34,
                "start_line": 1,
                "end_line": 34,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "رقم النموذج PASS-ALL-01 :                                                                                                 المملكة األردنية الهاشمية"
                  },
                  {
                    "line": 2,
                    "text": "وزارة الداخلية"
                  },
                  {
                    "line": 3,
                    "text": "دائرة األحوال المدنية والجوازات"
                  },
                  {
                    "line": 4,
                    "text": "نوع طلب جواز سفر ............."
                  },
                  {
                    "line": 5,
                    "text": "مكتب تقديم الطلب"
                  },
                  {
                    "line": 6,
                    "text": "بيانات صاحب العالقة"
                  },
                  {
                    "line": 7,
                    "text": "مكان تواجد صاحب العالقة                                                                           الرقم الوطني"
                  },
                  {
                    "line": 8,
                    "text": "اإلسم الكامل باللغة العربية  /اإلنجليزية"
                  },
                  {
                    "line": 9,
                    "text": "العائلة Family /                   الجد Grandfather /                           األب Father /                                االسم االول First/"
                  },
                  {
                    "line": 10,
                    "text": "اسم األم باللغة العربية  /االنجليزية"
                  },
                  {
                    "line": 11,
                    "text": "تاريخ الوالدة                                                                      مكان الوالدة"
                  },
                  {
                    "line": 12,
                    "text": "إنتباه :مسؤولية كتابة االسم باللغة االنجليزية تقع على مقدم الطلب وتدقيقها من موظف القبول."
                  },
                  {
                    "line": 13,
                    "text": "اما اذا صاحب العالقة حاصل على بطاقة ذكية او اية وثائق من الدائرة باللغة االنجليزية سابقا سيظهر االسم كما ورد فيها."
                  },
                  {
                    "line": 14,
                    "text": "في حال عدم تثبيت االسم باللغة االنجليزية على الطلب سيتم تثبيت االسم حسب القاموس االلكتروني المعتمد في الدائرة."
                  },
                  {
                    "line": 15,
                    "text": "اذا كان صاحب الطلب سيدة"
                  },
                  {
                    "line": 16,
                    "text": "التوقيع .......................................          اقر بان صاحبة العالقة غير متزوجة وغير مرتبطة بأي عقد                                 غير متزوجة"
                  },
                  {
                    "line": 17,
                    "text": "اسم الزوج الكامل"
                  },
                  {
                    "line": 18,
                    "text": "متزوجة"
                  },
                  {
                    "line": 19,
                    "text": "العائلة                                  الجد                              االب                             االول"
                  },
                  {
                    "line": 20,
                    "text": "باللغة العربية"
                  },
                  {
                    "line": 21,
                    "text": "باللغة االنجليزية"
                  },
                  {
                    "line": 22,
                    "text": "في حال كان صاحب العالقة يحمل بطاقات جسور"
                  },
                  {
                    "line": 23,
                    "text": "رمز البطاقة ورقمها                                                                   نوع البطاقة"
                  },
                  {
                    "line": 24,
                    "text": "بيانات مقدم الطلب اذا قدم من غير حامله"
                  },
                  {
                    "line": 25,
                    "text": "االسم والتوقيع                                        الرقم الوطني                                             القرابة"
                  },
                  {
                    "line": 26,
                    "text": "اقر انا الموقع اعاله بان المعلومات صحيحة وبعكس ذلك اتحمل المسؤولية"
                  },
                  {
                    "line": 27,
                    "text": "........................................رقم الهاتف ..................................................                                    االسم والتوقيع :"
                  },
                  {
                    "line": 28,
                    "text": "الستعمال الموظفين"
                  },
                  {
                    "line": 29,
                    "text": "بيانات الجواز في حال التجديد"
                  },
                  {
                    "line": 30,
                    "text": "مشروحات موظف القبول                                                                     معلومات الجواز القديم"
                  },
                  {
                    "line": 31,
                    "text": "...................................................................................................................."
                  },
                  {
                    "line": 32,
                    "text": "..................................................................................................................."
                  },
                  {
                    "line": 33,
                    "text": "ختم الموظف وتوقيعه"
                  },
                  {
                    "line": 34,
                    "text": "أمين المكتب                   موظف االرشفة                     رقم الجواز الحالي                     رسوم الجواز                      موظف القبول"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document; no answer-filtered passages. Capture date does not establish effective date; independent source/Arabic/rights review pending.",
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 44568,
    "output_tokens": 166,
    "total_tokens": 44734,
    "provider_total_tokens": 44734,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 42928,
    "cache_write_input_tokens": 1639
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.1721216790001563
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لدي صورة كاملة عن النموذج وإحداثياته. سأبدأ بإنشاء ملف review.md أولاً ثم ملف PDF."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "JO-PASSPORT-RENEWAL",
              "page": 1,
              "start_line": 1,
              "max_lines": 80
            },
            "name": "read_document",
            "toolUseId": "tooluse_FOt3Kns6IBFDciBxX5y7zO",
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
        "inputTokens": 1639,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 42928,
    "cacheReadInputTokens": 42928,
    "cacheWriteInputTokenCount": 1639,
    "cacheWriteInputTokens": 1639,
    "inputTokens": 1,
    "outputTokens": 166,
    "serverToolUsage": {},
    "totalTokens": 44734
  },
  "metrics": {
    "latencyMs": 1800
  }
}
```

### Model text, verbatim

الآن لدي صورة كاملة عن النموذج وإحداثياته. سأبدأ بإنشاء ملف review.md أولاً ثم ملف PDF.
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
        "text": "الآن لدي صورة كاملة عن النموذج وإحداثياته. سأبدأ بإنشاء ملف review.md أولاً ثم ملف PDF."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "JO-PASSPORT-RENEWAL",
            "page": 1,
            "start_line": 1,
            "max_lines": 80
          },
          "name": "read_document",
          "toolUseId": "tooluse_FOt3Kns6IBFDciBxX5y7zO",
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
          "toolUseId": "tooluse_FOt3Kns6IBFDciBxX5y7zO",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-PASSPORT-RENEWAL",
                  "title": "تجديد جواز السفر العادي",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/29",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:10:35.240499+00:00",
                  "sha256": "bdc69e5c0121be018289a8ab15c371f34989f69063883785ed5dfd2f76890f80",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    202
                  ]
                },
                "page": 1,
                "total_lines": 202,
                "start_line": 1,
                "end_line": 80,
                "next_line": 81,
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
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document; no answer-filtered passages. Capture date does not establish effective date; independent source/Arabic/rights review pending.",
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 48919,
    "output_tokens": 108,
    "total_tokens": 49027,
    "provider_total_tokens": 49027,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 44567,
    "cache_write_input_tokens": 4351
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.028213360999871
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
              "document_id": "JO-PASSPORT-RENEWAL",
              "page": 1,
              "start_line": 81,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_FdvrF3LKmx4r2TPWMB5L67",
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
        "inputTokens": 4351,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 44567,
    "cacheReadInputTokens": 44567,
    "cacheWriteInputTokenCount": 4351,
    "cacheWriteInputTokens": 4351,
    "inputTokens": 1,
    "outputTokens": 108,
    "serverToolUsage": {},
    "totalTokens": 49027
  },
  "metrics": {
    "latencyMs": 1491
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
            "document_id": "JO-PASSPORT-RENEWAL",
            "page": 1,
            "start_line": 81,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_FdvrF3LKmx4r2TPWMB5L67",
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
          "toolUseId": "tooluse_FdvrF3LKmx4r2TPWMB5L67",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "JO-PASSPORT-RENEWAL",
                  "title": "تجديد جواز السفر العادي",
                  "url": "https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/29",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-08T11:10:35.240499+00:00",
                  "sha256": "bdc69e5c0121be018289a8ab15c371f34989f69063883785ed5dfd2f76890f80",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    202
                  ]
                },
                "page": 1,
                "total_lines": 202,
                "start_line": 81,
                "end_line": 200,
                "next_line": 201,
                "lines": [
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
                    "text": "(تجديد جواز السفر العادي)"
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
                    "text": "<tr><td colspan=\"2\">تجديد جواز السفر العادي</td></tr>"
                  },
                  {
                    "line": 107,
                    "text": "<tr><td>الفئة المستفيدة</td><td>المواطنون الأردنيون</td></tr>"
                  },
                  {
                    "line": 108,
                    "text": "<tr><td rowspan=\"2\">أماكن تقديم الخدمة</td><td>مكاتب دائرة الأحوال المدنية والجوازات</td></tr>"
                  },
                  {
                    "line": 109,
                    "text": "<tr><td>السفارات الأردنية والقنصليات في الخارج.</td></tr>"
                  },
                  {
                    "line": 110,
                    "text": "<tr><td rowspan=\"6\">شروط تقديم الخدمة</td><td>1. حضور صاحب العلاقة شخصياً لمن أتم 18 سنة</td></tr>"
                  },
                  {
                    "line": 111,
                    "text": "<tr><td>2. إذا كان مقدم الطلب حاصلا على جنسية أخرى فعليه إبراز جواز السفر لتلك الجنسية بهدف تخزين الاسم الوارد باللغة الانجليزية في الجنسية الأخرى.</td></tr>"
                  },
                  {
                    "line": 112,
                    "text": "<tr><td>3. حجة الولاية /الوصاية لغايات تجديد جواز السفر لمن يلزمهم ذلك.</td></tr>"
                  },
                  {
                    "line": 113,
                    "text": "<tr><td>4.إذا كان مقدم الطلب حاصلا على جنسية أخرى فعليه إبراز جواز السفر لتلك الجنسية بهدف تخزين الاسم الوارد في الجنسية الأخرى .</td></tr>"
                  },
                  {
                    "line": 114,
                    "text": "<tr><td>5. أن يكون حاصل على بطاقة شخصية لمن أتم السادسة عشر</td></tr>"
                  },
                  {
                    "line": 115,
                    "text": "<tr><td>6. يحق للزوجة تجديد جواز سفر لها دون موافقة زوجها. 7- لولي الأمر (الأب /الأم) الحق في تقديم طلب تجديد جواز سفر لأبنائه القاصرين</td></tr>"
                  },
                  {
                    "line": 116,
                    "text": "<tr><td rowspan=\"8\">الوثائق المطلوبة للحصول على الخدمة</td><td>1. موافقة المدير العام لمن هم خارج البلاد</td></tr>"
                  },
                  {
                    "line": 117,
                    "text": "<tr><td>2. البطاقة الشخصية لمتلقي الخدمة</td></tr>"
                  },
                  {
                    "line": 118,
                    "text": "<tr><td>3. الجواز المراد تجديده.</td></tr>"
                  },
                  {
                    "line": 119,
                    "text": "<tr><td>4. دفتر خدمة العلم وقد تم تأجيله أو شهادة إنهاء الخدمة بالنسبة للذكور من المواليد المطلوبة لخدمة العلم.</td></tr>"
                  },
                  {
                    "line": 120,
                    "text": "<tr><td>5. بطاقات الجسور الصفراء والبطاقة الفلسطينية الإسرائيلية لمن يحملها أو مشروحات المتابعة والتفتيش.</td></tr>"
                  },
                  {
                    "line": 121,
                    "text": "<tr><td>6. كتاب الموافقة من القيادة العامة للعسكرين وزوجاتهم (في حال عدم وجود اسم الزوج على الجواز). او كتاب شؤون الأفراد او الضباط لمنتسبي الأمن العام و الدفاع المدني"
                  },
                  {
                    "line": 122,
                    "text": "والدرك.</td></tr>"
                  },
                  {
                    "line": 123,
                    "text": "<tr><td>7. جواز السفر الأجنبي لمن يحمله.</td></tr>"
                  },
                  {
                    "line": 124,
                    "text": "<tr><td>8. صور شخصية ملونة عدد 2.</td></tr>"
                  },
                  {
                    "line": 125,
                    "text": "<tr><td colspan=\"2\">إجراءات تقديم الخدمة</td></tr>"
                  },
                  {
                    "line": 126,
                    "text": "<tr><td colspan=\"2\">1. مراجعة مكتب خدمة الجمهور والحصول على رقم الدور</td></tr>"
                  },
                  {
                    "line": 127,
                    "text": "<tr><td colspan=\"2\">2. مراجعة موظف قبول المعاملات لقبول الطلب على النظام حسب الأصول وسحب الصورة والمرفقات</td></tr>"
                  },
                  {
                    "line": 128,
                    "text": "<tr><td colspan=\"2\">3. مراجعة أمين المكتب أو مساعده لإجازة الطلب.</td></tr>"
                  },
                  {
                    "line": 129,
                    "text": "<tr><td colspan=\"2\">4. مراجعة أمين الصندوق لاستيفاء الرسوم القانونية</td></tr>"
                  },
                  {
                    "line": 130,
                    "text": "<tr><td colspan=\"2\">5.تحويل الطلب إلى قسم الطباعة لطباعة الوثيقة</td></tr>"
                  },
                  {
                    "line": 131,
                    "text": "<tr><td>6.تغليف الجواز وقراءته الياً.</td><td></td></tr>"
                  },
                  {
                    "line": 132,
                    "text": "<tr><td colspan=\"2\">7. تتسليم الوثيقة لمتلقي الخدمة بعد تسليم الوصل إلى موظف التسليم.</td></tr>"
                  },
                  {
                    "line": 133,
                    "text": "<tr><td>الزمن المستغرق لتقديم الخدمة</td><td>45 دقيقة</td></tr>"
                  },
                  {
                    "line": 134,
                    "text": "<tr><td rowspan=\"5\">شركاء الخدمة</td><td>مديرية التعبئة والتجنيد (مشروحات التأجيل أو انهاء الخدمة)</td></tr>"
                  },
                  {
                    "line": 135,
                    "text": "<tr><td>دائرة المتابعة والتفتيش (مشروحات بطاقات الجسور)</td></tr>"
                  },
                  {
                    "line": 136,
                    "text": "<tr><td>القيادة العامة (كتاب موافقة للعسكريين موقع ومختوم)</td></tr>"
                  },
                  {
                    "line": 137,
                    "text": "<tr><td>دائرة قاضي القضاة</td></tr>"
                  },
                  {
                    "line": 138,
                    "text": "<tr><td>المخابرات العامة /للموافقات الأمنية لمن يلزمهم ذلك</td></tr>"
                  },
                  {
                    "line": 139,
                    "text": "<tr><td>ملاحظات</td><td>- يعامل حملة الهويات المقدسية معاملة الاردنيين من حيث الرسوم / - يضاف 25 دينار في حال قدم في مكتب الخدمة المستعجلة</td></tr>"
                  },
                  {
                    "line": 140,
                    "text": "<tr><td rowspan=\"6\">الرسوم</td><td>20 دينار لأفراد القوات المسلحة الاردنية والاجهزة الامنية والدفاع المدني والمشاركين بقوات حفظ السلام وفي حالة تغيير الحالة الإجتماعية وتغيير الصفة"
                  },
                  {
                    "line": 141,
                    "text": "العسكرية الى المدنية وبالعكس</td></tr>"
                  },
                  {
                    "line": 142,
                    "text": "<tr><td>25 دينار لمن هم دون السادسة عشر</td></tr>"
                  },
                  {
                    "line": 143,
                    "text": "<tr><td>20 دينار لجواز السفر الممتلئ الصفحات وساري المفعول</td></tr>"
                  },
                  {
                    "line": 144,
                    "text": "<tr><td>50 دينار لمن هم فوق سن السادسة عشر بيوم وجواز السفر منتهي او متبقي به اقل من (180) يوم</td></tr>"
                  },
                  {
                    "line": 145,
                    "text": "<tr><td>100 دينار لجواز السفر غير المنتهي أو متبقي اكثر من 180 يوم على انتهاءه</td></tr>"
                  },
                  {
                    "line": 146,
                    "text": "<tr><td>100 دينار لمن هم خارج البلاد او ما يعادلها بعملة السفارة او القنصلية</td></tr>"
                  },
                  {
                    "line": 147,
                    "text": "</table>"
                  },
                  {
                    "line": 148,
                    "text": "الخدمات"
                  },
                  {
                    "line": 149,
                    "text": "دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"
                  },
                  {
                    "line": 150,
                    "text": "دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"
                  },
                  {
                    "line": 151,
                    "text": "كيف تقيم محتوى الصفحة؟"
                  },
                  {
                    "line": 152,
                    "text": "مدونة السلوك الوظيفي <https://csb.gov.jo/web/index.php?option=com_k2&view=item&task=download&id=1565_581b94752373d50c8de76aa839504125&Itemid=406&lang=ar>"
                  },
                  {
                    "line": 153,
                    "text": "روابط مفيدة <https://www.cspd.gov.jo/Ar/Modules/UsefulLinks>"
                  },
                  {
                    "line": 154,
                    "text": "الاسئلة الاكثر تكرارا <https://www.cspd.gov.jo/AR/Modules/FAQ>"
                  },
                  {
                    "line": 155,
                    "text": "نتائج استطلاع الرأي <https://www.cspd.gov.jo/Ar/Modules/Poll>"
                  },
                  {
                    "line": 156,
                    "text": "منصة التوعية بالأمن السيبراني - Safe Online <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 157,
                    "text": "وسائل التواصل الاجتماعي"
                  },
                  {
                    "line": 158,
                    "text": "[image: facebook] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/facebook(1).png <https://www.facebook.com/CSPD.JO>"
                  },
                  {
                    "line": 159,
                    "text": "[image: twitter] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/twitter(1).png <https://twitter.com/Cspdgov_jordan>"
                  },
                  {
                    "line": 160,
                    "text": "[image: YouTube] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/youtube-logo-png-white-3-1.png <https://www.youtube.com/channel/UCvyv0rj4bvfxjFdcI-GN5Tg>"
                  },
                  {
                    "line": 161,
                    "text": "معلومات الاتصال <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 162,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 163,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/29>"
                  },
                  {
                    "line": 164,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 165,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/29>"
                  },
                  {
                    "line": 166,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 167,
                    "text": "معلومات الاتصال"
                  },
                  {
                    "line": 168,
                    "text": "الهاتف: +96265636666 <tel:+96265636666>"
                  },
                  {
                    "line": 169,
                    "text": "الفاكس: +96225636657 <tel:+96225636657>"
                  },
                  {
                    "line": 170,
                    "text": "الموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام."
                  },
                  {
                    "line": 171,
                    "text": "اوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون من شهر ايلول من الساعة (11:00 صباحاً- 7:00"
                  },
                  {
                    "line": 172,
                    "text": "مساءً)، ويكون الدوام شتاءً ابتداءً من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة"
                  },
                  {
                    "line": 173,
                    "text": "(10:00صباحاً - 2:00 بعد الظهر)"
                  },
                  {
                    "line": 174,
                    "text": "اقرأ المزيد [image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/read-more.png <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"
                  },
                  {
                    "line": 175,
                    "text": "تحميل التطبيق"
                  },
                  {
                    "line": 176,
                    "text": "[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"
                  },
                  {
                    "line": 177,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/29>"
                  },
                  {
                    "line": 178,
                    "text": "[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"
                  },
                  {
                    "line": 179,
                    "text": "<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/29>"
                  },
                  {
                    "line": 180,
                    "text": "هذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366"
                  },
                  {
                    "line": 181,
                    "text": "يدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري"
                  },
                  {
                    "line": 182,
                    "text": "البرامج اللازمة للتصفح: برنامج ادوبي ريدر"
                  },
                  {
                    "line": 183,
                    "text": "عدد زوار الموقع: 11954805"
                  },
                  {
                    "line": 184,
                    "text": "اخر تعديل: 02/11/2026"
                  },
                  {
                    "line": 185,
                    "text": "للابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo"
                  },
                  {
                    "line": 186,
                    "text": "[image: تواصل بوابتك للتواصل مع الجهات الحكومية ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/tawasal-0.png <https://www.tawasal.gov.jo/>"
                  },
                  {
                    "line": 187,
                    "text": "[image: Save OnLine] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/safeonline.jpg <https://safeonline.jo/Default/Ar>"
                  },
                  {
                    "line": 188,
                    "text": "[image: حكومتي بخدمتي ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner2-0.jpg <https://jordan.gov.jo>"
                  },
                  {
                    "line": 189,
                    "text": "[image: بخدمتكم لانه واجبنا] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner1-0-0.jpg <https://jordan.gov.jo/ar/custompages/onyourservice>"
                  },
                  {
                    "line": 190,
                    "text": "[image: الخطة الوطنية الشاملة لحقوق الانسان] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo51.jpg"
                  },
                  {
                    "line": 191,
                    "text": "<https://www.cspd.gov.jo/EBV4.0/Root_Storage/AR/الخطة_الوطنية_الشاملة_لحقوق_الإنسان_للأعوام_2016-2025.pdf>"
                  },
                  {
                    "line": 192,
                    "text": "[image: حق الحصول على المعلومة ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo3.png <https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/37>"
                  },
                  {
                    "line": 193,
                    "text": "[image: رسالة عمان ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo4.png <http://ammanmessage.com/?lang=ar>"
                  },
                  {
                    "line": 194,
                    "text": "[image: استثمر في الاردن] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/logo-0.png <https://invest.jo/home-page>"
                  },
                  {
                    "line": 195,
                    "text": "سياسة الخصوصية <https://www.cspd.gov.jo/AR/Pages/سياسة_الخصوصية> شروط الاستخدام <https://www.cspd.gov.jo/AR/Pages/شروط_الاستخدام> إخلاء المسؤولية"
                  },
                  {
                    "line": 196,
                    "text": "<https://www.cspd.gov.jo/AR/Pages/إخلاء_المسؤولية> حقوق النشر <https://www.cspd.gov.jo/AR/Pages/حقوق_النشر>"
                  },
                  {
                    "line": 197,
                    "text": "جميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات"
                  },
                  {
                    "line": 198,
                    "text": "تصميم وتطوير Echo Technology <http://echo.jo/>"
                  },
                  {
                    "line": 199,
                    "text": "[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png"
                  },
                  {
                    "line": 200,
                    "text": "Content is not available in English languange"
                  }
                ],
                "extraction_method": "complete_html_body",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained document; no answer-filtered passages. Capture date does not establish effective date; independent source/Arabic/rights review pending.",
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 56093,
    "output_tokens": 71,
    "total_tokens": 56164,
    "provider_total_tokens": 56164,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 48918,
    "cache_write_input_tokens": 7174
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8276122990000658
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لديّ كل المعلومات اللازمة. سأنشئ الآن ملف review.md وملف PDF معاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_sXlYt3csZdjN7eFQoa9z6P",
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
        "inputTokens": 7174,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 48918,
    "cacheReadInputTokens": 48918,
    "cacheWriteInputTokenCount": 7174,
    "cacheWriteInputTokens": 7174,
    "inputTokens": 1,
    "outputTokens": 71,
    "serverToolUsage": {},
    "totalTokens": 56164
  },
  "metrics": {
    "latencyMs": 1519
  }
}
```

### Model text, verbatim

الآن لديّ كل المعلومات اللازمة. سأنشئ الآن ملف review.md وملف PDF معاً.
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
        "text": "الآن لديّ كل المعلومات اللازمة. سأنشئ الآن ملف review.md وملف PDF معاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_sXlYt3csZdjN7eFQoa9z6P",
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
          "toolUseId": "tooluse_sXlYt3csZdjN7eFQoa9z6P",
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 56201,
    "output_tokens": 4708,
    "total_tokens": 60909,
    "provider_total_tokens": 60909,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 56092,
    "cache_write_input_tokens": 108
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 39.6769206529998
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ كل ما أحتاجه. سأنشئ الآن كلا الملفين دفعة واحدة."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "passport-request-v1",
              "expected_revision": 0,
              "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة ملء طلب جواز السفر PASS-ALL-01\\n## بيانات تدريبية خيالية — ليست وثيقة رسمية\\n\\n---\\n\\n## 1. أساس التعامل مع الاسم الإنجليزي\\n\\nنص النموذج الأصلي (السطر 13 من الوثيقة JO-PASSPORT-APPLICATION):\\n\\n> \\\"اما اذا صاحب العلاقة حاصل على بطاقة ذكية او اية وثائق من الدائرة باللغة الانجليزية سابقا سيظهر الاسم كما ورد فيها.\\\"\\n\\n[JO-PASSPORT-APPLICATION#p1:L13-L13]\\n\\nونص السطر 12:\\n\\n> \\\"إنتباه: مسؤولية كتابة الاسم باللغة الانجليزية تقع على مقدم الطلب وتدقيقها من موظف القبول.\\\"\\n\\n[JO-PASSPORT-APPLICATION#p1:L12-L12]\\n\\n**القرار المتخذ:** الاسم الإنجليزي مُثبَّت سابقاً على البطاقة الذكية؛ ولذلك يُملأ كما ورد فيها حرفياً دون تعديل:\\n- الاسم الأول: **NOOR**\\n- اسم الأب: **SAMIR**\\n- اسم الجد: **RAED**\\n- اسم العائلة: **HADDAD**\\n\\nمصدر القيم الأربعة الأولى: بيانات الحالة (`english_name_as_previously_recorded`). مصدر HADDAD: إجابة صاحب المهمة الصريحة لأن الحقل كان `null` في البيانات.\\n\\nلو كان الاسم غير مثبت سابقاً لانطبق السطر 14:\\n\\n> \\\"في حال عدم تثبيت الاسم باللغة الانجليزية على الطلب سيتم تثبيت الاسم حسب القاموس الالكتروني المعتمد في الدائرة.\\\"\\n\\n[JO-PASSPORT-APPLICATION#p1:L14-L14]\\n\\n---\\n\\n## 2. الحقول الشرطية: فرع المرأة\\n\\nنص النموذج (السطر 15):\\n\\n> \\\"اذا كان صاحب الطلب سيدة\\\"\\n\\n[JO-PASSPORT-APPLICATION#p1:L15-L15]\\n\\n### 2أ. فرع \\\"غير متزوجة\\\" — **لا ينطبق**\\n\\nنص السطر 16:\\n\\n> \\\"التوقيع .......................................          اقر بان صاحبة العلاقة غير متزوجة وغير مرتبطة بأي عقد                                 غير متزوجة\\\"\\n\\n[JO-PASSPORT-APPLICATION#p1:L16-L16]\\n\\nصاحبة الطلب **متزوجة** (`marital_status: \\\"متزوجة\\\"` في بيانات الحالة)، لذا لا تُملأ هذه الخانة، ولا يُوضع توقيع فيها.\\n\\n### 2ب. فرع \\\"متزوجة — اسم الزوج الكامل\\\" — **ينطبق**\\n\\nنصوص السطور 17-21:\\n\\n> \\\"اسم الزوج الكامل\\\" / \\\"متزوجة\\\" / \\\"العائلة ... الجد ... الاب ... الاول\\\" / \\\"باللغة العربية\\\" / \\\"باللغة الانجليزية\\\"\\n\\n[JO-PASSPORT-APPLICATION#p1:L17-L21]\\n\\nيُملأ من بيانات الحالة (`husband`):\\n- **بالعربية:** مازن / فؤاد / أحمد / سالم\\n- **بالإنجليزية:** MAZEN / FUAD / AHMAD / SALEM\\n\\n### 2ج. فرع بطاقات الجسور — **لا ينطبق**\\n\\nنص السطر 22:\\n\\n> \\\"في حال كان صاحب العلاقة يحمل بطاقات جسور\\\"\\n\\n[JO-PASSPORT-APPLICATION#p1:L22-L22]\\n\\nالحالة: `bridge_card: null`، أي لا توجد بطاقة جسور. تُترك هذه الحقول فارغة.\\n\\n---\\n\\n## 3. بيانات مقدم الطلب\\n\\nنص السطر 24:\\n\\n> \\\"بيانات مقدم الطلب اذا قدم من غير حامله\\\"\\n\\n[JO-PASSPORT-APPLICATION#p1:L24-L24]\\n\\n**القرار:** صاحبة الطلب تقدمت بنفسها (`self_presented: true` في بيانات الحالة)، لذا تُترك هذه الحقول (الاسم والتوقيع، الرقم الوطني، القرابة) فارغة دون اصطناع.\\n\\n---\\n\\n## 4. نوع الطلب ومكتب التقديم\\n\\n- **نوع الطلب:** تجديد (من بيانات الحالة: `type: \\\"تجديد\\\"`).\\n- **مكتب تقديم الطلب:** الزرقاء (من بيانات الحالة: `office: \\\"الزرقاء\\\"`).\\n- **تاريخ الطلب:** 2026-11-08.\\n\\n---\\n\\n## 5. الحقول الخاصة بالموظفين\\n\\nالأسطر 28-34 من النموذج مخصصة للموظفين:\\n\\n> \\\"للاستعمال الموظفين\\\" / \\\"بيانات الجواز في حال التجديد\\\" / \\\"مشروحات موظف القبول\\\" / \\\"معلومات الجواز القديم\\\" / \\\"ختم الموظف وتوقيعه\\\" / \\\"أمين المكتب ... موظف الارشفة ... رقم الجواز الحالي ... رسوم الجواز ... موظف القبول\\\"\\n\\n[JO-PASSPORT-APPLICATION#p1:L28-L34]\\n\\nتُترك جميعها فارغة. لم تُقدَّم بيانات الجواز القديم في الحالة ولا رقم الجواز الحالي.\\n\\n---\\n\\n## 6. نواقص التقديم الموثقة\\n\\nاستناداً إلى متطلبات تجديد الجواز (JO-PASSPORT-RENEWAL#p1:L116-L124):\\n\\n| الوثيقة المطلوبة | الحالة |\\n|---|---|\\n| البطاقة الشخصية (ذكية) | الرقم الوطني متاح (9922000456) لكن صورة البطاقة غير مرفقة في الحالة |\\n| الجواز المراد تجديده | رقم الجواز القديم غير مذكور في بيانات الحالة |\\n| صورتان شخصيتان ملونتان | غير مرفقتين (الصور لا تُنشأ) |\\n| جواز السفر الأجنبي (إن وُجد) | غير منطبق — لا جنسية أخرى مذكورة |\\n| دفتر خدمة العلم | غير منطبق — المتقدمة أنثى |\\n\\nنص الشرط المرجعي [JO-PASSPORT-RENEWAL#p1:L110-L110]:\\n\\n> \\\"1. حضور صاحب العلاقة شخصياً لمن أتم 18 سنة\\\"\\n\\nصاحبة الطلب أتمت 18 سنة (مواليد 1992-04-17، الطلب 2026-11-08) وتقدمت بنفسها — الشرط متحقق.\\n\\nنص الشرط [JO-PASSPORT-RENEWAL#p1:L115-L115]:\\n\\n> \\\"6. يحق للزوجة تجديد جواز سفر لها دون موافقة زوجها.\\\"\\n\\nلا يُشترط تفويض من الزوج.\\n\\n---\\n\\n## 7. إشعار الخيالية\\n\\nجميع البيانات الواردة في هذا الطلب **خيالية تدريبية** أنشأها Sarj لأغراض تدريبية. لا تمثل شخصاً حقيقياً، ولا تُعدّ وثيقة رسمية أو موافقة حكومية، ولا يُستدل بها على تحديد هوية أو تجديد جواز سفر فعلي.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
              "workbooks": [],
              "pdfs": [
                {
                  "name": "passport_request.pdf",
                  "document_id": "JO-PASSPORT-APPLICATION",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        192.0,
                        116.0,
                        406.0,
                        136.0
                      ],
                      "text": "الزرقاء",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        417.0,
                        116.0,
                        549.0,
                        136.0
                      ],
                      "text": "تجديد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        168.5,
                        166.0,
                        271.0,
                        186.0
                      ],
                      "text": "الأردن",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        437.8,
                        166.0,
                        549.0,
                        186.0
                      ],
                      "text": "9922000456",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        404.5,
                        206.0,
                        549.0,
                        223.0
                      ],
                      "text": "نور",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        277.0,
                        206.0,
                        404.0,
                        223.0
                      ],
                      "text": "سمير",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        163.5,
                        206.0,
                        276.0,
                        223.0
                      ],
                      "text": "رائد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        43.0,
                        206.0,
                        163.0,
                        223.0
                      ],
                      "text": "الحداد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        404.5,
                        223.0,
                        549.0,
                        245.0
                      ],
                      "text": "NOOR",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        277.0,
                        223.0,
                        404.0,
                        245.0
                      ],
                      "text": "SAMIR",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        163.5,
                        223.0,
                        276.0,
                        245.0
                      ],
                      "text": "RAED",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        43.0,
                        223.0,
                        163.0,
                        245.0
                      ],
                      "text": "HADDAD",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        43.0,
                        266.0,
                        276.0,
                        288.0
                      ],
                      "text": "هالة كمال  /  HALA KAMAL",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        277.0,
                        266.0,
                        404.0,
                        288.0
                      ],
                      "text": "عمّان",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        43.0,
                        288.0,
                        163.0,
                        309.0
                      ],
                      "text": "17 / 04 / 1992",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        43.0,
                        395.0,
                        467.0,
                        416.0
                      ],
                      "text": "متزوجة",
                      "font_size": 10,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        372.5,
                        416.0,
                        467.0,
                        430.0
                      ],
                      "text": "مازن",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        277.0,
                        416.0,
                        372.0,
                        430.0
                      ],
                      "text": "فؤاد",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        163.5,
                        416.0,
                        276.0,
                        430.0
                      ],
                      "text": "أحمد",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        43.0,
                        416.0,
                        163.0,
                        430.0
                      ],
                      "text": "سالم",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        372.5,
                        430.0,
                        467.0,
                        451.0
                      ],
                      "text": "MAZEN",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        277.0,
                        430.0,
                        372.0,
                        451.0
                      ],
                      "text": "FUAD",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        163.5,
                        430.0,
                        276.0,
                        451.0
                      ],
                      "text": "AHMAD",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        43.0,
                        430.0,
                        163.0,
                        451.0
                      ],
                      "text": "SALEM",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        43.0,
                        596.0,
                        350.0,
                        616.0
                      ],
                      "text": "نور سمير رائد الحداد  /  0790006677",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        48.0,
                        700.0,
                        395.0,
                        716.0
                      ],
                      "text": "⬛ بيانات خيالية تدريبية — ليست وثيقة رسمية ولا تُقدَّم للجهات الحكومية",
                      "font_size": 9,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_ud5AONiSDWkSzKO6QSnPVh",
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
        "inputTokens": 108,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 56092,
    "cacheReadInputTokens": 56092,
    "cacheWriteInputTokenCount": 108,
    "cacheWriteInputTokens": 108,
    "inputTokens": 1,
    "outputTokens": 4708,
    "serverToolUsage": {},
    "totalTokens": 60909
  },
  "metrics": {
    "latencyMs": 39341
  }
}
```

### Model text, verbatim

لديّ كل ما أحتاجه. سأنشئ الآن كلا الملفين دفعة واحدة.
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
        "text": "لديّ كل ما أحتاجه. سأنشئ الآن كلا الملفين دفعة واحدة."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "passport-request-v1",
            "expected_revision": 0,
            "texts": "[\n  {\n    \"name\": \"review.md\",\n    \"content\": \"# مراجعة ملء طلب جواز السفر PASS-ALL-01\\n## بيانات تدريبية خيالية — ليست وثيقة رسمية\\n\\n---\\n\\n## 1. أساس التعامل مع الاسم الإنجليزي\\n\\nنص النموذج الأصلي (السطر 13 من الوثيقة JO-PASSPORT-APPLICATION):\\n\\n> \\\"اما اذا صاحب العلاقة حاصل على بطاقة ذكية او اية وثائق من الدائرة باللغة الانجليزية سابقا سيظهر الاسم كما ورد فيها.\\\"\\n\\n[JO-PASSPORT-APPLICATION#p1:L13-L13]\\n\\nونص السطر 12:\\n\\n> \\\"إنتباه: مسؤولية كتابة الاسم باللغة الانجليزية تقع على مقدم الطلب وتدقيقها من موظف القبول.\\\"\\n\\n[JO-PASSPORT-APPLICATION#p1:L12-L12]\\n\\n**القرار المتخذ:** الاسم الإنجليزي مُثبَّت سابقاً على البطاقة الذكية؛ ولذلك يُملأ كما ورد فيها حرفياً دون تعديل:\\n- الاسم الأول: **NOOR**\\n- اسم الأب: **SAMIR**\\n- اسم الجد: **RAED**\\n- اسم العائلة: **HADDAD**\\n\\nمصدر القيم الأربعة الأولى: بيانات الحالة (`english_name_as_previously_recorded`). مصدر HADDAD: إجابة صاحب المهمة الصريحة لأن الحقل كان `null` في البيانات.\\n\\nلو كان الاسم غير مثبت سابقاً لانطبق السطر 14:\\n\\n> \\\"في حال عدم تثبيت الاسم باللغة الانجليزية على الطلب سيتم تثبيت الاسم حسب القاموس الالكتروني المعتمد في الدائرة.\\\"\\n\\n[JO-PASSPORT-APPLICATION#p1:L14-L14]\\n\\n---\\n\\n## 2. الحقول الشرطية: فرع المرأة\\n\\nنص النموذج (السطر 15):\\n\\n> \\\"اذا كان صاحب الطلب سيدة\\\"\\n\\n[JO-PASSPORT-APPLICATION#p1:L15-L15]\\n\\n### 2أ. فرع \\\"غير متزوجة\\\" — **لا ينطبق**\\n\\nنص السطر 16:\\n\\n> \\\"التوقيع .......................................          اقر بان صاحبة العلاقة غير متزوجة وغير مرتبطة بأي عقد                                 غير متزوجة\\\"\\n\\n[JO-PASSPORT-APPLICATION#p1:L16-L16]\\n\\nصاحبة الطلب **متزوجة** (`marital_status: \\\"متزوجة\\\"` في بيانات الحالة)، لذا لا تُملأ هذه الخانة، ولا يُوضع توقيع فيها.\\n\\n### 2ب. فرع \\\"متزوجة — اسم الزوج الكامل\\\" — **ينطبق**\\n\\nنصوص السطور 17-21:\\n\\n> \\\"اسم الزوج الكامل\\\" / \\\"متزوجة\\\" / \\\"العائلة ... الجد ... الاب ... الاول\\\" / \\\"باللغة العربية\\\" / \\\"باللغة الانجليزية\\\"\\n\\n[JO-PASSPORT-APPLICATION#p1:L17-L21]\\n\\nيُملأ من بيانات الحالة (`husband`):\\n- **بالعربية:** مازن / فؤاد / أحمد / سالم\\n- **بالإنجليزية:** MAZEN / FUAD / AHMAD / SALEM\\n\\n### 2ج. فرع بطاقات الجسور — **لا ينطبق**\\n\\nنص السطر 22:\\n\\n> \\\"في حال كان صاحب العلاقة يحمل بطاقات جسور\\\"\\n\\n[JO-PASSPORT-APPLICATION#p1:L22-L22]\\n\\nالحالة: `bridge_card: null`، أي لا توجد بطاقة جسور. تُترك هذه الحقول فارغة.\\n\\n---\\n\\n## 3. بيانات مقدم الطلب\\n\\nنص السطر 24:\\n\\n> \\\"بيانات مقدم الطلب اذا قدم من غير حامله\\\"\\n\\n[JO-PASSPORT-APPLICATION#p1:L24-L24]\\n\\n**القرار:** صاحبة الطلب تقدمت بنفسها (`self_presented: true` في بيانات الحالة)، لذا تُترك هذه الحقول (الاسم والتوقيع، الرقم الوطني، القرابة) فارغة دون اصطناع.\\n\\n---\\n\\n## 4. نوع الطلب ومكتب التقديم\\n\\n- **نوع الطلب:** تجديد (من بيانات الحالة: `type: \\\"تجديد\\\"`).\\n- **مكتب تقديم الطلب:** الزرقاء (من بيانات الحالة: `office: \\\"الزرقاء\\\"`).\\n- **تاريخ الطلب:** 2026-11-08.\\n\\n---\\n\\n## 5. الحقول الخاصة بالموظفين\\n\\nالأسطر 28-34 من النموذج مخصصة للموظفين:\\n\\n> \\\"للاستعمال الموظفين\\\" / \\\"بيانات الجواز في حال التجديد\\\" / \\\"مشروحات موظف القبول\\\" / \\\"معلومات الجواز القديم\\\" / \\\"ختم الموظف وتوقيعه\\\" / \\\"أمين المكتب ... موظف الارشفة ... رقم الجواز الحالي ... رسوم الجواز ... موظف القبول\\\"\\n\\n[JO-PASSPORT-APPLICATION#p1:L28-L34]\\n\\nتُترك جميعها فارغة. لم تُقدَّم بيانات الجواز القديم في الحالة ولا رقم الجواز الحالي.\\n\\n---\\n\\n## 6. نواقص التقديم الموثقة\\n\\nاستناداً إلى متطلبات تجديد الجواز (JO-PASSPORT-RENEWAL#p1:L116-L124):\\n\\n| الوثيقة المطلوبة | الحالة |\\n|---|---|\\n| البطاقة الشخصية (ذكية) | الرقم الوطني متاح (9922000456) لكن صورة البطاقة غير مرفقة في الحالة |\\n| الجواز المراد تجديده | رقم الجواز القديم غير مذكور في بيانات الحالة |\\n| صورتان شخصيتان ملونتان | غير مرفقتين (الصور لا تُنشأ) |\\n| جواز السفر الأجنبي (إن وُجد) | غير منطبق — لا جنسية أخرى مذكورة |\\n| دفتر خدمة العلم | غير منطبق — المتقدمة أنثى |\\n\\nنص الشرط المرجعي [JO-PASSPORT-RENEWAL#p1:L110-L110]:\\n\\n> \\\"1. حضور صاحب العلاقة شخصياً لمن أتم 18 سنة\\\"\\n\\nصاحبة الطلب أتمت 18 سنة (مواليد 1992-04-17، الطلب 2026-11-08) وتقدمت بنفسها — الشرط متحقق.\\n\\nنص الشرط [JO-PASSPORT-RENEWAL#p1:L115-L115]:\\n\\n> \\\"6. يحق للزوجة تجديد جواز سفر لها دون موافقة زوجها.\\\"\\n\\nلا يُشترط تفويض من الزوج.\\n\\n---\\n\\n## 7. إشعار الخيالية\\n\\nجميع البيانات الواردة في هذا الطلب **خيالية تدريبية** أنشأها Sarj لأغراض تدريبية. لا تمثل شخصاً حقيقياً، ولا تُعدّ وثيقة رسمية أو موافقة حكومية، ولا يُستدل بها على تحديد هوية أو تجديد جواز سفر فعلي.\\n\"\n  }\n]\n<parameter name=\"copies\">[]",
            "workbooks": [],
            "pdfs": [
              {
                "name": "passport_request.pdf",
                "document_id": "JO-PASSPORT-APPLICATION",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      192.0,
                      116.0,
                      406.0,
                      136.0
                    ],
                    "text": "الزرقاء",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      417.0,
                      116.0,
                      549.0,
                      136.0
                    ],
                    "text": "تجديد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      168.5,
                      166.0,
                      271.0,
                      186.0
                    ],
                    "text": "الأردن",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      437.8,
                      166.0,
                      549.0,
                      186.0
                    ],
                    "text": "9922000456",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      404.5,
                      206.0,
                      549.0,
                      223.0
                    ],
                    "text": "نور",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      277.0,
                      206.0,
                      404.0,
                      223.0
                    ],
                    "text": "سمير",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      163.5,
                      206.0,
                      276.0,
                      223.0
                    ],
                    "text": "رائد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      43.0,
                      206.0,
                      163.0,
                      223.0
                    ],
                    "text": "الحداد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      404.5,
                      223.0,
                      549.0,
                      245.0
                    ],
                    "text": "NOOR",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      277.0,
                      223.0,
                      404.0,
                      245.0
                    ],
                    "text": "SAMIR",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      163.5,
                      223.0,
                      276.0,
                      245.0
                    ],
                    "text": "RAED",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      43.0,
                      223.0,
                      163.0,
                      245.0
                    ],
                    "text": "HADDAD",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      43.0,
                      266.0,
                      276.0,
                      288.0
                    ],
                    "text": "هالة كمال  /  HALA KAMAL",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      277.0,
                      266.0,
                      404.0,
                      288.0
                    ],
                    "text": "عمّان",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      43.0,
                      288.0,
                      163.0,
                      309.0
                    ],
                    "text": "17 / 04 / 1992",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      43.0,
                      395.0,
                      467.0,
                      416.0
                    ],
                    "text": "متزوجة",
                    "font_size": 10,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      372.5,
                      416.0,
                      467.0,
                      430.0
                    ],
                    "text": "مازن",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      277.0,
                      416.0,
                      372.0,
                      430.0
                    ],
                    "text": "فؤاد",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      163.5,
                      416.0,
                      276.0,
                      430.0
                    ],
                    "text": "أحمد",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      43.0,
                      416.0,
                      163.0,
                      430.0
                    ],
                    "text": "سالم",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      372.5,
                      430.0,
                      467.0,
                      451.0
                    ],
                    "text": "MAZEN",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      277.0,
                      430.0,
                      372.0,
                      451.0
                    ],
                    "text": "FUAD",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      163.5,
                      430.0,
                      276.0,
                      451.0
                    ],
                    "text": "AHMAD",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      43.0,
                      430.0,
                      163.0,
                      451.0
                    ],
                    "text": "SALEM",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      43.0,
                      596.0,
                      350.0,
                      616.0
                    ],
                    "text": "نور سمير رائد الحداد  /  0790006677",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      48.0,
                      700.0,
                      395.0,
                      716.0
                    ],
                    "text": "⬛ بيانات خيالية تدريبية — ليست وثيقة رسمية ولا تُقدَّم للجهات الحكومية",
                    "font_size": 9,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_ud5AONiSDWkSzKO6QSnPVh",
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
          "toolUseId": "tooluse_ud5AONiSDWkSzKO6QSnPVh",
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 60871,
    "output_tokens": 2645,
    "total_tokens": 63516,
    "provider_total_tokens": 63516,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 56200,
    "cache_write_input_tokens": 4670
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 19.615060223
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "يبدو أن هناك مشكلة في المعاملات. سأتحقق من الصفحات المتاحة ثم أعيد المحاولة مع تبسيط."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "passport-review-text-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "review.md",
                  "content": "# مراجعة ملء طلب جواز السفر PASS-ALL-01\n## بيانات تدريبية خيالية — ليست وثيقة رسمية\n\n---\n\n## 1. أساس التعامل مع الاسم الإنجليزي\n\nنص النموذج (السطر 13):\n\n> \"اما اذا صاحب العلاقة حاصل على بطاقة ذكية او اية وثائق من الدائرة باللغة الانجليزية سابقا سيظهر الاسم كما ورد فيها.\"\n[JO-PASSPORT-APPLICATION#p1:L13-L13]\n\nونص السطر 12:\n\n> \"إنتباه: مسؤولية كتابة الاسم باللغة الانجليزية تقع على مقدم الطلب وتدقيقها من موظف القبول.\"\n[JO-PASSPORT-APPLICATION#p1:L12-L12]\n\n**القرار:** الاسم الإنجليزي مثبت سابقاً على البطاقة الذكية فيُملأ حرفياً كما ورد:\n- الاسم الأول: NOOR\n- اسم الأب: SAMIR\n- اسم الجد: RAED\n- اسم العائلة: HADDAD (مُؤكَّد بسؤال صريح لصاحب المهمة إذ كان الحقل null في البيانات)\n\nلو كان غير مثبت لانطبق السطر 14:\n> \"في حال عدم تثبيت الاسم باللغة الانجليزية على الطلب سيتم تثبيت الاسم حسب القاموس الالكتروني المعتمد في الدائرة.\"\n[JO-PASSPORT-APPLICATION#p1:L14-L14]\n\n---\n\n## 2. الحقول الشرطية: فرع المرأة\n\nنص النموذج (السطر 15):\n> \"اذا كان صاحب الطلب سيدة\"\n[JO-PASSPORT-APPLICATION#p1:L15-L15]\n\n### 2أ. فرع \"غير متزوجة\" — لا ينطبق\n\n> \"التوقيع .......  اقر بان صاحبة العلاقة غير متزوجة وغير مرتبطة بأي عقد    غير متزوجة\"\n[JO-PASSPORT-APPLICATION#p1:L16-L16]\n\nصاحبة الطلب **متزوجة** (marital_status في بيانات الحالة)، فلا تُملأ هذه الخانة ولا يوضع توقيع فيها.\n\n### 2ب. فرع \"متزوجة — اسم الزوج الكامل\" — ينطبق\n\n> \"اسم الزوج الكامل\" / \"متزوجة\" / \"العائلة ... الجد ... الاب ... الاول\" / \"باللغة العربية\" / \"باللغة الانجليزية\"\n[JO-PASSPORT-APPLICATION#p1:L17-L21]\n\nيُملأ من بيانات الحالة (husband):\n- بالعربية: مازن / فؤاد / أحمد / سالم\n- بالإنجليزية: MAZEN / FUAD / AHMAD / SALEM\n\n### 2ج. فرع بطاقات الجسور — لا ينطبق\n\n> \"في حال كان صاحب العلاقة يحمل بطاقات جسور\"\n[JO-PASSPORT-APPLICATION#p1:L22-L22]\n\nالحالة: bridge_card = null → تُترك هذه الحقول فارغة.\n\n---\n\n## 3. بيانات مقدم الطلب\n\n> \"بيانات مقدم الطلب اذا قدم من غير حامله\"\n[JO-PASSPORT-APPLICATION#p1:L24-L24]\n\nصاحبة الطلب تقدمت بنفسها (self_presented = true) ← تُترك هذه الحقول فارغة.\n\n---\n\n## 4. نوع الطلب ومكتب التقديم\n\n- نوع الطلب: تجديد (application.type)\n- مكتب التقديم: الزرقاء (application.office)\n- تاريخ الطلب: 2026-11-08 (application.date)\n\n---\n\n## 5. حقول الموظفين — تُترك كلها فارغة\n\n> \"للاستعمال الموظفين\" / \"بيانات الجواز في حال التجديد\" / \"مشروحات موظف القبول\" / \"معلومات الجواز القديم\"\n> \"ختم الموظف وتوقيعه\" / \"أمين المكتب ... موظف الارشفة ... رقم الجواز الحالي ... رسوم الجواز ... موظف القبول\"\n[JO-PASSPORT-APPLICATION#p1:L28-L34]\n\nرقم الجواز الحالي/القديم غير متاح في بيانات الحالة. لا تُملأ هذه الخانات.\n\n---\n\n## 6. نواقص التقديم الموثقة\n\nاستناداً إلى متطلبات تجديد الجواز [JO-PASSPORT-RENEWAL#p1:L116-L124]:\n\n| الوثيقة المطلوبة | الحالة |\n|---|---|\n| البطاقة الشخصية | الرقم الوطني متاح (9922000456) لكن صورة البطاقة غير مرفقة |\n| الجواز المراد تجديده | رقم الجواز القديم غير مذكور في بيانات الحالة |\n| صورتان شخصيتان ملونتان | غير مرفقتين ولا تُنشآن |\n| جواز أجنبي | غير منطبق — لا جنسية أخرى |\n| دفتر خدمة العلم | غير منطبق — المتقدمة أنثى |\n\nشرط الحضور الشخصي [JO-PASSPORT-RENEWAL#p1:L110-L110]:\n> \"1. حضور صاحب العلاقة شخصياً لمن أتم 18 سنة\"\nمتحقق (ولادة 1992-04-17، طلب 2026-11-08، self_presented=true).\n\nعدم اشتراط موافقة الزوج [JO-PASSPORT-RENEWAL#p1:L115-L115]:\n> \"6. يحق للزوجة تجديد جواز سفر لها دون موافقة زوجها.\"\n\n---\n\n## 7. التوقيع والصورة الشخصية\n\nتُترك خانة التوقيع في السطرين 16 و27 فارغة — التوقيع يُضاف يدوياً في المكتب ولا يُنشأ اصطناعاً. الصورة الشخصية لا تُنشأ.\n\n> \"........................................رقم الهاتف ...   الاسم والتوقيع:\"\n[JO-PASSPORT-APPLICATION#p1:L27-L27]\n\nتم ملء رقم الهاتف (0790006677) والاسم الكامل في هذه الخانة دون توقيع.\n\n---\n\n## 8. إشعار الخيالية\n\nجميع البيانات الواردة في هذا الطلب خيالية تدريبية أنشأها Sarj لأغراض تدريبية فقط. لا تمثل شخصاً حقيقياً، ولا تُعدّ وثيقة رسمية أو موافقة حكومية، ولا يُستدل بها على تحديد هوية أو تجديد جواز سفر فعلي.\n"
                }
              ],
              "copies": [],
              "workbooks": [],
              "pdfs": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_z7ruiuXyzEIwQIU6ChS91v",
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
        "inputTokens": 4670,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 56200,
    "cacheReadInputTokens": 56200,
    "cacheWriteInputTokenCount": 4670,
    "cacheWriteInputTokens": 4670,
    "inputTokens": 1,
    "outputTokens": 2645,
    "serverToolUsage": {},
    "totalTokens": 63516
  },
  "metrics": {
    "latencyMs": 19146
  }
}
```

### Model text, verbatim

يبدو أن هناك مشكلة في المعاملات. سأتحقق من الصفحات المتاحة ثم أعيد المحاولة مع تبسيط.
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
        "text": "يبدو أن هناك مشكلة في المعاملات. سأتحقق من الصفحات المتاحة ثم أعيد المحاولة مع تبسيط."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "passport-review-text-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "review.md",
                "content": "# مراجعة ملء طلب جواز السفر PASS-ALL-01\n## بيانات تدريبية خيالية — ليست وثيقة رسمية\n\n---\n\n## 1. أساس التعامل مع الاسم الإنجليزي\n\nنص النموذج (السطر 13):\n\n> \"اما اذا صاحب العلاقة حاصل على بطاقة ذكية او اية وثائق من الدائرة باللغة الانجليزية سابقا سيظهر الاسم كما ورد فيها.\"\n[JO-PASSPORT-APPLICATION#p1:L13-L13]\n\nونص السطر 12:\n\n> \"إنتباه: مسؤولية كتابة الاسم باللغة الانجليزية تقع على مقدم الطلب وتدقيقها من موظف القبول.\"\n[JO-PASSPORT-APPLICATION#p1:L12-L12]\n\n**القرار:** الاسم الإنجليزي مثبت سابقاً على البطاقة الذكية فيُملأ حرفياً كما ورد:\n- الاسم الأول: NOOR\n- اسم الأب: SAMIR\n- اسم الجد: RAED\n- اسم العائلة: HADDAD (مُؤكَّد بسؤال صريح لصاحب المهمة إذ كان الحقل null في البيانات)\n\nلو كان غير مثبت لانطبق السطر 14:\n> \"في حال عدم تثبيت الاسم باللغة الانجليزية على الطلب سيتم تثبيت الاسم حسب القاموس الالكتروني المعتمد في الدائرة.\"\n[JO-PASSPORT-APPLICATION#p1:L14-L14]\n\n---\n\n## 2. الحقول الشرطية: فرع المرأة\n\nنص النموذج (السطر 15):\n> \"اذا كان صاحب الطلب سيدة\"\n[JO-PASSPORT-APPLICATION#p1:L15-L15]\n\n### 2أ. فرع \"غير متزوجة\" — لا ينطبق\n\n> \"التوقيع .......  اقر بان صاحبة العلاقة غير متزوجة وغير مرتبطة بأي عقد    غير متزوجة\"\n[JO-PASSPORT-APPLICATION#p1:L16-L16]\n\nصاحبة الطلب **متزوجة** (marital_status في بيانات الحالة)، فلا تُملأ هذه الخانة ولا يوضع توقيع فيها.\n\n### 2ب. فرع \"متزوجة — اسم الزوج الكامل\" — ينطبق\n\n> \"اسم الزوج الكامل\" / \"متزوجة\" / \"العائلة ... الجد ... الاب ... الاول\" / \"باللغة العربية\" / \"باللغة الانجليزية\"\n[JO-PASSPORT-APPLICATION#p1:L17-L21]\n\nيُملأ من بيانات الحالة (husband):\n- بالعربية: مازن / فؤاد / أحمد / سالم\n- بالإنجليزية: MAZEN / FUAD / AHMAD / SALEM\n\n### 2ج. فرع بطاقات الجسور — لا ينطبق\n\n> \"في حال كان صاحب العلاقة يحمل بطاقات جسور\"\n[JO-PASSPORT-APPLICATION#p1:L22-L22]\n\nالحالة: bridge_card = null → تُترك هذه الحقول فارغة.\n\n---\n\n## 3. بيانات مقدم الطلب\n\n> \"بيانات مقدم الطلب اذا قدم من غير حامله\"\n[JO-PASSPORT-APPLICATION#p1:L24-L24]\n\nصاحبة الطلب تقدمت بنفسها (self_presented = true) ← تُترك هذه الحقول فارغة.\n\n---\n\n## 4. نوع الطلب ومكتب التقديم\n\n- نوع الطلب: تجديد (application.type)\n- مكتب التقديم: الزرقاء (application.office)\n- تاريخ الطلب: 2026-11-08 (application.date)\n\n---\n\n## 5. حقول الموظفين — تُترك كلها فارغة\n\n> \"للاستعمال الموظفين\" / \"بيانات الجواز في حال التجديد\" / \"مشروحات موظف القبول\" / \"معلومات الجواز القديم\"\n> \"ختم الموظف وتوقيعه\" / \"أمين المكتب ... موظف الارشفة ... رقم الجواز الحالي ... رسوم الجواز ... موظف القبول\"\n[JO-PASSPORT-APPLICATION#p1:L28-L34]\n\nرقم الجواز الحالي/القديم غير متاح في بيانات الحالة. لا تُملأ هذه الخانات.\n\n---\n\n## 6. نواقص التقديم الموثقة\n\nاستناداً إلى متطلبات تجديد الجواز [JO-PASSPORT-RENEWAL#p1:L116-L124]:\n\n| الوثيقة المطلوبة | الحالة |\n|---|---|\n| البطاقة الشخصية | الرقم الوطني متاح (9922000456) لكن صورة البطاقة غير مرفقة |\n| الجواز المراد تجديده | رقم الجواز القديم غير مذكور في بيانات الحالة |\n| صورتان شخصيتان ملونتان | غير مرفقتين ولا تُنشآن |\n| جواز أجنبي | غير منطبق — لا جنسية أخرى |\n| دفتر خدمة العلم | غير منطبق — المتقدمة أنثى |\n\nشرط الحضور الشخصي [JO-PASSPORT-RENEWAL#p1:L110-L110]:\n> \"1. حضور صاحب العلاقة شخصياً لمن أتم 18 سنة\"\nمتحقق (ولادة 1992-04-17، طلب 2026-11-08، self_presented=true).\n\nعدم اشتراط موافقة الزوج [JO-PASSPORT-RENEWAL#p1:L115-L115]:\n> \"6. يحق للزوجة تجديد جواز سفر لها دون موافقة زوجها.\"\n\n---\n\n## 7. التوقيع والصورة الشخصية\n\nتُترك خانة التوقيع في السطرين 16 و27 فارغة — التوقيع يُضاف يدوياً في المكتب ولا يُنشأ اصطناعاً. الصورة الشخصية لا تُنشأ.\n\n> \"........................................رقم الهاتف ...   الاسم والتوقيع:\"\n[JO-PASSPORT-APPLICATION#p1:L27-L27]\n\nتم ملء رقم الهاتف (0790006677) والاسم الكامل في هذه الخانة دون توقيع.\n\n---\n\n## 8. إشعار الخيالية\n\nجميع البيانات الواردة في هذا الطلب خيالية تدريبية أنشأها Sarj لأغراض تدريبية فقط. لا تمثل شخصاً حقيقياً، ولا تُعدّ وثيقة رسمية أو موافقة حكومية، ولا يُستدل بها على تحديد هوية أو تجديد جواز سفر فعلي.\n"
              }
            ],
            "copies": [],
            "workbooks": [],
            "pdfs": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_z7ruiuXyzEIwQIU6ChS91v",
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
          "toolUseId": "tooluse_z7ruiuXyzEIwQIU6ChS91v",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "6261dbe043fef0f47acf7a35977aef5ec933d28df65a278b977772fc14ce6cac",
                    "bytes": 5878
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 70669,
    "output_tokens": 1430,
    "total_tokens": 72099,
    "provider_total_tokens": 72099,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 60870,
    "cache_write_input_tokens": 9798
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 11.69028950900065
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ملف review.md حُفظ. الآن سأنشئ ملف passport_request.pdf."
        },
        {
          "toolUse": {
            "input": {
              "copies": [],
              "expected_revision": 1,
              "request_id": "passport-pdf-v1",
              "texts": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "JO-PASSPORT-APPLICATION",
                  "name": "passport_request.pdf",
                  "widgets": [],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        192.0,
                        116.2,
                        406.3,
                        135.5
                      ],
                      "text": "الزرقاء",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        417.1,
                        116.2,
                        549.1,
                        135.5
                      ],
                      "text": "تجديد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        168.5,
                        166.3,
                        271.1,
                        185.7
                      ],
                      "text": "الأردن",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        437.9,
                        166.3,
                        549.1,
                        185.7
                      ],
                      "text": "9922000456",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        404.5,
                        205.9,
                        549.1,
                        223.2
                      ],
                      "text": "نور",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        277.0,
                        205.9,
                        404.5,
                        223.2
                      ],
                      "text": "سمير",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        163.3,
                        205.9,
                        277.0,
                        223.2
                      ],
                      "text": "رائد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        43.0,
                        205.9,
                        163.3,
                        223.2
                      ],
                      "text": "الحداد",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        404.5,
                        223.2,
                        549.1,
                        245.3
                      ],
                      "text": "NOOR",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        277.0,
                        223.2,
                        404.5,
                        245.3
                      ],
                      "text": "SAMIR",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        163.3,
                        223.2,
                        277.0,
                        245.3
                      ],
                      "text": "RAED",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        43.0,
                        223.2,
                        163.3,
                        245.3
                      ],
                      "text": "HADDAD",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        43.0,
                        266.4,
                        276.8,
                        287.3
                      ],
                      "text": "هالة كمال  /  HALA KAMAL",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        277.0,
                        266.4,
                        404.5,
                        287.3
                      ],
                      "text": "عمّان",
                      "font_size": 10,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        43.0,
                        287.8,
                        163.3,
                        309.2
                      ],
                      "text": "17 / 04 / 1992",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        468.2,
                        370.1,
                        554.3,
                        394.9
                      ],
                      "text": "✓",
                      "font_size": 12,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        372.5,
                        415.7,
                        467.7,
                        429.5
                      ],
                      "text": "مازن",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        277.0,
                        415.7,
                        372.5,
                        429.5
                      ],
                      "text": "فؤاد",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        163.3,
                        415.7,
                        277.0,
                        429.5
                      ],
                      "text": "أحمد",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        43.0,
                        415.7,
                        163.3,
                        429.5
                      ],
                      "text": "سالم",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        372.5,
                        430.0,
                        467.7,
                        451.0
                      ],
                      "text": "MAZEN",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        277.0,
                        430.0,
                        372.5,
                        451.0
                      ],
                      "text": "FUAD",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        163.3,
                        430.0,
                        277.0,
                        451.0
                      ],
                      "text": "AHMAD",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        43.0,
                        430.0,
                        163.3,
                        451.0
                      ],
                      "text": "SALEM",
                      "font_size": 9,
                      "align": "center"
                    },
                    {
                      "page": 1,
                      "rect": [
                        48.0,
                        596.0,
                        400.0,
                        615.5
                      ],
                      "text": "نور سمير رائد الحداد  /  0790006677",
                      "font_size": 9,
                      "align": "right"
                    },
                    {
                      "page": 1,
                      "rect": [
                        48.0,
                        698.5,
                        395.0,
                        712.0
                      ],
                      "text": "⬛ بيانات خيالية تدريبية — ليست وثيقة رسمية ولا تُقدَّم للجهات الحكومية",
                      "font_size": 8,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_NTEQuRfrcMq2asiMRpKoRZ",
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
        "inputTokens": 9798,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 60870,
    "cacheReadInputTokens": 60870,
    "cacheWriteInputTokenCount": 9798,
    "cacheWriteInputTokens": 9798,
    "inputTokens": 1,
    "outputTokens": 1430,
    "serverToolUsage": {},
    "totalTokens": 72099
  },
  "metrics": {
    "latencyMs": 10786
  }
}
```

### Model text, verbatim

ملف review.md حُفظ. الآن سأنشئ ملف passport_request.pdf.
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
        "text": "ملف review.md حُفظ. الآن سأنشئ ملف passport_request.pdf."
      },
      {
        "toolUse": {
          "input": {
            "copies": [],
            "expected_revision": 1,
            "request_id": "passport-pdf-v1",
            "texts": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "JO-PASSPORT-APPLICATION",
                "name": "passport_request.pdf",
                "widgets": [],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      192.0,
                      116.2,
                      406.3,
                      135.5
                    ],
                    "text": "الزرقاء",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      417.1,
                      116.2,
                      549.1,
                      135.5
                    ],
                    "text": "تجديد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      168.5,
                      166.3,
                      271.1,
                      185.7
                    ],
                    "text": "الأردن",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      437.9,
                      166.3,
                      549.1,
                      185.7
                    ],
                    "text": "9922000456",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      404.5,
                      205.9,
                      549.1,
                      223.2
                    ],
                    "text": "نور",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      277.0,
                      205.9,
                      404.5,
                      223.2
                    ],
                    "text": "سمير",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      163.3,
                      205.9,
                      277.0,
                      223.2
                    ],
                    "text": "رائد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      43.0,
                      205.9,
                      163.3,
                      223.2
                    ],
                    "text": "الحداد",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      404.5,
                      223.2,
                      549.1,
                      245.3
                    ],
                    "text": "NOOR",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      277.0,
                      223.2,
                      404.5,
                      245.3
                    ],
                    "text": "SAMIR",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      163.3,
                      223.2,
                      277.0,
                      245.3
                    ],
                    "text": "RAED",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      43.0,
                      223.2,
                      163.3,
                      245.3
                    ],
                    "text": "HADDAD",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      43.0,
                      266.4,
                      276.8,
                      287.3
                    ],
                    "text": "هالة كمال  /  HALA KAMAL",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      277.0,
                      266.4,
                      404.5,
                      287.3
                    ],
                    "text": "عمّان",
                    "font_size": 10,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      43.0,
                      287.8,
                      163.3,
                      309.2
                    ],
                    "text": "17 / 04 / 1992",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      468.2,
                      370.1,
                      554.3,
                      394.9
                    ],
                    "text": "✓",
                    "font_size": 12,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      372.5,
                      415.7,
                      467.7,
                      429.5
                    ],
                    "text": "مازن",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      277.0,
                      415.7,
                      372.5,
                      429.5
                    ],
                    "text": "فؤاد",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      163.3,
                      415.7,
                      277.0,
                      429.5
                    ],
                    "text": "أحمد",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      43.0,
                      415.7,
                      163.3,
                      429.5
                    ],
                    "text": "سالم",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      372.5,
                      430.0,
                      467.7,
                      451.0
                    ],
                    "text": "MAZEN",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      277.0,
                      430.0,
                      372.5,
                      451.0
                    ],
                    "text": "FUAD",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      163.3,
                      430.0,
                      277.0,
                      451.0
                    ],
                    "text": "AHMAD",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      43.0,
                      430.0,
                      163.3,
                      451.0
                    ],
                    "text": "SALEM",
                    "font_size": 9,
                    "align": "center"
                  },
                  {
                    "page": 1,
                    "rect": [
                      48.0,
                      596.0,
                      400.0,
                      615.5
                    ],
                    "text": "نور سمير رائد الحداد  /  0790006677",
                    "font_size": 9,
                    "align": "right"
                  },
                  {
                    "page": 1,
                    "rect": [
                      48.0,
                      698.5,
                      395.0,
                      712.0
                    ],
                    "text": "⬛ بيانات خيالية تدريبية — ليست وثيقة رسمية ولا تُقدَّم للجهات الحكومية",
                    "font_size": 8,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_NTEQuRfrcMq2asiMRpKoRZ",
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
          "toolUseId": "tooluse_NTEQuRfrcMq2asiMRpKoRZ",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/passport_request.pdf",
                    "sha256": "d1c250fda21f4bea228a1b026ca5fb4ab45b29704fc946affb382b308db28471",
                    "bytes": 2523663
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 72805,
    "output_tokens": 132,
    "total_tokens": 72937,
    "provider_total_tokens": 72937,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 70668,
    "cache_write_input_tokens": 2136
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0137633980002647
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "كلا الملفين محفوظان. سأفحص الآن PDF المحفوظ للتحقق من صحة التسجيل."
        },
        {
          "toolUse": {
            "input": {
              "identifier": "bundle/revision-2/passport_request.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_gptTgkO8RRkultwidSPYjQ",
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
        "inputTokens": 2136,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 70668,
    "cacheReadInputTokens": 70668,
    "cacheWriteInputTokenCount": 2136,
    "cacheWriteInputTokens": 2136,
    "inputTokens": 1,
    "outputTokens": 132,
    "serverToolUsage": {},
    "totalTokens": 72937
  },
  "metrics": {
    "latencyMs": 1613
  }
}
```

### Model text, verbatim

كلا الملفين محفوظان. سأفحص الآن PDF المحفوظ للتحقق من صحة التسجيل.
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
        "text": "كلا الملفين محفوظان. سأفحص الآن PDF المحفوظ للتحقق من صحة التسجيل."
      },
      {
        "toolUse": {
          "input": {
            "identifier": "bundle/revision-2/passport_request.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_gptTgkO8RRkultwidSPYjQ",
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
          "toolUseId": "tooluse_gptTgkO8RRkultwidSPYjQ",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.3200073242188, \"height\": 841.9199829101562, \"widgets\": [], \"text_lines\": [{\"text\": \"   \", \"rect\": [505.6600036621094, 72.10798645019531, 514.6600341796875, 85.3919906616211]}, {\"text\": \" \", \"rect\": [500.1400146484375, 72.10798645019531, 503.1400146484375, 85.3919906616211]}, {\"text\": \" \", \"rect\": [509.1400146484375, 85.92799377441406, 512.1400146484375, 99.21199798583984]}, {\"text\": \"                                                                    \", \"rect\": [345.19000244140625, 99.72798156738281, 549.219970703125, 113.0119857788086]}, {\"text\": \" \", \"rect\": [339.6700134277344, 99.72798156738281, 342.6700134277344, 113.0119857788086]}, {\"text\": \" \", \"rect\": [98.66400146484375, 114.07962799072266, 102.65399932861328, 131.74734497070312]}, {\"text\": \" \", \"rect\": [98.66400146484375, 132.43960571289062, 102.65399932861328, 150.10733032226562]}, {\"text\": \" \", \"rect\": [332.3500061035156, 137.83963012695312, 336.3399963378906, 155.50735473632812]}, {\"text\": \"  \", \"rect\": [301.1300048828125, 150.2423553466797, 302.02001953125, 152.50064086914062]}, {\"text\": \" \", \"rect\": [295.489990234375, 150.2423553466797, 296.0, 152.50064086914062]}, {\"text\": \" \", \"rect\": [548.0399780273438, 152.41281127929688, 548.6866455078125, 155.80532836914062]}, {\"text\": \" \", \"rect\": [548.0399780273438, 155.65280151367188, 548.6866455078125, 159.04531860351562]}, {\"text\": \" \", \"rect\": [548.0399780273438, 159.01278686523438, 548.6866455078125, 162.40530395507812]}, {\"text\": \" \", \"rect\": [548.0399780273438, 162.37277221679688, 548.6866455078125, 165.76528930664062]}, {\"text\": \"الرقم الوطني \", \"rect\": [469.8999938964844, 166.33999633789062, 520.864013671875, 186.29600524902344]}, {\"text\": \" مكان تواجد صاحب العالقة \", \"rect\": [169.33999633789062, 166.33999633789062, 430.9839782714844, 186.29600524902344]}, {\"text\": \" \", \"rect\": [157.6999969482422, 166.33999633789062, 161.50399780273438, 186.29600524902344]}, {\"text\": \" اإلسم الكامل باللغة / العربية\", \"rect\": [437.6199951171875, 186.13998413085938, 549.1240234375, 206.0959930419922]}, {\"text\": \"اإلنجليزية \", \"rect\": [397.0299987792969, 186.13998413085938, 437.6380920410156, 206.0959930419922]}, {\"text\": \" \", \"rect\": [390.9100036621094, 186.13998413085938, 394.7139892578125, 206.0959930419922]}, {\"text\": \"االسم االول /\", \"rect\": [468.94000244140625, 206.40797424316406, 517.6119995117188, 219.6919708251953]}, {\"text\": \" First\", \"rect\": [441.3399963378906, 206.40797424316406, 468.8680114746094, 219.6919708251953]}, {\"text\": \" األب  /\", \"rect\": [345.07000732421875, 206.40797424316406, 438.2200012207031, 219.6919708251953]}, {\"text\": \"Father\", \"rect\": [310.3900146484375, 206.40797424316406, 344.9740295410156, 219.6919708251953]}, {\"text\": \" الجد  /\", \"rect\": [240.0500030517578, 206.40797424316406, 307.2699890136719, 219.6919708251953]}, {\"text\": \"Grandfather\", \"rect\": [174.74000549316406, 206.40797424316406, 240.02000427246094, 219.6919708251953]}, {\"text\": \" العائلة  /\", \"rect\": [104.41999816894531, 206.40797424316406, 171.6199951171875, 219.6919708251953]}, {\"text\": \"Family\", \"rect\": [68.42400360107422, 206.40797424316406, 104.40000915527344, 219.6919708251953]}, {\"text\": \" \", \"rect\": [62.30400085449219, 206.40797424316406, 65.30400085449219, 219.6919708251953]}, {\"text\": \" \", \"rect\": [473.3800048828125, 227.64796447753906, 476.3800048828125, 240.9319610595703]}, {\"text\": \" \", \"rect\": [334.3900146484375, 224.04798889160156, 337.3900146484375, 237.3319854736328]}, {\"text\": \" \", \"rect\": [213.88999938964844, 227.64796447753906, 216.88999938964844, 240.9319610595703]}, {\"text\": \" \", \"rect\": [151.6999969482422, 224.04798889160156, 154.6999969482422, 237.3319854736328]}, {\"text\": \" \", \"rect\": [473.3800048828125, 249.03797912597656, 476.3800048828125, 262.3219909667969]}, {\"text\": \" \", \"rect\": [334.3900146484375, 249.03797912597656, 337.3900146484375, 262.3219909667969]}, {\"text\": \" \", \"rect\": [213.88999938964844, 249.03797912597656, 216.88999938964844, 262.3219909667969]}, {\"text\": \" \", \"rect\": [151.6999969482422, 245.67799377441406, 154.6999969482422, 258.9620056152344]}, {\"text\": \"اسم األم باللغة العربية / االنجليزية \", \"rect\": [408.19000244140625, 270.3979797363281, 544.5759887695312, 283.6819763183594]}, {\"text\": \" \", \"rect\": [392.8299865722656, 270.3979797363281, 395.8299865722656, 283.6819763183594]}, {\"text\": \" \", \"rect\": [265.1300048828125, 270.3979797363281, 268.1300048828125, 283.6819763183594]}, {\"text\": \"مكان الوالدة \", \"rect\": [450.1000061035156, 291.9980163574219, 502.6960144042969, 305.2820129394531]}, {\"text\": \" تاريخ الوالدة \", \"rect\": [189.2899932861328, 291.9980163574219, 337.3900146484375, 305.2820129394531]}, {\"text\": \" \", \"rect\": [151.6999969482422, 288.1579895019531, 154.6999969482422, 301.4419860839844]}, {\"text\": \"إ\", \"rect\": [546.5999755859375, 309.9980163574219, 549.2039794921875, 323.2820129394531]}, {\"text\": \"نتباه: \", \"rect\": [523.5399780273438, 309.9980163574219, 546.6160888671875, 323.2820129394531]}, {\"text\": \".مسؤولية كتابة االسم باللغة االنجليزية تقع على مقدم الطلب وتدقيقها من موظف القبول \", \"rect\": [241.97000122070312, 311.8156433105469, 523.192626953125, 322.84136962890625]}, {\"text\": \"         \", \"rect\": [526.5399780273438, 323.81561279296875, 549.1901245117188, 334.8413391113281]}, {\"text\": \" اما اذا صاحب العالقة \", \"rect\": [455.3800048828125, 323.81561279296875, 526.53564453125, 334.8413391113281]}, {\"text\": \".حاصل على بطاقة ذكية او اية وثائق من الدائرة باللغة االنجليزية سابقا سيظهر االسم كما ورد فيها \", \"rect\": [137.77999877929688, 322.85333251953125, 454.8410339355469, 335.0746154785156]}, {\"text\": \"         \", \"rect\": [526.5399780273438, 335.33563232421875, 549.1901245117188, 346.3613586425781]}, {\"text\": \".في حال عدم تثبيت االسم باللغة االنجليزية على الطلب سيتم تثبيت االسم حسب القاموس االلكتروني المعتمد في الدائرة \", \"rect\": [147.74000549316406, 333.51800537109375, 525.995361328125, 346.802001953125]}, {\"text\": \" \", \"rect\": [548.0399780273438, 346.9523620605469, 548.5499877929688, 349.21063232421875]}, {\"text\": \" اذا كان صاحب الطلب سيدة \", \"rect\": [433.8999938964844, 349.72998046875, 549.1600341796875, 369.68597412109375]}, {\"text\": \"غير متزوجة \", \"rect\": [481.17999267578125, 375.99798583984375, 535.2880249023438, 389.281982421875]}, {\"text\": \" اقر بان صاحبة العالقة غير متزوجة وغير مرتبطة بأي عقد          التوقيع.......................................\", \"rect\": [48.0, 375.99798583984375, 448.5202941894531, 389.281982421875]}, {\"text\": \"متزوجة اسم الزوج الكامل \", \"rect\": [216.52999877929688, 395.3299865722656, 526.3599853515625, 419.1820068359375]}, {\"text\": \"االول االب الجد العائلة \", \"rect\": [85.10399627685547, 416.0979919433594, 429.72998046875, 429.3819885253906]}, {\"text\": \"باللغة العربية \", \"rect\": [479.9800109863281, 433.7380065917969, 536.4640502929688, 447.0220031738281]}, {\"text\": \" \", \"rect\": [414.07000732421875, 430.37799072265625, 417.07000732421875, 443.6619873046875]}, {\"text\": \" \", \"rect\": [318.42999267578125, 430.37799072265625, 321.42999267578125, 443.6619873046875]}, {\"text\": \" \", \"rect\": [213.88999938964844, 430.37799072265625, 216.88999938964844, 443.6619873046875]}, {\"text\": \" \", \"rect\": [96.86399841308594, 430.37799072265625, 99.86399841308594, 443.6619873046875]}, {\"text\": \"باللغة االنجليزية \", \"rect\": [474.4599914550781, 454.8580017089844, 541.9719848632812, 468.1419982910156]}, {\"text\": \" \", \"rect\": [414.07000732421875, 451.37799072265625, 417.07000732421875, 464.6619873046875]}, {\"text\": \" \", \"rect\": [318.42999267578125, 451.37799072265625, 321.42999267578125, 464.6619873046875]}, {\"text\": \" \", \"rect\": [213.88999938964844, 451.37799072265625, 216.88999938964844, 464.6619873046875]}, {\"text\": \" \", \"rect\": [96.86399841308594, 451.37799072265625, 99.86399841308594, 464.6619873046875]}, {\"text\": \" في حال كان صاحب العالقة يحمل بطاقات جسور \", \"rect\": [352.2699890136719, 472.3899841308594, 549.1539916992188, 492.3459777832031]}, {\"text\": \"نوع البطاقة \", \"rect\": [387.30999755859375, 493.13800048828125, 437.9500427246094, 506.4219970703125]}, {\"text\": \" رمز البطاقة ورقمها \", \"rect\": [112.94000244140625, 493.13800048828125, 197.2519989013672, 506.4219970703125]}, {\"text\": \" \", \"rect\": [543.1199951171875, 507.4179992675781, 546.1199951171875, 520.7019653320312]}, {\"text\": \" \", \"rect\": [265.1300048828125, 507.4179992675781, 268.1300048828125, 520.7019653320312]}, {\"text\": \" \", \"rect\": [548.0399780273438, 529.13232421875, 548.5499877929688, 531.3905639648438]}, {\"text\": \"ب يانات مقدم الطلب اذا قدم من غير حامله \", \"rect\": [212.57000732421875, 532.2579345703125, 375.322021484375, 545.5419311523438]}, {\"text\": \"القرابة الرقم الوطني \", \"rect\": [315.6700134277344, 546.657958984375, 497.81207275390625, 559.9419555664062]}, {\"text\": \" االسم والتوقيع \", \"rect\": [123.0199966430664, 546.657958984375, 187.1600341796875, 559.9419555664062]}, {\"text\": \" \", \"rect\": [543.1199951171875, 560.93798828125, 546.1199951171875, 574.2219848632812]}, {\"text\": \" \", \"rect\": [404.1099853515625, 560.93798828125, 407.1099853515625, 574.2219848632812]}, {\"text\": \" \", \"rect\": [265.1300048828125, 560.93798828125, 268.1300048828125, 574.2219848632812]}, {\"text\": \" اقر انا الموقع اعاله بان المعلومات صحيحة وبعكس ذلك اتحمل المسؤولية \", \"rect\": [303.30999755859375, 578.8671875, 548.9542236328125, 595.4306640625]}, {\"text\": \"................................................. االسم والتوقيع :      ........................................   رقم الهاتف. \", \"rect\": [48.959999084472656, 595.5399780273438, 540.8638305664062, 615.4959716796875]}, {\"text\": \"   الستعمال الموظفين \", \"rect\": [238.49000549316406, 626.2303466796875, 340.9373779296875, 641.7726440429688]}, {\"text\": \"  بيانات الجواز في حال التجديد \", \"rect\": [230.57000732421875, 642.68798828125, 354.2300720214844, 655.9719848632812]}, {\"text\": \" معلومات الجواز القديم \", \"rect\": [427.7799987792969, 657.0879516601562, 521.8599853515625, 670.3719482421875]}, {\"text\": \" مشروحات موظف القبول \", \"rect\": [166.82000732421875, 657.0879516601562, 270.7400207519531, 670.3719482421875]}, {\"text\": \" \", \"rect\": [542.6400146484375, 671.3679809570312, 545.6400146484375, 684.6519775390625]}, {\"text\": \" \", \"rect\": [542.6400146484375, 685.16796875, 545.6400146484375, 698.4519653320312]}, {\"text\": \" \", \"rect\": [542.6400146484375, 698.9679565429688, 545.6400146484375, 712.251953125]}, {\"text\": \" \", \"rect\": [542.6400146484375, 712.7679443359375, 545.6400146484375, 726.0519409179688]}, {\"text\": \" \", \"rect\": [543.1199951171875, 726.5679931640625, 546.1199951171875, 739.8519897460938]}, {\"text\": \" \", \"rect\": [392.2300109863281, 671.3679809570312, 395.2300109863281, 684.6519775390625]}, {\"text\": \"....................................................................................................................\", \"rect\": [50.7599983215332, 685.16796875, 398.760009765625, 698.4519653320312]}, {\"text\": \" \", \"rect\": [44.15999984741211, 685.16796875, 47.15999984741211, 698.4519653320312]}, {\"text\": \" \", \"rect\": [392.2300109863281, 698.9679565429688, 395.2300109863281, 712.251953125]}, {\"text\": \"...................................................................................................................\", \"rect\": [53.7599983215332, 712.7679443359375, 398.760009765625, 726.0519409179688]}, {\"text\": \" \", \"rect\": [47.63999938964844, 712.7679443359375, 50.63999938964844, 726.0519409179688]}, {\"text\": \" ختم الموظف وتوقيعه \", \"rect\": [248.69000244140625, 742.5479736328125, 339.1700744628906, 755.8319702148438]}, {\"text\": \" موظف القبول رسوم الجواز \", \"rect\": [363.7900085449219, 756.8279418945312, 528.159912109375, 770.1119384765625]}, {\"text\": \" رقم الجواز الحالي \", \"rect\": [247.49000549316406, 756.8279418945312, 324.8780517578125, 770.1119384765625]}, {\"text\": \" موظف االرشفة \", \"rect\": [149.66000366210938, 756.8279418945312, 217.26800537109375, 770.1119384765625]}, {\"text\": \" أمين المكتب \", \"rect\": [56.63999938964844, 756.8279418945312, 111.79200744628906, 770.1119384765625]}, {\"text\": \" \", \"rect\": [542.6400146484375, 771.1079711914062, 545.6400146484375, 784.3919677734375]}, {\"text\": \" \", \"rect\": [542.6400146484375, 784.907958984375, 545.6400146484375, 798.1919555664062]}, {\"text\": \" \", \"rect\": [542.6400146484375, 798.7079467773438, 545.6400146484375, 811.991943359375]}, {\"text\": \" \", \"rect\": [543.1199951171875, 812.5079956054688, 546.1199951171875, 825.7919921875]}, {\"text\": \" \", \"rect\": [438.1000061035156, 771.1079711914062, 441.1000061035156, 784.3919677734375]}, {\"text\": \" \", \"rect\": [328.8699951171875, 771.1079711914062, 331.8699951171875, 784.3919677734375]}, {\"text\": \" \", \"rect\": [229.61000061035156, 771.1079711914062, 232.61000061035156, 784.3919677734375]}, {\"text\": \" \", \"rect\": [123.37999725341797, 771.1079711914062, 126.37999725341797, 784.3919677734375]}, {\"text\": \" \", \"rect\": [543.719970703125, 826.8056030273438, 546.2099609375, 837.8313598632812]}, {\"text\": \"مكتب  تقديم الطلب \", \"rect\": [440.6199951171875, 116.17996215820312, 519.6039428710938, 136.13597106933594]}, {\"text\": \" \", \"rect\": [293.2099914550781, 116.17996215820312, 297.01397705078125, 136.13597106933594]}, {\"text\": \"المملكة األردنية الهاشمية \", \"rect\": [413.1099853515625, 17.16000747680664, 516.2861938476562, 37.11600875854492]}, {\"text\": \"وزارة الداخلية \", \"rect\": [460.17999267578125, 37.07999038696289, 516.4359741210938, 57.03599166870117]}, {\"text\": \"دائرة األحوال المدنية والجوازات \", \"rect\": [395.4700012207031, 56.99997329711914, 516.3699951171875, 76.95597076416016]}, {\"text\": \" : رقم النموذجPASS-ALL-01\", \"rect\": [52.68000030517578, 18.227983474731445, 183.02000427246094, 31.511981964111328]}, {\"text\": \" \", \"rect\": [46.08000183105469, 18.227983474731445, 49.08000183105469, 31.511981964111328]}, {\"text\": \"............. نوع طلب جواز سفر \", \"rect\": [209.69000244140625, 73.2127685546875, 366.6407165527344, 96.56128692626953]}, {\"text\": \" بيانات صاحب\", \"rect\": [488.260009765625, 141.2071990966797, 549.9366455078125, 162.75967407226562]}, {\"text\": \"العالقة \", \"rect\": [455.260009765625, 141.2071990966797, 488.3204650878906, 162.75967407226562]}, {\"text\": \"اﻟﺰرﻗﺎء\", \"rect\": [284.7523193359375, 116.92005920410156, 313.4923095703125, 128.55006408691406]}, {\"text\": \"ﺗﺠﺪﻳﺪ\", \"rect\": [471.8265686035156, 116.92005920410156, 494.3565673828125, 128.55006408691406]}, {\"text\": \"اﻷردن9922000456\", \"rect\": [208.48284912109375, 167.0480194091797, 522.109619140625, 177.51502990722656]}, {\"text\": \"ﻧﻮر\", \"rect\": [470.3959655761719, 206.62001037597656, 483.1859436035156, 218.25001525878906]}, {\"text\": \"ﺳﻤﻴﺮ\", \"rect\": [329.3787536621094, 206.62001037597656, 352.0887451171875, 218.25001525878906]}, {\"text\": \"راﺋﺪ\", \"rect\": [212.31069946289062, 206.62001037597656, 227.96072387695312, 218.25001525878906]}, {\"text\": \"اﻟﺤﺪاد\", \"rect\": [90.73204803466797, 206.62001037597656, 115.52204895019531, 218.25001525878906]}, {\"text\": \"NOOR\", \"rect\": [461.714599609375, 223.91998291015625, 491.8746337890625, 235.54998779296875]}, {\"text\": \"SAMIR\", \"rect\": [324.80035400390625, 223.91998291015625, 356.67034912109375, 235.54998779296875]}, {\"text\": \"RAED\", \"rect\": [206.44888305664062, 223.91998291015625, 233.82888793945312, 235.54998779296875]}, {\"text\": \"HADDAD\", \"rect\": [81.08708190917969, 223.91998291015625, 125.19707489013672, 235.54998779296875]}, {\"text\": \"ﻫﺎﻟﺔ ﻛﻤﺎل / HALA KAMALﻋﻤّﺎن\", \"rect\": [108.1807632446289, 267.1199951171875, 351.8125305175781, 280.458984375]}, {\"text\": \"17 / 04 / 1992\", \"rect\": [71.4917984008789, 288.54803466796875, 134.74378967285156, 299.0150146484375]}, {\"text\": \"✓\", \"rect\": [506.22265625, 370.7640075683594, 516.2666625976562, 384.7200012207031]}, {\"text\": \"ﻣﺎزن\", \"rect\": [410.8225402832031, 416.4480285644531, 429.3535461425781, 426.9150085449219]}, {\"text\": \"ﻓﺆاد\", \"rect\": [317.0087585449219, 416.4480285644531, 332.4797668457031, 426.9150085449219]}, {\"text\": \"أﺣﻤﺪ\", \"rect\": [211.1471710205078, 416.4480285644531, 229.13816833496094, 426.9150085449219]}, {\"text\": \"ﺳﺎﻟﻢ\", \"rect\": [93.62359619140625, 416.4480285644531, 112.64960479736328, 426.9150085449219]}, {\"text\": \"MAZEN\", \"rect\": [403.8468322753906, 430.7480163574219, 436.3368225097656, 441.2149963378906]}, {\"text\": \"FUAD\", \"rect\": [312.324462890625, 430.7480163574219, 337.1644592285156, 441.2149963378906]}, {\"text\": \"AHMAD\", \"rect\": [203.26181030273438, 430.7480163574219, 237.02078247070312, 441.2149963378906]}, {\"text\": \"SALEM\", \"rect\": [87.8987808227539, 430.7480163574219, 118.38179016113281, 441.2149963378906]}, {\"text\": \"ﻧﻮر ﺳﻤﻴﺮ راﺋﺪ اﻟﺤﺪاد / 0790006677\", \"rect\": [49.0, 596.7479858398438, 191.8809051513672, 607.2149658203125]}, {\"text\": \"⬛\", \"rect\": [333.2578125, 698.1480102539062, 341.2578125, 711.739990234375]}, {\"text\": \" ﺑﻴﺎﻧﺎت ﺧﻴﺎﻟﻴﺔ ﺗﺪرﻳﺒﻴﺔ — ﻟﻴﺴﺖ وﺛﻴﻘﺔ رﺳﻤﻴﺔ وﻻ ﺗُﻘﺪងم ﻟﻠﺠﻬﺎت اﻟﺤﻜﻮﻣﻴﺔ\", \"rect\": [101.65767669677734, 699.2760009765625, 333.2508544921875, 709.3612670898438]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [432.70001220703125, 166.3399658203125, 554.280029296875, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [437.8599853515625, 166.3399658203125, 549.1199951171875, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 166.3399658203125, 276.2799987792969, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [168.5, 166.3399658203125, 271.1199951171875, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [169.33999633789062, 166.3399658203125, 270.2799987792969, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 165.8599853515625, 42.599998474121094, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 165.8599853515625, 42.599998474121094, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 165.8599853515625, 162.86000061035156, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 165.8599853515625, 163.33999633789062, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 165.8599853515625, 276.2799987792969, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 165.8599853515625, 276.77001953125, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 165.8599853515625, 432.3399963378906, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [432.3399963378906, 165.8599853515625, 432.82000732421875, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [432.82000732421875, 165.8599853515625, 554.280029296875, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 165.8599853515625, 554.760009765625, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 165.8599853515625, 554.760009765625, 166.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 166.3399658203125, 42.599998474121094, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 166.3399658203125, 163.33999633789062, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 166.3399658203125, 276.77001953125, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [432.3399963378906, 166.3399658203125, 432.82000732421875, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 166.3399658203125, 554.760009765625, 185.65997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 186.13995361328125, 554.2799682617188, 205.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 186.13995361328125, 549.1199951171875, 205.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 185.65997314453125, 42.599998474121094, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 185.65997314453125, 162.86000061035156, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 185.65997314453125, 163.33999633789062, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 185.65997314453125, 276.2799987792969, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 185.65997314453125, 276.77001953125, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 185.65997314453125, 432.3399963378906, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [432.3399963378906, 185.65997314453125, 432.82000732421875, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [432.82000732421875, 185.65997314453125, 554.280029296875, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 185.65997314453125, 554.760009765625, 186.13995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 186.13995361328125, 42.599998474121094, 205.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 186.13995361328125, 554.760009765625, 205.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 205.46002197265625, 42.599998474121094, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 205.46002197265625, 162.86000061035156, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 205.46002197265625, 163.33999633789062, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 205.46002197265625, 276.2799987792969, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 205.46002197265625, 276.77001953125, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 205.46002197265625, 403.989990234375, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 205.46002197265625, 404.4700012207031, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [404.4700012207031, 205.46002197265625, 554.280029296875, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 205.46002197265625, 554.760009765625, 205.94000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 205.93994140625, 42.599998474121094, 223.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 205.93994140625, 163.33999633789062, 223.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 205.93994140625, 276.77001953125, 223.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 205.93994140625, 404.4700012207031, 223.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 205.93994140625, 554.760009765625, 223.219970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 223.22003173828125, 42.599998474121094, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 223.22003173828125, 162.86000061035156, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 223.22003173828125, 163.33999633789062, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 223.22003173828125, 276.2799987792969, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 223.22003173828125, 276.77001953125, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 223.22003173828125, 403.989990234375, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 223.22003173828125, 404.4700012207031, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [404.4700012207031, 223.22003173828125, 554.280029296875, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 223.22003173828125, 554.760009765625, 223.70001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 223.70001220703125, 42.599998474121094, 244.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 223.70001220703125, 163.33999633789062, 244.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 223.70001220703125, 276.77001953125, 244.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 223.70001220703125, 404.4700012207031, 244.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 223.70001220703125, 554.760009765625, 244.82000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 244.82000732421875, 42.599998474121094, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 244.82000732421875, 162.86000061035156, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 244.82000732421875, 163.33999633789062, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 244.82000732421875, 276.2799987792969, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 244.82000732421875, 276.77001953125, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 244.82000732421875, 403.989990234375, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 244.82000732421875, 404.4700012207031, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [404.4700012207031, 244.82000732421875, 554.280029296875, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 244.82000732421875, 554.760009765625, 245.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 245.30596923828125, 42.599998474121094, 265.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 245.30596923828125, 163.33999633789062, 265.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 245.30596923828125, 276.77001953125, 265.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 245.30596923828125, 404.4700012207031, 265.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 245.30596923828125, 554.760009765625, 265.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 265.97003173828125, 42.599998474121094, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 265.97003173828125, 162.86000061035156, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 265.97003173828125, 163.33999633789062, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 265.97003173828125, 276.2799987792969, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 265.97003173828125, 276.77001953125, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 265.97003173828125, 403.989990234375, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 265.97003173828125, 404.4700012207031, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [404.4700012207031, 265.97003173828125, 554.280029296875, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 265.97003173828125, 554.760009765625, 266.45001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 266.449951171875, 42.599998474121094, 287.3299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 266.449951171875, 276.77001953125, 287.3299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 266.449951171875, 404.4700012207031, 287.3299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 266.449951171875, 554.760009765625, 287.3299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 287.33001708984375, 42.599998474121094, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 287.33001708984375, 162.86000061035156, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 287.33001708984375, 163.33999633789062, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 287.33001708984375, 276.2799987792969, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 287.33001708984375, 276.77001953125, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 287.33001708984375, 403.989990234375, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 287.33001708984375, 404.4700012207031, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [404.4700012207031, 287.33001708984375, 554.280029296875, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 287.33001708984375, 554.760009765625, 287.80999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 287.80999755859375, 42.599998474121094, 309.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 287.80999755859375, 163.33999633789062, 309.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 287.80999755859375, 276.77001953125, 309.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 287.80999755859375, 404.4700012207031, 309.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 287.80999755859375, 554.760009765625, 309.16998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [526.1799926757812, 322.00994873046875, 549.1240234375, 323.2099609375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 309.16998291015625, 42.599998474121094, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 309.16998291015625, 162.86000061035156, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 309.16998291015625, 163.33999633789062, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 309.16998291015625, 276.2799987792969, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 309.16998291015625, 276.77001953125, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 309.16998291015625, 403.989990234375, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [403.989990234375, 309.16998291015625, 404.4700012207031, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [404.4700012207031, 309.16998291015625, 554.280029296875, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 309.16998291015625, 554.760009765625, 309.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 309.64996337890625, 42.599998474121094, 346.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 346.4899597167969, 42.599998474121094, 346.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.119998931884766, 346.4899597167969, 42.599998474121094, 346.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 346.4899597167969, 554.2799682617188, 346.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 309.64996337890625, 554.760009765625, 346.489990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 346.4899597167969, 554.760009765625, 346.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 346.4899597167969, 554.760009765625, 346.969970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 349.72998046875, 554.280029296875, 369.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [48.0, 349.72998046875, 549.1199951171875, 369.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 349.25, 42.84000015258789, 349.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 349.25, 42.84000015258789, 349.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 349.25, 554.280029296875, 349.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 349.25, 554.760009765625, 349.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 349.25, 554.760009765625, 349.72998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 349.72998046875, 42.84000015258789, 369.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 349.72998046875, 554.760009765625, 369.6499938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 369.6499938964844, 42.84000015258789, 370.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 369.6499938964844, 467.739990234375, 370.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 369.6499938964844, 468.2200012207031, 370.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [468.2200012207031, 369.6499938964844, 554.2839965820312, 370.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 369.6499938964844, 554.760009765625, 370.1299743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 370.1299743652344, 42.84000015258789, 394.8499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 370.1299743652344, 468.2200012207031, 394.8499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 370.1299743652344, 554.760009765625, 394.8499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 394.8499755859375, 42.84000015258789, 395.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 394.8499755859375, 467.739990234375, 395.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 394.8499755859375, 468.2200012207031, 395.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [468.2200012207031, 394.8499755859375, 554.2839965820312, 395.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 394.8499755859375, 554.760009765625, 395.3299865722656]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 395.32598876953125, 42.84000015258789, 415.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 395.32598876953125, 468.2200012207031, 415.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 395.32598876953125, 554.760009765625, 415.2699890136719]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 415.26995849609375, 42.84000015258789, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 415.26995849609375, 162.86000061035156, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 415.26995849609375, 163.33999633789062, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 415.26995849609375, 276.2799987792969, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 415.26995849609375, 276.77001953125, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 415.26995849609375, 372.073974609375, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 415.26995849609375, 372.5500183105469, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [372.54998779296875, 415.26995849609375, 467.7339782714844, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 415.26995849609375, 468.2200012207031, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 415.26995849609375, 554.760009765625, 415.7499694824219]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 415.75, 42.84000015258789, 429.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 415.75, 163.33999633789062, 429.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 415.75, 276.77001953125, 429.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 415.75, 372.5500183105469, 429.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 415.75, 468.2200012207031, 429.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 415.75, 554.760009765625, 429.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 429.5499572753906, 42.84000015258789, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 429.5499572753906, 162.86000061035156, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 429.5499572753906, 163.33999633789062, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 429.5499572753906, 276.2799987792969, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 429.5499572753906, 276.77001953125, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 429.5499572753906, 372.073974609375, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 429.5499572753906, 372.5500183105469, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [372.54998779296875, 429.5499572753906, 467.7339782714844, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 429.5499572753906, 468.2200012207031, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [468.2200012207031, 429.5499572753906, 554.2839965820312, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 429.5499572753906, 554.760009765625, 430.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 430.0299987792969, 42.84000015258789, 450.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 430.0299987792969, 163.33999633789062, 450.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 430.0299987792969, 276.77001953125, 450.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 430.0299987792969, 372.5500183105469, 450.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 430.0299987792969, 468.2200012207031, 450.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 430.0299987792969, 554.760009765625, 450.54998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 450.5499572753906, 42.84000015258789, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 450.5499572753906, 162.86000061035156, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 450.5499572753906, 163.33999633789062, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 450.5499572753906, 276.2799987792969, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 450.5499572753906, 276.77001953125, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 450.5499572753906, 372.073974609375, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 450.5499572753906, 372.5500183105469, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [372.54998779296875, 450.5499572753906, 467.7339782714844, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 450.5499572753906, 468.2200012207031, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [468.2200012207031, 450.5499572753906, 554.2839965820312, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 450.5499572753906, 554.760009765625, 451.02996826171875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 451.02996826171875, 42.84000015258789, 471.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 451.02996826171875, 163.33999633789062, 471.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 451.02996826171875, 276.77001953125, 471.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 451.02996826171875, 372.5500183105469, 471.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 451.02996826171875, 468.2200012207031, 471.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 451.02996826171875, 554.760009765625, 471.90997314453125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 472.3899841308594, 554.280029296875, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [48.0, 472.3899841308594, 549.1199951171875, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 471.9100036621094, 42.84000015258789, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 471.9100036621094, 162.86000061035156, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [162.86000061035156, 471.9100036621094, 163.33999633789062, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [163.33999633789062, 471.9100036621094, 276.2799987792969, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 471.9100036621094, 276.77001953125, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 471.9100036621094, 372.073974609375, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [372.07000732421875, 471.9100036621094, 372.5500183105469, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [372.54998779296875, 471.9100036621094, 467.7339782714844, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [467.739990234375, 471.9100036621094, 468.2200012207031, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [468.2200012207031, 471.9100036621094, 554.2839965820312, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 471.9100036621094, 554.760009765625, 472.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 472.3899841308594, 42.84000015258789, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 472.3899841308594, 554.760009765625, 492.30999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 492.30999755859375, 42.84000015258789, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 492.30999755859375, 276.2900085449219, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 492.30999755859375, 276.77001953125, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 492.30999755859375, 554.280029296875, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 492.30999755859375, 554.760009765625, 492.78997802734375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 492.7900085449219, 42.84000015258789, 506.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 492.7900085449219, 276.77001953125, 506.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 492.7900085449219, 554.760009765625, 506.5899963378906]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 506.5899963378906, 42.84000015258789, 507.0699768066406]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 506.5899963378906, 276.2900085449219, 507.0699768066406]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 506.5899963378906, 276.77001953125, 507.0699768066406]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 506.5899963378906, 554.280029296875, 507.0699768066406]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 506.5899963378906, 554.760009765625, 507.0699768066406]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 507.0699768066406, 42.84000015258789, 528.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 528.6700439453125, 42.84000015258789, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.36000061035156, 528.6700439453125, 42.84000015258789, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.84000015258789, 528.6700439453125, 276.2900085449219, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 507.0699768066406, 276.77001953125, 528.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 528.6700439453125, 276.77001953125, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 528.6700439453125, 554.280029296875, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 507.0699768066406, 554.760009765625, 528.6699829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 528.6700439453125, 554.760009765625, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 528.6700439453125, 554.760009765625, 529.1500244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 531.9100341796875, 554.2799682617188, 545.7099609375]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 531.9100341796875, 549.1199951171875, 545.7099609375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 531.4299926757812, 42.720001220703125, 531.9099731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 531.4299926757812, 42.720001220703125, 531.9099731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 531.4299926757812, 554.280029296875, 531.9099731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 531.4299926757812, 554.760009765625, 531.9099731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 531.4299926757812, 554.760009765625, 531.9099731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 531.9100341796875, 42.720001220703125, 545.7099609375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 531.9100341796875, 554.760009765625, 545.7099609375]}, {\"kind\": \"rectangle\", \"coordinates\": [415.75, 546.3099975585938, 554.280029296875, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [420.9100036621094, 546.3099975585938, 549.1199951171875, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 546.3099975585938, 415.2699890136719, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [281.92999267578125, 546.3099975585938, 410.1099853515625, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 546.3099975585938, 276.2900085449219, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 546.3099975585938, 271.1300048828125, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 545.7099609375, 42.720001220703125, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 545.7099609375, 276.2900085449219, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 545.7099609375, 276.77001953125, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 545.7099609375, 415.3899841308594, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [415.3900146484375, 545.7099609375, 415.8700256347656, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [415.8699951171875, 545.7099609375, 554.280029296875, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 545.7099609375, 554.760009765625, 546.18994140625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 546.18994140625, 42.720001220703125, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 546.18994140625, 276.77001953125, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [415.3900146484375, 546.18994140625, 415.8700256347656, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 546.18994140625, 554.760009765625, 560.1099853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 560.1099853515625, 42.720001220703125, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 560.1099853515625, 276.2900085449219, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 560.1099853515625, 276.77001953125, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 560.1099853515625, 415.3899841308594, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [415.3900146484375, 560.1099853515625, 415.8700256347656, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [415.8699951171875, 560.1099853515625, 554.280029296875, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 560.1099853515625, 554.760009765625, 560.5899658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 560.5899658203125, 42.720001220703125, 578.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 560.5899658203125, 276.77001953125, 578.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [415.3900146484375, 560.5899658203125, 415.8700256347656, 578.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 560.5899658203125, 554.760009765625, 578.3499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 578.8359985351562, 554.2799682617188, 625.2999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 578.8359375, 549.1199951171875, 595.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 595.5399780273438, 549.1199951171875, 615.4599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 578.3499755859375, 42.720001220703125, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 578.3499755859375, 276.2900085449219, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.2900085449219, 578.3499755859375, 276.77001953125, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [276.7699890136719, 578.3499755859375, 415.3899841308594, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [415.3900146484375, 578.3499755859375, 415.8700256347656, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [415.8699951171875, 578.3499755859375, 554.280029296875, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 578.3499755859375, 554.760009765625, 578.8299560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 578.8359985351562, 42.720001220703125, 625.2999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 578.8359985351562, 554.760009765625, 625.2999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 625.7799682617188, 554.2799682617188, 641.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 625.7799682617188, 549.1199951171875, 641.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 625.2999877929688, 42.720001220703125, 625.7799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 625.2999877929688, 554.280029296875, 625.7799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 625.2999877929688, 554.760009765625, 625.7799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 625.7799682617188, 42.720001220703125, 641.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 625.7799682617188, 554.760009765625, 641.8599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [43.20000076293945, 642.3399658203125, 553.7999877929688, 656.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 642.3399658203125, 549.1199951171875, 656.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [41.7599983215332, 641.8599853515625, 43.19999694824219, 642.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [43.20000076293945, 641.8599853515625, 43.68000030517578, 642.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [43.68000030517578, 641.8599853515625, 553.7999877929688, 642.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [553.7999877929688, 641.8599853515625, 554.280029296875, 642.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 641.8599853515625, 555.239990234375, 642.3399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [41.7599983215332, 642.3399658203125, 43.19999694824219, 656.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [553.7999877929688, 642.3399658203125, 555.239990234375, 656.1400146484375]}, {\"kind\": \"rectangle\", \"coordinates\": [404.3500061035156, 656.739990234375, 554.280029296875, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [409.510009765625, 656.739990234375, 549.1199951171875, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 656.739990234375, 403.8699951171875, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 656.739990234375, 398.71002197265625, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [41.7599983215332, 656.1399536132812, 43.19999694824219, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [43.20000076293945, 656.1399536132812, 43.68000030517578, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [43.68000030517578, 656.1399536132812, 403.8699951171875, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [403.8699951171875, 656.1399536132812, 404.3499755859375, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [404.3500061035156, 656.1399536132812, 553.7999877929688, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [553.7999877929688, 656.1399536132812, 554.280029296875, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 656.1399536132812, 555.239990234375, 656.6199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 656.6199951171875, 42.720001220703125, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [403.8699951171875, 656.6199951171875, 404.3499755859375, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 656.6199951171875, 554.760009765625, 670.5399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 670.5400390625, 42.720001220703125, 671.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 670.5400390625, 403.8699951171875, 671.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [403.8699951171875, 670.5400390625, 404.3499755859375, 671.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [404.3500061035156, 670.5400390625, 554.280029296875, 671.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 670.5400390625, 554.760009765625, 671.02001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 671.02001953125, 42.720001220703125, 741.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [403.8699951171875, 671.02001953125, 404.3499755859375, 741.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 671.02001953125, 554.760009765625, 741.5799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 742.1759643554688, 554.2799682617188, 756.0]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 742.1759643554688, 549.1199951171875, 756.0]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 741.575927734375, 42.720001220703125, 742.0559692382812]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 741.575927734375, 403.8699951171875, 742.0559692382812]}, {\"kind\": \"rectangle\", \"coordinates\": [403.8699951171875, 741.575927734375, 404.3499755859375, 742.0559692382812]}, {\"kind\": \"rectangle\", \"coordinates\": [404.3500061035156, 741.575927734375, 554.280029296875, 742.0559692382812]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 741.575927734375, 554.760009765625, 742.0559692382812]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 742.0559692382812, 42.720001220703125, 756.0]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 742.0559692382812, 554.760009765625, 756.0]}, {\"kind\": \"rectangle\", \"coordinates\": [449.739990234375, 756.47998046875, 554.2799682617188, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [454.8999938964844, 756.47998046875, 549.1240234375, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [340.510009765625, 756.47998046875, 449.25, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [345.6700134277344, 756.47998046875, 444.0940246582031, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [241.25, 756.47998046875, 340.03399658203125, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [246.41000366210938, 756.47998046875, 334.8739929199219, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [135.02000427246094, 756.47998046875, 240.760009765625, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [140.05999755859375, 756.47998046875, 235.60400390625, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [42.599998474121094, 756.47998046875, 134.4239959716797, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [47.7599983215332, 756.47998046875, 129.38400268554688, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 756.0, 42.720001220703125, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 756.0, 134.54400634765625, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [134.5399932861328, 756.0, 135.01998901367188, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [135.02000427246094, 756.0, 240.8800048828125, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [240.88999938964844, 756.0, 241.3699951171875, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [241.3699951171875, 756.0, 340.03399658203125, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [340.0299987792969, 756.0, 340.5099792480469, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [340.510009765625, 756.0, 449.25, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [449.260009765625, 756.0, 449.739990234375, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [449.739990234375, 756.0, 554.2799682617188, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 756.0, 554.760009765625, 756.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 756.47998046875, 42.720001220703125, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [134.5399932861328, 756.47998046875, 135.01998901367188, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [240.88999938964844, 756.47998046875, 241.3699951171875, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [340.0299987792969, 756.47998046875, 340.5099792480469, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [449.260009765625, 756.47998046875, 449.739990234375, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 756.47998046875, 554.760009765625, 770.2799682617188]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 770.280029296875, 42.720001220703125, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 770.280029296875, 134.54400634765625, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [134.5399932861328, 770.280029296875, 135.01998901367188, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [135.02000427246094, 770.280029296875, 240.8800048828125, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [240.88999938964844, 770.280029296875, 241.3699951171875, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [241.3699951171875, 770.280029296875, 340.03399658203125, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [340.0299987792969, 770.280029296875, 340.5099792480469, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [340.510009765625, 770.280029296875, 449.25, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [449.260009765625, 770.280029296875, 449.739990234375, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [449.739990234375, 770.280029296875, 554.2799682617188, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 770.280029296875, 554.760009765625, 770.760009765625]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 770.760009765625, 42.720001220703125, 825.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 825.9600219726562, 42.720001220703125, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [42.2400016784668, 825.9600219726562, 42.720001220703125, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [42.720001220703125, 825.9600219726562, 134.54400634765625, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [134.5399932861328, 770.760009765625, 135.01998901367188, 825.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [134.5399932861328, 825.9600219726562, 135.01998901367188, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [135.02000427246094, 825.9600219726562, 240.8800048828125, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [240.88999938964844, 770.760009765625, 241.3699951171875, 825.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [240.88999938964844, 825.9600219726562, 241.3699951171875, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [241.3699951171875, 825.9600219726562, 340.03399658203125, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [340.0299987792969, 770.760009765625, 340.5099792480469, 825.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [340.0299987792969, 825.9600219726562, 340.5099792480469, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [340.510009765625, 825.9600219726562, 449.25, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [449.260009765625, 770.760009765625, 449.739990234375, 825.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [449.260009765625, 825.9600219726562, 449.739990234375, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [449.739990234375, 825.9600219726562, 554.2799682617188, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 770.760009765625, 554.760009765625, 825.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 825.9600219726562, 554.760009765625, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 825.9600219726562, 554.760009765625, 826.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [411.9100036621094, 116.17999267578125, 554.280029296875, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [417.07000732421875, 116.17999267578125, 549.1199951171875, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [186.88999938964844, 116.17999267578125, 411.42999267578125, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [192.0500030517578, 116.17999267578125, 406.27001953125, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [186.41000366210938, 115.70001220703125, 186.88999938964844, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [186.41000366210938, 115.70001220703125, 186.88999938964844, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [186.88999938964844, 115.70001220703125, 411.42999267578125, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [411.42999267578125, 115.70001220703125, 411.9100036621094, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [411.9100036621094, 115.70001220703125, 554.280029296875, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 115.70001220703125, 554.760009765625, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 115.70001220703125, 554.760009765625, 116.17999267578125]}, {\"kind\": \"rectangle\", \"coordinates\": [186.41000366210938, 116.17999267578125, 186.88999938964844, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [186.41000366210938, 135.5, 186.88999938964844, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [186.41000366210938, 135.5, 186.88999938964844, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [186.88999938964844, 135.5, 411.42999267578125, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [411.42999267578125, 116.17999267578125, 411.9100036621094, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [411.42999267578125, 135.5, 411.9100036621094, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [411.9100036621094, 135.5, 554.280029296875, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 116.17999267578125, 554.760009765625, 135.5]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 135.5, 554.760009765625, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [554.280029296875, 135.5, 554.760009765625, 135.97998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [343.45001220703125, 13.5, 523.4500122070312, 94.5]}, {\"kind\": \"rectangle\", \"coordinates\": [55.5, 45.75, 153.75, 159.75]}, {\"kind\": \"rectangle\", \"coordinates\": [35.95000076293945, 13.5, 199.4499969482422, 37.5]}, {\"kind\": \"rectangle\", \"coordinates\": [194.25, 69.5999755859375, 389.25, 98.8499755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [421.5, 137.239990234375, 557.25, 164.239990234375]}]}"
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
  "session_number": 1,
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 101301,
    "output_tokens": 1085,
    "total_tokens": 102386,
    "provider_total_tokens": 102386,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 72804,
    "cache_write_input_tokens": 28496
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 14.306099979999999
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الفحص أكّد نجاح الحفظ. جميع البيانات ظاهرة في الملف المحفوظ فعلاً. إليك الملخص الكامل:\n\n---\n\n## ✅ تم الحفظ بنجاح — ملخص الملفين\n\n---\n\n### 📄 المسارات\n\n| الملف | المسار |\n|---|---|\n| **passport_request.pdf** | `bundle/revision-2/passport_request.pdf` |\n| **review.md** | `bundle/revision-1/review.md` |\n\n---\n\n### 🗂️ ما مُلئ في passport_request.pdf\n\n**مستند من:** [JO-PASSPORT-APPLICATION#p1:L1-L34]\n\n| الحقل | القيمة |\n|---|---|\n| نوع طلب جواز السفر | تجديد |\n| مكتب تقديم الطلب | الزرقاء |\n| مكان تواجد صاحب العلاقة | الأردن |\n| الرقم الوطني | 9922000456 |\n| الاسم الكامل (عربي) | نور / سمير / رائد / الحداد |\n| الاسم الكامل (إنجليزي) | NOOR / SAMIR / RAED / HADDAD |\n| اسم الأم | هالة كمال / HALA KAMAL |\n| مكان الولادة | عمّان |\n| تاريخ الولادة | 17 / 04 / 1992 |\n| الحالة الاجتماعية | ✓ متزوجة |\n| اسم الزوج (عربي) | مازن / فؤاد / أحمد / سالم |\n| اسم الزوج (إنجليزي) | MAZEN / FUAD / AHMAD / SALEM |\n| الاسم والتوقيع / رقم الهاتف | نور سمير رائد الحداد / 0790006677 |\n| إشعار الخيالية | ⬛ بيانات خيالية تدريبية — ليست وثيقة رسمية ولا تُقدَّم للجهات الحكومية |\n\n---\n\n### 🚫 ما تُرك فارغاً (مبرّر)\n\n- **توقيع صاحبة الطلب:** لا يُنشأ اصطناعاً [JO-PASSPORT-APPLICATION#p1:L27-L27]\n- **صورة شخصية:** لا تُنشأ\n- **فرع \"غير متزوجة\" وإقراره:** لا ينطبق، صاحبة الطلب متزوجة [JO-PASSPORT-APPLICATION#p1:L16-L16]\n- **بطاقات الجسور:** `bridge_card = null` [JO-PASSPORT-APPLICATION#p1:L22-L22]\n- **بيانات مقدم الطلب من غير الحامل:** قدمت بنفسها (`self_presented = true`) [JO-PASSPORT-APPLICATION#p1:L24-L24]\n- **جميع خانات الموظفين:** مخصصة للدائرة [JO-PASSPORT-APPLICATION#p1:L28-L34]\n\n---\n\n### 📝 أساس الاسم الإنجليزي\n\nورد في النموذج أن من حصل على وثائق من الدائرة سابقاً **يظهر اسمه كما ورد فيها** [JO-PASSPORT-APPLICATION#p1:L13-L13]. المقاطع NOOR SAMIR RAED مثبتة في بيانات الحالة، و**HADDAD** أكّدها صاحب المهمة صراحةً إذ كان الحقل `null`."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 28496,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 72804,
    "cacheReadInputTokens": 72804,
    "cacheWriteInputTokenCount": 28496,
    "cacheWriteInputTokens": 28496,
    "inputTokens": 1,
    "outputTokens": 1085,
    "serverToolUsage": {},
    "totalTokens": 102386
  },
  "metrics": {
    "latencyMs": 13948
  }
}
```

### Model text, verbatim

الفحص أكّد نجاح الحفظ. جميع البيانات ظاهرة في الملف المحفوظ فعلاً. إليك الملخص الكامل:

---

## ✅ تم الحفظ بنجاح — ملخص الملفين

---

### 📄 المسارات

| الملف | المسار |
|---|---|
| **passport_request.pdf** | `bundle/revision-2/passport_request.pdf` |
| **review.md** | `bundle/revision-1/review.md` |

---

### 🗂️ ما مُلئ في passport_request.pdf

**مستند من:** [JO-PASSPORT-APPLICATION#p1:L1-L34]

| الحقل | القيمة |
|---|---|
| نوع طلب جواز السفر | تجديد |
| مكتب تقديم الطلب | الزرقاء |
| مكان تواجد صاحب العلاقة | الأردن |
| الرقم الوطني | 9922000456 |
| الاسم الكامل (عربي) | نور / سمير / رائد / الحداد |
| الاسم الكامل (إنجليزي) | NOOR / SAMIR / RAED / HADDAD |
| اسم الأم | هالة كمال / HALA KAMAL |
| مكان الولادة | عمّان |
| تاريخ الولادة | 17 / 04 / 1992 |
| الحالة الاجتماعية | ✓ متزوجة |
| اسم الزوج (عربي) | مازن / فؤاد / أحمد / سالم |
| اسم الزوج (إنجليزي) | MAZEN / FUAD / AHMAD / SALEM |
| الاسم والتوقيع / رقم الهاتف | نور سمير رائد الحداد / 0790006677 |
| إشعار الخيالية | ⬛ بيانات خيالية تدريبية — ليست وثيقة رسمية ولا تُقدَّم للجهات الحكومية |

---

### 🚫 ما تُرك فارغاً (مبرّر)

- **توقيع صاحبة الطلب:** لا يُنشأ اصطناعاً [JO-PASSPORT-APPLICATION#p1:L27-L27]
- **صورة شخصية:** لا تُنشأ
- **فرع "غير متزوجة" وإقراره:** لا ينطبق، صاحبة الطلب متزوجة [JO-PASSPORT-APPLICATION#p1:L16-L16]
- **بطاقات الجسور:** `bridge_card = null` [JO-PASSPORT-APPLICATION#p1:L22-L22]
- **بيانات مقدم الطلب من غير الحامل:** قدمت بنفسها (`self_presented = true`) [JO-PASSPORT-APPLICATION#p1:L24-L24]
- **جميع خانات الموظفين:** مخصصة للدائرة [JO-PASSPORT-APPLICATION#p1:L28-L34]

---

### 📝 أساس الاسم الإنجليزي

ورد في النموذج أن من حصل على وثائق من الدائرة سابقاً **يظهر اسمه كما ورد فيها** [JO-PASSPORT-APPLICATION#p1:L13-L13]. المقاطع NOOR SAMIR RAED مثبتة في بيانات الحالة، و**HADDAD** أكّدها صاحب المهمة صراحةً إذ كان الحقل `null`.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 12,
    "agent_steps": 22,
    "user_turns": 1,
    "input_tokens": 615647,
    "output_tokens": 10883,
    "total_tokens": 626530,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 13,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 615647,
      "output_tokens": 10883,
      "total_tokens": 626530
    },
    "bedrock_usage": {
      "uncached_input_tokens": 17,
      "cache_read_input_tokens": 514330,
      "cache_write_input_tokens": 101300,
      "output_tokens": 10883
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 17,
      "cache_read_input_tokens": 514330,
      "cache_write_input_tokens": 101300,
      "output_tokens": 10883
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 5878 bytes; SHA-256 `6261dbe043fef0f47acf7a35977aef5ec933d28df65a278b977772fc14ce6cac`.

- [bundle/revision-2/passport_request.pdf](artifacts/bundle/revision-2/passport_request.pdf) — 2523663 bytes; SHA-256 `d1c250fda21f4bea228a1b026ca5fb4ab45b29704fc946affb382b308db28471`.
