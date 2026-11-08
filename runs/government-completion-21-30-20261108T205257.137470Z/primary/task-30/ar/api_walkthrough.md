# Exact Bedrock Converse walkthrough — GOV-TA-MA-001-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-MA-001-ar",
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
    "conditions_sha256": "1352ef05c4b79cadce47e96563cf76ceba635c1c27bcd856774f2df4c4998098",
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
    "text": "أجب عن سؤال المستخدم بالعربية، وأسند الادعاءات في الإجابة وفي الملفات النصية المحفوظة إلى مواضع تدعمها في الوثائق المتاحة. صِغ الإحالة إلى النص الذي اطّلعت عليه هكذا [DOCUMENT_ID#pPAGE:LSTART-LEND]، بما في ذلك الأقواس المربعة. للإحالة إلى سطر واحد، استخدم رقمه للبداية والنهاية معاً. وضّح ما لا تكفي الأدلة لتحديده.\n"
  },
  {
    "text": "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. يمكن إرسال رسائل مساعدة أو إجابة نهائية، ولا توجد جولات لردود المستخدم. الحد الأقصى 120 إجراءً، منها 110 استدعاءً للأدوات، خلال 2400 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 32000 حرفاً."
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
        "text": "رقمن نموذج وصل إيداع طلبات الحصول على القرارات الإدارية في الدورية المغربية D-2794 المؤرخة 21 أبريل 2021، للاحتفاظ بمخطط تحضيري تاريخي قابل للتدقيق. لا يوجد ملف طلب أو شخص أو قرار إداري محدد. احفظ receipt_draft.json بالمفاتيح header,document_rows,administrative,issued؛ مثّل حقول رأس الوصل والحقول الإدارية الحقيقية بقيم null، واجعل document_rows فارغة وissued=false. وانقل أمثلة جدول الوثائق المطبوعة في printed_examples.csv، منفصلة عن المسودة، بالأعمدة row,document_label,deposited,external_with_permission,missing_from_applicant؛ رقم الصفوف بدءاً من 1، وانقل X والفراغات كما وردت. احفظ review.md يشرح معاني الخانات والحواشي وتبعيات استكمال الملف والجهات والآجال دون اختلاق بيانات أو افتراض أن كل حكم ما زال سارياً. أرفق الدورية الأصلية كاملة باسم circular.pdf وأعطني مسارات الملفات."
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
    "input_tokens": 13242,
    "output_tokens": 28,
    "total_tokens": 13270,
    "provider_total_tokens": 13270,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 13239
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.347456985997269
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
            "toolUseId": "tooluse_brSF0Pi3BdnwCzaYp0fwpd",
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
        "inputTokens": 13239,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 13239,
    "cacheWriteInputTokens": 13239,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 13270
  },
  "metrics": {
    "latencyMs": 916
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
          "name": "list_documents",
          "toolUseId": "tooluse_brSF0Pi3BdnwCzaYp0fwpd",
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
          "toolUseId": "tooluse_brSF0Pi3BdnwCzaYp0fwpd",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "MA-SRC-CIRCULAR-D2794",
                    "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                    "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                    "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                    "publication_date": "2021-04-21",
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 14,
                    "page_line_counts": [
                      27,
                      27,
                      28,
                      27,
                      19,
                      24,
                      34,
                      27,
                      31,
                      23,
                      28,
                      24,
                      24,
                      33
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
    "input_tokens": 13659,
    "output_tokens": 92,
    "total_tokens": 13751,
    "provider_total_tokens": 13751,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13239,
    "cache_write_input_tokens": 419
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.575914136999927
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "page": 1,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_ctdCbuLZ27qHRMCPegitPT",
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
        "inputTokens": 419,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13239,
    "cacheReadInputTokens": 13239,
    "cacheWriteInputTokenCount": 419,
    "cacheWriteInputTokens": 419,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 13751
  },
  "metrics": {
    "latencyMs": 1110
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
          "input": {
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "page": 1,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_ctdCbuLZ27qHRMCPegitPT",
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
          "toolUseId": "tooluse_ctdCbuLZ27qHRMCPegitPT",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
                  ]
                },
                "page": 1,
                "total_lines": 27,
                "start_line": 1,
                "end_line": 27,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "المملكة المغربية"
                  },
                  {
                    "line": 2,
                    "text": "وزارة الداخلية"
                  },
                  {
                    "line": 3,
                    "text": "المديرية العامة للجماعات الترابية"
                  },
                  {
                    "line": 4,
                    "text": "مديرية تنمية الكفاءات والتحول الرقمي"
                  },
                  {
                    "line": 5,
                    "text": "رقم: D-2794"
                  },
                  {
                    "line": 6,
                    "text": "تاريخ: 21 أبريل 2021"
                  },
                  {
                    "line": 7,
                    "text": "وزير الداخلية"
                  },
                  {
                    "line": 8,
                    "text": "إلى السيدات والسادة"
                  },
                  {
                    "line": 9,
                    "text": "- ولاة الجهات وعمال عمالات وعمالات المقاطعات وأقاليم المملكة"
                  },
                  {
                    "line": 10,
                    "text": "- رئيسات ورؤساء مجالس الجماعات الترابية"
                  },
                  {
                    "line": 11,
                    "text": "الموضوع: تطبيق مقتضيات القانون رقم 55.19 المتعلق بتبسيط المساطر والإجراءات الإدارية من طرف الجماعات الترابية ومجموعاتها وهيئاتها."
                  },
                  {
                    "line": 12,
                    "text": "سلام تام بوجود مولانا الإمام"
                  },
                  {
                    "line": 13,
                    "text": "وبعد، تنفيذا للتوجيهات الملكية السامية لصاحب الجلالة الملك محمد السادس نصره الله وأيده الرامية إلى تمكين المرتفق، مواطنا كان أو مقاولة، من قضاء مصالحه في أحسن الظروف والآجال، مع"
                  },
                  {
                    "line": 14,
                    "text": "الحرص على تبسيط المساطر وشفافيتها وتقريب المرافق والخدمات الأساسية منه، تم بتاريخ 19 مارس 2020 إصدار الظهير الشريف رقم 1.20.06 بتنفيذ القانون رقم 55.19 المتعلق بتبسيط المساطر"
                  },
                  {
                    "line": 15,
                    "text": "والإجراءات الإدارية وبعض النصوص التنظيمية المتعلقة به."
                  },
                  {
                    "line": 16,
                    "text": "وتجب الإشارة إلى أن القانون رقم 55.19 قد جاء بمجموعة من المبادئ والقواعد الجديدة التي تنظم المساطر والإجراءات الإدارية المتعلقة بالقرارات الإدارية، التي يطلبها المرتفقون من كل شخص"
                  },
                  {
                    "line": 17,
                    "text": "اعتباري خاضع للقانون العام، بما فيها الجماعات الترابية ومجموعاتها وهيئاتها."
                  },
                  {
                    "line": 18,
                    "text": "1. أهم مستجدات القانون رقم 55.19"
                  },
                  {
                    "line": 19,
                    "text": "يلزم القانون رقم 55.19 الإدارات بمطالبة المرتفقين حصريا، بالقرارات الإدارية والوثائق والمستندات التي تنص عليها النصوص التشريعية أو التنظيمية الجاري بها العمل والتي تم نشرها"
                  },
                  {
                    "line": 20,
                    "text": "بالبوابة الوطنية للمساطر والإجراءات الإدارية. كما يمنع مطالبة المرتفق بأكثر من نسخة واحدة من ملف الطلب المتعلق بالقرار الإداري والوثائق المكونة له أو بتصحيح الإمضاء على الوثائق"
                  },
                  {
                    "line": 21,
                    "text": "والمستندات المكونة للملف، هذا فضلا عن عدم المطالبة بنسخ مطابقة لأصل الوثائق والمستندات المكونة لملف الطلب."
                  },
                  {
                    "line": 22,
                    "text": "وقد تم تحديد الأجل الأقصى لتسليم كل قرار إداري، إذ يجب أن لا يتعدى هذا الأجل في جميع الحالات 30 يوما، فيما يتعلق بالقرارات الإدارية المتعلقة بإنجاز مشاريع الاستثمار و60 يوما فيما"
                  },
                  {
                    "line": 23,
                    "text": "يخص باقي القرارات الإدارية، مع إمكانية تمديد هذا الأجل مرة واحدة فقط عندما تقتضي معالجة طلب المرتفق إنجاز خبرة تقنية أو بحث عمومي، وفق ضوابط يحددها القانون."
                  },
                  {
                    "line": 24,
                    "text": "الهاتف: +212 5 37 28 62 12 - الفاكس: +212 5 37 28 62 14"
                  },
                  {
                    "line": 25,
                    "text": "العنوان الإلكتروني: ddctd_dgct@interieur.gov.ma"
                  },
                  {
                    "line": 26,
                    "text": "الموقع الإلكتروني: collectivites-territoriales.gov.ma"
                  },
                  {
                    "line": 27,
                    "text": "1"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "الرقم مكتوب بخط اليد؛ التاريخ ظاهر في ختم أزرق. علامات القلم غير اللفظية محفوظة في الصورة ولم تُحوّل إلى كلمات.",
                  "عبارة «19 مارس 2020» منسوخة كما تظهر في متن الدورية؛ لم تُصحّح اعتمادا على مصادر أخرى."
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
    "input_tokens": 15907,
    "output_tokens": 92,
    "total_tokens": 15999,
    "provider_total_tokens": 15999,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13658,
    "cache_write_input_tokens": 2248
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3698572909997893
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "page": 2,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_Jr0IAugDB5rPdrH7jHPuDj",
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
        "inputTokens": 2248,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13658,
    "cacheReadInputTokens": 13658,
    "cacheWriteInputTokenCount": 2248,
    "cacheWriteInputTokens": 2248,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 15999
  },
  "metrics": {
    "latencyMs": 1086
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "page": 2,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_Jr0IAugDB5rPdrH7jHPuDj",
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
          "toolUseId": "tooluse_Jr0IAugDB5rPdrH7jHPuDj",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
                  ]
                },
                "page": 2,
                "total_lines": 27,
                "start_line": 1,
                "end_line": 27,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "وتجدر الإشارة أيضا، إلى أن هذا القانون يلزم الإدارة بتسليم المرتفقين وصلا عند إيداعهم لطلباتهم المتعلقة بالقرارات الإدارية التي لا يتم تسليمها على الفور، حيث يعتد بالتاريخ المضمن"
                  },
                  {
                    "line": 2,
                    "text": "في هذا الوصل لتحديد مدى احترام آجال تسليم القرار وعند الاقتضاء لتطبيق مبدأ اعتبار سكوت الإدارة بمثابة موافقة أو لتقديم الطعون الإدارية (الملحق رقم 4)."
                  },
                  {
                    "line": 3,
                    "text": "وفي هذا الإطار، سيتم تحديد القرارات الإدارية التي يمكن أن يعتبر فيها سكوت الإدارة، بعد انصرام الآجال المحددة، بمثابة موافقة، بنص تنظيمي ينشر لاحقا."
                  },
                  {
                    "line": 4,
                    "text": "كما أنه تم تأطير هذه العملية، بما يكفل للمرتفق ضمان الاستفادة من هذا الحق، حيث يمكن لهذا الأخير، عند انقضاء الآجال المحددة لتسليم القرار الإداري المعني (فيما يتعلق بالقرارات"
                  },
                  {
                    "line": 5,
                    "text": "الإدارية المسلمة من طرف الجماعات الترابية أو مجموعاتها أو هيئاتها)، أن يتقدم بطلب لرئيس الجماعة الترابية أو المجموعة أو الهيئة المعني، الذي يتوجب عليه، داخل أجل 7 أيام من تقديم"
                  },
                  {
                    "line": 6,
                    "text": "الطلب، تسليم المرتفق قرارا إداريا يفيد أن سكوت الإدارة هو بمثابة موافقة."
                  },
                  {
                    "line": 7,
                    "text": "وفي حالة عدم تسلمه لهذا القرار بعد انقضاء أجل 7 أيام المشار إليه أعلاه، يلجأ المرتفق إلى والي الجهة أو عامل العمالة أو الإقليم، حسب الحالة، قصد طلب الإشهاد بالسكوت المعتبر بمثابة"
                  },
                  {
                    "line": 8,
                    "text": "موافقة. ويسلم الوالي أو العامل المعني الإشهاد المطلوب، بعد مراسلة الرئيس المعني قصد الإدلاء بتوضيحات كتابية حول أسباب امتناعه عن تسليم القرار الإداري، وذلك داخل أجل لا يتعدى 10"
                  },
                  {
                    "line": 9,
                    "text": "أيام ابتداء من تاريخ التوصل بطلب المرتفق."
                  },
                  {
                    "line": 10,
                    "text": "أما فيما يخص القرارات التي لا يمكن أن يعتبر فيها سكوت الإدارة بمثابة موافقة، فقد أجاز القانون رقم 55.19 للمرتفق، في حالتي سكوت الإدارة أو ردها السلبي، داخل أجل لا يتعدى 30 يوما"
                  },
                  {
                    "line": 11,
                    "text": "ابتداء من تاريخ انقضاء الآجال المحددة لتسليم القرار أو من تاريخ تلقي الرد السلبي، إمكانية تقديمه لطعن لدى رئيس الجماعة الترابية أو مجموعة الجماعات الترابية أو هيئة الجماعة الترابية"
                  },
                  {
                    "line": 12,
                    "text": "المكلفة بتسليم القرار الإداري موضوع الطلب. وفي حالة عدم رد هذا الأخير داخل أجل أقصاه 15 يوما، يجوز للمرتفق إحالة الأمر إلى والي الجهة أو عامل العمالة أو الإقليم، الذي يقوم بمراسلة"
                  },
                  {
                    "line": 13,
                    "text": "الرئيس المعني بغرض دعوته للبت في موضوع الطعن المقدم داخل أجل لا يتعدى 10 أيام ابتداء من تاريخ التوصل بطلب الطعن."
                  },
                  {
                    "line": 14,
                    "text": "انطلاقا مما سلف، تتطلب أجرأة القانون رقم 55.19 من جهة، تظافر جهود وانخراط كل المتدخلين على المستوى المركزي والترابي والمجالس المنتخبة، ومن جهة أخرى اعتماد البوابة الوطنية للمساطر"
                  },
                  {
                    "line": 15,
                    "text": "والإجراءات الإدارية لما لها من دور محوري في تنزيل هذا الورش الوطني."
                  },
                  {
                    "line": 16,
                    "text": "2. أجرأة مقتضيات القانون رقم 55.19 المتعلق بتبسيط المساطر والإجراءات الإدارية"
                  },
                  {
                    "line": 17,
                    "text": "2.1 - على مستوى المديرية العامة للجماعات الترابية:"
                  },
                  {
                    "line": 18,
                    "text": "نظرا للأهمية التي يكتسيها هذا القانون، عبأت وزارة الداخلية، من خلال المديرية العامة للجماعات الترابية، جميع الطاقات والإمكانيات اللازمة لبلوغ الغايات المرجوة منه، داخل الآجال"
                  },
                  {
                    "line": 19,
                    "text": "المحددة."
                  },
                  {
                    "line": 20,
                    "text": "وأخذا بعين الاعتبار المبادئ والقواعد والضوابط التي جاء بها القانون رقم 55.19 ونصوصه التطبيقية، مكنت هذه المقاربة من جرد وتصنيف وتوثيق وتدوين ما مجموعه 146 قرارا إداريا يخص مجالات"
                  },
                  {
                    "line": 21,
                    "text": "تدخل الجماعات الترابية ومجموعاتها وهيئاتها (الملحق رقم 1). حيث همت هذه القرارات مجالات التعمير والربط بالشبكات العمومية والوقاية وحفظ الصحة والحالة المدنية والجبايات المحلية"
                  },
                  {
                    "line": 22,
                    "text": "واحتلال الملك العمومي الجماعي والأنشطة الاقتصادية والحرفية والصناعية والنقل. وتطبيقا لمقتضيات المادة 26 من نفس القانون، فقد تم نشر جميع هذه القرارات بالبوابة الوطنية للمساطر"
                  },
                  {
                    "line": 23,
                    "text": "والإجراءات الإدارية: www.idarati.ma."
                  },
                  {
                    "line": 24,
                    "text": "الهاتف: +212 5 37 28 62 12 - الفاكس: +212 5 37 28 62 14"
                  },
                  {
                    "line": 25,
                    "text": "العنوان الإلكتروني: ddctd_dgct@interieur.gov.ma"
                  },
                  {
                    "line": 26,
                    "text": "الموقع الإلكتروني: collectivites-territoriales.gov.ma"
                  },
                  {
                    "line": 27,
                    "text": "2"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "علامة قلم غير لفظية قرب أسفل الصفحة محفوظة في الصورة."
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
    "input_tokens": 18815,
    "output_tokens": 92,
    "total_tokens": 18907,
    "provider_total_tokens": 18907,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15906,
    "cache_write_input_tokens": 2908
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.917449578999367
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "max_lines": 120,
              "page": 3
            },
            "name": "read_document",
            "toolUseId": "tooluse_sGTEwfTtdQBM8RyAQtnGsD",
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
        "inputTokens": 2908,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15906,
    "cacheReadInputTokens": 15906,
    "cacheWriteInputTokenCount": 2908,
    "cacheWriteInputTokens": 2908,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 18907
  },
  "metrics": {
    "latencyMs": 1366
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 3
          },
          "name": "read_document",
          "toolUseId": "tooluse_sGTEwfTtdQBM8RyAQtnGsD",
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
          "toolUseId": "tooluse_sGTEwfTtdQBM8RyAQtnGsD",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
                  ]
                },
                "page": 3,
                "total_lines": 28,
                "start_line": 1,
                "end_line": 28,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "كما وجب التأكيد، على أن القرارات الإدارية التي كانت تسلم سابقا من طرف مصالح الجماعات على الخصوص، والتي تبين على أنها لا تتوفر على سند قانوني ولكونها فقط قرارات متعلقة بإثبات حالة"
                  },
                  {
                    "line": 2,
                    "text": "أو واقع (الملحق رقم 02) لم يتم نشرها، وذلك انسجاما مع جوهر القانون رقم 55.19. وفي هذا الإطار، من المنتظر أن يتم تعويض هذه القرارات بتصاريح للشرف من طرف القطاعات الوزارية والمؤسسات"
                  },
                  {
                    "line": 3,
                    "text": "المعنية بلائحة هذه القرارات التي تشكل وثائق يتم طلبها في بعض الحالات من مرتفقيها أو مرتفقي المصالح التابعة لها أو الخاضعة لمراقبتها."
                  },
                  {
                    "line": 4,
                    "text": "ونظرا للدور الأساسي الذي تلعبه الرقمنة في تفعيل ورش تبسيط المساطر والإجراءات الإدارية، بادرت وزارة الداخلية، في إطار مقاربة استباقية، إلى رقمنة مجموعة من المساطر والإجراءات"
                  },
                  {
                    "line": 5,
                    "text": "الإدارية المتعلقة بالقرارات الإدارية المسلمة من طرف الجماعات الترابية، وذلك عبر إحداث منصات خاصة أو تطوير خدمات إلكترونية (الملحق رقم 3). كما عملت المديرية العامة للجماعات الترابية"
                  },
                  {
                    "line": 6,
                    "text": "ابتداء من شهر مارس 2021 على إعداد وتنظيم برنامج تحسيسي قصد التعريف بمضامين القانون 55-19 وفهم مشترك لمقتضياته لفائدة ممثلي أقسام الجماعات الترابية بالعمالات والأقاليم وكذا"
                  },
                  {
                    "line": 7,
                    "text": "المسؤولين عن هذا الورش على مستوى الجماعات الترابية."
                  },
                  {
                    "line": 8,
                    "text": "2.2 - على مستوى الإدارة الترابية:"
                  },
                  {
                    "line": 9,
                    "text": "اعتبارا للأهمية البالغة لهذا الورش، يضطلع السيدة والسادة ولاة الجهات وعمال عمالات وعمالات المقاطعات وأقاليم المملكة بأدوار أساسية لبلوغ الغايات المرجوة منه، وذلك من خلال:"
                  },
                  {
                    "line": 10,
                    "text": "• عقد لقاءات تواصلية مع السيدات والسادة رؤساء مجالس الجماعات الترابية ومجالس المقاطعات والغرف والهيئات المهنية ومسؤولي المصالح الإدارية وشركات التنمية المحلية ووكالات توزيع الماء"
                  },
                  {
                    "line": 11,
                    "text": "والكهرباء وشركات التدبير المفوض، بالإضافة إلى الفعاليات الاقتصادية والجمعوية ووسائل الإعلام المحلية والوطنية، مع مراعاة التدابير الاحترازية والوقائية المرتبطة بمحاصرة فيروس كورونا"
                  },
                  {
                    "line": 12,
                    "text": "أو تنظيم هذه اللقاءات عبر تقنية المناظرة المرئية، للتعريف بالقانون رقم 55.19 والبوابة الوطنية للمساطر والإجراءات الإدارية. وستتم موافاتكم عبر البريد الإلكتروني \"admin\" بعرض حول أهم"
                  },
                  {
                    "line": 13,
                    "text": "مستجدات القانون رقم 55.19 قصد الاستعانة به في هذه اللقاءات، عند الحاجة؛"
                  },
                  {
                    "line": 14,
                    "text": "• السهر على تعميم المنصات الإلكترونية المتاحة (طبقا للمواد 13 و25 من القانون رقم 55.19) على جميع الجماعات الترابية، مع الحرص على ضمان انخراطها في جميع أوراش الرقمنة التي تباشرها"
                  },
                  {
                    "line": 15,
                    "text": "الوزارة حاليا؛"
                  },
                  {
                    "line": 16,
                    "text": "• تتبع المؤشرات المتعلقة بمعالجة وتسليم القرارات الإدارية التي توفرها المنصات الإلكترونية خاصة المؤشرات المتعلقة بالآجال، والحرص على أن يتم اتخاذ الإجراءات الإدارية والتأديبية"
                  },
                  {
                    "line": 17,
                    "text": "الجاري بها العمل في حق المخالفين الذين لا يحترمون هذه الآجال؛"
                  },
                  {
                    "line": 18,
                    "text": "• السهر على التطبيق السليم لمسطرة اعتبار سكوت الإدارة بمثابة موافقة ومسطرة الطعن الإداري (مباشرة بعد صدور النص التنظيمي المشار إليه في المادة 19 من القانون رقم 55.19، الذي سيحدد"
                  },
                  {
                    "line": 19,
                    "text": "القرارات المعنية بهذا الإجراء)؛"
                  },
                  {
                    "line": 20,
                    "text": "• السهر على أن تقوم الجماعات الترابية ومجموعاتها وهيئاتها بتعليل جميع قراراتها الإدارية السلبية وفق التشريع الجاري به العمل."
                  },
                  {
                    "line": 21,
                    "text": "2.3 - على مستوى الجماعات الترابية ومجموعاتها وهيئاتها:"
                  },
                  {
                    "line": 22,
                    "text": "يضطلع السيدات والسادة رؤساء مجالس الجماعات الترابية ومجموعاتها وهيئاتها ومجالس المقاطعات بالمهام التالية:"
                  },
                  {
                    "line": 23,
                    "text": "• تمكين كل الموظفين العاملين بالجماعات الترابية ومجموعاتها وهيئاتها من الاستفادة من دورات التحسيس والتكوين بالتنسيق مع السيدة والسادة ولاة الجهات وعمال العمالات وعمالات المقاطعات"
                  },
                  {
                    "line": 24,
                    "text": "والأقاليم، خصوصا فيما يتعلق باقتراح الموظفين المستهدفين من هذه الدورات؛"
                  },
                  {
                    "line": 25,
                    "text": "الهاتف: +212 5 37 28 62 12 - الفاكس: +212 5 37 28 62 14"
                  },
                  {
                    "line": 26,
                    "text": "العنوان الإلكتروني: ddctd_dgct@interieur.gov.ma"
                  },
                  {
                    "line": 27,
                    "text": "الموقع الإلكتروني: collectivites-territoriales.gov.ma"
                  },
                  {
                    "line": 28,
                    "text": "3"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "علامة قلم غير لفظية قرب أسفل الصفحة محفوظة في الصورة."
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
    "input_tokens": 21649,
    "output_tokens": 92,
    "total_tokens": 21741,
    "provider_total_tokens": 21741,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18814,
    "cache_write_input_tokens": 2834
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.837481434995425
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "max_lines": 120,
              "page": 4
            },
            "name": "read_document",
            "toolUseId": "tooluse_hxz19vAOGHtKnYUtbBcouJ",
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
        "inputTokens": 2834,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18814,
    "cacheReadInputTokens": 18814,
    "cacheWriteInputTokenCount": 2834,
    "cacheWriteInputTokens": 2834,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 21741
  },
  "metrics": {
    "latencyMs": 1420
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 4
          },
          "name": "read_document",
          "toolUseId": "tooluse_hxz19vAOGHtKnYUtbBcouJ",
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
          "toolUseId": "tooluse_hxz19vAOGHtKnYUtbBcouJ",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
                  ]
                },
                "page": 4,
                "total_lines": 27,
                "start_line": 1,
                "end_line": 27,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "• الانخراط في حملات التواصل الخارجي، وذلك من خلال تعليق الملصقات واللافتات بمقرات الجماعات الترابية ومجموعاتها وهيئاتها والانفتاح على جمعيات المجتمع المدني المهتمة؛"
                  },
                  {
                    "line": 2,
                    "text": "• حث جميع الموظفين وإلزامهم بعدم مطالبة المرتفقين إلا بالمساطر والإجراءات والوثائق المنشورة ببوابة \"إدارتي\"، مع ضرورة احترام الآجال المنصوص عليها وتسليم وصل للمرتفقين، وفق النموذج"
                  },
                  {
                    "line": 3,
                    "text": "المحدد (الملحق رقم 4)، بالنسبة للقرارات الإدارية التي لا تسلم على الفور، والحرص على اتخاذ الإجراءات الإدارية والتأديبية اللازمة الجاري بها العمل في حق كل من خالف ذلك؛"
                  },
                  {
                    "line": 4,
                    "text": "• تعليل جميع القرارات الإدارية السلبية وفق التشريع الجاري به العمل؛"
                  },
                  {
                    "line": 5,
                    "text": "• التطبيق السليم لمسطرة اعتبار سكوت الإدارة بمثابة موافقة ومسطرة الطعن الإداري (مباشرة بعد صدور النص التنظيمي المشار إليه في المادة 19 من القانون رقم 55.19، الذي سيحدد القرارات"
                  },
                  {
                    "line": 6,
                    "text": "المعنية بهذا الإجراء)؛"
                  },
                  {
                    "line": 7,
                    "text": "• تتبع المؤشرات المتعلقة بمعالجة وتسليم القرارات الإدارية التي ستوفرها المنصات الإلكترونية خاصة المؤشرات المتعلقة بالآجال؛"
                  },
                  {
                    "line": 8,
                    "text": "• الانخراط الكلي في المنصات الإلكترونية المتاحة (طبقا للمواد 13 و25 من القانون رقم 55.19) وفي جميع أوراش الرقمنة التي تباشرها وزارة الداخلية حاليا."
                  },
                  {
                    "line": 9,
                    "text": "3. البوابة الوطنية للمساطر والإجراءات الإدارية: http://idarati.ma"
                  },
                  {
                    "line": 10,
                    "text": "في إطار تفعيل مقتضيات المادة 26 من القانون رقم 55.19 المتعلق بتبسيط المساطر والإجراءات الإدارية، تم العمل على إحداث البوابة الوطنية للمساطر والإجراءات الإدارية، التي تشكل منصة"
                  },
                  {
                    "line": 11,
                    "text": "رقمية مشتركة وموحدة لجميع القرارات الإدارية التي تصدرها الإدارة بمختلف أصنافها والتي توفر فضاء إخباريا باللغة العربية، يمكن المرتفقين من الإطلاع على جميع المعلومات الخاصة بالمساطر"
                  },
                  {
                    "line": 12,
                    "text": "والإجراءات الإدارية، كما توفر فضاء خاصا بالإدارات، يمكن هذه الأخيرة من وضع مشاريع مصنفات القرارات الإدارية واقتراح تحيينها عند الاقتضاء، بطريقة إلكترونية وفق ضوابط وآليات سيتم"
                  },
                  {
                    "line": 13,
                    "text": "تحديدها لاحقا."
                  },
                  {
                    "line": 14,
                    "text": "كما سيتم مواصلة الاشتغال خلال الأشهر المقبلة لتوفير الخدمات التالية:"
                  },
                  {
                    "line": 15,
                    "text": "• إحداث فضاء تفاعلي لفائدة المرتفق خاص بكل ما يتعلق بإيداع طلبات القرارات الإدارية وتسليم وصل الإيداع وتتبع الطلبات. بالإضافة إلى توفير الخدمات الرقمية المتعلقة باعتبار سكوت"
                  },
                  {
                    "line": 16,
                    "text": "الإدارة بمثابة موافقة، بعد انصرام الأجل المحدد، مع تمكين المرتفق من إيداع وتتبع الطعون الإدارية؛"
                  },
                  {
                    "line": 17,
                    "text": "• ربط المنصات المتاحة حاليا (\"النظام المعلوماتي لتحديث الحالة المدنية\" \"رخص\" و\"وثيقة\" و\"شكاية\" و\"مكتب الضبط الرقمي\") التي تقدم خدمات للمرتفقين بطريقة تفاعلية ومباشرة مع البوابة"
                  },
                  {
                    "line": 18,
                    "text": "الوطنية للمساطر والإجراءات الإدارية؛"
                  },
                  {
                    "line": 19,
                    "text": "• نشر وتتبع المؤشرات المتعلقة بمعالجة وتسليم القرارات الإدارية؛"
                  },
                  {
                    "line": 20,
                    "text": "• توفير لغات أخرى بالمنصة."
                  },
                  {
                    "line": 21,
                    "text": "كما سيتم في مرحلة ثالثة بعد تعميم عمليات الرقمنة الشاملة، والتي حددها القانون في خمس سنوات، خلق فضاء خاص بالتبادل الرقمي للمستندات والوثائق والبيانات الضرورية فيما بين المصالح"
                  },
                  {
                    "line": 22,
                    "text": "المعنية، والذي سيمكن من معالجة طلبات القرارات الإدارية بشكل تلقائي بين الإدارات دون مطالبة المرتفق بها."
                  },
                  {
                    "line": 23,
                    "text": "******"
                  },
                  {
                    "line": 24,
                    "text": "الهاتف: +212 5 37 28 62 12 - الفاكس: +212 5 37 28 62 14"
                  },
                  {
                    "line": 25,
                    "text": "العنوان الإلكتروني: ddctd_dgct@interieur.gov.ma"
                  },
                  {
                    "line": 26,
                    "text": "الموقع الإلكتروني: collectivites-territoriales.gov.ma"
                  },
                  {
                    "line": 27,
                    "text": "4"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "علامة قلم غير لفظية قرب أسفل الصفحة محفوظة في الصورة."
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
    "input_tokens": 24220,
    "output_tokens": 92,
    "total_tokens": 24312,
    "provider_total_tokens": 24312,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21648,
    "cache_write_input_tokens": 2571
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.937692847001017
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "max_lines": 120,
              "page": 5
            },
            "name": "read_document",
            "toolUseId": "tooluse_E5cB3HJs3kBTMtww2sKn5A",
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
        "inputTokens": 2571,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 21648,
    "cacheReadInputTokens": 21648,
    "cacheWriteInputTokenCount": 2571,
    "cacheWriteInputTokens": 2571,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 24312
  },
  "metrics": {
    "latencyMs": 1488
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 5
          },
          "name": "read_document",
          "toolUseId": "tooluse_E5cB3HJs3kBTMtww2sKn5A",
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
          "toolUseId": "tooluse_E5cB3HJs3kBTMtww2sKn5A",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
                  ]
                },
                "page": 5,
                "total_lines": 19,
                "start_line": 1,
                "end_line": 19,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "وإذ أدعوكم إلى تعميم هذه الدورية على جميع مصالحكم وشرح مضمونها والسهر على تطبيقها من طرف الموارد البشرية للجماعات الترابية ومجموعاتها وهيئاتها، تبقى مصالح هذه الوزارة رهن إشارتكم"
                  },
                  {
                    "line": 2,
                    "text": "لتوفير كل الشروط والإمكانيات من أجل ضمان التطبيق الأمثل لمضمونها، مع إمكانية الإدلاء بكل ملاحظة أو اقتراح بخصوص القرارات الإدارية الخاصة بالجماعات الترابية ومجموعاتها وهيئاتها"
                  },
                  {
                    "line": 3,
                    "text": "والتي تم نشرها بالبوابة الوطنية للمساطر والإجراءات الإدارية، على أن لا تتعارض هذه الملاحظات أو المقترحات مع القواعد والمبادئ المشار إليها سلفا والمضمنة في القانون رقم 55.19."
                  },
                  {
                    "line": 4,
                    "text": "كما يجب عند تقديم هذه الملاحظات أو الاقتراحات، استحضار ضرورة توحيد المساطر الإدارية المتعلقة بالجماعات الترابية على الصعيد الوطني، بغية تيسير عملية تبسيطها ورقمنتها. وقد تم وضع"
                  },
                  {
                    "line": 5,
                    "text": "بريد إلكتروني للتواصل معكم في هذا الشأن: CT.procedures@interieur.gov.ma."
                  },
                  {
                    "line": 6,
                    "text": "وفي الختام، أهيب بالسيدة والسادة الولاة والعمال وكذلك السيدات والسادة رؤساء مجالس الجماعات الترابية بذل كل الجهود من أجل إنجاح هذا الورش الوطني الهام، والذي سيشكل لا محالة منعطفا"
                  },
                  {
                    "line": 7,
                    "text": "هاما في تحديث وتقريب خدمات الإدارة بالنجاعة اللازمة، فضلا عن التأسيس لعلاقة جديدة مبنية على الثقة والشفافية والحكامة الجيدة."
                  },
                  {
                    "line": 8,
                    "text": "والسلام."
                  },
                  {
                    "line": 9,
                    "text": "وزير الداخلية"
                  },
                  {
                    "line": 10,
                    "text": "عبد الوافي لفتيت"
                  },
                  {
                    "line": 11,
                    "text": "المرفقات:"
                  },
                  {
                    "line": 12,
                    "text": "1) لائحة القرارات الإدارية المتعلقة بالجماعات الترابية ومجموعاتها وهيئاتها، حسب المجالات، والتي تم نشرها بالبوابة الوطنية للإجراءات والمساطر الإدارية"
                  },
                  {
                    "line": 13,
                    "text": "2) لائحة القرارات التي تم حذفها"
                  },
                  {
                    "line": 14,
                    "text": "3) لائحة المنصات والخدمات الرقمية المتاحة."
                  },
                  {
                    "line": 15,
                    "text": "4) نموذج وصل إيداع طلبات الحصول على القرارات الإدارية."
                  },
                  {
                    "line": 16,
                    "text": "الهاتف: +212 5 37 28 62 12 - الفاكس: +212 5 37 28 62 14"
                  },
                  {
                    "line": 17,
                    "text": "العنوان الإلكتروني: ddctd_dgct@interieur.gov.ma"
                  },
                  {
                    "line": 18,
                    "text": "الموقع الإلكتروني: collectivites-territoriales.gov.ma"
                  },
                  {
                    "line": 19,
                    "text": "5"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "ختم اسم وزير الداخلية وتوقيع ظاهرين؛ الاسم المقروء نُسخ، ورسم التوقيع وعلامة القلم غير اللفظية محفوظان في الصورة."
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
    "input_tokens": 26020,
    "output_tokens": 92,
    "total_tokens": 26112,
    "provider_total_tokens": 26112,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 24219,
    "cache_write_input_tokens": 1800
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5380793700023787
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "max_lines": 120,
              "page": 6
            },
            "name": "read_document",
            "toolUseId": "tooluse_KWEakvzKDQAARV1LbBV9In",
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
        "inputTokens": 1800,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 24219,
    "cacheReadInputTokens": 24219,
    "cacheWriteInputTokenCount": 1800,
    "cacheWriteInputTokens": 1800,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 26112
  },
  "metrics": {
    "latencyMs": 1017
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 6
          },
          "name": "read_document",
          "toolUseId": "tooluse_KWEakvzKDQAARV1LbBV9In",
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
          "toolUseId": "tooluse_KWEakvzKDQAARV1LbBV9In",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
                  ]
                },
                "page": 6,
                "total_lines": 24,
                "start_line": 1,
                "end_line": 24,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الملحق رقم 1: لائحة القرارات الإدارية الخاصة بالجماعات الترابية ومجموعاتها وهيئاتها"
                  },
                  {
                    "line": 2,
                    "text": "المجال | اسم القرار"
                  },
                  {
                    "line": 3,
                    "text": "الأنشطة الاقتصادية، الحرفية والصناعية"
                  },
                  {
                    "line": 4,
                    "text": "1 | قرار الترخيص باستغلال مؤسسة مصنفة من الدرجة الثانية"
                  },
                  {
                    "line": 5,
                    "text": "2 | التصريح باستغلال مؤسسة مصنفة من الدرجة الثالثة"
                  },
                  {
                    "line": 6,
                    "text": "3 | التصريح بممارسة نشاط تجاري أو حرفي أو صناعي غير منظم - اللائحة 1-"
                  },
                  {
                    "line": 7,
                    "text": "4 | قرار الإذن بممارسة نشاط تجاري أو حرفي أو صناعي غير منظم خاضع لدفتر التحملات - اللائحة 2-"
                  },
                  {
                    "line": 8,
                    "text": "5 | قرار الإذن بممارسة نشاط تجاري أو حرفي أو صناعي غير منظم خاضع لبحث المنافع والمضار أو بحث المنافع والمضار ودفتر التحملات - اللائحة 3-"
                  },
                  {
                    "line": 9,
                    "text": "6 | قرار الإذن بالفتح المبكر أو الإغلاق المتأخر"
                  },
                  {
                    "line": 10,
                    "text": "7 | قرار إلغاء رخصة أو تصريح"
                  },
                  {
                    "line": 11,
                    "text": "8 | قرار تحويل رخصة، إذن أو تصريح في اسم آخر"
                  },
                  {
                    "line": 12,
                    "text": "الشبكات العمومية"
                  },
                  {
                    "line": 13,
                    "text": "09 | الاشتراك في شبكة الماء الصالح للشرب والكهرباء من التوتر المنخفض"
                  },
                  {
                    "line": 14,
                    "text": "10 | الاشتراك في شبكة الكهرباء من التوتر المتوسط"
                  },
                  {
                    "line": 15,
                    "text": "11 | فسخ عقد الاشتراك المتعلق بالماء الصالح للشرب و/أو الكهرباء"
                  },
                  {
                    "line": 16,
                    "text": "12 | تجهيز التجزئات والمجموعات العقارية بشبكة الماء الصالح للشرب والتطهير السائل والكهرباء"
                  },
                  {
                    "line": 17,
                    "text": "13 | الربط بشبكة الماء الصالح للشرب والتطهير السائل للوحدات الصناعية"
                  },
                  {
                    "line": 18,
                    "text": "14 | الربط الفردي بشبكة الماء الصالح للشرب والتطهير السائل والكهرباء من التوتر المنخفض"
                  },
                  {
                    "line": 19,
                    "text": "15 | الربط بشبكة الكهرباء من التوتر المتوسط"
                  },
                  {
                    "line": 20,
                    "text": "16 | الربط الاجتماعي بشبكة الماء الصالح للشرب والتطهير السائل والكهرباء بالنسبة للموزعين المانحين لهذه الخدمة"
                  },
                  {
                    "line": 21,
                    "text": "17 | الربط الفردي بشبكة الماء الصالح للشرب والكهرباء بالنسبة للعدادات المشتركة الخاصة بالاستعمالات المنزلية، والموجودة بالمدن العتيقة أو بالأحياء غير المهيكلة أو تلك التي توجد في"
                  },
                  {
                    "line": 22,
                    "text": "طور الهيكلة"
                  },
                  {
                    "line": 23,
                    "text": "18 | الاستفادة من نظام فوترة العدادات المشتركة للماء والكهرباء بالمدن العتيقة والأحياء غير المهيكلة"
                  },
                  {
                    "line": 24,
                    "text": "1"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "الجدول ذو ثلاثة أعمدة: عمود الترقيم بلا عنوان، ثم المجال، ثم اسم القرار. قيم المجال خلايا مدمجة تشمل الصفوف 1–8 والصفوف 09–18؛ مُثلت كترويسة قبل صفوفها دون تغيير ترتيب الصفوف.",
                  "علامة قلم غير لفظية أعلى الصفحة محفوظة في الصورة."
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
    "input_tokens": 27956,
    "output_tokens": 92,
    "total_tokens": 28048,
    "provider_total_tokens": 28048,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26019,
    "cache_write_input_tokens": 1936
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5385203920013737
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "max_lines": 120,
              "page": 11
            },
            "name": "read_document",
            "toolUseId": "tooluse_jA0Wls4fygOJ3nMS4uhM58",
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
        "inputTokens": 1936,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26019,
    "cacheReadInputTokens": 26019,
    "cacheWriteInputTokenCount": 1936,
    "cacheWriteInputTokens": 1936,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 28048
  },
  "metrics": {
    "latencyMs": 1075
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 11
          },
          "name": "read_document",
          "toolUseId": "tooluse_jA0Wls4fygOJ3nMS4uhM58",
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
          "toolUseId": "tooluse_jA0Wls4fygOJ3nMS4uhM58",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
                  ]
                },
                "page": 11,
                "total_lines": 28,
                "start_line": 1,
                "end_line": 28,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الممتلكات العمومية الجماعية"
                  },
                  {
                    "line": 2,
                    "text": "123 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: إقامة تظاهرات (فنية، ثقافية، رياضية، تجارية ترويجية)"
                  },
                  {
                    "line": 3,
                    "text": "124 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: السيرك"
                  },
                  {
                    "line": 4,
                    "text": "125 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: إقامة فضاء للألعاب"
                  },
                  {
                    "line": 5,
                    "text": "126 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: التصوير"
                  },
                  {
                    "line": 6,
                    "text": "127 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية: إقامة كشك"
                  },
                  {
                    "line": 7,
                    "text": "128 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي لأغراض تجارية أو صناعية أو مهنية - تغيير مكان إقامة كشك"
                  },
                  {
                    "line": 8,
                    "text": "129 | قرار الترخيص بالاحتلال المؤقت للملك العمومي الجماعي مؤقتا لإقامة أجهزة المراقبة والمعاينة الآلية لمخالفات قانون السير (RADARS)"
                  },
                  {
                    "line": 9,
                    "text": "130 | قرار الترخيص بالاحتلال المؤقت للملك العام الجماعي لفائدة متعهدي الشبكة العامة للمواصلات لتمرير خطوط الاتصالات والمنشآت المرتبطة بها"
                  },
                  {
                    "line": 10,
                    "text": "131 | قرار الترخيص بالاحتلال المؤقت للملك العام الجماعي لفائدة متعهدي الشبكة العامة للمواصلات لإقامة المحطات الراديوكهربائية (أبراج وهوائيات الاتصالات) والتجهيزات المرتبطة بها"
                  },
                  {
                    "line": 11,
                    "text": "132 | قرار تغيير مكان الاحتلال المؤقت للملك العام الجماعي لإقامة المحطات الراديوكهربائية (أبراج وهوائيات الاتصالات) والتجهيزات المرتبطة بها"
                  },
                  {
                    "line": 12,
                    "text": "133 | قرار إلغاء جزئي أو كلي للاحتلال المؤقت للملك العام الجماعي لإقامة المحطات الراديوكهربائية (أبراج وهوائيات الاتصالات) والتجهيزات المرتبطة بها"
                  },
                  {
                    "line": 13,
                    "text": "134 | قرار الترخيص بالاحتلال المؤقت للملك العام الجماعي لأغراض البناء"
                  },
                  {
                    "line": 14,
                    "text": "135 | قرار تمديد الترخيص (بالنسبة لجميع أنواع الرخص)"
                  },
                  {
                    "line": 15,
                    "text": "136 | قرار إلغاء الترخيص بالاحتلال المؤقت للملك العام الجماعي بناء على طلب المستفيد (بالنسبة لجميع أنواع الرخص)."
                  },
                  {
                    "line": 16,
                    "text": "التعمير"
                  },
                  {
                    "line": 17,
                    "text": "137 | رخصة البناء"
                  },
                  {
                    "line": 18,
                    "text": "138 | الإذن بإحداث تجزئة عقارية"
                  },
                  {
                    "line": 19,
                    "text": "139 | الإذن بإحداث مجموعة سكنية"
                  },
                  {
                    "line": 20,
                    "text": "140 | الإذن بالتقسيم"
                  },
                  {
                    "line": 21,
                    "text": "141 | رخصة تسوية البنايات غير القانونية"
                  },
                  {
                    "line": 22,
                    "text": "142 | رخصة الهدم"
                  },
                  {
                    "line": 23,
                    "text": "143 | رخصة الإصلاح"
                  },
                  {
                    "line": 24,
                    "text": "144 | رخصة السكن وشهادة المطابقة"
                  },
                  {
                    "line": 25,
                    "text": "145 | محضر التسلم المؤقت لأشغال التجزئة - شهادة التسلم النهائي"
                  },
                  {
                    "line": 26,
                    "text": "النقل"
                  },
                  {
                    "line": 27,
                    "text": "146 | سحب مركبة من المحجز"
                  },
                  {
                    "line": 28,
                    "text": "6"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "PDF page 11 bears printed annex page number 6. Merged category cells are transcribed once before their associated rows. Source repetition «بالاحتلال المؤقت ... مؤقتا» in row129 is retained."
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
    "input_tokens": 30074,
    "output_tokens": 92,
    "total_tokens": 30166,
    "provider_total_tokens": 30166,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27955,
    "cache_write_input_tokens": 2118
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6084282140000141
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "max_lines": 120,
              "page": 12
            },
            "name": "read_document",
            "toolUseId": "tooluse_vPGEz9w9xpEh7p0F2z44qY",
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
        "inputTokens": 2118,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27955,
    "cacheReadInputTokens": 27955,
    "cacheWriteInputTokenCount": 2118,
    "cacheWriteInputTokens": 2118,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 30166
  },
  "metrics": {
    "latencyMs": 1160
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 12
          },
          "name": "read_document",
          "toolUseId": "tooluse_vPGEz9w9xpEh7p0F2z44qY",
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
          "toolUseId": "tooluse_vPGEz9w9xpEh7p0F2z44qY",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
                  ]
                },
                "page": 12,
                "total_lines": 24,
                "start_line": 1,
                "end_line": 24,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الملحق رقم 2 : لائحة الشواهد الإدارية التي تم حذفها"
                  },
                  {
                    "line": 2,
                    "text": "شواهد إدارية | Attestations Administratives"
                  },
                  {
                    "line": 3,
                    "text": "شهادة العزوبة | Attestation de célibat;"
                  },
                  {
                    "line": 4,
                    "text": "شهادة الزواج | Attestation de mariage;"
                  },
                  {
                    "line": 5,
                    "text": "شهادة الحياة الفردية | Certificat d’individualité de vie"
                  },
                  {
                    "line": 6,
                    "text": "شهادة الحياة الجماعية | Certificat de vie collective;"
                  },
                  {
                    "line": 7,
                    "text": "شهادة التحمل العائلي | Certificat de prise en charge familiale"
                  },
                  {
                    "line": 8,
                    "text": "شهادة تأكيد الزواج | Attestation de confirmation de mariage"
                  },
                  {
                    "line": 9,
                    "text": "شهادة القرابة العائلية | Attestation de parenté familiale"
                  },
                  {
                    "line": 10,
                    "text": "شهادة الزواج الوحيد | Attestation de monogamie"
                  },
                  {
                    "line": 11,
                    "text": "شهادة تعدد الزوجات | Attestation de bigamie"
                  },
                  {
                    "line": 12,
                    "text": "شهادة المطابقة لإثبات الهوية الموحدة | Attestation de concordance délivrée pour les non MRE."
                  },
                  {
                    "line": 13,
                    "text": "شهادة تعدد الزوجات | Attestation de polygamie;"
                  },
                  {
                    "line": 14,
                    "text": "شهادة عدم الطلاق | Attestation de non divorce;"
                  },
                  {
                    "line": 15,
                    "text": "شهادة استمرارية الحياة الزوجية | Attestation de continuité de vie conjugale;"
                  },
                  {
                    "line": 16,
                    "text": "شهادة الترمل | Attestation de veuvage;"
                  },
                  {
                    "line": 17,
                    "text": "شهادة العرف | Certificat de coutume;"
                  },
                  {
                    "line": 18,
                    "text": "شهادة اختيار الاسم العائلي | Attestation du choix du nom de famille;"
                  },
                  {
                    "line": 19,
                    "text": "شهادة اختيار الأسماء الشخصية لأبوي الأطفال المتخلى عنهم أو الأطفال مجهولي الأب | Attestation du choix des prénoms des parents pour les enfants abandonnés ou de parents inconnus;"
                  },
                  {
                    "line": 20,
                    "text": "شهادة اختيار الاسم الشخصي لأب الطفل مجهول الأب | Attestation du choix du prénom du père pour les enfants de père inconnu;"
                  },
                  {
                    "line": 21,
                    "text": "شهادة إثبات الخطأ المادي أو الجوهري | Attestation d’erreur matérielle ou substantielle;"
                  },
                  {
                    "line": 22,
                    "text": "شهادة الإراثة | Attestation d’hérédité;"
                  },
                  {
                    "line": 23,
                    "text": "شهادة الزوجة الوحيدة | Attestation de l’épouse unique;"
                  },
                  {
                    "line": 24,
                    "text": "شهادة مطابقة الهوية للمتوفى | Attestation de concordance de nom pour le défunt;"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "The table's Arabic and French columns are retained row by row without translating or reconciling their wording. A blue handwritten initial/flourish beside the heading has no reliably readable lexical text; it is not guessed. No printed page numeral is visible."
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
    "input_tokens": 31587,
    "output_tokens": 92,
    "total_tokens": 31679,
    "provider_total_tokens": 31679,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 30073,
    "cache_write_input_tokens": 1513
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4665835429987055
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "max_lines": 120,
              "page": 13
            },
            "name": "read_document",
            "toolUseId": "tooluse_4fQI9HPexS83xh0Lx3TN5c",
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
        "inputTokens": 1513,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 30073,
    "cacheReadInputTokens": 30073,
    "cacheWriteInputTokenCount": 1513,
    "cacheWriteInputTokens": 1513,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 31679
  },
  "metrics": {
    "latencyMs": 1086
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 13
          },
          "name": "read_document",
          "toolUseId": "tooluse_4fQI9HPexS83xh0Lx3TN5c",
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
          "toolUseId": "tooluse_4fQI9HPexS83xh0Lx3TN5c",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
                  ]
                },
                "page": 13,
                "total_lines": 24,
                "start_line": 1,
                "end_line": 24,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الملحق رقم 3 : لائحة المنصات والخدمات الرقمية المتاحة"
                  },
                  {
                    "line": 2,
                    "text": "المنصة | الخدمات المتاحة | مستوى التعميم | مؤشرات التتبع و القيادة"
                  },
                  {
                    "line": 3,
                    "text": "العلاقة مع المواطن و المقاولة"
                  },
                  {
                    "line": 4,
                    "text": "مكتب الضبط الرقمي BOD | وضع الطلبات والوثائق رقميا وتتبعها | • أكثر من 300 جماعة ترابية؛ • التعميم على جميع الجماعات قبل نهاية سنة 2021 |"
                  },
                  {
                    "line": 5,
                    "text": "شكاية Chikaya.ma | وضع الشكايات والملاحظات و المقترحات و تتبعها | جميع الجماعات الترابية | متوفرة بـ Chikaya TDB"
                  },
                  {
                    "line": 6,
                    "text": "شفافية Chafafiya.ma | تقديم وتتبع طلبات الحصول على المعلومات | في طور التعميم (قبل نهاية سنة 2021) | متوفرة بـ Chafafya TDB"
                  },
                  {
                    "line": 7,
                    "text": "الحالة المدنية"
                  },
                  {
                    "line": 8,
                    "text": "نظام تدبير الحالة المدنية Alhalaalmadania.ma | نظام معلوماتي لتدبير الحالة المدنية. | • أكثر من 200 جماعة في جهتين؛ • التعميم على جميع الجماعات قبل نهاية سنة 2022 | متوفرة بـ SGEC"
                  },
                  {
                    "line": 9,
                    "text": "TDB"
                  },
                  {
                    "line": 10,
                    "text": "وثيقة Watiqa.ma | تقديم طلبات وثائق الأحوال المدنية (التسليم بالبريد). | التعميم على جميع الجماعات قبل نهاية يونيو 2021 | متوفرة بـ Watiqa TDB"
                  },
                  {
                    "line": 11,
                    "text": "الرخص"
                  },
                  {
                    "line": 12,
                    "text": "رخص التعمير Rokhas.ma | الشباك الرقمي لرخص التعمير | أكثر من 1100 جماعة | متوفرة بـ Rokhas Index"
                  },
                  {
                    "line": 13,
                    "text": "الرخص الاقتصادية Rokhas.ma | الشباك الرقمي للرخص الاقتصادية | أكثر من 300 جماعة | متوفرة بـ Rokhas Index"
                  },
                  {
                    "line": 14,
                    "text": "تدبير أعمال المجالس"
                  },
                  {
                    "line": 15,
                    "text": "مجالس Majaliss.ma | رقمنة أعمال مجالس الجماعات الترابية (جدول الأعمال، الدعوات، المقررات، تدبير العرائض) | • أربع جماعات ترابية في طور التجريب؛ • التعميم: ✓ قبل نهاية سنة 2021:"
                  },
                  {
                    "line": 16,
                    "text": "مجالس الجهات و العمالات و الأقاليم؛ ✓ قبل نهاية يونيو 2022: مجالس الجماعات | متوفرة بـ Majaliss TDB"
                  },
                  {
                    "line": 17,
                    "text": "التدبير المالي (منصات الخزينة العامة للمملكة)"
                  },
                  {
                    "line": 18,
                    "text": "التدبير المندمج للنفقات GID (التدبير الخاص بالآمر بالصرف) | • تحضير وبرمجة الميزانية؛ • تدبير الترخيصات في البرامج؛ • تتبع المشاريع و البرامج: Connecteur GID | جميع الجماعات"
                  },
                  {
                    "line": 19,
                    "text": "الترابية | متوفرة بـ GID reporting"
                  },
                  {
                    "line": 20,
                    "text": "التدبير المندمج للموارد GIR | • شساعة المداخيل؛ • إيصالات الأداء؛ • الأوامر بالتحصيل؛ أسواق الجملة و المجازر | • جميع الجماعات الترابية؛ • أسواق الجملة: 45 سوق من أصل 174؛ •"
                  },
                  {
                    "line": 21,
                    "text": "المجازر: 20 مجزرة من أصل 28 | متوفرة بـ GIR reporting"
                  },
                  {
                    "line": 22,
                    "text": "أجور / إندماج @ujour /Indim@j | تدبير الموارد البشرية: الأجور، المسار المهني للموظفين | • أكثر من 800 جماعة ترابية؛ • التعميم على جميع الجماعات قبل نهاية سنة 2021 |"
                  },
                  {
                    "line": 23,
                    "text": "نظم المعلومات الجغرافية"
                  },
                  {
                    "line": 24,
                    "text": "نظام المعلومات الجغرافية SIG - PRDTS | برمجة و تحديد الأولويات لمشاريع برنامج تقليص الفوارق المجالية والاجتماعية بالوسط القروي | جميع الجماعات الترابية |"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "Merged category cells are transcribed as separate headings; each following line preserves the four printed column associations. Empty final cells remain empty after the last separator rather than being inferred. Source spellings Chafafiya.ma and Chafafya TDB differ and are retained. A blue handwritten flourish by the title has no reliably readable lexical text. No printed page numeral is visible."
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
    "input_tokens": 33802,
    "output_tokens": 92,
    "total_tokens": 33894,
    "provider_total_tokens": 33894,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 31586,
    "cache_write_input_tokens": 2215
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8157000220016926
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
              "document_id": "MA-SRC-CIRCULAR-D2794",
              "max_lines": 120,
              "page": 14
            },
            "name": "read_document",
            "toolUseId": "tooluse_FiMAdasuKaO5ggFf6D9wxq",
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
        "inputTokens": 2215,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 31586,
    "cacheReadInputTokens": 31586,
    "cacheWriteInputTokenCount": 2215,
    "cacheWriteInputTokens": 2215,
    "inputTokens": 1,
    "outputTokens": 92,
    "serverToolUsage": {},
    "totalTokens": 33894
  },
  "metrics": {
    "latencyMs": 1274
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
            "document_id": "MA-SRC-CIRCULAR-D2794",
            "max_lines": 120,
            "page": 14
          },
          "name": "read_document",
          "toolUseId": "tooluse_FiMAdasuKaO5ggFf6D9wxq",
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
          "toolUseId": "tooluse_FiMAdasuKaO5ggFf6D9wxq",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "MA-SRC-CIRCULAR-D2794",
                  "title": "دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها",
                  "url": "https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-10-25T21:51:38.680179+00:00",
                  "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                  "publication_date": "2021-04-21",
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 14,
                  "page_line_counts": [
                    27,
                    27,
                    28,
                    27,
                    19,
                    24,
                    34,
                    27,
                    31,
                    23,
                    28,
                    24,
                    24,
                    33
                  ]
                },
                "page": 14,
                "total_lines": 33,
                "start_line": 1,
                "end_line": 33,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "الملحق رقم 4 : نموذج وصل إيداع طلبات الحصول على القرارات الإدارية"
                  },
                  {
                    "line": 2,
                    "text": "المملكة المغربية"
                  },
                  {
                    "line": 3,
                    "text": "وزارة الداخلية"
                  },
                  {
                    "line": 4,
                    "text": "ولاية جهة"
                  },
                  {
                    "line": 5,
                    "text": "عمالة أو إقليم.........."
                  },
                  {
                    "line": 6,
                    "text": "الجماعة الترابية.........."
                  },
                  {
                    "line": 7,
                    "text": "وصل إيداع**"
                  },
                  {
                    "line": 8,
                    "text": "رمز تعريف وتوثيق وصل الإيداع :"
                  },
                  {
                    "line": 9,
                    "text": "إن (اسم الجماعة الترابية المعنية) ........................................................، قد توصلت بملف طلب الحصول على (**اسم القرار الإداري)"
                  },
                  {
                    "line": 10,
                    "text": "............................................، رمز القرار الإداري ............................ المودع من طرف (الاسم الشخصي والعائلي للمرتفق/ اسم المقاولة أو المؤسسة)"
                  },
                  {
                    "line": 11,
                    "text": "..................................، رقم التعريف¹ ............................ بتاريخ ........................................................................،"
                  },
                  {
                    "line": 12,
                    "text": "وقد تم تسجيل الملف تحت رقم ........................................"
                  },
                  {
                    "line": 13,
                    "text": "**لائحة الوثائق والمستندات | وثيقة أو مستند مودع | ***وثيقة أو مستند غير مودع، يمكن الحصول عليه لدى الإدارات الأخرى بترخيص من المرتفق | وثيقة أو مستند غير مودع يتعين على المرتفق"
                  },
                  {
                    "line": 14,
                    "text": "الإدلاء به لاستكمال ملفه داخل أجل لا يتعدى 30 يوم"
                  },
                  {
                    "line": 15,
                    "text": "الوثيقة أو المستند 1 | X | |"
                  },
                  {
                    "line": 16,
                    "text": "الوثيقة أو المستند 2 | | X |"
                  },
                  {
                    "line": 17,
                    "text": "............................ | | | X"
                  },
                  {
                    "line": 18,
                    "text": "□ ملف مودع | □ ملف في طور الإيداع"
                  },
                  {
                    "line": 19,
                    "text": "أجل رد الإدارة² ..........................................، تاريخ تسليم القرار الإداري² ................................................................................"
                  },
                  {
                    "line": 20,
                    "text": "الإدارة المكلفة بتسليم القرار الإداري . جماعة أو مجلس مقاطعة....العنوان ................................................................................"
                  },
                  {
                    "line": 21,
                    "text": "- القرار الإداري مشمول بمبدأ سكوت الإدارة بمثابة موافقة:"
                  },
                  {
                    "line": 22,
                    "text": "□ نعم | □ لا"
                  },
                  {
                    "line": 23,
                    "text": "- الإدارة المكلفة بتسليم القرار الإداري أو إشهاد بالسكوت في حالة اعتبار سكوت الإدارة بمثابة موافقة³ : رئيس مجلس الجماعة الترابية أو المجموعة أو هيأة الجماعة الترابية"
                  },
                  {
                    "line": 24,
                    "text": "- تحديد السلطة الحكومية أو المسؤول الإداري التي أو الذي يمكن اللجوء إليها أو إليه في حالة الامتناع عن تسليم القرار الإداري أو الإشهاد بالسكوت³ :....................والي الجهة أو"
                  },
                  {
                    "line": 25,
                    "text": "عامل العمالة أو الإقليم........................................................................"
                  },
                  {
                    "line": 26,
                    "text": "- تحديد السلطة الحكومية أو المسؤول الإداري التي أو الذي يمكن اللجوء إليها أو إليه في حالة سكوت الإدارة بعد انقضاء الآجال المحددة⁴ أو في حالة ردها السلبي:....................رئيس"
                  },
                  {
                    "line": 27,
                    "text": "مجلس الجماعة الترابية أو المجموعة أو هيأة الجماعة الترابية"
                  },
                  {
                    "line": 28,
                    "text": "** يجب التقيد بالمعلومات الخاصة بالقرار كما تم نشرها ببوابة \"إدارتي\"، من حيث الرمز والآجال والوثائق المطلوبة..."
                  },
                  {
                    "line": 29,
                    "text": "*** يشرع في ملء هذه الخانة بعد صدور النص التنظيمي المشار إليه في المادة 23 من القانون رقم 55.19"
                  },
                  {
                    "line": 30,
                    "text": "1 حسب الحالات: رقم بطاقة التعريف الوطني، جواز السفر أو بطاقة الإقامة أو الرمز التعريفي الموحد للمقاولة، ........"
                  },
                  {
                    "line": 31,
                    "text": "2 بعد استكمال إيداع الملف"
                  },
                  {
                    "line": 32,
                    "text": "3 تعبأ الخانة بالنسبة للقرارات الإدارية التي يعتبر فيها سكوت الإدارة بمثابة موافقة"
                  },
                  {
                    "line": 33,
                    "text": "4 بالنسبة للقرارات الإدارية التي لا يعتبر فيها سكوت الإدارة بمثابة موافقة"
                  }
                ],
                "extraction_method": "complete_retained_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire 14-page historical circular and all annexes. Reuses Task 8 visual transcription; no new independent source review. Circular date is not a claim that every provision was then operational or remains current.",
                  "Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.",
                  "The unfilled official template is transcribed as printed, including its illustrative X marks; these are template content, not an actual applicant or completed filing. Blank dotted fields are represented by dots without attempting to preserve the exact count. Empty table cells are retained between separators, unchecked boxes as □, and printed superscript references as ¹/²/³/⁴. Red/black/blue styling is not encoded. A blue handwritten initial/flourish beside the annex heading has no reliably readable lexical text. The national coat-of-arms graphic is retained in the original image; no confidently legible words within that tiny raster emblem are inferred. No printed page numeral is visible."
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
    "input_tokens": 36118,
    "output_tokens": 96,
    "total_tokens": 36214,
    "provider_total_tokens": 36214,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 33801,
    "cache_write_input_tokens": 2316
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.278952681001101
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز، اقرأت الدورية كاملة. الآن لديّ كل ما يلزم لإنتاج الملفات الثلاثة. لنحفظها دفعةً واحدة."
        },
        {
          "toolUse": {
            "input": {},
            "name": "read_workspace",
            "toolUseId": "tooluse_w1DhtasYRbRMSu7zUwykRv",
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
        "inputTokens": 2316,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 33801,
    "cacheReadInputTokens": 33801,
    "cacheWriteInputTokenCount": 2316,
    "cacheWriteInputTokens": 2316,
    "inputTokens": 1,
    "outputTokens": 96,
    "serverToolUsage": {},
    "totalTokens": 36214
  },
  "metrics": {
    "latencyMs": 1753
  }
}
```

### Model text, verbatim

ممتاز، اقرأت الدورية كاملة. الآن لديّ كل ما يلزم لإنتاج الملفات الثلاثة. لنحفظها دفعةً واحدة.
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
        "text": "ممتاز، اقرأت الدورية كاملة. الآن لديّ كل ما يلزم لإنتاج الملفات الثلاثة. لنحفظها دفعةً واحدة."
      },
      {
        "toolUse": {
          "input": {},
          "name": "read_workspace",
          "toolUseId": "tooluse_w1DhtasYRbRMSu7zUwykRv",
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
          "toolUseId": "tooluse_w1DhtasYRbRMSu7zUwykRv",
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
  "number": 13,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 36251,
    "output_tokens": 5955,
    "total_tokens": 42206,
    "provider_total_tokens": 42206,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36117,
    "cache_write_input_tokens": 133
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 53.58884057400428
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
              "request_id": "d2794-digitise-receipt-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "receipt_draft.json",
                  "content": "{\n  \"_meta\": {\n    \"source_circular\": \"D-2794\",\n    \"source_date\": \"2021-04-21\",\n    \"annex\": \"الملحق رقم 4\",\n    \"annex_title\": \"نموذج وصل إيداع طلبات الحصول على القرارات الإدارية\",\n    \"source_document_id\": \"MA-SRC-CIRCULAR-D2794\",\n    \"source_page\": 14,\n    \"source_lines\": \"1-33\",\n    \"digitisation_note\": \"مخطط تحضيري تاريخي قابل للتدقيق. جميع الحقول قيمتها null تعبيراً عن النموذج الفارغ كما طُبع. لا يوجد طالب أو ملف أو قرار إداري محدد.\",\n    \"issued\": false\n  },\n  \"header\": {\n    \"kingdom\": null,\n    \"ministry\": null,\n    \"region_governorate\": null,\n    \"prefecture_province\": null,\n    \"territorial_collectivity\": null,\n    \"form_title\": null,\n    \"receipt_identification_code\": null\n  },\n  \"document_rows\": [],\n  \"administrative\": {\n    \"collectivity_name\": null,\n    \"decision_name\": null,\n    \"decision_code\": null,\n    \"applicant_full_name\": null,\n    \"applicant_id_number\": null,\n    \"applicant_id_type\": null,\n    \"deposit_date\": null,\n    \"file_registration_number\": null,\n    \"file_status\": {\n      \"deposited_complete\": null,\n      \"deposit_in_progress\": null\n    },\n    \"administration_response_deadline\": null,\n    \"decision_delivery_date\": null,\n    \"delivering_authority\": {\n      \"collectivity_or_district_council\": null,\n      \"address\": null\n    },\n    \"silence_means_approval\": null,\n    \"silence_approval_delivering_authority\": null,\n    \"recourse_authority_if_refusal_or_silence_with_approval\": null,\n    \"recourse_authority_if_silence_without_approval_or_negative_reply\": null\n  },\n  \"issued\": false\n}\n"
                },
                {
                  "name": "printed_examples.csv",
                  "content": "row,document_label,deposited,external_with_permission,missing_from_applicant\n1,الوثيقة أو المستند 1,X,,\n2,الوثيقة أو المستند 2,,X,\n3,...........................,,,X\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة نموذج الملحق رقم 4 — دورية D-2794 (21 أبريل 2021)\n\n> **تحذير:** هذه الوثيقة تصف نموذجاً تاريخياً كما ورد في الدورية المؤرخة 21 أبريل 2021. لا تؤكد هذه المراجعة أن كل حكم ما زال سارياً، ولا تستبدل الرجوع إلى النصوص الرسمية المحدَّثة.\n\n---\n\n## 1. السياق التشريعي\n\nيستند النموذج إلى القانون رقم 55.19 المتعلق بتبسيط المساطر والإجراءات الإدارية، الصادر بالظهير الشريف رقم 1.20.06 بتاريخ 19 مارس 2020. ألزم هذا القانون الإدارات بتسليم وصل إيداع عند تقديم طلبات القرارات الإدارية التي لا تُسلَّم على الفور، ويُعتدّ بتاريخ الوصل لاحتساب الآجال.\n**المصدر:** [MA-SRC-CIRCULAR-D2794#p2:1-2]\n\n---\n\n## 2. حقول رأس الوصل (`header`)\n\n| الحقل | الوصف | ملاحظات |\n|---|---|---|\n| `kingdom` | «المملكة المغربية» | مطبوع في الأعلى مع شعار الدولة |\n| `ministry` | «وزارة الداخلية» | [MA-SRC-CIRCULAR-D2794#p14:2-3] |\n| `region_governorate` | «ولاية جهة» | حقل نصي مفتوح |\n| `prefecture_province` | «عمالة أو إقليم..........» | حقل نصي مفتوح |\n| `territorial_collectivity` | «الجماعة الترابية..........» | حقل نصي مفتوح |\n| `form_title` | «وصل إيداع**» | العلامتان ** تُحيلان إلى ملاحظة أسفل النموذج |\n| `receipt_identification_code` | «رمز تعريف وتوثيق وصل الإيداع :» | يُملأ من نظام البوابة الوطنية |\n\n**المصدر:** [MA-SRC-CIRCULAR-D2794#p14:2-8]\n\n---\n\n## 3. معاني الحقول الإدارية (`administrative`)\n\n### 3.1 بيانات الطلب والمرتفق\n\n| الحقل | الوصف |\n|---|---|\n| `collectivity_name` | اسم الجماعة الترابية المتلقية للملف |\n| `decision_name` | اسم القرار الإداري المطلوب (** يُتقيَّد بما نُشر ببوابة إدارتي) |\n| `decision_code` | الرمز التعريفي للقرار كما نُشر بالبوابة |\n| `applicant_full_name` | الاسم الشخصي والعائلي للمرتفق أو اسم المقاولة/المؤسسة |\n| `applicant_id_number` | رقم التعريف¹ (بطاقة وطنية، جواز سفر، بطاقة إقامة، أو الرمز التعريفي الموحد للمقاولة) |\n| `deposit_date` | تاريخ إيداع الملف |\n| `file_registration_number` | رقم تسجيل الملف لدى الجماعة |\n\n**المصدر:** [MA-SRC-CIRCULAR-D2794#p14:9-12]\n\n### 3.2 جدول الوثائق\n\nيُعبَّر عن حالة كل وثيقة عبر ثلاثة أعمدة مطبوعة [MA-SRC-CIRCULAR-D2794#p14:13-17]:\n\n| العمود | المعنى |\n|---|---|\n| **وثيقة أو مستند مودع** (`deposited`) | وُضعت الوثيقة في الملف فعلاً. تُعلَّم بـ X. |\n| **وثيقة أو مستند غير مودع، يمكن الحصول عليه لدى الإدارات الأخرى بترخيص من المرتفق*** (`external_with_permission`) | الوثيقة غير موجودة في الملف، لكن الإدارة قادرة على استردادها من جهة أخرى بموافقة المرتفق. تُعلَّم بـ X. **تُملأ هذه الخانة بعد صدور النص التنظيمي المشار إليه في المادة 23 من القانون رقم 55.19*** [MA-SRC-CIRCULAR-D2794#p14:29] |\n| **وثيقة أو مستند غير مودع يتعين على المرتفق الإدلاء به لاستكمال ملفه داخل أجل لا يتعدى 30 يوم** (`missing_from_applicant`) | الوثيقة ناقصة ويتحمل المرتفق مسؤولية استكمالها في أجل أقصاه 30 يوماً. تُعلَّم بـ X. |\n\n> **الأمثلة المطبوعة** في النموذج ليست وثائق حقيقية؛ هي صفوف توضيحية لإرشاد المحررين. انظر `printed_examples.csv`.\n\n### 3.3 حالة الملف\n\n| القيمة | المعنى |\n|---|---|\n| `deposited_complete = true` | ✅ ملف مودع: اكتمل الملف عند إيداعه |\n| `deposit_in_progress = true` | 🕐 ملف في طور الإيداع: الملف منقوص ولا يزال قيد الاستكمال |\n\n**المصدر:** [MA-SRC-CIRCULAR-D2794#p14:18]\n\n### 3.4 الآجال\n\n- **`administration_response_deadline`** (أجل رد الإدارة²): يُحسب بعد استكمال إيداع الملف [MA-SRC-CIRCULAR-D2794#p14:19] وفق الآجال التالية المنصوص عليها في القانون 55.19:\n  - **30 يوماً** للقرارات الإدارية المتعلقة بإنجاز مشاريع الاستثمار.\n  - **60 يوماً** لسائر القرارات الإدارية.\n  - إمكانية التمديد مرة واحدة فقط في حالة الخبرة التقنية أو البحث العمومي.\n\n  **المصدر:** [MA-SRC-CIRCULAR-D2794#p1:22-23]\n\n- **`decision_delivery_date`**: التاريخ المتوقع لتسليم القرار، يُستخرج من أجل الرد.\n\n---\n\n## 4. الجهات المختصة\n\n### 4.1 جهة التسليم العادية\n**رئيس مجلس الجماعة الترابية أو المجموعة أو هيأة الجماعة الترابية** هو الجهة المكلفة بتسليم القرار الإداري [MA-SRC-CIRCULAR-D2794#p14:23].\n\n### 4.2 جهة اللجوء عند سكوت الإدارة بمثابة موافقة\nإذا انقضت الآجال دون تسليم القرار وكان القرار مشمولاً بمبدأ «سكوت الإدارة بمثابة موافقة»:\n1. يتقدم المرتفق **لرئيس مجلس الجماعة الترابية** أولاً داخل **7 أيام** [MA-SRC-CIRCULAR-D2794#p2:4-6].\n2. عند الامتناع، يلجأ إلى **والي الجهة أو عامل العمالة أو الإقليم** حسب الحالة لطلب الإشهاد بالسكوت، في أجل **10 أيام** من تاريخ التوصل بالطلب [MA-SRC-CIRCULAR-D2794#p2:7-9].\n\n**ملاحظة هامة:** تُعبّأ خانة «سكوت الإدارة بمثابة موافقة» ([MA-SRC-CIRCULAR-D2794#p14:21-22]) فقط للقرارات التي يحددها نص تنظيمي يُصدر لاحقاً وفق المادة 19 من القانون 55.19 [MA-SRC-CIRCULAR-D2794#p14:32]. في تاريخ الدورية، لم يصدر هذا النص بعد [MA-SRC-CIRCULAR-D2794#p2:3].\n\n### 4.3 جهة اللجوء عند سكوت الإدارة أو الرد السلبي (دون موافقة ضمنية)\nللقرارات التي **لا** يعتبر فيها سكوت الإدارة بمثابة موافقة:\n1. يتقدم المرتفق **بطعن لرئيس الجماعة الترابية أو المجموعة أو الهيئة** داخل **30 يوماً** من انقضاء الآجال أو من الرد السلبي [MA-SRC-CIRCULAR-D2794#p2:10-11].\n2. إذا لم يرد خلال **15 يوماً**، يُحيل المرتفق الأمر إلى **والي الجهة أو عامل العمالة أو الإقليم** [MA-SRC-CIRCULAR-D2794#p2:12-13].\n\n**المصدر للحقلين في النموذج:** [MA-SRC-CIRCULAR-D2794#p14:24-27]\n\n---\n\n## 5. الحواشي المطبوعة في النموذج\n\n| الرمز | النص الكامل | المعنى العملي |\n|---|---|---|\n| `**` (مزدوجة عند العنوان وعند الجدول) | «يجب التقيد بالمعلومات الخاصة بالقرار كما تم نشرها ببوابة \"إدارتي\"، من حيث الرمز والآجال والوثائق المطلوبة...» [MA-SRC-CIRCULAR-D2794#p14:28] | اسم القرار وشروطه يُستقيان حصراً من بوابة idarati.ma |\n| `***` (ثلاثية في رأس عمود خارجية) | «يشرع في ملء هذه الخانة بعد صدور النص التنظيمي المشار إليه في المادة 23 من القانون رقم 55.19» [MA-SRC-CIRCULAR-D2794#p14:29] | عمود الاسترداد الإداري معلَّق على نص تنظيمي لاحق |\n| `¹` | «حسب الحالات: رقم بطاقة التعريف الوطني، جواز السفر أو بطاقة الإقامة أو الرمز التعريفي الموحد للمقاولة، ........» [MA-SRC-CIRCULAR-D2794#p14:30] | يُحدَّد نوع المعرِّف بحسب صفة المرتفق |\n| `²` | «بعد استكمال إيداع الملف» [MA-SRC-CIRCULAR-D2794#p14:31] | الأجل لا يبدأ إلا من تاريخ اكتمال الإيداع، لا من التقديم الأول |\n| `³` | «تعبأ الخانة بالنسبة للقرارات الإدارية التي يعتبر فيها سكوت الإدارة بمثابة موافقة» [MA-SRC-CIRCULAR-D2794#p14:32] | شرط وقائي: لا يُملأ الحقل إلا إن كان القرار مصنفاً رسمياً في هذه الفئة |\n| `⁴` | «بالنسبة للقرارات الإدارية التي لا يعتبر فيها سكوت الإدارة بمثابة موافقة» [MA-SRC-CIRCULAR-D2794#p14:33] | تُملأ جهة الطعن العادي فقط لهذه الفئة من القرارات |\n\n---\n\n## 6. تبعيات استكمال الملف (قواعد التعبئة)\n\n1. **جميع بيانات الرأس إلزامية** قبل تسجيل الملف (اسم الجماعة، المرتفق، رمز القرار، التاريخ).\n2. **جدول الوثائق**: لكل وثيقة مدرجة في بوابة إدارتي يُعلَّم عمود واحد بـ X، لا أكثر.\n   - عمود `external_with_permission` يظل فارغاً حتى صدور النص التنظيمي المحدد في المادة 23 [MA-SRC-CIRCULAR-D2794#p14:29].\n3. **حالة الملف**: الخانتان متنافيتان؛ لا يُوضع علامة في الاثنتين معاً.\n4. **أجل رد الإدارة** يُحسب من تاريخ اكتمال الإيداع (بعد توصل الجماعة بجميع الوثائق المطلوبة في حقل `missing_from_applicant`).\n5. **خانة سكوت الإدارة بمثابة موافقة** تستلزم التحقق مسبقاً من أن القرار مدرج في اللائحة التي يحددها النص التنظيمي المشار إليه في المادة 19.\n6. **جهات اللجوء**: الحقلان المتعلقان بالسلطة البديلة لا يتماثلان؛ أحدهما لحالة الموافقة الضمنية (رئيس الجماعة ثم الوالي/العامل) والآخر للطعن العادي (رئيس الجماعة ثم الوالي/العامل وفق مسار مختلف).\n\n---\n\n## 7. قنوات التواصل المذكورة في الدورية\n\n| الجهة | التواصل |\n|---|---|\n| المديرية العامة للجماعات الترابية | ddctd_dgct@interieur.gov.ma [MA-SRC-CIRCULAR-D2794#p1:25] |\n| الموقع الرسمي | collectivites-territoriales.gov.ma [MA-SRC-CIRCULAR-D2794#p1:26] |\n| ملاحظات على القرارات المنشورة | CT.procedures@interieur.gov.ma [MA-SRC-CIRCULAR-D2794#p5:5] |\n| البوابة الوطنية للمساطر | idarati.ma [MA-SRC-CIRCULAR-D2794#p2:23] |\n\n---\n\n## 8. تحفظات التدقيق\n\n- الاستخراج النصي للدورية يستند إلى نسخة محفوظة بتاريخ 2026-10-25؛ المراجعة البشرية المستقلة معلقة (`human_review_pending: true`).\n- الرقم D-2794 مكتوب بخط اليد في المصدر الأصلي.\n- التاريخ «19 مارس 2020» ورد في متن الدورية كما هو دون تصحيح.\n- لم يُصدر النص التنظيمي الخاص بقائمة القرارات الخاضعة لمبدأ السكوت (المادة 19) حتى تاريخ الدورية؛ وضعه الحالي يستلزم التحقق من الجريدة الرسمية اللاحقة.\n- أمثلة جدول الوثائق المطبوعة في النموذج هي صفوف توضيحية لا بيانات حقيقية.\n"
                }
              ],
              "copies": [
                {
                  "name": "circular.pdf",
                  "document_id": "MA-SRC-CIRCULAR-D2794"
                }
              ],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_aeGFC4wPEG02tscMZIgsJV",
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
        "inputTokens": 133,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36117,
    "cacheReadInputTokens": 36117,
    "cacheWriteInputTokenCount": 133,
    "cacheWriteInputTokens": 133,
    "inputTokens": 1,
    "outputTokens": 5955,
    "serverToolUsage": {},
    "totalTokens": 42206
  },
  "metrics": {
    "latencyMs": 53203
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
            "request_id": "d2794-digitise-receipt-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "receipt_draft.json",
                "content": "{\n  \"_meta\": {\n    \"source_circular\": \"D-2794\",\n    \"source_date\": \"2021-04-21\",\n    \"annex\": \"الملحق رقم 4\",\n    \"annex_title\": \"نموذج وصل إيداع طلبات الحصول على القرارات الإدارية\",\n    \"source_document_id\": \"MA-SRC-CIRCULAR-D2794\",\n    \"source_page\": 14,\n    \"source_lines\": \"1-33\",\n    \"digitisation_note\": \"مخطط تحضيري تاريخي قابل للتدقيق. جميع الحقول قيمتها null تعبيراً عن النموذج الفارغ كما طُبع. لا يوجد طالب أو ملف أو قرار إداري محدد.\",\n    \"issued\": false\n  },\n  \"header\": {\n    \"kingdom\": null,\n    \"ministry\": null,\n    \"region_governorate\": null,\n    \"prefecture_province\": null,\n    \"territorial_collectivity\": null,\n    \"form_title\": null,\n    \"receipt_identification_code\": null\n  },\n  \"document_rows\": [],\n  \"administrative\": {\n    \"collectivity_name\": null,\n    \"decision_name\": null,\n    \"decision_code\": null,\n    \"applicant_full_name\": null,\n    \"applicant_id_number\": null,\n    \"applicant_id_type\": null,\n    \"deposit_date\": null,\n    \"file_registration_number\": null,\n    \"file_status\": {\n      \"deposited_complete\": null,\n      \"deposit_in_progress\": null\n    },\n    \"administration_response_deadline\": null,\n    \"decision_delivery_date\": null,\n    \"delivering_authority\": {\n      \"collectivity_or_district_council\": null,\n      \"address\": null\n    },\n    \"silence_means_approval\": null,\n    \"silence_approval_delivering_authority\": null,\n    \"recourse_authority_if_refusal_or_silence_with_approval\": null,\n    \"recourse_authority_if_silence_without_approval_or_negative_reply\": null\n  },\n  \"issued\": false\n}\n"
              },
              {
                "name": "printed_examples.csv",
                "content": "row,document_label,deposited,external_with_permission,missing_from_applicant\n1,الوثيقة أو المستند 1,X,,\n2,الوثيقة أو المستند 2,,X,\n3,...........................,,,X\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة نموذج الملحق رقم 4 — دورية D-2794 (21 أبريل 2021)\n\n> **تحذير:** هذه الوثيقة تصف نموذجاً تاريخياً كما ورد في الدورية المؤرخة 21 أبريل 2021. لا تؤكد هذه المراجعة أن كل حكم ما زال سارياً، ولا تستبدل الرجوع إلى النصوص الرسمية المحدَّثة.\n\n---\n\n## 1. السياق التشريعي\n\nيستند النموذج إلى القانون رقم 55.19 المتعلق بتبسيط المساطر والإجراءات الإدارية، الصادر بالظهير الشريف رقم 1.20.06 بتاريخ 19 مارس 2020. ألزم هذا القانون الإدارات بتسليم وصل إيداع عند تقديم طلبات القرارات الإدارية التي لا تُسلَّم على الفور، ويُعتدّ بتاريخ الوصل لاحتساب الآجال.\n**المصدر:** [MA-SRC-CIRCULAR-D2794#p2:1-2]\n\n---\n\n## 2. حقول رأس الوصل (`header`)\n\n| الحقل | الوصف | ملاحظات |\n|---|---|---|\n| `kingdom` | «المملكة المغربية» | مطبوع في الأعلى مع شعار الدولة |\n| `ministry` | «وزارة الداخلية» | [MA-SRC-CIRCULAR-D2794#p14:2-3] |\n| `region_governorate` | «ولاية جهة» | حقل نصي مفتوح |\n| `prefecture_province` | «عمالة أو إقليم..........» | حقل نصي مفتوح |\n| `territorial_collectivity` | «الجماعة الترابية..........» | حقل نصي مفتوح |\n| `form_title` | «وصل إيداع**» | العلامتان ** تُحيلان إلى ملاحظة أسفل النموذج |\n| `receipt_identification_code` | «رمز تعريف وتوثيق وصل الإيداع :» | يُملأ من نظام البوابة الوطنية |\n\n**المصدر:** [MA-SRC-CIRCULAR-D2794#p14:2-8]\n\n---\n\n## 3. معاني الحقول الإدارية (`administrative`)\n\n### 3.1 بيانات الطلب والمرتفق\n\n| الحقل | الوصف |\n|---|---|\n| `collectivity_name` | اسم الجماعة الترابية المتلقية للملف |\n| `decision_name` | اسم القرار الإداري المطلوب (** يُتقيَّد بما نُشر ببوابة إدارتي) |\n| `decision_code` | الرمز التعريفي للقرار كما نُشر بالبوابة |\n| `applicant_full_name` | الاسم الشخصي والعائلي للمرتفق أو اسم المقاولة/المؤسسة |\n| `applicant_id_number` | رقم التعريف¹ (بطاقة وطنية، جواز سفر، بطاقة إقامة، أو الرمز التعريفي الموحد للمقاولة) |\n| `deposit_date` | تاريخ إيداع الملف |\n| `file_registration_number` | رقم تسجيل الملف لدى الجماعة |\n\n**المصدر:** [MA-SRC-CIRCULAR-D2794#p14:9-12]\n\n### 3.2 جدول الوثائق\n\nيُعبَّر عن حالة كل وثيقة عبر ثلاثة أعمدة مطبوعة [MA-SRC-CIRCULAR-D2794#p14:13-17]:\n\n| العمود | المعنى |\n|---|---|\n| **وثيقة أو مستند مودع** (`deposited`) | وُضعت الوثيقة في الملف فعلاً. تُعلَّم بـ X. |\n| **وثيقة أو مستند غير مودع، يمكن الحصول عليه لدى الإدارات الأخرى بترخيص من المرتفق*** (`external_with_permission`) | الوثيقة غير موجودة في الملف، لكن الإدارة قادرة على استردادها من جهة أخرى بموافقة المرتفق. تُعلَّم بـ X. **تُملأ هذه الخانة بعد صدور النص التنظيمي المشار إليه في المادة 23 من القانون رقم 55.19*** [MA-SRC-CIRCULAR-D2794#p14:29] |\n| **وثيقة أو مستند غير مودع يتعين على المرتفق الإدلاء به لاستكمال ملفه داخل أجل لا يتعدى 30 يوم** (`missing_from_applicant`) | الوثيقة ناقصة ويتحمل المرتفق مسؤولية استكمالها في أجل أقصاه 30 يوماً. تُعلَّم بـ X. |\n\n> **الأمثلة المطبوعة** في النموذج ليست وثائق حقيقية؛ هي صفوف توضيحية لإرشاد المحررين. انظر `printed_examples.csv`.\n\n### 3.3 حالة الملف\n\n| القيمة | المعنى |\n|---|---|\n| `deposited_complete = true` | ✅ ملف مودع: اكتمل الملف عند إيداعه |\n| `deposit_in_progress = true` | 🕐 ملف في طور الإيداع: الملف منقوص ولا يزال قيد الاستكمال |\n\n**المصدر:** [MA-SRC-CIRCULAR-D2794#p14:18]\n\n### 3.4 الآجال\n\n- **`administration_response_deadline`** (أجل رد الإدارة²): يُحسب بعد استكمال إيداع الملف [MA-SRC-CIRCULAR-D2794#p14:19] وفق الآجال التالية المنصوص عليها في القانون 55.19:\n  - **30 يوماً** للقرارات الإدارية المتعلقة بإنجاز مشاريع الاستثمار.\n  - **60 يوماً** لسائر القرارات الإدارية.\n  - إمكانية التمديد مرة واحدة فقط في حالة الخبرة التقنية أو البحث العمومي.\n\n  **المصدر:** [MA-SRC-CIRCULAR-D2794#p1:22-23]\n\n- **`decision_delivery_date`**: التاريخ المتوقع لتسليم القرار، يُستخرج من أجل الرد.\n\n---\n\n## 4. الجهات المختصة\n\n### 4.1 جهة التسليم العادية\n**رئيس مجلس الجماعة الترابية أو المجموعة أو هيأة الجماعة الترابية** هو الجهة المكلفة بتسليم القرار الإداري [MA-SRC-CIRCULAR-D2794#p14:23].\n\n### 4.2 جهة اللجوء عند سكوت الإدارة بمثابة موافقة\nإذا انقضت الآجال دون تسليم القرار وكان القرار مشمولاً بمبدأ «سكوت الإدارة بمثابة موافقة»:\n1. يتقدم المرتفق **لرئيس مجلس الجماعة الترابية** أولاً داخل **7 أيام** [MA-SRC-CIRCULAR-D2794#p2:4-6].\n2. عند الامتناع، يلجأ إلى **والي الجهة أو عامل العمالة أو الإقليم** حسب الحالة لطلب الإشهاد بالسكوت، في أجل **10 أيام** من تاريخ التوصل بالطلب [MA-SRC-CIRCULAR-D2794#p2:7-9].\n\n**ملاحظة هامة:** تُعبّأ خانة «سكوت الإدارة بمثابة موافقة» ([MA-SRC-CIRCULAR-D2794#p14:21-22]) فقط للقرارات التي يحددها نص تنظيمي يُصدر لاحقاً وفق المادة 19 من القانون 55.19 [MA-SRC-CIRCULAR-D2794#p14:32]. في تاريخ الدورية، لم يصدر هذا النص بعد [MA-SRC-CIRCULAR-D2794#p2:3].\n\n### 4.3 جهة اللجوء عند سكوت الإدارة أو الرد السلبي (دون موافقة ضمنية)\nللقرارات التي **لا** يعتبر فيها سكوت الإدارة بمثابة موافقة:\n1. يتقدم المرتفق **بطعن لرئيس الجماعة الترابية أو المجموعة أو الهيئة** داخل **30 يوماً** من انقضاء الآجال أو من الرد السلبي [MA-SRC-CIRCULAR-D2794#p2:10-11].\n2. إذا لم يرد خلال **15 يوماً**، يُحيل المرتفق الأمر إلى **والي الجهة أو عامل العمالة أو الإقليم** [MA-SRC-CIRCULAR-D2794#p2:12-13].\n\n**المصدر للحقلين في النموذج:** [MA-SRC-CIRCULAR-D2794#p14:24-27]\n\n---\n\n## 5. الحواشي المطبوعة في النموذج\n\n| الرمز | النص الكامل | المعنى العملي |\n|---|---|---|\n| `**` (مزدوجة عند العنوان وعند الجدول) | «يجب التقيد بالمعلومات الخاصة بالقرار كما تم نشرها ببوابة \"إدارتي\"، من حيث الرمز والآجال والوثائق المطلوبة...» [MA-SRC-CIRCULAR-D2794#p14:28] | اسم القرار وشروطه يُستقيان حصراً من بوابة idarati.ma |\n| `***` (ثلاثية في رأس عمود خارجية) | «يشرع في ملء هذه الخانة بعد صدور النص التنظيمي المشار إليه في المادة 23 من القانون رقم 55.19» [MA-SRC-CIRCULAR-D2794#p14:29] | عمود الاسترداد الإداري معلَّق على نص تنظيمي لاحق |\n| `¹` | «حسب الحالات: رقم بطاقة التعريف الوطني، جواز السفر أو بطاقة الإقامة أو الرمز التعريفي الموحد للمقاولة، ........» [MA-SRC-CIRCULAR-D2794#p14:30] | يُحدَّد نوع المعرِّف بحسب صفة المرتفق |\n| `²` | «بعد استكمال إيداع الملف» [MA-SRC-CIRCULAR-D2794#p14:31] | الأجل لا يبدأ إلا من تاريخ اكتمال الإيداع، لا من التقديم الأول |\n| `³` | «تعبأ الخانة بالنسبة للقرارات الإدارية التي يعتبر فيها سكوت الإدارة بمثابة موافقة» [MA-SRC-CIRCULAR-D2794#p14:32] | شرط وقائي: لا يُملأ الحقل إلا إن كان القرار مصنفاً رسمياً في هذه الفئة |\n| `⁴` | «بالنسبة للقرارات الإدارية التي لا يعتبر فيها سكوت الإدارة بمثابة موافقة» [MA-SRC-CIRCULAR-D2794#p14:33] | تُملأ جهة الطعن العادي فقط لهذه الفئة من القرارات |\n\n---\n\n## 6. تبعيات استكمال الملف (قواعد التعبئة)\n\n1. **جميع بيانات الرأس إلزامية** قبل تسجيل الملف (اسم الجماعة، المرتفق، رمز القرار، التاريخ).\n2. **جدول الوثائق**: لكل وثيقة مدرجة في بوابة إدارتي يُعلَّم عمود واحد بـ X، لا أكثر.\n   - عمود `external_with_permission` يظل فارغاً حتى صدور النص التنظيمي المحدد في المادة 23 [MA-SRC-CIRCULAR-D2794#p14:29].\n3. **حالة الملف**: الخانتان متنافيتان؛ لا يُوضع علامة في الاثنتين معاً.\n4. **أجل رد الإدارة** يُحسب من تاريخ اكتمال الإيداع (بعد توصل الجماعة بجميع الوثائق المطلوبة في حقل `missing_from_applicant`).\n5. **خانة سكوت الإدارة بمثابة موافقة** تستلزم التحقق مسبقاً من أن القرار مدرج في اللائحة التي يحددها النص التنظيمي المشار إليه في المادة 19.\n6. **جهات اللجوء**: الحقلان المتعلقان بالسلطة البديلة لا يتماثلان؛ أحدهما لحالة الموافقة الضمنية (رئيس الجماعة ثم الوالي/العامل) والآخر للطعن العادي (رئيس الجماعة ثم الوالي/العامل وفق مسار مختلف).\n\n---\n\n## 7. قنوات التواصل المذكورة في الدورية\n\n| الجهة | التواصل |\n|---|---|\n| المديرية العامة للجماعات الترابية | ddctd_dgct@interieur.gov.ma [MA-SRC-CIRCULAR-D2794#p1:25] |\n| الموقع الرسمي | collectivites-territoriales.gov.ma [MA-SRC-CIRCULAR-D2794#p1:26] |\n| ملاحظات على القرارات المنشورة | CT.procedures@interieur.gov.ma [MA-SRC-CIRCULAR-D2794#p5:5] |\n| البوابة الوطنية للمساطر | idarati.ma [MA-SRC-CIRCULAR-D2794#p2:23] |\n\n---\n\n## 8. تحفظات التدقيق\n\n- الاستخراج النصي للدورية يستند إلى نسخة محفوظة بتاريخ 2026-10-25؛ المراجعة البشرية المستقلة معلقة (`human_review_pending: true`).\n- الرقم D-2794 مكتوب بخط اليد في المصدر الأصلي.\n- التاريخ «19 مارس 2020» ورد في متن الدورية كما هو دون تصحيح.\n- لم يُصدر النص التنظيمي الخاص بقائمة القرارات الخاضعة لمبدأ السكوت (المادة 19) حتى تاريخ الدورية؛ وضعه الحالي يستلزم التحقق من الجريدة الرسمية اللاحقة.\n- أمثلة جدول الوثائق المطبوعة في النموذج هي صفوف توضيحية لا بيانات حقيقية.\n"
              }
            ],
            "copies": [
              {
                "name": "circular.pdf",
                "document_id": "MA-SRC-CIRCULAR-D2794"
              }
            ],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_aeGFC4wPEG02tscMZIgsJV",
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
          "toolUseId": "tooluse_aeGFC4wPEG02tscMZIgsJV",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/circular.pdf",
                    "sha256": "8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94",
                    "bytes": 5569226
                  },
                  {
                    "path": "bundle/revision-1/printed_examples.csv",
                    "sha256": "d4c09387002ad969159e76296e6bfb9d93d8b0784b96dc55684bb5bc7eee0660",
                    "bytes": 197
                  },
                  {
                    "path": "bundle/revision-1/receipt_draft.json",
                    "sha256": "9de9a3f69c2a48837be9b2e28d586003877582217d5460da102f85265b354af8",
                    "bytes": 1687
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "698aff9ff147a2c4e13fa28f3c6466372f10440ac8f74bc4491c798e0a3bc981",
                    "bytes": 12510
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
  "number": 14,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 58242,
    "output_tokens": 1313,
    "total_tokens": 59555,
    "provider_total_tokens": 59555,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 36250,
    "cache_write_input_tokens": 21991
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 16.683755210993695
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. إليك ملخص كامل:\n\n---\n\n## النتيجة: 4 ملفات محفوظة في `bundle/revision-1/`\n\n| المسار | الحجم | الوصف |\n|---|---|---|\n| `bundle/revision-1/circular.pdf` | 5.57 MB | الدورية الأصلية كاملة (14 صفحة) |\n| `bundle/revision-1/receipt_draft.json` | 1.7 KB | مسودة الوصل برمجياً |\n| `bundle/revision-1/printed_examples.csv` | 197 B | أمثلة الجدول المطبوعة |\n| `bundle/revision-1/review.md` | 12.5 KB | شرح المعاني والآجال والجهات والحواشي |\n\n---\n\n## شرح ما تم بناءً على الوثيقة\n\n### `receipt_draft.json`\nالنموذج مستخرج من **الملحق رقم 4** من الدورية [MA-SRC-CIRCULAR-D2794#p14:1-33]. يحتوي على أربعة مفاتيح رئيسية:\n\n- **`header`**: يمثّل رأس الوصل المطبوع: المملكة المغربية، وزارة الداخلية، ولاية الجهة، العمالة/الإقليم، الجماعة الترابية، عنوان الاستمارة، ورمز التعريف — كل القيم `null` لأنه نموذج فارغ.\n- **`document_rows`**: فارغة `[]` — لا يوجد ملف طلب حقيقي.\n- **`administrative`**: جميع الحقول الإدارية (اسم المرتفق، رمز القرار، التاريخ، الآجال، حالة سكوت الإدارة، جهات اللجوء) قيمتها `null`.\n- **`issued`**: `false` — المسودة غير صادرة.\n\n### `printed_examples.csv`\nتُنقل الصفوف التوضيحية الثلاثة المطبوعة في النموذج [MA-SRC-CIRCULAR-D2794#p14:15-17] بأعمدتها الأربعة كما وردت:\n- صف 1: `X` في عمود *مودع*\n- صف 2: `X` في عمود *يمكن الحصول عليه خارجياً بترخيص*\n- صف 3: `X` في عمود *ناقص على المرتفق استكماله خلال 30 يوماً*\n\n### `review.md` — أبرز ما يشرحه\n1. **معاني الأعمدة الثلاثة** في جدول الوثائق وما يترتب على كل خانة.\n2. **الحواشي الأربع** (`¹ ² ³ ⁴`) بنصها الكامل ومعناها العملي [MA-SRC-CIRCULAR-D2794#p14:30-33].\n3. **العلامة `**`** الواردة بعنوان الاستمارة: تشير إلى أن بيانات القرار تُؤخذ حصراً من بوابة idarati.ma [MA-SRC-CIRCULAR-D2794#p14:28].\n4. **العلامة `***`** الخاصة بعمود الاسترداد الإداري: معلّقة على نص تنظيمي لم يصدر بعدُ حتى تاريخ الدورية وفقاً للمادة 23 [MA-SRC-CIRCULAR-D2794#p14:29].\n5. **الآجال الكاملة**: 30 يوماً للقرارات الاستثمارية / 60 يوماً لغيرها / تمديد مرة واحدة فقط [MA-SRC-CIRCULAR-D2794#p1:22-23]، وآجال الطعن (7 أيام + 10 أيام للجهة التالية في مسار الموافقة الضمنية؛ 30 يوماً + 15 يوماً في مسار الطعن العادي) [MA-SRC-CIRCULAR-D2794#p2:4-13].\n6. **تحذير** صريح: لا يؤكد الملف أن كل حكم ما زال سارياً، إذ يستلزم التحقق من الجريدة الرسمية اللاحقة."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 21991,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 36250,
    "cacheReadInputTokens": 36250,
    "cacheWriteInputTokenCount": 21991,
    "cacheWriteInputTokens": 21991,
    "inputTokens": 1,
    "outputTokens": 1313,
    "serverToolUsage": {},
    "totalTokens": 59555
  },
  "metrics": {
    "latencyMs": 16090
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح. إليك ملخص كامل:

---

## النتيجة: 4 ملفات محفوظة في `bundle/revision-1/`

| المسار | الحجم | الوصف |
|---|---|---|
| `bundle/revision-1/circular.pdf` | 5.57 MB | الدورية الأصلية كاملة (14 صفحة) |
| `bundle/revision-1/receipt_draft.json` | 1.7 KB | مسودة الوصل برمجياً |
| `bundle/revision-1/printed_examples.csv` | 197 B | أمثلة الجدول المطبوعة |
| `bundle/revision-1/review.md` | 12.5 KB | شرح المعاني والآجال والجهات والحواشي |

---

## شرح ما تم بناءً على الوثيقة

### `receipt_draft.json`
النموذج مستخرج من **الملحق رقم 4** من الدورية [MA-SRC-CIRCULAR-D2794#p14:1-33]. يحتوي على أربعة مفاتيح رئيسية:

- **`header`**: يمثّل رأس الوصل المطبوع: المملكة المغربية، وزارة الداخلية، ولاية الجهة، العمالة/الإقليم، الجماعة الترابية، عنوان الاستمارة، ورمز التعريف — كل القيم `null` لأنه نموذج فارغ.
- **`document_rows`**: فارغة `[]` — لا يوجد ملف طلب حقيقي.
- **`administrative`**: جميع الحقول الإدارية (اسم المرتفق، رمز القرار، التاريخ، الآجال، حالة سكوت الإدارة، جهات اللجوء) قيمتها `null`.
- **`issued`**: `false` — المسودة غير صادرة.

### `printed_examples.csv`
تُنقل الصفوف التوضيحية الثلاثة المطبوعة في النموذج [MA-SRC-CIRCULAR-D2794#p14:15-17] بأعمدتها الأربعة كما وردت:
- صف 1: `X` في عمود *مودع*
- صف 2: `X` في عمود *يمكن الحصول عليه خارجياً بترخيص*
- صف 3: `X` في عمود *ناقص على المرتفق استكماله خلال 30 يوماً*

### `review.md` — أبرز ما يشرحه
1. **معاني الأعمدة الثلاثة** في جدول الوثائق وما يترتب على كل خانة.
2. **الحواشي الأربع** (`¹ ² ³ ⁴`) بنصها الكامل ومعناها العملي [MA-SRC-CIRCULAR-D2794#p14:30-33].
3. **العلامة `**`** الواردة بعنوان الاستمارة: تشير إلى أن بيانات القرار تُؤخذ حصراً من بوابة idarati.ma [MA-SRC-CIRCULAR-D2794#p14:28].
4. **العلامة `***`** الخاصة بعمود الاسترداد الإداري: معلّقة على نص تنظيمي لم يصدر بعدُ حتى تاريخ الدورية وفقاً للمادة 23 [MA-SRC-CIRCULAR-D2794#p14:29].
5. **الآجال الكاملة**: 30 يوماً للقرارات الاستثمارية / 60 يوماً لغيرها / تمديد مرة واحدة فقط [MA-SRC-CIRCULAR-D2794#p1:22-23]، وآجال الطعن (7 أيام + 10 أيام للجهة التالية في مسار الموافقة الضمنية؛ 30 يوماً + 15 يوماً في مسار الطعن العادي) [MA-SRC-CIRCULAR-D2794#p2:4-13].
6. **تحذير** صريح: لا يؤكد الملف أن كل حكم ما زال سارياً، إذ يستلزم التحقق من الجريدة الرسمية اللاحقة.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 13,
    "agent_steps": 15,
    "user_turns": 0,
    "input_tokens": 387542,
    "output_tokens": 8312,
    "total_tokens": 395854,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 14,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 387542,
      "output_tokens": 8312,
      "total_tokens": 395854
    },
    "bedrock_usage": {
      "uncached_input_tokens": 16,
      "cache_read_input_tokens": 329285,
      "cache_write_input_tokens": 58241,
      "output_tokens": 8312
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 16,
      "cache_read_input_tokens": 329285,
      "cache_write_input_tokens": 58241,
      "output_tokens": 8312
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/circular.pdf](artifacts/bundle/revision-1/circular.pdf) — 5569226 bytes; SHA-256 `8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94`.

- [bundle/revision-1/printed_examples.csv](artifacts/bundle/revision-1/printed_examples.csv) — 197 bytes; SHA-256 `d4c09387002ad969159e76296e6bfb9d93d8b0784b96dc55684bb5bc7eee0660`.

- [bundle/revision-1/receipt_draft.json](artifacts/bundle/revision-1/receipt_draft.json) — 1687 bytes; SHA-256 `9de9a3f69c2a48837be9b2e28d586003877582217d5460da102f85265b354af8`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 12510 bytes; SHA-256 `698aff9ff147a2c4e13fa28f3c6466372f10440ac8f74bc4491c798e0a3bc981`.
