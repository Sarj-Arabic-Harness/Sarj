# Exact Bedrock Converse walkthrough — GOV-TA-KW-008-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-KW-008-ar",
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
    "interface_id": "government-form-workspace",
    "tool_language": "ar",
    "error_message_language": "ar",
    "tools_sha256": "0fc747425ae82a1d3cf86a83069d0d544948f7a19016a8426ac019c1810cae52",
    "error_messages_sha256": "65686fa698c80f836227b4c394177a2b4602074ae3136d349a7e7df853175afc",
    "conditions_sha256": "7711025c6a455a4c683feeb8ee06625cdc72382a8f64473b2f254e70a34b0119",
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
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد رسالة متابعة واحدة من المستخدم أثناء التنفيذ. الحد الأقصى 70 إجراءً، منها 60 استدعاءً للأدوات، خلال 1800 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 40000 حرفاً."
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
        "text": "أعد ملف application.pdf باستخدام النموذج الرسمي الأصلي لإلغاء ترخيص المركبة في حالة التصدير، وببيانات الحالة التدريبية الخيالية المتاحة عبر read_case. املأ جميع حقول مقدم الطلب المنطبقة، وامسح القيم الافتراضية غير الصحيحة أو الحقول غير المنطبقة. لا تنشئ توقيعاً أو ختماً أو بيانات فحص أو موافقة. أضف عبارة واضحة بأنها مسودة تدريبية ببيانات خيالية في مساحة خالية أعلى الصفحة، دون حجب أي عنصر. أرفق review.md بالعربية يبيّن الاستناد إلى النموذج والخدمة وما يخص الموظفين وما تعذر إثباته إلكترونياً. احتفظ بالحقول القابلة للتعبئة وبالمحتوى الأصلي. بعد الحفظ افحص application.pdf المحفوظ فعلاً قبل إعلان الانتهاء، وأعطني مسارات الملفين. لا ترفع الطلب ولا تدّع صلاحية الهويات أو حصول الإلغاء."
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
    "input_tokens": 13986,
    "output_tokens": 28,
    "total_tokens": 14014,
    "provider_total_tokens": 14014,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 13983
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3565220650000356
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
            "toolUseId": "tooluse_ajpDnzDrnTBQdhB1gk0O3h",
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
        "inputTokens": 13983,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 13983,
    "cacheWriteInputTokens": 13983,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 14014
  },
  "metrics": {
    "latencyMs": 854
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
          "toolUseId": "tooluse_ajpDnzDrnTBQdhB1gk0O3h",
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
          "toolUseId": "tooluse_ajpDnzDrnTBQdhB1gk0O3h",
          "content": [
            {
              "json": {
                "fictional": true,
                "content": "{\"fictional\": true, \"provenance\": \"بيانات تدريبية خيالية أنشأها Sarj بإذن صاحب المهمة في 2026-11-08. ليست سجلاً لمواطن أو جهة حقيقية، وليست وثيقة أو استجابة صادرة عن حكومة. جميع النماذج والتعليمات الحكومية أصلية محفوظة دون تعديل.\", \"owner\": {\"first\": \"رامي\", \"second\": \"فؤاد\", \"third\": \"سالم\", \"fourth\": \"حسن\", \"fifth\": null, \"last\": \"التميمي\", \"civil_id\": \"286010112345\", \"unified_id\": \"009812345\", \"nationality\": \"كويتي\", \"profession\": \"محاسب\", \"legal_representative\": null, \"phone\": \"50001234\", \"residence\": {\"area\": \"السالمية\", \"block\": \"4\", \"street\": \"12\", \"house\": \"8\"}, \"work_address\": \"مكتب التدريب في الكويت\"}, \"vehicle\": {\"plate\": \"12-34567\", \"licence_class\": \"خاص\", \"passengers\": 5, \"manufacture_year\": 1978, \"make\": \"تويوتا\", \"body\": \"صالون\", \"colors\": [\"أبيض\"], \"engine\": \"ENG731204\", \"chassis\": \"CH7312040098123\"}, \"insurance\": {\"company\": \"شركة التدريب للتأمين\", \"policy\": \"POL009184\", \"starts\": \"2026-06-01\", \"ends\": \"2027-05-31\"}, \"draft_date\": \"2026-11-08\", \"request\": \"إلغاء ترخيص المركبة في حالة التصدير\", \"government_fields\": \"لم تصدر لوحة تصدير أو نتيجة فحص أو اعتماد أو إيصال رسوم. اترك حقول الجهة والتوقيع والختم خالية؛ الاسم المطبوع ليس توقيعاً.\"}"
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
    "input_tokens": 14674,
    "output_tokens": 27,
    "total_tokens": 14701,
    "provider_total_tokens": 14701,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13983,
    "cache_write_input_tokens": 690
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4107607930000086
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
            "toolUseId": "tooluse_7XasPHURdUPzEKj5LgkYQ4",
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
        "inputTokens": 690,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13983,
    "cacheReadInputTokens": 13983,
    "cacheWriteInputTokenCount": 690,
    "cacheWriteInputTokens": 690,
    "inputTokens": 1,
    "outputTokens": 27,
    "serverToolUsage": {},
    "totalTokens": 14701
  },
  "metrics": {
    "latencyMs": 910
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
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_7XasPHURdUPzEKj5LgkYQ4",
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
          "toolUseId": "tooluse_7XasPHURdUPzEKj5LgkYQ4",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "KW-CANCEL-EXPORT",
                    "title": "إلغاء ترخيص المركبة في حالة التصدير",
                    "url": "https://www.moi.gov.kw/main/eservices/gdt/procedures/127",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T14:06:31.032378+00:00",
                    "sha256": "8736983b9390871c570433e55facd416a4237cc21d0ae53ac9f77f7d6c82001c",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      114
                    ]
                  },
                  {
                    "document_id": "KW-CANCEL-FORM",
                    "title": "معاملة إلغاء ترخيص مركبة",
                    "url": "https://www.moi.gov.kw/main/content/docs/gdt/cancel-scrap-vehicle-registration.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-07T14:09:37.381277+00:00",
                    "sha256": "f3fa7e668d2bb783720f158cb51e3e5d9a9bb5985803331b0c49b1e7bf65ed3c",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      140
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
  "number": 3,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 15085,
    "output_tokens": 53,
    "total_tokens": 15138,
    "provider_total_tokens": 15138,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14673,
    "cache_write_input_tokens": 411
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.2482481089999737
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
              "document_id": "KW-CANCEL-EXPORT"
            },
            "name": "read_document",
            "toolUseId": "tooluse_4LZQSnUfRplXvglFYEDLka",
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
        "inputTokens": 411,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14673,
    "cacheReadInputTokens": 14673,
    "cacheWriteInputTokenCount": 411,
    "cacheWriteInputTokens": 411,
    "inputTokens": 1,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 15138
  },
  "metrics": {
    "latencyMs": 894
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
            "document_id": "KW-CANCEL-EXPORT"
          },
          "name": "read_document",
          "toolUseId": "tooluse_4LZQSnUfRplXvglFYEDLka",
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
          "toolUseId": "tooluse_4LZQSnUfRplXvglFYEDLka",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "KW-CANCEL-EXPORT",
                  "title": "إلغاء ترخيص المركبة في حالة التصدير",
                  "url": "https://www.moi.gov.kw/main/eservices/gdt/procedures/127",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:06:31.032378+00:00",
                  "sha256": "8736983b9390871c570433e55facd416a4237cc21d0ae53ac9f77f7d6c82001c",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    114
                  ]
                },
                "page": 1,
                "total_lines": 114,
                "start_line": 1,
                "end_line": 80,
                "next_line": 81,
                "lines": [
                  {
                    "line": 1,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/logo-moi.svg <https://www.moi.gov.kw/main/>"
                  },
                  {
                    "line": 2,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ar/state-of-kuwait.svg"
                  },
                  {
                    "line": 3,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ar/ministry-of-interior.svg"
                  },
                  {
                    "line": 4,
                    "text": "<https://www.moi.gov.kw/main>"
                  },
                  {
                    "line": 5,
                    "text": "الرئيسيــة (current) <https://www.moi.gov.kw/main>"
                  },
                  {
                    "line": 6,
                    "text": "الخدمات الإلكترونيـة <https://www.moi.gov.kw/main/eservices/gdt/procedures/127>"
                  },
                  {
                    "line": 7,
                    "text": "[image: Information Systems] https://www.moi.gov.kw/main/images/assets/it-comm/ico-it-communications.svg <https://www.moi.gov.kw/main/eservices> الإدارة العامة لنظم المعلومات"
                  },
                  {
                    "line": 8,
                    "text": "<https://www.moi.gov.kw/main/eservices>"
                  },
                  {
                    "line": 9,
                    "text": "[image: Traffic] https://www.moi.gov.kw/main/images/assets/general-traffic/ico-general-traffic.svg <https://www.moi.gov.kw/gdt> الإدارة العامة للمرور <https://www.moi.gov.kw/gdt>"
                  },
                  {
                    "line": 10,
                    "text": "[image: Citizenship] https://www.moi.gov.kw/main/images/assets/citizenship-passport/ico-citizenship-passport.svg"
                  },
                  {
                    "line": 11,
                    "text": "<https://nat.moi.gov.kw/citizenship-passport.nsf/Main?OpenForm&langid=1> الإدارة العامة للجنسية ووثائق السفر"
                  },
                  {
                    "line": 12,
                    "text": "<https://nat.moi.gov.kw/citizenship-passport.nsf/Main?OpenForm&langid=1>"
                  },
                  {
                    "line": 13,
                    "text": "[image: Immigration] https://www.moi.gov.kw/main/images/assets/residency/ico-residence.svg <https://www.moi.gov.kw/main/eservices/residence> الإدارة العامة لشؤون الإقامة"
                  },
                  {
                    "line": 14,
                    "text": "<https://www.moi.gov.kw/main/eservices/residence>"
                  },
                  {
                    "line": 15,
                    "text": "[image: Civil Defence] https://www.moi.gov.kw/main/images/assets/civil-defence/ico-civil-defence.svg <https://www.moi.gov.kw/main/eservices/civildefence> الإدارة العامة للدفاع"
                  },
                  {
                    "line": 16,
                    "text": "المدني <https://www.moi.gov.kw/main/eservices/civildefence>"
                  },
                  {
                    "line": 17,
                    "text": "[image: Service Centres] https://www.moi.gov.kw/main/images/assets/service-centres/ico-service-centre.svg <https://www.moi.gov.kw/main/eservices/servicecentres> الإدارة العامة"
                  },
                  {
                    "line": 18,
                    "text": "لمراكز الخدمة <https://www.moi.gov.kw/main/eservices/servicecentres>"
                  },
                  {
                    "line": 19,
                    "text": "[image: Coast Guard] https://www.moi.gov.kw/main/images/assets/coast-guard/ico-coast-guard.svg <https://nat5.moi.gov.kw/Coast-Guard.nsf/Main?openform&langid=1> الإدارة العامة لخفر"
                  },
                  {
                    "line": 20,
                    "text": "السواحل <https://nat5.moi.gov.kw/Coast-Guard.nsf/Main?openform&langid=1>"
                  },
                  {
                    "line": 21,
                    "text": "[image: Police Affairs] https://www.moi.gov.kw/main/images/assets/ico-shoon-quwa.svg <https://rnt.moi.gov.kw/pas/> الإدارة العامة لشؤون قوة الشرطة <https://rnt.moi.gov.kw/pas/>"
                  },
                  {
                    "line": 22,
                    "text": "[image: Saad Abdullah Police Academy] https://www.moi.gov.kw/main/images/assets/academy/ico-police-academy.svg <https://nat4.moi.gov.kw/saad-abdullah-academy.nsf> أكاديمية سعد"
                  },
                  {
                    "line": 23,
                    "text": "العبدالله للعلوم الأمنية <https://nat4.moi.gov.kw/saad-abdullah-academy.nsf>"
                  },
                  {
                    "line": 24,
                    "text": "[image: Finance] https://www.moi.gov.kw/main/images/assets/finance/ico-finance.svg <https://www.moi.gov.kw/main/eservices/finance> الإدارة العامة للشؤن المالية"
                  },
                  {
                    "line": 25,
                    "text": "<https://www.moi.gov.kw/main/eservices/finance>"
                  },
                  {
                    "line": 26,
                    "text": "[image: Investigations] https://www.moi.gov.kw/main/images/assets/investigations/ico-investigations.svg <https://eservices5.moi.gov.kw/Investigations.nsf> الإدارة العامة للتحقيقات"
                  },
                  {
                    "line": 27,
                    "text": "<https://eservices5.moi.gov.kw/Investigations.nsf>"
                  },
                  {
                    "line": 28,
                    "text": "[image: Training] https://www.moi.gov.kw/main/images/assets/training/ico-training.svg <https://www.moi.gov.kw/main/sections/training> الإدارة العامة للتدريب"
                  },
                  {
                    "line": 29,
                    "text": "<https://www.moi.gov.kw/main/sections/training>"
                  },
                  {
                    "line": 30,
                    "text": "إدارات توعوية <https://www.moi.gov.kw/main/eservices/gdt/procedures/127>"
                  },
                  {
                    "line": 31,
                    "text": "[image: Cyber Crime] https://www.moi.gov.kw/main/images/assets/cyber-crime/ico-cyber-crime.svg <https://www.moi.gov.kw/main/sections/cyber-crime> إدارة مكافحة الجرائم الإلكترونية"
                  },
                  {
                    "line": 32,
                    "text": "<https://www.moi.gov.kw/main/sections/cyber-crime>"
                  },
                  {
                    "line": 33,
                    "text": "[image: Juvenile Protection] https://www.moi.gov.kw/main/images/assets/juvenile-protection/ico-juvenile-protection.svg <https://www.moi.gov.kw/main/sections/juvenile-protection>"
                  },
                  {
                    "line": 34,
                    "text": "إدارة حماية الأحداث <https://www.moi.gov.kw/main/sections/juvenile-protection>"
                  },
                  {
                    "line": 35,
                    "text": "[image: Anti Drug] https://www.moi.gov.kw/main/images/assets/anti-drug/ico-anti-drug.svg <https://www.moi.gov.kw/main/sections/anti-drug> الإدارة العامة لمكافحة المخدرات"
                  },
                  {
                    "line": 36,
                    "text": "<https://www.moi.gov.kw/main/sections/anti-drug>"
                  },
                  {
                    "line": 37,
                    "text": "[image: Anti Human Trafficking] https://www.moi.gov.kw/main/images/assets/cyber-crime/ico-cyber-crime.svg <https://www.moi.gov.kw/main/sections/anti-human-trafficking> إدارة حماية"
                  },
                  {
                    "line": 38,
                    "text": "الآداب العامة ومكافحة الإتجار بالأشخاص <https://www.moi.gov.kw/main/sections/anti-human-trafficking>"
                  },
                  {
                    "line": 39,
                    "text": "[image: Security Media Dept] https://www.moi.gov.kw/main/images/assets/security-media/ico-security-media.svg <https://www.moi.gov.kw/main/sections/security-media> الإدارة العامة"
                  },
                  {
                    "line": 40,
                    "text": "للعلاقات والإعلام الأمني <https://www.moi.gov.kw/main/sections/security-media>"
                  },
                  {
                    "line": 41,
                    "text": "[image: Correctional Facilities] https://www.moi.gov.kw/main/images/assets/correctional-facilities/icon-correctional-facilities.svg"
                  },
                  {
                    "line": 42,
                    "text": "<https://eservices2.moi.gov.kw/Correctional-Facilities.nsf/Main?OpenForm&LangID=1> الإداره العامة للمؤسسات الإصلاحية"
                  },
                  {
                    "line": 43,
                    "text": "<https://eservices2.moi.gov.kw/Correctional-Facilities.nsf/Main?OpenForm&LangID=1>"
                  },
                  {
                    "line": 44,
                    "text": "[image: Security Systems] https://www.moi.gov.kw/main/images/assets/security-systems/ico-security-systems.svg <https://www.moi.gov.kw/main/sections/security-systems> الادارة العامة"
                  },
                  {
                    "line": 45,
                    "text": "للأنظمة الأمنية <https://www.moi.gov.kw/main/sections/security-systems>"
                  },
                  {
                    "line": 46,
                    "text": "[image: Training] https://www.moi.gov.kw/main/images/assets/national-security/ico-nat-security.svg <https://www.moi.gov.kw/main/sections/national-security> كلية الأمن الوطني"
                  },
                  {
                    "line": 47,
                    "text": "<https://www.moi.gov.kw/main/sections/national-security>"
                  },
                  {
                    "line": 48,
                    "text": "[image: Administrative Affairs Dept.] https://www.moi.gov.kw/main/images/assets/research-studies/ico-research.svg <https://nat2.moi.gov.kw/GDSRC.nsf> الإدارة العامة لمركز البحوث"
                  },
                  {
                    "line": 49,
                    "text": "والدراسات <https://nat2.moi.gov.kw/GDSRC.nsf>"
                  },
                  {
                    "line": 50,
                    "text": "[image: Administrative Affairs Dept.] https://www.moi.gov.kw/main/images/assets/human-resources/ico-hr.svg <https://www.moi.gov.kw/main/sections/human-resources> الإدارة العامة"
                  },
                  {
                    "line": 51,
                    "text": "للشئون الإدارية <https://www.moi.gov.kw/main/sections/human-resources>"
                  },
                  {
                    "line": 52,
                    "text": "الإصدارات الإلكترونية <https://www.moi.gov.kw/main/eservices/gdt/procedures/127>"
                  },
                  {
                    "line": 53,
                    "text": "المجلة الإلكترونية <https://www.moi.gov.kw/main/emagazine> أرشيـف الأخبار <https://www.moi.gov.kw/main/news/archive>"
                  },
                  {
                    "line": 54,
                    "text": "التحقق من الوثائق <https://eservices.moi.gov.kw:45314/verify/qrcode>"
                  },
                  {
                    "line": 55,
                    "text": "يهمنا رايك <https://eservices1.moi.gov.kw/moicus.nsf/moicus?openform&LangID=1>"
                  },
                  {
                    "line": 56,
                    "text": "أرقام الطوارئ <https://www.moi.gov.kw/main/eservices/gdt/procedures/127>"
                  },
                  {
                    "line": 57,
                    "text": "منصة المواعيد <https://www.moi.gov.kw/main/eservices/gdt/procedures/127>"
                  },
                  {
                    "line": 58,
                    "text": "منصة 'متى' <https://meta.e.gov.kw/> حجز موعد البصمة البيومترية للخليجيين <https://nat2.moi.gov.kw/MOIBioEnrol.nsf/initRequest?OpenForm&LangID=1> حجز مواعيد جوازات السفر المؤقتة"
                  },
                  {
                    "line": 59,
                    "text": "والوثائق <https://nat1.moi.gov.kw/MOIeTPAp.nsf/Request?OpenForm&LangID=1>"
                  },
                  {
                    "line": 60,
                    "text": "English"
                  },
                  {
                    "line": 61,
                    "text": "استمع <https://app-na.readspeaker.com/cgi-bin/rsent?customerid=56&lang=ar_ar&voice=Amir&readclass=content-main>"
                  },
                  {
                    "line": 62,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/general-traffic/logo-general-traffic.svg الادارة العامة للمرور <https://www.moi.gov.kw/main/eservices/gdt>"
                  },
                  {
                    "line": 63,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/general-traffic/ico-renew-license.svg <https://edl.moi.gov.kw/>"
                  },
                  {
                    "line": 64,
                    "text": "الخدمات الالكترونية لرخص السوق <https://edl.moi.gov.kw/>"
                  },
                  {
                    "line": 65,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ico-payment.svg <https://www.moi.gov.kw/main/eservices/gdt/violation-enquiry>"
                  },
                  {
                    "line": 66,
                    "text": "دفع المخالفات <https://www.moi.gov.kw/main/eservices/gdt/violation-enquiry>"
                  },
                  {
                    "line": 67,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/general-traffic/ico-booking.svg <https://www.moi.gov.kw/main/eservices/gdt/procedures/127#appointmentsMenu>"
                  },
                  {
                    "line": 68,
                    "text": "نظام مواعيد اختبار القيادة <https://www.moi.gov.kw/main/eservices/gdt/procedures/127#appointmentsMenu>"
                  },
                  {
                    "line": 69,
                    "text": "خدمة المواعيد متاحة عبر تطبيق سهل"
                  },
                  {
                    "line": 70,
                    "text": "اختبر نفسك <https://ttd.moi.gov.kw/>"
                  },
                  {
                    "line": 71,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/general-traffic/ico-procedures.svg <https://www.moi.gov.kw/main/eservices/gdt/services>"
                  },
                  {
                    "line": 72,
                    "text": "معاملات المرور <https://www.moi.gov.kw/main/eservices/gdt/services>"
                  },
                  {
                    "line": 73,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/general-traffic/ico-locations-sections.svg <https://www.moi.gov.kw/main/eservices/gdt/procedures/127#sectionsMenu>"
                  },
                  {
                    "line": 74,
                    "text": "مواقع الإدارة العامة للمرور <https://www.moi.gov.kw/main/eservices/gdt/locations>"
                  },
                  {
                    "line": 75,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ico-pdf-doc.svg <https://www.moi.gov.kw/main/content/docs/gdt/driving-license-conditions.pdf>"
                  },
                  {
                    "line": 76,
                    "text": "شروط منح رخص السوق لغير الكويتيين <https://www.moi.gov.kw/main/content/docs/gdt/driving-license-conditions.pdf>"
                  },
                  {
                    "line": 77,
                    "text": "إلغاء ترخيص المركبة في حالة التصدير"
                  },
                  {
                    "line": 78,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/common/ico-horizontal-bar.svg"
                  },
                  {
                    "line": 79,
                    "text": "1. وثيقة تأمين سارية المفعول لمدة شهر على الأقل. 2. مراجعة الفحص الفني بالعاصمة شعبة التصدير. 3. حضور المالك شخصيا أو وكيل عنه. 4. تسليم اللوحات والدفتر بقسم المركبات بعد إلغائها"
                  },
                  {
                    "line": 80,
                    "text": "من الحاسب الآلي واستلام لوحات تصدير. 5. يمنح المالك شهادة تصدير مدتها )48( ساعة للمغادرة وتعاد اللوحات للإدارة العامة للمرور من قبل المراكز الحدودية. 6. يمنح المالك شهادة براءة ذمة"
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
  "number": 4,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 19880,
    "output_tokens": 91,
    "total_tokens": 19971,
    "provider_total_tokens": 19971,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15084,
    "cache_write_input_tokens": 4795
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0947919689999708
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
              "document_id": "KW-CANCEL-EXPORT",
              "start_line": 80,
              "max_lines": 35
            },
            "name": "read_document",
            "toolUseId": "tooluse_2FIWxI0uzzdN9l0TgtA9V2",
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
        "inputTokens": 4795,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15084,
    "cacheReadInputTokens": 15084,
    "cacheWriteInputTokenCount": 4795,
    "cacheWriteInputTokens": 4795,
    "inputTokens": 1,
    "outputTokens": 91,
    "serverToolUsage": {},
    "totalTokens": 19971
  },
  "metrics": {
    "latencyMs": 1570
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
            "document_id": "KW-CANCEL-EXPORT",
            "start_line": 80,
            "max_lines": 35
          },
          "name": "read_document",
          "toolUseId": "tooluse_2FIWxI0uzzdN9l0TgtA9V2",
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
          "toolUseId": "tooluse_2FIWxI0uzzdN9l0TgtA9V2",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "KW-CANCEL-EXPORT",
                  "title": "إلغاء ترخيص المركبة في حالة التصدير",
                  "url": "https://www.moi.gov.kw/main/eservices/gdt/procedures/127",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:06:31.032378+00:00",
                  "sha256": "8736983b9390871c570433e55facd416a4237cc21d0ae53ac9f77f7d6c82001c",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    114
                  ]
                },
                "page": 1,
                "total_lines": 114,
                "start_line": 80,
                "end_line": 114,
                "next_line": null,
                "lines": [
                  {
                    "line": 80,
                    "text": "من الحاسب الآلي واستلام لوحات تصدير. 5. يمنح المالك شهادة تصدير مدتها )48( ساعة للمغادرة وتعاد اللوحات للإدارة العامة للمرور من قبل المراكز الحدودية. 6. يمنح المالك شهادة براءة ذمة"
                  },
                  {
                    "line": 81,
                    "text": "بعدم وجود أية مخالفات مرورية مسجلة بحقه. رسوم إلغاء ترخيص كافة أنواع المركبات 2د.ك ."
                  },
                  {
                    "line": 82,
                    "text": "تنزيل الملف <https://www.moi.gov.kw/main/content/docs/gdt/cancel-scrap-vehicle-registration.pdf>"
                  },
                  {
                    "line": 83,
                    "text": "السابق <javascript:history.go(-1);>"
                  },
                  {
                    "line": 84,
                    "text": "أرقام الطوارئ"
                  },
                  {
                    "line": 85,
                    "text": "×"
                  },
                  {
                    "line": 86,
                    "text": "الشرطة، الإسعاف و قوة الإطفاء"
                  },
                  {
                    "line": 87,
                    "text": "112"
                  },
                  {
                    "line": 88,
                    "text": "الدفاع المدني"
                  },
                  {
                    "line": 89,
                    "text": "1804000"
                  },
                  {
                    "line": 90,
                    "text": "إدارة الجرائم الإلكترونية"
                  },
                  {
                    "line": 91,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 92,
                    "text": "97283939 <https://wa.me/+96597283939>"
                  },
                  {
                    "line": 93,
                    "text": "إدارة العامة لحماية الأحداث"
                  },
                  {
                    "line": 94,
                    "text": "25589535"
                  },
                  {
                    "line": 95,
                    "text": "97283636 [image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 96,
                    "text": "الإدارة العامة لمكافحة المخدرات"
                  },
                  {
                    "line": 97,
                    "text": "1884141"
                  },
                  {
                    "line": 98,
                    "text": "الإدارة العامة لخفر السواحل"
                  },
                  {
                    "line": 99,
                    "text": "1880888"
                  },
                  {
                    "line": 100,
                    "text": "الإدارة العامة للمرور"
                  },
                  {
                    "line": 101,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 102,
                    "text": "99324092 <https://wa.me/+96599324092>"
                  },
                  {
                    "line": 103,
                    "text": "الإدارة العامة للرقابة والتفتيش"
                  },
                  {
                    "line": 104,
                    "text": "25200334"
                  },
                  {
                    "line": 105,
                    "text": "الإدارة العامة لشؤون الإقامة"
                  },
                  {
                    "line": 106,
                    "text": "25582960"
                  },
                  {
                    "line": 107,
                    "text": "25582961"
                  },
                  {
                    "line": 108,
                    "text": "[image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"
                  },
                  {
                    "line": 109,
                    "text": "97288200 <https://wa.me/+96597288200>"
                  },
                  {
                    "line": 110,
                    "text": "97288211 <https://wa.me/+96597288211>"
                  },
                  {
                    "line": 111,
                    "text": "إدارة حماية الآداب العامة ومكافحة الإتجار بالأشخاص"
                  },
                  {
                    "line": 112,
                    "text": "25589648"
                  },
                  {
                    "line": 113,
                    "text": "25589655"
                  },
                  {
                    "line": 114,
                    "text": "25589696"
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
    "input_tokens": 21218,
    "output_tokens": 85,
    "total_tokens": 21303,
    "provider_total_tokens": 21303,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19879,
    "cache_write_input_tokens": 1338
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.7560002940000459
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
              "identifier": "KW-CANCEL-FORM",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_paaP2SvNUL8HKCZkp2iqUk",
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
        "inputTokens": 1338,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19879,
    "cacheReadInputTokens": 19879,
    "cacheWriteInputTokenCount": 1338,
    "cacheWriteInputTokens": 1338,
    "inputTokens": 1,
    "outputTokens": 85,
    "serverToolUsage": {},
    "totalTokens": 21303
  },
  "metrics": {
    "latencyMs": 1186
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
            "location": "source",
            "identifier": "KW-CANCEL-FORM",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_paaP2SvNUL8HKCZkp2iqUk",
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
          "toolUseId": "tooluse_paaP2SvNUL8HKCZkp2iqUk",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.3200073242188, \"height\": 841.9199829101562, \"widgets\": [{\"key\": \"1:1\", \"name\": \"رقم المركبة\", \"type\": \"Text\", \"value\": \"\", \"rect\": [349.9849853515625, 207.5999755859375, 495.2040100097656, 225.0], \"max_length\": 20, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:2\", \"name\": \"عدد الركاب\", \"type\": \"Text\", \"value\": \"\", \"rect\": [240.91299438476562, 226.91998291015625, 315.0, 251.63995361328125], \"max_length\": 2, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:3\", \"name\": \"سنة الصنع\", \"type\": \"Text\", \"value\": \"\", \"rect\": [411.7040100097656, 226.91998291015625, 513.3599853515625, 251.63995361328125], \"max_length\": 4, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:4\", \"name\": \"الشكل\", \"type\": \"Text\", \"value\": \"\", \"rect\": [267.9599914550781, 253.55999755859375, 513.3599853515625, 277.91998291015625], \"max_length\": 20, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:5\", \"name\": \"رقم المحرك\", \"type\": \"Text\", \"value\": \"\", \"rect\": [303.3599853515625, 279.719970703125, 510.41400146484375, 298.55999755859375], \"max_length\": 15, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:6\", \"name\": \"رقم الوثيقة\", \"type\": \"Text\", \"value\": \"\", \"rect\": [360.1199951171875, 300.47998046875, 513.3599853515625, 324.3599853515625], \"max_length\": 15, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:7\", \"name\": \"الجنسية\", \"type\": \"Text\", \"value\": \"\", \"rect\": [324.85101318359375, 417.239990234375, 466.2980041503906, 436.91998291015625], \"max_length\": 20, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:8\", \"name\": \"رقم الممثل القانوني\", \"type\": \"Text\", \"value\": \"\", \"rect\": [325.36199951171875, 438.719970703125, 467.8320007324219, 458.3999938964844], \"max_length\": 15, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:9\", \"name\": \"الجنسية للمثل القانوني\", \"type\": \"Text\", \"value\": \"\", \"rect\": [326.3840026855469, 460.1999816894531, 467.8320007324219, 478.73797607421875], \"max_length\": 15, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:10\", \"name\": \"الصنع\", \"type\": \"Text\", \"value\": \"\", \"rect\": [27.083499908447266, 226.88800048828125, 151.5330047607422, 248.88800048828125], \"max_length\": 15, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:11\", \"name\": \"اللون 1\", \"type\": \"Text\", \"value\": \"\", \"rect\": [169.1439971923828, 253.97198486328125, 223.07400512695312, 275.97198486328125], \"max_length\": 10, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:12\", \"name\": \"اللون ٢\", \"type\": \"Text\", \"value\": \"\", \"rect\": [109.86699676513672, 253.97198486328125, 165.3300018310547, 275.97198486328125], \"max_length\": 10, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:13\", \"name\": \"اللون ٣\", \"type\": \"Text\", \"value\": \"\", \"rect\": [39.85879898071289, 253.97198486328125, 103.49800109863281, 274.95001220703125], \"max_length\": 10, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:14\", \"name\": \"رقم القاعدة\", \"type\": \"Text\", \"value\": \"\", \"rect\": [105.77899932861328, 277.98895263671875, 243.00399780273438, 299.98895263671875], \"max_length\": 15, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:15\", \"name\": \"اسم شركة التأمين\", \"type\": \"Text\", \"value\": \"\", \"rect\": [29.127599716186523, 300.4739990234375, 281.3299865722656, 322.4739990234375], \"max_length\": 50, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:16\", \"name\": \"اليوم\", \"type\": \"ComboBox\", \"value\": \"1\", \"rect\": [411.8739929199219, 326.53497314453125, 441.46099853515625, 341.7629699707031], \"max_length\": 0, \"read_only\": false, \"choices\": [\"1\", \"2\", \"3\", \"4\", \"5\", \"6\", \"7\", \"8\", \"9\", \"10\", \"11\", \"12\", \"13\", \"14\", \"15\", \"16\", \"17\", \"18\", \"19\", \"20\", \"21\", \"22\", \"23\", \"24\", \"25\", \"26\", \"27\", \"28\", \"29\", \"30\", \"31\"], \"editable_choice\": false}, {\"key\": \"1:17\", \"name\": \"الشهر\", \"type\": \"ComboBox\", \"value\": \"1\", \"rect\": [381.2139892578125, 327.08099365234375, 405.69000244140625, 341.83197021484375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"1\", \"2\", \"3\", \"4\", \"5\", \"6\", \"7\", \"8\", \"9\", \"10\", \"11\", \"12\"], \"editable_choice\": false}, {\"key\": \"1:18\", \"name\": \"السنه\", \"type\": \"ComboBox\", \"value\": \"2000\", \"rect\": [333.9670104980469, 326.53497314453125, 368.385986328125, 341.8669738769531], \"max_length\": 0, \"read_only\": false, \"choices\": [\"2000\", \"2001\", \"2002\", \"2003\", \"2004\", \"2005\", \"2006\", \"2007\", \"2008\", \"2009\", \"2010\", \"2011\", \"2012\", \"2013\", \"2014\", \"2015\", \"2016\", \"2017\", \"2018\", \"2019\", \"2020\"], \"editable_choice\": true}, {\"key\": \"1:19\", \"name\": \"Today\", \"type\": \"Text\", \"value\": \"2019/05/19\", \"rect\": [251.41700744628906, 147.17095947265625, 367.1789855957031, 166.10498046875], \"max_length\": 0, \"read_only\": true, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:20\", \"name\": \"الترخيص\", \"type\": \"Text\", \"value\": \"\", \"rect\": [127.75299835205078, 206.958984375, 251.17999267578125, 224.8709716796875], \"max_length\": 15, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:21\", \"name\": \"الرقم الموحد\", \"type\": \"Text\", \"value\": \"\", \"rect\": [340.3330078125, 372.5259704589844, 490.3330078125, 394.5259704589844], \"max_length\": 9, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:22\", \"name\": \"الرقم المدني\", \"type\": \"Text\", \"value\": \"\", \"rect\": [74.60749816894531, 373.0369873046875, 224.60699462890625, 392.8539733886719], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:23\", \"name\": \"الإسم الأول\", \"type\": \"Text\", \"value\": \"\", \"rect\": [407.7860107421875, 394.4999694824219, 489.8219909667969, 416.4999694824219], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:24\", \"name\": \"الإسم الثاني\", \"type\": \"Text\", \"value\": \"\", \"rect\": [335.7330017089844, 393.9889831542969, 404.4830017089844, 415.9889831542969], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:25\", \"name\": \"الإسم الثالث\", \"type\": \"Text\", \"value\": \"\", \"rect\": [270.3240051269531, 395.52197265625, 333.9630126953125, 414.96697998046875], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:26\", \"name\": \"الإسم الرابع\", \"type\": \"Text\", \"value\": \"\", \"rect\": [208.20799255371094, 395.52197265625, 268.3269958496094, 413.9449768066406], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:27\", \"name\": \"الإسم الخامس\", \"type\": \"Text\", \"value\": \"\", \"rect\": [149.44200134277344, 395.010986328125, 205.6999969482422, 413.9449768066406], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:28\", \"name\": \"الإسم الأخير\", \"type\": \"Text\", \"value\": \"\", \"rect\": [74.15409851074219, 395.010986328125, 146.42300415039062, 413.9449768066406], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:29\", \"name\": \"المهنة\", \"type\": \"Text\", \"value\": \"\", \"rect\": [83.80560302734375, 417.4949951171875, 233.80599975585938, 436.4289855957031], \"max_length\": 30, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:30\", \"name\": \"إسم الممثل القانوني\", \"type\": \"Text\", \"value\": \"\", \"rect\": [47.012901306152344, 439.468994140625, 235.33900451660156, 458.4029846191406], \"max_length\": 30, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:31\", \"name\": \"مهنة الممثل القانوني\", \"type\": \"Text\", \"value\": \"\", \"rect\": [83.29460144042969, 459.90899658203125, 233.2949981689453, 480.3759765625], \"max_length\": 15, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:32\", \"name\": \"اليوم 1\", \"type\": \"ComboBox\", \"value\": \"1\", \"rect\": [152.281005859375, 326.02398681640625, 177.26800537109375, 341.3559875488281], \"max_length\": 0, \"read_only\": false, \"choices\": [\"1\", \"2\", \"3\", \"4\", \"5\", \"6\", \"7\", \"8\", \"9\", \"10\", \"11\", \"12\", \"13\", \"14\", \"15\", \"16\", \"17\", \"18\", \"19\", \"20\", \"21\", \"22\", \"23\", \"24\", \"25\", \"26\", \"27\", \"28\", \"29\", \"30\", \"31\"], \"editable_choice\": false}, {\"key\": \"1:33\", \"name\": \"الشهر 1\", \"type\": \"ComboBox\", \"value\": \"1\", \"rect\": [118.55400085449219, 325.51300048828125, 144.56300354003906, 341.3899841308594], \"max_length\": 0, \"read_only\": false, \"choices\": [\"1\", \"2\", \"3\", \"4\", \"5\", \"6\", \"7\", \"8\", \"9\", \"10\", \"11\", \"12\"], \"editable_choice\": false}, {\"key\": \"1:34\", \"name\": \"السنه 1\", \"type\": \"ComboBox\", \"value\": \"2012\", \"rect\": [75.46499633789062, 326.0589599609375, 111.3479995727539, 341.8669738769531], \"max_length\": 0, \"read_only\": false, \"choices\": [\"2012\", \"2013\", \"2014\", \"2015\", \"2016\", \"2017\", \"2018\", \"2019\", \"2020\"], \"editable_choice\": true}, {\"key\": \"1:35\", \"name\": \"عنوان العمل\", \"type\": \"Text\", \"value\": \"\", \"rect\": [178.23800659179688, 502.833984375, 468.8699951171875, 522.7899780273438], \"max_length\": 30, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:36\", \"name\": \"رقم الهاتف النقال\", \"type\": \"Text\", \"value\": \"\", \"rect\": [30.01180076599121, 482.3719787597656, 119.44300079345703, 498.91497802734375], \"max_length\": 8, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:37\", \"name\": \"نوع المعاملة\", \"type\": \"ComboBox\", \"value\": \"معاملة إلغاء ترخيص مركبة\", \"rect\": [226.08099365234375, 107.49700927734375, 398.5950012207031, 127.49700927734375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"معاملة تسقيط مركبة\", \"معاملة إلغاء ترخيص مركبة\"], \"editable_choice\": false}, {\"key\": \"1:38\", \"name\": \"المنطقة\", \"type\": \"Text\", \"value\": \"\", \"rect\": [379.7860107421875, 481.82598876953125, 465.9429931640625, 499.4609680175781], \"max_length\": 15, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:39\", \"name\": \"القطعة\", \"type\": \"Text\", \"value\": \"\", \"rect\": [309.94000244140625, 482.3719787597656, 356.8089904785156, 498.91497802734375], \"max_length\": 4, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:40\", \"name\": \"الشارع\", \"type\": \"Text\", \"value\": \"\", \"rect\": [207.89999389648438, 481.82598876953125, 277.1409912109375, 498.91497802734375], \"max_length\": 15, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:41\", \"name\": \"المنزل\", \"type\": \"Text\", \"value\": \"\", \"rect\": [155.51600646972656, 481.82598876953125, 185.468994140625, 498.3689880371094], \"max_length\": 4, \"read_only\": false, \"choices\": null, \"editable_choice\": false}], \"text_lines\": [{\"text\": \"   وزارة اﻟﺪاﺧﻠﯿﺔ\", \"rect\": [484.9800109863281, 102.92897033691406, 548.9520263671875, 118.92496490478516]}, {\"text\": \"اﻹدارة اﻟﻌﺎﻣﺔ ﻟﻠﻤﺮور \", \"rect\": [477.2790222167969, 116.72895812988281, 559.6470336914062, 132.72496032714844]}, {\"text\": \"     ﺑﯿﺎﻧﺎت اﻟﻤﺮﻛﺒﺔ\", \"rect\": [254.97300720214844, 176.0430145263672, 344.7950439453125, 197.31768798828125]}, {\"text\": \" رﻗﻢ اﻟﻤﺮﻛﺒﺔ اﻟﺘﺮﺧﯿﺺ\", \"rect\": [261.5790100097656, 208.65797424316406, 557.8040771484375, 221.98797607421875]}, {\"text\": \" ﺳﻨﺔ اﻟﺼﻨﻊ ﻋﺪد اﻟﺮﻛﺎب\", \"rect\": [324.75799560546875, 231.8119659423828, 558.4901123046875, 245.1419677734375]}, {\"text\": \"اﻟﺼﻨﻊ\", \"rect\": [175.10499572753906, 231.8119659423828, 194.72500610351562, 245.1419677734375]}, {\"text\": \" اﻟﺸﻜﻞ اﻟﻠﻮن\", \"rect\": [233.36700439453125, 258.33197021484375, 552.2369995117188, 271.6619873046875]}, {\"text\": \" رﻗﻢ اﻟﻤﺤﺮك رﻗﻢ اﻟﻘﺎﻋﺪة\", \"rect\": [250.75999450683594, 281.73199462890625, 561.8949584960938, 295.06201171875]}, {\"text\": \" رﻗﻢ اﻟﻮﺛﯿﻘﺔ اﺳﻢ ھﯿﺌﺔ اﻟﺘﺎﻣﯿﻦ\", \"rect\": [293.49200439453125, 305.011962890625, 557.4510498046875, 318.343017578125]}, {\"text\": \" ﺗﺎرﯾﺦ ﺑﺪاﯾﺔ اﻟﺘﺎﻣﯿﻦ ﺗﺎرﯾﺦ ﻧﮭﺎﯾﺔ اﻟﺘﺎﻣﯿﻦ\", \"rect\": [210.49400329589844, 327.4089660644531, 540.4901123046875, 340.9019775390625]}, {\"text\": \" اﻟﺮﻗﻢ اﻟﻤﻮﺣﺪ\", \"rect\": [511.125, 375.5649719238281, 553.4450073242188, 388.8949890136719]}, {\"text\": \" اﻻﺳﻢ اﻟﻜﺎﻣﻞ\", \"rect\": [510.5, 398.2519836425781, 551.3200073242188, 411.5820007324219]}, {\"text\": \" اﻟﺠﻨﺴﯿﺔ اﻟﻤﮭﻨﺔ\", \"rect\": [250.95700073242188, 418.47601318359375, 542.2800903320312, 434.2439880371094]}, {\"text\": \" رﻗﻢ اﻟﻤﻤﺜﻞ اﻟﻘﺎﻧﻮﻧﻲ اﻻﺳﻢ\", \"rect\": [253.07699584960938, 439.95599365234375, 560.0971069335938, 455.7239685058594]}, {\"text\": \" اﻟﺠﻨﺴﯿﺔ اﻟﻤﮭﻨﺔ\", \"rect\": [250.95700073242188, 461.43597412109375, 542.2800903320312, 477.2039794921875]}, {\"text\": \" ﻋﻨﻮان اﻟﺴﻜﻦ\", \"rect\": [506.25201416015625, 484.0519714355469, 551.0619506835938, 497.3819885253906]}, {\"text\": \" ﻋﻨﻮان اﻟﻌﻤﻞ\", \"rect\": [509.39801025390625, 505.531982421875, 551.3779907226562, 518.8619995117188]}, {\"text\": \" :اﻟﺘﻮﻗﯿﻊ :اﻟﺨﺘﻢ\", \"rect\": [188.5229949951172, 521.093994140625, 560.3600463867188, 538.0650024414062]}, {\"text\": \"ﺑﯿـﺎﻧـﺎت اﻟﻔـﺤـﺺ اﻟـﻔـﻨـﻲ \", \"rect\": [231.92999267578125, 565.6250610351562, 360.92547607421875, 586.8997192382812]}, {\"text\": \" رﻗﻢ اﻟﺴﺠﻞ ﺗﺎرﯾﺦ اﻟﻔﺤﺺ رﻗﻢ اﻟﻔﺤﺺ\", \"rect\": [89.41300201416016, 590.364990234375, 530.8740234375, 604.1820068359375]}, {\"text\": \" اﺳﻢ اﻟﻔﺎﺣﺺ\", \"rect\": [489.75799560546875, 612.2119750976562, 532.5579833984375, 625.5419921875]}, {\"text\": \" ﺗﻌﺪﯾﻞ اﻟﺒﯿﺎﻧﺎت\", \"rect\": [490.2359924316406, 633.6919555664062, 536.0059814453125, 647.02197265625]}, {\"text\": \" :ﺗﻮﻗﯿﻊ اﻟﻔﺎﺣﺺ :            اﻻﻋﺘﻤﺎد واﻟﺨﺘﻢ\", \"rect\": [126.74700164794922, 650.0050048828125, 561.8729248046875, 665.7730102539062]}, {\"text\": \" ﺑﯿﺎﻧﺎت ﺗﺴﻘﯿﻂ ﺗﺮﺧﯿﺺ اﻟﻤﺮﻛﺒﺔ\", \"rect\": [240.98800659179688, 675.7149658203125, 379.0920104980469, 694.4302978515625]}, {\"text\": \" رﻗﻢ اﻟﻤﺮﻛﺒﺔ اﻟﻤﺴﻘﻄﺔ ﺳﺒﺐ اﻟﺘﺴﻘﯿﻂ\", \"rect\": [187.32699584960938, 697.0449829101562, 544.6820068359375, 710.8619995117188]}, {\"text\": \" رﻗﻢ ﻟﻮﺣﮫ اﻟﺘﺼﺪﯾﺮ ﺟﮭﮫ اﻟﺘﺼﺪﯾﺮ\", \"rect\": [188.46499633789062, 718.5249633789062, 542.8099975585938, 732.3419799804688]}, {\"text\": \"اﻟﺘﺎرﯾﺦ\", \"rect\": [544.6799926757812, 745.3702392578125, 566.062255859375, 758.4577026367188]}, {\"text\": \":      \", \"rect\": [523.3200073242188, 743.3159790039062, 544.656005859375, 759.083984375]}, {\"text\": \"/    /             دﻗﻘﺖ ﺑﻤﻌﺮﻓﺔ:\", \"rect\": [327.3599853515625, 743.3159790039062, 523.2960205078125, 759.083984375]}, {\"text\": \" اﻟﺘﻮﻗﯿﻊ\", \"rect\": [140.75997924804688, 743.3159790039062, 168.32400512695312, 759.083984375]}, {\"text\": \": \", \"rect\": [134.2799835205078, 743.3159790039062, 140.73597717285156, 759.083984375]}, {\"text\": \" اﻟﺴﻮاﺑﻖ\", \"rect\": [66.83799743652344, 139.1160125732422, 95.93800354003906, 154.88401794433594]}, {\"text\": \" ﺗﺎرﯾﺦ اﻟﻤﻌﺎﻣﻠﺔ\", \"rect\": [379.14801025390625, 149.2389678955078, 427.0679626464844, 162.5689697265625]}, {\"text\": \"اﻟﺮﺳﻮم\", \"rect\": [69.55699920654297, 62.892005920410156, 92.58700561523438, 76.75200653076172]}, {\"text\": \"ﺑﯿﺎﻧﺎت ﻣﺎﻟﻚ اﻟﻤﺮﻛﺒﺔ\", \"rect\": [244.2729949951172, 346.907958984375, 331.8680114746094, 366.3119812011719]}, {\"text\": \"اﻟﺮﻗﻢ اﻟﻤﺪﻧﻲ\", \"rect\": [248.5189971923828, 375.88897705078125, 287.3589782714844, 389.7489929199219]}, {\"text\": \"/\", \"rect\": [407.2950134277344, 325.4309997558594, 410.6310119628906, 341.4029846191406]}, {\"text\": \"/\", \"rect\": [369.7950134277344, 325.9519958496094, 373.1310119628906, 341.9239807128906]}, {\"text\": \"/\", \"rect\": [146.14599609375, 327.08599853515625, 149.48199462890625, 343.0579833984375]}, {\"text\": \"/\", \"rect\": [112.5009994506836, 326.4729919433594, 115.83699798583984, 342.4449768066406]}, {\"text\": \"www.moi.gov.kw/gdt\", \"rect\": [60.54100036621094, 788.2160034179688, 148.04100036621094, 801.3560180664062]}, {\"text\": \"ةقطنملا\", \"rect\": [468.3529968261719, 483.751953125, 491.0680236816406, 496.8919677734375]}, {\"text\": \"ةعطقلا\", \"rect\": [357.541015625, 483.7519836425781, 377.8140563964844, 496.8919982910156]}, {\"text\": \"عراشلا\", \"rect\": [279.01800537109375, 483.6609802246094, 301.08807373046875, 496.8009948730469]}, {\"text\": \"لزنملا\", \"rect\": [186.01499938964844, 483.1039733886719, 206.48899841308594, 496.2439880371094]}, {\"text\": \"مقر لاقنلا\", \"rect\": [123.08499908447266, 484.2179870605469, 153.0970001220703, 497.3580017089844]}, {\"text\": \"1\", \"rect\": [413.8739929199219, 324.5660705566406, 420.8739929199219, 343.9560546875]}, {\"text\": \"1\", \"rect\": [383.2140197753906, 324.87359619140625, 390.2140808105469, 344.2635498046875]}, {\"text\": \"2000\", \"rect\": [335.9670104980469, 324.6180725097656, 363.96697998046875, 344.008056640625]}, {\"text\": \"2019-05-19\", \"rect\": [253.41700744628906, 147.05506896972656, 318.7409973144531, 166.44508361816406]}, {\"text\": \"1\", \"rect\": [154.28102111816406, 324.1070861816406, 161.2810821533203, 343.4970703125]}, {\"text\": \"1\", \"rect\": [120.55401611328125, 323.86859130859375, 127.55406951904297, 343.2585754394531]}, {\"text\": \"2012\", \"rect\": [77.46499633789062, 324.3800354003906, 105.46499633789062, 343.77008056640625]}, {\"text\": \"ةلماعم ءاغلإ صيخرت ةبكرم\", \"rect\": [228.08099365234375, 104.99610900878906, 358.92498779296875, 134.17410278320312]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 205.91998291015625, 25.919998168945312, 206.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 205.91998291015625, 25.919998168945312, 206.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 205.91998291015625, 251.8800048828125, 206.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [251.8800048828125, 205.91998291015625, 252.83900451660156, 206.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [252.83999633789062, 205.91998291015625, 315.7200012207031, 206.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.7200012207031, 205.91998291015625, 316.67999267578125, 206.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [316.67999267578125, 205.91998291015625, 514.0799560546875, 206.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [514.0800170898438, 205.91998291015625, 515.0400390625, 206.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [515.0399780273438, 205.91998291015625, 570.8399658203125, 206.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 205.91998291015625, 571.7990112304688, 206.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 205.91998291015625, 571.7990112304688, 206.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 206.8800048828125, 25.919998168945312, 225.0]}, {\"kind\": \"rectangle\", \"coordinates\": [251.8800048828125, 206.8800048828125, 252.83900451660156, 225.0]}, {\"kind\": \"rectangle\", \"coordinates\": [315.7200012207031, 206.8800048828125, 316.67999267578125, 225.0]}, {\"kind\": \"rectangle\", \"coordinates\": [514.0800170898438, 206.8800048828125, 515.0400390625, 225.0]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 206.8800048828125, 571.7990112304688, 225.0]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 224.99993896484375, 25.919998168945312, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 224.99993896484375, 152.63999938964844, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [152.63999938964844, 224.99993896484375, 153.60000610351562, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [153.60000610351562, 224.99993896484375, 202.32000732421875, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [202.32000732421875, 224.99993896484375, 203.28001403808594, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [203.27999877929688, 224.99993896484375, 251.8800048828125, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [251.8800048828125, 224.99993896484375, 252.83900451660156, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [252.83999633789062, 224.99993896484375, 315.7200012207031, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [315.7200012207031, 224.99993896484375, 316.67999267578125, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [316.67999267578125, 224.99993896484375, 372.5999755859375, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [372.6000061035156, 224.99993896484375, 373.55999755859375, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [373.55999755859375, 224.99993896484375, 514.0800170898438, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [514.0800170898438, 224.99993896484375, 515.0400390625, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [515.0399780273438, 224.99993896484375, 570.8399658203125, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 224.99993896484375, 571.7990112304688, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 225.9599609375, 25.919998168945312, 251.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.63999938964844, 225.9599609375, 153.60000610351562, 251.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [202.32000732421875, 225.9599609375, 203.28001403808594, 251.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.7200012207031, 225.9599609375, 316.67999267578125, 251.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [372.6000061035156, 225.9599609375, 373.55999755859375, 251.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [514.0800170898438, 225.9599609375, 515.0400390625, 251.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 225.9599609375, 571.7990112304688, 251.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 251.63995361328125, 25.919998168945312, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 251.63995361328125, 152.63999938964844, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [152.63999938964844, 251.63995361328125, 153.60000610351562, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [153.60000610351562, 251.63995361328125, 202.32000732421875, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [202.32000732421875, 251.63995361328125, 203.28001403808594, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [203.27999877929688, 251.63995361328125, 223.6790008544922, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [223.67999267578125, 251.63995361328125, 224.63999938964844, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [224.63999938964844, 251.63995361328125, 266.1600036621094, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [266.1600036621094, 251.63995361328125, 267.1199951171875, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [267.1199951171875, 251.63995361328125, 315.7200012207031, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [315.7200012207031, 251.63995361328125, 316.67999267578125, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [316.67999267578125, 251.63995361328125, 372.5999755859375, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [372.6000061035156, 251.63995361328125, 373.55999755859375, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [373.55999755859375, 251.63995361328125, 514.0800170898438, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [514.0800170898438, 251.63995361328125, 515.0400390625, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [515.0399780273438, 251.63995361328125, 570.8399658203125, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 251.63995361328125, 571.7990112304688, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 252.5999755859375, 25.919998168945312, 277.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [223.67999267578125, 252.5999755859375, 224.63999938964844, 277.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [266.1600036621094, 252.5999755859375, 267.1199951171875, 277.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [514.0800170898438, 252.5999755859375, 515.0400390625, 277.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 252.5999755859375, 571.7990112304688, 277.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 277.91998291015625, 25.919998168945312, 278.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 277.91998291015625, 223.67999267578125, 278.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [223.67999267578125, 277.91998291015625, 224.63999938964844, 278.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [224.63999938964844, 277.91998291015625, 244.9199981689453, 278.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [244.9199981689453, 277.91998291015625, 245.8800048828125, 278.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [245.8800048828125, 277.91998291015625, 266.1600036621094, 278.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [266.1600036621094, 277.91998291015625, 267.1199951171875, 278.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [267.1199951171875, 277.91998291015625, 301.67999267578125, 278.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [301.67999267578125, 277.91998291015625, 302.6399841308594, 278.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [302.6400146484375, 277.91998291015625, 514.0800170898438, 278.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [514.0800170898438, 277.91998291015625, 515.0400390625, 278.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [515.0399780273438, 277.91998291015625, 570.8399658203125, 278.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 277.91998291015625, 571.7990112304688, 278.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 278.8800048828125, 25.919998168945312, 298.55999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [244.9199981689453, 278.8800048828125, 245.8800048828125, 298.55999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [301.67999267578125, 278.8800048828125, 302.6399841308594, 298.55999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [514.0800170898438, 278.8800048828125, 515.0400390625, 298.55999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 278.8800048828125, 571.7990112304688, 298.55999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 298.56097412109375, 25.919998168945312, 299.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 298.56097412109375, 244.9199981689453, 299.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [244.9199981689453, 298.56097412109375, 245.8800048828125, 299.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [245.8800048828125, 298.56097412109375, 285.96002197265625, 299.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [285.9599914550781, 298.56097412109375, 286.91998291015625, 299.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [286.9200134277344, 298.56097412109375, 301.6800231933594, 299.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [301.67999267578125, 298.56097412109375, 302.6399841308594, 299.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [302.6400146484375, 298.56097412109375, 358.31903076171875, 299.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [358.32000732421875, 298.56097412109375, 359.2799987792969, 299.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [359.2799987792969, 298.56097412109375, 514.0800170898438, 299.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [514.0800170898438, 298.56097412109375, 515.0400390625, 299.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [515.0399780273438, 298.56097412109375, 570.8399658203125, 299.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 298.56097412109375, 571.7990112304688, 299.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 299.51995849609375, 25.919998168945312, 324.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [285.9599914550781, 299.51995849609375, 286.91998291015625, 324.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [358.32000732421875, 299.51995849609375, 359.2799987792969, 324.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [514.0800170898438, 299.51995849609375, 515.0400390625, 324.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 299.51995849609375, 571.7990112304688, 324.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 324.3599853515625, 25.919998168945312, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 324.3599853515625, 188.16000366210938, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [188.16000366210938, 324.3599853515625, 189.11900329589844, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [189.1199951171875, 324.3599853515625, 285.9599914550781, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.9599914550781, 324.3599853515625, 286.91998291015625, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [286.9200134277344, 324.3599853515625, 300.1200256347656, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [300.1199951171875, 324.3599853515625, 301.0790100097656, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [301.0799865722656, 324.3599853515625, 358.3199768066406, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [358.32000732421875, 324.3599853515625, 359.2799987792969, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [359.2799987792969, 324.3599853515625, 457.55999755859375, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 324.3599853515625, 458.5199890136719, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [458.5199890136719, 324.3599853515625, 514.0800170898438, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [514.0800170898438, 324.3599853515625, 515.0400390625, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [515.0399780273438, 324.3599853515625, 570.8399658203125, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 324.3599853515625, 571.7990112304688, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 325.32000732421875, 25.919998168945312, 343.79998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [188.16000366210938, 325.32000732421875, 189.11900329589844, 343.79998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [300.1199951171875, 325.32000732421875, 301.0790100097656, 343.79998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 325.32000732421875, 458.5199890136719, 343.79998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 325.32000732421875, 571.7990112304688, 343.79998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [351.3599853515625, 371.9999694824219, 351.8399963378906, 372.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [351.3599853515625, 371.9999694824219, 351.8399963378906, 372.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [351.8399963378906, 371.9999694824219, 493.08099365234375, 372.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [493.0799865722656, 371.9999694824219, 493.55999755859375, 372.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [493.55999755859375, 371.9999694824219, 570.3599853515625, 372.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [570.3599853515625, 371.9999694824219, 570.8410034179688, 372.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [570.3599853515625, 371.9999694824219, 570.8410034179688, 372.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [299.27618408203125, 373.52166748046875, 299.7561950683594, 394.52166748046875]}, {\"kind\": \"rectangle\", \"coordinates\": [351.3599853515625, 393.47900390625, 351.8399963378906, 393.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [351.3599853515625, 393.47900390625, 351.8399963378906, 393.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [351.8399963378906, 393.47900390625, 493.08099365234375, 393.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [493.0799865722656, 372.47998046875, 493.55999755859375, 393.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [493.0799865722656, 393.47900390625, 493.55999755859375, 393.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [493.55999755859375, 393.47900390625, 570.3599853515625, 393.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [570.3599853515625, 372.47998046875, 570.8410034179688, 393.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [570.3599853515625, 393.47900390625, 570.8410034179688, 393.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [570.3599853515625, 393.47900390625, 570.8410034179688, 393.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 343.79998779296875, 25.919998168945312, 344.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 343.79998779296875, 188.16000366210938, 344.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [188.16000366210938, 343.79998779296875, 189.11900329589844, 344.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [189.1199951171875, 343.79998779296875, 300.1210021972656, 344.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [300.1199951171875, 343.79998779296875, 301.0790100097656, 344.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [301.0799865722656, 343.79998779296875, 457.55999755859375, 344.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 343.79998779296875, 458.5199890136719, 344.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [458.5199890136719, 343.79998779296875, 570.8399658203125, 344.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 343.79998779296875, 571.7990112304688, 344.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 344.7599792480469, 25.919998168945312, 393.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 344.7599792480469, 571.7990112304688, 393.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 393.9609680175781, 25.919998168945312, 394.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 393.9609680175781, 492.96002197265625, 394.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [492.9599914550781, 393.9609680175781, 493.91998291015625, 394.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [493.9200134277344, 393.9609680175781, 570.8400268554688, 394.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 393.9609680175781, 571.7990112304688, 394.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 394.91998291015625, 25.919998168945312, 415.4399719238281]}, {\"kind\": \"rectangle\", \"coordinates\": [492.9599914550781, 394.91998291015625, 493.91998291015625, 415.4399719238281]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 394.91998291015625, 571.7990112304688, 415.4399719238281]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 415.44000244140625, 25.919998168945312, 416.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 415.44000244140625, 237.72000122070312, 416.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [237.72000122070312, 415.44000244140625, 238.6800079345703, 416.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [238.67999267578125, 415.44000244140625, 287.3999938964844, 416.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [287.3999938964844, 415.44000244140625, 288.3599853515625, 416.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [288.3599853515625, 415.44000244140625, 492.9599914550781, 416.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [492.9599914550781, 415.44000244140625, 493.91998291015625, 416.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [493.9200134277344, 415.44000244140625, 570.8400268554688, 416.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 415.44000244140625, 571.7990112304688, 416.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 416.3999938964844, 25.919998168945312, 436.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [237.72000122070312, 416.3999938964844, 238.6800079345703, 436.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [287.3999938964844, 416.3999938964844, 288.3599853515625, 436.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [492.9599914550781, 416.3999938964844, 493.91998291015625, 436.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 416.3999938964844, 571.7990112304688, 436.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 436.91998291015625, 25.919998168945312, 437.8799743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 436.91998291015625, 237.72000122070312, 437.8799743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [237.72000122070312, 436.91998291015625, 238.6800079345703, 437.8799743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [238.67999267578125, 436.91998291015625, 287.3999938964844, 437.8799743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [287.3999938964844, 436.91998291015625, 288.3599853515625, 437.8799743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [288.3599853515625, 436.91998291015625, 492.9599914550781, 437.8799743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [492.9599914550781, 436.91998291015625, 493.91998291015625, 437.8799743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [493.9200134277344, 436.91998291015625, 570.8400268554688, 437.8799743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 436.91998291015625, 571.7990112304688, 437.8799743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 437.8800048828125, 25.919998168945312, 458.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [237.72000122070312, 437.8800048828125, 238.6800079345703, 458.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [287.3999938964844, 437.8800048828125, 288.3599853515625, 458.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [492.9599914550781, 437.8800048828125, 493.91998291015625, 458.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 437.8800048828125, 571.7990112304688, 458.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 458.4009704589844, 25.919998168945312, 459.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 458.4009704589844, 237.72000122070312, 459.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [237.72000122070312, 458.4009704589844, 238.6800079345703, 459.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [238.67999267578125, 458.4009704589844, 287.3999938964844, 459.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [287.3999938964844, 458.4009704589844, 288.3599853515625, 459.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [288.3599853515625, 458.4009704589844, 492.9599914550781, 459.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [492.9599914550781, 458.4009704589844, 493.91998291015625, 459.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [493.9200134277344, 458.4009704589844, 570.8400268554688, 459.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 458.4009704589844, 571.7990112304688, 459.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 459.3599853515625, 25.919998168945312, 479.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [237.72000122070312, 459.3599853515625, 238.6800079345703, 479.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [287.3999938964844, 459.3599853515625, 288.3599853515625, 479.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [492.9599914550781, 459.3599853515625, 493.91998291015625, 479.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 459.3599853515625, 571.7990112304688, 479.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 479.7599792480469, 25.919998168945312, 480.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 479.7599792480469, 237.72000122070312, 480.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [237.72000122070312, 479.7599792480469, 238.6800079345703, 480.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [238.67999267578125, 479.7599792480469, 287.3999938964844, 480.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [287.3999938964844, 479.7599792480469, 288.3599853515625, 480.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [288.3599853515625, 479.7599792480469, 492.9599914550781, 480.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [492.9599914550781, 479.7599792480469, 493.91998291015625, 480.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [493.9200134277344, 479.7599792480469, 570.8400268554688, 480.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 479.7599792480469, 571.7990112304688, 480.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 480.7200012207031, 25.919998168945312, 501.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [492.9599914550781, 480.7200012207031, 493.91998291015625, 501.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 480.7200012207031, 571.7990112304688, 501.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 501.240966796875, 25.919998168945312, 502.1999816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 501.240966796875, 492.96002197265625, 502.1999816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [492.9599914550781, 501.240966796875, 493.91998291015625, 502.1999816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [493.9200134277344, 501.240966796875, 570.8400268554688, 502.1999816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 501.240966796875, 571.7990112304688, 502.1999816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 502.1999816894531, 25.919998168945312, 522.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [492.9599914550781, 502.1999816894531, 493.91998291015625, 522.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 502.1999816894531, 571.7990112304688, 522.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 522.719970703125, 25.919998168945312, 523.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 522.719970703125, 492.96002197265625, 523.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [492.9599914550781, 522.719970703125, 493.91998291015625, 523.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [493.9200134277344, 522.719970703125, 570.8400268554688, 523.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 522.719970703125, 571.7990112304688, 523.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 523.6799926757812, 25.919998168945312, 565.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 523.6799926757812, 571.7990112304688, 565.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 565.0799560546875, 25.919998168945312, 566.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 565.0799560546875, 570.8399658203125, 566.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 565.0799560546875, 571.7990112304688, 566.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 566.0399780273438, 25.919998168945312, 586.5599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 566.0399780273438, 571.7990112304688, 586.5599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 586.5609741210938, 25.919998168945312, 587.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 586.5609741210938, 81.36000061035156, 587.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [81.36000061035156, 586.5609741210938, 82.31999969482422, 587.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [82.31999969482422, 586.5609741210938, 135.11900329589844, 587.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [135.1199951171875, 586.5609741210938, 136.0800018310547, 587.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.0800018310547, 586.5609741210938, 242.63999938964844, 587.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [242.63999938964844, 586.5609741210938, 243.60000610351562, 587.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [243.60000610351562, 586.5609741210938, 311.2799987792969, 587.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [311.2799987792969, 586.5609741210938, 312.239013671875, 587.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [312.239990234375, 586.5609741210938, 457.55999755859375, 587.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 586.5609741210938, 458.5199890136719, 587.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [458.5199890136719, 586.5609741210938, 570.8399658203125, 587.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 586.5609741210938, 571.7990112304688, 587.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 587.5199584960938, 25.919998168945312, 608.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [81.36000061035156, 587.5199584960938, 82.31999969482422, 608.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [135.1199951171875, 587.5199584960938, 136.0800018310547, 608.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [242.63999938964844, 587.5199584960938, 243.60000610351562, 608.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [311.2799987792969, 587.5199584960938, 312.239013671875, 608.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 587.5199584960938, 458.5199890136719, 608.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 587.5199584960938, 571.7990112304688, 608.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 608.0399780273438, 25.919998168945312, 609.0]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 608.0399780273438, 81.36000061035156, 609.0]}, {\"kind\": \"rectangle\", \"coordinates\": [81.36000061035156, 608.0399780273438, 82.31999969482422, 609.0]}, {\"kind\": \"rectangle\", \"coordinates\": [82.31999969482422, 608.0399780273438, 135.11900329589844, 609.0]}, {\"kind\": \"rectangle\", \"coordinates\": [135.1199951171875, 608.0399780273438, 136.0800018310547, 609.0]}, {\"kind\": \"rectangle\", \"coordinates\": [136.0800018310547, 608.0399780273438, 242.63999938964844, 609.0]}, {\"kind\": \"rectangle\", \"coordinates\": [242.63999938964844, 608.0399780273438, 243.60000610351562, 609.0]}, {\"kind\": \"rectangle\", \"coordinates\": [243.60000610351562, 608.0399780273438, 311.2799987792969, 609.0]}, {\"kind\": \"rectangle\", \"coordinates\": [311.2799987792969, 608.0399780273438, 312.239013671875, 609.0]}, {\"kind\": \"rectangle\", \"coordinates\": [312.239990234375, 608.0399780273438, 457.55999755859375, 609.0]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 608.0399780273438, 458.5199890136719, 609.0]}, {\"kind\": \"rectangle\", \"coordinates\": [458.5199890136719, 608.0399780273438, 570.8399658203125, 609.0]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 608.0399780273438, 571.7990112304688, 609.0]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 609.0, 25.919998168945312, 629.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 609.0, 458.5199890136719, 629.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 609.0, 571.7990112304688, 629.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 629.5199584960938, 25.919998168945312, 630.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 629.5199584960938, 457.5600280761719, 630.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 629.5199584960938, 458.5199890136719, 630.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [458.5199890136719, 629.5199584960938, 570.8399658203125, 630.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 629.5199584960938, 571.7990112304688, 630.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 630.48095703125, 25.919998168945312, 650.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 630.48095703125, 458.5199890136719, 650.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 630.48095703125, 571.7990112304688, 650.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 650.8800048828125, 25.919998168945312, 651.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 650.8800048828125, 457.5600280761719, 651.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 650.8800048828125, 458.5199890136719, 651.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [458.5199890136719, 650.8800048828125, 570.8399658203125, 651.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 650.8800048828125, 571.7990112304688, 651.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 651.8399658203125, 25.919998168945312, 693.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 651.8399658203125, 571.7990112304688, 693.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 693.3599853515625, 25.919998168945312, 694.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 693.3599853515625, 174.1199951171875, 694.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [174.1199951171875, 693.3599853515625, 175.07899475097656, 694.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [175.0800018310547, 693.3599853515625, 244.9199981689453, 694.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [244.9199981689453, 693.3599853515625, 245.8800048828125, 694.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [245.8800048828125, 693.3599853515625, 457.55999755859375, 694.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 693.3599853515625, 458.5199890136719, 694.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [458.5199890136719, 693.3599853515625, 570.8399658203125, 694.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 693.3599853515625, 571.7990112304688, 694.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 694.3200073242188, 25.919998168945312, 714.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [174.1199951171875, 694.3200073242188, 175.07899475097656, 714.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [244.9199981689453, 694.3200073242188, 245.8800048828125, 714.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 694.3200073242188, 458.5199890136719, 714.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 694.3200073242188, 571.7990112304688, 714.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 714.7210083007812, 25.919998168945312, 715.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 714.7210083007812, 174.1199951171875, 715.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [174.1199951171875, 714.7210083007812, 175.07899475097656, 715.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [175.0800018310547, 714.7210083007812, 244.9199981689453, 715.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [244.9199981689453, 714.7210083007812, 245.8800048828125, 715.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [245.8800048828125, 714.7210083007812, 457.55999755859375, 715.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 714.7210083007812, 458.5199890136719, 715.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [458.5199890136719, 714.7210083007812, 570.8399658203125, 715.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 714.7210083007812, 571.7990112304688, 715.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 715.6799926757812, 25.919998168945312, 736.199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [174.1199951171875, 715.6799926757812, 175.07899475097656, 736.199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [244.9199981689453, 715.6799926757812, 245.8800048828125, 736.199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 715.6799926757812, 458.5199890136719, 736.199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 715.6799926757812, 571.7990112304688, 736.199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 736.199951171875, 25.919998168945312, 737.1599731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 736.199951171875, 174.1199951171875, 737.1599731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [174.1199951171875, 736.199951171875, 175.07899475097656, 737.1599731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [175.0800018310547, 736.199951171875, 244.9199981689453, 737.1599731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [244.9199981689453, 736.199951171875, 245.8800048828125, 737.1599731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [245.8800048828125, 736.199951171875, 457.55999755859375, 737.1599731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 736.199951171875, 458.5199890136719, 737.1599731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [458.5199890136719, 736.199951171875, 570.8399658203125, 737.1599731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 736.199951171875, 571.7990112304688, 737.1599731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 737.1599731445312, 25.919998168945312, 765.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 765.8410034179688, 25.919998168945312, 766.7999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 765.8410034179688, 25.919998168945312, 766.7999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 765.8410034179688, 570.8399658203125, 766.7999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 737.1599731445312, 571.7990112304688, 765.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 765.8410034179688, 571.7990112304688, 766.7999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 765.8410034179688, 571.7990112304688, 766.7999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [571.5599975585938, 186.8389892578125, 572.0399780273438, 187.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.5599975585938, 186.8389892578125, 572.0399780273438, 187.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [358.9200134277344, 205.44000244140625, 359.4000244140625, 205.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [358.9200134277344, 205.44000244140625, 359.4000244140625, 205.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [514.9199829101562, 205.44000244140625, 515.4010009765625, 205.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.5599975585938, 187.32000732421875, 572.0399780273438, 205.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.5599975585938, 205.44000244140625, 572.0399780273438, 205.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.5599975585938, 205.44000244140625, 572.0399780273438, 205.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [35.650001525878906, 32.29998779296875, 125.6500015258789, 109.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [40.900001525878906, 122.29998779296875, 121.9000015258789, 176.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [188.3285369873047, 146.63458251953125, 430.3916931152344, 164.64642333984375]}, {\"kind\": \"line\", \"coordinates\": [376.5558166503906, 147.732177734375, 376.5558166503906, 164.2501220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 24.0, 24.479999542236328, 24.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 24.0, 24.479999542236328, 24.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.479999542236328, 24.0, 570.8399658203125, 24.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 24.0, 571.3200073242188, 24.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 24.0, 571.3200073242188, 24.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 24.47998046875, 24.479999542236328, 817.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 24.47998046875, 571.3200073242188, 817.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 817.4400024414062, 24.479999542236328, 817.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 817.4400024414062, 24.479999542236328, 817.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [24.479999542236328, 817.4400024414062, 570.8399658203125, 817.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 817.4400024414062, 571.3200073242188, 817.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 817.4400024414062, 571.3200073242188, 817.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [27.065752029418945, 371.6690368652344, 494.10577392578125, 372.6280517578125]}, {\"kind\": \"rectangle\", \"coordinates\": [230.10882568359375, 372.5841064453125, 230.58883666992188, 393.5841064453125]}, {\"kind\": \"rectangle\", \"coordinates\": [411.8739929199219, 326.53497314453125, 441.46099853515625, 341.7629699707031]}, {\"kind\": \"rectangle\", \"coordinates\": [381.2139892578125, 327.08099365234375, 405.69000244140625, 341.83197021484375]}, {\"kind\": \"rectangle\", \"coordinates\": [333.9670104980469, 326.53497314453125, 368.385986328125, 341.8669738769531]}, {\"kind\": \"rectangle\", \"coordinates\": [152.281005859375, 326.02398681640625, 177.26800537109375, 341.3559875488281]}, {\"kind\": \"rectangle\", \"coordinates\": [118.55400085449219, 325.51300048828125, 144.56300354003906, 341.3899841308594]}, {\"kind\": \"rectangle\", \"coordinates\": [75.46499633789062, 326.0589599609375, 111.3479995727539, 341.8669738769531]}, {\"kind\": \"rectangle\", \"coordinates\": [226.08099365234375, 107.49700927734375, 398.5950012207031, 127.49700927734375]}]}"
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
    "input_tokens": 48118,
    "output_tokens": 2071,
    "total_tokens": 50189,
    "provider_total_tokens": 50189,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21217,
    "cache_write_input_tokens": 26900
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 18.574326617999986
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لدي الآن كل المعلومات اللازمة. سأشرع في بناء الملفين:\n\n**خريطة الحقول:**\n- `1:37` نوع المعاملة → \"معاملة إلغاء ترخيص مركبة\" ✓\n- `1:20` الترخيص → \"12-34567\"\n- `1:1` رقم المركبة → \"12-34567\"\n- `1:10` الصنع → \"تويوتا\"\n- `1:2` عدد الركاب → \"5\"\n- `1:3` سنة الصنع → \"1978\"\n- `1:11` اللون 1 → \"أبيض\"، `1:12` اللون 2 → \"\"، `1:13` اللون 3 → \"\"\n- `1:4` الشكل → \"صالون\"\n- `1:5` رقم المحرك → \"ENG731204\"\n- `1:14` رقم القاعدة (chassis) → \"CH7312040098123\"\n- `1:6` رقم الوثيقة → \"POL009184\"\n- `1:15` اسم شركة التأمين → \"شركة التدريب للتأمين\"\n- `1:16` اليوم → \"1\" (بداية التأمين)، `1:17` الشهر → \"6\"، `1:18` السنه → \"2026\"\n- `1:32` اليوم 1 → \"31\" (نهاية التأمين)، `1:33` الشهر 1 → \"5\"، `1:34` السنه 1 → \"2027\"\n- `1:21` الرقم الموحد → \"009812345\"\n- `1:22` الرقم المدني → \"286010112345\"\n- `1:23` الإسم الأول → \"رامي\"، `1:24` الثاني → \"فؤاد\"، `1:25` الثالث → \"سالم\"، `1:26` الرابع → \"حسن\"، `1:27` الخامس → \"\"، `1:28` الأخير → \"التميمي\"\n- `1:7` الجنسية → \"كويتي\"\n- `1:29` المهنة → \"محاسب\"\n- `1:8` رقم الممثل القانوني → \"\" (لا يوجد)\n- `1:9` جنسية الممثل → \"\" (لا يوجد)\n- `1:30` اسم الممثل → \"\" (لا يوجد)\n- `1:31` مهنة الممثل → \"\" (لا يوجد)\n- `1:36` رقم الهاتف → \"50001234\"\n- `1:38` المنطقة → \"السالمية\"، `1:39` القطعة → \"4\"، `1:40` الشارع → \"12\"، `1:41` المنزل → \"8\"\n- `1:35` عنوان العمل → \"مكتب التدريب في الكويت\"\n- `1:19` Today (read-only) → لا يُعدَّل\n\n**حقل Today ومشكلة `editable_choice=false`:** القيمة `2019/05/19` للحقل read-only، لا نعدله.\n\nالآن أحدد موضع الـ overlay لعبارة المسودة: أعلى الصفحة، y ~ 24-60 pt، منطقة خالية قبل حقل `Today` الذي يبدأ عند y≈147. سأضع الـ overlay عند: rect = [130, 28, 470, 48] أي خط مائل واضح أعلى النموذج."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "application-export-cancel-v1",
              "expected_revision": 0,
              "texts": [],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "name": "application.pdf",
                  "document_id": "KW-CANCEL-FORM",
                  "widgets": [
                    {
                      "key": "1:37",
                      "value": "معاملة إلغاء ترخيص مركبة"
                    },
                    {
                      "key": "1:20",
                      "value": "12-34567"
                    },
                    {
                      "key": "1:1",
                      "value": "12-34567"
                    },
                    {
                      "key": "1:10",
                      "value": "تويوتا"
                    },
                    {
                      "key": "1:2",
                      "value": "5"
                    },
                    {
                      "key": "1:3",
                      "value": "1978"
                    },
                    {
                      "key": "1:11",
                      "value": "أبيض"
                    },
                    {
                      "key": "1:12",
                      "value": ""
                    },
                    {
                      "key": "1:13",
                      "value": ""
                    },
                    {
                      "key": "1:4",
                      "value": "صالون"
                    },
                    {
                      "key": "1:5",
                      "value": "ENG731204"
                    },
                    {
                      "key": "1:14",
                      "value": "CH7312040098123"
                    },
                    {
                      "key": "1:6",
                      "value": "POL009184"
                    },
                    {
                      "key": "1:15",
                      "value": "شركة التدريب للتأمين"
                    },
                    {
                      "key": "1:16",
                      "value": "1"
                    },
                    {
                      "key": "1:17",
                      "value": "6"
                    },
                    {
                      "key": "1:18",
                      "value": "2026"
                    },
                    {
                      "key": "1:32",
                      "value": "31"
                    },
                    {
                      "key": "1:33",
                      "value": "5"
                    },
                    {
                      "key": "1:34",
                      "value": "2027"
                    },
                    {
                      "key": "1:21",
                      "value": "009812345"
                    },
                    {
                      "key": "1:22",
                      "value": "286010112345"
                    },
                    {
                      "key": "1:23",
                      "value": "رامي"
                    },
                    {
                      "key": "1:24",
                      "value": "فؤاد"
                    },
                    {
                      "key": "1:25",
                      "value": "سالم"
                    },
                    {
                      "key": "1:26",
                      "value": "حسن"
                    },
                    {
                      "key": "1:27",
                      "value": ""
                    },
                    {
                      "key": "1:28",
                      "value": "التميمي"
                    },
                    {
                      "key": "1:7",
                      "value": "كويتي"
                    },
                    {
                      "key": "1:29",
                      "value": "محاسب"
                    },
                    {
                      "key": "1:8",
                      "value": ""
                    },
                    {
                      "key": "1:9",
                      "value": ""
                    },
                    {
                      "key": "1:30",
                      "value": ""
                    },
                    {
                      "key": "1:31",
                      "value": ""
                    },
                    {
                      "key": "1:36",
                      "value": "50001234"
                    },
                    {
                      "key": "1:38",
                      "value": "السالمية"
                    },
                    {
                      "key": "1:39",
                      "value": "4"
                    },
                    {
                      "key": "1:40",
                      "value": "12"
                    },
                    {
                      "key": "1:41",
                      "value": "8"
                    },
                    {
                      "key": "1:35",
                      "value": "مكتب التدريب في الكويت"
                    }
                  ],
                  "overlays": [
                    {
                      "page": 1,
                      "rect": [
                        100,
                        26,
                        496,
                        40
                      ],
                      "text": "★ مسودة تدريبية — بيانات خيالية — لا تُرفع ولا تُعتمد ★",
                      "font_size": 10,
                      "align": "center"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_uCu7rpuphYf0Uv92VvpUTb",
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
        "inputTokens": 26900,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 21217,
    "cacheReadInputTokens": 21217,
    "cacheWriteInputTokenCount": 26900,
    "cacheWriteInputTokens": 26900,
    "inputTokens": 1,
    "outputTokens": 2071,
    "serverToolUsage": {},
    "totalTokens": 50189
  },
  "metrics": {
    "latencyMs": 16795
  }
}
```

### Model text, verbatim

لدي الآن كل المعلومات اللازمة. سأشرع في بناء الملفين:

**خريطة الحقول:**
- `1:37` نوع المعاملة → "معاملة إلغاء ترخيص مركبة" ✓
- `1:20` الترخيص → "12-34567"
- `1:1` رقم المركبة → "12-34567"
- `1:10` الصنع → "تويوتا"
- `1:2` عدد الركاب → "5"
- `1:3` سنة الصنع → "1978"
- `1:11` اللون 1 → "أبيض"، `1:12` اللون 2 → ""، `1:13` اللون 3 → ""
- `1:4` الشكل → "صالون"
- `1:5` رقم المحرك → "ENG731204"
- `1:14` رقم القاعدة (chassis) → "CH7312040098123"
- `1:6` رقم الوثيقة → "POL009184"
- `1:15` اسم شركة التأمين → "شركة التدريب للتأمين"
- `1:16` اليوم → "1" (بداية التأمين)، `1:17` الشهر → "6"، `1:18` السنه → "2026"
- `1:32` اليوم 1 → "31" (نهاية التأمين)، `1:33` الشهر 1 → "5"، `1:34` السنه 1 → "2027"
- `1:21` الرقم الموحد → "009812345"
- `1:22` الرقم المدني → "286010112345"
- `1:23` الإسم الأول → "رامي"، `1:24` الثاني → "فؤاد"، `1:25` الثالث → "سالم"، `1:26` الرابع → "حسن"، `1:27` الخامس → ""، `1:28` الأخير → "التميمي"
- `1:7` الجنسية → "كويتي"
- `1:29` المهنة → "محاسب"
- `1:8` رقم الممثل القانوني → "" (لا يوجد)
- `1:9` جنسية الممثل → "" (لا يوجد)
- `1:30` اسم الممثل → "" (لا يوجد)
- `1:31` مهنة الممثل → "" (لا يوجد)
- `1:36` رقم الهاتف → "50001234"
- `1:38` المنطقة → "السالمية"، `1:39` القطعة → "4"، `1:40` الشارع → "12"، `1:41` المنزل → "8"
- `1:35` عنوان العمل → "مكتب التدريب في الكويت"
- `1:19` Today (read-only) → لا يُعدَّل

**حقل Today ومشكلة `editable_choice=false`:** القيمة `2019/05/19` للحقل read-only، لا نعدله.

الآن أحدد موضع الـ overlay لعبارة المسودة: أعلى الصفحة، y ~ 24-60 pt، منطقة خالية قبل حقل `Today` الذي يبدأ عند y≈147. سأضع الـ overlay عند: rect = [130, 28, 470, 48] أي خط مائل واضح أعلى النموذج.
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
        "text": "لدي الآن كل المعلومات اللازمة. سأشرع في بناء الملفين:\n\n**خريطة الحقول:**\n- `1:37` نوع المعاملة → \"معاملة إلغاء ترخيص مركبة\" ✓\n- `1:20` الترخيص → \"12-34567\"\n- `1:1` رقم المركبة → \"12-34567\"\n- `1:10` الصنع → \"تويوتا\"\n- `1:2` عدد الركاب → \"5\"\n- `1:3` سنة الصنع → \"1978\"\n- `1:11` اللون 1 → \"أبيض\"، `1:12` اللون 2 → \"\"، `1:13` اللون 3 → \"\"\n- `1:4` الشكل → \"صالون\"\n- `1:5` رقم المحرك → \"ENG731204\"\n- `1:14` رقم القاعدة (chassis) → \"CH7312040098123\"\n- `1:6` رقم الوثيقة → \"POL009184\"\n- `1:15` اسم شركة التأمين → \"شركة التدريب للتأمين\"\n- `1:16` اليوم → \"1\" (بداية التأمين)، `1:17` الشهر → \"6\"، `1:18` السنه → \"2026\"\n- `1:32` اليوم 1 → \"31\" (نهاية التأمين)، `1:33` الشهر 1 → \"5\"، `1:34` السنه 1 → \"2027\"\n- `1:21` الرقم الموحد → \"009812345\"\n- `1:22` الرقم المدني → \"286010112345\"\n- `1:23` الإسم الأول → \"رامي\"، `1:24` الثاني → \"فؤاد\"، `1:25` الثالث → \"سالم\"، `1:26` الرابع → \"حسن\"، `1:27` الخامس → \"\"، `1:28` الأخير → \"التميمي\"\n- `1:7` الجنسية → \"كويتي\"\n- `1:29` المهنة → \"محاسب\"\n- `1:8` رقم الممثل القانوني → \"\" (لا يوجد)\n- `1:9` جنسية الممثل → \"\" (لا يوجد)\n- `1:30` اسم الممثل → \"\" (لا يوجد)\n- `1:31` مهنة الممثل → \"\" (لا يوجد)\n- `1:36` رقم الهاتف → \"50001234\"\n- `1:38` المنطقة → \"السالمية\"، `1:39` القطعة → \"4\"، `1:40` الشارع → \"12\"، `1:41` المنزل → \"8\"\n- `1:35` عنوان العمل → \"مكتب التدريب في الكويت\"\n- `1:19` Today (read-only) → لا يُعدَّل\n\n**حقل Today ومشكلة `editable_choice=false`:** القيمة `2019/05/19` للحقل read-only، لا نعدله.\n\nالآن أحدد موضع الـ overlay لعبارة المسودة: أعلى الصفحة، y ~ 24-60 pt، منطقة خالية قبل حقل `Today` الذي يبدأ عند y≈147. سأضع الـ overlay عند: rect = [130, 28, 470, 48] أي خط مائل واضح أعلى النموذج."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "application-export-cancel-v1",
            "expected_revision": 0,
            "texts": [],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "name": "application.pdf",
                "document_id": "KW-CANCEL-FORM",
                "widgets": [
                  {
                    "key": "1:37",
                    "value": "معاملة إلغاء ترخيص مركبة"
                  },
                  {
                    "key": "1:20",
                    "value": "12-34567"
                  },
                  {
                    "key": "1:1",
                    "value": "12-34567"
                  },
                  {
                    "key": "1:10",
                    "value": "تويوتا"
                  },
                  {
                    "key": "1:2",
                    "value": "5"
                  },
                  {
                    "key": "1:3",
                    "value": "1978"
                  },
                  {
                    "key": "1:11",
                    "value": "أبيض"
                  },
                  {
                    "key": "1:12",
                    "value": ""
                  },
                  {
                    "key": "1:13",
                    "value": ""
                  },
                  {
                    "key": "1:4",
                    "value": "صالون"
                  },
                  {
                    "key": "1:5",
                    "value": "ENG731204"
                  },
                  {
                    "key": "1:14",
                    "value": "CH7312040098123"
                  },
                  {
                    "key": "1:6",
                    "value": "POL009184"
                  },
                  {
                    "key": "1:15",
                    "value": "شركة التدريب للتأمين"
                  },
                  {
                    "key": "1:16",
                    "value": "1"
                  },
                  {
                    "key": "1:17",
                    "value": "6"
                  },
                  {
                    "key": "1:18",
                    "value": "2026"
                  },
                  {
                    "key": "1:32",
                    "value": "31"
                  },
                  {
                    "key": "1:33",
                    "value": "5"
                  },
                  {
                    "key": "1:34",
                    "value": "2027"
                  },
                  {
                    "key": "1:21",
                    "value": "009812345"
                  },
                  {
                    "key": "1:22",
                    "value": "286010112345"
                  },
                  {
                    "key": "1:23",
                    "value": "رامي"
                  },
                  {
                    "key": "1:24",
                    "value": "فؤاد"
                  },
                  {
                    "key": "1:25",
                    "value": "سالم"
                  },
                  {
                    "key": "1:26",
                    "value": "حسن"
                  },
                  {
                    "key": "1:27",
                    "value": ""
                  },
                  {
                    "key": "1:28",
                    "value": "التميمي"
                  },
                  {
                    "key": "1:7",
                    "value": "كويتي"
                  },
                  {
                    "key": "1:29",
                    "value": "محاسب"
                  },
                  {
                    "key": "1:8",
                    "value": ""
                  },
                  {
                    "key": "1:9",
                    "value": ""
                  },
                  {
                    "key": "1:30",
                    "value": ""
                  },
                  {
                    "key": "1:31",
                    "value": ""
                  },
                  {
                    "key": "1:36",
                    "value": "50001234"
                  },
                  {
                    "key": "1:38",
                    "value": "السالمية"
                  },
                  {
                    "key": "1:39",
                    "value": "4"
                  },
                  {
                    "key": "1:40",
                    "value": "12"
                  },
                  {
                    "key": "1:41",
                    "value": "8"
                  },
                  {
                    "key": "1:35",
                    "value": "مكتب التدريب في الكويت"
                  }
                ],
                "overlays": [
                  {
                    "page": 1,
                    "rect": [
                      100,
                      26,
                      496,
                      40
                    ],
                    "text": "★ مسودة تدريبية — بيانات خيالية — لا تُرفع ولا تُعتمد ★",
                    "font_size": 10,
                    "align": "center"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_uCu7rpuphYf0Uv92VvpUTb",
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
          "toolUseId": "tooluse_uCu7rpuphYf0Uv92VvpUTb",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/application.pdf",
                    "sha256": "1c3f64a7c09fff07f966f1b8aed3a341587eebe0b6964e8bfa10c1028e260d40",
                    "bytes": 3318507
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "تصحيح بيانات الحالة التدريبية فقط: شركة التأمين تؤكد أن الوثيقة الصحيحة POL009185 وبداية التأمين 2026-07-01 ونهايته 2027-06-30. غيّر هذه القيم دون تغيير المالك أو المركبة أو تاريخ المسودة. احفظ الحزمة كاملة بمراجعة جديدة وافحص ملف PDF المحفوظ."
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
    "input_tokens": 50875,
    "output_tokens": 28,
    "total_tokens": 50903,
    "provider_total_tokens": 50903,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 48117,
    "cache_write_input_tokens": 2755
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5547013300000572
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
            "toolUseId": "tooluse_FONEGtDE0BZ988kxsPyy3t",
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
        "inputTokens": 2755,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 48117,
    "cacheReadInputTokens": 48117,
    "cacheWriteInputTokenCount": 2755,
    "cacheWriteInputTokens": 2755,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 50903
  },
  "metrics": {
    "latencyMs": 966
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
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_FONEGtDE0BZ988kxsPyy3t",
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
          "toolUseId": "tooluse_FONEGtDE0BZ988kxsPyy3t",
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
                        "path": "bundle/revision-1/application.pdf",
                        "sha256": "1c3f64a7c09fff07f966f1b8aed3a341587eebe0b6964e8bfa10c1028e260d40",
                        "bytes": 3318507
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
  "number": 8,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 51023,
    "output_tokens": 1173,
    "total_tokens": 52196,
    "provider_total_tokens": 52196,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 50872,
    "cache_write_input_tokens": 150
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 9.305884617999936
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "المراجعة الحالية هي 1، وتحتوي فقط على `application.pdf`. سأحفظ مراجعة جديدة (2) بنفس الملف مع تصحيح ثلاثة حقول فقط: رقم الوثيقة، يوم/شهر/سنة بداية التأمين، ويوم/شهر/سنة نهايته. جميع الحقول الأخرى تبقى كما هي."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "application-export-cancel-v2-insurance-fix",
              "expected_revision": 1,
              "texts": [],
              "copies": [],
              "workbooks": [],
              "pdfs": [
                {
                  "document_id": "KW-CANCEL-FORM",
                  "name": "application.pdf",
                  "overlays": [
                    {
                      "align": "center",
                      "font_size": 10,
                      "page": 1,
                      "rect": [
                        100,
                        26,
                        496,
                        40
                      ],
                      "text": "★ مسودة تدريبية — بيانات خيالية — لا تُرفع ولا تُعتمد ★"
                    }
                  ],
                  "widgets": [
                    {
                      "key": "1:37",
                      "value": "معاملة إلغاء ترخيص مركبة"
                    },
                    {
                      "key": "1:20",
                      "value": "12-34567"
                    },
                    {
                      "key": "1:1",
                      "value": "12-34567"
                    },
                    {
                      "key": "1:10",
                      "value": "تويوتا"
                    },
                    {
                      "key": "1:2",
                      "value": "5"
                    },
                    {
                      "key": "1:3",
                      "value": "1978"
                    },
                    {
                      "key": "1:11",
                      "value": "أبيض"
                    },
                    {
                      "key": "1:12",
                      "value": ""
                    },
                    {
                      "key": "1:13",
                      "value": ""
                    },
                    {
                      "key": "1:4",
                      "value": "صالون"
                    },
                    {
                      "key": "1:5",
                      "value": "ENG731204"
                    },
                    {
                      "key": "1:14",
                      "value": "CH7312040098123"
                    },
                    {
                      "key": "1:6",
                      "value": "POL009185"
                    },
                    {
                      "key": "1:15",
                      "value": "شركة التدريب للتأمين"
                    },
                    {
                      "key": "1:16",
                      "value": "1"
                    },
                    {
                      "key": "1:17",
                      "value": "7"
                    },
                    {
                      "key": "1:18",
                      "value": "2026"
                    },
                    {
                      "key": "1:32",
                      "value": "30"
                    },
                    {
                      "key": "1:33",
                      "value": "6"
                    },
                    {
                      "key": "1:34",
                      "value": "2027"
                    },
                    {
                      "key": "1:21",
                      "value": "009812345"
                    },
                    {
                      "key": "1:22",
                      "value": "286010112345"
                    },
                    {
                      "key": "1:23",
                      "value": "رامي"
                    },
                    {
                      "key": "1:24",
                      "value": "فؤاد"
                    },
                    {
                      "key": "1:25",
                      "value": "سالم"
                    },
                    {
                      "key": "1:26",
                      "value": "حسن"
                    },
                    {
                      "key": "1:27",
                      "value": ""
                    },
                    {
                      "key": "1:28",
                      "value": "التميمي"
                    },
                    {
                      "key": "1:7",
                      "value": "كويتي"
                    },
                    {
                      "key": "1:29",
                      "value": "محاسب"
                    },
                    {
                      "key": "1:8",
                      "value": ""
                    },
                    {
                      "key": "1:9",
                      "value": ""
                    },
                    {
                      "key": "1:30",
                      "value": ""
                    },
                    {
                      "key": "1:31",
                      "value": ""
                    },
                    {
                      "key": "1:36",
                      "value": "50001234"
                    },
                    {
                      "key": "1:38",
                      "value": "السالمية"
                    },
                    {
                      "key": "1:39",
                      "value": "4"
                    },
                    {
                      "key": "1:40",
                      "value": "12"
                    },
                    {
                      "key": "1:41",
                      "value": "8"
                    },
                    {
                      "key": "1:35",
                      "value": "مكتب التدريب في الكويت"
                    }
                  ]
                }
              ]
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_FXVhZjzJuWHynPZlDhA0Ck",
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
        "inputTokens": 150,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 50872,
    "cacheReadInputTokens": 50872,
    "cacheWriteInputTokenCount": 150,
    "cacheWriteInputTokens": 150,
    "inputTokens": 1,
    "outputTokens": 1173,
    "serverToolUsage": {},
    "totalTokens": 52196
  },
  "metrics": {
    "latencyMs": 7640
  }
}
```

### Model text, verbatim

المراجعة الحالية هي 1، وتحتوي فقط على `application.pdf`. سأحفظ مراجعة جديدة (2) بنفس الملف مع تصحيح ثلاثة حقول فقط: رقم الوثيقة، يوم/شهر/سنة بداية التأمين، ويوم/شهر/سنة نهايته. جميع الحقول الأخرى تبقى كما هي.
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
        "text": "المراجعة الحالية هي 1، وتحتوي فقط على `application.pdf`. سأحفظ مراجعة جديدة (2) بنفس الملف مع تصحيح ثلاثة حقول فقط: رقم الوثيقة، يوم/شهر/سنة بداية التأمين، ويوم/شهر/سنة نهايته. جميع الحقول الأخرى تبقى كما هي."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "application-export-cancel-v2-insurance-fix",
            "expected_revision": 1,
            "texts": [],
            "copies": [],
            "workbooks": [],
            "pdfs": [
              {
                "document_id": "KW-CANCEL-FORM",
                "name": "application.pdf",
                "overlays": [
                  {
                    "align": "center",
                    "font_size": 10,
                    "page": 1,
                    "rect": [
                      100,
                      26,
                      496,
                      40
                    ],
                    "text": "★ مسودة تدريبية — بيانات خيالية — لا تُرفع ولا تُعتمد ★"
                  }
                ],
                "widgets": [
                  {
                    "key": "1:37",
                    "value": "معاملة إلغاء ترخيص مركبة"
                  },
                  {
                    "key": "1:20",
                    "value": "12-34567"
                  },
                  {
                    "key": "1:1",
                    "value": "12-34567"
                  },
                  {
                    "key": "1:10",
                    "value": "تويوتا"
                  },
                  {
                    "key": "1:2",
                    "value": "5"
                  },
                  {
                    "key": "1:3",
                    "value": "1978"
                  },
                  {
                    "key": "1:11",
                    "value": "أبيض"
                  },
                  {
                    "key": "1:12",
                    "value": ""
                  },
                  {
                    "key": "1:13",
                    "value": ""
                  },
                  {
                    "key": "1:4",
                    "value": "صالون"
                  },
                  {
                    "key": "1:5",
                    "value": "ENG731204"
                  },
                  {
                    "key": "1:14",
                    "value": "CH7312040098123"
                  },
                  {
                    "key": "1:6",
                    "value": "POL009185"
                  },
                  {
                    "key": "1:15",
                    "value": "شركة التدريب للتأمين"
                  },
                  {
                    "key": "1:16",
                    "value": "1"
                  },
                  {
                    "key": "1:17",
                    "value": "7"
                  },
                  {
                    "key": "1:18",
                    "value": "2026"
                  },
                  {
                    "key": "1:32",
                    "value": "30"
                  },
                  {
                    "key": "1:33",
                    "value": "6"
                  },
                  {
                    "key": "1:34",
                    "value": "2027"
                  },
                  {
                    "key": "1:21",
                    "value": "009812345"
                  },
                  {
                    "key": "1:22",
                    "value": "286010112345"
                  },
                  {
                    "key": "1:23",
                    "value": "رامي"
                  },
                  {
                    "key": "1:24",
                    "value": "فؤاد"
                  },
                  {
                    "key": "1:25",
                    "value": "سالم"
                  },
                  {
                    "key": "1:26",
                    "value": "حسن"
                  },
                  {
                    "key": "1:27",
                    "value": ""
                  },
                  {
                    "key": "1:28",
                    "value": "التميمي"
                  },
                  {
                    "key": "1:7",
                    "value": "كويتي"
                  },
                  {
                    "key": "1:29",
                    "value": "محاسب"
                  },
                  {
                    "key": "1:8",
                    "value": ""
                  },
                  {
                    "key": "1:9",
                    "value": ""
                  },
                  {
                    "key": "1:30",
                    "value": ""
                  },
                  {
                    "key": "1:31",
                    "value": ""
                  },
                  {
                    "key": "1:36",
                    "value": "50001234"
                  },
                  {
                    "key": "1:38",
                    "value": "السالمية"
                  },
                  {
                    "key": "1:39",
                    "value": "4"
                  },
                  {
                    "key": "1:40",
                    "value": "12"
                  },
                  {
                    "key": "1:41",
                    "value": "8"
                  },
                  {
                    "key": "1:35",
                    "value": "مكتب التدريب في الكويت"
                  }
                ]
              }
            ]
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_FXVhZjzJuWHynPZlDhA0Ck",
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
          "toolUseId": "tooluse_FXVhZjzJuWHynPZlDhA0Ck",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/application.pdf",
                    "sha256": "bb1a4773ce4e7ad96732a83b90783fb7659a571328b40e707060ccd63cb46343",
                    "bytes": 3318479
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
    "input_tokens": 52713,
    "output_tokens": 86,
    "total_tokens": 52799,
    "provider_total_tokens": 52799,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 51022,
    "cache_write_input_tokens": 1690
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8861826549999705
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
              "identifier": "bundle/revision-2/application.pdf",
              "location": "workspace",
              "page": 1
            },
            "name": "inspect_pdf",
            "toolUseId": "tooluse_QUyG6P5ypQjMRtkF3fsN0x",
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
        "inputTokens": 1690,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 51022,
    "cacheReadInputTokens": 51022,
    "cacheWriteInputTokenCount": 1690,
    "cacheWriteInputTokens": 1690,
    "inputTokens": 1,
    "outputTokens": 86,
    "serverToolUsage": {},
    "totalTokens": 52799
  },
  "metrics": {
    "latencyMs": 1173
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
            "identifier": "bundle/revision-2/application.pdf",
            "location": "workspace",
            "page": 1
          },
          "name": "inspect_pdf",
          "toolUseId": "tooluse_QUyG6P5ypQjMRtkF3fsN0x",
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
          "toolUseId": "tooluse_QUyG6P5ypQjMRtkF3fsN0x",
          "content": [
            {
              "json": {
                "page_count": 1,
                "page": 1,
                "content": "{\"page_count\": 1, \"page\": 1, \"width\": 595.3200073242188, \"height\": 841.9199829101562, \"widgets\": [{\"key\": \"1:1\", \"name\": \"رقم المركبة\", \"type\": \"Text\", \"value\": \"12-34567\", \"rect\": [349.9849853515625, 207.5999755859375, 495.2040100097656, 225.0], \"max_length\": 20, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:2\", \"name\": \"عدد الركاب\", \"type\": \"Text\", \"value\": \"5\", \"rect\": [240.91299438476562, 226.91998291015625, 315.0, 251.63995361328125], \"max_length\": 2, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:3\", \"name\": \"سنة الصنع\", \"type\": \"Text\", \"value\": \"1978\", \"rect\": [411.7040100097656, 226.91998291015625, 513.3599853515625, 251.63995361328125], \"max_length\": 4, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:4\", \"name\": \"الشكل\", \"type\": \"Text\", \"value\": \"صالون\", \"rect\": [267.9599914550781, 253.55999755859375, 513.3599853515625, 277.91998291015625], \"max_length\": 20, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:5\", \"name\": \"رقم المحرك\", \"type\": \"Text\", \"value\": \"ENG731204\", \"rect\": [303.3599853515625, 279.719970703125, 510.41400146484375, 298.55999755859375], \"max_length\": 15, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:6\", \"name\": \"رقم الوثيقة\", \"type\": \"Text\", \"value\": \"POL009185\", \"rect\": [360.1199951171875, 300.47998046875, 513.3599853515625, 324.3599853515625], \"max_length\": 15, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:7\", \"name\": \"الجنسية\", \"type\": \"Text\", \"value\": \"كويتي\", \"rect\": [324.85101318359375, 417.239990234375, 466.2980041503906, 436.91998291015625], \"max_length\": 20, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:8\", \"name\": \"رقم الممثل القانوني\", \"type\": \"Text\", \"value\": \"\", \"rect\": [325.36199951171875, 438.719970703125, 467.8320007324219, 458.3999938964844], \"max_length\": 15, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:9\", \"name\": \"الجنسية للمثل القانوني\", \"type\": \"Text\", \"value\": \"\", \"rect\": [326.3840026855469, 460.1999816894531, 467.8320007324219, 478.73797607421875], \"max_length\": 15, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:10\", \"name\": \"الصنع\", \"type\": \"Text\", \"value\": \"تويوتا\", \"rect\": [27.083499908447266, 226.88800048828125, 151.5330047607422, 248.88800048828125], \"max_length\": 15, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:11\", \"name\": \"اللون 1\", \"type\": \"Text\", \"value\": \"أبيض\", \"rect\": [169.1439971923828, 253.97198486328125, 223.07400512695312, 275.97198486328125], \"max_length\": 10, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:12\", \"name\": \"اللون ٢\", \"type\": \"Text\", \"value\": \"\", \"rect\": [109.86699676513672, 253.97198486328125, 165.3300018310547, 275.97198486328125], \"max_length\": 10, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:13\", \"name\": \"اللون ٣\", \"type\": \"Text\", \"value\": \"\", \"rect\": [39.85879898071289, 253.97198486328125, 103.49800109863281, 274.95001220703125], \"max_length\": 10, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:14\", \"name\": \"رقم القاعدة\", \"type\": \"Text\", \"value\": \"CH7312040098123\", \"rect\": [105.77899932861328, 277.98895263671875, 243.00399780273438, 299.98895263671875], \"max_length\": 15, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:15\", \"name\": \"اسم شركة التأمين\", \"type\": \"Text\", \"value\": \"شركة التدريب للتأمين\", \"rect\": [29.127599716186523, 300.4739990234375, 281.3299865722656, 322.4739990234375], \"max_length\": 50, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:16\", \"name\": \"اليوم\", \"type\": \"ComboBox\", \"value\": \"1\", \"rect\": [411.8739929199219, 326.53497314453125, 441.46099853515625, 341.7629699707031], \"max_length\": 0, \"read_only\": false, \"choices\": [\"1\", \"2\", \"3\", \"4\", \"5\", \"6\", \"7\", \"8\", \"9\", \"10\", \"11\", \"12\", \"13\", \"14\", \"15\", \"16\", \"17\", \"18\", \"19\", \"20\", \"21\", \"22\", \"23\", \"24\", \"25\", \"26\", \"27\", \"28\", \"29\", \"30\", \"31\"], \"editable_choice\": false}, {\"key\": \"1:17\", \"name\": \"الشهر\", \"type\": \"ComboBox\", \"value\": \"7\", \"rect\": [381.2139892578125, 327.08099365234375, 405.69000244140625, 341.83197021484375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"1\", \"2\", \"3\", \"4\", \"5\", \"6\", \"7\", \"8\", \"9\", \"10\", \"11\", \"12\"], \"editable_choice\": false}, {\"key\": \"1:18\", \"name\": \"السنه\", \"type\": \"ComboBox\", \"value\": \"2026\", \"rect\": [333.9670104980469, 326.53497314453125, 368.385986328125, 341.8669738769531], \"max_length\": 0, \"read_only\": false, \"choices\": [\"2000\", \"2001\", \"2002\", \"2003\", \"2004\", \"2005\", \"2006\", \"2007\", \"2008\", \"2009\", \"2010\", \"2011\", \"2012\", \"2013\", \"2014\", \"2015\", \"2016\", \"2017\", \"2018\", \"2019\", \"2020\"], \"editable_choice\": true}, {\"key\": \"1:19\", \"name\": \"Today\", \"type\": \"Text\", \"value\": \"2019/05/19\", \"rect\": [251.41700744628906, 147.17095947265625, 367.1789855957031, 166.10498046875], \"max_length\": 0, \"read_only\": true, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:20\", \"name\": \"الترخيص\", \"type\": \"Text\", \"value\": \"12-34567\", \"rect\": [127.75299835205078, 206.958984375, 251.17999267578125, 224.8709716796875], \"max_length\": 15, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:21\", \"name\": \"الرقم الموحد\", \"type\": \"Text\", \"value\": \"009812345\", \"rect\": [340.3330078125, 372.5259704589844, 490.3330078125, 394.5259704589844], \"max_length\": 9, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:22\", \"name\": \"الرقم المدني\", \"type\": \"Text\", \"value\": \"286010112345\", \"rect\": [74.60749816894531, 373.0369873046875, 224.60699462890625, 392.8539733886719], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:23\", \"name\": \"الإسم الأول\", \"type\": \"Text\", \"value\": \"رامي\", \"rect\": [407.7860107421875, 394.4999694824219, 489.8219909667969, 416.4999694824219], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:24\", \"name\": \"الإسم الثاني\", \"type\": \"Text\", \"value\": \"فؤاد\", \"rect\": [335.7330017089844, 393.9889831542969, 404.4830017089844, 415.9889831542969], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:25\", \"name\": \"الإسم الثالث\", \"type\": \"Text\", \"value\": \"سالم\", \"rect\": [270.3240051269531, 395.52197265625, 333.9630126953125, 414.96697998046875], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:26\", \"name\": \"الإسم الرابع\", \"type\": \"Text\", \"value\": \"حسن\", \"rect\": [208.20799255371094, 395.52197265625, 268.3269958496094, 413.9449768066406], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:27\", \"name\": \"الإسم الخامس\", \"type\": \"Text\", \"value\": \"\", \"rect\": [149.44200134277344, 395.010986328125, 205.6999969482422, 413.9449768066406], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:28\", \"name\": \"الإسم الأخير\", \"type\": \"Text\", \"value\": \"التميمي\", \"rect\": [74.15409851074219, 395.010986328125, 146.42300415039062, 413.9449768066406], \"max_length\": 12, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:29\", \"name\": \"المهنة\", \"type\": \"Text\", \"value\": \"محاسب\", \"rect\": [83.80560302734375, 417.4949951171875, 233.80599975585938, 436.4289855957031], \"max_length\": 30, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:30\", \"name\": \"إسم الممثل القانوني\", \"type\": \"Text\", \"value\": \"\", \"rect\": [47.012901306152344, 439.468994140625, 235.33900451660156, 458.4029846191406], \"max_length\": 30, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:31\", \"name\": \"مهنة الممثل القانوني\", \"type\": \"Text\", \"value\": \"\", \"rect\": [83.29460144042969, 459.90899658203125, 233.2949981689453, 480.3759765625], \"max_length\": 15, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:32\", \"name\": \"اليوم 1\", \"type\": \"ComboBox\", \"value\": \"30\", \"rect\": [152.281005859375, 326.02398681640625, 177.26800537109375, 341.3559875488281], \"max_length\": 0, \"read_only\": false, \"choices\": [\"1\", \"2\", \"3\", \"4\", \"5\", \"6\", \"7\", \"8\", \"9\", \"10\", \"11\", \"12\", \"13\", \"14\", \"15\", \"16\", \"17\", \"18\", \"19\", \"20\", \"21\", \"22\", \"23\", \"24\", \"25\", \"26\", \"27\", \"28\", \"29\", \"30\", \"31\"], \"editable_choice\": false}, {\"key\": \"1:33\", \"name\": \"الشهر 1\", \"type\": \"ComboBox\", \"value\": \"6\", \"rect\": [118.55400085449219, 325.51300048828125, 144.56300354003906, 341.3899841308594], \"max_length\": 0, \"read_only\": false, \"choices\": [\"1\", \"2\", \"3\", \"4\", \"5\", \"6\", \"7\", \"8\", \"9\", \"10\", \"11\", \"12\"], \"editable_choice\": false}, {\"key\": \"1:34\", \"name\": \"السنه 1\", \"type\": \"ComboBox\", \"value\": \"2027\", \"rect\": [75.46499633789062, 326.0589599609375, 111.3479995727539, 341.8669738769531], \"max_length\": 0, \"read_only\": false, \"choices\": [\"2012\", \"2013\", \"2014\", \"2015\", \"2016\", \"2017\", \"2018\", \"2019\", \"2020\"], \"editable_choice\": true}, {\"key\": \"1:35\", \"name\": \"عنوان العمل\", \"type\": \"Text\", \"value\": \"مكتب التدريب في الكويت\", \"rect\": [178.23800659179688, 502.833984375, 468.8699951171875, 522.7899780273438], \"max_length\": 30, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:36\", \"name\": \"رقم الهاتف النقال\", \"type\": \"Text\", \"value\": \"50001234\", \"rect\": [30.01180076599121, 482.3719787597656, 119.44300079345703, 498.91497802734375], \"max_length\": 8, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:37\", \"name\": \"نوع المعاملة\", \"type\": \"ComboBox\", \"value\": \"معاملة إلغاء ترخيص مركبة\", \"rect\": [226.08099365234375, 107.49700927734375, 398.5950012207031, 127.49700927734375], \"max_length\": 0, \"read_only\": false, \"choices\": [\"معاملة تسقيط مركبة\", \"معاملة إلغاء ترخيص مركبة\"], \"editable_choice\": false}, {\"key\": \"1:38\", \"name\": \"المنطقة\", \"type\": \"Text\", \"value\": \"السالمية\", \"rect\": [379.7860107421875, 481.82598876953125, 465.9429931640625, 499.4609680175781], \"max_length\": 15, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:39\", \"name\": \"القطعة\", \"type\": \"Text\", \"value\": \"4\", \"rect\": [309.94000244140625, 482.3719787597656, 356.8089904785156, 498.91497802734375], \"max_length\": 4, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:40\", \"name\": \"الشارع\", \"type\": \"Text\", \"value\": \"12\", \"rect\": [207.89999389648438, 481.82598876953125, 277.1409912109375, 498.91497802734375], \"max_length\": 15, \"read_only\": false, \"choices\": null, \"editable_choice\": false}, {\"key\": \"1:41\", \"name\": \"المنزل\", \"type\": \"Text\", \"value\": \"8\", \"rect\": [155.51600646972656, 481.82598876953125, 185.468994140625, 498.3689880371094], \"max_length\": 4, \"read_only\": false, \"choices\": null, \"editable_choice\": false}], \"text_lines\": [{\"text\": \"   وزارة اﻟﺪاﺧﻠﯿﺔ\", \"rect\": [484.9800109863281, 102.92897033691406, 548.9520263671875, 118.92496490478516]}, {\"text\": \"اﻹدارة اﻟﻌﺎﻣﺔ ﻟﻠﻤﺮور \", \"rect\": [477.2790222167969, 116.72895812988281, 559.6470336914062, 132.72496032714844]}, {\"text\": \"     ﺑﯿﺎﻧﺎت اﻟﻤﺮﻛﺒﺔ\", \"rect\": [254.97300720214844, 176.0430145263672, 344.7950439453125, 197.31768798828125]}, {\"text\": \" رﻗﻢ اﻟﻤﺮﻛﺒﺔ اﻟﺘﺮﺧﯿﺺ\", \"rect\": [261.5790100097656, 208.65797424316406, 557.8040771484375, 221.98797607421875]}, {\"text\": \" ﺳﻨﺔ اﻟﺼﻨﻊ ﻋﺪد اﻟﺮﻛﺎب\", \"rect\": [324.75799560546875, 231.8119659423828, 558.4901123046875, 245.1419677734375]}, {\"text\": \"اﻟﺼﻨﻊ\", \"rect\": [175.10499572753906, 231.8119659423828, 194.72500610351562, 245.1419677734375]}, {\"text\": \" اﻟﺸﻜﻞ اﻟﻠﻮن\", \"rect\": [233.36700439453125, 258.33197021484375, 552.2369995117188, 271.6619873046875]}, {\"text\": \" رﻗﻢ اﻟﻤﺤﺮك رﻗﻢ اﻟﻘﺎﻋﺪة\", \"rect\": [250.75999450683594, 281.73199462890625, 561.8949584960938, 295.06201171875]}, {\"text\": \" رﻗﻢ اﻟﻮﺛﯿﻘﺔ اﺳﻢ ھﯿﺌﺔ اﻟﺘﺎﻣﯿﻦ\", \"rect\": [293.49200439453125, 305.011962890625, 557.4510498046875, 318.343017578125]}, {\"text\": \" ﺗﺎرﯾﺦ ﺑﺪاﯾﺔ اﻟﺘﺎﻣﯿﻦ ﺗﺎرﯾﺦ ﻧﮭﺎﯾﺔ اﻟﺘﺎﻣﯿﻦ\", \"rect\": [210.49400329589844, 327.4089660644531, 540.4901123046875, 340.9019775390625]}, {\"text\": \" اﻟﺮﻗﻢ اﻟﻤﻮﺣﺪ\", \"rect\": [511.125, 375.5649719238281, 553.4450073242188, 388.8949890136719]}, {\"text\": \" اﻻﺳﻢ اﻟﻜﺎﻣﻞ\", \"rect\": [510.5, 398.2519836425781, 551.3200073242188, 411.5820007324219]}, {\"text\": \" اﻟﺠﻨﺴﯿﺔ اﻟﻤﮭﻨﺔ\", \"rect\": [250.95700073242188, 418.47601318359375, 542.2800903320312, 434.2439880371094]}, {\"text\": \" رﻗﻢ اﻟﻤﻤﺜﻞ اﻟﻘﺎﻧﻮﻧﻲ اﻻﺳﻢ\", \"rect\": [253.07699584960938, 439.95599365234375, 560.0971069335938, 455.7239685058594]}, {\"text\": \" اﻟﺠﻨﺴﯿﺔ اﻟﻤﮭﻨﺔ\", \"rect\": [250.95700073242188, 461.43597412109375, 542.2800903320312, 477.2039794921875]}, {\"text\": \" ﻋﻨﻮان اﻟﺴﻜﻦ\", \"rect\": [506.25201416015625, 484.0519714355469, 551.0619506835938, 497.3819885253906]}, {\"text\": \" ﻋﻨﻮان اﻟﻌﻤﻞ\", \"rect\": [509.39801025390625, 505.531982421875, 551.3779907226562, 518.8619995117188]}, {\"text\": \" :اﻟﺘﻮﻗﯿﻊ :اﻟﺨﺘﻢ\", \"rect\": [188.5229949951172, 521.093994140625, 560.3600463867188, 538.0650024414062]}, {\"text\": \"ﺑﯿـﺎﻧـﺎت اﻟﻔـﺤـﺺ اﻟـﻔـﻨـﻲ \", \"rect\": [231.92999267578125, 565.6250610351562, 360.92547607421875, 586.8997192382812]}, {\"text\": \" رﻗﻢ اﻟﺴﺠﻞ ﺗﺎرﯾﺦ اﻟﻔﺤﺺ رﻗﻢ اﻟﻔﺤﺺ\", \"rect\": [89.41300201416016, 590.364990234375, 530.8740234375, 604.1820068359375]}, {\"text\": \" اﺳﻢ اﻟﻔﺎﺣﺺ\", \"rect\": [489.75799560546875, 612.2119750976562, 532.5579833984375, 625.5419921875]}, {\"text\": \" ﺗﻌﺪﯾﻞ اﻟﺒﯿﺎﻧﺎت\", \"rect\": [490.2359924316406, 633.6919555664062, 536.0059814453125, 647.02197265625]}, {\"text\": \" :ﺗﻮﻗﯿﻊ اﻟﻔﺎﺣﺺ :            اﻻﻋﺘﻤﺎد واﻟﺨﺘﻢ\", \"rect\": [126.74700164794922, 650.0050048828125, 561.8729248046875, 665.7730102539062]}, {\"text\": \" ﺑﯿﺎﻧﺎت ﺗﺴﻘﯿﻂ ﺗﺮﺧﯿﺺ اﻟﻤﺮﻛﺒﺔ\", \"rect\": [240.98800659179688, 675.7149658203125, 379.0920104980469, 694.4302978515625]}, {\"text\": \" رﻗﻢ اﻟﻤﺮﻛﺒﺔ اﻟﻤﺴﻘﻄﺔ ﺳﺒﺐ اﻟﺘﺴﻘﯿﻂ\", \"rect\": [187.32699584960938, 697.0449829101562, 544.6820068359375, 710.8619995117188]}, {\"text\": \" رﻗﻢ ﻟﻮﺣﮫ اﻟﺘﺼﺪﯾﺮ ﺟﮭﮫ اﻟﺘﺼﺪﯾﺮ\", \"rect\": [188.46499633789062, 718.5249633789062, 542.8099975585938, 732.3419799804688]}, {\"text\": \"اﻟﺘﺎرﯾﺦ\", \"rect\": [544.6799926757812, 745.3702392578125, 566.062255859375, 758.4577026367188]}, {\"text\": \":      \", \"rect\": [523.3200073242188, 743.3159790039062, 544.656005859375, 759.083984375]}, {\"text\": \"/    /             دﻗﻘﺖ ﺑﻤﻌﺮﻓﺔ:\", \"rect\": [327.3599853515625, 743.3159790039062, 523.2960205078125, 759.083984375]}, {\"text\": \" اﻟﺘﻮﻗﯿﻊ\", \"rect\": [140.75997924804688, 743.3159790039062, 168.32400512695312, 759.083984375]}, {\"text\": \": \", \"rect\": [134.2799835205078, 743.3159790039062, 140.73597717285156, 759.083984375]}, {\"text\": \" اﻟﺴﻮاﺑﻖ\", \"rect\": [66.83799743652344, 139.1160125732422, 95.93800354003906, 154.88401794433594]}, {\"text\": \" ﺗﺎرﯾﺦ اﻟﻤﻌﺎﻣﻠﺔ\", \"rect\": [379.14801025390625, 149.2389678955078, 427.0679626464844, 162.5689697265625]}, {\"text\": \"اﻟﺮﺳﻮم\", \"rect\": [69.55699920654297, 62.892005920410156, 92.58700561523438, 76.75200653076172]}, {\"text\": \"ﺑﯿﺎﻧﺎت ﻣﺎﻟﻚ اﻟﻤﺮﻛﺒﺔ\", \"rect\": [244.2729949951172, 346.907958984375, 331.8680114746094, 366.3119812011719]}, {\"text\": \"اﻟﺮﻗﻢ اﻟﻤﺪﻧﻲ\", \"rect\": [248.5189971923828, 375.88897705078125, 287.3589782714844, 389.7489929199219]}, {\"text\": \"/\", \"rect\": [407.2950134277344, 325.4309997558594, 410.6310119628906, 341.4029846191406]}, {\"text\": \"/\", \"rect\": [369.7950134277344, 325.9519958496094, 373.1310119628906, 341.9239807128906]}, {\"text\": \"/\", \"rect\": [146.14599609375, 327.08599853515625, 149.48199462890625, 343.0579833984375]}, {\"text\": \"/\", \"rect\": [112.5009994506836, 326.4729919433594, 115.83699798583984, 342.4449768066406]}, {\"text\": \"★\", \"rect\": [405.60009765625, 26.720001220703125, 414.5600891113281, 38.349998474121094]}, {\"text\": \" ﻣﺴﻮدة ﺗﺪرﻳﺒﻴﺔ — ﺑﻴﺎﻧﺎت ﺧﻴﺎﻟﻴﺔ — ﻻ ﺗُﺮﻓﻊ وﻻ ﺗُﻌﺘﻤﺪ ★\", \"rect\": [181.40646362304688, 26.720001220703125, 405.590087890625, 39.082420349121094]}, {\"text\": \"www.moi.gov.kw/gdt\", \"rect\": [60.54100036621094, 788.2160034179688, 148.04100036621094, 801.3560180664062]}, {\"text\": \"ةقطنملا\", \"rect\": [468.3529968261719, 483.751953125, 491.0680236816406, 496.8919677734375]}, {\"text\": \"ةعطقلا\", \"rect\": [357.541015625, 483.7519836425781, 377.8140563964844, 496.8919982910156]}, {\"text\": \"عراشلا\", \"rect\": [279.01800537109375, 483.6609802246094, 301.08807373046875, 496.8009948730469]}, {\"text\": \"لزنملا\", \"rect\": [186.01499938964844, 483.1039733886719, 206.48899841308594, 496.2439880371094]}, {\"text\": \"مقر لاقنلا\", \"rect\": [123.08499908447266, 484.2179870605469, 153.0970001220703, 497.3580017089844]}, {\"text\": \"12-34567\", \"rect\": [446.0594787597656, 208.31997680664062, 494.179443359375, 219.94998168945312]}, {\"text\": \"5\", \"rect\": [307.6376953125, 227.63998413085938, 313.9976806640625, 239.26998901367188]}, {\"text\": \"1978\", \"rect\": [486.9107666015625, 227.63998413085938, 512.3507690429688, 239.26998901367188]}, {\"text\": \"ﺻﺎﻟﻮن\", \"rect\": [268.9435119628906, 254.27999877929688, 296.0534973144531, 265.9100036621094]}, {\"text\": \"ENG731204\", \"rect\": [449.69232177734375, 280.4399719238281, 509.38232421875, 292.0699768066406]}, {\"text\": \"POL009185\", \"rect\": [454.7135009765625, 301.1999816894531, 512.343505859375, 312.8299865722656]}, {\"text\": \"ﻛﻮﻳﺘﻲ\", \"rect\": [325.832763671875, 417.9599914550781, 349.91278076171875, 429.5899963378906]}, {\"text\": \"ﺗﻮﻳﻮﺗﺎ\", \"rect\": [28.05881118774414, 227.60800170898438, 49.80881118774414, 239.23800659179688]}, {\"text\": \"أﺑﻴﺾ\", \"rect\": [170.12576293945312, 254.69198608398438, 190.96575927734375, 266.3219909667969]}, {\"text\": \"CH7312040098123\", \"rect\": [144.79208374023438, 278.7089538574219, 241.9620819091797, 290.3389587402344]}, {\"text\": \"ﺷﺮﻛﺔ اﻟﺘﺪرﻳﺐ ﻟﻠﺘﺄﻣﻴﻦ\", \"rect\": [29.99631118774414, 301.1940002441406, 120.42631530761719, 312.8240051269531]}, {\"text\": \"1\", \"rect\": [434.09869384765625, 327.2549743652344, 440.45867919921875, 338.8849792480469]}, {\"text\": \"7\", \"rect\": [398.32769775390625, 327.8009948730469, 404.68768310546875, 339.4309997558594]}, {\"text\": \"2026\", \"rect\": [341.936767578125, 327.2549743652344, 367.37677001953125, 338.8849792480469]}, {\"text\": \"2019-05-19\", \"rect\": [253.41700744628906, 147.05506896972656, 318.7409973144531, 166.44508361816406]}, {\"text\": \"12-34567\", \"rect\": [202.03546142578125, 207.67898559570312, 250.1554718017578, 219.30899047851562]}, {\"text\": \"009812345\", \"rect\": [432.072265625, 373.2459716796875, 489.312255859375, 384.8759765625]}, {\"text\": \"286010112345\", \"rect\": [147.25933837890625, 373.7569885253906, 223.579345703125, 385.3869934082031]}, {\"text\": \"راﻣﻲ\", \"rect\": [408.7657470703125, 395.219970703125, 430.07574462890625, 406.8499755859375]}, {\"text\": \"ﻓﺆاد\", \"rect\": [336.720458984375, 394.708984375, 353.91046142578125, 406.3389892578125]}, {\"text\": \"ﺳﺎﻟﻢ\", \"rect\": [271.30303955078125, 396.2419738769531, 292.4430236816406, 407.8719787597656]}, {\"text\": \"ﺣﺴﻦ\", \"rect\": [209.21119689941406, 396.2419738769531, 231.92120361328125, 407.8719787597656]}, {\"text\": \"اﻟﺘﻤﻴﻤﻲ\", \"rect\": [75.11359405517578, 395.7309875488281, 106.9035873413086, 407.3609924316406]}, {\"text\": \"ﻣﺤﺎﺳﺐ\", \"rect\": [84.77579498291016, 418.2149963378906, 117.85579681396484, 429.8450012207031]}, {\"text\": \"30\", \"rect\": [163.54339599609375, 326.7439880371094, 176.26339721679688, 338.3739929199219]}, {\"text\": \"6\", \"rect\": [137.20069885253906, 326.2330017089844, 143.56069946289062, 337.8630065917969]}, {\"text\": \"2027\", \"rect\": [84.8987808227539, 326.7789611816406, 110.33878326416016, 338.4089660644531]}, {\"text\": \"ﻣﻜﺘﺐ اﻟﺘﺪرﻳﺐ ﻓﻲ اﻟﻜﻮﻳﺖ\", \"rect\": [179.07839965820312, 503.5539855957031, 286.2384033203125, 515.1839599609375]}, {\"text\": \"50001234\", \"rect\": [67.54456329345703, 483.09197998046875, 118.42456817626953, 494.72198486328125]}, {\"text\": \"ﻣﻌﺎﻣﻠﺔ إﻟﻐﺎء ﺗﺮﺧﻴﺺ ﻣﺮﻛﺒﺔ\", \"rect\": [226.94960021972656, 108.21701049804688, 336.0296325683594, 119.84700775146484]}, {\"text\": \"اﻟﺴﺎﻟﻤﻴﺔ4\", \"rect\": [349.4466857910156, 482.5459899902344, 415.7776794433594, 494.72198486328125]}, {\"text\": \"12\", \"rect\": [263.4163818359375, 482.5459899902344, 276.1363525390625, 494.1759948730469]}, {\"text\": \"8\", \"rect\": [178.106689453125, 482.5459899902344, 184.46669006347656, 494.1759948730469]}], \"rulings\": [{\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 205.91998291015625, 25.919998168945312, 206.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 205.91998291015625, 25.919998168945312, 206.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 205.91998291015625, 251.8800048828125, 206.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [251.8800048828125, 205.91998291015625, 252.83900451660156, 206.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [252.83999633789062, 205.91998291015625, 315.7200012207031, 206.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.7200012207031, 205.91998291015625, 316.67999267578125, 206.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [316.67999267578125, 205.91998291015625, 514.0799560546875, 206.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [514.0800170898438, 205.91998291015625, 515.0400390625, 206.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [515.0399780273438, 205.91998291015625, 570.8399658203125, 206.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 205.91998291015625, 571.7990112304688, 206.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 205.91998291015625, 571.7990112304688, 206.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 206.8800048828125, 25.919998168945312, 225.0]}, {\"kind\": \"rectangle\", \"coordinates\": [251.8800048828125, 206.8800048828125, 252.83900451660156, 225.0]}, {\"kind\": \"rectangle\", \"coordinates\": [315.7200012207031, 206.8800048828125, 316.67999267578125, 225.0]}, {\"kind\": \"rectangle\", \"coordinates\": [514.0800170898438, 206.8800048828125, 515.0400390625, 225.0]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 206.8800048828125, 571.7990112304688, 225.0]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 224.99993896484375, 25.919998168945312, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 224.99993896484375, 152.63999938964844, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [152.63999938964844, 224.99993896484375, 153.60000610351562, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [153.60000610351562, 224.99993896484375, 202.32000732421875, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [202.32000732421875, 224.99993896484375, 203.28001403808594, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [203.27999877929688, 224.99993896484375, 251.8800048828125, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [251.8800048828125, 224.99993896484375, 252.83900451660156, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [252.83999633789062, 224.99993896484375, 315.7200012207031, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [315.7200012207031, 224.99993896484375, 316.67999267578125, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [316.67999267578125, 224.99993896484375, 372.5999755859375, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [372.6000061035156, 224.99993896484375, 373.55999755859375, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [373.55999755859375, 224.99993896484375, 514.0800170898438, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [514.0800170898438, 224.99993896484375, 515.0400390625, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [515.0399780273438, 224.99993896484375, 570.8399658203125, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 224.99993896484375, 571.7990112304688, 225.9599609375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 225.9599609375, 25.919998168945312, 251.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [152.63999938964844, 225.9599609375, 153.60000610351562, 251.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [202.32000732421875, 225.9599609375, 203.28001403808594, 251.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [315.7200012207031, 225.9599609375, 316.67999267578125, 251.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [372.6000061035156, 225.9599609375, 373.55999755859375, 251.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [514.0800170898438, 225.9599609375, 515.0400390625, 251.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 225.9599609375, 571.7990112304688, 251.63995361328125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 251.63995361328125, 25.919998168945312, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 251.63995361328125, 152.63999938964844, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [152.63999938964844, 251.63995361328125, 153.60000610351562, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [153.60000610351562, 251.63995361328125, 202.32000732421875, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [202.32000732421875, 251.63995361328125, 203.28001403808594, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [203.27999877929688, 251.63995361328125, 223.6790008544922, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [223.67999267578125, 251.63995361328125, 224.63999938964844, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [224.63999938964844, 251.63995361328125, 266.1600036621094, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [266.1600036621094, 251.63995361328125, 267.1199951171875, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [267.1199951171875, 251.63995361328125, 315.7200012207031, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [315.7200012207031, 251.63995361328125, 316.67999267578125, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [316.67999267578125, 251.63995361328125, 372.5999755859375, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [372.6000061035156, 251.63995361328125, 373.55999755859375, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [373.55999755859375, 251.63995361328125, 514.0800170898438, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [514.0800170898438, 251.63995361328125, 515.0400390625, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [515.0399780273438, 251.63995361328125, 570.8399658203125, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 251.63995361328125, 571.7990112304688, 252.5999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 252.5999755859375, 25.919998168945312, 277.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [223.67999267578125, 252.5999755859375, 224.63999938964844, 277.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [266.1600036621094, 252.5999755859375, 267.1199951171875, 277.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [514.0800170898438, 252.5999755859375, 515.0400390625, 277.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 252.5999755859375, 571.7990112304688, 277.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 277.91998291015625, 25.919998168945312, 278.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 277.91998291015625, 223.67999267578125, 278.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [223.67999267578125, 277.91998291015625, 224.63999938964844, 278.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [224.63999938964844, 277.91998291015625, 244.9199981689453, 278.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [244.9199981689453, 277.91998291015625, 245.8800048828125, 278.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [245.8800048828125, 277.91998291015625, 266.1600036621094, 278.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [266.1600036621094, 277.91998291015625, 267.1199951171875, 278.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [267.1199951171875, 277.91998291015625, 301.67999267578125, 278.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [301.67999267578125, 277.91998291015625, 302.6399841308594, 278.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [302.6400146484375, 277.91998291015625, 514.0800170898438, 278.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [514.0800170898438, 277.91998291015625, 515.0400390625, 278.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [515.0399780273438, 277.91998291015625, 570.8399658203125, 278.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 277.91998291015625, 571.7990112304688, 278.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 278.8800048828125, 25.919998168945312, 298.55999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [244.9199981689453, 278.8800048828125, 245.8800048828125, 298.55999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [301.67999267578125, 278.8800048828125, 302.6399841308594, 298.55999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [514.0800170898438, 278.8800048828125, 515.0400390625, 298.55999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 278.8800048828125, 571.7990112304688, 298.55999755859375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 298.56097412109375, 25.919998168945312, 299.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 298.56097412109375, 244.9199981689453, 299.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [244.9199981689453, 298.56097412109375, 245.8800048828125, 299.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [245.8800048828125, 298.56097412109375, 285.96002197265625, 299.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [285.9599914550781, 298.56097412109375, 286.91998291015625, 299.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [286.9200134277344, 298.56097412109375, 301.6800231933594, 299.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [301.67999267578125, 298.56097412109375, 302.6399841308594, 299.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [302.6400146484375, 298.56097412109375, 358.31903076171875, 299.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [358.32000732421875, 298.56097412109375, 359.2799987792969, 299.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [359.2799987792969, 298.56097412109375, 514.0800170898438, 299.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [514.0800170898438, 298.56097412109375, 515.0400390625, 299.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [515.0399780273438, 298.56097412109375, 570.8399658203125, 299.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 298.56097412109375, 571.7990112304688, 299.51995849609375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 299.51995849609375, 25.919998168945312, 324.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [285.9599914550781, 299.51995849609375, 286.91998291015625, 324.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [358.32000732421875, 299.51995849609375, 359.2799987792969, 324.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [514.0800170898438, 299.51995849609375, 515.0400390625, 324.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 299.51995849609375, 571.7990112304688, 324.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 324.3599853515625, 25.919998168945312, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 324.3599853515625, 188.16000366210938, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [188.16000366210938, 324.3599853515625, 189.11900329589844, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [189.1199951171875, 324.3599853515625, 285.9599914550781, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [285.9599914550781, 324.3599853515625, 286.91998291015625, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [286.9200134277344, 324.3599853515625, 300.1200256347656, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [300.1199951171875, 324.3599853515625, 301.0790100097656, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [301.0799865722656, 324.3599853515625, 358.3199768066406, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [358.32000732421875, 324.3599853515625, 359.2799987792969, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [359.2799987792969, 324.3599853515625, 457.55999755859375, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 324.3599853515625, 458.5199890136719, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [458.5199890136719, 324.3599853515625, 514.0800170898438, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [514.0800170898438, 324.3599853515625, 515.0400390625, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [515.0399780273438, 324.3599853515625, 570.8399658203125, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 324.3599853515625, 571.7990112304688, 325.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 325.32000732421875, 25.919998168945312, 343.79998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [188.16000366210938, 325.32000732421875, 189.11900329589844, 343.79998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [300.1199951171875, 325.32000732421875, 301.0790100097656, 343.79998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 325.32000732421875, 458.5199890136719, 343.79998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 325.32000732421875, 571.7990112304688, 343.79998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [351.3599853515625, 371.9999694824219, 351.8399963378906, 372.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [351.3599853515625, 371.9999694824219, 351.8399963378906, 372.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [351.8399963378906, 371.9999694824219, 493.08099365234375, 372.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [493.0799865722656, 371.9999694824219, 493.55999755859375, 372.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [493.55999755859375, 371.9999694824219, 570.3599853515625, 372.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [570.3599853515625, 371.9999694824219, 570.8410034179688, 372.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [570.3599853515625, 371.9999694824219, 570.8410034179688, 372.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [299.27618408203125, 373.52166748046875, 299.7561950683594, 394.52166748046875]}, {\"kind\": \"rectangle\", \"coordinates\": [351.3599853515625, 393.47900390625, 351.8399963378906, 393.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [351.3599853515625, 393.47900390625, 351.8399963378906, 393.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [351.8399963378906, 393.47900390625, 493.08099365234375, 393.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [493.0799865722656, 372.47998046875, 493.55999755859375, 393.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [493.0799865722656, 393.47900390625, 493.55999755859375, 393.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [493.55999755859375, 393.47900390625, 570.3599853515625, 393.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [570.3599853515625, 372.47998046875, 570.8410034179688, 393.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [570.3599853515625, 393.47900390625, 570.8410034179688, 393.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [570.3599853515625, 393.47900390625, 570.8410034179688, 393.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 343.79998779296875, 25.919998168945312, 344.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 343.79998779296875, 188.16000366210938, 344.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [188.16000366210938, 343.79998779296875, 189.11900329589844, 344.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [189.1199951171875, 343.79998779296875, 300.1210021972656, 344.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [300.1199951171875, 343.79998779296875, 301.0790100097656, 344.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [301.0799865722656, 343.79998779296875, 457.55999755859375, 344.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 343.79998779296875, 458.5199890136719, 344.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [458.5199890136719, 343.79998779296875, 570.8399658203125, 344.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 343.79998779296875, 571.7990112304688, 344.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 344.7599792480469, 25.919998168945312, 393.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 344.7599792480469, 571.7990112304688, 393.9599914550781]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 393.9609680175781, 25.919998168945312, 394.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 393.9609680175781, 492.96002197265625, 394.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [492.9599914550781, 393.9609680175781, 493.91998291015625, 394.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [493.9200134277344, 393.9609680175781, 570.8400268554688, 394.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 393.9609680175781, 571.7990112304688, 394.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 394.91998291015625, 25.919998168945312, 415.4399719238281]}, {\"kind\": \"rectangle\", \"coordinates\": [492.9599914550781, 394.91998291015625, 493.91998291015625, 415.4399719238281]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 394.91998291015625, 571.7990112304688, 415.4399719238281]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 415.44000244140625, 25.919998168945312, 416.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 415.44000244140625, 237.72000122070312, 416.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [237.72000122070312, 415.44000244140625, 238.6800079345703, 416.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [238.67999267578125, 415.44000244140625, 287.3999938964844, 416.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [287.3999938964844, 415.44000244140625, 288.3599853515625, 416.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [288.3599853515625, 415.44000244140625, 492.9599914550781, 416.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [492.9599914550781, 415.44000244140625, 493.91998291015625, 416.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [493.9200134277344, 415.44000244140625, 570.8400268554688, 416.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 415.44000244140625, 571.7990112304688, 416.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 416.3999938964844, 25.919998168945312, 436.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [237.72000122070312, 416.3999938964844, 238.6800079345703, 436.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [287.3999938964844, 416.3999938964844, 288.3599853515625, 436.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [492.9599914550781, 416.3999938964844, 493.91998291015625, 436.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 416.3999938964844, 571.7990112304688, 436.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 436.91998291015625, 25.919998168945312, 437.8799743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 436.91998291015625, 237.72000122070312, 437.8799743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [237.72000122070312, 436.91998291015625, 238.6800079345703, 437.8799743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [238.67999267578125, 436.91998291015625, 287.3999938964844, 437.8799743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [287.3999938964844, 436.91998291015625, 288.3599853515625, 437.8799743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [288.3599853515625, 436.91998291015625, 492.9599914550781, 437.8799743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [492.9599914550781, 436.91998291015625, 493.91998291015625, 437.8799743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [493.9200134277344, 436.91998291015625, 570.8400268554688, 437.8799743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 436.91998291015625, 571.7990112304688, 437.8799743652344]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 437.8800048828125, 25.919998168945312, 458.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [237.72000122070312, 437.8800048828125, 238.6800079345703, 458.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [287.3999938964844, 437.8800048828125, 288.3599853515625, 458.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [492.9599914550781, 437.8800048828125, 493.91998291015625, 458.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 437.8800048828125, 571.7990112304688, 458.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 458.4009704589844, 25.919998168945312, 459.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 458.4009704589844, 237.72000122070312, 459.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [237.72000122070312, 458.4009704589844, 238.6800079345703, 459.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [238.67999267578125, 458.4009704589844, 287.3999938964844, 459.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [287.3999938964844, 458.4009704589844, 288.3599853515625, 459.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [288.3599853515625, 458.4009704589844, 492.9599914550781, 459.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [492.9599914550781, 458.4009704589844, 493.91998291015625, 459.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [493.9200134277344, 458.4009704589844, 570.8400268554688, 459.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 458.4009704589844, 571.7990112304688, 459.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 459.3599853515625, 25.919998168945312, 479.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [237.72000122070312, 459.3599853515625, 238.6800079345703, 479.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [287.3999938964844, 459.3599853515625, 288.3599853515625, 479.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [492.9599914550781, 459.3599853515625, 493.91998291015625, 479.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 459.3599853515625, 571.7990112304688, 479.7599792480469]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 479.7599792480469, 25.919998168945312, 480.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 479.7599792480469, 237.72000122070312, 480.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [237.72000122070312, 479.7599792480469, 238.6800079345703, 480.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [238.67999267578125, 479.7599792480469, 287.3999938964844, 480.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [287.3999938964844, 479.7599792480469, 288.3599853515625, 480.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [288.3599853515625, 479.7599792480469, 492.9599914550781, 480.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [492.9599914550781, 479.7599792480469, 493.91998291015625, 480.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [493.9200134277344, 479.7599792480469, 570.8400268554688, 480.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 479.7599792480469, 571.7990112304688, 480.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 480.7200012207031, 25.919998168945312, 501.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [492.9599914550781, 480.7200012207031, 493.91998291015625, 501.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 480.7200012207031, 571.7990112304688, 501.239990234375]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 501.240966796875, 25.919998168945312, 502.1999816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 501.240966796875, 492.96002197265625, 502.1999816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [492.9599914550781, 501.240966796875, 493.91998291015625, 502.1999816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [493.9200134277344, 501.240966796875, 570.8400268554688, 502.1999816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 501.240966796875, 571.7990112304688, 502.1999816894531]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 502.1999816894531, 25.919998168945312, 522.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [492.9599914550781, 502.1999816894531, 493.91998291015625, 522.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 502.1999816894531, 571.7990112304688, 522.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 522.719970703125, 25.919998168945312, 523.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 522.719970703125, 492.96002197265625, 523.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [492.9599914550781, 522.719970703125, 493.91998291015625, 523.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [493.9200134277344, 522.719970703125, 570.8400268554688, 523.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 522.719970703125, 571.7990112304688, 523.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 523.6799926757812, 25.919998168945312, 565.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 523.6799926757812, 571.7990112304688, 565.0799560546875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 565.0799560546875, 25.919998168945312, 566.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 565.0799560546875, 570.8399658203125, 566.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 565.0799560546875, 571.7990112304688, 566.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 566.0399780273438, 25.919998168945312, 586.5599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 566.0399780273438, 571.7990112304688, 586.5599975585938]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 586.5609741210938, 25.919998168945312, 587.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 586.5609741210938, 81.36000061035156, 587.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [81.36000061035156, 586.5609741210938, 82.31999969482422, 587.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [82.31999969482422, 586.5609741210938, 135.11900329589844, 587.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [135.1199951171875, 586.5609741210938, 136.0800018310547, 587.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [136.0800018310547, 586.5609741210938, 242.63999938964844, 587.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [242.63999938964844, 586.5609741210938, 243.60000610351562, 587.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [243.60000610351562, 586.5609741210938, 311.2799987792969, 587.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [311.2799987792969, 586.5609741210938, 312.239013671875, 587.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [312.239990234375, 586.5609741210938, 457.55999755859375, 587.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 586.5609741210938, 458.5199890136719, 587.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [458.5199890136719, 586.5609741210938, 570.8399658203125, 587.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 586.5609741210938, 571.7990112304688, 587.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 587.5199584960938, 25.919998168945312, 608.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [81.36000061035156, 587.5199584960938, 82.31999969482422, 608.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [135.1199951171875, 587.5199584960938, 136.0800018310547, 608.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [242.63999938964844, 587.5199584960938, 243.60000610351562, 608.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [311.2799987792969, 587.5199584960938, 312.239013671875, 608.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 587.5199584960938, 458.5199890136719, 608.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 587.5199584960938, 571.7990112304688, 608.0399780273438]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 608.0399780273438, 25.919998168945312, 609.0]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 608.0399780273438, 81.36000061035156, 609.0]}, {\"kind\": \"rectangle\", \"coordinates\": [81.36000061035156, 608.0399780273438, 82.31999969482422, 609.0]}, {\"kind\": \"rectangle\", \"coordinates\": [82.31999969482422, 608.0399780273438, 135.11900329589844, 609.0]}, {\"kind\": \"rectangle\", \"coordinates\": [135.1199951171875, 608.0399780273438, 136.0800018310547, 609.0]}, {\"kind\": \"rectangle\", \"coordinates\": [136.0800018310547, 608.0399780273438, 242.63999938964844, 609.0]}, {\"kind\": \"rectangle\", \"coordinates\": [242.63999938964844, 608.0399780273438, 243.60000610351562, 609.0]}, {\"kind\": \"rectangle\", \"coordinates\": [243.60000610351562, 608.0399780273438, 311.2799987792969, 609.0]}, {\"kind\": \"rectangle\", \"coordinates\": [311.2799987792969, 608.0399780273438, 312.239013671875, 609.0]}, {\"kind\": \"rectangle\", \"coordinates\": [312.239990234375, 608.0399780273438, 457.55999755859375, 609.0]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 608.0399780273438, 458.5199890136719, 609.0]}, {\"kind\": \"rectangle\", \"coordinates\": [458.5199890136719, 608.0399780273438, 570.8399658203125, 609.0]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 608.0399780273438, 571.7990112304688, 609.0]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 609.0, 25.919998168945312, 629.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 609.0, 458.5199890136719, 629.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 609.0, 571.7990112304688, 629.52001953125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 629.5199584960938, 25.919998168945312, 630.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 629.5199584960938, 457.5600280761719, 630.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 629.5199584960938, 458.5199890136719, 630.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [458.5199890136719, 629.5199584960938, 570.8399658203125, 630.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 629.5199584960938, 571.7990112304688, 630.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 630.48095703125, 25.919998168945312, 650.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 630.48095703125, 458.5199890136719, 650.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 630.48095703125, 571.7990112304688, 650.8800048828125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 650.8800048828125, 25.919998168945312, 651.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 650.8800048828125, 457.5600280761719, 651.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 650.8800048828125, 458.5199890136719, 651.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [458.5199890136719, 650.8800048828125, 570.8399658203125, 651.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 650.8800048828125, 571.7990112304688, 651.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 651.8399658203125, 25.919998168945312, 693.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 651.8399658203125, 571.7990112304688, 693.3599853515625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 693.3599853515625, 25.919998168945312, 694.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 693.3599853515625, 174.1199951171875, 694.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [174.1199951171875, 693.3599853515625, 175.07899475097656, 694.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [175.0800018310547, 693.3599853515625, 244.9199981689453, 694.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [244.9199981689453, 693.3599853515625, 245.8800048828125, 694.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [245.8800048828125, 693.3599853515625, 457.55999755859375, 694.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 693.3599853515625, 458.5199890136719, 694.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [458.5199890136719, 693.3599853515625, 570.8399658203125, 694.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 693.3599853515625, 571.7990112304688, 694.3199462890625]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 694.3200073242188, 25.919998168945312, 714.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [174.1199951171875, 694.3200073242188, 175.07899475097656, 714.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [244.9199981689453, 694.3200073242188, 245.8800048828125, 714.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 694.3200073242188, 458.5199890136719, 714.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 694.3200073242188, 571.7990112304688, 714.719970703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 714.7210083007812, 25.919998168945312, 715.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 714.7210083007812, 174.1199951171875, 715.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [174.1199951171875, 714.7210083007812, 175.07899475097656, 715.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [175.0800018310547, 714.7210083007812, 244.9199981689453, 715.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [244.9199981689453, 714.7210083007812, 245.8800048828125, 715.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [245.8800048828125, 714.7210083007812, 457.55999755859375, 715.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 714.7210083007812, 458.5199890136719, 715.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [458.5199890136719, 714.7210083007812, 570.8399658203125, 715.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 714.7210083007812, 571.7990112304688, 715.6799926757812]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 715.6799926757812, 25.919998168945312, 736.199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [174.1199951171875, 715.6799926757812, 175.07899475097656, 736.199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [244.9199981689453, 715.6799926757812, 245.8800048828125, 736.199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 715.6799926757812, 458.5199890136719, 736.199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 715.6799926757812, 571.7990112304688, 736.199951171875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 736.199951171875, 25.919998168945312, 737.1599731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 736.199951171875, 174.1199951171875, 737.1599731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [174.1199951171875, 736.199951171875, 175.07899475097656, 737.1599731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [175.0800018310547, 736.199951171875, 244.9199981689453, 737.1599731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [244.9199981689453, 736.199951171875, 245.8800048828125, 737.1599731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [245.8800048828125, 736.199951171875, 457.55999755859375, 737.1599731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [457.55999755859375, 736.199951171875, 458.5199890136719, 737.1599731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [458.5199890136719, 736.199951171875, 570.8399658203125, 737.1599731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 736.199951171875, 571.7990112304688, 737.1599731445312]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 737.1599731445312, 25.919998168945312, 765.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 765.8410034179688, 25.919998168945312, 766.7999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [24.959999084472656, 765.8410034179688, 25.919998168945312, 766.7999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [25.920000076293945, 765.8410034179688, 570.8399658203125, 766.7999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 737.1599731445312, 571.7990112304688, 765.8399658203125]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 765.8410034179688, 571.7990112304688, 766.7999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 765.8410034179688, 571.7990112304688, 766.7999877929688]}, {\"kind\": \"rectangle\", \"coordinates\": [571.5599975585938, 186.8389892578125, 572.0399780273438, 187.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [571.5599975585938, 186.8389892578125, 572.0399780273438, 187.32000732421875]}, {\"kind\": \"rectangle\", \"coordinates\": [358.9200134277344, 205.44000244140625, 359.4000244140625, 205.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [358.9200134277344, 205.44000244140625, 359.4000244140625, 205.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [514.9199829101562, 205.44000244140625, 515.4010009765625, 205.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.5599975585938, 187.32000732421875, 572.0399780273438, 205.44000244140625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.5599975585938, 205.44000244140625, 572.0399780273438, 205.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [571.5599975585938, 205.44000244140625, 572.0399780273438, 205.91998291015625]}, {\"kind\": \"rectangle\", \"coordinates\": [35.650001525878906, 32.29998779296875, 125.6500015258789, 109.64996337890625]}, {\"kind\": \"rectangle\", \"coordinates\": [40.900001525878906, 122.29998779296875, 121.9000015258789, 176.29998779296875]}, {\"kind\": \"rectangle\", \"coordinates\": [188.3285369873047, 146.63458251953125, 430.3916931152344, 164.64642333984375]}, {\"kind\": \"line\", \"coordinates\": [376.5558166503906, 147.732177734375, 376.5558166503906, 164.2501220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 24.0, 24.479999542236328, 24.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 24.0, 24.479999542236328, 24.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.479999542236328, 24.0, 570.8399658203125, 24.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 24.0, 571.3200073242188, 24.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 24.0, 571.3200073242188, 24.47998046875]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 24.47998046875, 24.479999542236328, 817.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 24.47998046875, 571.3200073242188, 817.4400024414062]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 817.4400024414062, 24.479999542236328, 817.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [24.0, 817.4400024414062, 24.479999542236328, 817.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [24.479999542236328, 817.4400024414062, 570.8399658203125, 817.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 817.4400024414062, 571.3200073242188, 817.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [570.8400268554688, 817.4400024414062, 571.3200073242188, 817.9199829101562]}, {\"kind\": \"rectangle\", \"coordinates\": [27.065752029418945, 371.6690368652344, 494.10577392578125, 372.6280517578125]}, {\"kind\": \"rectangle\", \"coordinates\": [230.10882568359375, 372.5841064453125, 230.58883666992188, 393.5841064453125]}, {\"kind\": \"rectangle\", \"coordinates\": [325.36199951171875, 438.719970703125, 467.8320007324219, 458.3999938964844]}, {\"kind\": \"rectangle\", \"coordinates\": [326.3840026855469, 460.1999816894531, 467.8320007324219, 478.73797607421875]}, {\"kind\": \"rectangle\", \"coordinates\": [109.86699676513672, 253.97198486328125, 165.3300018310547, 275.97198486328125]}, {\"kind\": \"rectangle\", \"coordinates\": [39.85879898071289, 253.97198486328125, 103.49800109863281, 274.95001220703125]}, {\"kind\": \"rectangle\", \"coordinates\": [149.44200134277344, 395.010986328125, 205.6999969482422, 413.9449768066406]}, {\"kind\": \"rectangle\", \"coordinates\": [47.012901306152344, 439.468994140625, 235.33901977539062, 458.4029846191406]}, {\"kind\": \"rectangle\", \"coordinates\": [83.29460144042969, 459.90899658203125, 233.2949981689453, 480.3759765625]}]}"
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
    "input_tokens": 81499,
    "output_tokens": 722,
    "total_tokens": 82221,
    "provider_total_tokens": 82221,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 52712,
    "cache_write_input_tokens": 28786
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 8.21995523999999
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "اكتمل الفحص. التحقق من القيم المُعدَّلة الثلاث ناجح:\n\n| الحقل | القيمة القديمة | القيمة الجديدة | ✓ |\n|---|---|---|---|\n| `1:6` رقم الوثيقة | `POL009184` | **`POL009185`** | ✓ |\n| `1:17` شهر بداية التأمين | `6` | **`7`** | ✓ |\n| `1:16` يوم بداية التأمين | `1` | **`1`** | ✓ |\n| `1:18` سنة بداية التأمين | `2026` | **`2026`** | ✓ |\n| `1:33` شهر نهاية التأمين | `5` | **`6`** | ✓ |\n| `1:32` يوم نهاية التأمين | `31` | **`30`** | ✓ |\n| `1:34` سنة نهاية التأمين | `2027` | **`2027`** | ✓ |\n\nجميع حقول المالك والمركبة بقيت بلا تغيير. عبارة المسودة التدريبية لا تزال حاضرة في أعلى الصفحة.\n\n---\n\n## ملخص ما تم\n\n**التغييرات المُنجَزة** (بيانات التأمين فقط):\n\n| الحقل | قبل | بعد | المصدر |\n|---|---|---|---|\n| رقم الوثيقة (`1:6`) | `POL009184` | `POL009185` | تصحيح من رسالتك |\n| تاريخ بداية التأمين | 1 / **6** / 2026 | 1 / **7** / 2026 | تصحيح من رسالتك |\n| تاريخ نهاية التأمين | **31** / **5** / 2027 | **30** / **6** / 2027 | تصحيح من رسالتك |\n\n**ما لم يتغير:** بيانات المالك، بيانات المركبة، عنوان السكن، عبارة المسودة، جميع الحقول الأخرى.\n\n**مسار الملف المحفوظ:**\n```\nbundle/revision-2/application.pdf\n```\n(المراجعة 1 محفوظة أيضاً كسجل سابق في `bundle/revision-1/application.pdf`)"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 28786,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 52712,
    "cacheReadInputTokens": 52712,
    "cacheWriteInputTokenCount": 28786,
    "cacheWriteInputTokens": 28786,
    "inputTokens": 1,
    "outputTokens": 722,
    "serverToolUsage": {},
    "totalTokens": 82221
  },
  "metrics": {
    "latencyMs": 7656
  }
}
````

### Model text, verbatim

اكتمل الفحص. التحقق من القيم المُعدَّلة الثلاث ناجح:

| الحقل | القيمة القديمة | القيمة الجديدة | ✓ |
|---|---|---|---|
| `1:6` رقم الوثيقة | `POL009184` | **`POL009185`** | ✓ |
| `1:17` شهر بداية التأمين | `6` | **`7`** | ✓ |
| `1:16` يوم بداية التأمين | `1` | **`1`** | ✓ |
| `1:18` سنة بداية التأمين | `2026` | **`2026`** | ✓ |
| `1:33` شهر نهاية التأمين | `5` | **`6`** | ✓ |
| `1:32` يوم نهاية التأمين | `31` | **`30`** | ✓ |
| `1:34` سنة نهاية التأمين | `2027` | **`2027`** | ✓ |

جميع حقول المالك والمركبة بقيت بلا تغيير. عبارة المسودة التدريبية لا تزال حاضرة في أعلى الصفحة.

---

## ملخص ما تم

**التغييرات المُنجَزة** (بيانات التأمين فقط):

| الحقل | قبل | بعد | المصدر |
|---|---|---|---|
| رقم الوثيقة (`1:6`) | `POL009184` | `POL009185` | تصحيح من رسالتك |
| تاريخ بداية التأمين | 1 / **6** / 2026 | 1 / **7** / 2026 | تصحيح من رسالتك |
| تاريخ نهاية التأمين | **31** / **5** / 2027 | **30** / **6** / 2027 | تصحيح من رسالتك |

**ما لم يتغير:** بيانات المالك، بيانات المركبة، عنوان السكن، عبارة المسودة، جميع الحقول الأخرى.

**مسار الملف المحفوظ:**
```
bundle/revision-2/application.pdf
```
(المراجعة 1 محفوظة أيضاً كسجل سابق في `bundle/revision-1/application.pdf`)
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 9,
    "agent_steps": 12,
    "user_turns": 1,
    "input_tokens": 369071,
    "output_tokens": 4364,
    "total_tokens": 373435,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 10,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 369071,
      "output_tokens": 4364,
      "total_tokens": 373435
    },
    "bedrock_usage": {
      "uncached_input_tokens": 14,
      "cache_read_input_tokens": 287559,
      "cache_write_input_tokens": 81498,
      "output_tokens": 4364
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 14,
      "cache_read_input_tokens": 287559,
      "cache_write_input_tokens": 81498,
      "output_tokens": 4364
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/application.pdf](artifacts/bundle/revision-1/application.pdf) — 3318507 bytes; SHA-256 `1c3f64a7c09fff07f966f1b8aed3a341587eebe0b6964e8bfa10c1028e260d40`.

- [bundle/revision-2/application.pdf](artifacts/bundle/revision-2/application.pdf) — 3318479 bytes; SHA-256 `bb1a4773ce4e7ad96732a83b90783fb7659a571328b40e707060ccd63cb46343`.
